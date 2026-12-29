"""One brand, every month, every country: refresh the page asset and the Supabase table.

  py scripts/brand_months/update.py            every brand already done (assets/brand-monthly-data.js)
  py scripts/brand_months/update.py Honda      add or refresh one brand (the others are refreshed too)
  ... --apply                                  also write to Supabase (brand_sales_country_month)

Monthly routine: do the usual brand loads first (assets/manufacturer-monthly-data.js), then run this with --apply.
The new month of every country that has a brand table is copied by itself. Older months come from the harvest
store .scratch/brand_gaps/harvest/<Country>__<source>.json (saved with hv.save); README.md lists the sources.
"""
import subprocess,sys,json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from gap import L
a=[x for x in sys.argv[1:] if not x.startswith('--')]
B=sorted(set(L('brand-monthly-data.js'))|set(a));D='scripts/brand_months/';F='.scratch/brand_gaps/final/'
def run(*c):
    r=subprocess.run([sys.executable,*c],capture_output=True,text=True,encoding='utf8',env={**os.environ,'PYTHONIOENCODING':'utf8'})
    if r.returncode:sys.exit(r.stderr[-1500:])
    return r.stdout.strip().split('\n')
for b in B:print(b,run(D+'build.py',b)[0])
print(*[l[:160] for l in run(D+'publish.py',*B)],sep='\n')
for b in B:
    c=['scripts/db_load.py','brand_sales_country_month',F+f'db_{b}.json','--key','brand,country,year_month']
    print(b,run(*c,*(['--apply'] if '--apply' in sys.argv else []))[-1][:160])
