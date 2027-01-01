# Warehouse Facility Sources Table — Database Design

## 1. Purpose

This table records the public sources used to support facts about warehouse facilities. A facility can have multiple source records. Each source record is linked to one facility.

## 2. Table Name

`WAREHOUSE_FACILITY_SOURCES`

## 3. MVP Columns

| Column | Data type | Key | Purpose |
|---|---|---|---|
| SOURCE_ID | INTEGER (automatically generated) | Primary Key | Unique identifier for each source record |
| FACILITY_ID | INTEGER | Foreign Key | Links the source to one facility |
| SOURCE_TYPE | VARCHAR(50) | — | Category describing the source |
| SOURCE_URL | VARCHAR(500) | — | Direct URL of the page or record used |
| DATE_ACCESSED | DATE | — | Date the source was last accessed during research |
| INFORMATION_SUPPORTED | VARCHAR(500) | — | Facts supported by the source, such as address, status, or square footage |

These fields are the recommended first version. The database implementation will determine the exact syntax for automatic ID generation and any platform-specific constraints.

## 4. Source Type Categories

Use one of these standardized categories:

- `OFFICIAL_COMPANY_WEBSITE`
- `GOVERNMENT_RECORD`
- `COMMERCIAL_REAL_ESTATE_LISTING`
- `NEWS_ARTICLE`
- `PUBLIC_DATASET`
- `OTHER`

The category describes the source's origin; it does not automatically certify the accuracy of every fact on the page.

## 5. Relationship and Recording Rules

- `SOURCE_ID` is unique and automatically generated.
- `FACILITY_ID` references `WAREHOUSE_FACILITIES.FACILITY_ID`.
- One facility can have multiple source records.
- Each source record is associated with one facility. If one webpage supports multiple facilities, create a separate source record for each facility.
- Store the direct page URL, not just the website's home page, whenever possible.
- `INFORMATION_SUPPORTED` must identify which facility facts the source supports.
- Every facility must have at least one source record before it is published as a researched directory entry. This rule will be checked by the data-entry/review process.

## 6. Verification and Data Quality

- `DATE_ACCESSED` records the date the source was checked. Update it when the source is checked again.
- `WAREHOUSE_FACILITIES.LAST_VERIFIED_DATE` records the latest date the facility record as a whole was reviewed.
- Do not use a source to support a fact it does not contain.
- Prefer official company pages and authoritative government records for company identity, address, and operating status. Use property listings for property details such as advertised square footage, while labeling the source appropriately.
- If sources conflict, do not silently choose one. Recheck the information, document the conflict in the review notes, and avoid presenting the disputed fact as confirmed until resolved.
- Check source terms and reuse permissions before commercial redistribution. Publicly accessible does not automatically mean unrestricted for resale.
- Never include confidential employer information or proprietary warehouse records.

## 7. Deferred Features

The first version will not maintain a full audit trail of every historical source change. If customers later need historical evidence, add a source-verification history table rather than overwriting past events.

## 8. Status

**MVP design recommended and documented.** Multiple sources per facility, source categories, access dates, and a description of supported facts are included. SQL implementation has not started.
