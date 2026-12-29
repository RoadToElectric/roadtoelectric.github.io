"""py scripts/brand_months/scan.py BRAND... : months far from their neighbours and years that do not add up (run after build, before --apply)"""
import json,sys,statistics as st
from collections import defaultdict
from gap import L
Y=L('manufacturer-yearly-data.js')
for b in sys.argv[1:]:
    d=defaultdict(dict);t={}
    for r in json.load(open(f'.scratch/brand_gaps/final/{b}.json',encoding='utf8')):d[r['country']][r['ym']]=r['units'];t[r['country'],r['ym']]=r.get('tag')
    print('==',b)
    for c,x in d.items():
        if c in('Ireland','Israel'):continue  # plate-year seasons
        k=sorted(x)
        for i,m in enumerate(k):
            nb=[x[j] for j in k[max(0,i-4):i]+k[i+1:i+5]]
            if len(nb)<4:continue
            md=st.median(nb)
            if md>=150 and (x[m]>2.6*md or x[m]<.3*md):print(' ',c,m,x[m],'median',md,t[c,m])
