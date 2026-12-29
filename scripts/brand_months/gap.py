"""py gap.py BRAND : months held per country/year in the site's monthly brand file, and yearly rows"""
import json,sys
from collections import defaultdict
def L(f):
    t=open('assets/'+f,encoding='utf8').read();return json.JSONDecoder().raw_decode(t[t.index('{',t.index('=')):])[0]
if __name__=='__main__':
    B=sys.argv[1];M=L('manufacturer-monthly-data.js');Y=L('manufacturer-yearly-data.js');C=L('country-monthly-data.js')
    cs=sorted(set(M)|set(Y)|set(C));n=0
    tot=defaultdict(int)
    for c in cs:
        m=defaultdict(set);allm=defaultdict(set)
        for r in M.get(c,[]):
            y=r['year_month'][:4];allm[y].add(r['year_month'])
            if r['brand']==B: m[y].add(r['year_month']);tot[y]+=1
        y={r['year']:r['total'] for r in Y.get(c,[]) if r['brand']==B}
        miss=[k[5:] for k in ['2026-%02d'%i for i in range(1,12)] if k not in m['2026']]
        print(f"{c:24}"+' '.join(f"{yy[2:]}:{len(m[yy]):>2}/{len(allm[yy]):<2}" for yy in ('2021','2022','2023','2024','2025','2026')),'| miss26',','.join(miss) or '-','| yearly',{k:v for k,v in y.items() if k>=2021})
    print(dict(tot))
