#!/usr/bin/env python3
"""Import gor3a/vehicle-makes-models JSON into Chiptune's normalized public JSON API.

Usage:
  python scripts/import_vehicle_dataset.py input.json
  python scripts/import_vehicle_dataset.py input.json --out api/v1

The source dataset is ODbL 1.0; preserve attribution and publish adapted database
under compatible terms. This script intentionally excludes trucks, buses, bikes,
agricultural and other non-car/van vehicle classes when class/body metadata is present.
Unknown classifications are retained only when the source hierarchy is passenger-car
or the record lacks a conflicting commercial/heavy-vehicle marker.
"""
import argparse, json, re
from pathlib import Path
from datetime import datetime, timezone

SOURCE_NAME = "gor3a/vehicle-makes-models"
SOURCE_URL = "https://github.com/gor3a/vehicle-makes-models"
SOURCE_LICENSE = "ODbL-1.0"
EXCLUDE = re.compile(r"truck|lorry|bus|motorcycle|motorbike|scooter|tractor|agricultural|heavy duty|commercial chassis", re.I)
VAN = re.compile(r"van|minivan|mpv|panel van|light commercial", re.I)
CAR = re.compile(r"sedan|saloon|hatchback|coupe|convertible|wagon|estate|suv|crossover|roadster|liftback", re.I)

def flatten(source):
    makes, models, engines = {}, {}, []
    for group in source if isinstance(source, list) else source.get("groups", source.get("makes", [])):
        if isinstance(group, dict) and "makes" in group:
            make_rows = group.get("makes", [])
            group_name = group.get("group", "")
        else:
            make_rows = [group] if isinstance(group, dict) else []
            group_name = ""
        for make in make_rows:
            make_name = make.get("name") or make.get("make") or ""
            if not make_name: continue
            make_id = re.sub(r"[^a-z0-9]+", "-", make_name.lower()).strip("-")
            makes[make_id] = {"id":make_id,"name":make_name,"source_group":group_name}
            for model in make.get("models", []):
                model_name = model.get("name", "")
                model_id = make_id + "-" + re.sub(r"[^a-z0-9]+","-",model_name.lower()).strip("-")
                for gen in model.get("generations", []):
                    gen_name = gen.get("name", "")
                    body = gen.get("bodyType") or gen.get("body_type") or ""
                    label = " ".join([model_name, gen_name, body])
                    if EXCLUDE.search(label): continue
                    for eng in gen.get("engines", []):
                        engine_label = eng.get("label", "")
                        raw_specs = eng.get("specs", {})
                        text = " ".join([label, engine_label, str(raw_specs)])
                        if EXCLUDE.search(text): continue
                        vehicle_kind = "van" if VAN.search(label) else "car"
                        # Include vehicle facts as sourced; never synthesize missing tuning numbers.
                        row = {
                          "id": f"{model_id}-{re.sub(r'[^a-z0-9]+','-',gen_name.lower()).strip('-')}-{len(engines)+1}",
                          "kind":vehicle_kind,"make_id":make_id,"make":make_name,"model":model_name,
                          "generation":gen_name or None,"year_from":gen.get("yearStart"),"year_to":gen.get("yearEnd"),
                          "body_type":body or None,"engine_label":engine_label or None,
                          "fuel_type":eng.get("fuelType"),"displacement_cc":eng.get("displacementCc"),
                          "cylinders":eng.get("cylinders"),"power_hp":eng.get("powerHp"),
                          "torque_nm":eng.get("torqueNm"),"transmission":eng.get("transmission"),
                          "drivetrain":eng.get("drivetrain"),"raw_specs":raw_specs,
                          "tuning":{"stage1_hp":None,"stage1_nm":None,"stage2_hp":None,"stage2_nm":None,
                                    "status":"not-yet-sourced"},
                          "provenance":{"source_name":SOURCE_NAME,"source_url":SOURCE_URL,
                            "source_license":SOURCE_LICENSE,"retrieved_at":datetime.now(timezone.utc).isoformat(),
                            "verification_status":"source-listed"}
                        }
                        engines.append(row)
                        models[model_id]={"id":model_id,"make_id":make_id,"name":model_name,
                            "year_from":model.get("yearStart"),"year_to":model.get("yearEnd")}
    return list(makes.values()),list(models.values()),engines

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path); p.add_argument("--out",type=Path,default=Path("api/v1"))
    a=p.parse_args()
    src=json.loads(a.input.read_text(encoding="utf-8"))
    makes,models,engines=flatten(src)
    a.out.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now(timezone.utc).isoformat()
    for name,data in [("makes",makes),("models",models),("engines",engines)]:
        (a.out/f"{name}.json").write_text(json.dumps({"schema_version":"1.0.0","generated_at":stamp,"source":SOURCE_NAME,"count":len(data),"data":data},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Imported {len(makes)} makes, {len(models)} models, {len(engines)} engine variants.")
    print("Tuning values remain null until independently sourced and verified.")
if __name__ == "__main__": main()
