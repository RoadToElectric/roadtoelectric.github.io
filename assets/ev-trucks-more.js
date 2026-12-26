// Electric trucks, vans and buses: markets outside the monthly tracker (USA, Canada, UK, Latin America, Nepal, Ethiopia...). Edited by hand, one row per market and vehicle type.
// Three bases that must never be added together: sales (registrations or sales), trade (customs), fleet (vehicles in service).
// Group: pg = where it shows: truck (EV Trucking), van or bus (EV Vans & Buses)
// Row: c country, v vehicles, p period, el electric, tot all vehicles, p0/el0/tot0 same period a year earlier, h earlier years [[label, electric]], s source key, s2 second source, n note
const EVTX = {
  built: '2026-12-26',
  sources: {
    icct:   { n:'ICCT, first half 2026', u:'https://theicct.org/wp-content/uploads/2026/12/ID-763-–-Global-HDVs-H1-2026_slide-deck_final.pdf' },
    icctus: { n:'ICCT, US Q2 2026', u:'https://theicct.org/wp-content/uploads/2026/10/ID-716-–-US-HDVs-Q2-2026_market-spotlight_final.pdf' },
    icctbr: { n:'ICCT, Brazil first half 2026', u:'https://theicct.org/?p=96539' },
    cox:    { n:'Cox Automotive via InsideEVs', u:'https://insideevs.com/news/813508/rivian-van-outsold-r1s-r1t-competitors-combined-q3-2026/' },
    dft:    { n:'UK Department for Transport, VEH1153', u:'https://www.gov.uk/government/statistical-data-sets/vehicle-licensing-statistics-data-tables' },
    runt:   { n:'Colombia Ministry of Transport, RUNT', u:'https://www.datos.gov.co/d/ntxy-q9ix' },
    fena:   { n:'Fenabrave via Diário do Transporte', u:'https://diariodotransporte.com.br/2026/12/04/caio-eletra-lideram-eplacamentos-de-onibus-eletricos-no-brasil-em-2026-com-byd-a-apenas-11-unidades-de-distancia/amp/' },
    anac:   { n:'ANAC Chile, November 2026, via PressLatam', u:'https://presslatam.cl/2026/12/anac-informe-cero-y-bajas-emisiones-noviembre-2026/' },
    mtt:    { n:'Chile Ministry of Transport, 2 December 2026', u:'https://mtt.gob.cl/chile-alcanza-los-5-000-buses-electricos-biministro-de-grange-destaca-hito-tras-llegada-de-91-nuevas-unidades/' },
    anpact: { n:'ANPACT / INEGI, November 2026', u:'https://www.anpact.com.mx/documentos/reportes/Reporte_INEGI_ultimo_mes.pdf' },
    ntd:    { n:'US Federal Transit Administration, National Transit Database 2025', u:'https://data.transportation.gov/d/ifzt-j53d' },
    nepal:  { n:'Nepal Department of Customs, research copy', u:'https://data.mendeley.com/datasets/89cjvbr8hx/1' },
    un:     { n:'UN Comtrade', u:'https://comtradeplus.un.org' },
    zet:    { n:'CALSTART, June 2026', u:'https://calstart.org/wp-content/uploads/2026/06/ZIO-ZET-June-2026.pdf' },
    zeb:    { n:'CALSTART, March 2026', u:'https://calstart.org/wp-content/uploads/2026/03/ZIO-ZEB-March-2026.pdf' },
    wri:    { n:'WRI Electric School Bus Initiative', u:'https://electricschoolbusinitiative.org/node/27' },
    statcan:{ n:'Statistics Canada, table 23-10-0308', u:'https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2310030801' },
    tc:     { n:'Transport Canada, table EN13', u:'https://tdih-cdit.tc.canada.ca/en/addendum-tables-2024/EN13' },
    bitre:  { n:'BITRE, Road Vehicles Australia, January 2026', u:'https://www.bitre.gov.au/sites/default/files/documents/bitre-road-vehicles-australia-january-2026.xlsx' },
    radar:  { n:'E-Bus Radar', u:'https://ebusradar.org' }
  },
  views: {
    sales: {
      label: 'Sold or registered',
      intro: 'New vehicles sold or registered. Periods differ, so check the period under each vehicle type before comparing two countries.',
      groups: [
        { pg:'truck', t:'Trucks and buses together, over 3.5 t', rows: [
          { c:'United States', v:'Trucks, large vans, buses', p:'Jan–Jun 2026', el:11649, p0:'Jan–Jun 2025', el0:14204, s:'icct', s2:'icctus', n:'April–June alone: 9,166 of 205,939 (4.5%), of which 8,920 medium trucks and large vans, 177 buses and only 69 heavy trucks. City transit buses are not counted.' },
          { c:'Chile', v:'Trucks and buses', p:'Jan–Jun 2026', el:411, p0:'Jan–Jun 2025', el0:193, s:'icct', n:'58% of new buses were electric.' },
          { c:'Mexico', v:'Heavy trucks and buses', p:'Jan–Nov 2026', el:297, tot:31829, p0:'Jan–Nov 2025', el0:51, tot0:36526, s:'anpact', n:'Mostly buses: 241 from Yutong and Volvo, and 42 Auteco trucks; the other 14 are not split. ICCT counts far more electric trucks for 2025 (260) on another basis: do not mix the two.' },
          { c:'Canada', v:'Trucks and buses', p:'Jan–Jun 2026', el:326, p0:'Jan–Jun 2025', el0:156, s:'icct', s2:'tc', n:'In 2025, 392 of the 471 were buses. S&P Global counts far more heavy trucks (506 against 35 in 2025); the reason is not explained. Transport Canada, on S&P registrations, puts the zero-emission share of new medium and heavy vehicles at 1.39% in 2024, down from 1.92% in 2023.' },
          { c:'Thailand', v:'Trucks and buses', p:'Jan–Jun 2026', el:230, p0:'Jan–Jun 2025', el0:266, s:'icct' },
          { c:'Indonesia', v:'Trucks and buses', p:'Jan–Jun 2026', el:45, p0:'Jan–Jun 2025', el0:30, s:'icct' },
          { c:'South Africa', v:'Trucks and buses', p:'Jan–Jun 2026', el:7, p0:'Jan–Jun 2025', el0:9, s:'icct' } ] },
        { pg:'van', t:'Vans', rows: [
          { c:'United States', v:'Electric vans, five models', p:'Jan–Sep 2026', el:20065, s:'cox', n:'Rivian 15,685; Chevrolet BrightDrop 2,300; Mercedes eSprinter 913; Ford E-Transit 677; Ram ProMaster EV 490. Many are also in the ICCT row above: do not add the two.' },
          { c:'United Kingdom', v:'Vans', p:'Jan–Jun 2026', el:15995, tot:166114, p0:'Jan–Jun 2025', el0:13600, tot0:163208, h:[['2024', 22457], ['2025', 30524]], s:'dft', n:'Battery-electric only.' },
          { c:'Colombia', v:'Vans', p:'Jan–late Nov 2026', el:155, h:[['2022', 244], ['2023', 193], ['2024', 275], ['2025', 240]], s:'runt' } ] },
        { pg:'bus', t:'Buses', rows: [
          { c:'Brazil', v:'Buses', p:'Jan–Nov 2026', el:1138, tot:24744, p0:'Jan–Nov 2025', el0:667, tot0:26304, s:'fena' },
          { c:'United Kingdom', v:'Buses and coaches', p:'Jan–Jun 2026', el:1101, tot:3756, p0:'Jan–Jun 2025', el0:1339, tot0:6062, h:[['2024', 1724], ['2025', 2600]], s:'dft', n:'Battery-electric only.' },
          { c:'Chile', v:'Electric buses', p:'Jan–Nov 2026', el:517, s:'anac', n:'Down 72.8% on the same months of 2025, a year of very large orders; 338 of the 517 are for city transport.' },
          { c:'Mexico', v:'Buses', p:'Jan–Nov 2026', el:241, more:1, tot:4791, s:'anpact', n:'Yutong 239 and Volvo 2. Dina, Foton and Scania sold 14 more electric vehicles, trucks or buses, not split.' },
          { c:'Colombia', v:'Buses, all sizes', p:'Jan–late Nov 2026', el:304, h:[['2022', 1006], ['2023', 16], ['2024', 1], ['2025', 12]], s:'runt', n:'Registrations come in waves, when a city receives a fleet order.' } ] },
        { pg:'truck', t:'Trucks', rows: [
          { c:'United Kingdom', v:'Heavy goods vehicles, over 3.5 t', p:'Jan–Jun 2026', el:180, tot:19931, p0:'Jan–Jun 2025', el0:214, tot0:21699, h:[['2024', 270], ['2025', 632]], s:'dft', n:'Battery-electric only.' },
          { c:'Brazil', v:'Trucks', p:'Jan–Jun 2026', el:168, p0:'Jan–Jun 2025', el0:219, s:'icctbr' },
          { c:'Colombia', v:'Trucks', p:'Jan–late Nov 2026', el:56, h:[['2022', 151], ['2023', 49], ['2024', 126], ['2025', 22]], s:'runt' },
          { c:'Chile', v:'Electric trucks', p:'Jan–Nov 2026', el:76, p0:'Jan–Nov 2025', el0:89, s:'anac' } ] }
      ]
    },
    trade: {
      label: 'Imported (customs)',
      intro: 'Vehicles that crossed a border, not registrations. The best available reading where no registry splits trucks and buses by fuel. "Goods vehicles" means vans, pickups and trucks together, mostly light ones.',
      groups: [
        { pg:'bus', t:'Buses, 10 seats and more', rows: [
          { c:'Nepal', v:'Buses, mostly microbuses and minibuses', p:'Year to mid-Jul 2026', el:2408, tot:3189, p0:'Year to mid-Jul 2025', el0:3106, h:[['2022/23', 281], ['2023/24', 884], ['2024/25', 3106]], s:'nepal', n:'Only 37 had more than 25 seats.' },
          { c:'Ethiopia', v:'Buses exported from China to Ethiopia', p:'2025', el:323, p0:'2024', el0:129, h:[['2023', 3], ['2024', 129]], s:'un', n:'Ethiopia publishes no split of its own. Kits assembled locally may be missing.' },
          { c:'Australia', v:'Buses', p:'Jan–Oct 2026', el:303, h:[['2023', 157], ['2024', 442], ['2025', 246]], s:'un' },
          { c:'Uzbekistan', v:'Buses', p:'2025', el:289, p0:'2024', el0:121, h:[['2023', 307], ['2024', 121]], s:'un', n:'January–July 2026: 88.' } ] },
        { pg:'van', t:'Goods vehicles: vans, pickups and trucks', rows: [
          { c:'Australia', v:'Goods vehicles', p:'Jan–Oct 2026', el:4489, h:[['2023', 2093], ['2024', 2706], ['2025', 1608]], s:'un' },
          { c:'Nepal', v:'Pickups, vans and trucks', p:'Year to mid-Jul 2026', el:806, tot:6157, p0:'Year to mid-Jul 2025', el0:681, h:[['2022/23', 12], ['2023/24', 175], ['2024/25', 681]], s:'nepal', n:'Three-wheelers removed.' },
          { c:'Ethiopia', v:'Goods vehicles exported from China to Ethiopia', p:'2025', el:298, p0:'2024', el0:27, h:[['2023', 3], ['2024', 27]], s:'un', n:'Kits assembled locally may be missing.' } ] }
      ]
    },
    fleet: {
      label: 'In service',
      intro: 'Fleets built up over the years, not yearly sales.',
      groups: [
        { pg:'truck', t:'Australia: trucks on the register', rows: [
          { c:'Australia', v:'Light rigid trucks', p:'31 Jan 2026', el:905, tot:291658, p0:'31 Jan 2025', el0:564, tot0:260240, s:'bitre', n:'Battery-electric and hydrogen.' },
          { c:'Australia', v:'Heavy rigid trucks', p:'31 Jan 2026', el:409, tot:412018, p0:'31 Jan 2025', el0:301, tot0:405963, s:'bitre', n:'Battery-electric and hydrogen.' },
          { c:'Australia', v:'Articulated trucks', p:'31 Jan 2026', el:70, tot:130153, p0:'31 Jan 2025', el0:27, tot0:128418, s:'bitre', n:'Battery-electric and hydrogen.' } ] },
        { pg:'truck', t:'Canada: medium-duty vehicles registered', rows: [
          { c:'Canada', v:'All vehicles of 4.5 to 11.8 t', p:'2025', el:4368, tot:735663, p0:'2024', el0:994, tot0:709010, s:'statcan', n:'Mostly not delivery trucks: 1,714 large pickups, 1,594 large SUVs, 953 vans and 107 others. For trucks of 11.8 t and over, Statistics Canada does not publish the electric count (606,031 trucks in all). 2025 is the last edition of this table.' } ] },
        { pg:'van', t:'Australia and Canada: vans registered', rows: [
          { c:'Canada', v:'Vans up to 4.5 t, minivans included', p:'2025', el:4937, tot:1525807, p0:'2024', el0:3243, tot0:1539629, s:'statcan', n:'Battery-electric only.' },
          { c:'Canada', v:'Vans of 4.5 to 11.8 t', p:'2025', el:953, tot:106233, p0:'2024', el0:13, tot0:108206, s:'statcan', n:'Battery-electric only. The source does not explain the jump.' },
          { c:'Australia', v:'Light commercial vehicles: vans and utes', p:'31 Jan 2026', el:1545, tot:4304589, p0:'31 Jan 2025', el0:822, tot0:4194555, s:'bitre', n:'Battery-electric and hydrogen. Another 22,073 are plug-in hybrids, up from 518.' } ] },
        { pg:'bus', t:'Australia: buses on the register', rows: [
          { c:'Australia', v:'Heavy buses', p:'31 Jan 2026', el:986, tot:48062, p0:'31 Jan 2025', el0:632, tot0:47042, s:'bitre', n:'Battery-electric and hydrogen.' },
          { c:'Australia', v:'Light buses', p:'31 Jan 2026', el:32, tot:57864, p0:'31 Jan 2025', el0:30, tot0:55780, s:'bitre', n:'Battery-electric and hydrogen.' } ] },
        { pg:'van', t:'United States', rows: [
          { c:'United States', v:'Trucks and vans put on the road', p:'End of 2025', el:72309, s:'zet', n:'Mostly cargo vans. California 12,874; Florida 6,179; Texas 5,953; New York 3,923; New Jersey 3,079.' } ] },
        { pg:'bus', t:'United States', rows: [
          { c:'United States', v:'School buses', p:'June 2026', el:8500, more:1, s:'wri', n:'"More than 8,500" operating; 14,146 committed in all.' },
          { c:'United States', v:'City transit buses in active service', p:'2025', el:3050, tot:64704, s:'ntd', n:'2,848 battery and 202 hydrogen: standard, articulated, coach and double-deck buses. Trolleybuses (535) are not included.' },
          { c:'United States', v:'City transit buses, ordered ones included', p:'July 2025', el:8116, s:'zeb', n:'Do not compare with the row above: includes buses funded or ordered but not yet delivered. 7,261 battery, 855 hydrogen.' } ] },
        { pg:'bus', t:'Chile: all electric buses', rows: [
          { c:'Chile', v:'Electric buses, whole country', p:'2 December 2026', el:5000, s:'mtt', n:'Ministry figure: 4,500 in the Santiago region and 500 elsewhere. E-Bus Radar, below, counts 4,725.' } ] },
        { pg:'bus', t:'City buses in Latin America and the Caribbean (trolleybuses included)', sum:'Total of the 13 countries', rows: [
          ['Chile', 4725], ['Brazil', 1728], ['Colombia', 1658], ['Mexico', 1101], ['Uruguay', 229], ['Ecuador', 166], ['Argentina', 93], ['Barbados', 49], ['Venezuela', 45], ['Paraguay', 33], ['Guatemala', 32], ['Costa Rica', 25], ['Peru', 1]
        ].map(([c, el]) => ({ c, v:'City buses', p:'Dec 2026', el, s:'radar' })) },
        { pg:'bus', t:'City buses in Africa (partial count)', rows: [
          ['Egypt', 155], ['Senegal', 121], ['South Africa', 120], ['Kenya', 45], ['Rwanda', 32], ['Ethiopia', 30, 'Other reports give more than 100 in Addis Ababa.'], ['Morocco', 12], ['Ghana', 10], ['Mozambique', 10], ['Tunisia', 1]
        ].map(([c, el, n]) => ({ c, v:'City buses', p:'Dec 2026', el, s:'radar', n })) }
      ]
    }
  }
};
