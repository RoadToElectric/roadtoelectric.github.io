"""Builds assets/us-states-data.js (read by states-provinces.html and the hover map of powertrain-mix-by-country.html).

usage (repo root): py scripts/us_states/build_us_states.py

src/alliance_state_shares.json    PHEV, BEV, total EV share (%) of new light-duty registrations by state and quarter:
                                  Alliance for Automotive Innovation, Get Connected quarterly reports (S&P Global Mobility).
                                  New quarter: add "2026Q3": {"AK":[phev,bev,total],...,"US":[...]}.
src/alliance_2025_registration_mix.json, src/nada_2025_retail_registration_pct.json
                                  used only to estimate each state's portion of all US new registrations.
src/us_quarter_totals.json        US new light vehicles per quarter (Argonne monthly, summed).
src/afdc_on_road.csv              BEV and PHEV on the road by state, end of year (AFDC / Experian).

Units are ESTIMATES: US quarter total x the state's portion x the published share.
The portion starts from NADA's retail split and is nudged (about 5%) until all states together give
back the published US averages. Check: California 10.4% of the US = 430k new vehicles in Q3 2025; the
California Energy Commission's own figures imply 429k.
"""
import csv, json, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, 'src')
def J(n): return json.load(open(os.path.join(S, n), encoding='utf-8'))
sh, mix, nada, tot = J('alliance_state_shares.json'), J('alliance_2025_registration_mix.json')['rows'], J('nada_2025_retail_registration_pct.json'), J('us_quarter_totals.json')
ST = sorted(nada); assert len(ST) == 51
qs = sorted(sh)
for q in qs:
    assert set(sh[q]) == set(ST) | {'US'}, q
    for s, (p, b, t) in sh[q].items():
        assert abs(p + b - t) < .30, (q, s)          # the gap is hydrogen (California only)
w0 = np.array([nada[s] for s in ST]); w0 = w0 / w0.sum()
A, b, sg = [], [], []
for c in range(10):
    A.append([mix[s][c] for s in ST]); b.append(mix['US'][c]); sg.append(.06 if c < 9 else .01)
for q in qs:
    if q >= '2024':
        k = 2 if q[:4] == '2024' else 1
        for j, e in ((0, .04), (1, .08)):
            A.append([sh[q][s][j] for s in ST]); b.append(sh[q]['US'][j]); sg.append(e * k)
A.append([1] * 51); b.append(1); sg.append(1e-4)
A, b, sg = map(np.array, (A, b, sg))
pr = np.sqrt((.05 * w0) ** 2 + .0003 ** 2)
w = np.linalg.lstsq(np.vstack([A / sg[:, None], np.diag(1 / pr)]), np.r_[b / sg, w0 / pr], rcond=None)[0]
W = dict(zip(ST, w))
print('portion: CA %.2f%% TX %.2f%% FL %.2f%% sum %.4f' % (W['CA'] * 100, W['TX'] * 100, W['FL'] * 100, w.sum()))
for q in qs:
    e = sum(W[s] * sh[q][s][2] for s in ST)
    print(q, 'US total', tot[q], 'US share published', sh[q]['US'][2], 'rebuilt from states %.2f' % e)
road = {}
for r in csv.DictReader(open(os.path.join(S, 'afdc_on_road.csv'))):
    road.setdefault(int(r['year']), {})[r['state']] = [int(r['bev']), int(r['phev']), int(r['total'])]
yrs = sorted(road)
for y in yrs: assert set(road[y]) == set(ST), y
R = lambda x: int(round(x, -1))
d = {'quarters': qs, 'years': yrs,
     'usTotal': [tot[q] for q in qs],
     'share': {s: [[sh[q][s][0], sh[q][s][1], sh[q][s][2]] for q in qs] for s in ST + ['US']},
     'est': {s: [[R(tot[q] * W[s] * sh[q][s][0] / 100), R(tot[q] * W[s] * sh[q][s][1] / 100)] for q in qs] for s in ST},
     'road': {s: [road[y][s] for y in yrs] for s in ST}}
out = os.path.join(H, '..', '..', 'assets', 'us-states-data.js')
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write('// US states: EV share of new vehicles by quarter, estimated units, EVs on the road. Built by scripts/us_states/build_us_states.py; do not edit.\n')
    f.write('// share[state][quarter] = [PHEV %, BEV %, all EVs %]; est = [PHEV, BEV] units, estimated; road[state][year] = [BEV, PHEV, all vehicles], end of year.\n')
    f.write('const US_STATES = ' + json.dumps(d, separators=(',', ':')) + ';\n')
print('wrote', os.path.getsize(out), 'bytes')
