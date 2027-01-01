"""Tesla by country and month for 2024 (built 2027-01-01 on Frank's request).
Registry / trade-group months come from the harvest store (build.py Tesla); the rest is typed below with its source and a check on the published total.
Writes tesla_2024.json (rows + countries with a year figure only), the review workbook, and the rows for the Supabase table tesla_sales_country_month:
  py scripts/brand_months/tesla_2024.py
  py scripts/db_load.py tesla_sales_country_month .scratch/tesla24/db.json --key country,year_month --apply"""
import json,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as CL
MADE='2027-01-01'
H=[r for r in json.load(open('.scratch/brand_gaps/final/Tesla.json',encoding='utf8')) if r['ym'][:4]=='2024']
REG={**{c:'Americas' for c in('Canada','Chile','Guatemala','United States')},**{c:'Asia-Pacific' for c in('Australia','China','Hong Kong','Japan','Malaysia','New Zealand','Singapore','South Korea','Taiwan','Thailand')},'Israel':'Middle East'}
T={}
def put(c,vals,vt,src,url,note=None,total=None):
    """vals: 12 numbers (None = no figure); vt: one type or 12"""
    for i,v in enumerate(vals):
        if v is None: continue
        t=vt if isinstance(vt,str) else vt[i]
        T[c,i+1]=dict(region=REG.get(c,'Europe'),country=c,year=2024,month=i+1,year_month=f'2024-{i+1:02d}',units=v,value_type='zero' if v==0 else t,sources=src,source_url=url,notes=note,date_updated=MADE)
    if total is not None: assert sum(v or 0 for v in vals)==total,(c,sum(v or 0 for v in vals),total)
# 1. harvest store, except the countries typed below
SKIP={'China','United States','Denmark','Norway','Poland','Romania'}
for r in H:
    if r['country'] in SKIP: continue
    vt='exact' if r['vt']=='registry' else r['vt']
    T[r['country'],int(r['ym'][5:])]=dict(region=REG.get(r['country'],'Europe'),country=r['country'],year=2024,month=int(r['ym'][5:]),year_month=r['ym'],units=r['units'],value_type=vt,sources=r['source'],source_url=r['url'],notes=r['basis'],date_updated=MADE)
Z={'Israel':('Ministry of Transport registry (data.gov.il)','https://data.gov.il/dataset/private-and-commercial-vehicles'),'Bosnia-Herzegovina':('ProAuto.ba monthly table by make','https://proauto.ba/'),'Guatemala':('SAT vehicle register (light vehicles)','https://portal.sat.gob.gt/portal/parque-vehicular/')}
for c,(s,u) in Z.items():      # full tables of every make: no Tesla line = none
    for m in range(1,13):
        if (c,m) not in T: put(c,[0 if i+1==m else None for i in range(12)],'zero',s,u,'The source lists every make; no Tesla that month.')
OFV=[r for r in sorted(H,key=lambda r:r['ym']) if r['country']=='Norway'];assert len(OFV)==6
# 2. typed
X,D,E='exact','derived','estimate'
put('China',[39881,30141,62398,31421,55215,59261,46227,63456,72200,40485,73490,82927],X,'CPCA retail (domestic only, no exports), via CnEVPost','https://cnevpost.com/2025/01/09/tesla-sells-82927-china-dec-2024/','Shanghai factory shipments minus exports. The factory shipments (916,660 in 2024) are not used: they include the exported cars.',657102)
QT=[140187,164264,166923,162388];BEV=[82336,74141,96743,99313,107423,100242,113327,118961,104977,98289,114564,133103];us=[]
for q,t in enumerate(QT):
    w=BEV[q*3:q*3+3];v=[round(t*x/sum(w)) for x in w];v[2]+=t-sum(v);us+=v
put('United States',us,E,'Cox Automotive / Kelley Blue Book quarterly EV sales reports','https://www.coxautoinc.com/insights/q4-2024-ev-sales/','Quarter totals 140,187 / 164,264 / 166,923 / 162,388 are the published Cox estimates; each is shared over its 3 months with the US electric-car sales of the month (Argonne). Tesla publishes no US figure.',633762)
put('Canada',[3560,3397,3403,6061,6061,5518,4432,4432,4036,4812,4186,4402],E,'GoodCarBadCar estimates','https://www.goodcarbadcar.net/tesla-canada-sales-figures/','Estimate (quarters 10,360 / 17,640 / 12,900 / 13,400). Drive Tesla gives about 55,000 for the year; our older yearly figure is 43,140.',54300)
put('Norway',[1110,1777,2234,873,832,3672]+[r['units'] for r in OFV],[D,X,D,D,X,X]+[X]*6,'OFV, via Bil24, Bilnytt and Electrek (January-June); OFV report (July-December)','https://bil24.no/hybridene-gir-seg-ikke-elbilandelen-tilbake','Checks: 2,887 after February, 5,121 after March, 6,826 after May, 10,498 after June, 24,259 for the year.',24259)
put('Denmark',[763,1086,1708,549,1065,3336,707,811,1853,723,1052,2377],[X,X,D,D,D,D,D,D,D,D,D,D],'Mobility Denmark, first published figures (site captures, Electrek, Reuters, The Local)','https://mobility.dk/nyregistreringer/','Checks: 4,106 after April, 8,507 after June, 10,025 after August, 13,653 after November, 16,030 for the year.',16030)
put('Portugal',[549,1155,1184,451,906,1225,551,181,1025,349,801,1383],[X,D,X,X,X,D,D,X,X,X,X,D],'ACAP, via evmag.pt, Observador and Renascenca','https://evmag.pt/quota-de-mercado-dos-bev-desce-com-oscilacoes-da-tesla/','Checks: 2,888 after March, 5,470 after June, 7,227 after September, 9,760 for the year.',9760)
put('Japan',[309,386,660,183,450,759,317,462,528,340,521,757],E,'JAIA "Others" line (almost all Tesla), via Eco-Revo','https://www.eco-revo.blog/energy/202412_evsales','Tesla is not named by JAIA; "Others" is almost only Tesla.',5672)
put('Taiwan',[12,8,2135,11,1824,3898,645,906,2261,512,1152,1912],[X,D,X,X]+[X]*8,'Registrations via TVBS','https://cars.tvbs.com.tw/car-news/230725','Checks: 7,888 after June, 11,700 after September, 12,212 after October.',15276)
th=[52,670,566,224,384,554,86,451,426,106,240,361]
put('Thailand',th,[X,X,D,X,X,X,X,X,X,E,E,E],'DLT registrations via Autolife Thailand, WapCar (January) and Motorist (July)','https://autolifethailand.tv/total-ev-bev-register-2024-thailand/','Year 4,121 published. October-December: Model 3 exact (92 / 208 / 312), the 95 Model Y of the three months shared in proportion.');assert abs(sum(th)-4121)<=1
put('Iceland',[12,24,51,23,36,77,29,43,53,74,53,87],X,'Samgongustofa vehicle registry (new passenger cars)','https://bifreidatolur.samgongustofa.is/#nyskraningar',None,562)
put('Poland',[173,383,584,235,341,786,164,166,562,170,217,382],X,'CEPiK vehicle register (new passenger cars)','https://api.cepik.gov.pl/','Register count, about 7% below the trade figure (PZPM: 838 in June, 587 in September; 4,490 for the year).',4163)
put('Romania',[564,295,161,None,None,None,222,None,None,164,86,None],[X,D,D,X,X,X,X,X,X,X,X,X],'ACAROM / DGPCI, via Romania Insider and Autocritica','https://www.romania-insider.com/society/tesla-sales-romania-first-quarter-2024','First quarter 1,020. The other months were not published. Year: about 2,525 (Model 3 1,679 + Model Y 846).')
YEAR=[('Hungary',2007,'DataHouse via villanyautosok.hu','https://villanyautosok.hu/2025/01/15/villamteszt-volvo-ex90-twin-motor-performance/',''),
 ('Slovenia',853,'EAFO (EU Commission)','https://alternative-fuels-observatory.ec.europa.eu/node/1214',''),
 ('Croatia',601,'Promocija plus via The Dubrovnik Times','https://www.thedubrovniktimes.com/news/croatia/item/17368-skoda-leads-the-pack-as-croatia-s-top-selling-car-in-2024',''),
 ('Slovakia',521,'EAFO (EU Commission)','https://alternative-fuels-observatory.ec.europa.eu/general-information/news/slovakia-2024-bevs-238-market-share-phevs-241',''),
 ('Bulgaria',163,'EAFO (EU Commission)','https://alternative-fuels-observatory.ec.europa.eu/node/1204','Model Y 85 + Model 3 78 only'),
 ('Romania',2525,'EAFO (EU Commission)','https://alternative-fuels-observatory.ec.europa.eu/node/1206','Model 3 1,679 + Model Y 846 only'),
 ('Chile',948,'our yearly table (ANAC)','https://www.anac.cl/','5 months published'),
 ('Georgia',1635,'our yearly table','','')]
R=sorted(T.values(),key=lambda r:(r['region'],r['country'],r['month']))
cs=sorted({r['country'] for r in R});S={c:sum(r['units'] for r in R if r['country']==c) for c in cs};N={c:sum(r['country']==c for r in R) for c in cs}
best={**S,**{c:max(v,S.get(c,0)) for c,v,*_ in YEAR}};WORLD=1789226
json.dump({'made':MADE,'world_deliveries':WORLD,'rows':R,'years_only':[dict(country=a,units=b,source=s,url=u,note=n) for a,b,s,u,n in YEAR]},open('scripts/brand_months/tesla_2024.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=0)
os.makedirs('.scratch/tesla24',exist_ok=True);json.dump(R,open('.scratch/tesla24/db.json','w',encoding='utf8'),ensure_ascii=False)
wb=Workbook();ws=wb.active;ws.title='2024 by month';ws['A1']='Tesla 2024 by country and month';ws['A1'].font=Font(bold=True,size=14)
ws['A2']='White = published figure, blue = difference of two published totals, yellow = estimate, grey = no figure. Registrations or retail sales in the country; no factory exports.'
def head(w,r,v):
    for i,x in enumerate(v,1):
        k=w.cell(r,i,x);k.font=Font(bold=True,color='FFFFFF');k.fill=PatternFill('solid',fgColor='1F3864');k.alignment=Alignment(wrap_text=True)
head(ws,4,['Region','Country']+'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()+['Sum of months','Months','Year figure']);n=5
FC={D:'DDEBF7',E:'FFF2CC'};yr={a:b for a,b,*_ in YEAR}
for c in sorted(best,key=lambda c:-best[c]):
    ws.cell(n,1,REG.get(c,'Europe' if c!='Georgia' else 'Asia-Pacific'));ws.cell(n,2,c)
    for m in range(1,13):
        k=ws.cell(n,2+m);r=T.get((c,m))
        if r:
            k.value=r['units'];k.number_format='#,##0'
            if r['value_type'] in FC:k.fill=PatternFill('solid',fgColor=FC[r['value_type']])
        else:k.fill=PatternFill('solid',fgColor='D9D9D9')
    ws.cell(n,15,f'=SUM(C{n}:N{n})').number_format='#,##0';ws.cell(n,16,f'=COUNT(C{n}:N{n})');ws.cell(n,17,yr[c] if c in yr else f'=O{n}').number_format='#,##0';n+=1
ws.cell(n,2,'Total of these countries').font=Font(bold=True);ws.cell(n,17,f'=SUM(Q5:Q{n-1})').number_format='#,##0'
ws.cell(n+1,2,'Tesla worldwide deliveries 2024');ws.cell(n+1,17,WORLD).number_format='#,##0';ws.cell(n+2,2,'Deliveries minus these countries (negative: the US and Canada estimates are probably too high; registrations also differ in timing)');ws.cell(n+2,17,f'=Q{n+1}-Q{n}').number_format='#,##0'
ws.freeze_panes='C5';ws.column_dimensions['A'].width=14;ws.column_dimensions['B'].width=30
w2=wb.create_sheet('Sources');head(w2,1,['Country','Month','Units','Type','Source','URL','Note'])
for r in R:w2.append([r['country'],r['year_month'],r['units'],r['value_type'],r['sources'],r['source_url'],r['notes']])
for a,b,s,u,t in YEAR:w2.append([a,'2024 (year)',b,'year only',s,u,t])
for i,x in enumerate((20,12,10,11,60,60,80),1):w2.column_dimensions[CL(i)].width=x
w2.freeze_panes='A2';wb.save('C:/Z_Frank/Claude/RoadToElectric/Working_Files/World_tesla_monthly_2024_v1.xlsx')
for c in sorted(best,key=lambda c:-best[c]):print(f'{c:20}{N.get(c,0):3}{S.get(c,0):9,}{best[c]:9,}')
print(len(R),'rows',len(cs),'countries; full 12:',sum(v==12 for v in N.values()),'sum',sum(best.values()),'of',WORLD,round(100*sum(best.values())/WORLD,1),'%; us',us)
