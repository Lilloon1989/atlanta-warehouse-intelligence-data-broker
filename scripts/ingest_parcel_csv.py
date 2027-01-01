#!/usr/bin/env python3
"""CSV-first parcel dataset loader for the Atlanta Warehouse Intelligence project.

Uses only the Python standard library. It preserves raw input files, maps source
columns into canonical staging fields, and creates an unverified candidate queue.
It does NOT verify that a warehouse exists or is operating.
"""
from __future__ import annotations

import argparse
import csv
import re
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

TEXT_RULES = {"TRIM", "TRIM_AND_PRESERVE_AS_TEXT", "TRIM_AND_NORMALIZE_SPACES", "PRESERVE_AS_TEXT", "UPPERCASE"}
NUMBER_RULES = {"NUMERIC_PARSE", "NUMERIC_PARSE_IF_VALID"}
INTEGER_RULES = {"INTEGER_PARSE"}
DATE_RULES = {"DATE_PARSE_IF_VALID"}


def clean(value: str | None) -> str:
    return (value or "").strip()


def transform(value: str | None, rule: str) -> str:
    value = clean(value)
    if not value:
        return ""
    if rule in TEXT_RULES:
        value = re.sub(r"\s+", " ", value) if rule == "TRIM_AND_NORMALIZE_SPACES" else value
        return value.upper() if rule == "UPPERCASE" else value
    if rule in NUMBER_RULES:
        try:
            return str(Decimal(value.replace(",", "").replace("$", "")))
        except InvalidOperation:
            return ""
    if rule in INTEGER_RULES:
        try:
            return str(int(Decimal(value.replace(",", ""))))
        except (InvalidOperation, ValueError):
            return ""
    if rule in DATE_RULES:
        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y/%m/%d"):
            try:
                return datetime.strptime(value, fmt).date().isoformat()
            except ValueError:
                pass
        return ""
    return value


def load_mapping(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    return [r for r in rows if clean(r.get("SOURCE_FIELD")) and clean(r.get("CANONICAL_FIELD"))]


def main() -> int:
    parser = argparse.ArgumentParser(description="Map a parcel CSV into canonical staging and create a review queue.")
    parser.add_argument("--input", required=True, help="Path to untouched source CSV")
    parser.add_argument("--mapping", required=True, help="Source-to-canonical mapping CSV")
    parser.add_argument("--dataset-id", required=True, help="Dataset registry ID")
    parser.add_argument("--batch-id", required=True, help="Unique import batch ID")
    parser.add_argument("--county", default="Clayton", help="County label for staging")
    parser.add_argument("--state", default="GA", help="Two-character state code")
    parser.add_argument("--output-dir", default="data/staging/imported", help="Output folder")
    args = parser.parse_args()

    source_path = Path(args.input)
    mapping_path = Path(args.mapping)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    mapping = load_mapping(mapping_path)
    if not source_path.exists():
        parser.error(f"Input file not found: {source_path}")
    if not mapping:
        parser.error("Mapping file contains no usable field mappings.")

    with source_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        source_headers = reader.fieldnames or []
        source_rows = list(reader)

    mapped = []
    missing_required = []
    for item in mapping:
        source_field = item["SOURCE_FIELD"]
        if source_field not in source_headers and item.get("REQUIRED", "").upper() == "Y":
            missing_required.append(source_field)
    if missing_required:
        parser.error("Required source columns are missing: " + ", ".join(missing_required))

    imported_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    quality_issues = []
    for row_number, source_row in enumerate(source_rows, start=2):
        record = {
            "SOURCE_DATASET_ID": args.dataset_id,
            "IMPORT_BATCH_ID": args.batch_id,
            "SOURCE_ROW_ID": clean(source_row.get("OBJECTID")) or str(row_number),
            "IMPORTED_AT": imported_at,
            "COUNTY": args.county,
            "STATE": args.state.upper(),
        }
        for item in mapping:
            source_field = item["SOURCE_FIELD"]
            canonical_field = item["CANONICAL_FIELD"]
            rule = item.get("TRANSFORM_OR_RULE", "TRIM")
            record[canonical_field] = transform(source_row.get(source_field), rule)

        if not record.get("PARCEL_ID"):
            quality_issues.append(f"Row {row_number}: missing PARCEL_ID")
        if not record.get("SITE_ADDRESS"):
            quality_issues.append(f"Row {row_number}: missing SITE_ADDRESS")
        mapped.append(record)

    canonical_fields = [
        "SOURCE_DATASET_ID", "IMPORT_BATCH_ID", "SOURCE_ROW_ID", "IMPORTED_AT",
        "PARCEL_ID", "SITE_ADDRESS", "CITY", "COUNTY", "STATE", "ZIP_CODE",
        "PARCEL_OWNER_NAME", "LAND_ACRES", "BUILDING_SQFT", "YEAR_BUILT",
        "ZONING_CODE", "LAND_USE_CODE", "LAND_USE_DESCRIPTION", "STRUCTURE_TYPE",
        "ASSESSED_VALUE", "APPRAISED_VALUE", "LAST_SALE_DATE", "LAST_SALE_PRICE",
    ]
    staging_path = output_dir / "normalized_parcels.csv"
    with staging_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=canonical_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(mapped)

    candidate_path = output_dir / "warehouse_candidate_queue.csv"
    candidates = []
    warehouse_terms = re.compile(r"warehouse|distribution|fulfillment|cold storage|container freight|transload", re.I)
    review_terms = re.compile(r"logistics|industrial|manufactur|truck terminal|storage yard", re.I)
    for record in mapped:
        land_use = record.get("LAND_USE_DESCRIPTION", "")
        structure = record.get("STRUCTURE_TYPE", "")
        combined = f"{land_use} {structure}"
        if warehouse_terms.search(combined):
            candidate_type = "POTENTIAL_WAREHOUSE"
            review_status = "UNVERIFIED"
            next_action = "Identify operating company and verify facility operations with independent evidence."
        elif review_terms.search(combined):
            candidate_type = "INDUSTRIAL_REVIEW"
            review_status = "REVIEW_REQUIRED"
            next_action = "Determine whether this industrial parcel contains a warehouse or logistics operation."
        else:
            continue
        candidates.append({
            "SOURCE_DATASET_ID": args.dataset_id,
            "IMPORT_BATCH_ID": args.batch_id,
            "PARCEL_ID": record.get("PARCEL_ID", ""),
            "PROPERTY_ADDRESS": record.get("SITE_ADDRESS", ""),
            "CITY": record.get("CITY", ""),
            "COUNTY": record.get("COUNTY", args.county),
            "STATE": record.get("STATE", args.state.upper()),
            "ZIP_CODE": record.get("ZIP_CODE", ""),
            "PARCEL_OWNER_NAME": record.get("PARCEL_OWNER_NAME", ""),
            "LAND_USE_DESCRIPTION": land_use,
            "BUILDING_SQFT": record.get("BUILDING_SQFT", ""),
            "LAND_ACRES": record.get("LAND_ACRES", ""),
            "CANDIDATE_TYPE": candidate_type,
            "REVIEW_STATUS": review_status,
            "NEXT_ACTION": next_action,
        })

    candidate_fields = list(candidates[0].keys()) if candidates else [
        "SOURCE_DATASET_ID", "IMPORT_BATCH_ID", "PARCEL_ID", "PROPERTY_ADDRESS",
        "CITY", "COUNTY", "STATE", "ZIP_CODE", "PARCEL_OWNER_NAME",
        "LAND_USE_DESCRIPTION", "BUILDING_SQFT", "LAND_ACRES",
        "CANDIDATE_TYPE", "REVIEW_STATUS", "NEXT_ACTION",
    ]
    with candidate_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=candidate_fields)
        writer.writeheader()
        writer.writerows(candidates)

    report_path = output_dir / "data_quality_report.txt"
    duplicate_ids = len(mapped) - len({r.get("PARCEL_ID") for r in mapped if r.get("PARCEL_ID")})
    with report_path.open("w", encoding="utf-8") as f:
        f.write("PARCEL DATA IMPORT QUALITY REPORT\n")
        f.write(f"Dataset ID: {args.dataset_id}\nBatch ID: {args.batch_id}\n")
        f.write(f"Source file: {source_path}\nRows read: {len(source_rows)}\n")
        f.write(f"Rows staged: {len(mapped)}\nCandidate rows: {len(candidates)}\n")
        f.write(f"Duplicate parcel IDs: {duplicate_ids}\n")
        f.write(f"Rows with missing parcel ID or site address: {len(quality_issues)}\n")
        for issue in quality_issues:
            f.write(f"- {issue}\n")
        f.write("\nIMPORTANT: Candidate detection is a discovery filter only. It does not verify a warehouse, tenant, operator, or active status.\n")

    print(f"Rows staged: {len(mapped)}")
    print(f"Candidate review rows: {len(candidates)}")
    print(f"Outputs: {staging_path}, {candidate_path}, {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
