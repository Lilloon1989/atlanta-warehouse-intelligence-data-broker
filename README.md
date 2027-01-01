# Atlanta Warehouse Intelligence Data Broker

A data product project focused on building a structured, verifiable directory of warehouse and distribution facilities across the Atlanta metropolitan area.

## Project Goal

Develop a warehouse intelligence dataset for logistics/3PL providers, staffing and recruiting agencies, commercial real estate professionals, warehouse technology vendors, and supply-chain consultants.

## Plug-and-Play Data Platform

The project is being designed so new parcel, property, business, and facility datasets can be connected through a dataset registry and field-mapping layer. New sources should map into consistent staging fields instead of forcing a redesign every time.

**Start here:**
1. [Plug-and-play dataset ingestion guide](documentation/plug-and-play-dataset-ingestion.md)
2. [Data platform architecture](documentation/data-platform-architecture.md)
3. [Canonical data dictionary](documentation/canonical-data-dictionary.md)
4. [Dataset registry](config/dataset_registry.csv)
5. [Clayton parcel field mapping](config/field_mapping_clayton_arcgis.csv)

### Synthetic Clayton parcel starter kit

These files imitate the shape of Clayton County parcel data for learning and pipeline testing. **Every row, parcel ID, owner, address, and property value is fictional. Do not use them as real property records or sell them.**

- [Synthetic raw parcel file](data/synthetic/clayton_parcels_raw_synthetic.csv)
- [Normalized staging file](data/staging/clayton_parcels_staging_synthetic.csv)
- [Synthetic warehouse candidate queue](data/staging/warehouse_candidate_queue_synthetic.csv)

The raw sample uses field names exposed in Clayton County's parcel GIS service, including `PARCELID`, `SITEADDRES`, `SITECITY`, `SITEZIP5`, `OWNERNME`, `ACERAGE`, `SQRFT`, `ZONE`, `LANDUSEC`, and `LANDUSED`. The county's current parcel layer exposes additional fields and geometry. See the [official parcel layer schema](https://gis.claytoncountyga.gov/server/rest/services/TYLER/Tyler_Basemap/FeatureServer/17). The County's GIS page lists a parcel feature-class fee; verify current access terms and commercial-use permissions before production ingestion.

## Data Model

- One company can be associated with many facilities.
- A facility can have multiple evidence/source records.
- Parcels and facilities are separate entities: one parcel may contain multiple facilities, and one facility may span multiple parcels.
- Parcel owner, landlord, tenant, operator, and brand may be different organizations.
- Parcel data is used for discovery and property context, not as proof that a warehouse is currently operating.
- A candidate parcel is not a verified warehouse facility.

See [warehouse data model](database-design/warehouse-data-model.md) and [platform architecture](documentation/data-platform-architecture.md).

## Repository Structure

| Folder | Purpose |
|---|---|
| `database-design/` | Company, facility, source and relationship designs |
| `config/` | Dataset registry and source-to-canonical field mappings |
| `data/synthetic/` | Clearly labeled fictional source-shaped test data |
| `data/staging/` | Standardized rows and candidate review queues |
| `data/` | Research logs and candidate lists |
| `documentation/` | Ingestion guide, architecture, data dictionaries, research and source-use controls |
| `sql/` | Database scripts after the design is reviewed |

## Data Quality and Responsible Use

- Preserve original source files unchanged in a raw landing area for each import batch.
- Record source URLs, dataset dates, extraction dates, import batches, and field mappings.
- Preserve parcel IDs and ZIP codes as text.
- Never assume parcel owner is the warehouse operator.
- Zoning and land-use categories are discovery clues, not proof of current operations.
- Keep unknown values blank/unknown rather than inventing them.
- Review source terms and licensing before commercial reuse or redistribution. Public accessibility does not automatically grant resale rights.
- Do not include confidential employer information, personal data, credentials, or proprietary operational records.

## Current Status

**Phase 1 — Data model and research controls**
- [x] Company, facility, and source table designs.
- [x] Facility status and evidence rules.
- [x] Source evaluation register and facility research procedure.
- [x] Clayton County candidate research queue and initial BGDC/STG verification logs.

**Phase 2 — Plug-and-play dataset foundation**
- [x] Synthetic Clayton-style raw parcel dataset.
- [x] Canonical parcel staging sample.
- [x] Synthetic warehouse candidate review queue.
- [x] Dataset registry template.
- [x] Clayton ArcGIS field mapping template.
- [x] Ingestion guide, architecture, and canonical data dictionary.
- [ ] Validate the starter kit against an authorized real parcel extract.
- [ ] Build repeatable import and quality-check automation.
- [ ] Review source licenses and commercial permissions before customer use.

**Phase 3 — Database implementation**
- [ ] Finalize the production entity model, including parcel/facility and company-role relationships.
- [ ] Implement database tables and import process.
- [ ] Test repeatable updates and duplicate handling.

## Technology

GitHub stores documentation, mappings, safe sample data, and versioned project assets. It is not the live transactional database. The database will be implemented separately. CSV files are the interim plug-and-play exchange format.

## Project Approach

Start with synthetic data to test the structure, validate the process using an authorized real source extract, then build the database and scale only sources whose terms permit the intended use.
