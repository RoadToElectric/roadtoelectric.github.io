"""Tesla by country, January-October 2025 (built 2027-01-01): the months tesla_sales_country_month did not have. Existing rows are never changed.
Same layout as tesla_2024.py. Writes tesla_2025.json and .scratch/tesla24/db25.json:
  py scripts/brand_months/tesla_2025.py
  py scripts/db_load.py tesla_sales_country_month .scratch/tesla24/db25.json --key country,year_month --apply"""
import json,os,sys,glob
sys.path.insert(0,'scripts')
import psycopg2
from db_load import database_url
MADE='2027-01-01'
cur=psycopg2.connect(database_url()).cursor()
cur.execute("select distinct country,region from tesla_sales_country_month");REG=dict(cur.fetchall())
# rows of other builds only (this build's own rows are recomputed)
cur.execute("select country,month,units from tesla_sales_country_month where year=2025 and not (date_updated=%s and month<11)",(MADE,))
OLD={(c,m):u for c,m,u in cur.fetchall()}
H=[r for r in json.load(open('.scratch/brand_gaps/final/Tesla.json',encoding='utf8')) if r['ym'][:4]=='2025']
T={};X,D,E='exact','derived','estimate'
def row(c,m,v,vt,src,url,note=None):
    if (c,m) in OLD: return
    T[c,m]=dict(region=REG[c],country=c,year=2025,month=m,year_month=f'2025-{m:02d}',units=v,value_type='zero' if v==0 else vt,sources=src,source_url=url,notes=note,date_updated=MADE)
def put(c,vals,vt,src,url,note,total):
    """12 values (None = no figure); the year total is checked with the rows already in the table for the months they hold"""
    for i,v in enumerate(vals):
        if v is not None: row(c,i+1,v,vt if isinstance(vt,str) else vt[i],src,url,note)
    got=sum(OLD.get((c,m),vals[m-1] or 0) for m in range(1,13))
    assert got==total,(c,got,total)
OWN={'China','United States','Denmark','Poland','Belgium','Turkey'}
for r in H:
    if r['country'] in OWN: continue
    row(r['country'],int(r['ym'][5:]),r['units'],'exact' if r['vt'] in('registry','site') else r['vt'],r['source'],r['url'],r['basis'])
for r in H:                       # Belgium and Turkey: harvest months kept, holes typed below
    if r['country'] in('Belgium','Turkey'): row(r['country'],int(r['ym'][5:]),r['units'],r['vt'],r['source'],r['url'],r['basis'])
# full tables of every make without a Tesla line = none that month
for c,tag in(('Bosnia-Herzegovina','proauto'),('Guatemala','sat'),('Argentina','dnrpa'),('Singapore','lta')):
    h=json.load(open(f'.scratch/brand_gaps/harvest/{c}__{tag}.json',encoding='utf8'));src=next(r for r in H if r['country']==c)
    for m in range(1,11):
        d=h['data'].get(f'2025-{m:02d}',{})
        if (c,m) not in T and len([1 for v in d.values() if v])>=15: row(c,m,0,'zero',src['source'],src['url'],'The source lists every make; no Tesla that month.')
put('China',[33703,26777,74127,28731,38588,61484,40617,57152,71525,26006,None,None],X,'CPCA retail (domestic only, no exports), via CnEVPost','https://cnevpost.com/2026/01/09/tesla-retail-sales-china-record-high-dec-2025/','Factory shipments including exports are not used.',625698)
def share(t,w):
    v=[round(t*x/sum(w)) for x in w];v[-1]+=t-sum(v);return v
us=share(128100,[94035,86040,120820])+share(143535,[45875,46150,47488])+share(179525,[53816,55500,62834])+[138000-OLD['United States',11]-OLD['United States',12]]
put('United States',us+[None,None],E,'Cox Automotive / Kelley Blue Book quarterly EV sales reports','https://www.coxautoinc.com/insights/q4-2025-ev-sales/','Quarters 128,100 / 143,535 / 179,525 / 138,000 are the published Cox estimates. First quarter shared with the US electric-car sales of the month (Argonne), second and third with the Cox monthly Tesla estimates, October = quarter minus November and December.',589160)
put('Denmark',[447,507,593,180,741,1282,336,473,2232,103,None,None],[X,X,X,X,X,X,X,X,X,D,X,X],'Mobility Denmark / bilstatistik.dk, via Electrek, Reuters and EV (eletric-vehicles.com)','https://electrek.co/2025/12/03/tesla-sales-keep-crashing-europe-single-market-temporarily-saving-it/','October = 7,428 after November minus the other months (Reuters: -86%).',9456)
put('Poland',[96,190,585,196,260,691,220,240,835,91,None,None],X,'CEPiK vehicle register (new passenger cars)','https://api.cepik.gov.pl/','Register count, about 2% below the trade figure (5,229 for the year).',3404+OLD['Poland',11]+OLD['Poland',12])

put('Belgium',[1008,1053,958,570,669,1195,460,485,1027,426,None,None],X,'FEBIAC (May, June, October via the tesla-data repository on GitHub)','https://febiac.be/sites/default/files/media/file/2026-01/dec25-Car_Mpc_By_Brand_Pers.pdf','Checks: 7,851 after October, 9,933 for the year.',9933)
put('Turkey',[0,3310,100,130,1545,7235,4706,8730,1664,0,None,None],E,'ODMD (its own estimate for Tesla), via Capital and Forbes Turkiye','https://www.capital.com.tr/haberler/tum-haberler/avrupada-satislari-gerileyen-tesla-turkiyede-ilk-siraya-yukseldi','No sales in January 2025.',31509)
put('Japan',[320,546,1243,347,706,1407,1018,983,1470,1118,None,None],E,'JAIA "Others" line (almost all Tesla), via Eco-Revo','https://www.eco-revo.blog/energy/202510_evsales','Tesla is not named by JAIA; "Others" is almost only Tesla.',9158+OLD['Japan',11]+OLD['Japan',12])
put('Taiwan',[365,959,1312,163,197,1693,1333,1977,2491,21,None,None],[X,X,D]+[X]*9,'Registrations via TVBS','https://cars.tvbs.com.tw/car-news/286689','Checks: 2,636 in the first quarter, 16,590 for the year.',16590)
put('Portugal',[389,547,1209,302,326,1315,284,233,1204,144,None,None],[X]*7+[D]+[X]*4,'ACAP, via evmag.pt','https://evmag.pt/historico-carros-eletricos-mais-vendidos-2025/','August = year total 7,585 minus the other months.',7585)
put('Thailand',[68,250,310,97,1087,825,222,464,479,284,None,None],[D,X,X,X,X,D,E,X,E,X,X,X],'DLT registrations via Autolife Thailand and Car250','https://autolifethailand.tv/ev-bev-register-brands-jan-sep-2025/','Checks: 628 first quarter, 1,812 after May, 2,637 after June, 3,802 after September, 4,949 for the year. July + September = 701 (Model Y 152 and 327 exact, Model 3 shared in proportion).',4949)
put('Romania',[125,56,39,70,47,25,61,120,103,259,None,None],[X,D,X,X,X,X,X,E,E,X,X,X],'DGPCI / APIA via Autocritica','https://www.autocritica.ro/trends/piata-auto-din-romania-in-octombrie-2025-marcile-din-china-au-atins-o-cota-de-piata-de-5/','August "about 120", September "just over 100"; together 223, from the year total 1,115.',1115)
put('India',[None]*8+[69,40,None,None],X,'VAHAN via Electrek and Autocar India','https://electrek.co/2026/10/06/tesla-india-first-year-under-1000-cars-model-y-l-ramp/','Deliveries started in September 2025. Year: 226.',226)
R=sorted(T.values(),key=lambda r:(r['region'],r['country'],r['month']))
json.dump({'made':MADE,'rows':R},open('scripts/brand_months/tesla_2025.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=0)
json.dump(R,open('.scratch/tesla24/db25.json','w',encoding='utf8'),ensure_ascii=False)
A={**OLD,**{k:r['units'] for k,r in T.items()}};cs=sorted({c for c,_ in A},key=lambda c:-sum(u for (k,_),u in A.items() if k==c))
for c in cs:print(f"{c:20}{sum(k==c for k,_ in A):3}{sum(u for (k,_),u in A.items() if k==c):9,}  missing {[m for m in range(1,13) if (c,m) not in A]}")
print(len(R),'new rows; total',sum(A.values()),'of 1,636,129 deliveries in 2025; us',us)
