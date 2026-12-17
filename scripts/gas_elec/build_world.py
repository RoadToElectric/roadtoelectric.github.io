"""Latin America and Asia prices for the two cost pages, plus one CSV of every region for the database.

Input: scripts/gas_elec/src/world/gpp_2026-12-16.json, read 16 Dec 2026 from globalpetrolprices.com country pages
(https://www.globalpetrolprices.com/<Country>/electricity_prices/ and /gasoline_prices/):
  e = residential electricity, USD/kWh, March 2026, all taxes and fees included
  g = Octane-95 gasoline, USD/L, price of 14 Dec 2026, replaced for the big markets by a 2026 average from
      src/world/gasoline_2026_official.json (official monthly series; see each entry's source)
Countries missing either price are left out. LBN/VEN/IRN etc. publish 0.000 = no value.

usage (repo root): python -I scripts/gas_elec/build_world.py
  -> assets/world-cost-data.js  and  scripts/gas_elec/src/world/energy_prices_by_country.csv
then: py scripts/db_load.py energy_prices_by_country scripts/gas_elec/src/world/energy_prices_by_country.csv --key area_code --apply
"""
import csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src', 'world')
ROOT = os.path.dirname(os.path.dirname(HERE))
raw = json.load(open(os.path.join(SRC, 'gpp_2026-12-16.json'), encoding='utf-8'))

avg = json.load(open(os.path.join(SRC, 'gasoline_2026_official.json'), encoding='utf-8'))['countries']
rows = []
for reg, key in (('la', 'latin_america'), ('as', 'asia')):
    for ab, num, name, e, g in raw[key]:
        rows.append({'id': reg.upper() + '-' + ab, 'reg': reg, 'ab': ab, 'num': num, 'n': name, 'e': e, 'g': g})
        a = avg.get(reg.upper() + '-' + ab)
        if a:
            rows[-1].update(g=a['usd'], avg=a['period'], src=a['source'])
data = {'elecPeriod': raw['elecPeriod'], 'gasDate': raw['gasDate'], 'rows': rows}
open(os.path.join(ROOT, 'assets', 'world-cost-data.js'), 'w', encoding='utf-8', newline='\n').write(
    '// Built by scripts/gas_elec/build_world.py - do not edit by hand. USD. e: residential USD/kWh incl. taxes; g: gasoline USD/L.\n'
    '// Source: globalpetrolprices.com.\nconst WORLD = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')

def js(f, name):
    s = open(os.path.join(ROOT, 'assets', f), encoding='utf-8').read()
    s = s[s.index('const ' + name):]
    return json.JSONDecoder().raw_decode(s[s.index('{'):])[0]

na, eu = js('gas-elec-data.js', 'GAS_ELEC'), js('europe-cost-data.js', 'EUROPE')
COLS = ['area_code', 'region', 'country', 'subdivision', 'currency', 'electricity_per_kwh', 'electricity_tax_rate_to_add',
        'electricity_period', 'electricity_source', 'gasoline_per_litre', 'gasoline_period', 'gasoline_source']
out = []
P = na['periods']
for r in na['rows']:
    ca = r['c'] == 'CA'
    out.append([r['id'], 'North America', 'Canada' if ca else 'United States', r['n'], 'CAD' if ca else 'USD', r['e'], r['t'],
                P['caEl'] if ca else P['usEl'], 'Canada Energy Regulator' if ca else 'EIA', r['g'],
                None if r['g'] is None else P['caGas'] if ca else P['usGas'],
                None if r['g'] is None else {'eia': 'EIA', 'aaa': 'AAA state average on EIA level'}.get(r.get('gs'), 'Statistics Canada')])
for r in eu['rows']:
    out.append([r['id'], 'Europe', r['n'], None, 'EUR', r['e'], 0, r['ep'] if r['es'] == 'eurostat' else None,
                'Eurostat' if r['es'] == 'eurostat' else r['ep'], r['g'], None if r['g'] is None else eu['periods']['gas' if r['gs'] == 'wob' else 'gasOther'],
                None if r['g'] is None else 'EU Weekly Oil Bulletin' if r['gs'] == 'wob' else 'globalpetrolprices.com'])
for r in rows:
    out.append([r['id'], 'Latin America' if r['reg'] == 'la' else 'Asia', r['n'], None, 'USD', r['e'], 0, raw['elecPeriod'], 'globalpetrolprices.com',
                r['g'], r.get('avg', raw['gasDate']), r.get('src', 'globalpetrolprices.com')])
with open(os.path.join(SRC, 'energy_prices_by_country.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(COLS); w.writerows(out)
print(len(rows), 'LatAm+Asia rows;', len(out), 'rows in the database CSV')
