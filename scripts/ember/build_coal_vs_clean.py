import csv
import json
import os
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE, "release_generation_monthly_global.csv")
JS_OUT = os.path.abspath(os.path.join(BASE, "..", "..", "assets", "coal-vs-clean-data.js"))
SQL_OUT = os.path.join(BASE, "ember_upsert.sql")

def fnum(v):
    if v is None or v == "":
        return None
    try:
        return round(float(v), 3)
    except ValueError:
        return None

rows_by_key = {}
area_meta = {}

with open(CSV_PATH, "r", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for r in reader:
        ym = r["Date"][:7]
        area = r["Area"]
        if area not in area_meta:
            area_meta[area] = {
                "name": area,
                "iso3": r["ISO 3 code"] or None,
                "type": r["Area type"],
                "continent": r["Continent"] or None,
            }
        key = (area, ym)
        if key not in rows_by_key:
            rows_by_key[key] = {
                "area": area,
                "iso3": r["ISO 3 code"] or None,
                "area_type": r["Area type"],
                "continent": r["Continent"] or None,
                "year_month": ym,
                "year": int(ym[:4]),
                "month": int(ym[5:7]),
            }
        rec = rows_by_key[key]
        src = r["Electricity source"]
        gen = fnum(r["Generation (TWh)"])
        pct = fnum(r["Share of generation (%)"])
        if src == "Coal":
            rec["coal_twh"], rec["coal_pct"] = gen, pct
        elif src == "Gas":
            rec["gas_twh"], rec["gas_pct"] = gen, pct
        elif src == "Other fossil":
            rec["other_fossil_twh"] = gen
        elif src == "Nuclear":
            rec["nuclear_twh"], rec["nuclear_pct"] = gen, pct
        elif src == "Hydro":
            rec["hydro_twh"], rec["hydro_pct"] = gen, pct
        elif src == "Wind":
            rec["wind_twh"], rec["wind_pct"] = gen, pct
        elif src == "Solar":
            rec["solar_twh"], rec["solar_pct"] = gen, pct
        elif src == "Bioenergy":
            rec["bioenergy_twh"] = gen
        elif src == "Other renewables":
            rec["other_renewables_twh"] = gen
        elif src == "Clean":
            rec["clean_twh"], rec["clean_pct"] = gen, pct
        elif src == "Fossil":
            rec["fossil_twh"], rec["fossil_pct"] = gen, pct
        elif src == "Wind and solar":
            rec["wind_solar_twh"], rec["wind_solar_pct"] = gen, pct
        elif src == "Total generation":
            rec["total_gen_twh"] = gen
            rec["emissions_mt"] = fnum(r["Emissions (MtCO2e)"])
            rec["emissions_intensity"] = fnum(r["Emissions intensity (gCO2e/kWh)"])
        elif src == "Demand":
            rec["demand_twh"] = gen
        elif src == "Net imports":
            rec["net_imports_twh"] = gen

# Build JS bundle
series = {}
areas_list = []
by_area = defaultdict(list)
for (area, ym), rec in rows_by_key.items():
    if ym >= "2015-01":  # the page starts in 2015; the database keeps every month
        by_area[area].append(rec)

for area in sorted(by_area.keys()):
    recs = sorted(by_area[area], key=lambda x: x["year_month"])
    meta = area_meta[area]
    meta["latest_ym"] = recs[-1]["year_month"]
    areas_list.append(meta)
    series[area] = {
        "m": [x["year_month"] for x in recs],
        "coal": [x.get("coal_twh") for x in recs],
        "gas": [x.get("gas_twh") for x in recs],
        "other_fossil": [x.get("other_fossil_twh") for x in recs],
        "nuclear": [x.get("nuclear_twh") for x in recs],
        "hydro": [x.get("hydro_twh") for x in recs],
        "wind": [x.get("wind_twh") for x in recs],
        "solar": [x.get("solar_twh") for x in recs],
        "bioenergy": [x.get("bioenergy_twh") for x in recs],
        "other_renewables": [x.get("other_renewables_twh") for x in recs],
        "clean": [x.get("clean_twh") for x in recs],
        "fossil": [x.get("fossil_twh") for x in recs],
        "wind_solar": [x.get("wind_solar_twh") for x in recs],
        "total": [x.get("total_gen_twh") for x in recs],
        "coal_pct": [x.get("coal_pct") for x in recs],
        "clean_pct": [x.get("clean_pct") for x in recs],
        "wind_solar_pct": [x.get("wind_solar_pct") for x in recs],
    }

payload = {
    "source": "Ember Monthly Electricity Data (CC-BY-4.0)",
    "updated": "2026-12-07",
    "areas": areas_list,
    "series": series,
}

with open(JS_OUT, "w", encoding="utf-8") as f:
    f.write("const EMBER_MONTHLY_DATA = ")
    json.dump(payload, f, separators=(",", ":"))
    f.write(";\n")

print(f"Wrote {JS_OUT}: {os.path.getsize(JS_OUT):,} bytes, {len(areas_list)} areas, {sum(map(len, by_area.values()))} area-months")

# Same rows for the database table:
#   py scripts/db_load.py ember_monthly_electricity .scratch/ember/ember_monthly.csv --key area,year_month --apply
DB_CSV = os.path.abspath(os.path.join(BASE, "..", "..", ".scratch", "ember", "ember_monthly.csv"))
os.makedirs(os.path.dirname(DB_CSV), exist_ok=True)
columns = list(dict.fromkeys(k for rec in rows_by_key.values() for k in rec))
with open(DB_CSV, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows_by_key[k] for k in sorted(rows_by_key))
print(f"Wrote {DB_CSV}: {len(rows_by_key)} rows, {len(columns)} columns")
