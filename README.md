# Sharp Motorsport

A modern vehicle, engine, ECU and tuning reference database for **Sharp Motorsport**, focused on cars and vans. Includes a searchable frontend and versioned JSON API.

## Scope
- Cars and vans only (exclude motorcycles, trucks, buses and agricultural vehicles)
- Make → model → generation → year → engine variant
- Engine specs: fuel, displacement, cylinders, engine code, stock power/torque, gearbox and drivetrain
- ECU identification: manufacturer, family, hardware/software numbers, processor and read/write notes
- Tuning records: stage, source-listed or independently verified power/torque figures, fuel/gearbox notes, source, confidence and revision history
- File metadata and compatibility references; actual binary files are not published in the public catalogue

## UK market scope

Sharp Motorsport is being developed for the **United Kingdom vehicle market only**. The intended catalogue covers UK-supplied passenger cars and light commercial vehicles, including UK-market model names such as Vauxhall rather than treating Opel as a UK retail make.

The upstream engine dataset is international and does not consistently identify sales market, right-hand-drive specification, UK trim, emissions calibration or UK-specific ECU part numbers. For that reason:

- The public frontend filters the make selector to the curated UK-market make list.
- An engine record from the upstream catalogue is a candidate reference, not proof that the exact variant was sold in the UK.
- Tuning figures are published tuner references, not guaranteed results or independent dyno verification; confirm the exact ECU software and vehicle condition.
- ECU compatibility records are source-listed references only. They carry an explicit UK-fitment verification warning until confirmed against UK-market documentation, VIN/application data and the ECU label.
- Do not add a fitment solely because a European or global vehicle shares a model name or engine.
- Do not publish non-UK-only models or engine variants as UK applications. Where market applicability is unclear, leave it out or mark it unconfirmed.
- Keep cars and light commercial vans; exclude heavy trucks, buses, motorcycles and agricultural vehicles.

The UK make filter is a first scope-control step, not a claim that every engine row for those makes is UK-specific. Every imported engine card is explicitly labelled **UK fitment not yet verified** until its exact variant is supported by UK evidence. Variant-level UK validation is an ongoing data task.

### UK validation priorities

`api/v1/uk-validation-priority.json` records the ten largest UK car and light-commercial-vehicle models by 2025 registered-vehicle parc, using SMMT Motorparc data. This is a prioritisation queue only; the registration totals are not used to infer engine or ECU compatibility. Work through these models first when collecting UK-specific engine codes, year ranges, drivetrain details and ECU hardware/software references.

## Data integrity
Stock specifications and tuning claims are stored separately. Unknown values remain null; estimated or unverified tuning figures must be clearly labelled. Never present generated figures as verified results.

## API
GitHub Pages can serve a versioned static JSON API without a server:
- `/api/v1/makes.json`
- `/api/v1/uk-market.json`
- `/api/v1/uk-coverage.json` — make-by-make UK candidate/validation coverage and source-listed counts
- `/api/v1/uk-validation-priority.json` — SMMT-prioritised car and van models
- `/api/v1/uk-vehicle-overrides.json` — UK-sourced candidate engine variants
- `/api/v1/vehicle-ecu-matches.json` — source-listed vehicle-to-ECU references
- `/api/v1/vehicles.json`
- `/api/v1/engines-index.json` — compact make index and record counts
- `/api/v1/engines/{make-id}.json` — complete engine records for one make (loaded on demand)
- `/api/v1/ecus.json` — curated ECU family references; exact vehicle compatibility is not yet mapped
- `/api/v1/tuning.json`

A browser or tuning website can fetch these files and filter/search client-side. A future hosted API can add authentication, private file access, rate limits and live queries.

## Data sources and licensing
Each imported record must retain source and license metadata. Review source licenses before redistributing data. See `data/SOURCES.md` and `data/ATTRIBUTION.md`.

## Project status
The public catalogue includes the filtered international car/van engine dataset, a curated UK make scope, and a separately sourced UK candidate supplement. UK variant validation remains ongoing; candidate rows and ECU references are never represented as guaranteed fitments. A validation script checks JSON integrity, unique IDs, UK make scope, required evidence links and ECU warning fields during catalogue refresh.


### UK supplemental vehicle candidates

The upstream international engine catalogue does not contain complete UK light-commercial-vehicle coverage. A separate `api/v1/uk-vehicle-overrides.json` file supplements it with explicitly labelled UK-market candidate rows where public ECU application evidence exists. The frontend loads these records in both the vehicle browser and vehicle-to-ECU matching selector. The supplement is expanded continuously with sourced candidates across high-parc UK cars and vans, including Ford, Vauxhall, Volkswagen, Nissan, Audi, Toyota, MINI, Mercedes-Benz, Renault, Citroën and Peugeot. It is not a complete UK homologation/fitment register. Each row retains its source and explicit UK/VIN/ECU confirmation caveat. ECU references remain source-listed and must be checked against the actual UK VIN, engine code, ECU label and HW/SW identifiers. Do not treat the supplement as proof of universal UK fitment.
