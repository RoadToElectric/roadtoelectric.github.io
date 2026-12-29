"""harvest store: hv.save(country, source, url, basis, {ym:{brand:units}}) -> harvest/<country>__<tag>.json ; hv.year(country_tag) prints Toyota/VW yearly sums vs the site"""
import json,sys,os,glob
from collections import defaultdict
sys.path.insert(0,'C:/Z_Frank/Claude/Github/World_auto_sales/scripts/brand_months')
H='C:/Z_Frank/Claude/Github/World_auto_sales/.scratch/brand_gaps/harvest/'
def save(country,tag,source,url,basis,data):
    json.dump(dict(country=country,tag=tag,source=source,url=url,basis=basis,data=data),open(H+f'{country}__{tag}.json','w',encoding='utf8'),ensure_ascii=False)
    check(country,data)
def check(country,data,brands=('toyota','lexus','volkswagen')):
    from gap import L
    Y=L('manufacturer-yearly-data.js').get(country,[]);C=L('country-monthly-data.js').get(country,[])
    ys=defaultdict(lambda:[0,defaultdict(int),0])
    for ym,b in data.items():
        a=ys[ym[:4]];a[0]+=1
        for k,v in b.items(): a[1][k.lower()]+=v or 0;a[2]+=v or 0
    print('##',country)
    for y in sorted(ys):
        a=ys[y];mk=sum(r['total'] or 0 for r in C if r['ym'][:4]==y)
        print(y,a[0],'m',' '.join(f"{b}:{a[1].get(b,0)}/{sum(r['total'] or 0 for r in Y if r['year']==int(y) and r['brand'].lower()==b)}" for b in brands),f'sum {a[2]}/{mk}')
