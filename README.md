# Atlanta Warehouse Intelligence Data Broker

A data product project focused on building a structured, verifiable directory of warehouse and distribution facilities across the Atlanta metropolitan area.

## Project Goal

Develop a useful warehouse intelligence dataset that can support research and business decisions for organizations such as:

- Logistics and third-party logistics (3PL) providers
- Staffing and recruiting agencies
- Commercial real estate professionals
- Warehouse technology vendors
- Supply-chain consultants

## Initial Geographic Scope

The initial research area is the Atlanta metropolitan region. The counties under consideration are:

- Fulton
- Clayton
- Cobb
- Douglas
- Coweta
- Henry
- Gwinnett

The geographic scope may be refined as the dataset and customer needs become clearer.

## Planned Data Domains

1. **Warehouse Companies** — company identity and official web presence.
2. **Warehouse Facilities** — individual physical warehouse and distribution locations.
3. **Data Sources** — where each fact was obtained.
4. **Verification History** — when records were checked and what was confirmed.

## Repository Structure

| Folder or file | Purpose |
|---|---|
| `README.md` | Project overview, scope, and progress |
| `database-design/` | Table definitions and relationship documentation |
| `documentation/` | Research methods, data dictionary, and project notes |
| `data/` | Permitted sample or published datasets; no confidential data |
| `sql/` | Database scripts after the design is reviewed |

## Data Quality and Responsible Use

- Prefer official company and government sources.
- Record source URLs and verification dates.
- Distinguish verified facility facts from estimates or unconfirmed information.
- Review source terms and licensing before commercial reuse or redistribution.
- Do not include confidential employer information, personal data, credentials, or proprietary operational records.

## Current Status

**Phase 1 — Database planning**

- [x] Create project repository.
- [x] Document initial Warehouse Companies table design.
- [ ] Review and finalize Warehouse Companies table design.
- [ ] Design Warehouse Facilities table.
- [ ] Define company-to-facility relationships.
- [ ] Document data sources and verification rules.
- [ ] Review the design before writing SQL.

## Technology

The repository stores project documentation and database development files. GitHub is not the live database. Database implementation will be handled separately in a database environment.

## Project Approach

This project is being developed incrementally: define the business purpose, design the data model, document decisions, validate data sources, and then implement and test the database.
