# Data sources

## Import rules
- Include passenger cars and vans only.
- Keep the upstream record ID, source URL/name, source dataset version, retrieval date and license for each imported dataset.
- Do not copy proprietary tuning databases or bypass access restrictions.
- Preserve attribution and share-alike obligations when a source requires them.
- Keep vehicle/engine facts separate from tuning recommendations and binary file metadata.
- Normalize units to kW, hp (metric/imperial clearly identified), Nm, cc and model years; retain source values where useful.

## Candidate public datasets
1. **gor3a/vehicle-makes-models** — global make/model/generation/engine catalogue, JSON/CSV/SQLite, data under ODbL 1.0. Attribution and share-alike apply; its upstream compilation includes Autoevolution. Review LICENSE-DATA before publishing adapted data.
   - https://github.com/gor3a/vehicle-makes-models
2. **vehiclesdb/vehiclesdb** — official-register based make/model catalogue, CC BY 4.0 with visible attribution required. Filter to car and van records; its model catalogue does not itself provide tuning or detailed ECU coverage.
   - https://github.com/vehiclesdb/vehiclesdb

## Required per-record provenance
`source_name`, `source_url`, `source_record_id`, `source_license`, `retrieved_at`, `verification_status`.

## Verification labels
- `source-listed`: copied/normalized from a cited source
- `verified`: checked against an additional reliable reference
- `community-submitted`: submitted by a user, not independently confirmed
- `estimated`: calculated or inferred; never displayed as confirmed tuning data


## ECU family reference sources
The initial ECU family index is a curated family-level reference, not a vehicle-fitment database. It does not copy proprietary ECU file libraries or claim that a family name proves compatibility. Sources used for the family names and broad classifications:
- ECU Tune Files technical wiki — https://www.ecutunefiles.com/en/ecu-families
- ECU Pinouts Bosch reference — https://ecupinouts.com/en/bosch-pinouts/
- ECU Pinouts Continental reference — https://ecupinouts.com/en/continental-pinouts/
- AXION Automotive ECU identification guide — https://axionautomotive.co.uk/repair-guides/bosch-edc17-md1-mg1-continental-sid-simos-and-delphi-dcm-identify-your-ecu/
- DENSO Engine ECU product information — https://www.denso.com/global/en/products/lineup/pick-up/e-ecu/

For exact identification, collect the full ECU label, ECU and vehicle OEM part numbers, hardware number and software/calibration ID. Do not infer vehicle compatibility, file interchangeability or programming method from the family name alone.

## Additional ECU family references
The ECU reference index also includes Bosch MED9, ME17 and MEVD17; Continental/Siemens PCR and MS/MSV; Delphi CRD; Denso engine ECU label conventions; and Magneti Marelli 8GMF/6F3. These remain family-level references only, with no asserted vehicle fitment:
- ECU Tune Files family overview — https://www.ecutunefiles.com/en/ecu-families
- ECU Pinouts ECU label identification guide — https://ecupinouts.com/en/poradnik-identyfikacja/
- ECU Pinouts Continental reference — https://ecupinouts.com/en/continental-pinouts/
- KAT ECU family catalogue — https://kat.karazajac.io/ecu_catalog.html

The UI search accepts ECU family designations and example variant text. It does not decode OEM part numbers or confirm donor compatibility.