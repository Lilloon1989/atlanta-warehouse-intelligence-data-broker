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
3. **Facility Sources** — multiple source records for each facility, including source category, URL, access date, and facts supported.

## Initial Data Model

- One company can be associated with many facilities.
- Each facility belongs to one company record in the initial version.
- Each facility can have multiple source records.
- A source record identifies the facility it supports and the facts supported by that source.
- A facility is not published as a researched directory entry until it has at least one source record.

See the detailed designs in `database-design/`:

- [Warehouse data model and relationship diagram](database-design/warehouse-data-model.md)
- [Data dictionary](database-design/data-dictionary.md)
- [Warehouse companies](database-design/warehouse-companies.md)
- [Warehouse facilities](database-design/warehouse-facilities.md)
- [Facility sources](database-design/warehouse-facility-sources.md)
- [Source evaluation register](documentation/source-evaluation-register.md)
- [Facility research and verification procedure](documentation/facility-research-procedure.md)

## Repository Structure

| Folder or file | Purpose |
|---|---|
| `README.md` | Project overview, scope, and progress |
| `database-design/` | Table definitions and relationship documentation |
| `documentation/` | Research methods, data dictionary, and project notes |
| `data/` | Candidate research queues and permitted sample or published datasets; no confidential data |
| `sql/` | Database scripts after the design is reviewed |

## Data Quality and Responsible Use

- Prefer official company and government sources.
- Record source URLs, source categories, access dates, and which facts each source supports.
- Mark operating status as unknown when reliable evidence is unavailable.
- Leave square footage blank when it cannot be verified.
- Investigate conflicting sources instead of silently choosing one.
- Review source terms and licensing before commercial reuse or redistribution. Public accessibility does not automatically grant resale rights.
- Do not include confidential employer information, personal data, credentials, or proprietary operational records.

## Current Status

**Phase 1 — MVP database design and research controls**

- [x] Create project repository.
- [x] Document Warehouse Companies table and initial field choices.
- [x] Document Warehouse Facilities table and company relationship.
- [x] Define facility status and unknown-data rules.
- [x] Design multiple source records per facility.
- [x] Define source categories, access date, and supported-facts description.
- [x] Add a relationship diagram for the three-table MVP model.
- [x] Add a data dictionary with field meanings and validation rules.
- [x] Pull an initial 10-candidate facility research queue for Clayton County.
- [ ] Verify candidate company-facility relationships, current status, and source permissions.
- [ ] Review the complete data model before SQL implementation.
- [x] Create source evaluation register and initial source-use screening.
- [x] Document facility research and verification procedure.
- [ ] Complete source-specific commercial permission reviews before using any source in the product.
- [ ] Implement and test the database.

## Technology

The repository stores project documentation and database development files. GitHub is not the live database. Database implementation will be handled separately in a database environment.

## Project Approach

Build a useful minimum viable dataset first. Define the business purpose, document the data model, validate source permissions, implement and test the database, then collect a small verified pilot dataset before expanding coverage or adding advanced features.
