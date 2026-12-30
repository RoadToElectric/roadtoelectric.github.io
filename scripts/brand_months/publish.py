"""py publish.py BRAND... : final/<BRAND>.json -> assets/brand-monthly-data.js (only months the page's brand table does not have, other brands kept) and final/db_<BRAND>.json"""
import json,sys,os,collections,datetime
sys.path.insert(0,'scripts/brand_months')
from gap import L
F='assets/brand-monthly-data.js';B='.scratch/brand_gaps/final/'
mb,yb,cm=L('manufacturer-monthly-data.js'),L('manufacturer-yearly-data.js'),L('country-monthly-data.js')
cur=L('brand-monthly-data.js') if os.path.exists(F) else {}
VT={'group':'company_group','registry':'registry_count'}
CONT=json.load(open(B+'regions.json')) if os.path.exists(B+'regions.json') else {}
for BR in sys.argv[1:]:
    R=json.load(open(B+BR+'.json',encoding='utf8'));M=collections.defaultdict(dict);Y=collections.defaultdict(dict);S=collections.defaultdict(list);tab=collections.defaultdict(set);skip=[]
    for c,rs in mb.items():
        for r in rs:tab[c].add(r['year_month'])
    for r in R:
        c,m=r['country'],r['ym'];S[c,m[:4]].append(r)
        if m in tab[c]:
            if r['tag']!='site':skip.append((c,m))
            continue
        k=next((x for x in cm.get(c,[]) if x['ym']==m),None);mk=k['total'] if k and k['total']>r['units'] else None
        fl={'estimate':1,'group':2}.get(r['vt'],0)
        M[c][m]=[r['units'],mk]+([fl] if fl else [])
    for (c,y),rs in S.items():
        if y=='2026' or len(rs)<12:continue
        if any(x['year']==int(y) and x['brand']==BR for x in yb.get(c,[])):continue
        k=[x['total'] for x in cm.get(c,[]) if x['ym'][:4]==y];u=sum(r['units'] for r in rs)
        fl=max({'estimate':1,'group':2}.get(r['vt'],0) for r in rs);yt=sum(x['total'] or 0 for x in yb.get(c,[]) if x['year']==int(y))
        Y[c][y]=[u,sum(k) if len(k)==12 else None]+([fl] if fl else [])
    cur[BR]={'months':M,'years':Y}
    print(BR,'overlay months',sum(map(len,M.values())),'countries',len(M),'years',sum(map(len,Y.values())),'table month exists without brand:',len(skip),skip[:20])
    db=[dict(brand=BR,region=CONT.get(r['country']),country=r['country'],year=int(r['ym'][:4]),month=int(r['ym'][5:]),year_month=r['ym'],units=r['units'],value_type=VT.get(r['vt'],r['vt']),sources=r['source'],source_url=r['url'],basis=r['basis'],notes=None,date_updated=datetime.date.today().isoformat()) for r in R]
    json.dump(db,open(B+f'db_{BR}.json','w',encoding='utf8'),ensure_ascii=False)
open(F,'w',encoding='utf8',newline='\n').write('''// Units of one brand for the months and years that have no full brand table (month: [units, market or null, flag]; year: the same). Flag 1 = estimate, 2 = company figure that includes the sister brand (Lexus).
// Only manufacturers.html uses it, and only while that brand alone is picked. Built by scripts/brand_months/update.py; the same rows with sources are in the Supabase table brand_sales_country_month.
const BRAND_MONTHLY_EXTRA = '''+json.dumps(cur,separators=(',',':'),ensure_ascii=False)+';\n')
print(os.path.getsize(F))
