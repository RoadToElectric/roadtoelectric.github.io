"""Volvo Cars, US + Canada: monthly releases (Canada), quarters shared by the size of the market where only a quarter is published.
Add a quarter: put it in USQ / CAQ, rerun, then update.py Volvo --apply. Sources: news.cision.com/volvo-car-usa and /volvo-car-canada (list pages: ?pageIx=N)."""
import sys
sys.path[:0]=['.scratch/brand_gaps','scripts/brand_months']
import hv
from premium_quarters import W,C
CA={2021:'539 687 873 1033 1009 1002 1103 1100 1074 1014 922 748',2022:'575 701 877 1048 1037 937 875 805 889 816 928 801',
2023:'737 802 969 905 1037 1206 1055 1124 1266 1150 1406 1208',2024:'593 854 1179 1210 1233 1314 1112 1078 1310 1157 1310 1054'}
CAX={'2025-01':619,'2025-02':817,'2025-03':1195,'2025-06':1429,'2025-09':1769}
CAQ={('2025-04','2025-05'):2573,('2025-07','2025-08'):2431,('2025-10','2025-11','2025-12'):3667,('2026-01','2026-02','2026-03'):2929,('2026-04','2026-05','2026-06'):4366,('2026-07','2026-08','2026-09'):3645}
USQ={('2026-01','2026-02','2026-03'):22651,('2026-04','2026-05','2026-06'):34228,('2026-07','2026-08','2026-09'):23766}
# China: Volvo's running totals (Jan-Mar, Jan-Jun ...) minus the months it published
CNQ={('2024-04','2024-05'):78162-37958-14049,('2024-07','2024-08'):113037-78162-12915,('2024-10','2024-11'):156370-113037-15908,
('2025-01','2025-02'):33333-10867,('2025-04','2025-05'):70489-33333-13569,('2025-07','2025-08'):105312-70489-12166,('2025-10','2025-11'):149549-105312-16103}
YEAR={2021:11104,2022:10289,2023:12865,2024:13404}
def split(Q,W):
    o={}
    for ms,t in Q.items():
        s=sum(W[m] for m in ms);x=[t*W[m]/s for m in ms];f=[int(v) for v in x]
        for j in sorted(range(len(ms)),key=lambda j:f[j]-x[j])[:t-sum(f)]:f[j]+=1
        for m,v in zip(ms,f):o[m]={'Volvo':v}
    return o
if __name__=='__main__':
    D={f'{y}-{i:02d}':{'Volvo':int(v)} for y,s in CA.items() for i,v in enumerate(s.split(),1)}
    for y,t in YEAR.items():assert sum(x['Volvo'] for m,x in D.items() if m[:4]==str(y))==t
    D.update({m:{'Volvo':v} for m,v in CAX.items()})
    hv.save('Canada','cavolvo','Volvo Car Canada monthly sales releases','https://news.cision.com/volvo-car-canada','company sales',D)
    n='the company publishes quarters only here; months are an estimate: the published quarter shared by the month-to-month size of the whole market'
    hv.save('Canada','plestvolvo','Volvo Car Canada quarterly sales releases','https://news.cision.com/volvo-car-canada',n,split(CAQ,C))
    hv.save('United States','plestvolvo','Volvo Car USA quarterly sales releases','https://news.cision.com/volvo-car-usa',n,split(USQ,W))
    import json
    K={m:sum(x.values()) for m,x in json.load(open('.scratch/brand_gaps/harvest/China__cpca.json',encoding='utf8'))['data'].items()}
    hv.save('China','plestvolvo','Volvo Cars monthly sales releases, Cision','https://news.cision.com/volvo-car-ab--publ-','company sales in mainland China, imports included; the company published only the total of these months, shared here by the month-to-month size of the car market',split(CNQ,K))
