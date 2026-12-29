"""GM quarters by brand, US + Canada -> months estimated inside the published quarter with the country's real monthly market (all brands).
Add a quarter: append 4 numbers per brand below, rerun. US: GM releases/press; Canada: news.gm.ca 'Total Brand Deliveries' PDFs."""
import sys,csv,io,zipfile
sys.path[:0]=['.scratch/brand_gaps','scripts/brand_months']
import hv
from gap import L
B=('Chevrolet','Buick','GMC','Cadillac')
US={2021:[(427950,45784,131239,37277),(433155,65927,153025,36129),(287925,39299,97254,22519),(288647,28789,100919,22385)],
2022:[(344033,19146,121437,28216),(387582,28929,132055,33703),(372873,28523,120512,33672),(413560,26921,143645,39135)],
2023:[(398141,38138,130608,36321),(454046,42752,156005,38877),(451917,43978,142768,35638),(412176,42162,134296,36378)],
2024:[(389763,44385,124378,35451),(452111,45445,159585,38455),(422871,47405,151865,37214),(481064,46186,178289,49084)],
2025:[(443564,61822,146220,41757),(478322,54233,169686,44347),(458189,40780,164853,46525),(449160,41320,171635,40886)],
2026:[(407747,41654,145930,31098),(459678,50167,169226,35825),(437321,43990,157103,32560)]}
UST={2021:(642250,688236,446997,440745),2022:(512846,582401,555580,623261),2023:(603208,691978,674336,None),2024:(594233,696086,659601,755160),2025:(693363,746588,710347,703001),2026:(626429,714896,670974)}
CA={2021:[(31701,3388,23710,3753),(33265,4889,24109,4648),(24655,4450,16531,3021),(19165,2625,15713,1852)],
2022:[(23490,1541,19619,3049),(30635,3381,24300,4189),(33412,3340,21150,4173),(26899,2957,22064,3804)],
2023:[(29938,3746,23604,3805),(32358,4260,25053,4797),(37717,3205,25275,3591),(35471,4747,22227,3290)],
2024:[(31419,4924,23774,2986),(38684,5972,28045,4689),(40326,6503,24436,4383),(43678,5539,23948,4502)],
2025:[(36278,7094,25734,4881),(43550,7529,27497,5041),(38445,8020,25031,4498),(34773,5883,22041,3419)],
2026:[(33738,4720,22027,3817),(43776,8686,26571,5305),(39576,6888,22827,4810)]}
CAT={2021:(62552,66911,48657,39355),2022:(47699,62505,62075,55724),2023:(61093,66468,69788,65735),2024:(63103,77445,75868,77899),2025:(74005,83666,76021,None),2026:(64302,84338,74101)}
for N,D,T in(('US',US,UST),('CA',CA,CAT)):
    for y in D:print(N,y,'total minus brands (BrightDrop vans):',[t and t-sum(q) for q,t in zip(D[y],T[y])],'year',[sum(q[i] for q in D[y]) for i in range(4)])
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
n='GM publishes quarters only; months are an estimate: the published quarter shared by the month-to-month size of the whole market'
hv.save('United States','gm','GM U.S. quarterly deliveries by brand','https://news.gm.com/',n,split(US,W))
hv.save('Canada','gm','GM Canada quarterly deliveries by brand','https://news.gm.ca/',n+' (Statistics Canada 20-10-0085)',split(CA,C))
