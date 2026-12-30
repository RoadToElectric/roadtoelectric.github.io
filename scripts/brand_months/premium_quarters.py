"""BMW, MINI, Audi, Mercedes-Benz: company quarters, US + Canada -> months estimated inside the quarter (real month-to-month market).
Add a quarter: append the numbers, rerun, then update.py for the four brands. A None joins its quarter to the next one (half-year known only).
US: press.bmwgroup.com/usa (BMW, MINI), Audi of America quarterly release, media.mbusa.com/sales (cars + vans; rounded to 100 since 2025).
Canada: BMW, MINI, Audi = GoodCarBadCar quarter sums; Mercedes = media.mercedes-benz.ca quarterly releases (cars + vans)."""
import sys,csv,io,zipfile
sys.path[:0]=['.scratch/brand_gaps','scripts/brand_months']
import hv
from gap import L
US={'BMW':{2021:(71433,96561,75619,93031),2022:(73714,78905,78031,101738),2023:(82466,87948,83949,107881),2024:(84475,91237,78128,117506),2025:(87615,90884,96886,113512),2026:(84231,102713,100210)},
'Mini':{2021:(6285,9340,6445,7860),2022:(6876,5131,7178,10319),2023:(7283,7585,7901,10728),2024:(6369,5898,5284,8748),2025:(6976,7616,7270,6887),2026:(6261,7456,6531)},
'Audi':{2021:(54840,66995,41019,33184),2022:(35508,48046,49267,54054),2023:(52763,55582,59535,60670),2024:(44226,48687,46752,56911),2025:(42711,39240,46758,36233),2026:(29886,38030,39751)},
# 2024 = "group sales" (deliveries to dealers), the only basis published by quarter that year; all other years retail
'Mercedes-Benz':{2021:(89915,92443,71185,76031),2022:(75939,98835,87682,88493),2023:(75701,96019,90011,90014),2024:(82623,95596,97806,98084),2025:(81450,87000,83000,91750),2026:(78500,84500,85800)}}
CA={'BMW':{2021:(5980,9089,8244,7161),2022:(5657,8500,6771,6977),2023:(6443,8799,7946,7833),2024:(5682,9153,7070,8718),2025:(6449,9634,6529,8742),2026:(5866,9241,8164)},
'Mini':{2021:(863,1324,1091,966),2022:(915,774,921,1148),2023:(1039,1289,1014,1073),2024:(977,1252,729,1150),2025:(859,1530,1326,1307),2026:(830,1492,1255)},
'Audi':{2021:(6279,10351,6455,4978),2022:(6588,7786,6244,7365),2023:(5964,10022,9164,8714),2024:(5428,10183,8648,9385),2025:(5889,10872,10174,10266),2026:(5578,8693,6811)},
'Mercedes-Benz':{2021:(9132,9398,9692,8018),2022:(None,18024,9553,6739),2023:(7832,9077,10754,8286),2024:(7632,8601,9318,8933),2025:(8607,10094,10080,8601),2026:(6884,8823,8383)}}
W={r['ym']:r['total'] for r in L('country-monthly-data.js')['United States']}
z=zipfile.ZipFile('.scratch/video/canada_provinces/20100085.zip');C={}
for r in csv.DictReader(io.TextIOWrapper(z.open('20100085.csv'),'utf-8-sig')):
    if r['REF_DATE']>='2021' and r['GEO']=='Canada' and r['Seasonal adjustment']=='Unadjusted' and r['VALUE'] and r['Vehicle type']=='Total, new motor vehicles' and r['Origin of manufacture']=='Total, country of manufacture' and r['Fuel type']=='All fuel types' and r['Sales']=='Units':C[r['REF_DATE']]=int(float(r['VALUE']))
def split(D,W):
    o={}
    for b,ys in D.items():
        for y,q in ys.items():
            ms=[]
            for i,t in enumerate(q):
                ms+=[f'{y}-{i*3+k:02d}' for k in(1,2,3)]
                if t is None:continue
                s=sum(W[m] for m in ms);x=[t*W[m]/s for m in ms];f=[int(v) for v in x]
                for j in sorted(range(len(ms)),key=lambda j:f[j]-x[j])[:t-sum(f)]:f[j]+=1
                assert sum(f)==t
                for m,v in zip(ms,f):o.setdefault(m,{})[b]=v
                ms=[]
    return o
if __name__=='__main__':
    n='quarters only are published; months are an estimate: the published quarter shared by the month-to-month size of the whole market'
    for D in(US,CA):print({b:{y:sum(v or 0 for v in q) for y,q in d.items()} for b,d in D.items()})
    hv.save('United States','prem','Company quarterly releases: BMW of North America, Audi of America, Mercedes-Benz USA','https://www.press.bmwgroup.com/usa',n+' (Mercedes-Benz: cars and vans; 2024 is group sales to dealers, other years retail)',split(US,W))
    hv.save('Canada','prem','Mercedes-Benz Canada quarterly releases; BMW, MINI, Audi quarters from GoodCarBadCar','https://media.mercedes-benz.ca/',n+' (Statistics Canada 20-10-0085; Mercedes-Benz: cars and vans)',split(CA,C))
