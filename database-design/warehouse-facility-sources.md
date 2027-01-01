# Warehouse Facility Sources Table — Database Design

## 1. Purpose

This table stores the sources used to support information about warehouse facilities. A facility can have multiple source records, and each source record belongs to one facility.

## 2. Proposed Table Name

`WAREHOUSE_FACILITY_SOURCES`

## 3. Proposed Columns

| Column | Proposed data type | Key | Purpose |
|---|---|---|---|
| SOURCE_ID | INTEGER (automatically generated) | Primary Key | Unique identifier for each source record |
| FACILITY_ID | INTEGER | Foreign Key | Facility supported by this source |
| SOURCE_TYPE | VARCHAR(50) | — | Category describing the source |
| SOURCE_URL | VARCHAR(500) | — | Web address of the source |
| DATE_ACCESSED | DATE | — | Date the source was accessed |
| INFORMATION_SUPPORTED | VARCHAR(500) | — | Short description of the facts supported by this source |

These are proposed fields and data types for review; they are not yet implemented.

## 4. Approved Source Type Categories

- `OFFICIAL_COMPANY_WEBSITE`
- `GOVERNMENT_RECORD`
- `COMMERCIAL_REAL_ESTATE_LISTING`
- `NEWS_ARTICLE`
- `OTHER`

Use the category that best describes the source. Do not treat a source category alone as proof that every fact on the page is accurate.

## 5. Relationships

- Each source record has its own `SOURCE_ID`.
- `FACILITY_ID` links the source record to `WAREHOUSE_FACILITIES`.
- One facility can have multiple source records.
- Each source record supports one facility; the same URL may be recorded separately for another facility if it supports that facility too.

## 6. Data Quality and Responsible Use

- Record the date the source was accessed.
- Describe which information the source supports, such as address, facility type, operating status, or square footage.
- Prefer official company websites and authoritative public records where possible.
- Check source terms and reuse permissions before commercial redistribution. Publicly accessible does not automatically mean unrestricted for resale.
- Do not use confidential employer information or proprietary warehouse records.

## 7. Open Design Decisions

- Confirm whether the proposed columns and data types are appropriate.
- `DATE_ACCESSED` is approved. It records the date the source was accessed during research. If the source is checked again later, update the date or retain a separate history record if we add source-history tracking.
- Decide whether one source record should be allowed to support multiple facilities, or whether separate facility-source records are clearer for reporting.

## 8. Status

**Initial design documented.** The use of multiple source records per facility and the `SOURCE_TYPE` category approach were approved. Column details remain proposals pending review. SQL implementation has not started.
