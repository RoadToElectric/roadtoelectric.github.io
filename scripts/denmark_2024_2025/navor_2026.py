"""Navor E5 (DFSK, sold only as a plug-in hybrid) 2026: electric -> plug-in hybrid in the four site files and Supabase. Done once on 2027-01-01; running it again changes nothing."""
import json,subprocess,sys
sys.path.insert(0,'scripts')
import psycopg2
from db_load import database_url
Q={'2026-01':35,'2026-02':56,'2026-03':63,'2026-04':84,'2026-05':70,2026:308}
def patch(b,key,model):
    t=b.decode('utf8');i=t.index('{',t.index('='));o,n=json.JSONDecoder().raw_decode(t[i:]);src=t[i:i+n]
    ea=json.dumps(o,separators=(',',':'))==src;assert ea or json.dumps(o,separators=(',',':'),ensure_ascii=False)==src
    c=0
    for r in o['Denmark']:
        q=Q.get(r[key])
        if q and r['brand']=='Other (unclassified)' and (not model or r['model']=='E5') and r['bev']==q and r['phev']==0: r['bev']-=q;r['phev']+=q;c+=1
    return (t[:i]+json.dumps(o,separators=(',',':'),ensure_ascii=ea)+t[i+n:]).encode('utf8'),c
for f,k,m in(('manufacturer-monthly-data.js','year_month',0),('manufacturer-model-monthly-data.js','year_month',1),('manufacturer-yearly-data.js','year',0),('manufacturer-model-yearly-data.js','year',1)):
    f='assets/'+f;h=subprocess.run(['git','show','HEAD:'+f],capture_output=True,check=True).stdout
    (nh,a),(nw,b)=patch(h,k,m),patch(open(f,'rb').read(),k,m);print(f,a,b);assert a==b
    open(f,'wb').write(nw);s=subprocess.run(['git','hash-object','-w','--stdin'],input=nh,capture_output=True,check=True).stdout.decode().strip()
    subprocess.run(['git','update-index','--cacheinfo','100644,%s,%s'%(s,f)],check=True)
c=psycopg2.connect(database_url());x=c.cursor()
for t,w in(('sales_manufacturer_country_model_month'," and model='E5'"),('sales_manufacturer_country_month','')):
    n=0
    for k,q in Q.items():
        if k==2026: continue
        x.execute(f"update {t} set nb_bev=nb_bev-%s,nb_phev=coalesce(nb_phev,0)+%s,date_updated=now(),notes=coalesce(notes,'')||' | 2027-01-01: Navor E5 moved from electric to plug-in hybrid.' where country='Denmark' and brand='Other (unclassified)' and year_month=%s and nb_bev=%s and coalesce(nb_phev,0)=0{w}",(q,q,k,q));n+=x.rowcount
    print(t,n);assert n in(0,5)
c.commit()
