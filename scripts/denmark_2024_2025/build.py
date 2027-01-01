"""Denmark 2024 and 2025 by brand and model = Mobility Denmark's published totals (mobility_denmark.json), units unchanged.
Fuel split: models sold with one fuel are exact; models sold with several are an ESTIMATE: starting shares = average of the same model in the
Netherlands, Finland, Luxembourg, Switzerland, the UK (Germany if fewer than two of these) and Denmark 2023, then one factor per fuel (raking)
so the country adds up to its official electric / plug-in / hybrid / petrol / diesel totals. Sweden left out (its plug-in shares are estimates).
py scripts/denmark_2024_2025/build.py          dry run, writes rows.json
"""
import json,re,unicodedata,collections
F=('bev','phev','hev','petrol','diesel','others')
N=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode())
SUF=re.compile(r'\s+(BEV|PHEV|ICE|HEV)$',re.I)
K=lambda b,m:N(b+SUF.sub('',m))
def L(f):
    t=open('assets/'+f,encoding='utf8').read();return json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
M=L('manufacturer-model-yearly-data.js');CM=L('country-monthly-data.js')['Denmark']
PUB=json.load(open('scripts/denmark_2024_2025/mobility_denmark.json',encoding='utf8'))
EV={N(x) for x in '''Renault Megane E-Tech|Renault Scenic|Ford Explorer|Ford Capri|Polestar 2|Polestar 3|Polestar 4|KGM Torres EVX|BYD Seal|BYD Sealion 7|BYD Tang|BYD Dolphin|BYD Atto 3|BYD Atto 2|Voyah Free|BMW iX1|BMW iX2|BMW iX3|BMW i3|BMW i4|BMW i5|BMW i7|BMW iX
|Citroen e-SpaceTourer|Citroen e-C4|Citroen e-C4 X|Citroen AMI|Fiat Topolino|Opel Rocks-e|Mini Aceman|Volvo C40|Mazda 6e|Toyota bZ4X|Nissan Leaf|MG 4|MG Marvel R|MG S5|MG S6 EV|MG Cyberster|Kia PV5|Volkswagen up!|Mercedes-Benz EQC'''.replace('\n','').split('|')}
PH={N(x) for x in ('Navor E5','Skoda Kodiaq iV','Skoda Superb iV','MG EHS')}      # Navor E5 = DFSK / Fengon E5, plug-in hybrid only (FDM, 16 Jan 2025)
def seed(y):
    S=collections.defaultdict(dict)
    for c,yy in [(c,y) for c in('Netherlands','Finland','Luxembourg','Switzerland','United Kingdom','Germany')]+[('Denmark',2023)]:
        for r in M[c]:
            if r['year']==yy:
                v=S[K(r['brand'],r['model'])].setdefault('DK23' if c=='Denmark' else c,[0]*6)
                for i,f in enumerate(F): v[i]+=r.get(f)or 0
    return S
def shares(k,name,y,S):
    """6 starting shares, kind"""
    if name=='Toyota Mirai': return [0,0,0,0,0,1],'one fuel'
    if k in EV or re.match(r'Mercedes-Benz EQ|Audi .*e-tron|Hongqi |Maxus e|JAC E',name): return [1,0,0,0,0,0],'one fuel'
    if k in PH: return [0,1,0,0,0,0],'one fuel'
    s=dict(S.get(k,{}));g=s.pop('Germany',None);use={c:v for c,v in s.items() if sum(v)>=10}
    if g and sum(g)>=10 and sum(c!='DK23' for c in use)<2: use['Germany']=g
    if not use: return None,'no source'
    def noev(p):
        b=name.split(' ')[0]
        if b=='BMW' or name=='Audi A6' or (b=='Mercedes-Benz' and not re.search('Sprinter|Vito|Citan|V-Klasse|G-Klasse',name) and not(name.endswith('CLA') and y==2025)): p[0]=0   # Denmark lists their electric versions as separate models
        return p
    G=[0]*3;W=0                                                     # electric, plug-in, rest
    for c,v in use.items():
        v=noev(v[:]);t=sum(v[:5]);w=(2 if y==2024 else .5) if c=='DK23' else 1
        if not t: continue
        G=[a+w*x/t for a,x in zip(G,(v[0],v[1],v[2]+v[3]+v[4]))];W+=w
    if not W: return None,'no source'
    G=[x/W for x in G]; G=[0 if x<.004 else x for x in G]
    I=[0]*3;W=0                                                     # hybrid, petrol, diesel: only registers that count hybrids by model
    for c in('Netherlands','Finland','Luxembourg','United Kingdom','Germany','DK23'):
        v=(s.get(c) or (g if c=='Germany' else None))
        if not v or sum(v[2:5])<5 or (c in('DK23','Germany') and W>=2): continue
        t=sum(v[2:5]);I=[a+x/t for a,x in zip(I,v[2:5])];W+=1
    I=[x/W for x in I] if W else [.4,.5,.1]
    p=[G[0],G[1],G[2]*I[0],G[2]*I[1],G[2]*I[2],0]
    return p,'one fuel' if max(p)>.999 else 'estimate'
def rnd(v,t):
    b=[int(x) for x in v]
    for i in sorted(range(len(v)),key=lambda i:b[i]-v[i])[:t-sum(b)]: b[i]+=1
    return b
def build(y):
    P={k:v for k,v in PUB[str(y)]['models'].items() if v};S=seed(y);T=sum(P.values())
    c=[x for x in CM if x['ym'].startswith(str(y))];assert len(c)==12
    nat=[sum(x.get(f)or 0 for x in c) for f in F];tgt=rnd([x*T/sum(nat) for x in nat],T)
    if P.get('Toyota Mirai',0)!=tgt[5]: d=tgt[5]-P.get('Toyota Mirai',0);tgt[5]-=d;tgt[3]+=d
    rows=[]
    for name,u in P.items():
        p,kind=shares(N(name),name,y,S)
        if p is None: p=[0,0,.4,.5,.1,0]; NOSRC.append((y,name,u))
        rows.append([name,u,p,kind])
    fac=[1]*6
    for _ in range(4000):
        col=[0]*6
        for n,u,p,k in rows:
            q=[a*b for a,b in zip(p,fac)];s=sum(q)
            for i in range(6): col[i]+=u*q[i]/s
        fac=[f*(t/c if c else 1) for f,t,c in zip(fac,tgt,col)]
    out=[]
    for n,u,p,k in rows:
        q=[a*b for a,b in zip(p,fac)];s=sum(q);out.append([n,u,p,k,rnd([u*x/s for x in q],u)])
    while True:                                                     # rounding: put the last few cars right on large estimated models
        d=[t-sum(r[4][i] for r in out) for i,t in enumerate(tgt)];hi=max(range(6),key=lambda i:d[i]);lo=min(range(6),key=lambda i:d[i])
        if d[hi]<=0: break
        for r in sorted(out,key=lambda r:-r[1]):
            d=[t-sum(x[4][i] for x in out) for i,t in enumerate(tgt)]
            if d[hi]<=0 or d[lo]>=0: break
            if r[2][hi] and r[4][lo]>1: r[4][hi]+=1;r[4][lo]-=1
        else:
            if all(not(r[2][hi] and r[4][lo]>1) for r in out): break
    return out,tgt,fac,nat
NOSRC=[]
OLD={};KNOWN={}
for r in M['Denmark']:
    KNOWN.setdefault(N(r['brand']),r['brand'])
for r in M['Denmark']:
    if r['year']>=2024 or K(r['brand'],r['model']) not in OLD: OLD[K(r['brand'],r['model'])]=(r['brand'],SUF.sub('',r['model']))
def names(name):
    if N(name) in OLD: return OLD[N(name)]
    w=name.split(' ')
    for n in(2,1):
        b=N(' '.join(w[:n]))
        if b in KNOWN and w[n:]: return KNOWN[b],' '.join(w[n:])
    for (b,m) in U:
        if N(name).endswith(N(m)): return b,m
    return 'Other (unclassified)',' '.join(w[1:]) or name
U=sorted({(r['brand'],r['model']) for r in M['Denmark'] if r['brand']=='Other (unclassified)'},key=lambda x:-len(x[1]))
if __name__=='__main__':
    res={'models':[],'brands':[],'report':{}}
    for y in(2024,2025):
        out,tgt,fac,nat=build(y);print(y,'target',dict(zip(F,tgt)),'national',nat,'factors',[round(f,3) for f in fac])
        print('  built',[sum(r[4][i] for r in out) for i in range(6)],'units exact',sum(r[1] for r in out if r[3]=='one fuel'),'estimate',sum(r[1] for r in out if r[3]=='estimate'),'no source',[(r[0],r[1]) for r in out if r[3]=='no source' and r[1]>9])
        br=collections.OrderedDict();mo=collections.OrderedDict()
        for n,u,p,k,v in out:
            b,m=names(n);assert sum(v)==u
            x=br.setdefault(b,[0]*6);x[:]=[a+c for a,c in zip(x,v)]
            g=[('BEV',[v[0],0,0,0,0,0]),('PHEV',[0,v[1],0,0,0,0]),('ICE',[0,0]+v[2:])];g=[z for z in g if sum(z[1])]
            for s,w in g:
                q=mo.setdefault((b,m+(' '+s if len(g)>1 else '')),[0]*6);q[:]=[a+c for a,c in zip(q,w)]
        mk=lambda h,v:{'year':y,**h,**dict(zip(F[:5],v)),**({'others':v[5]} if v[5] else {}),'total':sum(v)}
        res['models']+=[mk({'brand':b,'model':m},v) for (b,m),v in mo.items()];res['brands']+=[mk({'brand':b},v) for b,v in br.items()]
        for r in sorted(out,key=lambda r:-r[1]):
            if r[3]=='estimate' and r[1]>=380: print('   ',r[0],r[1],r[4])
    json.dump(res,open('scripts/denmark_2024_2025/rows.json','w',encoding='utf8'),ensure_ascii=False)
    pb=lambda y:{N(k):v for k,v in PUB[str(y)]['brands'].items()}
    for y in(2024,2025):
        P=pb(y);print(y,'brand check',[(r['brand'],r['total'],P.get(N(r['brand']))) for r in res['brands'] if r['year']==y and P.get(N(r['brand']))!=r['total']])
