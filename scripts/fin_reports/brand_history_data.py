"""Brand-level worldwide sales as REPORTED BY THE HOLDINGS (company results, annual reports, sales releases), calendar year 2000 -> latest.

Task 5 of the user's list (2026-11-04): "search in ALL holdings sales reports and financial reports sales numbers for each brand, from 2026 going
backward to 2000", one group at a time (Toyota, VW Group, Stellantis, Ford, GM, Nissan, Honda, Subaru, Kia, Renault, BMW, Mercedes).
Companion of fin_report_data.py (that file = one world total per entity for the "Unclassified" rows of the Manufacturers page; this file = the brand split
and the long history). Supabase table manufacturer_brand_sales_history mirrors it; `python scripts/fin_reports/brand_history_data.py` prints the upsert SQL.

add(group, brand, year, period_type, units, basis, confidence, source_doc, source_url, scope, notes)
  period_type  CY (calendar year) | FY (fiscal year, year = the year the FY starts) | 9M (Jan-Sep of the year, a partial year)
  basis        what the company counts: 'sales' = the company's own "sales" definition (Toyota: Japan registrations + notifications, outside Japan the local
               definition, retail or wholesale by country), 'retail', 'wholesale', 'deliveries', 'derived' = computed here from published series
  confidence   filing | press_release | company_data | derived | media     (company_data = the company's own downloadable data file)
Never mix bases across groups without saying so: Toyota 'sales' is not Ford 'wholesale' or VW 'deliveries'.
"""
ROWS = []


def add(group, brand, year, ptype, units, basis, conf, src, url='', scope='', notes=''):
    ROWS.append((group, brand, year, ptype, int(units), basis, conf, src, url, scope, notes))


# =====================================================================================================================
# 1 - TOYOTA   (Toyota Motor Corporation; consolidated group = Toyota incl. Lexus + Daihatsu + Hino)
G_T = 'Toyota Motor Corporation'
PSF = 'https://global.toyota/pages/global_toyota/company/profile/production-sales-figures/'
X24 = PSF + 'production_sales_figures_en_202412.xls'
X25 = PSF + 'production_sales_figures_en_202512.xlsx'
X26 = PSF + 'production_sales_figures_202609.xlsx'
S_X = 'Toyota "Sales, Production, and Export Results" detailed data (Excel), sheet Sales'
S_L = 'Toyota "Sales, Production, and Export Results" detailed data (Excel), sheet Sales of Lexus'
FILES = ' (2007-2023: file of Dec 2024; 2024-2025: file of Dec 2025)'
T_CY = {2007: 8429268, 2008: 7996102, 2009: 6979552, 2010: 7527738, 2011: 7096853, 2012: 8717314, 2013: 8947756, 2014: 9147342, 2015: 9188559, 2016: 9223727, 2017: 9383780,
        2018: 9541748, 2019: 9714253, 2020: 8692168, 2021: 9615157, 2022: 9567184, 2023: 10307395, 2024: 10159336, 2025: 10536807}
D_CY = {2007: 830788, 2008: 866196, 2009: 754406, 2010: 783292, 2011: 730498, 2012: 875662, 2013: 869875, 2014: 915239, 2015: 793760, 2016: 780384, 2017: 816997,
        2018: 848182, 2019: 837990, 2020: 693977, 2021: 725180, 2022: 766091, 2023: 790441, 2024: 536588, 2025: 675285}
H_CY = {2007: 106463, 2008: 109535, 2009: 79242, 2010: 107104, 2011: 121606, 2012: 154795, 2013: 162460, 2014: 168348, 2015: 168764, 2016: 170469, 2017: 185125,
        2018: 203768, 2019: 189879, 2020: 142293, 2021: 155212, 2022: 149972, 2023: 135203, 2024: 125556, 2025: 110483}
L_CY = {2007: 518257, 2008: 434725, 2009: 367029, 2010: 410107, 2011: 403935, 2012: 476568, 2013: 523265, 2014: 582615, 2015: 652453, 2016: 677615, 2017: 668523,
        2018: 698329, 2019: 765330, 2020: 718715, 2021: 760012, 2022: 625392, 2023: 824258, 2024: 851214, 2025: 882231}
TT_CY = {y: T_CY[y] + D_CY[y] + H_CY[y] for y in T_CY}          # = the "Total" line of the Toyota file (checked year by year)
for y, v in T_CY.items():
    add(G_T, 'Toyota (incl. Lexus)', y, 'CY', v, 'sales', 'company_data', S_X + FILES, X24 if y <= 2023 else X25,
        scope='worldwide sales, Toyota + Lexus brands, excl. Daihatsu and Hino', notes='Japan = registrations + notifications (incl. overseas-built models); outside Japan the local definition of sales')
for y, v in L_CY.items():
    add(G_T, 'Lexus', y, 'CY', v, 'sales', 'company_data', S_L + ' (2007-2015: file of Dec 2024; 2016-2025: file of Dec 2025)', X24 if y <= 2015 else X25,
        scope='worldwide, Lexus brand (included in the Toyota (incl. Lexus) line)')
    add(G_T, 'Toyota (excl. Lexus)', y, 'CY', T_CY[y] - v, 'derived', 'derived', 'Toyota (incl. Lexus) minus Lexus, same Toyota Excel files', X24 if y <= 2015 else X25,
        scope='worldwide, Toyota brand only')
for y, v in D_CY.items():
    add(G_T, 'Daihatsu', y, 'CY', v, 'sales', 'company_data', S_X + FILES, X24 if y <= 2023 else X25, scope='worldwide, Daihatsu (kei + small cars + overseas)',
        notes='2024 fell after the Dec 2023 certification-scandal shipment halt' if y == 2024 else '')
for y, v in H_CY.items():
    add(G_T, 'Hino', y, 'CY', v, 'sales', 'company_data', S_X + FILES, X24 if y <= 2023 else X25, scope='worldwide, Hino trucks and buses')
for y, v in TT_CY.items():
    add(G_T, 'Toyota group total (Toyota + Lexus + Daihatsu + Hino)', y, 'CY', v, 'sales', 'company_data', S_X + FILES, X24 if y <= 2023 else X25,
        scope='consolidated group worldwide sales')
# 2026: January-September, from Toyota's own Excel of the Oct 29 2026 release
HINO26 = 'Hino left the Toyota group in April 2026 (merger into ARCHION): a part-year figure, not comparable with earlier years'
for brand, v, nt in [('Toyota (incl. Lexus)', 7515873, ''), ('Lexus', 594218, 'included in Toyota (incl. Lexus)'), ('Toyota (excl. Lexus)', 7515873 - 594218, 'Toyota incl. Lexus minus Lexus'),
                     ('Daihatsu', 513873, ''), ('Hino', 27886, HINO26), ('Toyota group total (Toyota + Lexus + Daihatsu + Hino)', 8057632, 'includes Hino for part of the period only')]:
    der = 'excl.' in brand
    add(G_T, brand, 2026, '9M', v, 'derived' if der else 'sales', 'derived' if der else 'company_data',
        'Toyota "Sales, Production, and Export Results" Excel of the Oct 29 2026 release, column "2026 Cumulative Total" (Jan-Sep)', X26, scope='January-September 2026', notes=nt)
# 2000-2006: Toyota brand incl. Lexus = Japan sales + overseas sales, both from Toyota's own 75-Year History data (the 2007-2011 overlap with the Excel files agrees to within 100 vehicles)
JAPAN = {2000: 1771661, 2001: 1715152, 2002: 1680479, 2003: 1715908, 2004: 1759624, 2005: 1714205, 2006: 1692253}                      # vehicles
OVERSEAS_K = {2000: 3382.6, 2001: 3546.7, 2002: 3838.3, 2003: 4354.5, 2004: 4948.8, 2005: 5554.1, 2006: 6229.3}                          # thousand vehicles
H75 = 'https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/sales/sales_volume/'
for y in JAPAN:
    add(G_T, 'Toyota (incl. Lexus)', y, 'CY', JAPAN[y] + round(OVERSEAS_K[y] * 1000), 'derived', 'derived',
        'Toyota 75-Year History data: "Sales Volume in Japan" (1991-2011 table, Toyota + Lexus) + "Sales Overseas by Region" (TOYOTA IN THE WORLD, Toyota + Lexus, thousand vehicles)',
        H75 + 'overseas/region.html', scope='worldwide, Toyota + Lexus, excl. Daihatsu and Hino',
        notes=f'Japan {JAPAN[y]:,} ({H75}japan/1950.html) + overseas {OVERSEAS_K[y]:,.1f} thousand (rounded to 100 vehicles); Lexus not split out before 2007; Daihatsu and Hino worldwide sales for 2000-2006 not found')

# =====================================================================================================================
# 2 - VOLKSWAGEN GROUP   (Volkswagen AG; deliveries to customers worldwide, incl. the equity-accounted Chinese joint ventures)
# Basis 'deliveries'. Every row records the annual report it was read in. Rule: the figure from the year's own report when read, otherwise the restated
# prior-year figure of the next report ("updated to reflect subsequent statistical trends"). Brand rows exactly as the report lists them.
G_V = 'Volkswagen Group'
WAY = 'http://web.archive.org/web/'
AR = {   # report -> (label, url)
    2025: ('Annual Report 2025, Deliveries', 'https://annualreport2025.volkswagen-group.com/group-management-report/business-development/deliveries.html'),
    2023: ('Annual Report 2023, Deliveries', 'https://annualreport2023.volkswagen-group.com/group-management-report/business-development/deliveries.html'),
    2021: ('Annual Report 2021, Deliveries', 'https://annualreport2021.volkswagenag.com/group-management-report/business-development/deliveries.html'),
    2019: ('Annual Report 2019, Deliveries', 'https://annualreport2019.volkswagenag.com/group-management-report/business-development/deliveries.html'),
    2017: ('Annual Report 2017, Deliveries', 'https://annualreport2017.volkswagenag.com/group-management-report/business-development/deliveries.html'),
    2015: ('Annual Report 2015, Deliveries (printed pp. 96-98)', WAY + '20160504050407/http://annualreport2015.volkswagenag.com:80/group-management-report/business-development/deliveries.html'),
    2014: ('Annual Report 2014, Deliveries', WAY + '20150323221502/http://annualreport2014.volkswagenag.com/group-management-report/business-development/deliveries.html'),
    2013: ('Annual Report 2013, Deliveries', WAY + '20140903072229/http://annualreport2013.volkswagenag.com/group-management-report/business-development/deliveries.html'),
    2012: ('Annual Report 2012, Deliveries', WAY + '20230610141648/https://annualreport2012.volkswagenag.com/managementreport/businessdevelopment/deliveries.html'),
    2011: ('Annual Report 2011, Deliveries', WAY + '20240713184559/https://annualreport2011.volkswagenag.com/managementreport/businessdevelopment/deliveries.html'),
    2010: ('Annual Report 2010, Deliveries', WAY + '20170801213546/http://annualreport2010.volkswagenag.com:80/managementreport/businessdevelopment/deliveries.html'),
    2009: ('Annual Report 2009, Deliveries', WAY + '20170929055731/http://annualreport2009.volkswagenag.com:80/managementreport/businessdevelopment/deliveries.html'),
    2008: ('Annual Report 2008, Deliveries', WAY + '20100918075403/http://annualreport2008.volkswagenag.com:80/managementreport/businessdevelopment/deliveries.html'),
}
SEAT = 'SEAT (incl. CUPRA)'
# year -> (report year, {brand: units}, passenger cars + LCV total or None, commercial vehicles total or None, group total or None, note)
VW = {
    2025: (2025, {'Volkswagen Passenger Cars': 4730574, 'Audi': 1623551, 'ŠKODA': 1043938, SEAT: 586251, 'Bentley': 10131, 'Lamborghini': 10747, 'Porsche': 279449, 'Volkswagen Commercial Vehicles': 393693,
                  'Scania': 94091, 'MAN': 101632, 'International (Navistar)': 63732, 'Volkswagen Truck & Bus': 46111}, 8678334, 305566, 8983900, ''),
    2024: (2025, {'Volkswagen Passenger Cars': 4796192, 'Audi': 1671218, 'ŠKODA': 926567, SEAT: 558159, 'Bentley': 10643, 'Lamborghini': 10687, 'Porsche': 310718, 'Volkswagen Commercial Vehicles': 408281,
                  'Scania': 102120, 'MAN': 95705, 'International (Navistar)': 90562, 'Volkswagen Truck & Bus': 45829}, 8692465, 334216, 9026681, 'restated in the 2025 report'),
    2023: (2023, {'Volkswagen Passenger Cars': 4866803, 'Audi': 1895240, 'ŠKODA': 866820, SEAT: 519176, 'Bentley': 13560, 'Lamborghini': 10112, 'Porsche': 320221, 'Volkswagen Commercial Vehicles': 409406,
                  'Scania': 96568, 'MAN': 115653, 'International (Navistar)': 88880, 'Volkswagen Truck & Bus': 37073}, 8901338, 338174, 9239512, ''),
    2022: (2023, {'Volkswagen Passenger Cars': 4563327, 'Audi': 1614231, 'ŠKODA': 731262, SEAT: 385591, 'Bentley': 15174, 'Lamborghini': 9233, 'Porsche': 309884, 'Volkswagen Commercial Vehicles': 328572,
                  'Scania': 85232, 'MAN': 84372, 'International (Navistar)': 81892, 'Volkswagen Truck & Bus': 53991}, 7957274, 305487, 8262761, 'restated in the 2023 report'),
    2021: (2021, {'Volkswagen Passenger Cars': 4896914, 'Audi': 1680512, 'ŠKODA': 878202, SEAT: 470531, 'Bentley': 14659, 'Lamborghini': 8405, 'Porsche': 301915, 'Bugatti': 63, 'Volkswagen Commercial Vehicles': 359546,
                  'Scania': 90366, 'MAN': 150968, 'International (Navistar)': 29876}, 8610747, 271210, 8881957, 'Navistar included from July 1 2021; Bugatti only until October 31 2021'),
    2020: (2021, {'Volkswagen Passenger Cars': 5328090, 'Audi': 1692773, 'ŠKODA': 1004816, SEAT: 426641, 'Bentley': 11206, 'Lamborghini': 7430, 'Porsche': 272162, 'Bugatti': 77, 'Volkswagen Commercial Vehicles': 371609,
                  'Scania': 72085, 'MAN': 118102}, 9114804, 190187, 9304991, 'restated in the 2021 report'),
    2019: (2019, {'Volkswagen Passenger Cars': 6278345, 'Audi': 1845573, 'ŠKODA': 1242767, SEAT: 574078, 'Bentley': 11006, 'Lamborghini': 8205, 'Porsche': 280800, 'Bugatti': 82, 'Volkswagen Commercial Vehicles': 491559,
                  'Scania': 99457, 'MAN': 142764}, 10732415, 242221, 10974636, 'Volkswagen Commercial Vehicles reported inside Passenger Cars from January 1 2019 (earlier years restated this way)'),
    2018: (2019, {'Volkswagen Passenger Cars': 6244888, 'Audi': 1812485, 'ŠKODA': 1253741, SEAT: 517627, 'Bentley': 10494, 'Lamborghini': 5750, 'Porsche': 256255, 'Bugatti': 76, 'Volkswagen Commercial Vehicles': 499698,
                  'Scania': 96477, 'MAN': 136517}, 10601014, 232994, 10834008, 'restated in the 2019 report (incl. the new segment structure)'),
    2017: (2017, {'Volkswagen Passenger Cars': 6230229, 'Audi': 1878105, 'ŠKODA': 1200535, SEAT: 468431, 'Bentley': 11089, 'Lamborghini': 3815, 'Porsche': 246375, 'Bugatti': 71, 'Volkswagen Commercial Vehicles': 497894,
                  'Scania': 90777, 'MAN': 114134}, None, None, 10741455, 'passenger cars 10,038,650 (without Volkswagen Commercial Vehicles) + commercial vehicles 702,805 (incl. Volkswagen Commercial Vehicles) in the 2017 structure'),
    2016: (2017, {'Volkswagen Passenger Cars': 5980309, 'Audi': 1867738, 'ŠKODA': 1126477, SEAT: 408703, 'Bentley': 11023, 'Lamborghini': 3457, 'Porsche': 237778, 'Bugatti': 1, 'Volkswagen Commercial Vehicles': 477974,
                  'Scania': 81346, 'MAN': 102235}, None, None, 10297041, 'restated in the 2017 report; passenger cars 9,635,486 (without Volkswagen Commercial Vehicles) + commercial vehicles 661,555'),
    2015: (2015, {'Volkswagen Passenger Cars': 5823408, 'Audi': 1803246, 'ŠKODA': 1055501, SEAT: 400037, 'Bentley': 10100, 'Lamborghini': 3245, 'Porsche': 225121, 'Bugatti': 23, 'Volkswagen Commercial Vehicles': 430801,
                  'Scania': 76561, 'MAN': 102474}, None, None, 9930517, 'passenger cars 9,320,681 + commercial vehicles 609,836 (incl. Volkswagen Commercial Vehicles) in the 2015 structure'),
    2014: (2015, {'Volkswagen Passenger Cars': 6118654, 'Audi': 1741129, 'ŠKODA': 1037226, SEAT: 390505, 'Bentley': 11020, 'Lamborghini': 2530, 'Porsche': 189849, 'Bugatti': 45, 'Volkswagen Commercial Vehicles': 446616,
                  'Scania': 79782, 'MAN': 120088}, None, None, 10137444, 'restated in the 2015 report; passenger cars 9,490,958 + commercial vehicles 646,486'),
    2013: (2014, {'Volkswagen Passenger Cars': 6021750, 'Audi': 1575480, 'ŠKODA': 920750, SEAT: 355004, 'Bentley': 10120, 'Lamborghini': 2121, 'Porsche': 162145, 'Bugatti': 47, 'Volkswagen Commercial Vehicles': 462373,
                  'Scania': 80464, 'MAN': 140333}, None, None, None, 'restated in the 2014 report (Saveiro moved into Volkswagen Passenger Cars from January 1 2013; the 2013 report itself shows Volkswagen Passenger Cars 5,932,308 and Volkswagen Commercial Vehicles 551,908)'),
    2012: (2013, {'Volkswagen Passenger Cars': 5738417, 'Audi': 1455123, 'ŠKODA': 939202, SEAT: 321002, 'Bentley': 8510, 'Lamborghini': 2083, 'Porsche': 59513, 'Bugatti': 31, 'Volkswagen Commercial Vehicles': 550156,
                  'Scania': 67401, 'MAN': 134245}, None, None, 9275909, 'restated in the 2013 report; Porsche counted from August 1 2012 only; group total 9,275,909 is the 2012 report figure (9,074,283 passenger cars + LCV + 201,626 trucks and buses)'),
    2011: (2012, {'Volkswagen Passenger Cars': 5091035, 'Audi': 1302659, 'ŠKODA': 879184, SEAT: 350009, 'Bentley': 7003, 'Lamborghini': 1602, 'Bugatti': 38, 'Volkswagen Commercial Vehicles': 528878,
                  'Scania': 80108, 'MAN': 24750}, None, None, None, 'restated in the 2012 report; MAN consolidated from November 9 2011 (partial year); passenger cars + LCV 8,160,408'),
    2010: (2011, {'Volkswagen Passenger Cars': 4502832, 'Audi': 1092411, 'ŠKODA': 762600, SEAT: 339501, 'Bentley': 5117, 'Lamborghini': 1302, 'Bugatti': 40, 'Volkswagen Commercial Vehicles': 435669,
                  'Scania': 63712}, 7139472, None, None, 'restated in the 2011 report'),
    2009: (2010, {'Volkswagen Passenger Cars': 3954551, 'Audi': 949729, 'ŠKODA': 684226, SEAT: 336683, 'Bentley': 4616, 'Lamborghini': 1515, 'Bugatti': 50, 'Volkswagen Commercial Vehicles': 361506,
                  'Scania': 43443}, 6336319, None, None, 'restated in the 2010 report; the report\'s worldwide total (6,336,319) includes Scania'),
    2008: (2009, {'Volkswagen Passenger Cars': 3667843, 'Audi': 1003469, 'ŠKODA': 674530, SEAT: 368104, 'Bentley': 7604, 'Lamborghini': 2430, 'Bugatti': 71, 'Volkswagen Commercial Vehicles': 502265,
                  'Scania': 30527}, 6256843, None, None, 'restated in the 2009 report; Scania only from its consolidation in 2008 (part-year); the report\'s worldwide total (6,256,843) includes Scania'),
    2007: (2008, {'Volkswagen Passenger Cars': 3663154, 'Audi': 964151, 'ŠKODA': 630032, SEAT: 431024, 'Bentley': 10014, 'Lamborghini': 2406, 'Bugatti': 81, 'Volkswagen Commercial Vehicles': 488726}, 6189588, None, None,
                  'restated in the 2008 report; Scania and MAN not yet in the Group'),
}
for y, (rep, brands, pc, cv, tot, note) in VW.items():
    label, url = AR[rep]
    scope = 'deliveries to customers worldwide, incl. equity-accounted Chinese joint ventures'
    for b, u in brands.items():
        add(G_V, b, y, 'CY', u, 'deliveries', 'filing', f'Volkswagen Group {label}', url, scope=scope, notes=note)
    if tot:
        add(G_V, 'Volkswagen Group total', y, 'CY', tot, 'deliveries', 'filing', f'Volkswagen Group {label}', url, scope='all brands, passenger cars + LCV + commercial vehicles', notes=note)
    if pc:
        add(G_V, 'Passenger cars and light commercial vehicles (Group)', y, 'CY', pc, 'deliveries', 'filing', f'Volkswagen Group {label}', url, scope=scope, notes=note)
    if cv:
        add(G_V, 'Commercial vehicles (Group)', y, 'CY', cv, 'deliveries', 'filing', f'Volkswagen Group {label}', url, scope='Scania, MAN, International, Volkswagen Truck & Bus', notes=note)
# check: where the report gives a passenger car + LCV total, the passenger-car brand rows (incl. Volkswagen Commercial Vehicles) must add up to it
_PCB = ('Volkswagen Passenger Cars', 'Audi', 'ŠKODA', SEAT, 'Bentley', 'Lamborghini', 'Porsche', 'Bugatti', 'Volkswagen Commercial Vehicles')
for y, (rep, brands, pc, cv, tot, note) in VW.items():
    if pc:
        s = sum(v for b, v in brands.items() if b in _PCB) + (brands['Scania'] if y in (2008, 2009) else 0)   # the 2009 and 2010 reports' "Worldwide" row still contained Scania
        assert s == pc, (y, s, pc)

# --- Volkswagen Group 2000-2006: the annual reports of that time give deliveries by BRAND GROUP (and, in 2000, 2001 and the 2007 report's 2006 column, by brand).
# Volkswagen brand group = Volkswagen Passenger Cars + Škoda + Bentley + Bugatti; Audi brand group = Audi + SEAT + Lamborghini; Commercial Vehicles = Volkswagen Commercial Vehicles
# (the 2001 figures add up: Audi 726,134 + SEAT 487,617 + Lamborghini 297 = 1,214,048 against the Audi brand group's 1,214,047 in the 2002 report).
UAB = 'https://ddd.uab.cat/pub/infanu/146223/iaVOLKSWAGENa%dieng.pdf'
VW_SCOPE_OLD = 'deliveries to customers worldwide; Volkswagen brand group = Volkswagen Passenger Cars + Škoda + Bentley + Bugatti, Audi brand group = Audi + SEAT + Lamborghini, Commercial Vehicles = Volkswagen Commercial Vehicles'
# year: (report, pdf page, note, {Volkswagen brand group, Audi brand group, Commercial Vehicles, total})
VW_BG = {
    2001: (2002, 20, 'restated in the 2002 report', (3566235, 1214047, 299805, 5080087)),
    2002: (2003, 35, 'restated in the 2003 report', (3500630, 1202579, 280385, 4983594)),
    2003: (2004, 109, 'restated in the 2004 report', (3525553, 1231349, 258825, 5015727)),
    2004: (2005, 56, 'restated in the 2005 report', (3521694, 1223121, 333820, 5078635)),
    2005: (2006, 60, 'restated in the 2006 report', (3588690, 1252955, 401562, 5243207)),
    2006: (2006, 60, '', (3954526, 1337393, 441681, 5733600)),
}
for y, (rep, pg, note, vals) in VW_BG.items():
    assert sum(vals[:3]) == vals[3], (y, sum(vals[:3]), vals[3])
    src = f'Volkswagen AG Annual Report {rep}, deliveries to customers by market (PDF p. {pg})'
    for b, u in zip(('Volkswagen brand group', 'Audi brand group', 'Commercial Vehicles (Volkswagen Commercial Vehicles)'), vals[:3]):
        add(G_V, b, y, 'CY', u, 'deliveries', 'filing', src, UAB % rep, scope=VW_SCOPE_OLD, notes=note)
    add(G_V, 'Volkswagen Group total', y, 'CY', vals[3], 'deliveries', 'filing', src, UAB % rep, scope='all brands (the "Worldwide" row)', notes=note)
# by brand: 2000 and 2001 (own reports), 2006 (the 2007 report's restated prior-year column)
VW_BR = {
    2000: (2000, 22, '', {'Volkswagen Passenger Cars': 3127471, 'Volkswagen Commercial Vehicles': 328798, 'Audi': 653377, SEAT: 514976, 'ŠKODA': 435403, 'Bentley (reported as Rolls-Royce/Bentley)': 1822, 'Lamborghini': 296}, 5062143),
    2001: (2001, 26, '', {'Volkswagen Passenger Cars': 3105673, 'Volkswagen Commercial Vehicles': 299706, 'Audi': 726134, SEAT: 487617, 'ŠKODA': 462321, 'Bentley (reported as Rolls-Royce/Bentley)': 1799, 'Lamborghini': 297}, 5083547),
    2006: (2007, 122, 'restated in the 2007 report', {'Volkswagen Passenger Cars': 3396098, 'Audi': 905188, 'ŠKODA': 549667, SEAT: 429355, 'Bentley': 9387, 'Lamborghini': 2095, 'Volkswagen Commercial Vehicles': 441457, 'Bugatti': 45}, 5733292),
}
for y, (rep, pg, note, brands, tot) in VW_BR.items():
    assert sum(brands.values()) == tot, (y, sum(brands.values()), tot)
    src = f'Volkswagen AG Annual Report {rep}, deliveries by brand (PDF p. {pg})'
    for b, u in brands.items():
        add(G_V, b, y, 'CY', u, 'deliveries', 'filing', src, UAB % rep, scope='deliveries to customers worldwide', notes=note)
    if y == 2000:
        add(G_V, 'Volkswagen Group total', y, 'CY', tot, 'deliveries', 'filing', src, UAB % rep, scope='all brands (the "Worldwide" row)', notes='')
        # brand groups of 2000 are derived from the brand figures (the 2000 report has no brand-group table)
        for b, parts in (('Volkswagen brand group', ('Volkswagen Passenger Cars', 'ŠKODA', 'Bentley (reported as Rolls-Royce/Bentley)')), ('Audi brand group', ('Audi', SEAT, 'Lamborghini')),
                         ('Commercial Vehicles (Volkswagen Commercial Vehicles)', ('Volkswagen Commercial Vehicles',))):
            add(G_V, b, y, 'CY', sum(brands[p] for p in parts), 'derived', 'derived', src + ': sum of the brands in the group', UAB % rep, scope=VW_SCOPE_OLD, notes='derived from the brand figures')

# =====================================================================================================================
# 3 - STELLANTIS (FCA 2012-2020 + PSA 2018-2020, Stellantis from 2021).  Shipments by segment as reported in the Forms 20-F / annual reports (thousand units -> units).
# The holdings' filings do NOT give a brand table for the Group: only the Maserati segment (and Ferrari 2012-2014) are brands. PSA's brand groups
# (Peugeot-Citroën-DS and Opel/Vauxhall) appear for 2018-2020 in the Stellantis FY2020 Form 20-F ("About this report": PSA information).
G_S = 'Stellantis N.V. (FCA / PSA)'
SEC = 'https://www.sec.gov/Archives/edgar/data/1605484/'
STLA = 'https://www.stellantis.com/content/dam/stellantis-corporate/investors/financial-reports/Stellantis-NV-%s1231-Annual-Report.pdf'
S_SRC = {   # report -> (label, url)
    'FY2014': ('FCA Form 20-F FY2014, shipments by segment', SEC + '000160548415000011/fca2014123120f.htm'),
    'FY2017': ('FCA Form 20-F FY2017, shipments by segment', SEC + '000160548418000008/fca2017123120f.htm'),
    'FY2019': ('FCA Form 20-F FY2019, shipments by segment', SEC + '000160548420000011/fca20191231annualreportand.htm'),
    'FY2020': ('Stellantis Form 20-F FY2020 (FCA), shipments by segment', SEC + '000160548421000032/stellantis-20201231.htm'),
    'AR2022': ('Stellantis Annual Report 2022, consolidated shipments by segment', STLA % '2022'),
    'AR2023': ('Stellantis Annual Report 2023, consolidated shipments by segment', STLA % '2023'),
    'AR2025': ('Stellantis Annual Report 2025, consolidated shipments by segment', STLA % '2025'),
}
# FCA segments 2012-2020: year -> (report, NAFTA, LATAM, APAC, EMEA, Ferrari, Maserati, total consolidated, JV or None, combined or None)   thousand units
FCA_SEG = {
    2012: ('FY2014', 2115, 979, 103, 1012, 7, 6, 4223, None, None, 'Ferrari still consolidated'),
    2013: ('FY2014', 2238, 950, 163, 979, 7, 15, 4352, None, None, 'Ferrari still consolidated'),
    2014: ('FY2014', 2493, 827, 220, 1024, 7, 36, 4608, None, None, 'Ferrari still consolidated'),
    2015: ('FY2017', 2726, 553, 149, 1142, 0, 32, 4602, 136, 4738, 'as restated in the FY2017 filing (Ferrari excluded)'),
    2016: ('FY2017', 2587, 456, 91, 1306, 0, 42, 4482, 238, 4720, ''),
    2017: ('FY2017', 2401, 521, 85, 1365, 0, 51, 4423, 317, 4740, ''),
    2018: ('FY2019', 2633, 585, 84, 1318, 0, 35, 4655, 187, 4842, ''),
    2019: ('FY2019', 2401, 577, 76, 1199, 0, 19, 4272, 146, 4418, ''),
    2020: ('FY2020', 1842, 475, 62, 858, 0, 17, 3254, 181, 3435, ''),
}
for y, (rep, na, la, ap, em, fe, ma, tot, jv, comb, note) in FCA_SEG.items():
    assert abs(na + la + ap + em + fe + ma - tot) <= 2, (y, na + la + ap + em + fe + ma, tot)
    lab, url = S_SRC[rep]
    sc = 'consolidated shipments (vehicles shipped to dealers/distributors by consolidated subsidiaries), thousand units rounded in the filing'
    for b, v in (('North America (NAFTA until 2020)', na), ('LATAM (FCA segment 2012-2020; South America from 2021)', la), ('APAC (FCA segment 2012-2020)', ap), ('EMEA (FCA segment 2012-2020)', em), ('Maserati', ma), ('Ferrari', fe)):
        if b == 'Ferrari' and not fe:
            continue
        add(G_S, b, y, 'CY', v * 1000, 'shipments', 'filing', lab, url, scope=sc, notes=note)
    add(G_S, 'Total consolidated shipments', y, 'CY', tot * 1000, 'shipments', 'filing', lab, url, scope=sc, notes=note)
    if jv is not None:
        add(G_S, 'Joint venture shipments', y, 'CY', jv * 1000, 'shipments', 'filing', lab, url, scope='shipments by unconsolidated joint ventures (China, Turkey, Italy...)', notes=note)
        add(G_S, 'Total combined shipments', y, 'CY', comb * 1000, 'shipments', 'filing', lab, url, scope='consolidated + joint venture shipments', notes=note)
# Stellantis 2021-2025: year -> (report, North America, South America, China/India/APAC, Enlarged Europe, Middle East & Africa, Maserati, total, JV, combined)
STLA_SEG = {
    2021: ('AR2022', 1764, 811, 118, 2847, 272, 24, 5836, 213, 6049),
    2022: ('AR2023', 1861, 859, 127, 2626, 283, 26, 5782, 221, 6003),
    2023: ('AR2023', 1903, 879, 102, 2814, 443, 27, 6168, 225, 6393),
    2024: ('AR2025', 1432, 912, 61, 2576, 423, 11, 5415, 111, 5526),
    2025: ('AR2025', 1472, 1000, 61, 2490, 453, 8, 5484, 89, 5573),
}
for y, (rep, na, sa, ci, ee, mea, ma, tot, jv, comb) in STLA_SEG.items():
    assert abs(na + sa + ci + ee + mea + ma - tot) <= 2, (y, na + sa + ci + ee + mea + ma, tot)
    lab, url = S_SRC[rep]
    sc = 'consolidated shipments, thousand units rounded in the report'
    for b, v in (('North America (NAFTA until 2020)', na), ('LATAM (FCA segment 2012-2020; South America from 2021)', sa), ('China and India & Asia Pacific (Stellantis segment)', ci), ('Enlarged Europe (Stellantis segment)', ee),
                 ('Middle East & Africa (Stellantis segment)', mea), ('Maserati', ma)):
        add(G_S, b, y, 'CY', v * 1000, 'shipments', 'filing', lab, url, scope=sc, notes='segment structure of Stellantis (Enlarged Europe and Middle East & Africa replace FCA EMEA)' if y == 2021 else '')
    add(G_S, 'Total consolidated shipments', y, 'CY', tot * 1000, 'shipments', 'filing', lab, url, scope=sc)
    add(G_S, 'Joint venture shipments', y, 'CY', jv * 1000, 'shipments', 'filing', lab, url, scope='shipments by joint ventures')
    add(G_S, 'Total combined shipments', y, 'CY', comb * 1000, 'shipments', 'filing', lab, url, scope='consolidated + joint venture shipments')
# PSA brand groups 2018-2020 (vehicle sales, passenger cars + LCV, incl. CKD kits; 2018 includes about 144,000 vehicles sold in Iran by Iran Khodro and IKAP, 141,000 of them under a Peugeot licence)
PSA = {2020: (1879788, 632687, 2512475), 2019: (2505665, 973431, 3479096), 2018: (2839708, 1038057, 3877765)}
for y, (pcd, ov, tot) in PSA.items():
    assert pcd + ov == tot, (y, pcd + ov, tot)
    lab, url = S_SRC['FY2020'][0].replace('shipments by segment', 'PSA vehicle sales by region'), S_SRC['FY2020'][1]
    sc = 'PSA vehicle sales worldwide, passenger cars + LCV, including CKD kits'
    nt = 'includes about 144,000 vehicles sold in Iran by Iran Khodro and IKAP (141,000 under a Peugeot licence)' if y == 2018 else ''
    add(G_S, 'Peugeot, Citroën and DS (PCD, PSA)', y, 'CY', pcd, 'sales', 'filing', lab, url, scope=sc, notes=nt)
    add(G_S, 'PSA Group total', y, 'CY', tot, 'sales', 'filing', lab, url, scope=sc, notes=nt)   # Opel/Vauxhall (OV) is loaded by brand in PSA_BR below

# PSA brand tables 2001-2020, "Ventes mondiales consolidees" / "Worldwide sales" (passenger cars + light commercial vehicles, assembled vehicles + CKD kits).
# Sources: PSA Documents de reference (2001-2008), PSA sales press releases filed with the AMF (BusinessWire regulated news, 2009-2020).
DR = 'https://www.bnains.org/archives/communiques/Peugeot/%s_Document_de_reference_%s_Peugeot.pdf'
AMF = 'https://echanges.dila.gouv.fr/OPENDATA/AMF/BWR/%s/%s/FCBWR%s_%s.pdf'
PSA_SRC = {
    'DR2003': ('PSA Peugeot Citroen Rapport annuel / Document de reference 2003, Ventes mondiales consolidees (p. 155)', DR % ('20040427', '2003')),
    'DR2005': ('PSA Peugeot Citroen Document de reference 2005, Ventes mondiales consolidees (p. 130)', DR % ('20060424', '2005')),
    'DR2006': ('PSA Peugeot Citroen Document de reference 2006, Ventes mondiales consolidees (p. 138)', DR % ('20070423', '2006')),
    'DR2008': ('PSA Peugeot Citroen Document de reference 2008, Ventes mondiales consolidees (6.1.4)', DR % ('20090424', '2008')),
    'PR2010': ('PSA Peugeot Citroen press release 13 Jan 2011, Worldwide sales 2009 and 2010 (AMF regulated news)', AMF % ('2011', '01', '064133', '20110113')),
    'PR2011': ('PSA Peugeot Citroen press release 12 Jan 2012, Worldwide sales 2010 and 2011 (AMF regulated news)', AMF % ('2012', '01', '074102', '20120112')),
    'PR2012': ('PSA Peugeot Citroen press release 9 Jan 2013, Worldwide sales 2012 versus 2011 (AMF regulated news)', AMF % ('2013', '01', '086824', '20130109')),
    'PR2014': ('PSA Peugeot Citroen press release 14 Jan 2015, Worldwide automobile sales 2013 and 2014 (AMF regulated news)', AMF % ('2015', '01', '082695', '20150114')),
    'PR2015': ('PSA Peugeot Citroen press release 12 Jan 2016, Worldwide sales 2014 and 2015 (AMF regulated news)', AMF % ('2016', '01', '090305', '20160112')),
    'PR2016': ('Groupe PSA press release 11 Jan 2017, Ventes mondiales consolidees 2015 and 2016 (AMF regulated news)', AMF % ('2017', '01', '098023', '20170111')),
    'PR2018': ('Groupe PSA press release 15 Jan 2019, Consolidated world sales 2017 and 2018 (AMF regulated news)', AMF % ('2019', '01', '115005', '20190115')),
    'PR2019': ('Groupe PSA press release 16 Jan 2020, Total consolidated world sales 2018 and 2019 (AMF regulated news)', AMF % ('2020', '01', '122981', '20200116')),
    'PR2020': ('Groupe PSA press release 14 Jan 2021, Total consolidated world sales 2019 and 2020 (AMF regulated news)', AMF % ('2021', '01', '131012', '20210114')),
}
# year -> (source key, Peugeot, Citroen, DS or None, Opel/Vauxhall or None, PSA total, note)
PSA_BR = {
    2001: ('DR2003', 1899200, 1233600, None, None, 3132800, ''),
    2002: ('DR2003', 1955400, 1312100, None, None, 3267500, ''),
    2003: ('DR2003', 1913600, 1372500, None, None, 3286100, ''),
    2004: ('DR2005', 2027200, 1348100, None, None, 3375300, ''),
    2005: ('DR2005', 1995500, 1394500, None, None, 3390000, ''),
    2006: ('DR2006', 1959800, 1406100, None, None, 3365900, ''),
    2007: ('DR2008', 1967100, 1461300, None, None, 3428400, ''),
    2008: ('DR2008', 1904100, 1356300, None, None, 3260400, ''),
    2009: ('PR2010', 1841500, 1346400, None, None, 3187900, ''),
    2010: ('PR2011', 2141790, 1460373, None, None, 3602163, ''),
    2011: ('PR2011', 2113728, 1435688, None, None, 3549416, ''),
    2012: ('PR2012', 1700000, 1265000, None, None, 2965000, 'rounded to thousands in the release'),
    2013: ('PR2014', 1552675, 1143326, 122694, None, 2818695, 'DS shown separately from Citroen as restated in the 2014 release (the 2013 release gave Citroen incl. DS: 1,266,000)'),
    2014: ('PR2014', 1635193, 1185234, 118472, None, 2938899, ''),
    2015: ('PR2015', 1709723, 1160941, 102335, None, 2972999, ''),
    2016: ('PR2016', 1919460, 1140941, 85981, None, 3146382, 'includes 233,000 vehicles produced in Iran under Peugeot licence'),
    2017: ('PR2018', 2119845, 1055676, 52860, 403933, 3632314, 'Opel/Vauxhall consolidated by PSA from 1 August 2017 only (5 months)'),
    2018: ('PR2018', 1740214, 1046229, 53265, 1038057, 3877765, 'Peugeot includes about 144,000 vehicles sold in Iran by Iran Khodro / IKAP (1,596,216 excluding Iran)'),
    2019: ('PR2020', 1453823, 989853, 61989, 973431, 3479096, 'as restated in the 2020 release (the 2019 release gave 1,456,463 / 992,825 / 62,512 / 977,130 = 3,488,930)'),
    2020: ('PR2020', 1118912, 717190, 43686, 632687, 2512475, ''),
}
for y, (sk, pe, ci, ds, ov, tot, nt) in PSA_BR.items():
    assert pe + ci + (ds or 0) + (ov or 0) == tot, (y, pe + ci + (ds or 0) + (ov or 0), tot)
    lab, url = PSA_SRC[sk]
    sc = 'PSA worldwide sales, passenger cars + light commercial vehicles, assembled vehicles + CKD kits'
    ci_nt = '; '.join(x for x in (nt, 'Citroen includes the DS line (DS3/DS4/DS5, Citroen DS) until 2013' if y <= 2012 else '') if x)
    add(G_S, 'Peugeot', y, 'CY', pe, 'sales', 'filing', lab, url, scope=sc, notes='' if y == 2013 else nt)
    add(G_S, 'Citroën', y, 'CY', ci, 'sales', 'filing', lab, url, scope=sc, notes=ci_nt if y <= 2013 else '')
    if ds:
        add(G_S, 'DS Automobiles', y, 'CY', ds, 'sales', 'filing', lab, url, scope=sc, notes='DS was a Citroen sub-line before 2014 and a separate brand from 2015' if y <= 2014 else '')
    if ov:
        add(G_S, 'Opel/Vauxhall', y, 'CY', ov, 'sales', 'filing', lab, url, scope=sc, notes='Opel/Vauxhall belonged to General Motors until 31 July 2017' if y == 2017 else '')
    if y < 2018:
        add(G_S, 'PSA Group total', y, 'CY', tot, 'sales', 'filing', lab, url, scope=sc, notes='' if y != 2017 else 'includes Opel/Vauxhall from 1 August 2017')

# Brand figures published by the brands / holding in press releases (2012-2026). Several are rounded in the release ("around", "more than") and flagged in notes.
# Fetched from media.stellantis.com (pages are public; the PDF attachments sit behind a download captcha and were NOT used).
MS = 'https://www.media.stellantis.com/'
PEU = {  # year -> (units, source page, note)
    2022: (1056182, 'em-en/peugeot/press/peugeot-sales-results-2022', 'registrations worldwide; 27.4% outside EU30'),
    2023: (1124268, 'em-en/peugeot/press/peugeot-sales-results-2023', 'registrations worldwide (+6% on 2022)'),
    2024: (1097750, 'em-en/peugeot/press/peugeot-sales-results-2024', 'registrations worldwide; 25.1% outside Europe (Enlarged Europe 827,523; Middle East & Africa 121,429)'),
}
for y, (u, pg, nt) in PEU.items():
    add(G_S, 'Peugeot', y, 'CY', u, 'registrations', 'press_release', 'Peugeot sales results %d (Stellantis Media)' % y, MS + pg, scope='Peugeot worldwide registrations, passenger cars + light commercial vehicles', notes=nt)
add(G_S, 'Citroën', 2021, 'CY', 796868, 'sales', 'media', 'Journal de l\'Automobile, 14 Jan 2022 "Pres de 800 000 ventes pour Citroen en 2021" (brand figure)', 'https://journalauto.com/constructeurs/pres-de-800-000-ventes-pour-citroen-en-2021/',
    scope='Citroen worldwide sales', notes='brand-reported; Automotive News quotes the automaker at +7% vs 2020 (the 2020 base is not restated in the release). Not found from a free official Stellantis page')
add(G_S, 'Citroën', 2026, 'H1', 373700, 'sales', 'press_release', 'Citroen first half 2026 press release (Stellantis Media)', MS + 'em-en/citroen/press/a-renewed-range-a-confirmed-dynamic-citroen-picked-up-speed-in-the-first-half-of-2026',
    scope='Citroen worldwide sales, January-June 2026', notes='+4.4% on H1 2025; Q1 2026 was 190,000 (+10%)')
add(G_S, 'Opel/Vauxhall', 2023, 'CY', 670000, 'sales', 'press_release', 'Opel increases global sales by a strong 15 percent in 2023 (Stellantis Media, 30 Jan 2024)', MS + 'em-en/opel/press/opel-increases-global-sales-by-a-strong-15-percent-in-2023',
    scope='Opel + Vauxhall worldwide sales', notes='"around 670,000 vehicles" (rounded in the release); +15% on 2022; incl. about 125,000 LCV')
add(G_S, 'Opel/Vauxhall', 2026, 'H1', 313000, 'sales', 'press_release', 'Opel continues growth momentum, first half 2026 (Stellantis Media)', MS + 'em-en/opel/press/opel-continues-growth-momentum-new-registrations-market-share-and-electric-vehicle-sales-increase-in-the-first-half-year',
    scope='Opel + Vauxhall worldwide sales, January-June 2026', notes='"around 313,000 vehicles" (rounded)')
add(G_S, 'Fiat', 2023, 'CY', 1350000, 'sales', 'press_release', 'In 2023 FIAT continues to grow by 12% globally (Stellantis Media)', MS + 'uk-en/fiat/press/in-2023-fiat-continues-to-grow-by-12-globally-and-confirms-it-has-taken-the-top-spot-as-stellantis-volume-brand-leader-in-italy-brazil-turkey-and-algeria',
    scope='Fiat worldwide sales', notes='"1.35 million" (rounded in the release), +12%')
add(G_S, 'Fiat', 2024, 'CY', 1200000, 'sales', 'press_release', 'In 2024 FIAT confirms the leadership in its 4 domestic markets (Stellantis Media, 21 Jan 2025)', MS + 'em-en/fiat/press/in-2024-fiat-confirms-the-leadership-in-its-4-domestic-markets-in-3-continents-and-its-role-as-the-first-stellantis-brand-with-more-than-1-2-million-units-sold-globally',
    scope='Fiat worldwide sales', notes='"more than 1.2 million units" (lower bound, not an exact count); Brazil 521 thousand, Italy 190 thousand')
add(G_S, 'Alfa Romeo', 2025, 'CY', 73000, 'sales', 'press_release', 'Alfa Romeo accelerates in 2025 with global growth of over 20% (Stellantis Media, 3 Mar 2026)', MS + 'uk-en/alfa-romeo/press/alfa-romeo-accelerates-in-2025-with-global-growth-of-over-20-and-junior-leading-sales-growth-of-80-in-the-uk',
    scope='Alfa Romeo worldwide registrations', notes='"over 73,000 units" (lower bound); +20.1% on 2024; Europe +31.1% and over 80% of volume')
JEEP = {  # year -> (units, source label, url, note)
    2012: (701626, 'Jeep brand sets all-time global sales record in 2012 (Chrysler Group LLC release, 3 Jan 2013)', 'https://www.automotiveworld.com/news-releases/jeep-brand-sets-all-time-global-sales-record-in-2012', 'prior record 675,494 (1999); US 474,131; +19% on 2011'),
    2013: (731565, 'Jeep brand records new all-time global sales record in 2013 (Stellantis Media)', MS + 'uk-en/jeep/press/jeep-brand-records-new-all-time-global-sales-record-in-2013', '+4% on 2012'),
    2014: (1017019, 'Jeep vehicle sales exceed 1 million units, third consecutive global record (Stellantis Media, 5 Jan 2015)', MS + 'uk-en/jeep/press/jeep-vehicle-sales-exceed-1-million-units-resulting-in-third-consecutive-global-record', '+39% on 2013'),
    2015: (1237583, 'Jeep brand records fourth consecutive global sales record (Stellantis Media, 5 Jan 2016)', MS + 'em-en/jeep/press/jeep-brand-records-fourth-consecutive-global-sales-record', 'US 865,028; +22% on 2014'),
}
for y, (u, lab, url, nt) in JEEP.items():
    add(G_S, 'Jeep', y, 'CY', u, 'sales', 'press_release', lab, url, scope='Jeep worldwide vehicle sales', notes=nt)
add(G_S, 'Jeep', 2016, 'CY', 1410000, 'sales', 'press_release', 'FCA via ANSA, 10 Jan 2017 "New Jeep global sales record in 2016"', 'https://www.ansa.it/english/news/business/2017/01/10/new-jeep-global-sales-record-in-2016_51c4edc1-ac60-47ef-b0f8-574de0c46380.html',
    scope='Jeep worldwide vehicle sales', notes='"1.41 million units", +12% (rounded; exact FCA release not located)')
add(G_S, 'Jeep (combined shipments)', 2016, 'CY', 1424000, 'shipments', 'filing', 'FCA delivers record 2016 results (Stellantis Media, 25 Jan 2017)', MS + 'uk-en/fiat/press/fca-delivers-record-2016-results',
    scope='Jeep combined shipments (consolidated + joint ventures), thousand units', notes='+9% on 2015')

# VERcity (auto.vercity.ru) brand sales statistics: third-party compilation (AEB, ACEA, Automotive News, GoodCarBadCar, Focus2move) with a worldwide Jan-Dec series per brand.
# NOT company-reported: used ONLY for brand-years with no holding/press-release figure above, from 2015 on (the older years are erratic, e.g. Maserati 2013 1,336 vs 15k shipped).
# Measured gap against the company-reported figures already in this table: Peugeot 2022-24 -4.3% / -4.6% / -1.9%; Jeep 2012-16 -10.6% / -11.7% / -11.1% / -5.8% / -2.7%; Citroen 2021 -4.4%, 2017-19 -6% to -10% (DS included);
# Fiat 2023 -8%; Opel + Vauxhall 2023 -7%; Alfa Romeo 2024 60,167 vs about 60.8k implied by Alfa's own +20.1% in 2025. No 2020 row exists on the site; 2025 = January-June only.
VC = 'https://auto.vercity.ru/statistics/sales/marks/%s/'
VC_NOTE = 'third-party compilation, typically 2-12% below company-reported totals; fills a year with no company figure'
VC_CY = {  # brand label -> (vercity slug(s), {year: units})
    'Peugeot': (('peugeot',), {2021: 1159797}),
    'Citroën': (('citroen',), {2022: 679814, 2023: 685566, 2024: 678228}),
    'DS Automobiles': (('ds',), {2021: 48590, 2022: 56176, 2023: 54952, 2024: 40968}),
    'Opel/Vauxhall': (('opel', 'vauxhall'), {2022: 434256 + 111606, 2024: 463275 + 115369}),
    'Fiat': (('fiat',), {2015: 1534042, 2016: 1467740, 2017: 1512735, 2018: 1389151, 2019: 1321469, 2021: 1261296, 2022: 1151327}),
    'Jeep': (('jeep',), {2017: 1374658, 2018: 1532750, 2019: 1439252, 2021: 1224426, 2022: 1064784, 2023: 1011132, 2024: 944767}),
    'Alfa Romeo': (('alfa_romeo',), {2015: 63799, 2016: 71329, 2017: 104161, 2018: 113232, 2019: 77738, 2021: 50679, 2022: 50831, 2023: 68754, 2024: 60167}),
    'Lancia': (('lancia',), {2015: 61649, 2016: 67152, 2017: 60542, 2018: 48582, 2019: 58775, 2021: 43773, 2022: 40990, 2023: 44715, 2024: 32558}),
    'Ram': (('ram',), {2015: 607827, 2016: 656352, 2017: 682921, 2018: 710753, 2019: 829316, 2021: 750337, 2022: 656796, 2023: 664081, 2024: 567946}),
    'Dodge': (('dodge',), {2015: 640507, 2016: 617027, 2017: 548495, 2018: 527194, 2019: 481877, 2021: 240126, 2022: 218058, 2023: 229604, 2024: 168283}),
    'Chrysler': (('chrysler',), {2015: 402037, 2016: 310327, 2017: 257500, 2018: 230974, 2019: 187982, 2021: 172142, 2022: 171675, 2023: 193017, 2024: 166241}),
}
VC_H1_2025 = {'Peugeot': 568438, 'Citroën': 335287, 'DS Automobiles': 18393, 'Opel/Vauxhall': 216954 + 58329, 'Fiat': 552287, 'Alfa Romeo': 38813, 'Lancia': 6445, 'Jeep': 461737, 'Ram': 264197, 'Dodge': 58386, 'Chrysler': 69961}
_have = {(r[1], r[2], r[3]) for r in ROWS if r[0] == G_S}
for b, (slugs, yrs) in VC_CY.items():
    for y, u in yrs.items():
        if (b, y, 'CY') in _have:
            continue
        add(G_S, b, y, 'CY', u, 'sales', 'media', 'VERcity brand sales statistics (auto.vercity.ru)', VC % slugs[0], scope='VERcity worldwide compilation, Jan-Dec' + (' (Opel + Vauxhall pages added)' if len(slugs) > 1 else ''), notes=VC_NOTE)
for b, u in VC_H1_2025.items():
    add(G_S, b, 2025, 'H1', u, 'sales', 'media', 'VERcity brand sales statistics (auto.vercity.ru)', VC % VC_CY[b][0][0], scope='VERcity worldwide compilation, January-June 2025' + (' (Opel + Vauxhall pages added)' if len(VC_CY[b][0]) > 1 else ''), notes=VC_NOTE)

# =====================================================================================================================
# HYUNDAI, KIA, HONDA, NISSAN, SUZUKI, FORD worldwide 2012-2025 + January-September 2026 (added 2027-01-01, Frank's gap list). 2026 stops in September for every brand so that
# the partial years compare; January-November is in the notes where the company publishes it. Refresh: read the December releases in January-February, replace the 9M row by a CY row.
def _many(group, brand, data, basis, conf, src, url, scope, notes=''):
    for y, v in data.items():
        add(group, brand, y, 'CY', v, basis, conf, src, url, scope=scope, notes=notes)


# Hyundai: KRX disclosure "December YYYY Sales Results" (YTD table). Each year = the figure reprinted as prior year in the NEXT December's disclosure when there is one
HMC = 'https://www.hyundai.com/worldwide/en/company/ir/notices/view-0000000%d-en-10-1-'
B_H, SC_H = 'Hyundai (incl. Genesis)', 'worldwide, Hyundai + Genesis: Korea domestic + overseas wholesale'
for y, (v, nid, nt) in {
        2012: (4401946, 253, 'prior-year column of the December 2013 disclosure'),
        2013: (4732533, 239, 'restated; first print 4,721,156'),
        2014: (4963535, 223, 'restated; first print 4,963,456'),
        2015: (4964831, 206, 'restated; first print 4,964,837'),
        2016: (4815542, 183, 'restated without CKD kits; first print 4,860,049. 2016-2018 exclude CKD kits, so 2015 to 2016 is not like for like'),
        2017: (4506275, 160, 'excludes CKD kits; first print 4,504,825'),
        2018: (4589199, 135, 'excludes CKD kits; first print 4,586,775'),
        2019: (4425528, 112, 'restated including CKD kits; first print 4,422,644 without them'),
        2020: (3743514, 112, 'includes CKD kits'),
        2021: (3890726, 70, 'restated, includes CKD kits'),
        2022: (3944579, 70, 'includes CKD kits'),
        2023: (4216898, 299, 'prior-year column of the December 2024 disclosure'),
        2024: (4141791, 299, '')}.items():
    add('Hyundai Motor Group', B_H, y, 'CY', v, 'wholesale', 'filing', 'Hyundai Motor "December Sales Results" disclosure to the Korea Exchange', HMC % nid, scope=SC_H, notes=nt)
add('Hyundai Motor Group', B_H, 2025, 'CY', 4138389, 'wholesale', 'press_release', 'Hyundai Motor 2025 annual and Q4 business results', 'https://www.hyundaimotorgroup.com/en/news/hyundai-motor-announces-2025-annual-and-q4-business-results', scope=SC_H)
add('Hyundai Motor Group', B_H, 2026, '9M', 2886763, 'wholesale', 'filing', 'Hyundai Motor "September 2026 Sales Results" disclosure', HMC % 377, scope='January-September 2026, ' + SC_H, notes='January-November 2026: 3,550,829 (-6.8%), notice 385')

# Kia: two company series. 2012-2016 = factory shipments incl. overseas plants; 2017 on = wholesale
KIR = 'https://worldwide.kia.com/en/company/ir/archive/ir-library'
KN = 'https://www.kianewscenter.com/news/'
K_S = 'worldwide, Kia: shipments from Korean and overseas plants'
K_W = 'worldwide, Kia: Korea domestic + overseas wholesale'
JA13 = 'https://www.just-auto.com/news/south-korea-top-five-sold-8-61m-vehicles-in-2013/'
K15 = KN + 'kia-motors-posts-0.3--rise-in-2015-global-sales/s/e578391e-6783-4ce8-bd4a-d6c0103fcd1e'
K21 = KN + 'kia-announces-2021-global-sales-and-2022-targets/s/40a35bff-212b-47ee-9de6-322e881eb141'
K23 = KN + 'kia-announces-2023--fourth-quarter-business-results/s/6eb3080e-9367-41e0-9bc6-39577f239234'
for y, (v, basis, conf, src, url, sc, nt) in {
        2012: (2720735, 'shipments', 'media', 'Just Auto, January 2014, company figures', JA13, K_S, 'Kia IR prints 2,720 thousand ex-factory; retail 2,710,017'),
        2013: (2827321, 'shipments', 'media', 'Just Auto, January 2014, company figures', JA13, K_S, 'sum of the Kia IR workbooks = 2,827,305; retail 2,746,643'),
        2014: (3041685, 'shipments', 'press_release', 'Kia 2015 global sales release (shipment basis, prior year)', K15, K_S, ''),
        2015: (3050908, 'shipments', 'press_release', 'Kia 2015 global sales release (shipment basis)', K15, K_S, 'retail 2,916,118'),
        2016: (3018000, 'shipments', 'company_data', 'Kia 2016 and 2017 business results presentations (ex-factory sales, thousands)', KIR, K_S, 'thousands only; wholesale 2,980 thousand; the January 2017 release gives 3,007,976 on the retail basis'),
        2017: (2743000, 'wholesale', 'company_data', 'Kia 2017 business results presentation (wholesale, thousands)', KIR, K_W, 'thousands only. SERIES CHANGE: 2016 on the same basis = 2,980 thousand, so the 2017 fall is 8.0%, not 9.1%'),
        2018: (2812200, 'wholesale', 'press_release', 'Kia 2018 global sales release', KN + 'kia-motors-posts-2.4--increase-in-2018-global-sales/s/a45dcd25-eae4-43e6-8747-7eb89a1b2c43', K_W, 'reprinted as 2,812,293 a year later'),
        2019: (2770693, 'wholesale', 'media', 'Asia Business Daily, 2 January 2020, Kia disclosure', 'https://www.asiae.co.kr/en/article/2020010215483701951', K_W, 'fourth-quarter results print 2,772,076'),
        2020: (2606832, 'wholesale', 'press_release', 'Kia 2021 global sales release (prior year)', K21, K_W, ''),
        2021: (2777056, 'wholesale', 'press_release', 'Kia 2021 global sales release', K21, K_W, ''),
        2022: (2901797, 'wholesale', 'press_release', 'Kia 2023 fourth-quarter results (prior year)', K23, K_W, ''),
        2023: (3087384, 'wholesale', 'press_release', 'Kia 2023 fourth-quarter results', K23, K_W, 'the January 2024 sales release says 3,085,771'),
        2024: (3089457, 'wholesale', 'media', 'Just Auto / Kia release', 'https://just-auto.com/news/kia-vehicle-sales-in-2024', K_W, ''),
        2025: (3135873, 'wholesale', 'press_release', 'Kia 2025 annual results', 'https://worldwide.kia.com/en/newsroom/view/?id=161055', K_W, 'the January 2026 sales release says 3,135,803')}.items():
    add('Hyundai Motor Group', 'Kia', y, 'CY', v, basis, conf, src, url, scope=sc, notes=nt)
add('Hyundai Motor Group', 'Kia', 2026, '9M', 1630988 + 846764, 'wholesale', 'derived', 'Kia June 2026 release (first half 1,630,988) + third quarter 846,764', 'https://www.hyundaimotorgroup.com/en/news/kia-announces-june-2026-global-sales-results',
    scope='January-September 2026, ' + K_W, notes='press prints "about 2.48 million, +4.4%"; January-November 2026: 3,048,973 (+5.2%)')

# Honda: 2019 on = Honda's own calendar-year worldwide retail table; 2012-2018 = Honda Group unit sales, calendar year rebuilt from fiscal quarters
HX = 'https://global.honda/en/investors/financial_data/monthly.html'
_many('Honda Motor Co.', 'Honda (incl. Acura)', {2019: 5178434, 2020: 4460284, 2021: 4489874, 2022: 3778236, 2023: 3989812, 2024: 3809137, 2025: 3521850}, 'retail', 'company_data',
      'Honda monthly production, sales and exports workbook (November 2026), worldwide auto retail sales', HX, 'worldwide retail, Honda + Acura incl. China joint ventures')
add('Honda Motor Co.', 'Honda (incl. Acura)', 2026, '9M', 2491308, 'retail', 'company_data', 'Honda monthly production, sales and exports workbook (November 2026)', HX,
    scope='January-September 2026, worldwide retail, Honda + Acura incl. China joint ventures', notes='January-November 2026: 2,989,069 (-6.9% on the same months of 2025)')
H_FY = {2011: 3108, 2012: 4014, 2013: 4323, 2014: 4367, 2015: 4743, 2016: 5028, 2017: 5199}                                     # fiscal year (starts in April), Honda Group unit sales, thousands
H_9M = {2011: 2149, 2012: 2981, 2013: 3128, 2014: 3298, 2015: 3514, 2016: 3743, 2017: 3903, 2018: 3959}                          # April-December
for y in range(2012, 2019):
    apr_dec = 3160 if y == 2014 else H_9M[y]                                                                                     # 2014: first print, same definition as FY2013
    add('Honda Motor Co.', 'Honda (incl. Acura)', y, 'CY', (H_FY[y - 1] - H_9M[y - 1] + apr_dec) * 1000, 'derived', 'derived', 'Honda third-quarter results releases: fiscal year minus April-December, plus April-December of the next fiscal year', 'https://global.honda/en/investors/library/financialresult.html',
        scope='worldwide Honda Group automobile unit sales (factory side, incl. joint ventures)', notes='thousands; not the retail series used from 2019 (same method gives 5,173 thousand for 2019, retail 5,178)')

# Nissan: retail, calendar year
NR = 'https://global.nissannews.com/en/releases/'
NB, NS = 'Nissan (incl. Infiniti, Datsun)', 'worldwide retail, Nissan + Infiniti + Datsun, incl. China'
for y, (v, rel) in {2012: (4940133, '130128-01-e'), 2013: (5102979, '140129-01-e'), 2014: (5310064, '150128-01-e'), 2015: (5421804, '160127-01-e'), 2016: (5559902, '170130-01-e'),
                    2022: (3225632, 'nissan-production-sales-exports-dec-2023'), 2023: (3374374, 'nissan-production-sales-exports-dec-2024'), 2024: (3348692, 'nissan-production-sales-exports-dec-2025'),
                    2025: (3202137, 'nissan-production-sales-exports-dec-2025')}.items():
    add('Nissan Motor Corporation', NB, y, 'CY', v, 'retail', 'press_release', 'Nissan production, sales and exports release, calendar year', NR + rel, scope=NS)
N_FY = {2016: 5642383, 2017: 5790252, 2018: 5522548, 2019: 4791595, 2020: 4198807}
N_9M = {2016: 4119930, 2017: 4293825, 2018: 4157256, 2019: 3810915, 2020: 3048504, 2021: 2914711}
for y in range(2017, 2022):
    add('Nissan Motor Corporation', NB, y, 'CY', N_FY[y - 1] - N_9M[y - 1] + N_9M[y], 'derived', 'derived', 'Nissan_Sales monthly PDFs: fiscal year minus April-December, plus April-December of the next fiscal year', 'https://www.nissan-global.com/EN/IR/',
        scope=NS, notes='releases of these years print percentages only; the same method gives 3,225,552 for 2022, printed 3,225,632')
add('Nissan Motor Corporation', NB, 2026, '9M', 2393338 - 210803, 'retail', 'derived', 'Nissan October 2026 release: January-October 2,393,338 minus October 210,803', NR + 'nissan-production-sales-exports-oct-2026',
    scope='January-September 2026, ' + NS, notes='January-November 2026: 2,607,016 (-11.0%)')

# Suzuki: company workbook (calendar years from 2015). No calendar-year world total published for 2012-2014 -> fiscal years instead (April-March)
SZ = 'https://www.globalsuzuki.com/ir/library/data/excel/'
SB, SS = 'Suzuki (incl. Maruti Suzuki)', 'worldwide automobile sales, Suzuki + Maruti Suzuki'
add('Suzuki Motor Corporation', SB, 2015, 'CY', 2875670, 'sales', 'company_data', 'Suzuki production, sales and export workbook 2015-2024', SZ + 'data_15-24.xlsx', scope=SS)
_many('Suzuki Motor Corporation', SB, {2016: 2864108, 2017: 3161881, 2018: 3335351, 2019: 3006895, 2020: 2448011, 2021: 2763975, 2022: 2968240, 2023: 3073122, 2024: 3248844, 2025: 3295013}, 'sales', 'company_data',
      'Suzuki production, sales and export workbook 2016-2025', SZ + 'data_16-25.xlsx', SS)
add('Suzuki Motor Corporation', SB, 2026, '9M', 2726404, 'sales', 'company_data', 'Suzuki production, sales and export workbook 2026', SZ + 'data_latest.xlsx', scope='January-September 2026, ' + SS, notes='January-November 2026: 3,388,512 (+13.1%)')
for y, v, rel in [(2012, 2660364, '2013/0424'), (2013, 2710888, '2014/0423'), (2014, 2867191, '2015/0423')]:
    add('Suzuki Motor Corporation', SB, y, 'FY', v, 'sales', 'press_release', 'Suzuki fiscal-year production and sales release', f'https://www.globalsuzuki.com/globalnews/{rel}.html', scope=SS, notes='preliminary overseas part; fiscal year, no calendar-year world total published')

# Ford: company wholesales, thousands (Ford + Lincoln, incl. vehicles sold in China by unconsolidated affiliates). No worldwide split between Ford and Lincoln is published
FS = 'worldwide company wholesales, Ford + Lincoln, incl. China unconsolidated affiliates, medium and heavy trucks'
F20 = 'https://www.sec.gov/Archives/edgar/data/37996/000003799621000012/f-20201231.htm'
F22 = 'https://d18rn0p25nwr6d.cloudfront.net/CIK-0000037996/b57765e8-f164-43d9-a47b-d48a3e7c5c41.pdf'
F25 = 'https://s205.q4cdn.com/882619693/files/doc_financials/2025/q4/Ford-Q4-2025-Earnings-Press-Release.pdf'
for y, (v, conf, src, url) in {
        2012: (5668, 'filing', 'Ford 2014 Form 10-K', ''), 2013: (6330, 'filing', 'Ford 2014 Form 10-K', ''), 2014: (6323, 'filing', 'Ford 2014 Form 10-K', ''),
        2015: (6635, 'filing', 'Ford 2017 Form 10-K', ''), 2016: (6651, 'filing', 'Ford 2017 Form 10-K', ''), 2017: (6607, 'filing', 'Ford 2017 Form 10-K', ''),
        2018: (5982, 'filing', 'Ford 2020 Form 10-K', F20), 2019: (5386, 'filing', 'Ford 2020 Form 10-K', F20), 2020: (4187, 'filing', 'Ford 2020 Form 10-K', F20),
        2021: (3942, 'filing', 'Ford 2022 Form 10-K', F22), 2022: (4231, 'filing', 'Ford 2022 Form 10-K', F22),
        2023: (4413, 'media', 'MarkLines summary of the Ford 2023 results', 'https://www.marklines.com/en/news/303069'),
        2024: (4470, 'press_release', 'Ford Q4 2025 earnings release (prior year)', F25), 2025: (4395, 'press_release', 'Ford Q4 2025 earnings release', F25)}.items():
    add('Ford Motor Company', 'Ford (incl. Lincoln)', y, 'CY', v * 1000, 'wholesale', conf, src, url, scope=FS, notes='published in thousands')
add('Ford Motor Company', 'Ford (incl. Lincoln)', 2026, '9M', 3023000, 'wholesale', 'filing', 'Ford third-quarter 2026 earnings release (8-K)', 'https://www.sec.gov/Archives/edgar/data/37996/000003799626000190/exhibit99tooctober282026.htm',
    scope='January-September 2026, ' + FS, notes='-9%; = Ford Blue 1,880 + Model e 97 + Pro 1,046 in the 10-Q')

# Volkswagen January-September 2026
V9 = 'https://www.volkswagen-group.com/en/press-releases/volkswagen-group-delivers-6-million-vehicles-through-september-around-40-percent-of-the-order-book-in-europe-are-all-electric-models-20737'
for b, v, nt in [('Volkswagen Passenger Cars', 3014000, '-13.7% on 3,492,600'), ('Volkswagen Commercial Vehicles', 286100, '+2.8% on 278,200')]:
    add(G_V, b, 2026, '9M', v, 'deliveries', 'press_release', 'Volkswagen Group deliveries, first nine months of 2026', V9, scope='January-September 2026, worldwide deliveries', notes=nt + '; rounded to hundreds by the company')


# =====================================================================================================================
# CHEVROLET, BMW, MERCEDES-BENZ, TESLA, AUDI, RENAULT (+ DACIA), MAZDA, FIAT, PEUGEOT, SKODA worldwide 2012-2025 + January-September 2026 (added 2027-01-01, next 10 non-Chinese brands).
# Refresh each January: BMW / Mercedes / Renault / Tesla / Mazda / VW Group releases give the full year directly; Chevrolet needs the estimate below; Fiat and Peugeot only when Stellantis or the press prints a figure.
G_GM, G_B, G_MB, G_T, G_R, G_MZ = 'General Motors', 'BMW Group', 'Mercedes-Benz Group', 'Tesla', 'Renault Group', 'Mazda Motor'

# Chevrolet 2012-2019: exact brand totals in GM's "Global Sales" charts (stopped after 2019)
SEC = 'https://www.sec.gov/Archives/edgar/data/1467858/'
GMC_ = 'https://media.gm.com/content/dam/Media/gmcom/investor/'
CS = 'Chevrolet worldwide deliveries, incl. China joint venture'
for y, v, conf, src, url, nt in [
        (2012, 4964822, 'derived', 'GM 2013 global sales release (8-K exhibit)', SEC + '000146785814000032/a2013gmglobalsalespressrel.htm', '2013 total minus the published increase of 19,304'),
        (2013, 4984126, 'filing', 'GM 2013 global sales release (8-K exhibit)', SEC + '000146785814000032/a2013gmglobalsalespressrel.htm', ''),
        (2014, 4787340, 'filing', 'GM 2014 global sales release (8-K exhibit)', SEC + '000146785815000028/a2014globalsalespressrelea.htm', ''),
        (2015, 4422261, 'media', 'GM Authority reprint of the GM 2016 brand table', 'https://gmauthority.com/blog/2017/03/general-motors-2016-sales-performance-by-brand-and-region/', ''),
        (2016, 4157456, 'derived', 'GM Q4 2017 global sales chart', GMC_ + '2018/feb/GM-Global-Q4-and-CYTD-2017-Sales-Chart.pdf', 'restated: 2017 total plus the published decrease of 16,871; first print 4,177,484'),
        (2017, 4138296, 'derived', 'GM Q4 2018 global sales chart', GMC_ + '2019/feb/GM-Global-Q4-2018-Sales-Chart.pdf', 'restated: 2018 total plus the published decrease of 57,598; first print 4,140,585'),
        (2018, 4081441, 'derived', 'GM Q4 2019 global sales chart', 'https://investor.gm.com/static-files/6eccfabf-49f6-4c38-928b-052dcf5ce314', 'restated: 2019 total plus the published decrease of 202,410; first print 4,080,698'),
        (2019, 3879031, 'company_data', 'GM Q4 2019 global sales chart', 'https://investor.gm.com/static-files/6eccfabf-49f6-4c38-928b-052dcf5ce314', 'last year GM published a worldwide Chevrolet total')]:
    add(G_GM, 'Chevrolet', y, 'CY', v, 'retail', conf, src, url, scope=CS, notes=nt)

# Chevrolet 2020 onwards: ESTIMATE from the regional tables of GM's earnings releases (thousands).
#   US Chevrolet + Chevrolet in Asia/Pacific, Middle East and Africa + South America (sold almost only as Chevrolet) + 73.75% of "Canada, Mexico and other" (the share that closes GM's exact totals: 73.7% in 2018, 73.75% in 2019).
#   From 2023 GM no longer prints Chevrolet for Asia/Pacific etc.: China Chevrolet + 88.8% of "other Asia/Pacific, Middle East and Africa" (the 2022 ratio: (647 - 198) / 505).
CNA, CAP = 0.7375, 0.888
def _chev(us, other_na, south_am, apmea=None, china=0, other_ap=0):
    return int(round(us + CNA * other_na + south_am + (apmea if apmea is not None else china + CAP * other_ap))) * 1000
C1 = 'ESTIMATE, about +/-1%%: US Chevrolet %s + Asia/Pacific, Middle East, Africa Chevrolet %s + South America %s + 73.75%% of Canada/Mexico/other %s (thousands)'
C2 = 'ESTIMATE, about +/-2%%: US Chevrolet %s + 73.75%% of Canada/Mexico/other %s + South America %s + China Chevrolet %s + 88.8%% of other Asia/Pacific, Middle East, Africa %s (thousands)'
for y, us, ap, sa, na, acc, vc in [(2020, 1739, 764, 470, 377, '000146785821000035/', 3186947), (2021, 1437, 610, 394, 355, '000146785822000032/', 2522136), (2022, 1518, 647, 452, 406, '000146785823000027/', 2586853)]:
    add(G_GM, 'Chevrolet', y, 'CY', _chev(us, na, sa, apmea=ap), 'retail', 'derived', 'GM fourth-quarter earnings release (8-K), vehicle sales by region and brand', SEC + acc, scope=CS,
        notes=C1 % (us, ap, sa, na) + f'; third-party compilation auto.vercity.ru shows {vc:,}')
for y, pt, us, na, sa, cn, oa, acc, nt in [
        (2023, 'CY', 1716, 460, 456, 169, 576, '000146785824000029/', '; third-party compilation auto.vercity.ru shows 2,798,483'), (2024, 'CY', 1746, 510, 424, 53, 520, '000146785825000030/', '; third-party compilation auto.vercity.ru shows 2,670,472'),
        (2025, 'CY', 1829, 507, 403, 9, 538, '000146785826000011/', ''), (2026, '9M', 1305, 376, 328, 2, 329, '000146785826000056/', '')]:
    add(G_GM, 'Chevrolet', y, pt, _chev(us, na, sa, china=cn, other_ap=oa), 'retail', 'derived', 'GM earnings release (8-K), market table by region; US and China Chevrolet added', SEC + acc,
        scope=('January-September 2026, ' if pt == '9M' else '') + CS, notes=C2 % (us, na, sa, cn, oa) + nt)

# BMW brand only (without MINI and Rolls-Royce)
BP = 'https://www.press.bmwgroup.com/global/article/detail/'
BC = 'https://www.best-selling-cars.com/brands/'
for y, v, conf, src, url, nt in [
        (2012, 1540085, 'press_release', 'BMW Group 2012 sales release', BP + 'T0135988EN', ''), (2013, 1655138, 'press_release', 'BMW Group 2014 sales release (prior year)', BP + 'T0199942EN', ''),
        (2014, 1811719, 'press_release', 'BMW Group 2014 sales release', BP + 'T0199942EN', ''), (2015, 1905234, 'press_release', 'BMW Group 2015 sales release', BP + 'T0249765EN', ''),
        (2016, 2003359, 'press_release', 'BMW Group 2016 sales release', BP + 'T0267084EN', ''), (2017, 2088283, 'press_release', 'BMW Group 2017 annual results release', BP + 'T0279041EN', ''),
        (2018, 2125026, 'press_release', 'BMW Group 2018 sales release', BP + 'T0289883EN', ''),
        (2019, 2168516, 'media', 'BMW Group 2019 sales release, reprinted by best-selling-cars.com', BC + '2019-full-year-global-bmw-and-mini-sales-worldwide/', 'as first published; the group total was later restated from 2,520,307 to 2,537,504'),
        (2020, 2028659, 'media', 'BMW Group 2020 sales release, reprinted by best-selling-cars.com', BC + '2020-full-year-global-bmw-mini-and-rolls-royce-sales-worldwide/', 'published as -7.2% against the restated 2019'),
        (2021, 2213795, 'press_release', 'BMW Group 2021 sales release', BP + 'T0364013EN', ''),
        (2022, 2100692, 'media', 'BMW Group 2022 sales release, reprinted by best-selling-cars.com', BC + '2022-full-year-global-bmw-and-mini-brand-worldwide-sales-by-country/', ''),
        (2023, 2253835, 'press_release', 'BMW Group 2023 sales release', BP + 'T0438999EN', ''),
        (2024, 2200177, 'media', 'BMW Group 2024 sales release, reprinted by best-selling-cars.com', BC + '2024-full-year-global-bmw-and-mini-worldwide-car-sales/', ''),
        (2025, 2169761, 'press_release', 'BMW Group 2025 sales release', BP + 'T0454859EN', '')]:
    add(G_B, 'BMW', y, 'CY', v, 'deliveries', conf, src, url, scope='BMW brand worldwide deliveries, without MINI and Rolls-Royce', notes=nt)
add(G_B, 'BMW', 2026, '9M', 1483960, 'deliveries', 'press_release', 'BMW Group third-quarter 2026 sales release', BP + 'T0461724EN', scope='January-September 2026, BMW brand worldwide deliveries', notes='-6.4%')

# Mercedes-Benz passenger cars (without vans and smart)
MI = 'https://media.mercedes-benz.it/'
MG = 'https://group.mercedes-benz.com/company/news/'
for y, v, conf, src, url, nt in [
        (2012, 1320097, 'press_release', 'Daimler 2012 sales release, reprinted by Automotive World', 'https://www.automotiveworld.com/?p=162049', ''),
        (2013, 1461680, 'press_release', 'Daimler 2013 sales release', MI + 'download/318843/2416971-20140109-mbc-salesreales-2013-eng.docx', ''),
        (2014, 1650010, 'media', 'Daimler 2014 sales release, reprinted by Autocar Professional', 'https://www.autocarpro.in/news-international/mercedes-benz-posts-sales-history-7320', ''),
        (2015, 1871511, 'media', 'Daimler 2015 sales release, reprinted by Autocar Professional', 'https://www.autocarpro.in/news-international/mercedes-benz-posts-record-global-sales-2015-10091', ''),
        (2016, 2083888, 'media', 'Daimler 2016 sales release, reprinted by Autocar Professional', 'https://www.autocarpro.in/news-international/mercedes-benz-sells-vehicles-2016-113-yoy-23194', ''),
        (2017, 2289344, 'press_release', 'Daimler 2017 sales release', MI + 'mercedes-benz-in-2017-number-1-in-the-premium-segment/', ''),
        (2018, 2310185, 'press_release', 'Daimler 2018 sales release', MI + 'mercedes-benz-posts-eighth-consecutive-record-year-and-maintains-number-1-position-in-the-premium-segment/', ''),
        (2019, 2339562, 'press_release', 'Daimler 2019 sales release, table reprinted by best-selling-cars.com', BC + '2019-full-year-global-mercedes-benz-sales-worldwide/', ''),
        (2020, 2164187, 'press_release', 'Daimler 2020 sales release', 'https://media.mercedes-benz.be/mercedes-2021/', ''),
        (2021, 2054962, 'press_release', 'Mercedes-Benz 2021 sales release', MG + 'sales-2021.html', ''),
        (2022, 2043900, 'press_release', 'Mercedes-Benz 2022 sales release', MG + 'sales-2022.html', 'rounded by the company; the 2023 table shows 2,040,700 for 2022'),
        (2023, 2043800, 'press_release', 'Mercedes-Benz 2023 sales release', MG + 'sales-2023.html', 'rounded by the company'),
        (2024, 1983400, 'press_release', 'Mercedes-Benz Group sales release 10 Jan 2025', MI + 'download/24df53d9-8466-4835-930f-12f02d6ed572/20250110-mbgroup-pressinformation-sales-2024.docx', 'rounded by the company'),
        (2025, 1800800, 'press_release', 'Mercedes-Benz Group sales release 12 Jan 2026', MI + 'download/e40ca32d-2bd0-45d5-b8dd-5ee11a0eda77/20260112_mbgroup_pressinformation_sales_2025.pdf', 'rounded by the company')]:
    add(G_MB, 'Mercedes-Benz', y, 'CY', v, 'retail', conf, src, url, scope='Mercedes-Benz passenger cars worldwide, without vans and smart', notes=nt)
add(G_MB, 'Mercedes-Benz', 2026, '9M', 1244400, 'retail', 'media', 'Mercedes-Benz third-quarter 2026 sales release, reported by Just Auto', 'https://www.just-auto.com/news/mercedes-benz-car-deliveries-drop-8-percent/',
    scope='January-September 2026, Mercedes-Benz passenger cars worldwide, without vans', notes='-7%')

# Tesla worldwide deliveries. 10-K figures where the 10-K prints an exact count (slightly above the January release)
TS = 'https://www.sec.gov/Archives/edgar/data/1318605/'
for y, v, conf, src, url, nt in [
        (2012, 2650, 'filing', 'Tesla 2012 Form 10-K', TS + '000119312513096241/', 'Model S, "approximately 2,650"; the few last Roadsters are not in it'),
        (2013, 22477, 'filing', 'Tesla 2013 Form 10-K', TS + '000119312514069681/', ''),
        (2014, 31655, 'media', 'Tesla yearly deliveries, reprinted by Tech Times', 'https://www.techtimes.com/articles/269978/20220102/tesla-deliverables-from-2011-to-2021-from-zero-to-936-172.htm', 'the 2014 Form 10-K gives 56,768 cumulative to the end of 2014, which fits within 14 cars'),
        (2015, 50580, 'media', 'Tesla yearly deliveries, reprinted by Tech Times', 'https://www.techtimes.com/articles/269978/20220102/tesla-deliverables-from-2011-to-2021-from-zero-to-936-172.htm', 'the 2016 Form 10-K says approximately 50,700'),
        (2016, 76230, 'press_release', 'Tesla Q4 2016 production and deliveries release', 'https://ir.tesla.com/news-releases/news-release-details/tesla-q4-2016-production-and-deliveries', 'approximate in the release'),
        (2017, 103184, 'filing', 'Tesla 2017 Form 10-K', TS + '000156459018002956/tsla-10k_20171231.htm', '101,420 Model S and X + 1,764 Model 3'),
        (2018, 245506, 'filing', 'Tesla 2018 Form 10-K', TS + '000156459019003165/tsla-10k_20181231.htm', 'January release: 245,240'),
        (2019, 367656, 'filing', 'Tesla 2019 Form 10-K', TS + '000156459020004475/tsla-10k_20191231.htm', 'January release: about 367,500'),
        (2020, 499647, 'filing', 'Tesla 2020 Form 10-K', TS + '000156459021004599/', 'January release: 499,550'),
        (2021, 936172, 'press_release', 'Tesla Q4 2021 production and deliveries release', 'https://ir.tesla.com/press-release/tesla-q4-2021-vehicle-production-deliveries', ''),
        (2022, 1313851, 'press_release', 'Tesla Q4 2022 production and deliveries release', '', ''),
        (2023, 1808581, 'press_release', 'Tesla Q4 2023 production and deliveries release', '', ''), (2024, 1789226, 'press_release', 'Tesla Q4 2024 production and deliveries release', '', ''),
        (2025, 1636129, 'press_release', 'Tesla Q4 2025 production and deliveries release', '', '')]:
    add(G_T, 'Tesla', y, 'CY', v, 'deliveries', conf, src, url, scope='Tesla worldwide deliveries', notes=nt)
add(G_T, 'Tesla', 2026, '9M', 1324681, 'deliveries', 'media', 'Tesla quarterly delivery releases, summed by Electrek', 'https://electrek.co/2026/10/02/tesla-q3-2026-deliveries-486532/', scope='January-September 2026, Tesla worldwide deliveries',
    notes='358,023 + 480,126 + 486,532; +8.8%')

# Audi, SKODA January-September 2026 (full years already above)
add(G_V, 'Audi', 2026, '9M', 1042150, 'deliveries', 'press_release', 'Audi first nine months of 2026', 'https://www.audi.com/en/media-releases/challenging-first-nine-months-audi-is-strengthening-its-measures-to-increase-competitiveness-18427',
    scope='January-September 2026, Audi brand worldwide deliveries', notes='-11.4%')
add(G_V, 'ŠKODA', 2026, '9M', 812400, 'deliveries', 'press_release', 'Skoda Auto first nine months of 2026', 'https://www.skoda-storyboard.com/en/press-releases/skoda-auto-in-the-first-nine-months-of-2026-strong-results-and-second-best-selling-brand-in-europe/',
    scope='January-September 2026, worldwide deliveries', notes='+6.1%; rounded to hundreds by the company')

# Renault and Dacia brands, cars + vans. Each year = the figure reprinted as prior year in the next release when there is one
RM, RA = 'https://media.renaultgroup.com/?p=', 'https://echanges.dila.gouv.fr/OPENDATA/AMF/MKW/'
RX = 'https://www.newswire.ca/news-releases/groupe-renault-announces-third-consecutive-year-of-sales-growth-565612631.html'
for y, rn, da, src, url, nt in [
        (2012, 2124773, 359822, 'Renault world sales results 2012', RM + '76771', ''), (2013, 2131494, 429540, 'Renault world sales results 2013', RM + '85681', ''),
        (2014, 2119025, 511379, 'Renault world sales results 2015 (prior year)', RX, ''), (2015, 2177959, 550939, 'Renault world sales results 2016 (prior year)', RM + '75619', 'restated; first print Renault 2,170,644, Dacia 550,920'),
        (2016, 2487309, 584219, 'Renault world sales results 2016', RM + '75619', ''), (2017, 2670982, 655235, 'Renault world sales results 2017', RM + '74803', ''),
        (2018, 2532602, 700621, 'Renault world sales results 2019 (prior year)', RM + '70810', ''),
        (2019, 2354291, 735307, 'Renault worldwide sales results 2020 (prior year)', RA + '2021/01/FCMKW110284_20210112.pdf', 'restated; first print Renault 2,357,093, Dacia 736,570'),
        (2020, 1788545, 520706, 'Renault worldwide sales results 2021 (prior year)', RA + '2022/01/FCMKW119282_20220117.pdf', 'restated; first print Renault 1,787,121, Dacia 520,765'),
        (2021, 1693609, 537095, 'Renault worldwide sales results 2021', RA + '2022/01/FCMKW119282_20220117.pdf', ''),
        (2022, 1415263, 574073, 'Renault Group sales results 2023 (prior year)', RA + '2024/01/FCMKW119095_20240117.pdf', 'after the sale of the Russian business in 2022; not checked whether earlier Renault Russia sales are like for like'),
        (2023, 1548748, 658321, 'Renault Group sales results 2023', RA + '2024/01/FCMKW119095_20240117.pdf', ''),
        (2024, 1577351, 676340, 'Renault Group sales results 2024', 'https://assets.renaultgroup.com/uploads/2025/01/20250116_Press-Release_Renault-Group_2024-Sales-Results.pdf', ''),
        (2025, 1628030, 697408, 'Renault Group commercial results 2025', 'https://assets.renaultgroup.com/uploads/2026/01/20260120-Renault-Group-Commercial-Results-2025.pdf', '')]:
    for b, v in (('Renault', rn), ('Dacia', da)):
        add(G_R, b, y, 'CY', v, 'sales', 'press_release', src, url, scope=b + ' brand worldwide, cars + light commercial vehicles; without Renault Korea / Samsung, Alpine, Lada', notes=nt)
for b, v, nt in (('Renault', 1178946, '+1.1%'), ('Dacia', 471007, '-9.7%')):
    add(G_R, b, 2026, '9M', v, 'sales', 'media', 'Renault Group third-quarter 2026 release, table reprinted by Automobile Propre',
        'https://www.automobile-propre.com/articles/ventes-de-voitures-renault-resiste-grace-a-lelectrique-dacia-en-difficulte-a-cause-de-lelectrique/', scope='January-September 2026, ' + b + ' brand worldwide, cars + light commercial vehicles', notes=nt)

# Mazda (same figures as manufacturer_fin_report_sales)
ML, MN = 'https://www.mazda.com/content/dam/mazda/corporate/mazda-com/en/pdf/investors/library/result/', 'https://newsroom.mazda.com/en/publicity/release/'
for y, v, p in [(2012, 1249000, '2013/pre130206_e'), (2013, 1295000, '2014/pre140205_e'), (2014, 1381000, '2015/pre150204_e'), (2015, 1539000, '2016/pre160204_e'), (2016, 1551000, '2017/pre170202_e'), (2017, 1583000, '2018/pre180207_e'), (2018, 1615000, '2019/pre190206_e')]:
    add(G_MZ, 'Mazda', y, 'CY', v, 'retail', 'derived', 'Mazda results presentations (fiscal year and nine months)', ML + p + '.pdf', scope='Mazda worldwide retail sales', notes='calendar year rebuilt from fiscal-year and nine-month figures, in thousands')
for y, v, p in [(2019, 1497823, '2020/202001/200130b'), (2020, 1243005, '2021/202101/210128b'), (2021, 1287548, '2022/202201/220128a'), (2022, 1116107, '2023/202301/230130a'), (2023, 1244613, '2024/202401/240130a'), (2024, 1277578, '2025/202501/250130a'), (2025, 1256215, '2026/202601/260129b')]:
    add(G_MZ, 'Mazda', y, 'CY', v, 'retail', 'press_release', 'Mazda production and sales release, December', MN + p + '.html', scope='Mazda worldwide retail sales')
add(G_MZ, 'Mazda', 2026, '9M', 919198, 'retail', 'press_release', 'Mazda production and sales release, September 2026', MN + '2026/202610/261029a.html', scope='January-September 2026, Mazda worldwide retail sales')

# Fiat: years missing above. 2025 full year and 2026 have no published worldwide figure
for y, v in {2012: 1847996, 2013: 1811628, 2014: 1774334}.items():
    add(G_S, 'Fiat', y, 'CY', v, 'sales', 'media', 'VERcity brand sales statistics (auto.vercity.ru)', VC % 'fiat', scope='VERcity worldwide compilation, Jan-Dec', notes=VC_NOTE + '. The Fiat plan of 2014 spoke of about 1.5 million for 2013 (narrower scope), so treat 2012-2014 as an order of magnitude')
add(G_S, 'Fiat', 2020, 'CY', 1150000, 'sales', 'media', 'Fiat Group World (Felipe Munoz), February 2021', 'https://fiatgroupworld.com/2021/02/14/stellantis-sold-6-2-million-vehicles-in-2020-dropping-two-positions-in-the-top-10-global-ranking/',
    scope='Fiat worldwide, incl. Abarth and Fiat Professional', notes='"1.15 million", -15%; rounded. The same author gives 1.33 million for 2019 (VERcity 1,321,469)')
# Peugeot: 2025 from the brand's chief executive; nothing worldwide published for 2026 yet
add(G_S, 'Peugeot', 2025, 'CY', 1080000, 'registrations', 'media', "L'argus, January 2026: figure given by Alain Favey, Peugeot CEO", 'https://www.largus.fr/pros/actualite-automobile/ventes-mondiales-des-constructeurs-en-2025-toyota-confirme-byd-roi-de-l-electrique-tesla-dechante-30045413.html',
    scope='Peugeot worldwide', notes='"1.08 million", -1.5% on 1.097 million; rounded')


# ==== BUICK, GMC, OPEL (GM years), SEAT, VOLVO, SUBARU, MITSUBISHI, MAHINDRA, CITROEN, JEEP, RAM (2027-01-01) ====
SUMC = 'sum of the country sales held in our own database (assets/manufacturer-yearly / -monthly-data.js); countries we do not hold are missing'
GA16 = 'https://gmauthority.com/blog/2017/03/general-motors-2016-sales-performance-by-brand-and-region/'
GC18, GC17 = GMC_ + '2019/feb/GM-Global-Q4-2018-Sales-Chart.pdf', GMC_ + '2018/feb/GM-Global-Q4-and-CYTD-2017-Sales-Chart.pdf'
GM14, GM13 = SEC + '000146785815000028/a2014globalsalespressrelea.htm', SEC + '000146785814000032/a2013gmglobalsalespressrel.htm'
GC19 = 'https://investor.gm.com/static-files/6eccfabf-49f6-4c38-928b-052dcf5ce314'
# GM charts
for b, rows in {
    'Buick': [(2012, 895133, 'derived', 'GM 2013 global sales release', GM13, '2013 total minus the published increase of 137,198'), (2013, 1032331, 'press_release', 'GM global sales release', GM13, ''), (2014, 1170089, 'press_release', 'GM global sales release', GM14, ''),
              (2015, 1231981, 'press_release', 'GM 2016 global sales table, reprinted by GM Authority', GA16, ''), (2016, 1432679, 'press_release', 'GM 2016 global sales table, reprinted by GM Authority', GA16, 'restated later to 1,435,411'),
              (2017, 1424281, 'press_release', 'GM Q4 2017 global sales chart', GC17, ''), (2018, 1248528, 'press_release', 'GM Q4 2018 global sales chart', GC18, ''), (2019, 1076695, 'press_release', 'GM Q4 2019 global sales chart', GC19, '-13.8%')],
    'GMC': [(2015, 679672, 'press_release', 'GM 2016 global sales table, reprinted by GM Authority', GA16, ''), (2016, 661154, 'press_release', 'GM 2016 global sales table, reprinted by GM Authority', GA16, ''),
            (2017, 687030, 'derived', 'GM Q4 2018 global sales chart', GC18, '2018 total plus the published decrease of 15,938; first print 687,025'), (2018, 671092, 'press_release', 'GM Q4 2018 global sales chart', GC18, ''), (2019, 671988, 'press_release', 'GM Q4 2019 global sales chart', GC19, '+0.1%')],
    'Opel/Vauxhall': [(2012, 1068040, 'derived', 'GM 2013 global sales release', GM13, '2013 total minus the published change (-4,061)'), (2013, 1063979, 'press_release', 'GM global sales release', GM13, ''), (2014, 1095409, 'press_release', 'GM global sales release', GM14, ''),
                      (2015, 1134949, 'press_release', 'GM 2016 global sales table, reprinted by GM Authority', GA16, ''), (2016, 1180645, 'press_release', 'GM 2016 global sales table, reprinted by GM Authority', GA16, ''),
                      (2017, 693383, 'press_release', 'GM Q4 2017 global sales chart', GC17, 'January-July only, until the sale to PSA. Add the PSA row (403,933, August-December) for the full year: 1,097,316')]}.items():
    for y, v, conf, src, url, nt in rows:
        add(G_GM, b, y, 'CY', v, 'retail', conf, src, url, scope=b + ' worldwide, GM and joint ventures' + ('; January-July' if b != 'Buick' and b != 'GMC' and y == 2017 else ''), notes=nt)
# Buick 2020-2022: GM brand table in thousands (US, Asia/Pacific and other), Canada + Mexico from our country data
for y, us, ap, camx, acc in [(2020, 163, 885, 17603, '000146785821000035/'), (2021, 180, 816, 17200, '000146785822000032/'), (2022, 104, 644, 12835, '000146785823000027/')]:
    add(G_GM, 'Buick', y, 'CY', round((us + ap) * 1000 + camx, -3), 'retail', 'derived', 'GM fourth-quarter earnings release (8-K), vehicle sales by region and brand', SEC + acc, scope='Buick worldwide',
        notes='US %dk + Asia/Pacific, Middle East, Africa %dk from GM; Canada and Mexico %s from our country data. Same method gives 2019 within 0.1%% of the published total' % (us, ap, format(camx, ',')))
add(G_GM, 'Buick', 2023, 'CY', 703000, 'retail', 'derived', 'GM China 2023 full-year sales table + North America', 'https://investor.gm.com/static-files/1b9f7ea3-87d8-4289-8a1f-a64636908a3a', scope='China, US, Canada, Mexico',
    notes='China 517.6k (GM) + US 167,030 + Canada 15,958 + Mexico 2,193; China is domestic retail')
add(G_GM, 'Buick', 2024, 'CY', 570000, 'retail', 'derived', 'Sohu Auto (Buick in 2025) + North America', 'https://www.sohu.com/a/972043389_122061', scope='China, US, Canada, Mexico',
    notes='approximate: China about 359.9k is a press sum of monthly figures, GM gave no brand total; + US 183,421 + Canada 22,938 + Mexico 3,286. VERcity has 532,607')
add(G_GM, 'Buick', 2025, 'CY', 667160, 'retail', 'derived', 'SAIC-GM 2025 sales (Buick 436,729), reported by Sohu Auto + North America', 'https://www.sohu.com/a/971572161_120892863', scope='China, US, Canada, Mexico',
    notes='China 436,729 + US 198,155 + Canada 28,526 + Mexico 3,750; the China figure may include some exports')
add(G_GM, 'Buick', 2026, '9M', 395181, 'registrations', 'derived', 'Our country data, January-September 2026', '', scope=SUMC, notes='China 236,897, US 135,811, Canada 20,294, Mexico 2,167. In 2025 our China figure was 4% below the SAIC-GM one, so this is slightly low')
# GMC
for y, v in {2012: 498378, 2013: 555396, 2014: 607781, 2020: 609896, 2021: 574007, 2022: 617326, 2023: 674458, 2024: 736545}.items():
    add(G_GM, 'GMC', y, 'CY', v, 'sales', 'media', 'VERcity brand sales statistics (auto.vercity.ru)', VC % 'gmc', scope='VERcity worldwide compilation, Jan-Dec', notes='third-party compilation; within 1% of the GM totals in 2015-2019')
add(G_GM, 'GMC', 2025, 'CY', 762948, 'retail', 'derived', 'Our country data, 2025', '', scope=SUMC, notes='US 652,394, Canada 100,303, Mexico 9,418; Middle East missing (about 2% of the brand)')
add(G_GM, 'GMC', 2026, '9M', 550634, 'retail', 'derived', 'Our country data, January-September 2026', '', scope=SUMC, notes='US 472,259, Canada 71,425, Mexico 5,963; Middle East missing (about 2% of the brand)')

add(G_V, SEAT, 2026, '9M', 433400, 'deliveries', 'press_release', 'Volkswagen Group deliveries January-September 2026', V9, scope='SEAT + CUPRA worldwide', notes='-1.4%. Press reports split it into SEAT 182,800 and CUPRA 250,600')

# Volvo Cars
G_VO, VM = 'Zhejiang Geely Holding Group', 'https://www.volvocars.com/'
for y, v, src, url in [(2012, 421951, 'Volvo Cars 2012 retail sales', VM + 'intl/media/press-releases/D5DC93F2B5148C3A/'), (2013, 427840, 'Volvo Cars 2014 sales release (prior year)', VM + 'intl/media/press-releases/FF2A5C4FC695F4FA/'),
        (2014, 465866, 'Volvo Cars reports record sales in 2014', VM + 'intl/media/press-releases/FF2A5C4FC695F4FA/'), (2015, 503127, 'Volvo Cars reports record sales of 503,127 in 2015', VM + 'uk/media/press-releases/B6C5D670A09C7043/'),
        (2016, 534332, "Volvo Cars' 2016 sales hit new record", VM + 'uk/media/press-releases/F51E1D445BB86A0D/'), (2017, 571577, 'Volvo Cars 2017 sales', VM + 'intl/media/press-releases/472B115203F0A9AA/'),
        (2018, 642253, 'Volvo Cars 2018 sales', VM + 'intl/media/press-releases/9591B17EB9ADE369/'), (2019, 705452, 'Volvo Cars 2020 sales (prior year)', VM + 'intl/media/press-releases/A73B9E16D541137E/'),
        (2020, 661713, 'Volvo Cars 2020 sales', VM + 'intl/media/press-releases/A73B9E16D541137E/'), (2021, 698693, 'Volvo Cars 2021 sales', VM + 'intl/media/press-releases/263BBF9FDF445280/'),
        (2022, 615121, 'Volvo Cars reports Full Year 2022 sales', 'https://news.cision.com/volvo-car-uk/r/volvo-cars-reports-full-year-2022-sales--share-of-fully-electric-cars-at-10-9-,c4194417'),
        (2023, 708716, 'Volvo Cars reports new global sales record in 2023', 'https://www.media.volvocars.com/global/en-gb/media/pressreleases/322434/volvo-cars-reports-new-global-sales-record-in-2023'),
        (2024, 763389, 'Volvo Cars sales volumes', VM + 'intl/media/corporate/sales-volumes/'), (2025, 710042, 'Volvo Cars sales volumes', VM + 'intl/media/corporate/sales-volumes/')]:
    add(G_VO, 'Volvo', y, 'CY', v, 'retail', 'press_release', src, url, scope='Volvo Cars worldwide (cars only, not Volvo Trucks)')
add(G_VO, 'Volvo', 2026, '9M', 466426, 'retail', 'derived', 'Volvo Cars quarterly sales releases, Q1 + Q2 + Q3 2026', 'https://www.inderes.dk/en/releases/volvo-car-ab-publ-volvo-cars-reports-q3-2026-sales', scope='Volvo Cars worldwide',
    notes='Q1 153,316 + Q2 171,501 + Q3 141,609 (Q3 as corrected by Volvo for July and August)')

# Subaru (same figures as manufacturer_fin_report_sales)
G_SU, SR = 'Subaru Corporation', 'https://www.subaru.co.jp/en/ir/library/pdf/fr/%d/%d_3qf_all_e.pdf'
for y, v in {2012: 735, 2013: 790, 2014: 896, 2015: 959, 2016: 1032, 2017: 1081, 2018: 1033, 2019: 1004, 2020: 894, 2021: 777, 2022: 821, 2023: 953, 2024: 947, 2025: 905}.items():
    add(G_SU, 'Subaru', y, 'CY', v * 1000, 'wholesale', 'derived', 'Subaru results summaries (fiscal year and nine months)', SR % (y + 1, y + 1), scope='Subaru consolidated unit sales worldwide (to dealers)', notes='calendar year rebuilt from fiscal-year and nine-month figures, in thousands')
add(G_SU, 'Subaru', 2026, '9M', 664000, 'wholesale', 'derived', 'Subaru results FYE March 2026 and first half FYE March 2027', 'https://6ix.com/news/fye2027-first-half-consolidated-financial-results-under-ifrs', scope='Subaru consolidated unit sales worldwide (to dealers)',
    notes='January-March 220k (fiscal year 896k minus April-December 676k) + April-September 444k')

# Mitsubishi: fiscal years as published, calendar years from the company or rebuilt
G_MI, MI = 'Mitsubishi Motors', 'https://www.mitsubishi-motors.com/'
MIC, MIS = MI + 'content/dam/com/ir_en/pdf/', 'Mitsubishi Motors worldwide retail sales'
for y, v, src, url in [(2012, 987366, 'Facts and Figures 2017', MIC + 'fact/2017/fact_2017.pdf'), (2013, 1047010, 'Facts and Figures 2018', MIC + 'fact/2018/fact_2018.pdf'), (2014, 1089840, 'Facts and Figures 2018', MIC + 'fact/2018/fact_2018.pdf'),
        (2015, 1048328, 'Facts and Figures 2018', MIC + 'fact/2018/fact_2018.pdf'), (2016, 926390, 'Facts and Figures 2018', MIC + 'fact/2018/fact_2018.pdf'), (2017, 1101194, 'Facts and Figures 2018', MIC + 'fact/2018/fact_2018.pdf'),
        (2018, 1244000, 'FY2018 results', 'https://media.mitsubishicars.com/en-US/releases/mitsubishi-motors-reports-full-year-financial-results-for-fy2018-and-issues-fy2019-guidance'),
        (2019, 1127000, 'Integrated Report 2024', MI + 'en/investors/library/pdf/annual_15.pdf'), (2020, 801000, 'Integrated Report 2024', MI + 'en/investors/library/pdf/annual_15.pdf'), (2021, 937000, 'Integrated Report 2024', MI + 'en/investors/library/pdf/annual_15.pdf'),
        (2022, 834000, 'Integrated Report 2024', MI + 'en/investors/library/pdf/annual_15.pdf'), (2023, 815000, 'Integrated Report 2024', MI + 'en/investors/library/pdf/annual_15.pdf'),
        (2024, 842000, 'FY2025 results presentation', MI + 'en/investors/library/pdf/financial/2026/260508_FY25Q4_4e.pdf'), (2025, 797000, 'FY2025 results presentation', MI + 'en/investors/library/pdf/financial/2026/260508_FY25Q4_4e.pdf')]:
    add(G_MI, 'Mitsubishi', y, 'FY', v, 'retail', 'company_data', 'Mitsubishi Motors ' + src, url, scope=MIS, notes='fiscal year April-March; %d = April %d to March %d' % (y, y, y + 1))
for y, v, conf, src, url, nt in [
        (2016, 934013, 'press_release', 'Renault-Nissan Alliance 2016 sales release', 'https://global.nissannews.com/en/releases/renault-nissan-alliance-delivers-significant-growth-in-2016-extends-electric-vehicle-sales-record', '-13%'),
        (2017, 1030454, 'press_release', 'Renault-Nissan-Mitsubishi 2017 sales release', 'https://global.nissannews.com/en/releases/180130-02-e', '+10%'),
        (2018, 1218897, 'press_release', 'Mitsubishi Motors 2018 sales release', MI + 'jp/newsroom/newsrelease/2019/20190130_3.html', '+18%'),
        (2019, 1225283, 'media', 'Nikkan Jidosha Shimbun, from the Mitsubishi release of 30 January 2020', 'https://www.netdenjd.com/articles/-/227301', '+0.5%')]:
    add(G_MI, 'Mitsubishi', y, 'CY', v, 'retail', conf, src, url, scope=MIS, notes=nt)
JS = MI + 'content/dam/com/ir_jp/pdf/financial/'
for y, q4, n, url in [(2013, 263, 776, MIC + 'fact/2018/fact_2018.pdf'), (2014, 271, 806, MIC + 'fact/2018/fact_2018.pdf'),
        (2015, 284, 787, 'https://www.automotiveworld.com/news-releases/mitsubishi-motors-corporation-announces-fiscal-2015-third-quarter-operating-results-revises-full-year-forecasts/'),
        (2020, 251, 569, JS + '2021/210202-4h.pdf'), (2021, 232, 687, JS + '2022/220131-4p.pdf'), (2022, 250, 630, 'https://6ix.com/event/mitsubishi-motors-corp-mmtof-q3-2022-earnings-call'),
        (2023, 204, 585, MI + 'en/investors/library/pdf/financial/2024/250203_FY24Q3_4e.pdf'), (2024, 230, 624, MI + 'en/investors/library/pdf/financial/2024/250203_FY24Q3_4e.pdf'),
        (2025, 218, 589, MI + 'en/investors/library/pdf/financial/2025/260205_FY25Q3_4e.pdf')]:
    add(G_MI, 'Mitsubishi', y, 'CY', (q4 + n) * 1000, 'retail', 'derived', 'Mitsubishi Motors results (fiscal year and nine months)', url, scope=MIS, notes='January-March %dk (fiscal year minus nine months) + April-December %dk' % (q4, n) + ('; the press gave 810,000 for 2025' if y == 2025 else ''))
add(G_MI, 'Mitsubishi', 2026, '9M', 566000, 'retail', 'derived', 'Mitsubishi Motors FY2025 results + first half FY2026 (Just Auto)', 'https://just-auto.com/news/mitsubishi-reports-operating-profit-up-but-sales-down-in-h1-fy27', scope=MIS, notes='January-March 208k + April-September 358k')

# Mahindra: fiscal years only, all vehicles (SUVs, light trucks, three-wheelers, exports)
G_MA, MH = 'Mahindra Group', 'https://www.mahindra.com/'
MHS, MHC = 'Mahindra automotive total: SUVs and cars, commercial vehicles, three-wheelers, exports; no tractors', MH + 'sites/default/files/resources/investor-reports/'
for y, v, src, url in [(2012, 563373, 'Autocar Professional, April 2013', 'https://www.autocarpro.in/news-national/-sells-847-uvs-cars-march-overall-483-164-units-fy13-1159'),
        (2013, 507176, 'Mahindra March 2015 communique (prior year)', MHC + 'FY15/Monthly%20Update/March%202015.pdf'), (2014, 464851, 'Mahindra March 2015 communique', MHC + 'FY15/Monthly%20Update/March%202015.pdf'),
        (2015, 494098, 'Mahindra March 2017 communique (prior year)', MHC + 'FY17/Monthly%20Update/M%26M-FY17-Mar-Communique.pdf'), (2016, 506625, 'Mahindra March 2017 communique', MHC + 'FY17/Monthly%20Update/M%26M-FY17-Mar-Communique.pdf'),
        (2017, 549154, 'Mahindra March 2018 communique', MHC + 'FY18/Monthly%20Update/M%26M-FY18-Mar-Communique.pdf'), (2018, 608596, 'Mahindra FY19 release', MH + 'news-room/press-release/en/mahindra-s-auto-sector-registers-overall-growth-of-11-percent-in-fy-19'),
        (2019, 476043, 'Mahindra FY20 release', MH + 'news-room/press-release/en/mahindra-s-auto-sector-sells-476043-vehicles-in-fy-20'), (2020, 352281, 'Mahindra March 2022 communique (prior year)', MHC + 'FY22/Monthly%20Update/MM-FY22-Mar-Communique.pdf'),
        (2021, 465601, 'Mahindra March 2022 communique', MHC + 'FY22/Monthly%20Update/MM-FY22-Mar-Communique.pdf'), (2022, 698456, 'Mahindra FY23 results', MH + 'news-room/press-release/en/mm-q4-and-fy23-results-announced'),
        (2023, 824939, 'Business Standard, April 2025 (prior year)', 'https://www.business-standard.com/markets/capital-market-news/mahindra-mahindra-records-14-growth-in-fy25-sales-125040100541_1.html'),
        (2024, 941115, 'Business Standard, April 2025', 'https://www.business-standard.com/markets/capital-market-news/mahindra-mahindra-records-14-growth-in-fy25-sales-125040100541_1.html'),
        (2025, 1117698, 'Mahindra March 2026 release', MH + 'news-room/press-release/en/mahindra-auto-clocks-60272-suvs-and-99969-total-vehicle-sales-in-march-2026')]:
    add(G_MA, 'Mahindra', y, 'FY', v, 'wholesale', 'media' if 'Autocar' in src or 'Standard' in src else 'press_release', src, url, scope=MHS, notes='fiscal year April-March; %d = April %d to March %d (Mahindra calls it FY%02d)' % (y, y, y + 1, (y + 1) % 100))
add(G_MA, 'Mahindra', 2026, '9M', 928307, 'wholesale', 'derived', 'Mahindra monthly auto sales releases, January-September 2026', MH + 'news-room/press-release/en/mahindra-auto-clocks-64092-suvs-a-growth-of-14-percent-and-114874-total-vehicle-sales-a-growth-of-15-percent-in-september-2026', scope=MHS,
    notes='104,309 + 97,177 + 99,969 + 94,627 + 99,636 + 106,207 + 103,860 + 107,648 + 114,874; trucks above 3.5 t are reported apart')

# Stellantis brands: years missing above
add(G_S, 'Citro\u00ebn', 2025, 'CY', 686000, 'sales', 'media', 'El Independiente, February 2026', 'https://www.elindependiente.com/motor/2026/02/13/las-grandes-bazas-de-citroen-en-2025-electrificacion-y-liderazgo/', scope='Citro\u00ebn worldwide', notes='"686,000", +1%; rounded')
add(G_S, 'Opel/Vauxhall', 2021, 'CY', 575874, 'sales', 'derived', 'VERcity (Opel) + UK Vauxhall car registrations from our country data', VC % 'opel', scope='Opel worldwide + Vauxhall cars in the UK', notes='Opel 484,422 + Vauxhall 91,452; Vauxhall vans are missing (roughly 30,000 in 2022), so this is low')
for y, v in {2012: 381644, 2013: 457870, 2014: 574840}.items():
    add(G_S, 'Ram', y, 'CY', v, 'sales', 'media', 'VERcity brand sales statistics (auto.vercity.ru)', VC % 'ram', scope='VERcity worldwide compilation, Jan-Dec', notes=VC_NOTE)
for b, y, pt, v, nt in [('Ram', 2020, 'CY', 743237, 'US 624,637, Canada 87,748, Mexico 24,693; same method gives 2021 within 1% of VERcity'), ('Ram', 2025, 'CY', 559198, 'US 431,670, Canada 48,005, Mexico 37,243, Brazil 29,438; same method gives 2024 within 1% of VERcity'),
        ('Ram', 2026, '9M', 482494, 'US 369,379, Canada 39,799, Mexico 39,003, Brazil 23,844'),
        ('Jeep', 2025, 'CY', 938950, 'US 593,401, Brazil 124,133, Italy 62,495, Canada 36,214; same method gives 2024 2% below VERcity. Press reports said "more than one million" for 2025 without a figure (ClubAlfa)'),
        ('Jeep', 2026, '9M', 658109, 'US 413,793, Brazil 87,525, Italy 45,485, Canada 28,012; about 2% low')]:
    add(G_S, b, y, pt, v, 'registrations', 'derived', 'Our country data, %s%d' % ('January-September ' if pt == '9M' else '', y), '', scope=SUMC, notes=nt)
add(G_S, 'Jeep', 2020, 'CY', 1230000, 'sales', 'media', 'Motor1 (Jeep growth slows as it waits for EVs)', 'https://www.motor1.com/news/680450/jeep-growth-slows-waits-for-evs/', scope='Jeep worldwide', notes='"1.23 million"; rounded')

# =====================================================================================================================
# CHINESE BRANDS, 2018-2026 (Frank, 2027-01-02: "For Chinese brands, we will only do 2018-2026")
# Two series where the company reports both: the brand itself, and "... (all brands)" = the whole company.
CNP = 'https://cnevpost.com/'
GAS = 'https://autonews.gasgoo.com/'
SAICT = 'https://www.saicmotor.com/m/tzzgx/jbqk/xssj/%s.shtml'

# BYD
G_BY = 'BYD Company'; BYA = 'BYD (all brands)'
for y, v, src, url, n in [
    (2018, 520687, 'BYD production and sales bulletin, December 2018 (PCauto)', 'https://www.pcauto.com.cn/news/1435/14357503.html', 'new energy 247,811, petrol 272,876'),
    (2019, 461399, 'BYD production and sales bulletin, December 2019', 'https://www.autochat.com.cn/zixun/a-12231.html', 'new energy 229,506, petrol 231,893'),
    (2020, 426972, 'BYD production and sales bulletin, December 2021 (2020 column)', 'http://vip.stock.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?stockid=002594&id=7765669', ''),
    (2021, 740131, 'BYD production and sales bulletin, December 2021', 'http://vip.stock.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?stockid=002594&id=7765669', 'new energy 603,783')]:
    add(G_BY, BYA, y, 'CY', v, 'sales', 'filing', src, url, scope='BYD Company, cars + commercial vehicles', notes=n)
    add(G_BY, 'BYD', y, 'CY', v, 'sales', 'filing', src, url, scope='Whole company (BYD was its only brand; Denza, a joint venture with Daimler of about 2,000-5,000 a year, is not inside). Includes commercial vehicles, about 10,000 a year', notes=n)
add(G_BY, BYA, 2022, 'CY', 1868543, 'sales', 'derived', 'BYD production and sales bulletin, December 2022: 1,863,494 new energy + 5,049 petrol vehicles', 'https://auto.ifeng.com/c/8MGpMOETCdQ', scope='BYD Company, cars + commercial vehicles', notes='petrol production ended in March 2022')
add(G_BY, BYA, 2023, 'CY', 3024417, 'sales', 'press_release', 'BYD 2023 sales release', 'https://en.byd.com/news/byd-concludes-2023-with-record-3-million-annual-sales-leading-global-nev-market/', scope='BYD Company, cars + commercial vehicles')
add(G_BY, BYA, 2024, 'CY', 4272145, 'sales', 'filing', 'BYD production and sales bulletin, December 2025 (2024 column)', 'https://cnevpost.com/2026/01/01/byd-nev-sales-dec-2025/', scope='BYD Company, cars + commercial vehicles')
add(G_BY, BYA, 2025, 'CY', 4602436, 'sales', 'filing', 'BYD production and sales bulletin, December 2025', 'https://cnevpost.com/2026/01/01/byd-nev-sales-dec-2025/', scope='BYD Company, cars + commercial vehicles')
add(G_BY, BYA, 2026, 'CY', 4605774, 'sales', 'press_release', 'BYD full-year 2026 figures (company post, 1 January 2027)', CNP + '2027/01/01/byd-sales-dec-2026/', scope='BYD Company, cars + commercial vehicles', notes='passenger 4,531,885; overseas 1,852,552. Stock exchange bulletin was not out yet on 1 January')
DO = 'BYD brand cars: Dynasty + Ocean series (without Denza, Fangchengbao, Yangwang and commercial vehicles)'
add(G_BY, 'BYD', 2022, 'CY', 1852776, 'sales', 'derived', 'BYD 2023 sales release: Dynasty + Ocean 2,877,353, +55.3%', 'https://en.byd.com/news/byd-concludes-2023-with-record-3-million-annual-sales-leading-global-nev-market/', scope=DO, notes='2,877,353 / 1.553; good to about 600 cars')
add(G_BY, 'BYD', 2023, 'CY', 2877353, 'sales', 'press_release', 'BYD 2023 sales release', 'https://en.byd.com/news/byd-concludes-2023-with-record-3-million-annual-sales-leading-global-nev-market/', scope=DO, notes='Denza 127,840 apart')
add(G_BY, 'BYD', 2024, 'CY', 4044563, 'sales', 'media', 'CnEVPost, BYD 2024 sales by brand', CNP + 'byd/', scope=DO, notes='Dynasty 2,098,035 + Ocean 1,946,528; Denza 126,035, Fangchengbao 56,388, Yangwang 7,454 apart')
add(G_BY, 'BYD', 2025, 'CY', 1885203 + 2220008, 'sales', 'media', 'CnEVPost, BYD December 2025 sales breakdown', CNP + '2026/01/03/byd-dec-2025-sales-breakdown/', scope=DO, notes='Dynasty 1,885,203 + Ocean 2,220,008; Denza 157,134, Fangchengbao 234,637, Yangwang 4,785 apart')
add(G_BY, 'BYD', 2026, 'CY', 1827936 + 2003542, 'sales', 'media', 'BYD passenger car detail for 2026 (IT Home, copied by 17173)', 'https://news.17173.com/content/01022027/113208374.shtml', scope=DO, notes='Dynasty 1,827,936 + Ocean 2,003,542; Denza 172,927, Fangchengbao 432,194, Yangwang 4,137 apart. About 91,000 passenger vehicles of the company total are in no series')

# Geely
G_GE = 'Geely Automobile Holdings'; GEA = 'Geely Auto (all brands)'; GW = 'https://www.geelyauto.com.hk/wp-content/uploads/'
GE25 = GW + '2026/01/20260101-Geely-Dec-2025-Sales-Announcement_ENG_Revised.pdf'; GE23 = GW + '2024/01/Geely_2023_Dec_sales_EN_final.pdf'
GE21 = CNP + '2022/01/06/geely-sold-record-18813-nevs-in-dec-up-162-4-year-on-year/'
GE20 = 'https://www.geely.com/en/news/2021/geely-auto-sales-2020'; GE19 = 'https://www.geely.com/en/news/2020/geely-auto-sales-champion-third-consecutive-year'
GE18 = 'https://www.marklines.com/en/news/221820'; GE26 = CNP + '2027/01/01/geely-sales-dec-2026-sets-2027-sales-target/'
GS = 'Geely Automobile Holdings: Geely, Lynk & Co, Zeekr (and Livan in 2022-2023); not Volvo, Polestar, Proton'
for y, tot, own, conf, src, url, n in [
    (2018, 1500838, 1500838 - 120414, 'press_release', 'Geely Auto 2018 sales results (MarkLines)', GE18, 'Lynk & Co 120,414'),
    (2019, 1361560, 1361560 - 128066, 'press_release', 'Geely Auto 2019 sales release', GE19, 'Lynk & Co 128,066 (annual results deck; the January release prints 128,606)'),
    (2020, 1320217, 1320217 - 175456, 'press_release', 'Geely Auto 2020 sales release', GE20, 'Lynk & Co 175,456'),
    (2021, 1328029, 1328029 - 220516 - 6007, 'press_release', 'Geely Auto December 2021 sales announcement', GE21, 'Lynk & Co 220,516, Zeekr 6,007'),
    (2022, 1432988, 1124780, 'filing', 'Geely Auto December 2023 sales announcement (2022 column)', GE23, 'Lynk & Co 180,127, Zeekr 71,941, Livan 56,140'),
    (2023, 1686516, 1309580, 'filing', 'Geely Auto December 2023 sales announcement', GE23, 'Lynk & Co 220,250, Zeekr 118,685, Livan 38,001 (Livan is left out of the later comparisons: 1,648,515)'),
    (2024, 2176567, 1669003, 'filing', 'Geely Auto December 2025 sales announcement (2024 column)', GE25, 'Lynk & Co 285,441, Zeekr 222,123'),
    (2025, 3024567, 2449939, 'filing', 'Geely Auto December 2025 sales announcement', GE25, 'Lynk & Co 350,495, Zeekr 224,133'),
    (2026, 3120533, 3120533 - 381927 - 256540, 'press_release', 'Geely Auto 2026 sales, 1 January 2027 (CnEVPost)', GE26, 'Zeekr 381,927, Lynk & Co 256,540; overseas 1,080,242')]:
    add(G_GE, GEA, y, 'CY', tot, 'wholesale', conf, src, url, scope=GS, notes=n)
    add(G_GE, 'Geely', y, 'CY', own, 'wholesale', conf if 2022 <= y <= 2025 else 'derived', src, url, scope='Geely brand incl. Galaxy' + (' and Geometry' if y < 2024 else ''), notes=('' if 2022 <= y <= 2025 else 'total less the other brands; ') + n)

# Changan
G_CA = 'Chongqing Changan Automobile'; CAA = 'Changan (group incl. joint ventures)'
COWN = 'Chinese own brands of the group: Changan, Kaicheng vans, Qiyuan, Deepal, Avatr; Ford and Mazda joint ventures are not inside'
AR18 = 'https://www.changan.com.cn/uploads/chan_reportreportfile/b3e4df986aa6dcdb1a9a08fcd214da16.pdf'; S20 = 'https://finance.sina.com.cn/stock/s/2021-01-11/doc-iiznctkf1411638.shtml'
for y, tot, own, conf, src, url, nt, no in [
    (2018, 2137800, 1499700, 'filing', 'Changan Annual Report 2018', AR18, 'rounded, "2.1378 million"; joint ventures not fully comparable: the 2019 bulletin compares with about 2.07 million', 'rounded, "1.4997 million"'),
    (2019, 1759000, 1331802, 'media', 'Sina Finance, January 2021', S20, 'rounded, "1.759 million"', '1,503,605 (2020) / 1.129; good to about 600'),
    (2020, 2003663, 1503605, 'press_release', 'Changan December 2020 sales bulletin (Sina Finance)', S20, '', ''),
    (2021, 2300530, 1754707, 'press_release', 'Changan December 2021 sales bulletin (Jiemian)', 'https://www.jiemian.com/article/6995048.html', '', ''),
    (2022, 2346000, 1874600, 'press_release', 'Changan December 2022 sales bulletin (Beijing News)', 'https://m.bjnews.com.cn/detail/1673347602169285.html', 'rounded, "2.346 million"', 'rounded, "1.8746 million"'),
    (2023, 2553100, 2097800, 'press_release', 'Changan December 2023 sales bulletin (Nandu)', 'https://m.mp.oeeee.com/a/BAAFRD000020240110898254.html', 'rounded, "2.5531 million"', 'rounded, "2.0978 million"'),
    (2024, 2683798, 2226400, 'filing', 'Changan December 2024 and December 2025 sales bulletins', 'https://news.qq.com/rain/a/20250105A06GKM00', '', 'rounded, "2.2264 million"'),
    (2025, 2913042, 2468197, 'filing', 'Changan December 2025 sales bulletin', 'https://chejiahao.autohome.com.cn/info/24686606', '', '')]:
    add(G_CA, CAA, y, 'CY', tot, 'sales', conf, src, url, scope='Changan Automobile group incl. Changan Ford and Changan Mazda', notes=nt)
    add(G_CA, 'Changan', y, 'CY', own, 'sales', 'derived' if y == 2019 else conf, src, url, scope=COWN, notes=no)
add(G_CA, CAA, 2026, 'CY', 2553900, 'deliveries', 'press_release', 'Changan full-year 2026 deliveries, 1 January 2027 (IT Home)', 'http://stock.10jqka.com.cn/20270102/c683508708.shtml', scope='"Changan Automobile delivered 2.5539 million"; the release does not say which brands are inside',
    notes='rounded; overseas 1,022,900, new energy 1,162,700. PROVISIONAL: the bulletins give 2,168,220 for January-November, which would leave 385,680 for December (November: 242,315). Replace with the December bulletin')

# Chery
G_CH = 'Chery Holding Group'; CHA = 'Chery Group (all brands)'; C19 = 'https://chejiahao.m.autohome.com.cn/partner/yidian/article/5427189?pvareaid=6832061'
C20 = 'https://www.xincheping.com/views/135072.html'; C23 = 'https://www.carguide.ph/2024/01/chery-achieves-best-sales-ever-in-2023.html'
for y, v, conf, src, url, n in [
    (2018, 752759, 'press_release', 'Chery Group 2018 sales release (Sohu)', 'https://www.sohu.com/a/287633430_623279', 'exports 126,993'),
    (2019, 745000, 'press_release', 'Chery Group 2019 sales release (Autohome)', C19, 'rounded, "745,000"'),
    (2020, 730000, 'press_release', 'Chery Group 2020 sales release (Xincheping)', C20, 'rounded, "730,000"'),
    (2021, 961926, 'press_release', 'Chery Group 2021 sales release (ifeng)', 'https://auto.ifeng.com/c/8CbcABSavJM', 'exports 269,154'),
    (2022, 1232727, 'press_release', 'Chery Group 2022 sales release (Gasgoo)', GAS + 'm/70022020.html', ''),
    (2023, 1881316, 'press_release', 'Chery Group 2023 sales release (CarGuide)', C23, 'exports 937,148'),
    (2024, 2603916, 'press_release', 'Chery Group 2024 sales release (Tencent News)', 'https://news.qq.com/rain/a/20250102A06V0P00', 'exports 1,144,600'),
    (2025, 2806393, 'press_release', 'Chery Group 2025 sales release (Sina Finance)', 'https://finance.sina.com.cn/roll/2026-01-04/doc-inhfchyt2965652.shtml', 'exports 1,344,000'),
    (2026, 3023728, 'press_release', 'Chery Group 2026 sales release (IT Home)', 'https://www.ithome.com/1/050/803.htm', 'exports 2,109,728. Chery brand alone: 1,868,601 in January-November (+21.1%), December not published yet on 2 January')]:
    add(G_CH, CHA, y, 'CY', v, 'sales', conf, src, url, scope='Chery Holding: Chery, Jetour, Exeed, iCar, Luxeed and commercial vehicles', notes=n)
CB = 'Chery brand (Tiggo, Arrizo, QQ; with Omoda and Jaecoo abroad); Jetour, Exeed, iCar and Luxeed apart'
for y, v, conf, src, url, n in [
    (2019, 413444, 'derived', 'Chery 2020 sales release: brand 449,000, +8.6%', C20, '449,000 / 1.086; good to about 1,000'),
    (2020, 449000, 'press_release', 'Chery 2020 sales release (Xincheping)', C20, 'rounded, "449,000"; 2021 growth of 46.3% gives 448,972'),
    (2021, 656846, 'press_release', 'Chery Group 2021 sales release (Guancha)', 'https://www.guancha.cn/qiche/2022_01_19_622825.shtml', 'with exports and Chery New Energy'),
    (2022, 908553, 'press_release', 'Chery Group 2022 sales release (Gasgoo)', GAS + 'm/70022020.html', 'the listing prospectus counts 813,100 for the brand'),
    (2023, 1341261, 'press_release', 'Chery Group 2023 sales release (CarGuide)', C23, 'the listing prospectus counts 1,141,200 for the brand'),
    (2024, 1611374, 'press_release', 'Chery Group 2024 sales release (Tencent News)', 'https://news.qq.com/rain/a/20250102A06V0P00', 'reported as +31.1%, so the 2023 base was cut to about 1,229,000; the listing prospectus counts 1,523,300'),
    (2025, 1700940, 'press_release', 'Chery Group 2025 sales release (Autohome)', 'https://chejiahao.autohome.com.cn/info/24673290', 'Jetour 622,590, Exeed 120,369, iCar 96,989, Luxeed 90,493')]:
    add(G_CH, 'Chery', y, 'CY', v, 'sales', conf, src, url, scope=CB, notes=n)

# Haval (Great Wall)
G_GW = 'Great Wall Motor'
for y, v, conf, src, url, n in [
    (2018, 766100, 'press_release', 'Great Wall December 2018 bulletin (CNR)', 'http://m.cnr.cn/auto/20190109/t20190109_524475517.html', 'rounded, "766,100"; 2019 was reported as +0.44%'),
    (2019, 769454, 'press_release', 'Great Wall December 2019 bulletin (Autohome)', 'https://chejiahao.m.autohome.com.cn/share/info/5458107', ''),
    (2020, 750228, 'press_release', 'Great Wall December 2020 bulletin (Autohome)', 'https://www.autohome.com.cn/news/202101/1098007.html', ''),
    (2021, 770008, 'press_release', 'Great Wall December 2021 bulletin (Sina Finance)', 'https://finance.sina.com.cn/jjxw/2022-01-06/doc-ikyamrmz3579914.shtml', ''),
    (2022, 616550, 'press_release', 'Great Wall December 2022 bulletin (Autohome)', 'https://chejiahao.autohome.com.cn/info/12104295', ''),
    (2023, 715188, 'press_release', 'Great Wall December 2023 bulletin (Autohome)', 'https://chejiahao.autohome.com.cn/info/14338790', ''),
    (2024, 706234, 'press_release', 'Great Wall December 2024 bulletin (Tencent News)', 'https://news.qq.com/rain/a/20260104A05EDC00', ''),
    (2025, 758554, 'press_release', 'Great Wall December 2025 bulletin (Gasgoo)', GAS + 'articles/news/great-wall-motor-posts-record-full-year-sales-in-2025-despite-dec-slowdown-2007721483185168384', ''),
    (2026, 675674 + 80881, 'derived', 'Great Wall November 2026 bulletin (January-November 675,674) + December release (80,881)', 'https://static.cninfo.com.cn/finalpage/2026-12-02/1225701507.PDF', 'December: http://stock.10jqka.com.cn/20270101/c683507948.shtml')]:
    add(G_GW, 'Haval', y, 'CY', v, 'sales', conf, src, url, scope='Haval brand worldwide', notes=n)

# Wuling, MG (SAIC)
G_SA = 'SAIC Motor'; SGA = 'SAIC-GM-Wuling (all brands)'; SGS = 'SAIC-GM-Wuling joint venture: Wuling + Baojun, China + exports'
for y, v, slug in [(2018, 2071551, '60763'), (2019, 1660007, '60757'), (2020, 1600057, '60756'), (2021, 1660166, '60755'), (2022, 1600007, '60751'), (2023, 1403066, '60750'), (2024, 1340066, '60746'), (2025, 1615066, '63726')]:
    add(G_SA, SGA, y, 'CY', v, 'wholesale', 'company_data', 'SAIC Motor yearly vehicle sales table', SAICT % slug, scope=SGS, notes='2018 includes the Indonesian factory; without it 2,060,007' if y == 2018 else 'Indonesian factory counted apart by SAIC')
add(G_SA, SGA, 2026, 'CY', 1570066, 'wholesale', 'press_release', 'SAIC-GM-Wuling 2026 sales (Sina)', 'https://www.sina.cn/weibo/detail/5382550352828038.html', scope=SGS, notes='exports 417,000 cars and kits')
GC = 'https://investor.gm.com/static-files/'; GA = 'https://gmauthority.com/blog/2020/01/gm-sales-figures-numbers-results-china-2019-calendar-year/'
for y, v, src, url, n in [
    (2018, 1055936, 'GM China 2018 sales (2018 column of the 2019 table, GM Authority)', GA, 'Baojun 839,612'),
    (2019, 1003611, 'GM China 2019 sales release', GAS + 'articles/market-industry/gm-delivers-309-million-vehicles-in-china-in-2019-70016740', 'Baojun 608,269'),
    (2020, 1092300, 'GM China 2021 full-year sales table (2020 column)', GC + '01bcbbf3-fa4a-4b44-b560-6f8582ce5b3f', 'Baojun 402,200'),
    (2021, 1403800, 'GM China 2021 full-year sales table', GC + '01bcbbf3-fa4a-4b44-b560-6f8582ce5b3f', 'Baojun 210,800'),
    (2022, 1216800, 'GM China 2022 full-year sales table', GC + 'a18df02e-6419-45d7-892d-985f379c6d2a', 'Baojun 49,400'),
    (2023, 1195900, 'GM China 2023 full-year sales table', GC + '1b9f7ea3-87d8-4289-8a1f-a64636908a3a', '')]:
    add(G_SA, 'Wuling', y, 'CY', v, 'retail', 'company_data', src, url, scope='Wuling brand, China only (GM does not publish the exports)', notes=n + ('; GM stopped publishing Wuling apart from Baojun during 2024' if y == 2023 else ''))
MGS = 'MG brand worldwide, announced by SAIC MG'
CJ = 'https://chejiahao.autohome.com.cn/info/18257856'
for y, v, src, url, n in [
    (2018, 270000, 'MG 2018 sales release (Sohu)', 'https://www.sohu.com/a/286641564_114773', '"270,000", +100%'),
    (2019, 298000, 'Autohome Chejiahao, MG yearly sales', CJ, 'China 159,000'),
    (2020, 310000, 'Autohome Chejiahao, MG yearly sales', CJ, 'China 80,000'),
    (2021, 470000, 'Autohome Chejiahao, MG yearly sales', CJ, 'China 110,000'),
    (2022, 660000, 'Autohome Chejiahao, MG yearly sales', CJ, 'China 180,000'),
    (2023, 840000, 'MG 2023 sales release (Guancha)', 'https://www.guancha.cn/qiche/2024_01_22_723019.shtml', '"840,000", China about 100,000'),
    (2024, 700000, 'MG brand manager, January 2025 (Yiche)', 'https://hao.yiche.com/wenzhang/97802343/', '"more than 700,000". DOUBTFUL: the whole SAIC passenger car division (MG + Roewe) reported 707,015, and the same article counts 507,329 MG inside it'),
    (2026, 1110000, 'MG 2026 sales release (MyDrivers)', 'https://news.mydrivers.com/1/1177/1177450.htm', '"more than 1.11 million"')]:
    add(G_SA, 'MG', y, 'CY', v, 'sales', 'media', src, url, scope=MGS, notes='rounded; ' + n)

# Leapmotor (first deliveries in July 2019)
LP = 'https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0429/2024042900917.pdf'
for y, v, conf, src, url, n in [
    (2019, 1034, 'media', 'Gasgoo on the Leapmotor listing prospectus', GAS + 'articles/market-industry/leapmotors-emerging-operation-and-ipo-pursuit-on-hong-kong-stock-exchange-70020258', 'first deliveries in July 2019'),
    (2020, 8050, 'media', 'Gasgoo on the Leapmotor listing prospectus', GAS + 'articles/market-industry/leapmotors-emerging-operation-and-ipo-pursuit-on-hong-kong-stock-exchange-70020258', 'the company had announced 11,391'),
    (2021, 43748, 'media', 'CnEVPost on the Leapmotor listing prospectus', CNP + '2022/03/18/leap-motor-files-for-hong-kong-ipo-aims-to-launch-eight-new-models-by-2025/', 'the company had announced 43,121'),
    (2022, 111168, 'filing', 'Leapmotor Annual Report 2023', LP, ''), (2023, 144155, 'filing', 'Leapmotor Annual Report 2023', LP, ''),
    (2024, 293724, 'press_release', 'Leapmotor 2025 deliveries (CnEVPost)', CNP + '2027/01/01/leapmotor-deliveries-dec-2026/', ''),
    (2025, 596555, 'press_release', 'Leapmotor 2026 deliveries (CnEVPost)', CNP + '2027/01/01/leapmotor-deliveries-dec-2026/', ''),
    (2026, 1003337, 'press_release', 'Leapmotor 2026 deliveries (CnEVPost)', CNP + '2027/01/01/leapmotor-deliveries-dec-2026/', '+68.2%')]:
    add('Leapmotor', 'Leapmotor', y, 'CY', v, 'deliveries', conf, src, url, scope='Leapmotor worldwide', notes=n)


if __name__ == '__main__':
    q = lambda s: "'" + str(s).replace("'", "''") + "'"
    vals = []
    for g, b, y, pt, u, basis, conf, src, url, scope, notes in ROWS:
        s, e = {'CY': (f'{y}-01-01', f'{y}-12-31'), 'FY': (f'{y}-04-01', f'{y + 1}-03-31'), '9M': (f'{y}-01-01', f'{y}-09-30')}[pt]
        vals.append(f"({q(g)},{q(b)},{y},{q(pt)},'{s}','{e}',{u},{q(basis)},{q(conf)},{q(src)},{q(url)},{q(scope)},{q(notes)})")
    print("insert into public.manufacturer_brand_sales_history (group_name,brand,year,period_type,start_date,end_date,units,basis,confidence,source_doc,source_url,scope,notes) values\n"
          + ",\n".join(vals) + "\non conflict (group_name,brand,year,period_type) do update set units=excluded.units,basis=excluded.basis,confidence=excluded.confidence,"
          "source_doc=excluded.source_doc,source_url=excluded.source_url,scope=excluded.scope,notes=excluded.notes;")
