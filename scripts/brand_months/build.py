"""py build.py BRAND : merge harvests + site rows -> final/<BRAND>.json rows (one per country month, site 2026 rows win) ; prints checks"""
import json,sys,os,glob
from collections import defaultdict
sys.path.insert(0,'scripts/brand_months')
from gap import L
BR=sys.argv[1];lo=BR.lower();al={'volkswagen':{'volkswagen','vw'},'citroen':{'citroen','citroën'},'ds':{'ds','ds automobiles'}}.get(lo,{lo})
B='.scratch/brand_gaps/';import datetime;LAST=(datetime.date.today().replace(day=1)-datetime.timedelta(1)).strftime('%Y-%m')
PREF={'Austria':['stat','evs'],'Belgium':['evs','febiac'],'Czechia':['db','evs','rsv'],'Denmark':['evs','mobility'],'Finland':['db','evs','traficom'],'France':['pfa','evs'],'Germany':['kbapm','kba','evs','db','kbaest'],'Ireland':['evs','db','cso'],'Italy':['unrae','evs'],'Mexico':['gm','brands','inegi','db'],'Netherlands':['evs','rdw'],'Poland':['db','pzpm'],'Spain':['evs','km77'],'Sweden':['mobility','evs'],'Switzerland':['auto','evs','db'],'United Kingdom':['evs','smmt'],'Canada':['gm','fordq','stla','maker','hyundai'],'United States':['gm','ford','stla','maker','tmna','db'],'China':['maker','sohu','cpca','tmcest'],'South Korea':['carcharts','maker','kaida'],'India':['hyundai','kia'],'Vietnam':['tcgroup','hyundai','tmcgroup','vama'],'Thailand':['tmcgroup','tmt','tmtyoy'],'Philippines':['tmcgroup','campi'],'Australia':['vfacts','tmc'],'South Africa':['naamsa'],'Ecuador':['aeade','aeade2'],'Kazakhstan':['kao','vercity']}
SKIP={('Poland','cepik')}
US6={('United States','2026-%02d'%m) for m in range(1,7)}  # the site's months there are thirds of the quarter
FORCE={'Toyota':US6|{('Canada','2026-02'),('Canada','2026-03')},'Hyundai':US6|{('Vietnam','2026-05')},'Kia':US6|{('Canada','2026-%02d'%m) for m in range(1,7)}}
FORCE['Lexus']=FORCE['Toyota']
for b in('Chevrolet','Buick','GMC','Cadillac'):FORCE[b]={(c,'2026-%02d'%m) for c in('United States','Canada') for m in range(1,10)}  # thirds of the quarter there
for b in('Ford','Lincoln','Jeep','Ram','Dodge','Chrysler','Fiat','Alfa Romeo'):FORCE[b]=FORCE['GMC']
FORCE=FORCE.get(BR,set())
H=defaultdict(dict)
for f in glob.glob(B+'harvest/*.json'):
    c,t=os.path.basename(f)[:-5].split('__')
    if (c,t) not in SKIP:H[c][t]=json.load(open(f,encoding='utf8'))
S=L('manufacturer-monthly-data.js');Y=L('manufacturer-yearly-data.js')
kind=json.load(open(B+'toyota/us_kind.json')) if BR in('Toyota','Lexus') else {}
DER={('Germany',k) for k in('2021-02','2021-10','2022-10','2026-08')}|{('Turkey','2024-05')}|{('Colombia',k) for k in('2021-01','2021-05','2022-01','2024-07','2025-12')}|{('Ecuador',k) for k in('2022-05','2022-07','2023-01','2023-03','2023-05','2023-07')}|{('Uzbekistan','2026-02'),('Uzbekistan','2026-03')}
R={}
for c in H:
    order=PREF.get(c,[])+[t for t in H[c] if t not in PREF.get(c,[])]
    for t in order:
        h=H[c].get(t)
        if not h:continue
        for ym,x in h['data'].items():
            if ym>LAST or ym<'2021' or (c,ym) in R or (BR,c,ym)==('DS','Spain','2025-02'):continue  # that one: 4 cars, misread
            if c=='Mexico' and lo=='chrysler' and t!='brands':continue  # INEGI's Chrysler line is the whole group
            A=al
            if (c,t)==('United Kingdom','evs'):  # evstats writes Vauxhall as Opel
                if lo=='opel':continue
                if lo=='vauxhall':A={'opel'}
            v=next((v for k,v in x.items() if k.strip().lower() in A),None)
            if v is None or v<0:continue
            if v==0 and (lo in('toyota','volkswagen') or c=='India'):continue
            vt='exact'
            if t in('tmcest','kbaest','fordq','stla') or t=='gm' and c!='Mexico':vt='estimate'  # GM: US and Canada publish quarters only
            elif t=='tmcgroup' or t=='naamsa' and lo in('toyota','volkswagen'):vt='group'
            elif c=='United States' and lo=='volkswagen':vt='estimate'  # VW of America publishes quarters only
            elif t=='tmna':vt='exact' if kind.get(ym)=='exact' else 'derived'
            elif c=='Australia' and t=='tmc':vt='derived'
            elif c=='Japan' and ym<'2022' and lo=='toyota':vt='derived'
            elif c in('Romania','Peru') and ym[5:]!='01':vt='derived'
            elif t in('yeardiff','tmtyoy') or (c,ym)==('Poland','2021-07'):vt='derived'
            elif (c,ym) in DER:vt='derived'
            elif c=='Israel':vt='registry'
            R[c,ym]=dict(country=c,ym=ym,units=int(v),vt=vt,source=h['source'],url=h['url'],basis=h['basis'],tag=t)
n=0
for c,rs in S.items():
    for r in rs:
        if r['brand'].lower() in al and r['year_month']<=LAST:
            if (c,r['year_month']) in FORCE:continue
            if r['total'] is None:continue
            o=R.get((c,r['year_month']));n+=1
            R[c,r['year_month']]=dict(country=c,ym=r['year_month'],units=int(round(r['total'])),vt='bscb' if r.get('source_type')=='bscb' else 'site',source=o['source'] if o and o['units']==r['total'] else 'Site brand table (national source of the country, see methodology)',url=o['url'] if o and o['units']==r['total'] else None,basis=o['basis'] if o and o['units']==r['total'] else 'same row as sales_manufacturer_country_month',tag='site',st=r.get('source_type'),alt=o and [o['units'],o['tag']])
if lo=='volkswagen':
    for (c,ym),r in R.items():
        if c=='United States':r['vt']='estimate';r['basis']='company reports quarters only; months are an estimate inside the published quarter'
os.makedirs(B+'final',exist_ok=True)
json.dump(sorted(R.values(),key=lambda r:(r['country'],r['ym'])),open(B+f'final/{BR}.json','w',encoding='utf8'),ensure_ascii=False)
C=defaultdict(lambda:defaultdict(int));N=defaultdict(lambda:defaultdict(int))
for (c,ym),r in R.items():C[c][ym[:4]]+=1;N[c][ym[:4]]+=r['units']
print(len(R),'rows',len(C),'countries; site rows',n,'full 2021-25:',sum(all(C[c][str(y)]==12 for y in range(2021,2026)) for c in C),'full 2026:',sum(C[c]['2026']==11 for c in C))
for c in sorted(C):
    y={r['year']:r['total'] for r in Y.get(c,[]) if r['brand'].lower() in al}
    bad=[(yy,N[c][str(yy)],y[yy]) for yy in range(2021,2026) if C[c][str(yy)]==12 and y.get(yy) and abs(N[c][str(yy)]-y[yy])>.01*y[yy]]
    print(f'{c:20}',' '.join(f'{C[c][str(y)]:2}' for y in range(2021,2027)),'year mismatch' if bad else '',bad or '')
