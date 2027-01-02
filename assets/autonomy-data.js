/* Autonomy vehicles & Tesla FSD/Robotaxi tracker data (autonomy-vehicles.html & autonomy-vehicles-draft.html).
   Updated 2026-12-31. Every figure carries its source and date. Source tiers:
     P = company or regulator itself (official filing, release, registry, safety hub)
     C = company figure reported via earnings call or press
     T = third-party tracker or news article citing its own sources
   When sources differ or scope varies (e.g. Level 2 supervised vs Level 4 driverless), both are explicitly noted. */
const AUTONOMY = {
  asOf: '2026-12-31',
  seriesNote: 'Episode 1 Baseline — December 2026. Updated monthly as new tracker, safety, and regulatory data arrives.',

  // ---------- headline numbers (top KPI cards) ----------
  kpis: [
    { id:'fsd-miles', label:'Tesla FSD (Supervised) miles', value:'19 billion+', sub:'cumulative, Dec 2026 · ~45M mi/day pace (~315M mi/week)', tier:'C', src:'Basenor / Tesla FSD Safety Report', url:'https://www.basenor.com/blogs/news/tesla-fsd-surpasses-17-billion-miles-driven/' },
    { id:'fsd-cust', label:'Paid FSD users', value:'1.74 million', sub:'Q3 2026 (+67% YoY) · 75%+ NA new-delivery attach incl. trials', tier:'C', src:'Tesla Q3 2026 call / Nasdaq', url:'https://evwire.com/p/tesla-tsla-q3-2026-earnings-call-full-transcript' },
    { id:'tesla-rt', label:'Tesla Robotaxi miles', value:'20 million+', sub:'crossed 30 Dec 2026 · 2nd 10M in 27 days (~2.66M mi/week)', tier:'C', src:'Tesla live counter via Basenor / Tesla North', url:'https://www.basenor.com/blogs/news/tesla-robotaxi-surpasses-20-million-autonomous-miles' },
    { id:'tesla-fleet', label:'Tesla TX DMV registered', value:'2,862 cars', sub:'2,128 Cybercabs + 734 Model Ys (registered, not live active)', tier:'P', src:'TxDMV Autonomous Registry (late Dec 2026)', url:'https://www.txdmv.gov/' },
    { id:'waymo-rides', label:'Waymo paid rides / week', value:'925,000+', sub:'late Dec 2026 · 7M+ mi/week · 420M+ total · 15 US metros', tier:'C', src:'Seeking Alpha / Waymo updates (Dec 2026)', url:'https://waymo.com/safety/impact/' },
    { id:'eu-vote', label:'EU vote on Tesla FSD', value:'22–0 (Passed)', sub:'15 Dec 2026 TCMV vote for TAD · formal decision Jan 2027', tier:'P', src:'EU Comitology Register V120276/01 / RDW', url:'https://ec.europa.eu/transparency/comitology-register/screen/documents/120276/1/consult' }
  ],

  // ---------- Est. % of U.S. Tesla Miles Driven on FSD (Supervised) ----------
  // Transparent illustrative model — Tesla does NOT publish country-level FSD splits or exact active U.S. VIO.
  usPassengerFsdTrend: {
    warning:'ILLUSTRATIVE ESTIMATE — NOT EXACT OFFICIAL DATA: Tesla does not disclose country-level FSD miles or exact active U.S. Vehicles in Operation (VIO). Use this chart to monitor the directional trend month over month, not as a precise measurement.',
    passengerDailyMilesB: 8.0,   // FHWA Table VM-1 (2024 final): 2.924T mi/yr / 366 = 7.99B mi/day (88.77% of total U.S. VMT)
    shortWbDailyMilesB: 6.07,    // <=121 in wheelbase (cars, small SUVs, compact vans)
    longWbDailyMilesB: 1.92,     // >121 in wheelbase (large SUVs, personal pickups, large vans)
    avgMilesPerCarDay: 37,       // BTS/NHTS ~13,500 mi/yr / 365
    usActiveTeslasRange: '3.0 – 3.5+ million',
    usTeslaEstDailyMilesM: 120,  // ~3.25–3.3M active U.S. Teslas x ~37 mi/day (~1.5% of 8.0B U.S. passenger mi/day)
    points: [
      { label:'2021', globalFsdDayM:0.016, usFsdShareDef:0.85, usTeslasM:0.95, note:'Early Beta v8–v10 (~6M mi/yr)' },
      { label:'2022', globalFsdDayM:0.219, usFsdShareDef:0.85, usTeslasM:1.45, note:'Beta v10–v11 (~80M mi/yr)' },
      { label:'2023', globalFsdDayM:1.836, usFsdShareDef:0.82, usTeslasM:2.10, note:'Single-stack v11 (~670M mi/yr)' },
      { label:'2024', globalFsdDayM:6.164, usFsdShareDef:0.80, usTeslasM:2.70, note:'End-to-end v12 + $99/mo (~2.25B mi/yr)' },
      { label:'2025', globalFsdDayM:11.64, usFsdShareDef:0.78, usTeslasM:3.20, note:'v13–v14 ramp (~4.25B mi/yr)' },
      { label:'2026 Avg', globalFsdDayM:32.19, usFsdShareDef:0.72, usTeslasM:3.45, note:'Implied ~11.75B mi/yr; intl growing' },
      { label:'Dec ’26', globalFsdDayM:45.0, usFsdShareDef:0.70, usTeslasM:3.55, note:'Late-Dec pace (~45M/day global)' }
    ],
    assumptions: 'Model formula: (Global FSD mi/day × Est. U.S. share of FSD) ÷ (Est. active U.S. Teslas × 37 mi/day). U.S. share tapers from 85% (2021) to 70% (Dec 2026) as China, South Korea, Australia, NZ, and early Europe adopt FSD. Adjust the slider to test sensitivity.'
  },

  // ---------- Approximate city geofence overlays (for zoomed-in hover/click modal map) ----------
  // Shapes are representative footprints matched to publicly reported service areas (sq mi); NOT official GPS boundary files.
  cityGeofences: {
    'Austin': { zoom:10, zones:[
      { op:'Tesla', color:'#f59e0b', area:'~690 sq mi', mode:'Unsupervised (Model Y + Cybercab)', note:'Expanded +56% Dec 2026 incl. Round Rock, Cedar Park, Pflugerville & Leander',
        poly:[[30.58,-97.92],[30.60,-97.62],[30.48,-97.50],[30.22,-97.52],[30.08,-97.68],[30.10,-97.92],[30.28,-97.98],[30.46,-97.96]] },
      { op:'Waymo', color:'#1b9e3f', area:'~37 sq mi core+', mode:'Paid (via Uber)', note:'Central Austin + surrounding neighborhoods', radiusM:5500, c:[30.267,-97.743] }
    ]},
    'Dallas': { zoom:11, zones:[
      { op:'Tesla', color:'#f59e0b', area:'~81 sq mi', mode:'Unsupervised (Model Y + Cybercab)', note:'Central & North Dallas corridor',
        poly:[[32.89,-96.89],[32.90,-96.68],[32.75,-96.67],[32.70,-96.82],[32.76,-96.91]] },
      { op:'Waymo', color:'#1b9e3f', area:'Metro active', mode:'Paid (2026 launch)', note:'Dallas urban core', radiusM:7500, c:[32.78,-96.80] }
    ]},
    'Fort Worth': { zoom:10, zones:[
      { op:'Tesla', color:'#0a80d0', area:'~143 sq mi', mode:'Unsupervised (Model Y)', note:'Launched 2 Nov 2026', radiusM:10800, c:[32.755,-97.33] }
    ]},
    'Houston': { zoom:10, zones:[
      { op:'Tesla', color:'#0a80d0', area:'~254 sq mi', mode:'Unsupervised (Model Y)', note:'Expanded Oct 2026 from 25 sq mi',
        poly:[[29.93,-95.56],[29.94,-95.24],[29.74,-95.18],[29.60,-95.32],[29.61,-95.56],[29.78,-95.62]] },
      { op:'Waymo', color:'#1b9e3f', area:'Metro active', mode:'Paid (Aug 2026)', note:'Inner-loop Houston', radiusM:8000, c:[29.76,-95.37] }
    ]},
    'San Antonio': { zoom:10, zones:[
      { op:'Tesla', color:'#0a80d0', area:'~274 sq mi', mode:'Unsupervised (Model Y)', note:'Posted launch map (9 Nov 2026)', radiusM:15000, c:[29.425,-98.49] },
      { op:'Waymo', color:'#1b9e3f', area:'Limited / active', mode:'2026 rollout', note:'Central San Antonio', radiusM:7500, c:[29.43,-98.49] }
    ]},
    'Miami': { zoom:11, zones:[
      { op:'Tesla', color:'#f59e0b', area:'~125 sq mi', mode:'Unsupervised (Model Y + Cybercab)', note:'+110% Dec expansion incl. Miami Beach, South Miami & Doral',
        poly:[[25.88,-80.38],[25.88,-80.12],[25.72,-80.12],[25.67,-80.26],[25.72,-80.39]] },
      { op:'Waymo', color:'#1b9e3f', area:'Metro active', mode:'Paid (Jan 2026)', note:'Core Miami & Brickell/Wynwood', radiusM:6500, c:[25.76,-80.20] }
    ]},
    'Orlando': { zoom:11, zones:[
      { op:'Tesla', color:'#0a80d0', area:'~26.2 sq mi', mode:'Unsupervised (Model Y)', note:'Launched 21 Jul 2026', radiusM:4650, c:[28.538,-81.379] },
      { op:'Waymo', color:'#1b9e3f', area:'Metro active', mode:'Paid (Apr 2026)', note:'Downtown Orlando corridor', radiusM:6200, c:[28.53,-81.39] }
    ]},
    'Tampa': { zoom:11, zones:[
      { op:'Tesla', color:'#0a80d0', area:'~23.6 sq mi', mode:'Unsupervised (Model Y)', note:'Launched 21 Jul 2026', radiusM:4400, c:[27.951,-82.457] },
      { op:'Waymo', color:'#1b9e3f', area:'Metro active', mode:'2026 rollout', note:'Tampa downtown / South Tampa', radiusM:5800, c:[27.94,-82.47] }
    ]},
    'San Francisco Bay Area': { zoom:9, zones:[
      { op:'Tesla', color:'#64748b', area:'~1,098 sq mi', mode:'Supervised ONLY (CA DMV)', note:'Human safety driver required across Peninsula & South Bay',
        poly:[[37.88,-122.52],[37.88,-122.14],[37.56,-121.82],[37.24,-121.80],[37.26,-122.22],[37.55,-122.52]] },
      { op:'Waymo', color:'#1b9e3f', area:'SF + Peninsula', mode:'Paid (open to all)', note:'High-density 24/7 urban grid',
        poly:[[37.81,-122.52],[37.81,-122.35],[37.52,-122.15],[37.38,-122.05],[37.39,-122.22],[37.65,-122.50]] },
      { op:'Zoox', color:'#8b5cf6', area:'SF core', mode:'Free pilot', note:'SoMa / Mission / Downtown', radiusM:3200, c:[37.775,-122.41] }
    ]},
    'Phoenix': { zoom:10, zones:[
      { op:'Waymo', color:'#1b9e3f', area:'~315 sq mi+', mode:'Paid (since 2020)', note:'World’s largest mature L4 metro grid (PHX + Tempe + Chandler + Scottsdale + Mesa)',
        poly:[[33.66,-112.18],[33.64,-111.78],[33.28,-111.76],[33.28,-112.08],[33.42,-112.22]] }
    ]},
    'Los Angeles': { zoom:10, zones:[
      { op:'Waymo', color:'#1b9e3f', area:'~79 sq mi+', mode:'Paid (Nov 2024)', note:'Santa Monica → Downtown LA → Beverly Hills → Culver City',
        poly:[[34.11,-118.50],[34.11,-118.21],[33.96,-118.22],[33.98,-118.48]] }
    ]},
    'Las Vegas': { zoom:11, zones:[
      { op:'Zoox', color:'#8b5cf6', area:'Strip corridor', mode:'Paid (since 10 Aug 2026)', note:'Las Vegas Strip & surrounding resorts',
        poly:[[36.17,-115.20],[36.17,-115.13],[36.08,-115.14],[36.08,-115.20]] },
      { op:'Waymo', color:'#1b9e3f', area:'Rolling out', mode:'Active 2026', note:'Central Las Vegas', radiusM:6500, c:[36.15,-115.16] }
    ]},
    'Atlanta': { zoom:11, zones:[
      { op:'Waymo', color:'#1b9e3f', area:'~65 sq mi', mode:'Paid (via Uber)', note:'Midtown, Buckhead, Downtown & Old Fourth Ward', radiusM:7300, c:[33.77,-84.38] }
    ]},
    'Nashville': { zoom:11, zones:[
      { op:'Waymo', color:'#1b9e3f', area:'Metro core', mode:'Paid (via Lyft)', note:'Downtown / Midtown Nashville', radiusM:6200, c:[36.16,-86.78] }
    ]},
    'Denver': { zoom:11, zones:[
      { op:'Waymo', color:'#1b9e3f', area:'Metro core', mode:'Active 2026', note:'Central Denver', radiusM:6800, c:[39.74,-104.99] }
    ]},
    'San Diego': { zoom:11, zones:[
      { op:'Waymo', color:'#1b9e3f', area:'Metro core', mode:'Active 2026', note:'Downtown / La Jolla corridor', radiusM:6800, c:[32.73,-117.16] }
    ]},
    'Dubai': { zoom:11, zones:[
      { op:'Apollo Go / WeRide', color:'#0a80d0', area:'Commercial zones', mode:'Paid driverless (incl. Uber)', note:'Select Dubai urban districts', radiusM:6500, c:[25.19,55.27] }
    ]},
    'Abu Dhabi': { zoom:11, zones:[
      { op:'WeRide / Apollo Go', color:'#0a80d0', area:'Yas / Saadiyat / Al Maryah', mode:'Paid driverless (incl. Uber)', note:'SAVI autonomous cluster zones', radiusM:7500, c:[24.48,54.48] }
    ]},
    'London': { zoom:11, zones:[
      { op:'Wayve + Uber', color:'#0a80d0', area:'Inner London pilot', mode:'Safety driver (<20 cars)', note:'TfL private-hire framework', radiusM:5500, c:[51.51,-0.12] }
    ]},
    'Beijing': { zoom:11, zones:[
      { op:'Pony.ai / WeRide / Apollo Go', color:'#1b9e3f', area:'Yizhuang / BDA zone', mode:'Paid driverless', note:'Beijing High-Level Autonomous Driving Demo Zone', radiusM:8500, c:[39.79,116.51] }
    ]},
    'Shanghai (Pudong)': { zoom:11, zones:[
      { op:'Pony.ai', color:'#1b9e3f', area:'Pudong Jinqiao / Zhangjiang', mode:'Paid driverless', note:'Authorized L4 commercial zone', radiusM:7000, c:[31.22,121.60] }
    ]},
    'Guangzhou': { zoom:11, zones:[
      { op:'Pony.ai / WeRide', color:'#1b9e3f', area:'Nansha / Huangpu', mode:'Paid driverless', note:'Authorized L4 commercial districts', radiusM:8500, c:[23.12,113.45] }
    ]},
    'Shenzhen': { zoom:11, zones:[
      { op:'Pony.ai / Apollo Go', color:'#1b9e3f', area:'Nanshan / Bao’an / Pingshan', mode:'Paid driverless', note:'Core Shenzhen autonomous districts', radiusM:7800, c:[22.54,113.95] }
    ]},
    'Wuhan': { zoom:10, zones:[
      { op:'Apollo Go', color:'#e8a317', area:'3 restarted districts', mode:'Restricted / free trial', note:'Restarted Aug 2026 after Mar stall pause', radiusM:9500, c:[30.55,114.22] }
    ]},
    'Singapore': { zoom:12, zones:[
      { op:'WeRide / Pony.ai', color:'#0a80d0', area:'Punggol shuttle', mode:'Safety driver (Grab / Zig)', note:'Approved autonomous shuttle routes', radiusM:2800, c:[1.404,103.902] }
    ]},
    'Madrid': { zoom:11, zones:[
      { op:'WeRide / Waymo', color:'#8a96a6', area:'Planned H1 2027', mode:'L4 licence / announced', note:'Upcoming European robotaxi hub', radiusM:5500, c:[40.42,-3.70] }
    ]},
    'Zagreb': { zoom:12, zones:[
      { op:'Pony.ai + Verne', color:'#e8a317', area:'~22 km route', mode:'Invited driverless riders', note:'Launched Sep 2026 with Uber', radiusM:3800, c:[45.80,15.98] }
    ]}
  },

  // ---------- Tesla Financials, AI CapEx & Deferred Revenue (Q4 2025 – Q3 2026) ----------
  teslaFinancials: {
    asOf: 'Q3 2026 Form 10-Q (21 Oct 2026)',
    quarters: [
      { q:'Q1 2026', rev:22.39, opInc:0.65, opMargin:2.9, note:'Reg credits $380M (-36% YoY); FCF $1.44B; CapEx guidance spiked to $25B+' },
      { q:'Q2 2026', rev:28.24, opInc:0.40, opMargin:1.4, note:'Record revenue (+26% YoY, Services +50%), yet op. income plunged -57% YoY on AI/R&D spend' },
      { q:'Q3 2026', rev:28.05, opInc:0.72, opMargin:2.6, note:'Auto $20.56B (-3%), Energy $2.88B (-16%), Services $4.61B (+33%); R&D jumped +69% YoY to $2.76B' }
    ],
    balanceSheet: [
      { label:'FY 2026 CapEx Guidance', val:'~$20 B', sub:'Trimmed from $25B+ (vs ~$8.5–9B in 2025) · Q3 alone was $4.73B' },
      { label:'Cash & Short-Term Inv.', val:'$45.4 B', sub:'Vs ~$9.5B debt/leases + up to $30B flexible debt capacity' },
      { label:'FSD Deferred Revenue (10-Q)', val:'$4.08 B', sub:'Up from $3.87B end-2025 ($1.00B expected next 12 mo); incl. connectivity/OTA/SC' },
      { label:'Q3 2026 R&D Expense', val:'$2.76 B', sub:'+69% YoY (TTM R&D >$8.9B) — AI, Optimus, Cybercab & silicon' },
      { label:'Q3 Regulatory Credits', val:'$113 M', sub:'Down sharply from $380M Q1; Auto gross margin ex-credits 18.1%' },
      { label:'Services & Other (Q3)', val:'$4.61 B', sub:'+33% YoY — Tesla’s fastest-growing major revenue line' }
    ],
    infra: [
      { name:'Cortex AI Clusters (TX)', detail:'Cortex 1 (>90 MW) + Cortex 2 (>115 MW) running Nvidia H100/H200 GPUs; scaling toward 400–500 MW.' },
      { name:'AI5 / AI6 Silicon Roadmap', detail:'AI5 taped out (targets H100-class single / Blackwell-class dual efficiency); mass production 2027 (Samsung Taylor TX + TSMC).' },
      { name:'HW3 Retrofit Crisis', detail:'Tesla admitted HW3 (2019–2023 cars) cannot run true unsupervised FSD without computer + camera swaps. Dec 2026 Quebec/Canada-wide class action (Lex Group) & EU suits escalating.' }
    ]
  },

  // ---------- Unit Economics & Uber Disruption (USA vs Europe) ----------
  unitEconomics: {
    fareTable: [
      { name:'Tesla Cybercab (Target)', opCost:'$0.20 – $0.30 / mi', riderFare:'~$1.00 base + $1.00–$1.25 / mi (pilot)', driverShare:'0% (uncrewed)', note:'CFO: $0.30 near-term, $0.20 long-term operating cost (excl. peak idle/deadhead friction)' },
      { name:'Waymo One (Gen 6)', opCost:'~$0.30 / mi est. at scale*', riderFare:'$1.50 – $2.50 / mi', driverShare:'0% (uncrewed)', note:'Gen 6 cuts hardware BoM >50% (13 cam, 4 LiDAR, 6 radar on Zeekr & Hyundai Ioniq 5)' },
      { name:'UberX (Human Driver)', opCost:'$0.69+ / mi floor (labor)', riderFare:'$1.50 – $3.00+ / mi (+ surge)', driverShare:'~60% – 70%+ of fare', note:'Q3 2026: $29.5B Mobility bookings; ~25.5% take rate (optically lower on UK $1.1B shift)' }
    ],
    trapNote:'Provenance of the “23%” figure: This is NOT an Uber-commissioned study or audited report — it comes from an independent unit-economics model shared on X by analyst @m0xt_ and amplified by Gary Black (The Future Fund), a known skeptic of Tesla bull robotaxi math. We show it purely to illustrate that ride-hailing involves more than the car itself (depots, cleaning, insurance, deadhead miles, charging, teleops & 3 a.m. downtime). Still, it is far too early to know how the chips fall: Tesla excels at cost-cutting & scale, builds an ultra-efficient vehicle, owns the best Supercharger network, could eventually use Optimus humanoid robots to clean Cybercabs — AND owns its own insurance arm (Tesla Insurance), meaning insuring safer Cybercabs could cost far less.',
    usaVsEurope: [
      {
        market:'United States',
        flag:'🇺🇸',
        risk:'High Long-Term Disruption Risk',
        color:'#d98a0b',
        whyYes:'Permissive state frameworks (TX, FL, AZ, NV) allow fast L4 scaling; human labor eats 60–70% of Uber fares; Cybercab targets <$30k BoM; Waymo is already splitting off from Uber to push its own app.',
        whyNot:'Uber keeps asset-light flexibility (partners: Rivian D2 2028, Lucid/Nuro, WeRide, Avride) to absorb peak Friday-night demand without owning depreciating cars, depots, or tail-risk insurance.'
      },
      {
        market:'Europe',
        flag:'🇪🇺',
        risk:'Low Near-Term / Slow Disruption',
        color:'#0a80d0',
        whyYes:'High driver wages + labor protections could eventually make autonomous unit economics attractive once approved — IF cities allow fleet scaling.',
        whyNot:'15 Dec EU vote cleared Level 2 Assisted Driving (TAD) ONLY — zero EU-wide L4 Robotaxi permit. Strict municipal taxi/VTC caps (Paris, Berlin, Munich, London TfL) and the EU Platform Work Directive (Dec 2, 2026 deadline) lock down algorithmic control and local permits.'
      }
    ],
    waymoFinance: {
      round:'$16B equity round at $126B valuation (Feb 2026) + $5B non-recourse debt (Oct 2026)',
      otherBetsQ3:'Alphabet Q3 2026 Other Bets: $372M revenue · ~$2.0B operating loss (heavy expansion spend)',
      gen6:'Gen 6 cuts total sensor count ~42% (13 cameras at 17 MP, 4 LiDAR, 6 radar) · Hyundai Ioniq 5 (up to 50k) + Zeekr (“Ojai”)'
    }
  },

  // ---------- Own a Car vs Robotaxi (5-Year TCO Break-Even, 12k & 24k km/yr) ----------
  carOwnershipMath: {
    sourceNote:'USA: AAA “Your Driving Costs” 2026 (5-yr hold, $39,376 avg MSRP; fixed $8,506/yr incl. $4,422 dep., $2,098 ins., $1,184 finance, $802 tax/reg; variable $0.290/mi = $0.173 fuel/energy + $0.117 maint./tires). Europe: ADAC Autokosten 2025–2026 representative compact car (~€720/mo at 15,000 km/yr; budget car ~€450–500/mo, SUV €1,100–€1,500+/mo).',
    scenarios: [
      { market:'USA (AAA 2026 Avg)', km:12000, mi:7456, yearly:'$10,005 – $10,668', fiveYr:'$50,025 – $53,340', perKm:'$0.83 – $0.89 / km', perMi:'$1.34 – $1.43 / mi', verdict:'Already near break-even! Austin dynamic fares (~$1 base + $1–$1.25/mi) put 2nd-car replacement in play.' },
      { market:'USA (AAA 2026 Avg)', km:24000, mi:14913, yearly:'$12,831', fiveYr:'$64,155', perKm:'$0.53 / km', perMi:'$0.86 / mi', verdict:'Needs ~$0.86/mi total fare (below today’s pilots & Waymo). Small sedan ($9,259/yr) needs ~$0.62/mi; pickup ($16,449/yr) ~$1.10/mi.' },
      { market:'Europe (ADAC Compact*)', km:12000, mi:7456, yearly:'~€7,858', fiveYr:'~€39,290', perKm:'~€0.65 / km', perMi:'—', verdict:'Well below current EU taxis/UberX (€1.50–€2.50+/km). Budget car (~€450–€500/mo) needs ~€0.45–€0.48/km.' },
      { market:'Europe (ADAC Compact*)', km:24000, mi:14913, yearly:'~€10,716', fiveYr:'~€53,580', perKm:'~€0.45 / km', perMi:'—', verdict:'Very tough bar — requires ultra-cheap L4 fleet economics + municipal approval + heavy utilization.' }
    ],
    pros: [
      'Zero depreciation, loan interest, insurance, registration, tires, or surprise repair bills',
      'No parking fees, garage space, snow-tire swaps, EV home charger install, or car washes',
      'Pay only when you ride — cash freed up for investing, travel, or housing',
      'Zero driving fatigue/stress (work, read, sleep) and zero drunk-driving risk',
      'Always ride in a maintained, modern vehicle — right-sized car for each trip (eventually)'
    ],
    cons: [
      'Wait times (ETA spikes during rush hour, rainstorms, concerts, and airports)',
      'Geofence walls — no spontaneous road trips, camping, rural cabins, or cross-country drives',
      'Car seats, strollers, pets, skis, tools, and leaving gear inside the trunk are painful or banned',
      'Dynamic surge pricing, subscription lock-in, and loss of personal control/privacy',
      'Cabin cleanliness/vandalism luck of the draw + service outages leave you stranded'
    ]
  },

  // ---------- Global Autonomy Power Rankings (Two-Track: L4 vs L2+/L3) ----------
  powerRankings: {
    l4Robotaxi: [
      { tier:'S', color:'#1b9e3f', name:'Waymo (Alphabet)', origin:'USA', fleet:'7,000+ cars', summary:'Undisputed commercial L4 leader: 15 US metros, 925k+ paid rides/wk, 420M+ rider-only miles, ~70 active remote agents globally, Gen 6 >50% cheaper, $126B valuation.' },
      { tier:'A', color:'#0a80d0', name:'Baidu Apollo Go', origin:'China', fleet:'Large CN fleet', summary:'Global distance leader (390M+ km cumulative, ~30 cities, 350k–400k+ peak wk orders). Commercial in Dubai & Abu Dhabi; Hong Kong Airport Island driverless testing.' },
      { tier:'A', color:'#0a80d0', name:'Tesla Robotaxi', origin:'USA', fleet:'2,862 TX DMV reg.', summary:'Fastest momentum (20M+ counter, 2nd 10M in 27 days; 24/7 in 8 TX/FL cities; Cybercab). Trails Waymo in transparency, total unsupervised history (3.11M Oct report) & remote-ops disclosure.' },
      { tier:'B', color:'#f59e0b', name:'WeRide', origin:'China / Global', fleet:'2,300+ robotaxis', summary:'Widest international L4 footprint (60+ cities, 13 countries). Paid driverless in Abu Dhabi & Dubai via Uber; Grab in Singapore; Madrid L4 licence.' },
      { tier:'B', color:'#f59e0b', name:'Pony.ai', origin:'China', fleet:'2,768 robotaxis', summary:'100M+ km autonomous; Q2 robotaxi revenue +691% YoY. Commercial across Tier-1 China cities + Doha, Dubai tests & Zagreb (Verne/Uber).' },
      { tier:'B', color:'#f59e0b', name:'Zoox (Amazon)', origin:'USA', fleet:'~100+ custom', summary:'Custom bidirectional shuttle (no steering wheel). Paid Las Vegas rides since 10 Aug 2026; free SF rides; deep Amazon capital backing.' },
      { tier:'C', color:'#64748b', name:'Motional · Wayve · Nuro/Lucid · Avride · May Mobility · Mobileye Drive', origin:'Multi', fleet:'Pilot scale', summary:'Uber’s multi-partner alliance. Motional (Hyundai/Aptiv) in Las Vegas; Wayve w/ safety driver in London; Lucid Gravity + Nuro on Nvidia; Avride/May Mobility micro-transit.' },
      { tier:'D', color:'#d64541', name:'GM Cruise LLC (Exited)', origin:'USA', fleet:'Shut down', summary:'Terminated standalone commercial robotaxi operations after SF safety incidents & capital burn. Engineering folded into GM Personal Autonomous Vehicles.' }
    ],
    l2l3Consumer: [
      { tier:'S', color:'#1b9e3f', name:'Tesla FSD (Supervised)', origin:'USA', fleet:'1.74M paid users', summary:'19B+ cumulative miles, end-to-end neural AI (v14), EU TCMV 22–0 vote for TAD. Caveats: Level 2 only, HW3 retrofit lawsuit risk, NHTSA PE25-012 open.' },
      { tier:'S', color:'#1b9e3f', name:'Huawei Qiankun ADS 4/5', origin:'China', fleet:'Billions of km', summary:'WEWA World Engine architecture powering HIMA partner brands (Aito, Avatr, Luxeed, Voyah). Setting urban NOA & L3/L4-pilot pace inside China.' },
      { tier:'A', color:'#0a80d0', name:'XPeng (Turing AI & VLA)', origin:'China', fleet:'Mass EV + VW deal', summary:'In-house Turing AI chip + Vision-Language-Action (VLA) model licensed to Volkswagen Group; extending to Robotaxi & IRON robotics.' },
      { tier:'A', color:'#0a80d0', name:'BYD God’s Eye (DiPilot)', origin:'China', fleet:'Millions (free OTA)', summary:'Weaponized cost curve: free OTA urban NOA down to ~$14k–$20k EVs, Xuanji A3 4nm chip, and bold Urban NOA liability backing.' },
      { tier:'A', color:'#0a80d0', name:'Momenta', origin:'China', fleet:'Tier-1 supplier', summary:'Independent “data flywheel” software brain powering SAIC, Mercedes-Benz, GM, and Grab partnerships.' },
      { tier:'B', color:'#f59e0b', name:'Rivian Autonomy Platform', origin:'USA', fleet:'R1 / R2 roadmap', summary:'Custom 5nm RAP1 chip (ACM3: 1,600 TOPS), LiDAR coming 2027, Point-to-Point early access Dec 2026, plus D2 robotaxi exclusively for Uber (2028)!' },
      { tier:'B', color:'#f59e0b', name:'GM Super Cruise', origin:'USA', fleet:'~750k vehicles', summary:'1 billion hands-free miles crossed! Expanding to Silverado/Bolt; “eyes-off” Cadillac Escalade IQ targeted for 2028 using folded Cruise team.' },
      { tier:'B', color:'#f59e0b', name:'Mercedes-Benz Drive Pilot', origin:'Germany', fleet:'Luxury L3 niche', summary:'True SAE Level 3 (Mercedes takes legal liability) upgraded to 95 km/h (59 mph) on German motorways — narrow geofence & traffic rules.' },
      { tier:'B', color:'#f59e0b', name:'NVIDIA DRIVE Thor & Mobileye', origin:'USA / Israel', fleet:'Industry silicon', summary:'NVIDIA Thor/Hyperion powers Stellantis, Lucid, Nuro, May Mobility & Avride. Mobileye spans SuperVision (L2+), Chauffeur (L3) & Drive (L4).' },
      { tier:'C', color:'#64748b', name:'Ford BlueCruise 1.5', origin:'USA', fleet:'Mainstream L2', summary:'Reliable highway hands-free w/ Auto Lane Change, strictly eyes-on Level 2 (no urban point-to-point yet).' },
      { tier:'C', color:'#64748b', name:'BMW (Dropped L3)', origin:'Germany', fleet:'L2++ pivot', summary:'Discontinued Personal Pilot L3 due to high LiDAR cost & low uptake; pivoted to hands-off/eyes-on Motorway Assistant (up to 130 km/h).' }
    ]
  },

  // ---------- 4-way explainer: FSD vs Robotaxi vs Cybercab ----------
  productMatrix: [
    {
      name:'FSD (Supervised)',
      category:'Consumer Software (Level 2)',
      color:'#0a80d0',
      driver:'Required (human legally responsible)',
      hardware:'Customer cars (HW3/AI3 Lite, HW4/AI4 full)',
      steering:'Yes — steering wheel & pedals',
      price:'$99/mo subscription ($49/mo w/ EAP); $8k purchase ended 14 Feb 2026',
      where:'US, Canada, Mexico, PR, China (limited), S. Korea, Australia, NZ; EU voted yes Dec 15'
    },
    {
      name:'FSD (Unsupervised)',
      category:'Autonomous Driving Stack (L4)',
      color:'#1b9e3f',
      driver:'None — zero human oversight in vehicle',
      hardware:'AI4/HW4 Model Y & Cybercab (HW3 needs upgrade)',
      steering:'Optional (hardware-dependent)',
      price:'Bundled into Robotaxi fares or $299/mo Cybercab sub',
      where:'Geofenced US zones (TX & FL); customer-car Unsupervised targeted Q2 2027 (V15)'
    },
    {
      name:'Robotaxi',
      category:'Commercial Ride-Hailing Service',
      color:'#8b5cf6',
      driver:'No safety monitor in 8 TX/FL cities; monitor in SF',
      hardware:'Mix of Model Ys and purpose-built Cybercabs',
      steering:'Mixed (Model Y has wheel; Cybercab does not)',
      price:'Per-ride app fare (debuted at $4.20 flat in Jun 2025)',
      where:'Austin, Dallas, Houston, Fort Worth, San Antonio, Miami, Orlando, Tampa (+ SF supervised)'
    },
    {
      name:'Cybercab',
      category:'Purpose-Built Vehicle (2-Seater)',
      color:'#f59e0b',
      driver:'None — passenger only (touchscreen joystick for positioning)',
      hardware:'Dedicated butterfly-door coupe, inductive charging, Giga TX',
      steering:'No steering wheel, no pedals, no side mirrors',
      price:'$29,990 purchase + mandatory $299/mo Autonomy sub (geofenced, personal use only)',
      where:'Austin & Dallas (+ Miami debut Dec 2026); 1st private delivery 23 Dec 2026'
    }
  ],

  // ---------- FSD software history (2016–2026) ----------
  fsdHistory: [
    { date:'Oct 2016', ver:'HW2 Announcement', title:'"All cars have self-driving hardware"', note:'Tesla announces Hardware 2 sensors (8 cameras) and sells FSD as a $3,000 add-on atop Enhanced Autopilot ($5,000).' },
    { date:'Oct 2020', ver:'FSD Beta v8', title:'First city-street FSD Beta', note:'Released to select Early Access testers. Legacy modular stack: HydraNet perception + ~300,000 lines of C++ rules.' },
    { date:'Jul 2021', ver:'FSD Beta v9', title:'Tesla Vision (radar removed)', note:'Drops radar hardware in new builds in favor of cameras + occupancy networks; revamped 3D driving visualization.' },
    { date:'Sep 2021', ver:'FSD Beta v10', title:'"Download Beta" & Safety Score', note:'Opens beta access to everyday owners scoring high on driving safety. Expands to Canada in early 2022.' },
    { date:'Nov 2022', ver:'FSD Beta v11', title:'Single unified stack', note:'Merges separate highway Autopilot code and city-street FSD code into one unified software stack.' },
    { date:'Jan 2024', ver:'FSD v12', title:'End-to-End Neural Network', note:'Replaces 300k+ lines of C++ control code with video-in, controls-out AI. Rebranded FSD (Supervised); price cut to $8k / $99/mo in Apr 2024.' },
    { date:'Late 2024', ver:'FSD v13', title:'Native AI4 (HW4) 36 Hz inputs', note:'Unlocks full-resolution camera processing, unpark/reverse/parking lot handling, and lower nighttime/wet disengagements.' },
    { date:'Oct 2025', ver:'FSD v14', title:'Massive scaling & Robotaxi merge', note:'Scales neural parameters (~5–10B), merges Robotaxi features, adds in-car FSD Stats logging, and runs v14 Lite on older HW3.' },
    { date:'Feb 2026', ver:'Subscription-Only', title:'End of outright FSD purchase', note:'14 Feb 2026: North America discontinues the $8,000 one-time purchase option. Standard price becomes $99/mo ($49/mo EAP).' },
    { date:'Dec 2026', ver:'EU Vote & V15 path', title:'EU backs TAD; 19B+ miles', note:'15 Dec: EU member states vote 22–0 to approve Tesla Assisted Driving (TAD). Fleet crosses 19B+ cumulative FSD miles.' }
  ],

  // ---------- FSD U.S. pricing history (2016–2026) ----------
  fsdPricing: [
    { d:'2016-10', label:'Oct 2016', buy:3000, sub:null, note:'Add-on atop $5,000 Enhanced Autopilot' },
    { d:'2019-04', label:'Apr 2019', buy:5000, sub:null, note:'Standalone FSD package introduced' },
    { d:'2019-05', label:'May 2019', buy:6000, sub:null, note:'First incremental hike' },
    { d:'2019-08', label:'Aug 2019', buy:7000, sub:null, note:'Pre-Beta increase' },
    { d:'2020-07', label:'Jul 2020', buy:8000, sub:null, note:'Pre-FSD Beta v8 hike' },
    { d:'2020-10', label:'Oct 2020', buy:10000, sub:null, note:'FSD Beta v8 launch' },
    { d:'2021-07', label:'Jul 2021', buy:10000, sub:199, note:'Monthly subscription launches ($199/mo; $99 w/ EAP)' },
    { d:'2022-01', label:'Jan 2022', buy:12000, sub:199, note:'Expansion of Beta v10' },
    { d:'2022-09', label:'Sep 2022', buy:15000, sub:199, note:'All-time peak outright price' },
    { d:'2023-09', label:'Sep 2023', buy:12000, sub:199, note:'20% cut amid EV demand cooling' },
    { d:'2024-04', label:'Apr 2024', buy:8000, sub:99, note:'Slashed alongside v12 end-to-end & trials' },
    { d:'2026-01', label:'Jan 2026', buy:8000, sub:99, note:'EAP owners cut to $49/mo (29 Jan 2026)' },
    { d:'2026-02', label:'Feb 2026', buy:null, sub:99, note:'14 Feb: Outright purchase discontinued in NA; SaaS only' },
    { d:'2026-12', label:'Dec 2026', buy:null, sub:99, note:'FSD Supervised $99/mo · Cybercab Autonomy sub $299/mo' }
  ],

  // ---------- FSD adoption & take rate ----------
  fsdTakeRate: {
    paidUsers: [
      { q:'Q4 2025', users:1.10, fleetPct:12.4, note:'First official disclosure (~8.9M cumulative deliveries)' },
      { q:'Q1 2026', users:1.28, fleetPct:null, note:'Shift to subscription-only begins 14 Feb 2026' },
      { q:'Q2 2026', users:1.48, fleetPct:null, note:'+56% YoY; 55%+ NA new-delivery attach' },
      { q:'Q3 2026', users:1.74, fleetPct:null, note:'+67% YoY; over half on monthly sub; 75%+ NA attach incl. trials' }
    ],
    naAttach: [
      { q:'Q2 2026', pct:55, note:'New NA deliveries with FSD package/sub (includes trials)' },
      { q:'Q3 2026', pct:75, note:'New NA deliveries incl. complimentary 1-month trial' }
    ],
    caveat:'Wall Street watches 3-to-6-month retention closely because Tesla confirmed the Q3 2026 75%+ North American attach rate includes owners inside their free first-month trial.'
  },

  // ---------- FSD annual miles driven (2021–2026) ----------
  fsdAnnualMiles: [
    { year:'2021', mi:6, era:'v8 – v10', label:'6 M' },
    { year:'2022', mi:80, era:'v10 – v11', label:'80 M' },
    { year:'2023', mi:670, era:'v11', label:'670 M' },
    { year:'2024', mi:2250, era:'v12 (E2E)', label:'2.25 B' },
    { year:'2025', mi:4250, era:'v13 – v14', label:'4.25 B' },
    { year:'2026*', mi:11750, era:'v14 ramp', label:'~11.75 B+*' }
  ],
  fsdAnnualNote:'*2026 YTD implied (~19B+ Dec 2026 cumulative minus ~7.25B end-2025). Tesla does NOT publish an official cumulative mileage split by individual software version.',

  // ---------- Crowdsourced per-version performance (teslafsdtracker.com) ----------
  fsdVersionStats: [
    { ver:'FSD v12', arch:'First end-to-end neural network (replaces C++ rules)', miCritAll:'150 – 300', miCritCity:'120 – 170', note:'Rapid mass scale-up after $99/mo sub & trials' },
    { ver:'FSD v13', arch:'Native AI4 36 Hz inputs & parking suite', miCritAll:'400 – 500+', miCritCity:'200+', note:'Smoother city turns, wet/night improvements' },
    { ver:'FSD v14', arch:'Scaled params (5–10B), MLIR compiler, Robotaxi merge', miCritAll:'1,500 – 2,000', miCritCity:'800+', note:'~76%+ of tester drives with zero critical disengagement' }
  ],
  fsdVersionCaveat:'Crowdsourced honor-system data from teslafsdtracker.com — NOT official Tesla telemetry. Sample sizes and user definitions of "critical" disengagement vary.',

  // ---------- Safety & accident data ----------
  fsdSafety: {
    majorCollisionMiles: [
      { label:'FSD (Supervised) engaged', miles:6006200, color:'#1b9e3f', note:'1,579 major collisions over 9.48B rolling 12-mo miles' },
      { label:'Manual Tesla (Active Safety ON)', miles:2031221, color:'#0a80d0', note:'~3× worse than FSD figure per Tesla' },
      { label:'Older Tesla (Active Safety OFF)', miles:845915, color:'#f59e0b', note:'Pre-active-safety baseline' },
      { label:'U.S. Average Driver (est.)', miles:660164, color:'#d64541', note:'~9× fewer miles between airbag crashes vs FSD' }
    ],
    minorCollisionMiles: [
      { label:'FSD (Supervised) engaged', miles:1760823, color:'#1b9e3f' },
      { label:'Manual Tesla (Active Safety ON)', miles:685390, color:'#0a80d0' }
    ],
    nhtsaSgo: [
      { metric:'Cumulative Tesla L2 SGO filings', value:'2,700+', note:'Reports filed since SGO 2021-01 inception (30-second rule)' },
      { metric:'Tesla SGO reports in 2025 alone', value:'1,043', note:'Accelerating monthly pace in 2026 (230–260+ peak months)' },
      { metric:'SGO-listed fatalities (mid-2026)', value:'56+', note:'Highest alleged severity; independent TeslaDeaths lists 90+ Autopilot-involved' },
      { metric:'Active ODI probe PE25-012', value:'Open', note:'Opened late 2025: red-light violations & opposing-lane driving on FSD' }
    ],
    robotaxiReport: {
      window:'22 Jan – 18 Oct 2026',
      miles:'3,112,541',
      austinShare:'68% (2.12 M mi)',
      stats:'0 injuries · 0 airbag deployments · 0 pedestrian/cyclist hits in primary-contact crashes',
      caveat:'Excludes edge cases such as a third-party pushing another car into a stopped Robotaxi and a pothole rider injury claim.'
    },
    biasNote:'Two crucial caveats: (1) Operational bias — FSD (Supervised) skews toward highways, good weather, and attentive drivers. (2) Saved-by-driver bias — whenever FSD makes a mistake but the human intervenes in time, NO accident is logged (crash reports count unrecovered crashes, not AI mistakes). And strategically, FSD (Supervised) is like a PHEV: useful and worth praising, yet never the end goal — without widely approved Level 5, it is only a tiny consolation prize.'
  },

  // ---------- Robotaxi birth & growth timeline (Jun 2025 – Dec 2026) ----------
  robotaxiTimeline: [
    { d:'22 Jun 2025', city:'Austin, TX', title:'Birth of Tesla Robotaxi', note:'Invite-only launch using Model Ys with front-seat safety monitors and $4.20 flat fares.' },
    { d:'22 Jan 2026', city:'Austin, TX', title:'Unsupervised reporting begins', note:'Start of Tesla’s official Robotaxi Safety Report tracking zero-monitor miles.' },
    { d:'Feb 2026', city:'Giga Texas', title:'First production-intent Cybercab', note:'First steering-wheel-free, pedal-free Cybercab rolls off the Giga Texas line.' },
    { d:'18 Apr 2026', city:'Dallas & Houston, TX', title:'First expansion beyond Austin', note:'Dual Texas launch rolling out unsupervised from day one.' },
    { d:'3 Jul 2026', city:'Miami, FL', title:'First state outside Texas', note:'Florida expansion begins with Miami service.' },
    { d:'21 Jul 2026', city:'Orlando & Tampa, FL', title:'Dual Florida launch', note:'Brings Florida footprint to 3 major metro areas.' },
    { d:'Sep 2026', city:'Austin, TX', title:'Cybercab enters public fleet', note:'Purpose-built 2-seaters begin carrying public riders alongside Model Ys.' },
    { d:'2 Nov 2026', city:'Fort Worth, TX', title:'City #7 online', note:'143 sq mi DFW west expansion.' },
    { d:'9 Nov 2026', city:'San Antonio, TX', title:'City #8 online', note:'~274 sq mi posted map (Electrek noted partial app coverage in Austin tests).' },
    { d:'11 Nov 2026', city:'All 8 cities', title:'24/7 service upgrade', note:'Expands from 6 am–2 am to round-the-clock operations across 1,300+ sq mi combined.' },
    { d:'2 Dec 2026', city:'Fleet-wide', title:'10 million autonomous miles', note:'Took ~10 months from Jan 22 reporting start to cross first 10M miles.' },
    { d:'23 Dec 2026', city:'Austin, TX', title:'First private Cybercab delivery', note:'$29,990 gold Cybercab self-delivers from Giga Texas; mandatory $299/mo sub.' },
    { d:'30 Dec 2026', city:'Fleet-wide', title:'20 million autonomous miles', note:'Second 10M miles added in just 27 days (~380k mi/day pace ≈ 2.66M mi/week).' }
  ],

  // ---------- Robotaxi cumulative miles hockey stick ----------
  robotaxiMilesGrowth: [
    { d:'2026-01-22', m:0, label:'0' },
    { d:'2026-09-30', m:2.0, label:'2.0 M' },
    { d:'2026-10-18', m:3.11, label:'3.11 M' },
    { d:'2026-12-02', m:10.0, label:'10 M' },
    { d:'2026-12-27', m:19.0, label:'19 M' },
    { d:'2026-12-30', m:20.0, label:'20 M' }
  ],

  // ---------- Fleet size & city footprints (Dec 2026) ----------
  robotaxiFleetStats: {
    txDmvTotal:2862,
    txCybercab:2128,
    txModelY:734,
    austinEst:'900 – 1,120',
    zones: [
      { city:'San Francisco Bay Area', state:'CA', area:1098, mode:'Supervised (CA DMV)', note:'Human safety driver required' },
      { city:'Austin', state:'TX', area:690, mode:'Unsupervised (Model Y + Cybercab)', note:'+56% Dec expansion to suburbs' },
      { city:'San Antonio', state:'TX', area:274, mode:'Unsupervised (Model Y)', note:'Launched 9 Nov 2026' },
      { city:'Houston', state:'TX', area:254, mode:'Unsupervised (Model Y)', note:'Expanded Oct 2026 from 25 sq mi' },
      { city:'Fort Worth', state:'TX', area:143, mode:'Unsupervised (Model Y)', note:'Launched 2 Nov 2026' },
      { city:'Miami', state:'FL', area:125, mode:'Unsupervised (Model Y + Cybercab)', note:'+110% Dec expansion incl. Miami Beach' },
      { city:'Dallas', state:'TX', area:81, mode:'Unsupervised (Model Y + Cybercab)', note:'Launched 18 Apr 2026' },
      { city:'Orlando', state:'FL', area:26.2, mode:'Unsupervised (Model Y)', note:'Launched 21 Jul 2026' },
      { city:'Tampa', state:'FL', area:23.6, mode:'Unsupervised (Model Y)', note:'Launched 21 Jul 2026' }
    ]
  },

  // ---------- Weekly scale comparison (US VMT, avg driver, FSD, Waymo, Tesla RT, Uber) ----------
  weeklyComparison: {
    usTotalWeeklyMiles:66000, // in millions = 66B mi/week (FHWA ~64-68B/wk; ~3.2-3.3T/yr)
    avgDriverWeeklyMiles:258, // BTS/NHTS ~255-260 mi/wk (~13,300-13,600/yr)
    rows: [
      { name:'All U.S. Road Traffic (FHWA)', weeklyMilesM:66000, display:'~64–68 B mi/wk', driversEq:'~255 M drivers', pctUS:'100%', color:'#64748b', note:'~3.2–3.3 trillion vehicle miles per year (245B Feb – 298B Jul 2026)' },
      { name:'Tesla FSD (Supervised, L2)*', weeklyMilesM:315, display:'~315 M mi/wk', driversEq:'~1.22 M drivers', pctUS:'~0.48%*', color:'#0a80d0', note:'Human at the wheel; ~45M mi/day global pace Dec 2026 (*global, not US-only)' },
      { name:'Waymo Driver (L4 Rider-Only)', weeklyMilesM:7.0, display:'7.0 M+ mi/wk', driversEq:'~27,100 drivers', pctUS:'~0.011%', color:'#1b9e3f', note:'925,000+ paid rides/week · 420M+ total · 15 U.S. metros · 7,000+ vehicles' },
      { name:'Tesla Robotaxi (Live Counter)', weeklyMilesM:2.66, display:'~2.66 M mi/wk', driversEq:'~10,300 drivers', pctUS:'~0.004%', color:'#f59e0b', note:'~380k mi/day late Dec pace (mixed/counter scope; official report was 3.11M to 18 Oct)' }
    ],
    uberCompare: [
      { label:'Uber Global Trips (Q3 2026)', val:'~308–312 M / wk', sub:'4.06B trips/qtr (~44M/day) — Mobility + Delivery combined; avg ~5.2 mi global / 6–7 mi US trip' },
      { label:'Waymo Paid Rides (Dec 2026)', val:'925,000+ / wk', sub:'~0.30% of Uber’s combined global weekly trips (~30 min of Uber’s total platform volume)' },
      { label:'Baidu Apollo Go (2026 Peak)', val:'~350k–400k+ / wk', sub:'~30 cities · 390M+ total km (late 2026 press/reports)' }
    ]
  },

  // ---------- 2027 Expansion Outlook ----------
  expansions2027: [
    {
      region:'United States',
      flag:'🇺🇸',
      status:'Scaling fast',
      color:'#1b9e3f',
      fsd:'Live nationwide (FSD Supervised v14; v15 Unsupervised for owners targeted Q2 2027)',
      robotaxi:'Named next: Phoenix, Las Vegas (NV approval Aug 2026), Jacksonville. Meanwhile Waymo targets 17+ additional cities incl. DC, NYC, Boston, Chicago, Seattle.'
    },
    {
      region:'Europe',
      flag:'🇪🇺',
      status:'EU Vote Passed',
      color:'#0a80d0',
      fsd:'15 Dec 2026: EU TCMV voted 22–0 (1 abst., 4 absent) for Tesla Assisted Driving (TAD). Formal Commission decision expected Jan 2027, OTA rollout ~€99/mo across 27 states.',
      robotaxi:'Separate UNECE/type-approval hurdles keep driverless Robotaxis behind the US. Cybercab EU tour builds awareness; UK, Norway & Switzerland not yet approved.'
    },
    {
      region:'UAE & Middle East',
      flag:'🇦🇪',
      status:'High Priority',
      color:'#f59e0b',
      fsd:'Saudi Arabia became the first GCC/Middle East market to approve FSD (Supervised); UAE is widely viewed as the next regional target.',
      robotaxi:'Abu Dhabi (SAVI cluster) & Dubai already host paid WeRide and Baidu Apollo Go rides on Uber — strong smart-city demand awaits Tesla robotaxi approval.'
    },
    {
      region:'China',
      flag:'🇨🇳',
      status:'Partial / Guarded',
      color:'#8b5cf6',
      fsd:'Localized limited build confirmed May 2026 (64,000 CNY) using Baidu mapping & local data compliance; branded Intelligent Assisted Driving.',
      robotaxi:'Strict foreign-entity rules limit Tesla Robotaxi. Domestic giants (Apollo Go, WeRide, Pony.ai, Xpeng, Huawei) lead the local market.'
    }
  ],

  // ---------- robotaxi cities (global map — preserved & updated Dec 2026) ----------
  statuses: {
    paid:    { label:'Driverless, open to the public', color:'#1b9e3f' },
    limited: { label:'Driverless, restricted (invite, waitlist, free, staff)', color:'#e8a317' },
    driver:  { label:'Safety driver or monitor on board', color:'#0a80d0' },
    next:    { label:'Announced / coming next', color:'#8a96a6' }
  },
  operators: ['Waymo','Tesla','Zoox','Apollo Go','Pony.ai','WeRide','Wayve','Other'],
  cities: [
    // ---- United States ----
    { n:'Phoenix', c:'United States', lat:33.45, lon:-112.07, rows:[
      ['Waymo','paid','2020','Waymo; MapAtlas tracker'], ['Tesla','next','','Named as coming in Tesla’s Robotaxi Safety Report, 21 Oct 2026; 2027 target market'] ] },
    { n:'San Francisco Bay Area', c:'United States', lat:37.62, lon:-122.2, rows:[
      ['Waymo','paid','Jun 2024 (open to all)','Waymo; waymo.com/updates'],
      ['Tesla','driver','','Human safety driver required (CA DMV testing permit); 1,098 sq mi zone'],
      ['Zoox','limited','','Free rides, no fare yet (Zoox, 2026)'],
      ['Other','next','2026/27','Nuro / Lucid / Uber partnership testing'] ] },
    { n:'Los Angeles', c:'United States', lat:34.05, lon:-118.24, rows:[ ['Waymo','paid','Nov 2024','Waymo; waymo.com/updates'] ] },
    { n:'Austin', c:'United States', lat:30.27, lon:-97.74, rows:[
      ['Waymo','paid','Mar 2025 (via Uber)','Waymo; waymo.com/updates'],
      ['Tesla','paid','Jun 22, 2025 launch · Unsupervised Jan 2026','Largest Tesla hub; Cybercabs joined Sep 2026; zone expanded +56% to ~690 sq mi; est. 900–1,120 cars; 1st private Cybercab delivery 23 Dec 2026'],
      ['Zoox','limited','2026','Employees, friends and family only'] ] },
    { n:'Atlanta', c:'United States', lat:33.75, lon:-84.39, rows:[ ['Waymo','paid','Jun 2025 (via Uber)','Waymo; waymo.com/updates'] ] },
    { n:'Miami', c:'United States', lat:25.76, lon:-80.19, rows:[
      ['Waymo','paid','22 Jan 2026','CNBC / Waymo'],
      ['Tesla','paid','3 Jul 2026','Unsupervised Model Y + Cybercab debut Dec 2026; zone expanded +110% to ~125 sq mi incl. Miami Beach & Doral (note: some sources report mixed/early monitor transition)'],
      ['Zoox','limited','23 Apr 2026','Employees, friends and family only'] ] },
    { n:'Orlando', c:'United States', lat:28.54, lon:-81.38, rows:[
      ['Waymo','paid','Apr 2026','Waymo'],
      ['Tesla','paid','21 Jul 2026','Unsupervised Model Y, 26.2 sq mi (Robotaxi Tracker / Tesla)'] ] },
    { n:'Tampa', c:'United States', lat:27.95, lon:-82.46, rows:[
      ['Waymo','paid','Late 2026','Waymo (15 active US metros)'],
      ['Tesla','paid','21 Jul 2026','Unsupervised Model Y, 23.6 sq mi (Robotaxi Tracker / Tesla)'] ] },
    { n:'Nashville', c:'United States', lat:36.16, lon:-86.78, rows:[ ['Waymo','paid','Jun 2026 (via Lyft)','Waymo'] ] },
    { n:'Dallas', c:'United States', lat:32.78, lon:-96.8, rows:[
      ['Waymo','paid','Aug 2026','Waymo'],
      ['Tesla','paid','18 Apr 2026','Unsupervised day one; Model Y + Cybercab, 81 sq mi'] ] },
    { n:'Houston', c:'United States', lat:29.76, lon:-95.37, rows:[
      ['Waymo','paid','Aug 2026','Waymo'],
      ['Tesla','paid','18 Apr 2026','Unsupervised day one; zone 254 sq mi (expanded Oct 2026)'] ] },
    { n:'Fort Worth', c:'United States', lat:32.75, lon:-97.33, rows:[
      ['Tesla','paid','2 Nov 2026','143 sq mi, unsupervised Model Y'] ] },
    { n:'San Antonio', c:'United States', lat:29.42, lon:-98.49, rows:[
      ['Waymo','paid','Late 2026','Waymo (15 active US metros)'],
      ['Tesla','paid','9 Nov 2026','~274 sq mi posted map'] ] },
    { n:'Las Vegas', c:'United States', lat:36.17, lon:-115.14, rows:[
      ['Zoox','paid','10 Aug 2026','First paid Zoox rides (Las Vegas Sun)'],
      ['Waymo','paid','Late 2026','Waymo (15 active US metros)'],
      ['Tesla','next','','Nevada approval obtained Aug 2026; 2027 target'] ] },
    { n:'Denver', c:'United States', lat:39.74, lon:-104.99, rows:[ ['Waymo','paid','Late 2026','Waymo (15 active US metros)'] ] },
    { n:'San Diego', c:'United States', lat:32.72, lon:-117.16, rows:[ ['Waymo','paid','Late 2026','Waymo (15 active US metros)'] ] },
    { n:'Jacksonville', c:'United States', lat:30.33, lon:-81.66, rows:[ ['Tesla','next','','Named as coming in Tesla’s Robotaxi Safety Report, 21 Oct 2026'] ] },
    { n:'Washington, DC', c:'United States', lat:38.91, lon:-77.04, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Baltimore', c:'United States', lat:39.29, lon:-76.61, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Philadelphia', c:'United States', lat:39.95, lon:-75.17, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'New York', c:'United States', lat:40.71, lon:-74.01, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Boston', c:'United States', lat:42.36, lon:-71.06, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Pittsburgh', c:'United States', lat:40.44, lon:-79.99, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Charlotte', c:'United States', lat:35.23, lon:-80.84, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Detroit', c:'United States', lat:42.33, lon:-83.05, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Chicago', c:'United States', lat:41.88, lon:-87.63, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Minneapolis', c:'United States', lat:44.98, lon:-93.27, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'St. Louis', c:'United States', lat:38.63, lon:-90.2, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'New Orleans', c:'United States', lat:29.95, lon:-90.07, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Portland', c:'United States', lat:45.52, lon:-122.68, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Sacramento', c:'United States', lat:38.58, lon:-121.49, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Seattle', c:'United States', lat:47.61, lon:-122.33, rows:[ ['Waymo','next','','waymo.com/updates "Up next"'] ] },
    { n:'Toronto', c:'Canada', lat:43.65, lon:-79.38, rows:[ ['Waymo','next','','Waymo blog post "Hello Toronto!", Oct 2026'] ] },
    // ---- China ----
    { n:'Beijing', c:'China', lat:39.9, lon:116.4, rows:[ ['Pony.ai','paid','Feb 2025','MapAtlas tracker'], ['WeRide','paid','Feb 2025','MapAtlas tracker'] ] },
    { n:'Shanghai (Pudong)', c:'China', lat:31.23, lon:121.5, rows:[ ['Pony.ai','paid','Aug 2025','MapAtlas tracker'] ] },
    { n:'Guangzhou', c:'China', lat:23.13, lon:113.26, rows:[ ['Pony.ai','paid','2025','MapAtlas tracker'], ['WeRide','paid','2025','MapAtlas tracker'] ] },
    { n:'Shenzhen', c:'China', lat:22.54, lon:114.06, rows:[ ['Pony.ai','paid','Jun 2023','MapAtlas tracker'], ['Apollo Go','paid','2025','Nanshan, Bao’an & Pingshan districts'] ] },
    { n:'Wuhan', c:'China', lat:30.59, lon:114.31, rows:[ ['Apollo Go','limited','Restarted Aug 2026','Resumed after Mar 2026 mass-stall pause'] ] },
    { n:'Hong Kong', c:'China', lat:22.31, lon:114.17, rows:[ ['Apollo Go','driver','Jul 2026','Airport Island permits (Baidu Q2 2026 release)'] ] },
    // ---- Middle East ----
    { n:'Abu Dhabi', c:'United Arab Emirates', lat:24.47, lon:54.37, rows:[ ['WeRide','paid','Nov 2025 (via Uber)','MapAtlas tracker'], ['Apollo Go','paid','Nov 2025','MapAtlas tracker'] ] },
    { n:'Dubai', c:'United Arab Emirates', lat:25.2, lon:55.27, rows:[ ['Apollo Go','paid','30 Mar 2026','Fully driverless commercial, also on Uber'], ['WeRide','paid','Mar 2026 (via Uber)','MapAtlas tracker'], ['Pony.ai','limited','Apr 2026','Driverless tests'] ] },
    { n:'Riyadh', c:'Saudi Arabia', lat:24.71, lon:46.68, rows:[ ['WeRide','driver','Oct 2025 (via Uber)','MapAtlas tracker'] ] },
    { n:'Doha', c:'Qatar', lat:25.29, lon:51.53, rows:[ ['Pony.ai','driver','Dec 2025','Paid pilot with Mowasalat'] ] },
    // ---- Asia / Pacific ----
    { n:'Singapore', c:'Singapore', lat:1.35, lon:103.82, rows:[ ['WeRide','driver','Apr 2026 (Grab)','Punggol routes'], ['Pony.ai','driver','Apr 2026 (ComfortDelGro)','Punggol; Zig app'] ] },
    { n:'Seoul', c:'South Korea', lat:37.57, lon:126.98, rows:[ ['Other','driver','','SWM on Kakao T, Gangnam late-night'] ] },
    { n:'Yokohama', c:'Japan', lat:35.45, lon:139.64, rows:[ ['Other','driver','Oct–Dec 2026','Nissan trial in Minato Mirai, 10 cars'] ] },
    { n:'Tokyo', c:'Japan', lat:35.68, lon:139.69, rows:[ ['Waymo','next','2027','waymo.com/updates "Up next"'] ] },
    // ---- Europe ----
    { n:'London', c:'United Kingdom', lat:51.51, lon:-0.13, rows:[ ['Wayve','driver','3 Sep 2026 (via Uber)','Safety driver, <20 cars'], ['Apollo Go','driver','2026','Open-road testing w/ Uber & Lyft'], ['Waymo','next','2027','waymo.com/updates "Up next"'] ] },
    { n:'Hamburg', c:'Germany', lat:53.55, lon:9.99, rows:[ ['Other','driver','15 Jul 2026','MOIA (VW) test shuttle'] ] },
    { n:'Darmstadt / Langen', c:'Germany', lat:49.87, lon:8.65, rows:[ ['Other','driver','2026','KIRA (RMV / DB) test shuttle'] ] },
    { n:'Zagreb', c:'Croatia', lat:45.81, lon:15.98, rows:[ ['Pony.ai','limited','Sep 2026','Verne + Pony.ai + Uber, 22 km route'] ] },
    { n:'Madrid', c:'Spain', lat:40.42, lon:-3.7, rows:[ ['WeRide','next','H1 2027','Spain’s first L4 robotaxi licence'], ['Waymo','next','','Waymo blog "¡Llegamos a Madrid!", Oct 2026'] ] }
  ],

  // ---------- Tesla FSD (Supervised): countries outside EU ----------
  fsdOther: [
    { n:'United States', iso:'US', s:'avail', note:'North America runs V14 build; subscription-only ($99/mo) since 14 Feb 2026' },
    { n:'Canada', iso:'CA', s:'avail', note:'Subscription-only ($99/mo) since 14 Feb 2026' },
    { n:'Mexico', iso:'MX', s:'avail', note:'' },
    { n:'Puerto Rico', iso:'PR', s:'avail', note:'US territory' },
    { n:'China', iso:'CN', s:'avail', note:'Confirmed 21 May 2026; localized limited build (64,000 CNY); Baidu mapping' },
    { n:'South Korea', iso:'KR', s:'avail', note:'' },
    { n:'Australia', iso:'AU', s:'avail', note:'' },
    { n:'New Zealand', iso:'NZ', s:'avail', note:'' },
    { n:'Saudi Arabia', iso:'SA', s:'avail', note:'First GCC/Middle East market approved for FSD (Supervised) in late 2026' },
    { n:'Norway', iso:'NO', s:'none', note:'Non-EU. Monitoring EU TCMV Dec 15 approval for UN R171 alignment' },
    { n:'Switzerland', iso:'CH', s:'none', note:'FEDRO: Tesla has not filed a national application as of late 2026' }
  ],
  fsdOtherSource: { label:'Basenor (Oct–Dec 2026), Tesla Newswire, Engadget, TechNode', url:'https://www.basenor.com/blogs/news/tesla-fsd-supervised-now-live-in-17-countries-across-4-continents', tier:'T' },

  // Cumulative FSD (Supervised) milestones
  fsdMilestones: [
    { d:'2024-04-06', b:1.0 },
    { d:'2024-10-23', b:2.0 },
    { d:'2025-12-28', b:7.0, ap:true },
    { d:'2026-02-18', b:8.0 },
    { d:'2026-04-05', b:9.0, ap:true },
    { d:'2026-05-03', b:10.0 },
    { d:'2026-08-03', b:13.0 },
    { d:'2026-08-27', b:14.0 },
    { d:'2026-09-29', b:15.0 },
    { d:'2026-11-02', b:17.0 },
    { d:'2026-12-18', b:19.0, ap:true }
  ],
  fsdMilesSource: { label:'Tesla FSD (Supervised) Vehicle Safety Report via Drive Tesla Canada, Basenor, Teslarati', url:'https://driveteslacanada.ca/news/tesla-fsd-surpasses-17-billion-miles-driven/', tier:'C' },

  // ---------- company comparison ----------
  companies: [
    { n:'Waymo (Alphabet)', where:'15 U.S. metros active (late Dec 2026); 17+ next incl. London, Tokyo, Madrid, Toronto',
      fleet:'7,000+ driverless vehicles (end-2026)', rides:'925,000+ paid rides/week (late Dec 2026, up from 500k in Apr)',
      miles:'420M+ cumulative rider-only miles · 7M+ mi/week (over half driven in 2026)',
      other:'LiDAR + radar + camera + HD maps. $16B+ equity/debt financing heading into 2027. Partners with Uber in Austin/Atlanta & Lyft in Nashville.',
      tier:'P/C', src:'Waymo Safety Impact hub, Seeking Alpha, EV Wire (Dec 2026)', url:'https://waymo.com/safety/impact/' },
    { n:'Tesla Robotaxi', where:'8 TX/FL cities (Austin, Dallas, Houston, Fort Worth, San Antonio, Miami, Orlando, Tampa) + SF (supervised). Next: Phoenix, Las Vegas, Jacksonville',
      fleet:'2,862 registered in Texas DMV (2,128 Cybercab + 734 Model Y); Florida not publicly itemized', rides:'Not disclosed · 24/7 since 11 Nov 2026',
      miles:'20M+ live counter (30 Dec 2026; 2nd 10M in 27 days) · Official safety report: 3.11M purely unsupervised miles (Jan 22–Oct 18)',
      other:'Vision-only AI + end-to-end neural net. First private Cybercab self-delivery 23 Dec 2026 ($29,990 + $299/mo sub).',
      tier:'P/C', src:'TxDMV Registry, Tesla Robotaxi Safety Report, Robotaxi Tracker (Dec 2026)', url:'https://robotaxitracker.com/' },
    { n:'Baidu Apollo Go', where:'~30 cities worldwide (China, Hong Kong, Dubai, Abu Dhabi; London & Switzerland testing)',
      fleet:'Large domestic China fleet (not broken out in Q2)', rides:'~350,000–400,000+ peak weekly orders (2026) · 23M+ cumulative',
      miles:'390M+ km cumulative autonomous (~240M+ km driverless per Q2)',
      other:'Leads global total autonomous km driven; Wuhan paused Mar 2026 then restarted Aug.',
      tier:'P/C', src:'Baidu Q2 2026 release & driverless.news (late 2026)', url:'https://baidu.gcs-web.com/news-releases/news-release-details/baidu-announces-second-quarter-2026-results' },
    { n:'WeRide', where:'60+ cities in 13 countries (China, Abu Dhabi, Dubai, Riyadh, Singapore, Madrid licence)',
      fleet:'2,300+ robotaxis (~4,100 total L4 vehicles incl. robobuses/vans)', rides:'Commercial via Uber & Grab (weekly count not disclosed)',
      miles:'Not disclosed',
      other:'Deep international aggregator partnerships (Uber, Grab); Q2 overseas revenue +164% YoY.',
      tier:'C', src:'Robotaxi Atlas / WeRide disclosures (late 2026)', url:'https://robotaxiatlas.com/' },
    { n:'Pony.ai', where:'7–20 cities/regions (Beijing, Shanghai, Guangzhou, Shenzhen, Singapore, Doha, Dubai, Zagreb)',
      fleet:'2,768 commercial robotaxis (late 2026)', rides:'Not disclosed',
      miles:'100M+ km autonomous',
      other:'Strong Q2 robotaxi revenue growth (+691% YoY); Middle East & Europe pilots.',
      tier:'C', src:'Gradually AI / Pony.ai disclosures (late 2026)', url:'https://robotaxiatlas.com/' },
    { n:'Zoox (Amazon)', where:'Las Vegas (paid since 10 Aug 2026), SF (free), Austin & Miami (staff/family); testing in 10+ cities',
      fleet:'~100+ custom bidirectional vehicles (press est.)', rides:'Not disclosed',
      miles:'Not disclosed',
      other:'Custom "toaster-style" steering-wheel-free shuttle; Uber partnership in Las Vegas.',
      tier:'T', src:'Las Vegas Sun / Forbes (2026)', url:'https://lasvegassun.com/news/2026/aug/06/free-rides-no-more-zoox-robotaxi-service-to-begin/' },
    { n:'Uber (Aggregator)', where:'Global mobility & delivery network (70+ countries)',
      fleet:'Asset-light human driver network + AV partners (Waymo, WeRide, Wayve, Stellantis/Nvidia, Momenta)', rides:'~308–312M trips/week combined (4.06B Q3 2026, ~44M/day; $59.8B gross bookings)',
      miles:'Illustrative avg ~5.2 mi global / 6–7 mi US per ride',
      other:'Waymo cars on Uber outperform ~99% of human drivers in daily trips/car. Positioning as universal AV marketplace.',
      tier:'P', src:'Uber Q3 2026 Earnings Release', url:'https://investor.uber.com/' }
  ],

  // ---------- Sources ----------
  sources: [
    { t:'P', label:'EU Comitology Register: Voting sheet V120276/01 (15 Dec 2026)', url:'https://ec.europa.eu/transparency/comitology-register/screen/documents/120276/1/consult' },
    { t:'P', label:'RDW Netherlands: EU-wide type approval for Tesla Assisted Driving (15 Dec 2026)', url:'https://www.rdw.nl/en/news/2026/rdw-explanation-of-european-type-approval-for-tesla-assisted-driving' },
    { t:'P', label:'TxDMV Autonomous Vehicle Registry (2,862 Tesla Robotaxi units, Dec 2026)', url:'https://www.txdmv.gov/' },
    { t:'P', label:'Waymo Safety Impact hub & updates (waymo.com)', url:'https://waymo.com/safety/impact/' },
    { t:'P', label:'FHWA Traffic Volume Trends (US Vehicle Miles Traveled 2025–2026)', url:'https://www.fhwa.dot.gov/policyinformation/travel_monitoring/tvt.cfm' },
    { t:'P', label:'NHTSA Standing General Order (SGO 2021-01) & ODI PE25-012', url:'https://www.nhtsa.gov/laws-regulations/standing-general-order-crash-reporting' },
    { t:'P', label:'Uber Q3 2026 Earnings Release (4.061B trips, $59.8B gross bookings)', url:'https://investor.uber.com/' },
    { t:'P', label:'Baidu Q2 2026 results release', url:'https://baidu.gcs-web.com/news-releases/news-release-details/baidu-announces-second-quarter-2026-results' },
    { t:'C', label:'Tesla Q3 2026 Earnings Call Transcript (1.74M users, 75%+ NA attach)', url:'https://evwire.com/p/tesla-tsla-q3-2026-earnings-call-full-transcript' },
    { t:'C', label:'Tesla FSD (Supervised) Safety Report via TeslAnt (9.48B rolling miles)', url:'https://teslant.com/' },
    { t:'C', label:'Tesla Robotaxi Safety Report (3,112,541 unsupervised miles, Jan 22–Oct 18)', url:'https://robotaxitracker.com/' },
    { t:'C', label:'Tesla Robotaxi 10M (Dec 2) to 20M miles (Dec 30) in 27 days (Tesla North / Basenor)', url:'https://www.basenor.com/blogs/news/tesla-robotaxi-surpasses-20-million-autonomous-miles' },
    { t:'T', label:'Robotaxi Tracker (launch dates, geofence sizes, 24/7 milestone)', url:'https://robotaxitracker.com/' },
    { t:'T', label:'FSD Community Tracker (teslafsdtracker.com) — crowdsourced v12/v13/v14 stats', url:'https://teslafsdtracker.com/' },
    { t:'T', label:'TeslaDeaths.com — independent fatality tracking context', url:'https://www.tesladeaths.com/' },
    { t:'T', label:'FSD-EU-Tracker.de (CC BY 4.0)', url:'https://fsd-eu-tracker.de/en/' }
  ],

  gaps: [
    'Tesla does not disclose exact cumulative miles split per individual FSD version (v12 vs v13 vs v14), nor city-by-city Robotaxi weekly miles or active-right-now vehicle counts.',
    'Florida does not publish a live state DMV robotaxi registry comparable to Texas (TxDMV), and sources differ slightly on early transition timing from safety monitors to unsupervised in Miami/Orlando/Tampa.',
    'Tesla’s live Robotaxi counter (20M+ on 30 Dec) tracks a broader/faster scope than its formal Oct 21 Safety Report (3.11M purely unmonitored miles from Jan 22–Oct 18). Both figures are shown separately.',
    'Uber reports combined Mobility + Delivery trips (4.06B Q3 2026) without splitting exact ride-only trip counts in its headline earnings release.',
    'NA new-delivery FSD attach rate (75%+ in Q3 2026) includes 1-month free trials; long-term paid retention after trial expiry is not yet disclosed by Tesla.'
  ]
};
