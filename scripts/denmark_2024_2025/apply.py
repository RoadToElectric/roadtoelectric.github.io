"""Puts rows.json into the two yearly site files, Denmark 2024-2025 only. Works on the committed text and on the working copy separately,
so somebody else's uncommitted changes stay uncommitted.  py scripts/denmark_2024_2025/apply.py [--apply]   (stages the two files)"""
import json,re,subprocess,sys
R=json.load(open('scripts/denmark_2024_2025/rows.json',encoding='utf8'))
def patch(b,new):
    t=b.decode('utf8');i=t.index('{',t.index('='));o,n=json.JSONDecoder().raw_decode(t[i:])
    src=t[i:i+n];ea=json.dumps(o,separators=(',',':'),ensure_ascii=True)==src
    assert ea or json.dumps(o,separators=(',',':'),ensure_ascii=False)==src
    d=o['Denmark'];out=[];done=set()
    for r in d:
        if r['year'] in(2024,2025):
            if r['year'] not in done: done.add(r['year']);out+=[x for x in new if x['year']==r['year']]
        else: out.append(r)
    o['Denmark']=out
    return (t[:i]+json.dumps(o,separators=(',',':'),ensure_ascii=ea)+t[i+n:]).encode('utf8')
for f,k in(('assets/manufacturer-yearly-data.js','brands'),('assets/manufacturer-model-yearly-data.js','models')):
    h=subprocess.run(['git','show','HEAD:'+f],capture_output=True,check=True).stdout;w=open(f,'rb').read()
    nh,nw=patch(h,R[k]),patch(w,R[k]);print(f,len(h),len(nh),'working copy differs from HEAD:',h!=w.replace(b'\r\n',b'\n'))
    if '--apply' in sys.argv:
        open(f,'wb').write(nw)
        s=subprocess.run(['git','hash-object','-w','--stdin'],input=nh,capture_output=True,check=True).stdout.decode().strip()
        subprocess.run(['git','update-index','--cacheinfo','100644,%s,%s'%(s,f)],check=True)
