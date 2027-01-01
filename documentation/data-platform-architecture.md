# Warehouse Intelligence Data Platform — Architecture

## Design goal

A source-independent, plug-and-play platform that can ingest parcel/property datasets, business directories, official company sources, and facility evidence while preserving provenance and separating discovery from verification.

## Data flow

```text
External datasets and APIs
  |-- County parcel/GIS
  |-- Property and building data
  |-- Business/establishment datasets
  |-- Official company and facility pages
  |-- Public records and announcements
        |
        v
1. DATASET REGISTRY
   Source identity, URL, format, geography, refresh, terms status
        |
        v
2. RAW LANDING
   Untouched source files or API snapshots, one folder per import batch
        |
        v
3. STAGING / STANDARDIZATION
   Canonical fields, address cleanup, data types, source-row lineage
        |
        v
4. DISCOVERY / MATCHING
   Industrial parcel filters, duplicate detection, address/company matching
        |
        v
5. REVIEW QUEUE
   Candidate parcels and candidate facilities; unresolved items flagged
        |
        v
6. VERIFIED CORE DATA
   Companies <-> Facilities <-> Facility Sources
   Parcels <-> Facility/Property relationships
        |
        v
7. OUTPUTS
   Customer-ready extracts, map layers, dashboards, API later
```

## Core entities

| Entity | Purpose | Key relationships |
|---|---|---|
| DATASET_REGISTRY | Describes each external dataset and its permitted use status | One dataset has many import batches |
| DATASET_IMPORT_BATCH | One dated ingestion of a dataset | One batch has many raw/staging rows |
| RAW_PARCEL_RECORD | Source-shaped parcel row preserved with original fields | Belongs to one dataset batch |
| PARCEL_STAGING | Standardized parcel/property facts | Linked to source dataset and raw row |
| PARCEL_FACILITY_MATCH | Evidence-based link between a parcel and a facility | Parcel can link to zero, one, or multiple facilities; facility may span multiple parcels |
| WAREHOUSE_COMPANIES | Organization/operator identity | One company can be associated with multiple facilities |
| WAREHOUSE_FACILITIES | Physical warehouse/distribution location | May link to one or more parcel records |
| WAREHOUSE_FACILITY_SOURCES | Evidence for company/facility claims | Multiple source records per facility |
| DATA_QUALITY_ISSUE | Duplicate, missing, conflict, invalid field, or review exception | Linked to dataset batch, parcel, company, or facility |

## Important modeling decisions

- A parcel is a tax/property record; a facility is an operational location. They are not interchangeable.
- A single parcel can contain multiple buildings, tenants, or facilities.
- A large warehouse facility may span multiple parcels.
- Parcel owner, building owner, landlord, tenant, operator, and brand can be different organizations. Do not collapse them into one company field.
- The existing MVP company/facility design should be extended with an explicit relationship role when the database is implemented: OWNER, LANDLORD, TENANT, OPERATOR, or BRAND, where evidence supports it.
- A parcel match is a research lead until confirmed. Match confidence is not the same as verification.
- Every verified facility claim should retain its source URL, access date, and the exact facts supported.
- Keep source licensing and commercial permission status separate from factual verification.

## Recommended match statuses

- `UNMATCHED` — no candidate facility identified.
- `POSSIBLE_MATCH` — address or name resembles a facility record.
- `MATCH_REVIEW_REQUIRED` — potential match has conflicting or incomplete evidence.
- `MATCH_CONFIRMED` — parcel-to-facility relationship supported by evidence.
- `NOT_A_FACILITY` — parcel reviewed and excluded.

## Recommended data-quality statuses

- `NEW`
- `VALIDATED`
- `WARNING`
- `REJECTED`
- `SUPERSEDED`

## Future database implementation

The CSV starter kit is an interim import and learning environment. It is not a production database. When the database is implemented, preserve these layers as separate tables or equivalent data objects. GitHub stores schemas, mapping files, documentation, and safe sample data; it is not the live transactional database.
