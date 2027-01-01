# Warehouse Companies Table — Database Design

## 1. Purpose

The Warehouse Companies table stores one record for each company represented in the warehouse intelligence database. It provides the company identity that can be associated with one or more warehouse facilities.

## 2. Table Name

`WAREHOUSE_COMPANIES`

## 3. Proposed Columns

| Column | Data type | Key | Purpose |
|---|---|---|---|
| COMPANY_ID | INTEGER | Primary Key | Unique identifier for each company |
| COMPANY_NAME | VARCHAR | — | Company's name |
| COMPANY_WEBSITE | VARCHAR | — | Company's official website |
| CREATED_DATE | DATE | — | Date the company record was created |
| LAST_VERIFIED_DATE | DATE | — | Date the company information was last checked |

**Note:** The maximum length for VARCHAR columns and the method for assigning integer IDs have not yet been selected. Those decisions will be made before implementation.

## 4. Key and Uniqueness Rules

- `COMPANY_ID` is the primary key and must be unique.
- `COMPANY_NAME` is not required to be unique. Different businesses may have similar or identical names.
- A company's ID remains the same when additional facilities belonging to that company are recorded.

## 5. Company-to-Facility Relationship

A company may be associated with multiple warehouse facilities.

Each physical warehouse location will receive its own `FACILITY_ID`. The facility record will also contain a `COMPANY_ID` reference to associate it with the relevant company.

- `COMPANY_ID` identifies the company.
- `FACILITY_ID` identifies an individual physical facility.

The facility ID does not identify the building owner. The company operating a facility and the legal owner of the property may be different organizations. If that distinction is useful to customers, ownership and operation will be modeled separately in a later design decision.

## 6. Date Fields

- `CREATED_DATE` records when the company record was added to the database.
- `LAST_VERIFIED_DATE` records the most recent date the company information was checked.

Facility details may need their own verification dates because different locations can be checked at different times.

## 7. Open Design Decisions

Before SQL implementation, confirm:

- Maximum lengths for the VARCHAR columns.
- How integer company IDs will be assigned.
- Whether company records need a separate source or verification-history table.
- Whether ownership and facility operation should be represented as separate relationships.

## 8. Status

**Initial design documented.** SQL implementation has not started.
