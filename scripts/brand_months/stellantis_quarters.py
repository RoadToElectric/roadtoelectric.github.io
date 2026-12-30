"""Stellantis quarters by brand, US + Canada -> months estimated inside the published quarter with the country's real monthly market.
Add a quarter: append 6 numbers below, rerun, then update.py for the six brands. US: PDF chart linked on the release at
media.stellantisnorthamerica.com/newsroom.do?id=51&mid=23 (brand rows; Alfa Romeo has its own row). Canada: table inside the release;
no release after Q1 2026, so Q2 and Q3 2026 are the site's quarter sums (GoodCarBadCar). March 2022 Canada is exact (printed)."""
import sys,csv,io,zipfile
sys.path[:0]=['.scratch/brand_gaps','scripts/brand_months']
import hv
from gap import L
B=('Jeep','Ram','Dodge','Chrysler','Fiat','Alfa Romeo')
US={2021:[(197545,162920,63988,39737,815,4646),(210439,187750,62314,18900,891,5018),(196687,144740,49059,15502,401,4529),(174040,151921,40363,40865,267,4057)],
2022:[(193281,138153,41043,29113,340,3291),(186665,137872,43718,36934,249,3083),(161351,139296,59756,21614,208,3440),(143317,129873,46278,25052,118,3031)],
2023:[(154203,128722,50975,31899,138,2390),(181284,142013,59752,49144,144,2311),(154619,134378,46217,42315,145,2889),(152818,134363,42514,10371,178,3308)],
2024:[(157039,95308,42948,34806,154,2285),(147147,105485,49787,39766,316,2492),(144963,108925,26559,22482,316,2049),(138576,129321,22436,27629,742,2039)],
2025:[(140583,93368,21731,35069,522,1952),(148832,110616,25747,23175,394,1212),(160564,103717,26120,32489,321,1614),(143428,123969,28326,35640,84,874)],
2026:[(144552,112160,22693,25423,155,919),(140699,123147,21818,41710,82,828),(128542,134072,26546,34494,54,569)]}
CA={2021:[(14955,22110,6447,2360,32,173),(14297,19238,4894,1768,32,261),(15046,15774,1835,2805,13,244),(15691,19884,2291,1089,2,241)],
2022:[(16659,18815,3280,3627,9,197),(18374,20832,3436,4258,19,265),(13830,20872,3201,2745,19,291),(11403,20964,2857,3061,7,158)],
2023:[(12551,21722,3426,2202,5,167),(16364,22543,4527,4746,7,207),(12808,19662,4998,2785,21,442),(9453,15498,3004,796,13,290)],
2024:[(11016,16445,2988,1522,6,220),(10911,16690,3470,4366,292,257),(9464,16225,2619,2206,393,205),(9321,13219,4980,2300,625,205)],
2025:[(8363,11659,2844,2565,757,166),(9042,13525,2881,6204,711,191),(9974,11454,2636,3828,399,181),(8834,11368,2323,4121,572,122)],
2026:[(8631,12463,2743,5073,1287,81),(9952,14789,3246,3613,472,94),(9429,12547,2294,3452,574,84)]}
W={r['ym']:r['total'] for r in L('country-monthly-data.js')['United States']}
z=zipfile.ZipFile('.scratch/video/canada_provinces/20100085.zip');C={}
for r in csv.DictReader(io.TextIOWrapper(z.open('20100085.csv'),'utf-8-sig')):
    if r['REF_DATE']>='2021' and r['GEO']=='Canada' and r['Seasonal adjustment']=='Unadjusted' and r['VALUE'] and r['Vehicle type']=='Total, new motor vehicles' and r['Origin of manufacture']=='Total, country of manufacture' and r['Fuel type']=='All fuel types' and r['Sales']=='Units':C[r['REF_DATE']]=int(float(r['VALUE']))
def split(D,W):
    o={}
    for y in D:
        for qi,q in enumerate(D[y]):
            ms=[f'{y}-{qi*3+i:02d}' for i in(1,2,3)];s=sum(W[m] for m in ms)
            for b,t in zip(B,q):
                x=[t*W[m]/s for m in ms];f=[int(v) for v in x]
                for i in sorted(range(3),key=lambda i:f[i]-x[i])[:t-sum(f)]:f[i]+=1
                assert sum(f)==t
                for m,v in zip(ms,f):o.setdefault(m,{})[b]=v
    return o
n='Stellantis publishes quarters only here; months are an estimate: the published quarter shared by the month-to-month size of the whole market'
hv.save('United States','stla','FCA US / Stellantis quarterly sales releases','https://media.stellantisnorthamerica.com/newsroom.do?id=51&mid=23',n,split(US,W))
hv.save('Canada','stla','FCA Canada / Stellantis quarterly sales releases','https://media.stellantisnorthamerica.com/newsroom.do?id=51&mid=23',n+' (Statistics Canada 20-10-0085)',split(CA,C))
