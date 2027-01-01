# Canonical Data Dictionary — Parcel and Facility Discovery

## Parcel staging

| Canonical field | Type | Required | Meaning / rule |
|---|---|---:|---|
| PARCEL_ID | VARCHAR / text | Yes | Source parcel identifier; preserve punctuation and leading zeros. |
| SITE_ADDRESS | VARCHAR / text | Recommended | Physical property address, not mailing address. |
| CITY | VARCHAR / text | Recommended | Situs city. |
| COUNTY | VARCHAR / text | Yes | County name. |
| STATE | CHAR(2) | Yes | Two-character state code. |
| ZIP_CODE | VARCHAR / text | Recommended | Preserve as text. |
| PARCEL_OWNER_NAME | VARCHAR / text | No | Owner in property source; never assume operator. |
| LAND_ACRES | DECIMAL | No | Parcel land area. |
| BUILDING_SQFT | INTEGER | No | Source-reported building area; keep source meaning and scope. |
| YEAR_BUILT | INTEGER | No | Source-reported year built. |
| ZONING_CODE | VARCHAR / text | No | Zoning code; not proof of actual use. |
| LAND_USE_CODE | VARCHAR / text | No | Source use code. |
| LAND_USE_DESCRIPTION | VARCHAR / text | No | Source land-use description. |
| STRUCTURE_TYPE | VARCHAR / text | No | Source structure type. |
| ASSESSED_VALUE | DECIMAL | No | Assessed value; not a sale price. |
| APPRAISED_VALUE | DECIMAL | No | Appraised value; retain provider meaning. |
| LAST_SALE_DATE | DATE | No | Source sale date. |
| LAST_SALE_PRICE | DECIMAL | No | Historical sale price. |
| SOURCE_DATASET_ID | VARCHAR / text | Yes | Dataset registry key. |
| IMPORT_BATCH_ID | VARCHAR / text | Yes | Unique import event. |
| SOURCE_ROW_ID | VARCHAR / text | Yes | Original source row identifier if available. |
| IMPORTED_AT | TIMESTAMP | Yes | Time the project imported the row. |

## Parcel-to-facility match

| Field | Meaning |
|---|---|
| MATCH_ID | Unique match record ID. |
| PARCEL_ID | Parcel being evaluated. |
| FACILITY_ID | Facility being linked, if one exists. |
| MATCH_STATUS | UNMATCHED, POSSIBLE_MATCH, MATCH_REVIEW_REQUIRED, MATCH_CONFIRMED, NOT_A_FACILITY. |
| MATCH_METHOD | Exact address, normalized address, geospatial overlap, company source, manual review, or other documented method. |
| MATCH_CONFIDENCE | Internal numeric score; not a probability unless calibrated. |
| MATCH_EVIDENCE | Short explanation and source references. |
| REVIEWED_BY | Researcher or process identity. |
| REVIEWED_DATE | Date of review. |

## Dataset import batch

| Field | Meaning |
|---|---|
| IMPORT_BATCH_ID | Unique import event identifier. |
| DATASET_ID | Registry identifier. |
| SOURCE_UPDATED_DATE | Provider's dataset update date, if known. |
| EXTRACTED_AT | When the source was downloaded or queried. |
| IMPORTED_AT | When the file entered the project. |
| SOURCE_FILE_NAME | Original source filename or API snapshot name. |
| ROW_COUNT | Number of source rows captured. |
| IMPORT_STATUS | NEW, VALIDATED, WARNING, REJECTED, or SUPERSEDED. |
| TERMS_REVIEW_STATUS | NOT_REVIEWED, APPROVED, CONDITIONAL, RESTRICTED, or NOT_PERMITTED. |

## Critical distinctions

- Property owner is not the same as warehouse operator.
- Parcel area is not building area.
- Building area is not necessarily warehouse area.
- Zoning is not proof of current facility use.
- A candidate parcel is not a verified warehouse facility.
- A high match score does not replace source evidence or human review.
- A record can be factually verified but not cleared for commercial redistribution.
