import csv
import glob
import json
import os
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
JS_OUT = os.path.abspath(os.path.join(BASE, "..", "..", "assets", "oil-demand-data.js"))

ISO2_NAMES = {
    "AE": "United Arab Emirates", "AL": "Albania", "AM": "Armenia", "AO": "Angola",
    "AR": "Argentina", "AT": "Austria", "AU": "Australia", "AZ": "Azerbaijan",
    "BD": "Bangladesh", "BE": "Belgium", "BG": "Bulgaria", "BH": "Bahrain",
    "BN": "Brunei", "BO": "Bolivia", "BR": "Brazil", "BY": "Belarus",
    "CA": "Canada", "CH": "Switzerland", "CL": "Chile", "CN": "China",
    "CO": "Colombia", "CR": "Costa Rica", "CY": "Cyprus", "CZ": "Czechia",
    "DE": "Germany", "DK": "Denmark", "DO": "Dominican Republic", "DZ": "Algeria",
    "EC": "Ecuador", "EE": "Estonia", "EG": "Egypt", "ES": "Spain",
    "FI": "Finland", "FR": "France", "GA": "Gabon", "GB": "United Kingdom",
    "GE": "Georgia", "GH": "Ghana", "GR": "Greece", "GT": "Guatemala",
    "HK": "Hong Kong", "HR": "Croatia", "HU": "Hungary", "ID": "Indonesia",
    "IE": "Ireland", "IL": "Israel", "IN": "India", "IQ": "Iraq",
    "IR": "Iran", "IS": "Iceland", "IT": "Italy", "JM": "Jamaica",
    "JO": "Jordan", "JP": "Japan", "KE": "Kenya", "KR": "South Korea",
    "KW": "Kuwait", "KZ": "Kazakhstan", "LK": "Sri Lanka", "LT": "Lithuania",
    "LU": "Luxembourg", "LV": "Latvia", "LY": "Libya", "MA": "Morocco",
    "MD": "Moldova", "MK": "North Macedonia", "MM": "Myanmar", "MT": "Malta",
    "MU": "Mauritius", "MX": "Mexico", "MY": "Malaysia", "NG": "Nigeria",
    "NI": "Nicaragua", "NL": "Netherlands", "NO": "Norway", "NZ": "New Zealand",
    "OM": "Oman", "PA": "Panama", "PE": "Peru", "PH": "Philippines",
    "PK": "Pakistan", "PL": "Poland", "PT": "Portugal", "PY": "Paraguay",
    "QA": "Qatar", "RO": "Romania", "RS": "Serbia", "RU": "Russia",
    "SA": "Saudi Arabia", "SE": "Sweden", "SG": "Singapore", "SI": "Slovenia",
    "SK": "Slovakia", "SV": "El Salvador", "SY": "Syria", "TH": "Thailand",
    "TN": "Tunisia", "TR": "Turkey", "TT": "Trinidad and Tobago", "TW": "Taiwan",
    "UA": "Ukraine", "US": "United States", "UY": "Uruguay", "VE": "Venezuela",
    "VN": "Vietnam", "ZA": "South Africa",
}

def fnum(v):
    if v is None or v in ("", "-", "x", "NA"):
        return None
    try:
        return round(float(v), 2)
    except ValueError:
        return None

rows_by_key = {}
csv_files = sorted(glob.glob(os.path.join(BASE, "*.csv")))

for path in csv_files:
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["FLOW_BREAKDOWN"] != "TOTDEMO" or r["UNIT_MEASURE"] != "KBD":
                continue
            code = r["REF_AREA"]
            ym = r["TIME_PERIOD"]
            val = fnum(r["OBS_VALUE"])
            if val is None:
                continue
            key = (code, ym)
            if key not in rows_by_key:
                rows_by_key[key] = {
                    "code": code,
                    "country": ISO2_NAMES.get(code, code),
                    "ym": ym,
                }
            prod = r["ENERGY_PRODUCT"]
            if prod == "TOTPRODS":
                rows_by_key[key]["total"] = val
            elif prod == "GASOLINE":
                rows_by_key[key]["gasoline"] = val
            elif prod == "GASDIES":
                rows_by_key[key]["diesel"] = val
            elif prod == "JETKERO":
                rows_by_key[key]["jet"] = val
            elif prod == "KEROSENE":
                rows_by_key[key]["kerosene"] = val
            elif prod == "LPG":
                rows_by_key[key]["lpg"] = val
            elif prod == "NAPHTHA":
                rows_by_key[key]["naphtha"] = val
            elif prod == "RESFUEL":
                rows_by_key[key]["fuel_oil"] = val
            elif prod == "ONONSPEC":
                rows_by_key[key]["other"] = val

by_country = defaultdict(list)
for (code, ym), rec in rows_by_key.items():
    by_country[rec["country"]].append(rec)

# Also compute "World (JODI sum)" across all reporting countries per month
by_ym = defaultdict(lambda: defaultdict(float))
for (code, ym), rec in rows_by_key.items():
    for k in ("total", "gasoline", "diesel", "jet", "kerosene", "lpg", "naphtha", "fuel_oil", "other"):
        if rec.get(k) is not None:
            by_ym[ym][k] += rec[k]

world_recs = []
for ym in sorted(by_ym.keys()):
    d = by_ym[ym]
    world_recs.append({
        "ym": ym,
        "total": round(d["total"], 2) if "total" in d else None,
        "gasoline": round(d["gasoline"], 2) if "gasoline" in d else None,
        "diesel": round(d["diesel"], 2) if "diesel" in d else None,
        "jet": round(d["jet"], 2) if "jet" in d else None,
        "lpg": round(d["lpg"], 2) if "lpg" in d else None,
        "naphtha": round(d["naphtha"], 2) if "naphtha" in d else None,
        "fuel_oil": round(d["fuel_oil"], 2) if "fuel_oil" in d else None,
    })

series = {}
countries_list = [{"name": "World (JODI sum)", "code": "WLD", "latest_ym": world_recs[-1]["ym"]}]
series["World (JODI sum)"] = {
    "m": [x["ym"] for x in world_recs],
    "total": [x["total"] for x in world_recs],
    "gasoline": [x["gasoline"] for x in world_recs],
    "diesel": [x["diesel"] for x in world_recs],
    "jet": [x["jet"] for x in world_recs],
    "lpg": [x["lpg"] for x in world_recs],
    "naphtha": [x["naphtha"] for x in world_recs],
    "fuel_oil": [x["fuel_oil"] for x in world_recs],
}

for cname in sorted(by_country.keys()):
    recs = sorted(by_country[cname], key=lambda x: x["ym"])
    if len(recs) < 12:
        continue
    countries_list.append({
        "name": cname,
        "code": recs[0]["code"],
        "latest_ym": recs[-1]["ym"],
    })
    series[cname] = {
        "m": [x["ym"] for x in recs],
        "total": [x.get("total") for x in recs],
        "gasoline": [x.get("gasoline") for x in recs],
        "diesel": [x.get("diesel") for x in recs],
        "jet": [x.get("jet") for x in recs],
        "lpg": [x.get("lpg") for x in recs],
        "naphtha": [x.get("naphtha") for x in recs],
        "fuel_oil": [x.get("fuel_oil") for x in recs],
    }

payload = {
    "source": "JODI-Oil World Database (Secondary Products, TOTDEMO, kb/d)",
    "updated": "2026-12-08",
    "countries": countries_list,
    "series": series,
}

with open(JS_OUT, "w", encoding="utf-8") as f:
    f.write("const JODI_OIL_DATA = ")
    json.dump(payload, f, separators=(",", ":"))
    f.write(";\n")

print(f"Wrote {JS_OUT}: {os.path.getsize(JS_OUT):,} bytes, {len(countries_list)} countries, {len(rows_by_key)} country-months")
