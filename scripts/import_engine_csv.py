#!/usr/bin/env python3
"""Build Chiptune's car/van engine catalogue from the openly licensed source CSV."""
import csv, json, re, sys
from pathlib import Path
from datetime import datetime, timezone

SOURCE = "gor3a/vehicle-makes-models"
SOURCE_URL = "https://github.com/gor3a/vehicle-makes-models"
LICENSE = "ODbL-1.0"
EXCLUDE = re.compile(r"truck|lorry|bus|motorcycle|motorbike|scooter|tractor|agricultur|heavy.?duty", re.I)
VAN = re.compile(r"van|minivan|mpv|panel|light commercial|transporter|cargo|delivery", re.I)

def number(v):
    if v is None or str(v).strip() == "": return None
    try:
        n = float(v)
        return int(n) if n.is_integer() else n
    except (ValueError, AttributeError): return None

def slug(v):
    return re.sub(r"[^a-z0-9]+", "-", str(v).lower()).strip("-")

def main():
    source = Path(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "api/v1")
    stamp = datetime.now(timezone.utc).isoformat()
    makes, models, engines = {}, {}, []
    with source.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            make, model = (row.get("make") or "").strip(), (row.get("model") or "").strip()
            gen = (row.get("generation") or "").strip()
            body = (row.get("body_type") or "").strip()
            label = (row.get("engine_label") or "").strip()
            searchable = " ".join((make, model, gen, body, label))
            if not make or not model or EXCLUDE.search(searchable): continue
            kind = "van" if VAN.search(" ".join((model, gen, body))) else "car"
            mid = slug(make) + "-" + slug(model)
            makes[slug(make)] = {"id":slug(make),"name":make}
            models[mid] = {"id":mid,"make_id":slug(make),"make":make,"name":model,
                           "year_from":number(row.get("gen_year_start")),"year_to":number(row.get("gen_year_end"))}
            engines.append({
                "id": mid+"-"+slug(gen or label)+"-"+str(len(engines)+1),
                "kind":kind,"make_id":slug(make),"make":make,"model":model,
                "generation":gen or None,"year_from":number(row.get("gen_year_start")),
                "year_to":number(row.get("gen_year_end")),"body_type":body or None,
                "engine_label":label or None,"fuel_type":row.get("fuel_type") or None,
                "displacement_cc":number(row.get("displacement_cc")),"cylinders":number(row.get("cylinders")),
                "power_hp":number(row.get("power_hp")),"torque_nm":number(row.get("torque_nm")),
                "transmission":row.get("transmission") or None,"drivetrain":row.get("drivetrain") or None,
                "stock_specs":{"zero_to_100_s":number(row.get("zero_to_100_s")),
                    "top_speed_kmh":number(row.get("top_speed_kmh")),
                    "fuel_economy_combined_l100":number(row.get("fuel_economy_combined_l100")),
                    "length_mm":number(row.get("length_mm")),"width_mm":number(row.get("width_mm")),
                    "height_mm":number(row.get("height_mm")),"wheelbase_mm":number(row.get("wheelbase_mm")),
                    "curb_weight_kg":number(row.get("curb_weight_kg"))},
                "tuning":{"stage1_hp":None,"stage1_nm":None,"stage2_hp":None,"stage2_nm":None,
                          "status":"not-yet-sourced"},
                "provenance":{"source_name":SOURCE,"source_url":SOURCE_URL,
                    "source_license":LICENSE,"retrieved_at":stamp,"verification_status":"source-listed"}
            })
    out.mkdir(parents=True,exist_ok=True)
    for name,data in (("makes",list(makes.values())),("models",list(models.values())),("engines",engines)):
        (out/(name+".json")).write_text(json.dumps({"schema_version":"1.0.0","generated_at":stamp,
          "source":SOURCE,"source_license":LICENSE,"count":len(data),"data":data},
          ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    print(f"Filtered catalogue: {len(makes)} makes, {len(models)} models, {len(engines)} engine variants")
    print("Excluded explicit heavy/non-car categories; tuning values intentionally remain null.")
if __name__ == "__main__": main()
