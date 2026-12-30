"""py build.py BRAND : merge harvests + site rows -> final/<BRAND>.json rows (one per country month, site 2026 rows win) ; prints checks"""
import json,sys,os,glob
from collections import defaultdict
sys.path.insert(0,'scripts/brand_months')
from gap import L
BR=sys.argv[1];lo=BR.lower();al={'volkswagen':{'volkswagen','vw'},'mercedes-benz':{'mercedes-benz','mercedes','mercedes benz'},'citroen':{'citroen','citroën'},'ds':{'ds','ds automobiles'},'skoda':{'skoda','škoda'},'isuzu':{'isuzu','isuzu ute'},'mitsubishi':{'mitsubishi','mitsubishi motors'},'mg':{'mg','m.g.','mg motor','mg roewe'},'volvo':{'volvo','volvo car sverige'},'land rover':{'land rover','landrover'},'porsche':{'porsche','dr.ing hcf porsche'},'polestar':{'polestar','polestar automotive'},
 'maxus':{'maxus','saic maxus','weststar maxus'},'lamborghini':{'lamborghini','automobili lamborghini s.','automobili lamborghini sp'},'togg':{'togg','togg*'},'lucid':{'lucid','lucid motors'},
 'gwm':{'gwm','great wall','great wall motor','great wall motors','great wall motor company'},'kgm':{'kgm','kg mobility','kgm ssangyong','kgm / ssangyong','kg mobility – ssangyong','ssangyong'},
 'lynk & co':{'lynk & co','lynk & co.','lynk and co','lynk co','lynk&co','lynk&amp;co'},'xpeng':{'xpeng','xpeng motors'},'nio':{'nio','nio nextev sweden'},'zeekr':{'zeekr','zeekr sweden ab'},'wuling':{'wuling','tq wuling'},
 'tata motors':{'tata motors','tata'},'li auto':{'li auto','lixiang'},
 'jetour':{'jetour','jetour soueast'},'icar':{'icar','icaur'},'omoda & jaecoo':{'omoda & jaecoo','omoda&jaecoo','omoda/jaecoo','omoda | jaecoo','omoda jaecoo'},'ora':{'ora','gwm ora'},'mitsubishi fuso':{'mitsubishi fuso','fuso'},
 'dr motor':{'dr motor','dr'},'dongfeng':{'dongfeng','dfm'},'forthing':{'forthing','dongfeng forthing'},'iveco':{'iveco','iveco pegaso'},'gac':{'gac','gac motor'},'aston martin':{'aston martin','馬丁 aston martin','馬丁              aston martin'},
 'mclaren':{'mclaren','mclaren automotive limite'},'lotus':{'lotus','lotus cars sweden'},'rolls-royce':{'rolls-royce','rolls royce','rolls royc','rolls-royce motors cars l'},'caoa chery':{'caoa chery','chery'}}.get(lo,{lo})
SUMS=('cupra','lamborghini','kgm','gwm','lynk & co','omoda & jaecoo','dongfeng','gac','aston martin','rolls-royce','jac')  # written in two ways inside one file: add
CN={'xiaomi':'2026','aito':'2026','li auto':'2026','nio':'2026','xpeng':'2024','zeekr':'2023','avatr':'2025','deepal':'2024','gac aion':'2026','onvo':'2026','jetta':'2026','fangchengbao':'2025','im motors':'2025','voyah':'2024','wey':'2024','hongqi':'2023','neta':'2023','tank':'2022'}  # CPCA counts factory shipments: used only before the year the brand starts to export
NOCN=('wuling','gac trumpchi','lynk & co','jetour','icar','denza','ora','geely galaxy','omoda','jaecoo','gwm','baic','jac','foton','dongfeng','dfsk','gac','aion','mahindra','exeed','roewe','bestune')
SUB={'mercedes-benz':{'mercedes-amg','mercedes amg','mercedes-amg gmbh','mercedes-maybach'},'bmw':{'bmw i'},'mini':{'bmw mini'},'mg':{'mg3','mg4','mg5','mgs6'},'polestar':{'polestar 1','polestar  1','polestar 2'},'land rover':{'range rover'},'bentley':{b for b in ('bentley'+' '*i+str(j) for i in range(20,30) for j in range(100))},'porsche':{'porsche'+' '*27+str(i) for i in range(4)}}.get(lo,set())  # written apart in some registries, added to the brand
B='.scratch/brand_gaps/';import datetime;LAST=(datetime.date.today().replace(day=1)-datetime.timedelta(1)).strftime('%Y-%m')
PREF={'Austria':['stat','evs'],'Belgium':['evs','febiac'],'Czechia':['db','evs','rsv'],'Denmark':['evs','mobility'],'Finland':['db','evs','traficom'],'France':['pfa','evs'],'Germany':['kbapm','kba','evs','db','kbaest'],'Ireland':['evs','db','cso'],'Italy':['unrae','evs'],'Mexico':['gm','brands','inegi','db'],'Netherlands':['evs','rdw'],'Poland':['db','pzpm'],'Spain':['evs','km77'],'Sweden':['mobility','evs'],'Switzerland':['auto','evs','db'],'United Kingdom':['evs','smmt'],'Canada':['gm','fordq','stla','maker','hyundai'],'United States':['gm','ford','stla','maker','tmna','db'],'China':['maker','sohu','cpca','tmcest'],'South Korea':['carcharts','maker','kaida'],'India':['hyundai','kia'],'Vietnam':['tcgroup','hyundai','tmcgroup','vama'],'Thailand':['tmcgroup','tmt','tmtyoy'],'Philippines':['tmcgroup','campi'],'Australia':['vfacts','tmc'],'South Africa':['naamsa'],'Ecuador':['aeade','aeade2'],'Kazakhstan':['kao','vercity']}
PREF['France']=['pfa','evs','aaa','frbyd']  # aaa = AAA Data bulletins, same numbers as evstats
PREF['Spain']=['km77','anfac','evs']  # ANFAC totals; evstats puts cars under the wrong make in Spain
for c,t in {  # company or cleaner files found per brand (30 December 2026); their tags end in the brand name, so they only hold that brand
 'Japan':['jphonda','jpnissan','jp21nissan','jpsubaru','jpdsubaru','jpmazda','jprenault','jpsuzuki','jpmitsubishi','jpbyd'],  # no minicars, as on the site; jada has them
 'Brazil':['anfmb','anfsmb'],'China':['cnbyd','cnhonda','cnnissan','cnmazda'],'United States':['ushonda','usnissan','ussubaru','usdsubaru','usmazda','plestmitsubishi'],
 'Canada':['cahonda','cahondaq','canissan','casubaru','cadsubaru','caestsubaru','camazda','plestmitsubishi'],
 'Thailand':['thhonda','thyoyhonda','thnissan','thdnissan','thsubaru','thdsubaru','thregmazda','thmazda','thyoymazda','thregsmb'],
 'France':['frrenault','pfabmw'],'Australia':['aurenault']}.items():PREF[c]=t+PREF.get(c,[])
PREF['China']=['cnvolvo','plestvolvo']+PREF['China']
for c in('United States','Canada'):PREF[c]=(['usvolvo'] if c=='United States' else ['cavolvo'])+['plestvolvo']+PREF[c]
PREF['Thailand']+=['thregsix'];PREF['Malaysia']=PREF.get('Malaysia',[])+(['mychery'] if lo=='chery' else [])
if lo=='mg':PREF['India']=['inmg']+PREF.get('India',[])  # registrations 2023-25; Rushlane (deliveries to dealers) before
if lo in('volvo','lexus','geely','changan','chery','mg'):PREF['France']=['frvendi']+PREF['France']
PREF['India']=PREF.get('India',[])+['rushlane','inhonda','innissan','inrenault','inskoda','inmaruti suzuki','inbyd']
if lo in('bmw','mini','audi','mercedes-benz'):
    for c in('United States','Canada'):PREF[c]=['prem']+PREF.get(c,[])  # premium_quarters.py
if lo in('bmw','mercedes-benz'):PREF['Finland']=['traficom','evs','db']  # the db rows miss most of these cars
if lo in('seat','cupra'):
    PREF['Germany']=['deseat','evs'];PREF['Switzerland']=['evs','db'];PREF['Mexico']=['vwbrands']+PREF.get('Mexico',[])  # auto-schweiz prints Seat and Cupra as one line
CZ_SUBARU=['evs','rsv','db']
LUX=('land rover','porsche','polestar','jaguar','maxus','ferrari','lamborghini','togg','rivian','lucid')
if lo in LUX:  # lux_quarters.py
    for c in('United States','Canada','China','Turkey'):PREF[c]=['lq'+lo.replace(' ',''),'trtogg']+PREF.get(c,[])
    PREF['Germany']=['delux']+PREF['Germany']  # Land Rover April 2022: the KBA release prints 3,320, the year total leaves 1,200
    PREF['Czechia']=CZ_SUBARU  # the db rows miss a part of these cars
PREF['Thailand']+=['thregten']
PREF['Russian Federation']=['aeb','autostat'] if lo in('toyota','volkswagen','lexus','kia','hyundai') else ['autostat','aeb']  # Autostat is the site's basis; AEB counts vans too, not the parallel imports
PREF['India']+=['intm'];PREF['Vietnam']+=['vnvinfast']
SKIP={('Poland','cepik')}
if lo in('kia','hyundai'):SKIP.add(('Russian Federation','autostat'))  # two counts mixed month by month
if lo=='daihatsu':SKIP.add(('Japan','jada'))  # minicars inside; the site leaves them out
if lo=='vinfast':SKIP.add(('United States','db'))  # spread quarters
if lo in NOCN:SKIP.add(('China','cpca'))
if lo in LUX:SKIP.add(('United States','db'))  # thirds of the quarter
if lo=='polestar':SKIP|={('China','cpca'),('China','sohu')}  # factory shipments, nearly all exported
if lo in('geely','changan','chery','mg','volvo'):SKIP.add(('China','cpca'))  # factory shipments include the exports: half of Chery's cars
if lo=='chery':SKIP|={('Malaysia','jpj'),('Brazil','fenabrave')}  # the register mixes in Omoda and Jaecoo; Brazil's Caoa Chery is its own brand on the site
US6={('United States','2026-%02d'%m) for m in range(1,7)}  # the site's months there are thirds of the quarter
FORCE={'Toyota':US6|{('Canada','2026-02'),('Canada','2026-03')},'Hyundai':US6|{('Vietnam','2026-05')},'Kia':US6|{('Canada','2026-%02d'%m) for m in range(1,7)}}
FORCE['Lexus']=FORCE['Toyota']
for b in('Chevrolet','Buick','GMC','Cadillac'):FORCE[b]={(c,'2026-%02d'%m) for c in('United States','Canada') for m in range(1,10)}  # thirds of the quarter there
for b in('Ford','Lincoln','Jeep','Ram','Dodge','Chrysler','Fiat','Alfa Romeo'):FORCE[b]=FORCE['GMC']
US6s=US6;CA=lambda *ms:{('Canada','2026-%02d'%m) for m in ms}
FORCE['Honda']=US6s|CA(1,2,3,4,5,6,7,8,10)|{('Brazil','2026-%02d'%m) for m in(2,3,5)}
FORCE['Acura']=US6s|CA(1,2,3,4,5,6,10)
FORCE['Nissan']=FORCE['Infiniti']=FORCE['GMC']
FORCE['Subaru']=US6s|CA(1,2,3,10)|{('South Africa','2026-09')}
FORCE['Mazda']=US6s|{('South Africa','2026-09')}|{('China','2026-%02d'%m) for m in range(1,13)}  # the site has factory shipments with exports
FORCE['Renault']={('Brazil','2026-07')}
for b in('BMW','Mini','Audi','Mercedes-Benz'):FORCE[b]=FORCE['GMC']
FORCE['Mercedes-Benz']=FORCE['GMC']|{('Brazil','2026-%02d'%m) for m in range(1,8)}  # the site mixes cars and vans there
FORCE['Mitsubishi']=FORCE['GMC']
FORCE['Volvo']=FORCE['GMC']|{('Brazil','2026-10'),('Brazil','2026-11')}  # these and the ones below: the site only has the electric cars
FORCE['MG']={('France','2026-%02d'%m) for m in range(1,13)}|{('Brazil','2026-%02d'%m) for m in(7,8,10,11)}|{('Indonesia','2026-10'),('Indonesia','2026-11')}  # France: site corrected 30 December 2026, but new months from model lists fall short again; use vendiauto
FORCE['Chery']={('Indonesia','2026-10')}
for b in('Porsche','Land Rover','Jaguar'):FORCE[b]=FORCE['GMC']
for b in('Polestar','Lucid'):FORCE[b]={k for k in FORCE['GMC'] if k[0]=='United States'}
FORCE['Porsche']=FORCE['Porsche']|{('Brazil','2026-10'),('Brazil','2026-11')}  # model list only
FORCE['Rivian']=FORCE['GMC']  # Canada is inside the US number
for b in('Ferrari','Lamborghini'):FORCE[b]={k for k in FORCE['GMC'] if k[0]=='Canada'}  # the same guess repeated each quarter
FORCE['Genesis']=US6
FORCE=FORCE.get(BR,set())
H=defaultdict(dict)
for f in glob.glob(B+'harvest/*.json'):
    c,t=os.path.basename(f)[:-5].split('__')
    if (c,t) not in SKIP:H[c][t]=json.load(open(f,encoding='utf8'))
S=L('manufacturer-monthly-data.js');Y=L('manufacturer-yearly-data.js')
kind=json.load(open(B+'toyota/us_kind.json')) if BR in('Toyota','Lexus') else {}
DER={('Germany',k) for k in('2021-02','2021-10','2022-10','2026-08')}|{('Turkey','2024-05')}|{('Colombia',k) for k in('2021-01','2021-05','2022-01','2024-07','2025-12')}|{('Ecuador',k) for k in('2022-05','2022-07','2023-01','2023-03','2023-05','2023-07')}|{('Uzbekistan','2026-02'),('Uzbekistan','2026-03')}
DTAG={'delux','thdisuzu','thyoyhonda','thdnissan','phdnissan','sednissan','usdsubaru','cadsubaru','jpdsubaru','thdsubaru','cosubaru','kzsubaru','sesubaru','thyoymazda','semazda','phdmazda','aurenault','derenault','serenault','cnbyd'}
DMON={(t,y+'-'+m) for t,y,ms in [('idisuzu','2025','05 12'),('deseat','2021','02 10'),('deseat','2022','03 04 10 12'),('cnhonda','2023','05'),('cnhonda','2024','03'),('idhonda','2021','06 12'),('idhonda','2022','02 06 12'),('idhonda','2023','02 12'),('idhonda','2024','06 12'),('idhonda','2025','05 12'),
 ('thhonda','2022','06 10 12'),('thhonda','2023','12'),('thhonda','2024','03 10 12'),('thhonda','2025','04 12'),('inhonda','2025','10'),('jpmazda','2021','01 02 03 04 05 06 07 08 09 10 11 12'),('thregmazda','2024','12'),
 ('thmazda','2021','06'),('thmazda','2022','03 07'),('thmazda','2023','12'),('thmazda','2024','12'),('corenault','2021','01'),('marenault','2021','02 03 04 05 06 07 08 09 10 11 12'),('marenault','2022','01 02 03 04 05 06 07 08 09'),
 ('krrenault','2021','08 10'),('trrenault','2021','10'),('trrenault','2025','02'),('anfac','2025','01'),('idsmb','2024','06 12'),('idsmb','2025','12'),('anfac','2026','01'),('trtogg','2023','06'),('trtogg','2024','09'),('trtogg','2025','02'),('autostat','2024','01'),('autostat','2023','01'),('vnvinfast','2025','01 02 03'),('iddetik','2024','06 12')] for m in ms.split()}
R={}
for c in H:
    pr=CZ_SUBARU if (c,lo)==('Czechia','subaru') else PREF.get(c,[])
    order=pr+[t for t in H[c] if t not in pr]
    for t in order:
        h=H[c].get(t)
        if not h:continue
        for ym,x in h['data'].items():
            if ym>LAST or ym<'2021' or (c,ym) in R or (BR,c,ym,t)==('DS','Spain','2025-02','evs'):continue  # that one: 4 cars, misread
            if c=='Mexico' and lo=='chrysler' and t!='brands':continue  # INEGI's Chrysler line is the whole group
            if t=='frvendi' and not x.get(BR) or (c,lo,ym)==('France','mg','2021-03'):continue
            if (c,ym,lo)==('Russian Federation','2023-08','tank') and t=='aeb':continue  # July printed twice
            if (c,t,lo)==('Sweden','mobility','polestar') and '2021-09'<=ym<='2021-11':continue  # row misread, 1-0-0
            if (c,t,lo)==('Kazakhstan','vercity','chery') and ym<'2023':continue  # Exeed inside
            if (c,t,lo) in(('Uruguay','acau','ram'),('Uruguay','acau','mitsubishi')):continue  # cars and SUVs only, Ram sells pickups
            A=al
            if lo=='caoa chery' and c!='Brazil' or lo=='dr motor' and c!='Italy' or lo=='dr' and c=='Italy':continue  # named that way on the site only there
            if c=='China' and t=='cpca' and lo in CN and ym>=CN[lo]:continue
            if (c,t)==('United Kingdom','evs'):  # evstats writes Vauxhall as Opel
                if lo=='opel':continue
                if lo=='vauxhall':A={'opel'}
            vs=[v for k,v in x.items() if k.strip().lower() in A and v is not None]
            v=sum(vs) if vs and (lo in SUMS or (c,lo)==('Malaysia','maxus') or lo=='mercedes-benz' and c=='Luxembourg') else next(iter(vs),None)  # these are written in two ways inside one file
            if SUB and (v is not None or lo in('mini','polestar')):
                w=sum(u for k,u in x.items() if k.strip().lower() in SUB and u and u>0);v=(v or 0)+w if v is not None or w else v
            if v is None or v<0:continue
            if v==0 and (lo in('toyota','volkswagen') or lo=='ineos' and c=='United States' or c=='India' or c=='China' and lo in('mini','skoda','smart','suzuki','mitsubishi')):continue  # left out of the list, not a zero
            vt='exact'
            if t in('prem','tmcest','kbaest','fordq','stla','cahondaq','canissan','trestnissan','caestsubaru','plestmazda','trestrenault','plestmitsubishi','plestvolvo') or t[:2]=='lq' or t=='gm' and c!='Mexico':vt='estimate'  # GM: US and Canada publish quarters only
            elif t=='tmcgroup' or t=='naamsa' and lo in('toyota','volkswagen','bmw'):vt='group'
            elif c=='United States' and lo=='volkswagen':vt='estimate'  # VW of America publishes quarters only
            elif t=='tmna':vt='exact' if kind.get(ym)=='exact' else 'derived'
            elif c=='Australia' and t=='tmc':vt='derived'
            elif c=='Japan' and ym<'2022' and lo=='toyota':vt='derived'
            elif c in('Romania','Peru') and ym[5:]!='01':vt='derived'
            elif t in('yeardiff','tmtyoy') or (c,ym)==('Poland','2021-07'):vt='derived'
            elif (c,ym) in DER or t in DTAG or (t,ym) in DMON:vt='derived'
            elif c=='Israel':vt='registry'
            R[c,ym]=dict(country=c,ym=ym,units=int(v),vt=vt,source=h['source'],url=h['url'],basis=h['basis'],tag=t)
n=0
for c,rs in S.items():
    for r in rs:
        if r['brand'].lower() in al and r['year_month']<=LAST:
            if lo in('caoa chery','dr motor') and r['brand']!=BR:continue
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
