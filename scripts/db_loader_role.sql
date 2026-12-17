-- One-time setup for scripts/db_load.py. Run it yourself in the Supabase SQL editor
-- (project World_auto_sales, rtmlxvjpjxcvjdykrkvm). Claude does not run this file.
--
-- 1. Replace CHANGE_ME with a long password made of letters and digits only
--    (no @ : / # ?, which would break the connection string). Do not save it in git.
-- 2. Run the whole script.
-- 3. Add one line to .env.local (already ignored by git):
--    DATABASE_URL=postgresql://loader.rtmlxvjpjxcvjdykrkvm:YOUR_PASSWORD@aws-0-us-west-1.pooler.supabase.com:5432/postgres
--    Host: check it against Supabase dashboard > Connect > Session pooler.
--
-- The role can read, insert and update the public data tables below. It cannot
-- delete, change tables, or touch private tables (stats, school, devoirs, X, ideas).
--
-- To remove it later: drop the loader_rw policies, then
--   drop owned by loader; drop role loader;

create role loader login password 'CHANGE_ME';
grant usage on schema public to loader;
grant usage on all sequences in schema public to loader;

do $$
declare
  t text;
begin
  foreach t in array array[
    'world_auto_sales', 'world_auto_sales_annual', 'world_auto_sales_by_brand', 'world_auto_sales_annual_by_brand',
    'auto_sales_by_country_brand', 'auto_sales_by_country_model',
    'sales_manufacturer_country_month', 'sales_manufacturer_country_year',
    'sales_manufacturer_country_model_month', 'sales_manufacturer_country_model_year',
    'sales_manufacturer_country_state_month', 'sales_manufacturer_country_state_year',
    'sales_manufacturer_model_month', 'sales_manufacturer_model_year',
    'sales_manufacturers_month', 'sales_manufacturers_year',
    'vehicle_sales_by_powertrain', 'vehicle_sales_totals',
    'canada_province_powertrain_monthly', 'canada_vehicle_stats_by_province', 'Auto_On_the_road_USA',
    'manufacturers', 'models', 'manufacturer_holdings', 'manufacturer_brand_sales_history',
    'manufacturer_fin_report_sales', 'manufacturer_region_sales_history', 'manufacturer_world_history',
    'country_data_coverage', 'manufacturer_data_coverage', 'data_release_schedule',
    'country_cars_on_road', 'cars_duration_rate', 'country_oil_consumption', 'world_population_by_age',
    'charging_country_brand', 'charging_country_snapshot', 'charging_country_year', 'charging_fast_history',
    'ember_monthly_electricity', 'jodi_oil_monthly', 'energy_prices_by_country'
  ]
  loop
    execute format('grant select, insert, update on public.%I to loader', t);
    execute format('create policy loader_rw on public.%I for all to loader using (true) with check (true)', t);
  end loop;
end $$;
