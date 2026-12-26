// US states and Canadian provinces, one common shape. Read by states-provinces.html and by the hover map of powertrain-mix-by-country.html.
// Needs assets/us-states-data.js (US_STATES), assets/canada-province-data.js (CANADA_PROVINCE_*) and assets/na-admin1-geo.js (NA_ADMIN1); d3 for the maps.
(function(){
  const US_NAMES = {AL:'Alabama',AK:'Alaska',AZ:'Arizona',AR:'Arkansas',CA:'California',CO:'Colorado',CT:'Connecticut',DC:'District of Columbia',DE:'Delaware',FL:'Florida',GA:'Georgia',HI:'Hawaii',IA:'Iowa',ID:'Idaho',IL:'Illinois',IN:'Indiana',KS:'Kansas',KY:'Kentucky',LA:'Louisiana',MA:'Massachusetts',MD:'Maryland',ME:'Maine',MI:'Michigan',MN:'Minnesota',MO:'Missouri',MS:'Mississippi',MT:'Montana',NC:'North Carolina',ND:'North Dakota',NE:'Nebraska',NH:'New Hampshire',NJ:'New Jersey',NM:'New Mexico',NV:'Nevada',NY:'New York',OH:'Ohio',OK:'Oklahoma',OR:'Oregon',PA:'Pennsylvania',RI:'Rhode Island',SC:'South Carolina',SD:'South Dakota',TN:'Tennessee',TX:'Texas',UT:'Utah',VA:'Virginia',VT:'Vermont',WA:'Washington',WI:'Wisconsin',WV:'West Virginia',WY:'Wyoming'};
  const TERR = ['YT', 'NT', 'NU'];   // Canada: provinces only (Frank, 2026-12-26)
  function buildUS(){
    const D = US_STATES, rows = {}, cell = (s, e) => ({ phev:s[0], bev:s[1], ev:s[2], nPhev:e ? e[0] : null, nBev:e ? e[1] : null, n:e ? e[0] + e[1] : null, tot:e && s[2] ? (e[0] + e[1]) / s[2] * 100 : null });
    Object.keys(US_NAMES).forEach(a => { rows[a] = { id:a, name:US_NAMES[a], q:D.quarters.map((_, i) => cell(D.share[a][i], D.est[a][i])), road:D.road[a] }; });
    const avg = D.quarters.map((_, i) => { const c = cell(D.share.US[i]); ['nPhev','nBev','n','tot'].forEach(k => { c[k] = d3.sum(Object.values(rows), r => r.q[i][k]); }); return c; });
    return { key:'US', country:'United States', unit:'state', units:'states', quarters:D.quarters, years:D.years, rows, avg, est:true };
  }
  function buildCA(){
    const acc = {}, qs = new Set();
    CANADA_PROVINCE_MONTHLY.forEach(r => {       // [ym, province, bev, phev, hev, petrol, diesel, others, total]
      const q = r[0].slice(0, 4) + 'Q' + Math.ceil(+r[0].slice(5) / 3); qs.add(q);
      const c = (acc[r[1]] = acc[r[1]] || {})[q] = acc[r[1]][q] || [0, 0, 0, 0, 0, 0, 0]; [2, 3, 8, 4, 5, 6, 7].forEach((k, j) => { c[j] += r[k] || 0; });   // bev, phev, total, hev, petrol, diesel, others
    });
    const quarters = [...qs].sort(), rows = {};
    const cell = c => c && c[2] ? { bev:c[0] / c[2] * 100, phev:c[1] / c[2] * 100, ev:(c[0] + c[1]) / c[2] * 100, nBev:c[0], nPhev:c[1], n:c[0] + c[1], tot:c[2], nHev:c[3], nPetrol:c[4], nDiesel:c[5], nOther:c[6] } : null;
    Object.keys(CANADA_PROVINCE_NAMES).filter(a => !TERR.includes(a)).forEach(a => { rows[a] = { id:a, name:CANADA_PROVINCE_NAMES[a], q:quarters.map(q => cell((acc[a] || {})[q])) }; });
    // Canada itself: the official national figures (Alberta, Newfoundland and Labrador and the territories included) when country-monthly-data.js is loaded; before 2025 that file has one average month per quarter
    const nat = {}; (typeof COUNTRY_MONTHLY !== 'undefined' ? COUNTRY_MONTHLY.Canada : []).forEach(r => { const q = r.ym.slice(0, 4) + 'Q' + Math.ceil(+r.ym.slice(5) / 3), a = nat[q] = nat[q] || [0, 0, 0, 0, 0, 0, 0, 0]; [r.bev, r.phev, r.total, r.hev, r.petrol, r.diesel, r.others, 1].forEach((v, k) => { a[k] += v || 0; }); });
    const avg = quarters.map(q => nat[q] ? cell(nat[q].slice(0, 7).map(v => v * 3 / nat[q][7])) : cell(Object.values(acc).reduce((t, p) => p[q] ? t.map((v, k) => v + p[q][k]) : t, [0, 0, 0, 0, 0, 0, 0])));
    return { key:'CA', country:'Canada', unit:'province', units:'provinces', quarters, rows, avg, est:false };
  }
  const cache = {};
  const region = k => cache[k] || (cache[k] = k === 'US' ? buildUS() : buildCA());
  const qLabel = q => q.slice(4) + ' ' + q.slice(0, 4);
  // country map with Alaska and Hawaii as insets; returns {id: svg path}
  function shapes(k, W, H){
    const f = NA_ADMIN1.features.filter(x => x.id.startsWith(k + '-') && !(k === 'CA' && TERR.includes(x.id.slice(3)))), out = {}, cen = {}, fc = a => ({ type:'FeatureCollection', features:a });
    const put = (list, proj) => { const p = d3.geoPath(proj); list.forEach(x => { out[x.id.slice(3)] = p(x); cen[x.id.slice(3)] = { c:p.centroid(x), a:p.area(x) }; }); };
    if(k === 'US'){
      const main = f.filter(x => x.id !== 'US-AK' && x.id !== 'US-HI');
      put(main, d3.geoAlbers().fitExtent([[W * .02, H * .02], [W * .98, H * .95]], fc(main)));
      put(f.filter(x => x.id === 'US-AK'), d3.geoConicEqualArea().rotate([154, 0]).center([0, 62]).parallels([55, 65]).fitExtent([[W * .01, H * .74], [W * .22, H * .99]], fc(f.filter(x => x.id === 'US-AK'))));
      put(f.filter(x => x.id === 'US-HI'), d3.geoConicConformal().rotate([157, 0]).parallels([19, 22]).fitExtent([[W * .24, H * .86], [W * .35, H * .98]], fc(f.filter(x => x.id === 'US-HI'))));
    } else put(f, d3.geoConicConformal().rotate([92, 0]).parallels([46, 58]).fitExtent([[W * .02, H * .02], [W * .98, H * .98]], fc(f)));
    return { d:out, cen };
  }
  window.StatesLib = { region, shapes, qLabel };
})();
