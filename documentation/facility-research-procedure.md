# Facility Research and Verification Procedure

## Purpose
This procedure standardizes how candidate warehouse and distribution facilities are researched before they enter the customer-facing dataset.

## 1. Research one facility at a time
For each candidate facility:
1. Identify the company associated with or operating the location. Do not assume it is the legal property owner.
2. Locate a direct source page that supports the facility address or its relationship to the company.
3. Check whether the source is approved for the intended commercial use in the Source Evaluation Register.
4. Capture the exact address, city, county, state, ZIP code, and facility type only when supported.
5. Check for reliable evidence of current operating status. If status is not clear, use UNKNOWN.
6. Record square footage only when a reliable source explicitly supports it. Otherwise leave it blank.
7. Record the source URL, source type, date accessed, and facts supported.
8. Check for possible duplicate facilities before assigning a new record.
9. Have the record pass the publication checklist before release.

## 2. Evidence quality
Use these internal evidence levels during review. They are research labels, not additional database columns in the MVP.
- **Strong** — current official company facility page, authoritative government record, or direct company announcement that supports the exact fact.
- **Moderate** — reputable commercial property listing, established industry publication, or local news report with a clear facility reference.
- **Weak** — old directory entry, search snippet, user-generated listing, map pin without supporting details, or indirect reference.

Weak evidence may generate a research lead but must not be the sole basis for publishing a facility as confirmed or active.

## 3. Fact-by-fact verification

| Fact | Minimum evidence approach |
|---|---|
| Company identity | Official company website or authoritative company record |
| Facility address | Direct facility page, company announcement, authoritative property/parcel record, or corroborated reputable source |
| Company-facility relationship | Company source or reliable evidence explicitly connecting the company to the location |
| Facility type | Source explicitly describing the site or its function |
| Operating status | Recent official evidence or multiple credible, current sources |
| Square footage | Explicit figure from a reliable property, company, or public record source; retain whether advertised or independently verified |

A parcel owner record does not, by itself, prove who operates a warehouse. A carrier registration does not, by itself, prove that a company operates a warehouse at an address.

## 4. Operating status rules
- ACTIVE — current reliable evidence indicates the facility is operating.
- TEMPORARILY_CLOSED — reliable evidence indicates a temporary closure.
- PERMANENTLY_CLOSED — reliable evidence indicates permanent closure.
- UNKNOWN — current status cannot be established.

Do not infer active status from an old directory, a historic news story, a property listing that remains online, or a map listing alone.

## 5. Duplicate review
Before creating a new facility:
- Compare street address, city, county, state, and ZIP code.
- Check suite, building, dock, or unit details where available.
- Determine whether two names refer to the same campus, separate buildings, or separate operating facilities.
- Flag uncertain matches for manual review. Do not merge records solely because their street addresses look similar.

## 6. Publication checklist
A facility is eligible for customer-facing publication only when:
- [ ] A company record exists and the company-facility relationship is supported.
- [ ] The address and location fields are supported and normalized.
- [ ] Facility type is supported.
- [ ] Operating status is evidence-based; otherwise it is UNKNOWN.
- [ ] Square footage is blank unless supported by a source.
- [ ] At least one source record is attached to the facility.
- [ ] The source's intended commercial use has been reviewed and is permitted.
- [ ] Duplicate review is complete.
- [ ] Conflicting facts are resolved or withheld from publication.
- [ ] The last verification date reflects the actual review date.

## 7. Pilot collection approach
Start with a small, manually reviewed pilot rather than a large scraped list. The initial pilot target is **10 candidate facilities in one Atlanta-area county**. This is a manageable test of the research process, not a claim about market size.

Do not expand to additional counties until the pilot demonstrates that facilities can be verified consistently, sources can be used for the intended commercial purpose, duplicate and unknown-status cases can be handled, and the resulting records are useful to a potential buyer.

## 8. Research ethics and confidentiality
- Use public sources only where the source terms permit the intended use.
- Never use confidential employer records, internal warehouse systems, customer lists, operational metrics, employee information, or nonpublic documents.
- Do not collect personal contact details for individual employees as part of the facility directory.
- Do not bypass login requirements, paywalls, anti-bot measures, or access restrictions.
- Record uncertainty honestly. A smaller reliable dataset is more valuable than a large unverified list.
