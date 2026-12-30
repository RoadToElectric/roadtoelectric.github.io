"""Porsche, Land Rover, Jaguar, Polestar, Rivian, Lucid (US, Canada), Porsche China, Togg Turkey: published quarters -> months estimated inside the quarter.
Add a quarter: append the number, rerun, then update.py for the brands. A None joins its quarter to the next one.
Porsche: newsroom.porsche.com en_US, en_CA, and the worldwide delivery releases (China). Land Rover, Jaguar: GoodCarBadCar quarter sums (JLR publishes no US number).
Rivian, Lucid, Polestar to 2024: Cox Automotive / Kelley Blue Book EV Sales Report (PDF; read the tables by position, plain text mixes the rows). Polestar 2025-26: company worldwide minus outside-US sales."""
import sys,json
sys.path[:0]=['.scratch/brand_gaps','scripts/brand_months']
import hv
from premium_quarters import split,W,C
N=None
US={'Porsche':{2021:(17368,18958,15289,18410),2022:(13042,19487,16581,20955),2023:(17440,18895,19988,19092),2024:(13429,21304,19350,22084),2025:(18884,19812,18403,19120),2026:(16517,16495,16026)},
'Land Rover':{2021:(21019,17254,18904,32601),2022:(17400,10471,11532,20077),2023:(14817,13686,16925,20611),2024:(17487,15230,26999,27998),2025:(29200,23300,25168,19508),2026:(21200,23700,20672)},
'Jaguar':{2021:(4048,4883,3121,5097),2022:(2816,1950,2359,2543),2023:(2584,1785,1674,2305),2024:(3073,2020,3670,2800),2025:(2820,984,1707,1159),2026:(900,700,532)},
# Cox, latest revision; Q2+Q3 2021 = year 2,411 minus the two published quarters. No usable figure for July-December 2024 and Q4 2025
'Polestar':{2021:(115,N,2411-115-1320,1320),2022:(1490,2206,2852,2774),2023:(2340,2837,3710,3328),2024:(2210,1145),2025:(1369,1208,966),2026:(740,1121,2160)},
# Cox = Rivian's own worldwide deliveries in most quarters, so the few Canadian cars are inside; Q3+Q4 2023 from Rivian
'Rivian':{2021:(0,0,0,583),2022:(1227,4467,6584,8054),2023:(7946,12640,15564,13972),2024:(13588,13653,10018,14183),2025:(8553,10599,13201,9745),2026:(10365,11405,19239)},
'Lucid':{2022:(460,482,654,1060),2023:(1406,1404,1457,1512),2024:(1967,2394,2085,2790),2025:(2464,2639,3181,4330),2026:(2551,2657,2708)}}
CA={'Porsche':{2021:(1653,3055,2293,2140),2022:(2125,2951,2171,1948),2023:(2211,3391,2562,2480),2024:(1658,3167,2563,2986),2025:(1814,3067,2466,2663),2026:(1827,2873,2350)},
'Land Rover':{2021:(2972,2404,1769,1552),2022:(1424,1160,1421,1521),2023:(1952,1781,1963,1689),2024:(2134,2143,2080,2592),2025:(2381,2514,2371,2209),2026:(3982,2854,3500)},
'Jaguar':{2021:(518,688,485,155),2022:(201,231,273,315),2023:(224,339,250,305),2024:(378,356,298,240),2025:(256,295,292,252),2026:(229,119,92)}}
CN={2021:(21991,48654,69789,95671),2022:(17685,40681,68766,93286),2023:(21365,43832,60748,79283),2024:(16340,29551,43280,56887),2025:(9471,21302,32195,41938),2026:(7519,14501,21493)}  # running totals
CN={'Porsche':{y:tuple(b-a for a,b in zip((0,)+q,q)) for y,q in CN.items()}}
YEAR={('US','Porsche'):(70025,70065,75415,76167,76219),('CA','Porsche'):(9141,9195,10644,10374,10010),('US','Land Rover'):(89778,59480,66039,87714,97176)}
if __name__=='__main__':
    for (c,b),t in YEAR.items():
        q={'US':US,'CA':CA}[c][b]
        assert tuple(sum(q[y]) for y in range(2021,2026))==t,(c,b)
    n='quarters only are published; months are an estimate: the published quarter shared by the month-to-month size of the whole market'
    SRC={'Porsche':('Porsche Cars North America quarterly releases','https://newsroom.porsche.com/en_US/company.html'),'Polestar':('Cox Automotive EV sales reports to June 2024; Polestar worldwide minus outside-US sales from 2025','https://www.coxautoinc.com/insights/q3-2026-ev-sales-report-commentary/')}
    for b in('Land Rover','Jaguar'):SRC[b]=('GoodCarBadCar, quarter totals',f'https://www.goodcarbadcar.net/{b.lower().replace(" ","-")}-us-sales-figures/')
    for b in('Rivian','Lucid'):SRC[b]=('Cox Automotive / Kelley Blue Book EV sales reports'+(' and Rivian delivery releases' if b=='Rivian' else ''),'https://www.coxautoinc.com/insights/q3-2026-ev-sales-report-commentary/')
    for b,q in US.items():
        s,u=SRC[b];x=split({b:q},W)
        if b=='Rivian':x={m:v for m,v in x.items() if m>='2021-10'}
        hv.save('United States','lq'+b.lower().replace(' ',''),s,u,n+(' (includes the few cars sold in Canada)' if b=='Rivian' else ''),x)
    for b,q in CA.items():
        s,u=('Porsche Cars Canada quarterly releases','https://newsroom.porsche.com/en_CA/press-releases.html') if b=='Porsche' else (SRC[b][0],SRC[b][1].replace('-us-','-canada-'))
        hv.save('Canada','lq'+b.lower().replace(' ',''),s,u,n+' (Statistics Canada 20-10-0085)',split({b:q},C))
    K={m:sum(x.values()) for m,x in json.load(open('.scratch/brand_gaps/harvest/China__cpca.json',encoding='utf8'))['data'].items()}
    hv.save('China','lqporsche','Porsche AG quarterly delivery releases','https://newsroom.porsche.com/en/company.html','deliveries in China, all imported; '+n,split(CN,K))
    # ODMD months missing in the harvest: February 2025 = Jan-Mar 6,788 minus January and March; June 2023 = year 19,583 minus the other months. Checks: 30,093 and 39,020 in the year
    T={'2023-06':502,'2024-09':2200,'2025-01':1570,'2025-02':6788-1570-3180}
    hv.save('Turkey','trtogg','ODMD figures in the Turkish press','https://lotusfinans.com/togg-satis-adetleri/','retail sales',{m:{'Togg':v} for m,v in T.items()})
    hv.save('Germany','delux','KBA new registrations by brand','https://www.kba.de/','year total minus the other eleven months',{'2022-04':{'Land Rover':12148-10948}})
