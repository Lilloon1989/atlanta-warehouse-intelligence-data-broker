# Warehouse Intelligence Data Dictionary

This dictionary defines the first-version fields for the Atlanta warehouse intelligence database. It is a logical design; implementation details may be adjusted to match the selected database platform.

**Key:** PK = primary key; FK = foreign key.  
**Nullability:** Required = expected for a valid record; Optional = may be blank when genuinely unavailable.

## WAREHOUSE_COMPANIES

| Column | Suggested type | Key | Nullability | Meaning and rules |
|---|---|---|---|---|
| COMPANY_ID | INTEGER | PK | Required | Automatically assigned unique identifier for the company record. |
| COMPANY_NAME | VARCHAR(100) | — | Required | Organization name associated with one or more warehouse facilities. Do not assume the name is globally unique. |
| COMPANY_WEBSITE | VARCHAR(250) | — | Optional | Official company website when verified. |
| CREATED_DATE | DATE | — | Required | Date the company record was created. |
| LAST_VERIFIED_DATE | DATE | — | Required | Most recent date the company information was reviewed. |

## WAREHOUSE_FACILITIES

| Column | Suggested type | Key | Nullability | Meaning and rules |
|---|---|---|---|---|
| FACILITY_ID | INTEGER | PK | Required | Automatically assigned unique identifier for a physical facility record. |
| COMPANY_ID | INTEGER | FK | Required | Links to the associated company in WAREHOUSE_COMPANIES. Must reference an existing company. |
| FACILITY_ADDRESS | VARCHAR(200) | — | Required for publication | Street address of the facility. Capture suite or unit details when available. |
| CITY | VARCHAR(100) | — | Required for publication | City where the facility is located. |
| COUNTY | VARCHAR(100) | — | Required for publication | Georgia county where the facility is located; use a consistent county naming convention. |
| STATE | CHAR(2) | — | Required for publication | Two-character state abbreviation. Initial project scope is Georgia. |
| ZIP_CODE | VARCHAR(10) | — | Required for publication | ZIP or ZIP+4 stored as text to preserve leading zeros and formatting. |
| FACILITY_TYPE | VARCHAR(50) | — | Required | Standardized facility category, such as WAREHOUSE, DISTRIBUTION_CENTER, FULFILLMENT_CENTER, or COLD_STORAGE. |
| SQUARE_FOOTAGE | INTEGER | — | Optional | Reported building/facility area only when supported by a reliable source. Do not estimate or invent. |
| FACILITY_STATUS | VARCHAR(20) | — | Required | Controlled value: ACTIVE, TEMPORARILY_CLOSED, PERMANENTLY_CLOSED, or UNKNOWN. Use UNKNOWN when status cannot be confirmed. |
| CREATED_DATE | DATE | — | Required | Date the facility record was created. |
| LAST_VERIFIED_DATE | DATE | — | Required | Most recent date the facility's key information was reviewed. |

## WAREHOUSE_FACILITY_SOURCES

| Column | Suggested type | Key | Nullability | Meaning and rules |
|---|---|---|---|---|
| SOURCE_ID | INTEGER | PK | Required | Automatically assigned unique identifier for the source record. |
| FACILITY_ID | INTEGER | FK | Required | Links to the facility supported by this source. Must reference an existing facility. |
| SOURCE_TYPE | VARCHAR(50) | — | Required | Controlled category: OFFICIAL_COMPANY_WEBSITE, GOVERNMENT_RECORD, COMMERCIAL_REAL_ESTATE_LISTING, NEWS_ARTICLE, PUBLIC_DATASET, or OTHER. |
| SOURCE_URL | VARCHAR(500) | — | Required | Direct URL to the page or record used, whenever possible. |
| DATE_ACCESSED | DATE | — | Required | Date the source was accessed or checked. |
| INFORMATION_SUPPORTED | VARCHAR(500) | — | Required | Briefly identify the facts supported by this source, such as address, facility type, operating status, or square footage. |

## Validation and operating rules

1. Primary keys must be unique and automatically assigned by the database.
2. Foreign keys must point to existing parent records.
3. A company may have multiple facility records; a facility belongs to one company record in this MVP model.
4. A facility may have multiple source records. If one source supports multiple facilities, create a separate source record for each facility.
5. Every facility needs at least one source record before it is published. This is a publication/workflow rule and may require application logic or a review process; it is not guaranteed merely by the foreign key.
6. Possible duplicate facilities should be reviewed using address, city, ZIP code, and suite/unit information. Do not impose a simplistic address-only uniqueness rule.
7. Dates should reflect actual creation and verification activity. Do not backdate a verification that did not occur.
8. Public availability does not automatically grant commercial redistribution rights. Check source licensing and terms before using data in a paid product.
9. Never include confidential employer information or proprietary warehouse records.

## Design boundaries

- COMPANY_ID identifies the organization associated with or operating the facility; it does not assert legal building ownership.
- Property-owner identity and separate operator/tenant relationships are deferred until customer demand justifies that complexity.
- Full historical source-change tracking is deferred. The current model records source access and the latest overall verification date.
- GitHub is the version-controlled home for this documentation and project files, not the live SQL database itself.
