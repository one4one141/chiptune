#!/usr/bin/env python3
"""Validate Sharp Motorsport's public UK vehicle/ECU catalogue."""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "api/v1")
errors = []
warnings = []

def load(name):
    path = ROOT / name
    if not path.exists():
        errors.append(f"Missing required file: {path}")
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON in {path}: {exc}")
        return {}

market = load("uk-market.json")
index = load("engines-index.json")
overrides = load("uk-vehicle-overrides.json")
matches = load("vehicle-ecu-matches.json")
ecus = load("ecus.json")
coverage = load("uk-coverage.json")
tuning = load("tuning.json")

make_ids = set(market.get("make_ids", []))
index_ids = {x.get("id") for x in index.get("data", [])}
if not make_ids:
    errors.append("UK market make_ids is empty")
if not make_ids.issubset(index_ids):
    errors.append(f"UK makes missing from engine index: {sorted(make_ids - index_ids)}")

override_rows = overrides.get("data", [])
override_ids = [x.get("id") for x in override_rows]
if len(override_ids) != len(set(override_ids)):
    errors.append("Duplicate IDs in UK vehicle supplement")

for row in override_rows:
    rid = row.get("id", "<missing id>")
    if not row.get("id"):
        errors.append("Supplement row has no ID")
    if row.get("make_id") not in make_ids:
        errors.append(f"{rid}: make_id is outside curated UK market")
    if row.get("kind") not in {"car", "van"}:
        errors.append(f"{rid}: kind must be car or van")
    for field in ("make", "model", "generation", "engine_label", "fuel_type", "market_scope"):
        if not row.get(field):
            errors.append(f"{rid}: missing required field {field}")
    if not row.get("provenance", {}).get("source_url", "").startswith("https://"):
        errors.append(f"{rid}: missing HTTPS provenance URL")
    if row.get("provenance", {}).get("verification_status") != "source-listed":
        warnings.append(f"{rid}: provenance status is not source-listed")
    status_text = row.get("market_validation_status", "").lower()
    if "uk" not in status_text or "vin" not in status_text or "ecu" not in status_text:
        errors.append(f"{rid}: market_validation_status must explicitly require UK, VIN and ECU confirmation")
    if row.get("year_from") and row.get("year_to") and row["year_from"] > row["year_to"]:
        errors.append(f"{rid}: year_from is after year_to")
    if row.get("power_hp") is not None and row["power_hp"] <= 0:
        errors.append(f"{rid}: invalid power_hp")

match_rows = matches.get("data", [])
match_ids = [x.get("id") for x in match_rows]
if len(match_ids) != len(set(match_ids)):
    errors.append("Duplicate IDs in vehicle-to-ECU matches")

override_by_id = {x.get("id"): x for x in override_rows}
for row in match_rows:
    rid = row.get("id", "<missing id>")
    vehicle = row.get("vehicle") or {}
    ecu = row.get("ecu") or {}
    if not row.get("id"):
        errors.append("ECU match has no ID")
    for field in ("make_id", "make", "model", "generation", "engine_label", "fuel_type"):
        if not vehicle.get(field):
            errors.append(f"{rid}: vehicle missing {field}")
    if vehicle.get("make_id") not in make_ids:
        errors.append(f"{rid}: vehicle make is outside curated UK market")
    for field in ("manufacturer", "family", "variant"):
        if not ecu.get(field):
            errors.append(f"{rid}: ECU missing {field}")
    if not row.get("market_scope"):
        errors.append(f"{rid}: missing market_scope warning")
    sources = row.get("sources") or []
    if not sources:
        errors.append(f"{rid}: no evidence sources")
    for source in sources:
        if not source.get("url", "").startswith("https://"):
            errors.append(f"{rid}: source URL missing or not HTTPS")
    if row.get("match_status") not in {"verified", "source-listed", "unverified"}:
        errors.append(f"{rid}: invalid match_status")
    if row.get("match_status") == "verified":
        warnings.append(f"{rid}: verified status requires independent UK VIN/application evidence review")

# Ensure all supplemental vehicle make shards exist and are indexed.
for make_id in {x.get("make_id") for x in override_rows}:
    if make_id not in index_ids:
        errors.append(f"Supplement make {make_id} is not present in engines-index.json")
    if not (ROOT / "engines" / f"{make_id}.json").exists():
        errors.append(f"Missing engine shard for supplement make {make_id}")

tuning_rows = tuning.get("data", [])
tuning_ids = [x.get("id") for x in tuning_rows]
if len(tuning_ids) != len(set(tuning_ids)):
    errors.append("Duplicate IDs in tuning references")
if tuning.get("count") != len(tuning_rows):
    errors.append("Tuning reference count is stale")
for row in tuning_rows:
    rid = row.get("id", "<missing id>")
    if rid not in override_ids:
        errors.append(f"{rid}: tuning reference has no matching UK vehicle supplement")
    if row.get("status") not in {"source-listed", "verified"}:
        errors.append(f"{rid}: invalid tuning reference status")
    if not row.get("source", {}).get("url", "").startswith("https://"):
        errors.append(f"{rid}: tuning reference is missing an HTTPS source")
    for group in ("stock", "stage1", "stage2"):
        values = row.get(group) or {}
        for field in ("power_hp", "torque_nm"):
            value = values.get(field)
            if value is not None and value <= 0:
                errors.append(f"{rid}: invalid {group}.{field}")

print(f"UK makes in scope: {len(make_ids)}")
print(f"Supplemental vehicle variants: {len(override_rows)}")
print(f"Vehicle-to-ECU references: {len(match_rows)}")
print(f"ECU family references: {len(ecus.get('data', []))}")
if coverage:
    coverage_ids = {x.get("make_id") for x in coverage.get("data", [])}
    if coverage_ids != make_ids:
        errors.append("UK coverage report does not contain exactly the curated UK make list")
    if coverage.get("uk_supplement", {}).get("vehicle_variants") != len(override_rows):
        errors.append("UK coverage report supplement count is stale")
    if coverage.get("uk_supplement", {}).get("ecu_match_references") != len(match_rows):
        errors.append("UK coverage report ECU match count is stale")
    if coverage.get("uk_supplement", {}).get("tuning_records", 0) != len(tuning_rows):
        errors.append("UK coverage report tuning count is stale")

print(f"Warnings: {len(warnings)}")
for item in warnings:
    print(f"WARNING: {item}")
if errors:
    print(f"ERRORS: {len(errors)}")
    for item in errors:
        print(f"ERROR: {item}")
    sys.exit(1)
print("Catalogue validation passed.")
