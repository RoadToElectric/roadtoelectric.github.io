# Sales of one brand, by month and country, since 2021

Output: `assets/brand-monthly-data.js` (Manufacturers page, months before the full brand tables) and the
Supabase table `brand_sales_country_month` (all months, with source, address, basis and value type).

## Each month
1. Do the usual brand loads (`assets/manufacturer-monthly-data.js`). Nothing else is needed for 2026 and later:
   every country in that file is copied automatically.
2. `py scripts/brand_months/update.py --apply`, then commit `assets/brand-monthly-data.js`.

## A new brand
1. `py scripts/brand_months/build.py Honda`: prints months found per country and the years that do not add up.
2. Find what is missing, save it with `hv.save(country, tag, source, url, basis, {month: {brand: units}})`.
   Most stores below already hold every brand of the table, so a new brand starts well filled.
3. `py scripts/brand_months/update.py Honda --apply`.

## Sources that give every brand by month
| Country | Source | Address | Traps |
|---|---|---|---|
| Australia | VFACTS tables in CarExpert articles | content-news sitemaps, articles with "vfacts" | December articles hold a year table and a month table; June holds month and half year side by side |
| India | RushLane wholesale tables | post-sitemap files, `car-sales-<month>-<year>` | tables are pictures until 2024, text after; month break-up articles for Skoda and VW are the correction (Nov 2021, Nov 2022) |
| South Africa | naamsa Flash Reports (PDF) | `naamsa.net/wp-json/wp/v2/media?search=flash` | Volkswagen = whole group with Audi, Toyota = with Lexus and Hino; February and April 2023 have no report; nothing before 2023 |
| China | CPCA factory shipments, myhomeok.com | `/xiaoliang/phb_pp/<n>.htm`, 40 = January 2021, 110 = October 2026 | factory shipments, exports included (large for BYD, Tesla, Chery, MG); each page also has the month before; slow server, retry |
| China | Sohu, cars insured (retail) | `portal.auto.sohu.com/aggr/sales/insurance/sales/brand/list` | only the last 6 months, page size 200 |
| Germany | KBA releases by brand | kba.de press releases; copies at autohaus.de/downloadfile | PDF rows can shift: check against the year-to-date column |
| Poland | PZPM monthly PDF | pzpm.org.pl | June 2022 rows shifted, July 2022 file broken |
| Russia | AEB, until September 2023 | aebrus.ru press releases | no brand table after that |
| Chile, Peru, Ecuador | ANAC, AAP, AEADE PDFs | association sites | Chile August to October 2023 use another layout |
| Norway | OFV Power BI report | ofv.no/statistikk | from July 2024 only |
| Israel, Latvia, Lithuania, Luxembourg, Malaysia, Guatemala | vehicle registries, open data | see the coverage table | Lithuania 2023 spells "Wolkswagen"; Latvia "Vw" |
| Toyota, Lexus | Toyota company releases | global.toyota, pressroom.toyota.com | country figures include Lexus in 8 markets |
| Volkswagen, USA | quarters only | media.vw.com | months are estimates inside the quarter |
