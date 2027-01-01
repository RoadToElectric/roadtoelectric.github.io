"""Adds the Tesla months January 2024 - October 2025 (tesla_2024.json, tesla_2025.json, and the older rows of the Supabase table) to assets/tesla-monthly-data.js.
Run again after .scratch/tesla_gaps/asset.py, which writes only November 2025 and later.  py scripts/brand_months/tesla_asset_history.py"""
import json,sys
sys.path.insert(0,'scripts')
import psycopg2
from db_load import database_url
P='assets/tesla-monthly-data.js'
def L(f):
    t=open(f,encoding='utf8').read();return json.JSONDecoder().raw_decode(t[t.index('{',t.index('=')):])[0]
t=open(P,encoding='utf8').read();i=t.index('{',t.index('='));head=t[:i];o=json.JSONDecoder().raw_decode(t[i:])[0]
cm,yb=L('assets/country-monthly-data.js'),L('assets/manufacturer-yearly-data.js');cm={c:{x['ym']:x for x in v} for c,v in cm.items()}
c=psycopg2.connect(database_url(),client_encoding='utf8').cursor()
c.execute("select country,year_month,units,value_type from tesla_sales_country_month where year_month<'2025-11' order by 1,2");R=c.fetchall()
n=0;low=[];sums={}
for a,m,u,v in R:
    sums.setdefault((a,m[:4]),[]).append(u)
    if not u: continue
    k=cm.get(a,{}).get(m);mk=[k['total'],k['bev'],k['phev']] if k else [None]*3
    if k and (mk[1] or 0)<u: low.append((a,m,u,mk));mk=[None]*3
    o['months'].setdefault(a,{})[m]=[u]+mk+([1] if v=='estimate' else []);n+=1
# a 2024 / 2025 year figure only where the page has none and its brand table exists
YO={(x['country'],'2024'):x['units'] for x in json.load(open('scripts/brand_months/tesla_2024.json',encoding='utf8'))['years_only'] if x['country']!='Bulgaria'}
c.execute("select country,sum(units) from tesla_sales_country_month where year=2025 group by 1 having count(*)=12")
full={(a,'2024'):sum(s) for (a,y),s in sums.items() if y=='2024' and len(s)==12};full.update({(a,'2025'):int(s) for a,s in c.fetchall()});full.update(YO)
for (a,y),v in sorted(full.items()):
    rows=[x for x in yb.get(a,[]) if x['year']==int(y)]
    if rows and v and not any(x['brand']=='Tesla' for x in rows) and y not in o['years'].get(a,{}):
        o['years'].setdefault(a,{})[y]=[v,None];print('year added',a,y,v)
o['months']={a:dict(sorted(x.items())) for a,x in o['months'].items()}
open(P,'w',encoding='utf8',newline='\n').write(head+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n')
print(n,'months,',len({r[0] for r in R}),'countries; market below Tesla, left without share:',low)
