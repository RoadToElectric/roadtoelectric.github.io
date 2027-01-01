"""Upserts every row of brand_history_data.ROWS into Supabase table manufacturer_brand_sales_history (idempotent on group_name, brand, year, period_type).
Usage:  python scripts/fin_reports/load_brand_history.py [--group "Toyota Motor Corporation"]   (default: all groups)
Direct database login from scripts/db_load.py (the public key lost its write access; REST answered 401 on 2027-01-01)."""
import os, sys
import psycopg2
from psycopg2.extras import execute_values
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'scripts')]
from brand_history_data import ROWS
from db_load import database_url
only = sys.argv[sys.argv.index('--group') + 1] if '--group' in sys.argv else None
COLS = 'group_name,brand,year,period_type,start_date,end_date,units,basis,confidence,source_doc,source_url,scope,notes'.split(',')
out = []
for g, b, y, pt, u, basis, conf, src, url, scope, notes in ROWS:
    if only and g != only:
        continue
    s, e = {'CY': (f'{y}-01-01', f'{y}-12-31'), 'FY': (f'{y}-04-01', f'{y + 1}-03-31'), '9M': (f'{y}-01-01', f'{y}-09-30'), 'H1': (f'{y}-01-01', f'{y}-06-30')}[pt]
    out.append((g, b, y, pt, s, e, u, basis, conf, src, url or None, scope or None, notes or None))
con = psycopg2.connect(database_url())
with con, con.cursor() as c:
    execute_values(c, f"insert into manufacturer_brand_sales_history ({','.join(COLS)}) values %s on conflict (group_name,brand,year,period_type) do update set "
                   + ','.join(f'{k}=excluded.{k}' for k in COLS[4:]), out)
con.close()
print(f'upserted {len(out)} rows')
