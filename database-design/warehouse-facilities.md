# Warehouse Facilities Table — Database Design

## 1. Purpose

The Warehouse Facilities table stores information about individual physical warehouse locations. A company can be associated with multiple facilities.

## 2. Proposed Table Name

`WAREHOUSE_FACILITIES`

## 3. Proposed Columns

These columns are an initial proposal and remain open for review before SQL implementation.

| Column | Proposed data type | Key | Purpose |
|---|---|---|---|
| FACILITY_ID | INTEGER | Primary Key | Unique identifier for each physical facility |
| COMPANY_ID | INTEGER | Foreign Key | Connects the facility to a record in WAREHOUSE_COMPANIES |
| FACILITY_ADDRESS | VARCHAR(200) | — | Street address |
| CITY | VARCHAR(100) | — | City |
| COUNTY | VARCHAR(100) | — | County |
| STATE | CHAR(2) | — | Two-letter state abbreviation |
| ZIP_CODE | VARCHAR(10) | — | ZIP code, including possible ZIP+4 format |
| FACILITY_TYPE | VARCHAR(50) | — | Warehouse, distribution center, fulfillment center, cold storage, etc. |
| SQUARE_FOOTAGE | INTEGER | — | Approximate facility size in square feet, when publicly available |
| FACILITY_STATUS | VARCHAR(20) | — | Operating status |
| CREATED_DATE | DATE | — | Date the facility record was created |
| LAST_VERIFIED_DATE | DATE | — | Date the facility information was last checked |

## 4. Facility Status

The database will track a facility's operating status using these values:

- `ACTIVE` — operating
- `TEMPORARILY_CLOSED` — temporarily not operating
- `PERMANENTLY_CLOSED` — no longer operating
- `UNKNOWN` — current status has not been confirmed

Status should be based on a reliable source and updated when new evidence is found. A facility with an unknown status should not be presented as confirmed active.

## 5. Company-to-Facility Relationship

- `FACILITY_ID` identifies one physical facility.
- `COMPANY_ID` links the facility to the company record in `WAREHOUSE_COMPANIES`.
- One company may be linked to multiple facilities.
- The company operating a facility may not be the legal owner of the property. Ownership can be modeled separately if it becomes valuable to customers.

## 6. Data Quality

- Keep ZIP codes as text so leading zeros are preserved.
- Square footage may be unknown; do not invent or estimate it without clearly labeling the estimate and its source.
- Record a source and verification date for facility details as the data collection process is finalized.
- Do not use confidential employer information or proprietary warehouse records.

## 7. Open Design Decisions

- Confirm or revise the proposed columns and data types.
- Decide whether `FACILITY_ID` should be automatically generated, like `COMPANY_ID`.
- Decide how sources and verification history will be stored.
- Decide whether to track the facility operator and property owner separately.

## 8. Status

**Initial draft documented.** The operating-status categories were approved for inclusion. The remaining columns and implementation details are proposals pending review. SQL implementation has not started.
