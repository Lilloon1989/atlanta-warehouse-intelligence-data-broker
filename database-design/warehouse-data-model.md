# Warehouse Intelligence Data Model

## Entity relationships

The first version uses three connected tables:

```mermaid
erDiagram
    WAREHOUSE_COMPANIES ||--o{ WAREHOUSE_FACILITIES : "associated with"
    WAREHOUSE_FACILITIES ||--o{ WAREHOUSE_FACILITY_SOURCES : "documented by"

    WAREHOUSE_COMPANIES {
        INTEGER COMPANY_ID PK
        VARCHAR COMPANY_NAME
        VARCHAR COMPANY_WEBSITE
        DATE CREATED_DATE
        DATE LAST_VERIFIED_DATE
    }

    WAREHOUSE_FACILITIES {
        INTEGER FACILITY_ID PK
        INTEGER COMPANY_ID FK
        VARCHAR FACILITY_ADDRESS
        VARCHAR CITY
        VARCHAR COUNTY
        CHAR STATE
        VARCHAR ZIP_CODE
        VARCHAR FACILITY_TYPE
        INTEGER SQUARE_FOOTAGE
        VARCHAR FACILITY_STATUS
        DATE CREATED_DATE
        DATE LAST_VERIFIED_DATE
    }

    WAREHOUSE_FACILITY_SOURCES {
        INTEGER SOURCE_ID PK
        INTEGER FACILITY_ID FK
        VARCHAR SOURCE_TYPE
        VARCHAR SOURCE_URL
        DATE DATE_ACCESSED
        VARCHAR INFORMATION_SUPPORTED
    }
```

## Relationship rules

- One company can be associated with multiple facilities.
- Each facility record links to one company through `COMPANY_ID`.
- One facility can have multiple source records.
- Each source record links to one facility through `FACILITY_ID`.
- A facility must have at least one credible source record before it is published in the customer-facing directory.
- A company associated with a facility is not necessarily the legal owner of the building. This first version records the company associated with or operating the facility; legal property ownership is outside the MVP scope.

## Data quality and publication

- Do not create duplicate company records simply because the company operates multiple sites.
- Treat possible duplicate facilities as review candidates. Address, city, ZIP code, and suite/unit details should be checked together; do not rely on address alone as a universal unique key.
- Use `UNKNOWN` when operating status cannot be reliably confirmed.
- Leave square footage blank when it is unavailable or unsupported.
- If sources conflict, investigate and withhold the disputed fact from confirmed customer-facing data until resolved.
- Record direct source URLs and the date each source was accessed.
- Review source terms and licensing before commercial reuse or redistribution.

## Scope note

This is the logical MVP data model, not a deployed database. GitHub stores the design documentation and version-controlled project files. The operational SQL database will run separately.
