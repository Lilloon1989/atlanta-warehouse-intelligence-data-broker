# Plug-and-Play Dataset Ingestion

## Purpose

This workflow lets the project accept new parcel, property, business, and facility datasets without redesigning the warehouse intelligence database every time a source changes.

The repository currently contains a **synthetic Clayton County-style parcel sample**. It is for training and pipeline testing only. Every parcel ID, owner, address, and property value in the sample is fictional.

## How to use the starter kit

1. Place an authorized source file in `data/raw/<dataset-name>/<import-date>/`.
2. Never overwrite the original file. Keep an untouched source copy.
3. Add or update its entry in `config/dataset_registry.csv`.
4. Create a field mapping file using the format in `config/field_mapping_clayton_arcgis.csv`.
5. Map source columns into the canonical staging fields described below.
6. Import into staging and run the validation checklist.
7. Create candidate records only from relevant parcel/use categories.
8. Match candidate properties to operating companies and facilities using separate evidence.
9. Load only reviewed records into the eventual production database.

## Starter files

| File | Purpose |
|---|---|
| `data/synthetic/clayton_parcels_raw_synthetic.csv` | Fictional source-shaped parcel file, with Clayton-style field names |
| `data/staging/clayton_parcels_staging_synthetic.csv` | Normalized synthetic parcel rows |
| `data/staging/warehouse_candidate_queue_synthetic.csv` | Fictional subset that passes initial discovery rules |
| `config/dataset_registry.csv` | Register of each dataset, source, format, refresh and permission status |
| `config/field_mapping_clayton_arcgis.csv` | Mapping from county-style fields to canonical fields |
| `scripts/ingest_parcel_csv.py` | Reusable standard-library CSV importer and candidate filter |
| `documentation/data-platform-architecture.md` | Data layers and entity relationships |

## Run the starter importer

From the repository root, with Python 3 installed, run:

\`\`\`powershell
py scripts/ingest_parcel_csv.py --input data/synthetic/clayton_parcels_raw_synthetic.csv --mapping config/field_mapping_clayton_arcgis.csv --dataset-id SYNTHETIC_CLAYTON_SAMPLE --batch-id SYN-BATCH-002 --county Clayton --state GA --output-dir data/staging/test-run
\`\`\`

The script creates three outputs in the selected folder: \`normalized_parcels.csv\`, \`warehouse_candidate_queue.csv\`, and \`data_quality_report.txt\`. It uses only Python's standard library. It does not write to a database or verify facility operations. Keep the original input unchanged.

For a real source, replace the input path and use a mapping file that matches that source's actual column headers. Update the dataset registry first and confirm permission to access and use the data.

## Canonical parcel staging fields

Every parcel source should be mapped to a consistent set of fields:

- `PARCEL_ID` — source parcel identifier, stored as text.
- `SITE_ADDRESS`, `CITY`, `COUNTY`, `STATE`, `ZIP_CODE` — situs/property address.
- `PARCEL_OWNER_NAME` — owner shown in parcel source; not automatically the tenant or operator.
- `LAND_ACRES`, `BUILDING_SQFT`, `YEAR_BUILT`.
- `ZONING_CODE`, `LAND_USE_CODE`, `LAND_USE_DESCRIPTION`, `STRUCTURE_TYPE`.
- `ASSESSED_VALUE`, `APPRAISED_VALUE`, `LAST_SALE_DATE`, `LAST_SALE_PRICE`.
- `SOURCE_DATASET_ID`, `IMPORT_BATCH_ID`, `SOURCE_ROW_ID`, `IMPORTED_AT` should be attached by the ingestion process even if the source file does not contain them.

## Candidate discovery rules

The starter pipeline uses land-use and business-use descriptions to create a **review queue**, not verified warehouse records.

- Strong discovery clues: warehouse, distribution center, fulfillment center, cold storage, container freight station.
- Review-only clues: logistics, industrial, manufacturing, truck terminal, outdoor storage.
- Exclude obvious retail, office, residential, and unrelated use categories from the first warehouse candidate queue.
- Zoning is context only. Industrial zoning does not prove a warehouse exists or operates there.
- Building square footage is parcel/building context, not proof of warehouse floor area available to a tenant.
- Parcel owner is not assumed to be operator, tenant, or facility company.

## Required validation before accepting a dataset

- [ ] Source owner and exact source URL recorded.
- [ ] Source terms, license, and commercial reuse permissions reviewed.
- [ ] Download/API access method documented; no access controls bypassed.
- [ ] Dataset date, extraction date, geography, and row count captured.
- [ ] Original raw file preserved unchanged.
- [ ] Parcel IDs and ZIP codes preserved as text.
- [ ] Required address fields checked for nulls.
- [ ] Duplicate parcel IDs checked.
- [ ] Numeric and date fields parsed without silently dropping invalid values.
- [ ] Unknown or unmapped columns retained in the raw layer.
- [ ] Field mapping and transformation notes saved.
- [ ] Candidate rules tested and false positives reviewed.

## Dataset refresh and duplicate handling

- Keep every import as a distinct batch.
- Use `DATASET_ID + PARCEL_ID` as the source-record identity unless the provider documents a better durable identifier.
- Do not delete records absent from a later file until the source's update/deletion semantics are understood.
- Track source update date separately from our import date and our last verification date.
- A changed address or owner name should trigger review, not automatic overwriting of verified company/facility facts.

## Commercial-use boundary

The live Clayton County GIS service exposes a parcel layer, and the County GIS page lists fees for parcel feature-class data. The existence of a public map service does not by itself establish permission to bulk extract, republish, or resell the data. Before a production import, review the county's current terms and obtain any required data request or authorization.

Synthetic files in this repository must never be sold or represented as real parcel records.
