# Sharp Motorsport

A modern vehicle, engine, ECU and tuning reference database for **Sharp Motorsport**, focused on cars and vans. Includes a searchable frontend and versioned JSON API.

## Scope
- Cars and vans only (exclude motorcycles, trucks, buses and agricultural vehicles)
- Make → model → generation → year → engine variant
- Engine specs: fuel, displacement, cylinders, engine code, stock power/torque, gearbox and drivetrain
- ECU identification: manufacturer, family, hardware/software numbers, processor and read/write notes
- Tuning records: stage, verified power/torque targets, fuel/gearbox notes, source, confidence and revision history
- File metadata and compatibility references; actual binary files are not published in the public catalogue

## Data integrity
Stock specifications and tuning claims are stored separately. Unknown values remain null; estimated or unverified tuning figures must be clearly labelled. Never present generated figures as verified results.

## API
GitHub Pages can serve a versioned static JSON API without a server:
- `/api/v1/makes.json`
- `/api/v1/vehicles.json`
- `/api/v1/engines-index.json` — compact make index and record counts
- `/api/v1/engines/{make-id}.json` — complete engine records for one make (loaded on demand)
- `/api/v1/ecus.json` — curated ECU family references; exact vehicle compatibility is not yet mapped
- `/api/v1/tuning.json`

A browser or tuning website can fetch these files and filter/search client-side. A future hosted API can add authentication, private file access, rate limits and live queries.

## Data sources and licensing
Each imported record must retain source and license metadata. Review source licenses before redistributing data. See `data/SOURCES.md` and `data/ATTRIBUTION.md`.

## Project status
Initial catalogue structure and search frontend are in place. The frontend is branded Sharp Motorsport; next: complete the verified vehicle/engine import, validate records and expand ECU identification and sourced tuning data.
