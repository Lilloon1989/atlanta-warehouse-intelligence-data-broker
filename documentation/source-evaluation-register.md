# Source Evaluation Register

## Purpose
Use this register before collecting or redistributing data for the Atlanta Warehouse Intelligence product. A source is not approved merely because it is publicly viewable. Review terms for the exact dataset, website, API, or record source before using it commercially.

## Current source assessments

| Source family | Potential role | Initial decision | Reason / required action |
|---|---|---|---|
| U.S. Census County Business Patterns (CBP) | County/ZIP-level market sizing and industry context | **Aggregate context only; do not use to identify individual facilities** | CBP publishes statistical counts and employment/payroll measures and applies disclosure protections. Its API terms prohibit using Census data alone or combined with other data to identify a business or establishment. Keep it separate from facility-level lead generation. |
| Data.gov catalog | Discover datasets and their publishing agencies | **Discovery only; review each underlying dataset** | Data.gov is a metadata catalog, not the owner of all linked data. Federal and non-federal datasets can have different terms. Review each dataset's Access and Use Information and contact the publisher if unclear. |
| SAM.gov entity data | Possible supplementary company identity research | **Do not use as a bulk commercial lead source** | SAM.gov terms identify D&B-supplied data and restrict commercial/resale/marketing use for much of that data. D&B Open Data also has attribution and no-bulk-sharing restrictions. Avoid using SAM.gov extracts to build a substitute business directory. |
| Official company websites | Confirm company identity, facility addresses, and company-published facility details | **Conditional; review site terms and access rules** | Use direct pages and manual verification. Public visibility does not automatically grant bulk extraction or redistribution rights. |
| County/city property and tax records | Confirm parcel/location or property characteristics | **Conditional; review each county's terms and record limitations** | Determine whether records are public, whether bulk access is allowed, and whether reuse or redistribution has restrictions. Parcel ownership is not proof of facility operator. |
| Commercial real estate listings | Supporting evidence for advertised property size/type/status | **Conditional; do not republish listing content without permission** | Listing terms may restrict scraping, copying, or redistribution. Treat square footage as advertised information and retain a source reference; independently verify before customer-facing use. |
| News articles and press releases | Evidence of openings, closures, expansions, and announced facilities | **Conditional; facts/reference only unless reuse is authorized** | Do not copy article text or images. Record the URL, publication date, access date, and fact supported. Seek corroboration for current operating status. |
| FMCSA SAFER | Supplementary research on motor carriers and transportation businesses | **Not a warehouse directory; review terms before reuse** | Carrier registration does not establish that a company operates a warehouse at a given address. Use only as a separate supplementary research lead if relevant. |

## Source approval statuses
- **APPROVED** — terms and permissions have been reviewed for the specific intended use, including commercial display and redistribution.
- **CONDITIONAL** — may be used for limited verification or research, but a permission, attribution, access, or redistribution question remains.
- **RESTRICTED** — terms prohibit the intended commercial use or bulk redistribution.
- **NOT_REVIEWED** — no permission conclusion has been reached.

Do not treat a source as approved until the exact terms are recorded.

## Review record template

| Field | What to record |
|---|---|
| Source name | Exact dataset, website, API, or record system |
| Publisher/operator | Government agency or private organization |
| Source URL | Direct terms page and data page |
| Intended use | Discovery, verification, aggregate analysis, customer display, redistribution |
| Commercial use | Allowed / prohibited / unclear |
| Bulk access | Allowed / prohibited / unclear |
| Redistribution | Allowed / prohibited / unclear |
| Attribution | Required wording or none stated |
| Scraping/API rules | Limits, robots rules, API terms, or manual-only restrictions |
| Review date | Date terms were checked |
| Decision | APPROVED / CONDITIONAL / RESTRICTED / NOT_REVIEWED |
| Notes | Restrictions and follow-up needed |

## Important operating rules
1. Review the publisher's current terms, not just a search result or third-party summary.
2. Separate permission to view or download data from permission to sell, display, or redistribute it.
3. Do not scrape websites or bypass access controls, rate limits, paywalls, or technical restrictions.
4. Do not combine protected statistical data with other sources to identify an establishment where source terms prohibit that use.
5. Keep a source URL and access date for each facility fact.
6. When permission is unclear, do not publish or sell the affected data until clarified.
7. This register is an operational screening tool, not legal advice. Obtain qualified legal guidance for material licensing uncertainty.

## Official references reviewed
- [Census Bureau API Terms of Service](https://www.census.gov/data/developers/about/terms-of-service.html)
- [Census County Business Patterns overview](https://www.census.gov/programs-surveys/cbp/about.html)
- [Data.gov — data permissions and licensing guidance](https://data.gov/contact/)
- [SAM.gov Terms of Use](https://alpha.sam.gov/about/terms-of-use)
