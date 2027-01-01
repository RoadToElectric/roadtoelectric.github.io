# Sales of one brand, by month and country, since 2021

Output: `assets/brand-monthly-data.js` (Manufacturers page, months before the full brand tables) and the
Supabase table `brand_sales_country_month` (all months, with source, address, basis and value type).

## Each month
1. Do the usual brand loads (`assets/manufacturer-monthly-data.js`). Nothing else is needed for 2026 and later:
   every country in that file is copied automatically.
2. `py scripts/brand_months/update.py --apply`, then commit `assets/brand-monthly-data.js`.

Trap (1 January 2027): the harvest file `Israel__mot.json` holds a PARTIAL December 2026 (read on 28 December). As soon as one country has
December in the site file, `update.py` copies that partial month. Read Israel December again in full before running `update.py --apply`;
the Netherlands December 2026 rows are already in Supabase.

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
| Hyundai, world | Hyundai IR workbooks per year (Korea by model, US, Europe, plants) | POST `https://www.hyundai.com/wsvc/ww/salesPerformance.list.do` with `lang=en&year=2026` | Genesis is split out by model; the 2025 plant sheet has blank section titles |
| Hyundai and Kia, USA | monthly releases; both months of the year are printed, so each month has two sources | prnewswire.com, hyundainews.com, kiamedia.com | the site's January to June 2026 rows are thirds of a quarter |
| Hyundai, Canada | monthly releases, all in one list | `https://www.hyundainews.ca/api/releases?page=1` (open the site in Chrome, 24 pages) | Hyundai without Genesis; no release for January, March, July, September 2021, February, March 2022, January to March 2023; GoodCarBadCar's months are wrong |
| Kia, world | Kia IR workbooks per year: retail by month for the USA, Canada, India, China, Korea, Mexico | `https://worldwide.kia.com/api/investors/business-sales-results?year=0&page=1&language=en` | the sheet called "Ma21" is March |
| Hyundai, Vietnam | TC Group monthly release | tcgroup.vn | 2026 includes trucks and buses, 2021 to 2025 cars only |
| Hyundai, India | company release on the 1st | hyundai.com/in | domestic sales, not exports |
| GM brands, USA and Canada | quarters by brand only: news.gm.com releases, Canada PDF "Total Brand Deliveries" linked on the news.gm.ca release | add 4 numbers per quarter to `gm_quarters.py`, run it, then `update.py` | months are estimates (quarter shared by the size of the whole market each month); GM's US tables moved to investor.gm.com, which refuses scripts |
| BMW, Mini, Audi, Mercedes-Benz, USA and Canada | quarters: press.bmwgroup.com, media.audiusa.com, media.mbusa.com, media.mercedes-benz.ca | each quarter add the numbers to `premium_quarters.py`, run it, then `update.py` | months are estimates inside the quarter; Mercedes = cars and vans, 2024 = sales to dealers; GoodCarBadCar has errors (Mini Q4 2021, Audi August 2022) |
| Seat and Cupra, Germany | KBA FZ10.1, one "SEAT" line | `Germany__deseat` for 2021 to 2023, evstats after | Cupra = Formentor, Born, Tavascan, Terramar, Raval; a Cupra Leon or Ateca is inside Seat; year sums equal the site |
| Seat and Cupra, Switzerland | auto-schweiz prints one line for both | evstats from 2024, the ASTRA register for 2023 | the register gives far more Cupra than evstats (2024: 5,645 against 3,591); the site follows evstats |
| Isuzu, Thailand | Toyota Motor Thailand monthly report, Isuzu line | `Thailand__thisuzu`, `__thdisuzu` (differences) | December comes out in late January |
| Isuzu, Indonesia | GAIKINDO wholesales in detikOto's monthly top 10 | `Indonesia__idisuzu` | some months not in the top 10 list: June and December 2021, five months in 2022, four in 2023, August and December 2024 |
| BMW, France before 2024 | PFA bulletin, written "B.M.W." | `France__pfabmw` | |
| Mercedes-Benz, Brazil | ANFAVEA, cars only | `Brazil__anfmb` | vans are listed apart; site rows for January to April 2026 mix both |
| Skoda, India | RushLane Skoda and VW break-up pages | `India__inskoda` (2025), then `rushlane` | April 2023 missing |
| Mexico, GM | INEGI models split into Chevrolet, Buick, GMC, Cadillac | `.scratch/brand_gaps/raw/gm/mx.py` | INEGI has one line for the whole of GM |
| Ford and Lincoln, USA | monthly sales releases (PDF) | shareholder.ford.com, releases; scripts `raw/ford/us.py`, `us_months.py`, `us_ca_save.py` | site basis = Ford brand minus the "Heavy trucks" row; a footnote digit can sit at the end of the Lincoln row; company-wide electric and hybrid units are on the same page |
| Ford and Lincoln, Canada | quarters (GoodCarBadCar tables follow Ford of Canada) | `raw/ford/us_ca_save.py` | months are estimates inside the quarter; Q1 2024 is lower at Ford Authority (48,105 against 58,448), the year total supports ours |
| Stellantis brands, USA and Canada | quarters: media.stellantisnorthamerica.com/newsroom.do?id=51&mid=23 (US = PDF chart, Canada = table in the text) | add 6 numbers per quarter to `stellantis_quarters.py`, run it, then `update.py` | no Canadian release after Q1 2026: Q2 and Q3 come from the site; a quarter release can print the last month first, use the year-to-date column |
| Mexico, Stellantis and Ford | INEGI models | `raw/ford/br_mx.py` | INEGI's "Chrysler" line is the whole group: split by model into Jeep, Ram, Dodge, Chrysler |
| Brazil, Ram | ANFAVEA workbook | `raw/ford/br_mx.py` | heavy Ram pickups are in the truck table, line "FCA (Dodge)" |
| Vietnam, ten brands | VAMA monthly Summary PDF since 2014 | vama.org.vn/en/sales-report.html (26 pages); `raw/ford/vama_list.py`, `vama_get.py`, `vama_save.py` | June 2022 has another layout; from November 2026 Peugeot is printed together with BMW and MINI |
| Philippines, every brand | CAMPI-TMA lists on CarGuide.PH, July 2022 on | carguide.ph; `raw/ford/cg_get.py`, `cg_pages.py`, `cg_parse.py`, `ph_save.py` | some months only as a difference of year-to-date totals |
| Thailand, Ford | Toyota Motor Thailand monthly report (commercial vehicle table), copied by carswaii.com, caronline.net, carvariety.com, autolifethailand.tv | `raw/ford/thwp.py`, `th_save.py` | sales until 2025, registrations on the site from 2026; months marked "derived" come from the yearly change |
| United Kingdom, Vauxhall | evstats writes it as Opel | handled in `build.py` | |
| Spain, every brand | ANFAC table by make, copied monthly by km77 | `km77.com/revista/ventas-de-coches/datos-de-ventas-de-coches-en-espana-<month>-<year>/`; scripts `es_anfac.py`, `es_anfac_save.py --save` | evstats has the electric counts right but puts other cars under the wrong make (DS in Citroen; BMW, Volvo, Land Rover too low): after each monthly load correct the site's new month with `es_pl_site_fix.py` as model |
| Bosnia, Uruguay, Austria 2021-23, Hong Kong, every brand | ProAuto.ba, ACAU workbooks (cars + SUVs, no pickups), Statistik Austria, Transport Department | `.scratch/brand_gaps/allbrand.py --save` | equal to the site month for month |
| Honda and Acura | USA: hondanews.com monthly; Japan and China: Honda releases (China stopped after May 2026); Pakistan: PAMA; Indonesia: GAIKINDO via detikOto | details in `.scratch/brand_gaps/reports/honda_report.md` | Canada 2021-24 = estimate inside quarters; Honda Thailand 2021-25 is maker sales, 2026 registrations |
| Nissan and Infiniti | Nissan investor PDF, every month: USA, China, Japan, Canada | `nissan-global.com/JP/IR/PERFORMANCE/ASSETS/2026/PDF/Nissan_Sales_202611.pdf` (year, yyyymm); `reports/nissan_report.md` | the real US months; Canada's split between the two brands is an estimate |
| Subaru | USA: media.subaru.com, Canada: newswire.ca list page | `reports/subaru_report.md` | subaru.co.jp refuses scripts |
| Mazda | USA: prnewswire.com, Canada: newswire.ca, Japan and China: newsroom.mazda.com | `reports/mazda_report.md` | China = company sales without exports; CPCA counts exports, about double |
| Renault, Dacia, Alpine | Bosnia, Morocco (moteur.ma), Uruguay, Korea (ministry PDFs), France PFA read again | `reports/renault_report.md` | `France__pfa` cuts Renault numbers in 2021-23, `frrenault` goes first; Renault Group workbooks refuse scripts |
| Japan, every brand | JADA | `Japan__jada` includes minicars, the site does not | for Suzuki, Daihatsu, Mitsubishi and Toyota use the standard + small columns |
| Colombia, every brand | FENALCO-ANDI bulletin, top 20 brands, since 2021 | `fenalco.com.co/blog/gremial-4?search=automotor` (PDF on the public Drive link of each post); scripts `raw/gm/co_get.py`, `co_parse.py`, `co_build.py` | andi.com.co refuses scripts; no bulletin for August and September 2021 |
| Ecuador, every brand | AEADE press bulletins since 2021, top 20, each also prints the year before | `aeade.net/wp-json/wp/v2/media?search=BOLETIN-DE-VENTAS`; scripts `raw/gm/ec_get.py`, `ec_build.py` | digits are split in the PDF ("3 40" = 340): settled with the printed totals; 2022 was revised during 2023 |
| Kazakhstan, every brand | VERcity, 2021 to 2025 | `auto.vercity.ru/statistics/sales/asia/2022/kazakhstan/` | used before August 2023, then the car union |
| Uzbekistan | Uzavtosanoat via uzdaily.uz | monthly articles, cumulative by brand | only January to March, August and September 2026 found |
| Korea | Carcharts (registrations, 2025 on), company sales before | see the coverage table | no vans or trucks |
| France, every brand | AAA Data monthly bulletin (PDF), 2021 to 2024 and January, February 2025; prints the month, the year before and the running total | `aaa-data.fr/wp-json/wp/v2/media?search=flash_marche`; `raw/smb/fr_aaa.py` -> `France__aaa` | same numbers as evstats; every page is checked against its printed total; the later files are gone from the site |
| Brazil, every brand | FENABRAVE monthly report, top 21 makes, cars and light commercials, 2023 to 2025 | `fenabrave.org.br/portal/files/<year>_<month>_02.pdf` (`_2` in 2023); `raw/smb/br_fen.py` -> `Brazil__fenabrave` | year sums equal the site; March and September 2023 and January 2024 come from the running totals |
| BYD, China | CPCA shipments of the brand minus the overseas number BYD announces each month | `China__cnbyd`, from July 2022; script `raw/smb/save.py` | before July 2022: shipments with exports; site years are lower (retail) |
| BYD, France | AAA Data by make on vendiauto.fr | `France__frbyd`, 2025 and 2026: add the month | the site rows were corrected on 30 December 2026 (9efca24); a new month loaded from model lists misses the hybrids again, so check it against vendiauto |
| BYD, India | Flash Finance (Vahan by maker, every month since 2023; other makers too) | `flashfinance.news/vahan/reports/byd-india-sales-<month>-<year>`, chart data inside the page | Vahan leaves out Telangana |
| Maruti Suzuki, India | monthly release, "domestic passenger vehicles" | `marutisuzuki.com/corporate/media/press-releases`; RushLane 2021 to 2024 | Suzuki sells under this name in India, a brand of its own on the site |
| Mitsubishi, USA and Canada | quarters: media.mitsubishicars.com (browser only), mitsubishi-motors-pr.ca | each quarter add the numbers to `mitsubishi_quarters.py`, run it, then `update.py Mitsubishi --apply` | months are estimates inside the quarter |
| Suzuki, Mitsubishi, BYD, Japan | JADA standard + small cars | `Japan__jpsuzuki`, `__jpmitsubishi`, `__jpbyd` | no minicars; 2021 missing |
| Suzuki, Mitsubishi, BYD, Thailand and Indonesia | registrations from car250.com; GAIKINDO wholesales from detikOto | `Thailand__thregsmb`, `Indonesia__idsmb` | Thailand: only October 2023 to July 2024, November and December 2024, January to June 2025 |
| Volvo, China and United States | Volvo Cars monthly releases (China, US, Europe) | `news.cision.com/volvo-car-ab--publ-?pageIx=N`; `China__cnvolvo`, `United States__usvolvo` | every month to March 2024, then quarter-end months + running totals; since 2026 quarters by region only |
| Volvo, Canada and US quarters | Volvo Car Canada / USA releases | `volvo_quarters.py`: add the quarter to CAQ and USQ, rerun | Canada monthly to 2024, quarters since 2025 |
| MG, Volvo, Lexus, Geely, Chery, France | AAA Data by make, vendiauto.fr/prix-voiture-neuve/<make> (MG = mg-motor) | `France__frvendi`; script `raw/vlgccm/save.py`, curl the pages again first | MG on the site corrected on 30 December 2026; check each new MG and BYD month against vendiauto, the model lists miss a quarter |
| MG, India | Flash Finance (Vahan), mg-motor-sales-<month>-<year> | `India__inmg`, 2023-25; before: RushLane (deliveries to dealers) | |
| Geely, Changan, Chery, MG, China | insured cars only: Sohu Oct-Dec 2025, then the site (Autohome) | nothing before October 2025 | CPCA shipments include exports. Taking them out by the group's export share fails: Chery October 2025 gives 86,000, insured 36,072 |
| Chery, Malaysia | JPJ register by model | `Malaysia__mychery` | the register writes Omoda, Jaecoo and iCaur under Chery |
| Volvo, Lexus, Geely, Changan, MG, Thailand | registrations, car250.com | `Thailand__thregsix` | same months as Suzuki |
| Porsche, Land Rover, Jaguar, Polestar, Rivian, Lucid, USA and Canada; Porsche China | quarters: Porsche newsrooms (US, Canada, worldwide), GoodCarBadCar (Land Rover, Jaguar), Cox / Kelley Blue Book EV sales PDF (Rivian, Lucid, Polestar) | each quarter add the numbers to `lux_quarters.py`, run it, then `update.py` | months are estimates inside the quarter. Read the Cox PDF by position (pdfplumber words), its plain text mixes the rows. Cox counts Rivian's Canadian cars too. Polestar July-December 2024 and Q4 2025: nothing reliable |
| Polestar, China | nothing used | | CPCA shipments are nearly all exports |
| Land Rover, Jaguar, China | CPCA | | only the cars built in China, imports are missing |
| Ferrari, Lamborghini, USA | only the site's 2026 estimates | | both companies publish the US once a year |
| Togg, Turkey | ODMD + press (`Turkey__trtogg`) | years checked: 30,093 in 2024, 39,020 in 2025 | |
| Porsche, Land Rover, Ferrari, Lamborghini, Thailand | registrations, car250.com | `Thailand__thregten` | same months as Suzuki |
| Lada, Haval, Chery, Geely, Changan, Omoda, Jaecoo, Tank, Belgee and others, Russia | Autostat monthly release, ten best brands | `Russian Federation__autostat`, July 2022 to December 2025 (then the site); `autostat.ru/press-releases/`, texts in `raw/next/ru/`, parser `raw/next/ru_parse.py`, `save.py` | only the ten best brands are in the text. Before July 2022: AEB (importers' figures, vans included). Kia, Hyundai, Toyota, VW stay on AEB |
| Mahindra, Tata Motors, India 2025 | company releases through RushLane "Car Sales <month>" | `India__intm` | domestic cars and SUVs only; April 2023 missing. Flash Finance mixes in tractors and trucks |
| VinFast, Vietnam | company announcements, table on Vietnamese Wikipedia | `Vietnam__vnvinfast` | 2024 missing (rounded only), also September and October 2022, August to December 2023; January to March 2025 scaled to the year total |
| Daihatsu, Japan | JADA standard + small cars | `Japan__jpdaihatsu` | no minicars, as on the site; 2021 missing |
| Genesis, USA and Canada | Genesis monthly releases (USA); GoodCarBadCar (Canada) | `United States__maker`, `Canada__lqgenesis` | some Canada months are estimates |
| Chinese brands, China (Xiaomi, AITO, Li Auto, NIO, XPeng, Zeekr, Avatr, Deepal, GAC Aion, Tank) | CPCA shipments, only for the years before the brand exports (`CN` in build.py) | `China__cpca`; then Sohu Oct-Dec 2025, then the site | Wuling, Haval, Geely Galaxy, GAC Trumpchi, Lynk & Co: only from October 2025, shipments include exports |
| KGM | SsangYong is added (the page shows both as KGM) | | the page also shows Omoda & Jaecoo as Omoda, Caoa Chery and DR Motor as Chery, Geely Galaxy as Geely; the database keeps them apart |
| Daihatsu, Hino, Wuling, Mitsubishi Fuso, Indonesia | GAIKINDO wholesales, detikOto monthly lists | `Indonesia__iddetik`, script `raw/next/id_save.py` | complete in 2024 for Daihatsu, Hino and Fuso; other years miss a few months |

Run `py scripts/brand_months/scan.py Brand` before `--apply`: it lists months far from their neighbours. It caught
Peru August to November 2022 (rows of Kia, Nissan and Changan swapped), Chile August to October 2023 (truck table read
instead of the car table), Spain January 2021 (Kia SUVs missing) and Denmark February 2024 (three months in one).
Denmark by make: March, April, September and October are missing in 2024 and 2025, and February 2024.

## Tesla 2024
`tesla_2024.py` builds `tesla_2024.json` (455 rows with sources, plus the countries that only have a year figure) for the Supabase table `tesla_sales_country_month`. Run `build.py Tesla` first. Denmark by make, 2024: the harvest months mix first-published and revised year-to-date totals; `tesla_2024.py` holds the corrected Tesla months. Denmark yearly, Tesla 2024 and 2025: corrected on 2027-01-01 to 16,030 and 9,456 (Mobility Denmark) in `assets/manufacturer-yearly-data.js`; the old 17,884 and 10,506 came from scaling every electric model up by about 11%. The model rows and the other Danish brands of 2024-2025 still carry that scaling.
`tesla_2025.py` does the same for January-October 2025 (375 rows). `tesla_asset_history.py` puts both years in `assets/tesla-monthly-data.js`; run it after any change of those months in the table.
