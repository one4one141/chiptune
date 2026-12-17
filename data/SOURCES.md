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
