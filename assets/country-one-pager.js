/* Single Country One Pager (country-one-pager.html). Everything is computed in the browser from the site's own data assets:
     COUNTRY_MONTHLY / COUNTRY_YEARLY            powertrain mix and market totals
     MANUFACTURER_(MONTHLY|YEARLY)               brands
     MANUFACTURER_MODEL_(MONTHLY|YEARLY)         models (loaded after the first draw: large files)
     CARS_ON_ROAD, POPULATION_ENERGY, COUNTRY_ISO2
   Filters: the country, "Last 12 months / Current month", and a period slider. One slider step = one "data through" date:
     year  = a full calendar year        t12 = the 12 months ending at a month        ytd = January to a month (only where 12 months are not available)
     month = one single month (the "Current month" view; the same board, built on that month alone)
   No new data file to maintain: a monthly load shows up here by itself. */
(function(){
  'use strict';
  const $ = id => document.getElementById(id);
  const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  const MONTH = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  const FUELS = ['bev','phev','hev','petrol','diesel','others'];
  const FUEL_LABEL = { bev:'Battery electric', phev:'Plug-in hybrid', hev:'Hybrid', petrol:'Petrol', diesel:'Diesel', others:'Other fuels' };
  const fc = k => 'var(--f-' + k + ')';
  const ISO_MORE = { 'Belarus':'by','Bosnia-Herzegovina':'ba','Egypt':'eg','Hong Kong':'hk','Kosovo':'xk','Panama':'pa','Rwanda':'rw','Venezuela':'ve','Zambia':'zm','Morocco':'ma','Bahrain':'bh','Iran':'ir','Iraq':'iq','Jordan':'jo','Kuwait':'kw','Qatar':'qa','Saudi Arabia':'sa','UAE':'ae','Lebanese Republic':'lb','Syrian Arab Republic':'sy' };
  const MAP_ALIAS = { 'United States of America':'United States', 'Russia':'Russian Federation', 'United Arab Emirates':'UAE', 'Macedonia':'North Macedonia', 'Bosnia and Herz.':'Bosnia-Herzegovina' };
  const iso = c => (typeof COUNTRY_ISO2 !== 'undefined' && COUNTRY_ISO2[c]) || ISO_MORE[c] || null;
  const flag = (c, cls) => iso(c) ? '<img class="' + (cls || 'op-fl') + '" src="https://flagcdn.com/w80/' + iso(c) + '.png" crossorigin="anonymous" alt="">' : '<span class="' + (cls || 'op-fl') + ' blank"></span>';
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }[c]));
  const the = c => /^(United States|United Kingdom|Netherlands|Philippines|Russian Federation|UAE)$/.test(c) ? 'the ' + c : c;

  const num = v => Math.round(v).toLocaleString('en-US');
  const compact = v => v >= 1e6 ? (v / 1e6).toFixed(v >= 1e7 ? 1 : 2) + 'M' : v >= 1e4 ? Math.round(v / 1e3) + 'k' : num(v);
  const pct = (v, d) => (v * 100).toFixed(d === undefined ? 1 : d) + '%';
  const signed = (v, d) => (v > 0 ? '+' : v < 0 ? '−' : '±') + Math.abs(v).toFixed(d === undefined ? 1 : d);
  const cls = v => v > 0.05 ? 'up' : v < -0.05 ? 'down' : 'flat';
  const ord = n => n + (['th','st','nd','rd'][(n % 100 > 10 && n % 100 < 14) ? 0 : (n % 10 < 4 ? n % 10 : 0)]);

  /* ---------- periods ---------- */
  const idx = (y, m) => y * 12 + m - 1;                         // month number, comparable across years
  const ymOf = i => Math.floor(i / 12) + '-' + String(i % 12 + 1).padStart(2, '0');
  const idxOf = ym => idx(+ym.slice(0, 4), +ym.slice(5, 7));
  const mLabel = i => MON[i % 12] + ' ' + Math.floor(i / 12);
  const range = (a, b) => Array.from({ length: b - a + 1 }, (_, k) => a + k);

  function agg(rows){
    const o = { total:0, split:false }; FUELS.forEach(k => o[k] = 0);
    rows.forEach(r => { o.total += +r.total || 0; FUELS.forEach(k => o[k] += +r[k] || 0); });
    const known = o.bev + o.phev + o.hev + o.petrol + o.diesel;
    o.split = o.total > 0 && known > 0.05 * o.total;
    return o;
  }

  const cache = {};
  function info(c){
    if(cache[c]) return cache[c];
    const months = new Map(); ((typeof COUNTRY_MONTHLY !== 'undefined' && COUNTRY_MONTHLY[c]) || []).forEach(r => months.set(idxOf(r.ym), r));
    const annual = {}, ytdRow = {}, proj = {};
    (COUNTRY_YEARLY[c] || []).forEach(r => { (r.period_type === 'ANNUAL' ? annual : r.period_type === 'YTD' ? ytdRow : proj)[r.year] = r; });
    const win = list => list.every(i => months.has(i)) ? agg(list.map(i => months.get(i))) : null;
    const steps = new Map();
    Object.keys(annual).map(Number).forEach(y => { if(+annual[y].total > 0) steps.set(idx(y, 12), { end:idx(y, 12), kind:'year', data:agg([annual[y]]) }); });
    const keys = [...months.keys()].sort((a, b) => a - b);
    keys.forEach(i => { if(steps.has(i)) return; const d = win(range(i - 11, i)); if(d) steps.set(i, { end:i, kind:'t12', data:d }); });
    const t12Years = new Set([...steps.values()].filter(s => s.kind === 't12').map(s => Math.floor(s.end / 12)));
    keys.forEach(i => {
      const y = Math.floor(i / 12); if(steps.has(i) || annual[y] || t12Years.has(y)) return;
      const d = win(range(idx(y, 1), i)); if(d) steps.set(i, { end:i, kind:'ytd', data:d });
    });
    Object.keys(ytdRow).map(Number).forEach(y => {                // countries with a year-to-date total but no complete monthly run
      const r = ytdRow[y], m = r.months_covered; if(!m || !(+r.total > 0) || annual[y]) return;
      const i = idx(y, m);
      if(![...steps.keys()].some(k => Math.floor(k / 12) === y && k >= i)) steps.set(i, { end:i, kind:'ytd', data:agg([r]) });
    });
    const list = [...steps.values()].sort((a, b) => a.end - b.end);
    const mlist = [...months.keys()].sort((a, b) => a - b).filter(i => +months.get(i).total > 0).map(i => ({ end:i, kind:'month', data:agg([months.get(i)]) }));
    return cache[c] = { c, months, annual, ytdRow, proj, win, steps:list, msteps:mlist.length ? mlist : brandMonths(c, ytdRow) };
  }
  /* no monthly market file, but monthly brand lists that add up to the country's own year-to-date total: use them as the months.
     The powertrain split is used only if the lists also reproduce the year-to-date battery-electric figure. */
  function brandMonths(c, ytdRow){
    const rows = MANUFACTURER_MONTHLY[c] || [], years = Object.keys(ytdRow).map(Number).sort((a, b) => b - a);
    if(!rows.length || !years.length) return [];
    const y = years[0], r = ytdRow[y], by = new Map();
    rows.forEach(x => { const i = idxOf(x.year_month); if(!by.has(i)) by.set(i, []); by.get(i).push(x); });
    const need = range(idx(y, 1), idx(y, r.months_covered || 1));
    if(!need.every(i => by.has(i))) return [];
    const sum = agg([].concat(...need.map(i => by.get(i))));
    if(Math.abs(sum.total / r.total - 1) > 0.03) return [];
    const split = +r.bev > 0 && Math.abs(sum.bev / r.bev - 1) <= 0.05;
    return [...by.keys()].sort((a, b) => a - b).map(i => { const d = agg(by.get(i)); d.split = d.split && split; return { end:i, kind:'month', data:d, fromBrands:true }; });
  }
  const stepLabel = s => { const y = Math.floor(s.end / 12), m = s.end % 12 + 1;
    return s.kind === 'month' ? MONTH[m - 1] + ' ' + y : s.kind === 'year' ? 'Full year ' + y : s.kind === 't12' ? '12 months to ' + MONTH[m - 1] + ' ' + y : (m === 1 ? 'January ' + y : 'January–' + MONTH[m - 1] + ' ' + y); };
  const shortWin = s => { const y = Math.floor(s.end / 12), m = s.end % 12 + 1;
    return s.kind === 'month' ? mLabel(s.end) : s.kind === 'year' ? '' + y : s.kind === 't12' ? MON[m % 12] + ' ' + (m === 12 ? y : y - 1) + '–' + MON[m - 1] + ' ' + y : (m === 1 ? 'Jan ' + y : 'Jan–' + MON[m - 1] + ' ' + y); };

  /* like-for-like comparison for a step: { cur, prev, curLabel, prevLabel, same } */
  function comparison(c, s){
    const I = info(c), y = Math.floor(s.end / 12), m = s.end % 12 + 1, yearAgg = yy => I.annual[yy] ? agg([I.annual[yy]]) : null;
    if(s.kind === 'month'){                                       // the same month a year earlier (seasons), else the month before
      const at = i => { const x = I.msteps.find(z => z.end === i); return x && x.data; };
      const yoy = at(s.end - 12), p = yoy || at(s.end - 1);
      return p ? { cur:s.data, prev:p, curLabel:mLabel(s.end), prevLabel:mLabel(yoy ? s.end - 12 : s.end - 1), same:true, basis:yoy ? 'yoy' : 'mom' } : null;
    }
    if(s.kind === 'year'){ const p = yearAgg(y - 1); return p && { cur:s.data, prev:p, curLabel:'' + y, prevLabel:'' + (y - 1), same:true }; }
    if(s.kind === 't12'){
      const p = I.win(range(s.end - 23, s.end - 12));
      if(p) return { cur:s.data, prev:p, curLabel:shortWin(s), prevLabel:'the previous 12 months', same:true };
      if(m === 12 && yearAgg(y - 1)) return { cur:s.data, prev:yearAgg(y - 1), curLabel:'' + y, prevLabel:'' + (y - 1), same:true };
    }
    const a = I.win(range(idx(y, 1), s.end)), b = I.win(range(idx(y - 1, 1), s.end - 12)), lab = m === 1 ? 'Jan ' : 'Jan–' + MON[m - 1] + ' ';
    if(a && b) return { cur:a, prev:b, curLabel:lab + y, prevLabel:lab + (y - 1), same:true };
    const p = yearAgg(y - 1);
    return p && { cur:s.data, prev:p, curLabel:shortWin(s), prevLabel:'full year ' + (y - 1), same:false };
  }
  const share = (d, k) => d.total ? d[k] / d.total : 0;
  /* the words after a change figure: what is compared with what (the comparison window is not always the period on screen) */
  const versus = (cm, s) => cm.prevLabel === 'the previous 12 months' ? 'year on year' : s.kind === 't12' && /^Jan/.test(cm.curLabel) ? cm.curLabel + ' against ' + cm.prevLabel : 'against ' + cm.prevLabel;

  /* ---------- state ---------- */
  const allCountries = [...new Set([].concat(
    Object.keys(typeof COUNTRY_MONTHLY !== 'undefined' ? COUNTRY_MONTHLY : {}), Object.keys(COUNTRY_YEARLY),
    Object.keys(MANUFACTURER_MONTHLY), Object.keys(MANUFACTURER_YEARLY)))].filter(c => info(c).steps.length).sort((a, b) => a.localeCompare(b));
  const S = { country: allCountries.includes('France') ? 'France' : allCountries[0], end: 'latest', mode: '12m', metric: 'bev', models: null };
  const monthly = () => S.mode === 'month' && info(S.country).msteps.length > 0;      // a country without monthly data shows the 12-month view
  const steps = () => monthly() ? info(S.country).msteps : info(S.country).steps;
  function stepIndex(){
    const a = steps(); if(S.end === 'latest') return a.length - 1;
    const e = idxOf(S.end); let k = -1; a.forEach((s, n) => { if(s.end <= e) k = n; });
    return k < 0 ? 0 : k;
  }

  /* ---------- links to the complete data (Electrification by Country page) ---------- */
  // the closest period that page has for the step on screen (it ignores one it does not know)
  function mixPeriod(s){ const y = Math.floor(s.end / 12), a = steps();
    return s.kind === 'month' ? ymOf(s.end) : s.kind === 'year' ? y + '-annual' : s.end === a[a.length - 1].end ? y + '-ytd' : ymOf(s.end); }
  // the same for a brand or model list, which can lag behind the market figures: open the period that list shows
  function listPeriod(w){ if(w.single) return ymOf(w.months[0]);
    const y = w.year || Math.floor(w.months[w.months.length - 1] / 12), a = info(S.country).steps;
    return y < Math.floor(a[a.length - 1].end / 12) ? y + '-annual' : y + '-ytd'; }
  /* o: { period, anchor, world (every country: no ?country=), sort (id of a sort control on that page to set on "Total BEV") }
     fm is that page's own filter set: always sent (empty = e30), so the visitor's remembered filters cannot replace the country and period asked for */
  function mixHref(o){
    const state = {}; if(o.sort) state['g:' + o.sort] = 1;
    const fm = btoa(JSON.stringify(state)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
    return 'powertrain-mix-by-country.html?' + (o.world ? '' : 'country=' + encodeURIComponent(S.country) + '&') + 'period=' + o.period + '&fm=' + fm + '#' + o.anchor;
  }
  const more = (what, o) => '<a class="op-more" data-nocapture href="' + esc(mixHref(o)) + '" title="' + esc('Click to see the complete data: ' + what + ', on the Electrification by Country page') + '">Full data &#8599;</a>';
  const head = (title, link) => '<div class="op-h">' + title + (link || '') + '</div>';
  const hasTrend = c => { const I = info(c); return I.steps.concat(I.msteps).some(x => x.data.split); };      // totals-only countries have no trend sections there

  /* ---------- headline ---------- */
  function fraction(s){
    if(s >= 0.93) return 'Battery-electric cars now have almost the whole new-car market.';
    if(s < 0.0095) return 'Battery-electric cars are still under 1% of new-car sales.';
    if(s < 0.18) return 'Battery-electric cars hold ' + pct(s) + ' of the new-car market.';
    let best = null;
    [[1/5,'a fifth'],[1/4,'a quarter'],[1/3,'a third'],[2/5,'two fifths'],[1/2,'half'],[3/5,'three fifths'],[2/3,'two thirds'],[7/10,'seven tenths'],[3/4,'three quarters'],[4/5,'four fifths'],[9/10,'nine tenths']]
      .forEach(f => { if(!best || Math.abs(f[0] - s) < Math.abs(best[0] - s)) best = f; });
    const rel = (s - best[0]) / best[0], word = rel > 0.06 ? 'more than' : rel < -0.06 ? 'nearly' : 'about';
    return 'Battery-electric cars hold ' + word + ' ' + best[1] + ' of the new-car market.';
  }

  /* ---------- charts ---------- */
  function mixChart(series){
    const W = 600, H = 250, L = 30, R = 118, T = 8, B = 22, w = W - L - R, h = H - T - B;
    // bottom of the stack first: electric at the bottom, combustion on top
    const groups = [['bev', d => share(d, 'bev'), 'Battery electric'], ['phev', d => share(d, 'phev'), 'Plug-in hybrid'], ['hev', d => share(d, 'hev'), 'Hybrid'], ['comb', d => share(d, 'petrol') + share(d, 'diesel') + share(d, 'others'), 'ICE & other']]
      .filter(g => series.some(s => g[1](s.data) > 0.0005));
    const norm = s => { const t = groups.reduce((a, g) => a + g[1](s.data), 0) || 1; return groups.map(g => g[1](s.data) / t); };
    const vals = series.map(norm), Y = v => T + h * (1 - v);
    let o = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Powertrain mix over time">';
    [0, .5, 1].forEach(v => o += '<text x="' + (L - 6) + '" y="' + (Y(v) + 3) + '" text-anchor="end" class="ax">' + v * 100 + '</text>');
    const last = vals[vals.length - 1];
    if(series.length < 5){
      const bw = Math.min(70, w / series.length * 0.6);
      series.forEach((s, i) => { const x = L + w * (i + .5) / series.length; let base = 0;
        groups.forEach((g, k) => { const v = vals[i][k]; o += '<rect x="' + (x - bw / 2) + '" y="' + Y(base + v) + '" width="' + bw + '" height="' + Math.max(0, h * v) + '" fill="' + fc(g[0]) + '"><title>' + g[2] + ' ' + pct(v) + ' · ' + shortWin(s) + '</title></rect>'; base += v; });
        o += '<text x="' + x + '" y="' + (H - 7) + '" text-anchor="middle" class="ax">' + (s.kind === 'year' ? Math.floor(s.end / 12) : mLabel(s.end)) + '</text>'; });
    }else{
      const x0 = series[0].end, x1 = series[series.length - 1].end, X = i => L + w * (i - x0) / (x1 - x0 || 1);
      const base = series.map(() => 0);
      groups.forEach((g, k) => {
        const top = series.map((s, i) => base[i] + vals[i][k]);
        let d = 'M' + series.map((s, i) => X(s.end).toFixed(1) + ',' + Y(top[i]).toFixed(1)).join('L');
        d += 'L' + series.map((s, i) => X(s.end).toFixed(1) + ',' + Y(base[i]).toFixed(1)).reverse().join('L') + 'Z';
        o += '<path d="' + d + '" fill="' + fc(g[0]) + '" stroke="var(--surface)" stroke-width=".6"/>';
        top.forEach((v, i) => base[i] = v);
      });
      if(series[series.length - 1].kind === 'month'){
        const every = x1 - x0 > 23 ? 6 : x1 - x0 > 11 ? 3 : x1 - x0 > 5 ? 2 : 1;
        for(let i = x0; i <= x1; i++) if(i % every === 0 && X(x1) - X(i) > 62) o += '<text x="' + X(i) + '" y="' + (H - 7) + '" text-anchor="middle" class="ax">' + mLabel(i) + '</text>';
        o += '<text x="' + X(x1) + '" y="' + (H - 7) + '" text-anchor="end" class="ax">' + mLabel(x1) + '</text>';
      }else{
        const y0 = Math.floor(x0 / 12), y1 = Math.floor(x1 / 12), every = Math.max(1, Math.ceil((y1 - y0 + 1) / 7));
        for(let y = y1; y >= y0; y -= every){ const i = idx(y, 12) > x1 ? null : idx(y, 12); if(i !== null && i >= x0) o += '<text x="' + X(i) + '" y="' + (H - 7) + '" text-anchor="middle" class="ax">' + y + '</text>'; }
        if(x1 % 12 !== 11) o += '<text x="' + X(x1) + '" y="' + (H - 7) + '" text-anchor="end" class="ax">' + mLabel(x1) + '</text>';
      }
      series.forEach((s, i) => { const a = i ? (X(series[i - 1].end) + X(s.end)) / 2 : L, b = i < series.length - 1 ? (X(s.end) + X(series[i + 1].end)) / 2 : L + w;
        o += '<rect x="' + a + '" y="' + T + '" width="' + Math.max(1, b - a) + '" height="' + h + '" fill="transparent" class="hov"><title>' + stepLabel(s) + '\n' + groups.map((g, k) => g[2] + ': ' + pct(vals[i][k])).reverse().join('\n') + '</title></rect>'; });
    }
    // legend, top to bottom like the stack, spread so the labels never overlap
    let acc = 0; const lab = groups.map((g, k) => { const mid = acc + last[k] / 2; acc += last[k]; return { g, v:last[k], y:Y(mid) }; }).reverse();
    for(let i = 1; i < lab.length; i++) lab[i].y = Math.max(lab[i].y, lab[i - 1].y + 28);
    for(let i = lab.length - 1; i >= 0; i--) lab[i].y = Math.min(lab[i].y, (i === lab.length - 1 ? T + h - 14 : lab[i + 1].y - 28));
    lab.forEach(l => { o += '<rect x="' + (W - R + 8) + '" y="' + (l.y - 6) + '" width="9" height="9" rx="2" fill="' + fc(l.g[0]) + '"/><text x="' + (W - R + 21) + '" y="' + (l.y + 2) + '" class="lg">' + l.g[2] + '</text><text x="' + (W - R + 21) + '" y="' + (l.y + 15) + '" class="lgv">' + pct(l.v) + '</text>'; });
    return o + '</svg>';
  }

  function barsChart(items, opt){                                // items: { label, parts:[[fuel, value]], hatched, sel, title, top }
    const W = 470, H = 180, T = 18, B = 20, h = H - T - B, n = items.length, bw = Math.min(38, W / n * 0.72);
    const max = Math.max.apply(null, items.map(it => it.parts.reduce((a, p) => a + p[1], 0))) || 1;
    let o = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + opt.aria + '"><defs><pattern id="hatch-' + opt.id + '" width="5" height="5" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><rect width="2" height="5" fill="var(--surface)" opacity=".65"/></pattern></defs>';
    o += '<line x1="0" x2="' + W + '" y1="' + (T + h) + '" y2="' + (T + h) + '" stroke="var(--border)"/>';
    items.forEach((it, i) => {
      const x = W * (i + .5) / n - bw / 2; let y = T + h;
      o += '<g><title>' + it.title + '</title>';
      it.parts.forEach(p => { const ph = h * p[1] / max; y -= ph; o += '<rect x="' + x + '" y="' + y + '" width="' + bw + '" height="' + ph + '" fill="' + fc(p[0]) + '"/>'; });
      if(it.hatched) o += '<rect x="' + x + '" y="' + y + '" width="' + bw + '" height="' + (T + h - y) + '" fill="url(#hatch-' + opt.id + ')"/>';
      if(it.sel) o += '<rect x="' + (x - 2) + '" y="' + (y - 2) + '" width="' + (bw + 4) + '" height="' + (T + h - y + 2) + '" fill="none" stroke="var(--text)" stroke-width="1.2" rx="2"/>';
      o += '<text x="' + (x + bw / 2) + '" y="' + (y - 5) + '" text-anchor="middle" class="bv">' + it.top + '</text><text x="' + (x + bw / 2) + '" y="' + (H - 6) + '" text-anchor="middle" class="ax">' + it.label + '</text></g>';
    });
    return o + '</svg>';
  }

  /* ---------- peers & rankings ---------- */
  const rankable = () => allCountries.filter(c => !/^France - /.test(c));
  function peerStep(c, s){
    const a = s.kind === 'month' ? info(c).msteps : info(c).steps;
    if(s.kind === 'year') return a.find(p => p.end === s.end && p.kind !== 'ytd') || null;
    for(let k = a.length - 1; k >= 0; k--){ const p = a[k]; if(p.end <= s.end && p.end >= s.end - 2 && p.kind !== 'ytd') return p; }
    return null;
  }
  const popOf = c => (typeof POPULATION_ENERGY !== 'undefined' && POPULATION_ENERGY[c] && POPULATION_ENERGY[c].population) || null;
  const METRICS = [
    { key:'bev',    label:'BEV market share',              need:'split', val:(d) => share(d, 'bev'),                          fmt:v => pct(v) },
    { key:'bevchg', label:'BEV share momentum', need:'split', chg:true, val:(d, c, cm) => cm && cm.cur.split && cm.prev.split ? (share(cm.cur, 'bev') - share(cm.prev, 'bev')) * 100 : null, fmt:v => signed(v) + ' pts' },
    { key:'plug',   label:'Cars with a plug (BEV + PHEV)', need:'split', val:(d) => share(d, 'bev') + share(d, 'phev'),       fmt:v => pct(v) },
    { key:'bevu',   label:'BEV volume',                    need:'split', vol:true, val:(d) => d.bev,                          fmt:v => num(v) },
    { key:'sales',  label:'Size of the new-car market',     vol:true, val:(d) => d.total,                                      fmt:v => num(v) },
    { key:'growth', label:'Market growth',                  chg:true, val:(d, c, cm) => cm && cm.same && cm.prev.total ? (cm.cur.total / cm.prev.total - 1) * 100 : null, fmt:v => signed(v) + '%' },
    { key:'percap', label:'New cars per 1,000 residents',   vol:true, val:(d, c) => popOf(c) ? d.total / popOf(c) * 1000 : null, fmt:v => v.toFixed(v < 10 ? 2 : 1) }
  ];
  function ranking(m, s){
    const out = [];
    const yearly = s.kind !== 'ytd';
    if(m.vol && !yearly) return out;
    const mine = m.chg && s.kind === 'month' ? comparison(S.country, s) : null;
    rankable().concat(/^France - /.test(S.country) ? [S.country] : []).forEach(c => {
      const p = c === S.country ? s : peerStep(c, s); if(!p) return;
      if(m.need === 'split' && !p.data.split) return;
      const cm = m.chg ? comparison(c, p) : null;
      if(mine && cm && cm.basis !== mine.basis) return;            // a month: never mix "vs a year earlier" with "vs the month before"
      const v = m.val(p.data, c, cm);
      if(v === null || v === undefined || !isFinite(v) || (m.vol && !(v > 0))) return;
      out.push({ c, v, p });
    });
    return out.sort((a, b) => b.v - a.v);
  }

  /* ---------- brands & models ---------- */
  const OTHER = /^(other|others|autres|unknown( ice)?|other\/discontinued|n\/a|all models \(not itemised\)|\(.*\)|others? \(.*\))$/i;
  const baseModel = m => String(m).replace(/ (BEV|PHEV|HEV|ICE)$/, '');
  /* the rows that best match a step, from a monthly and a yearly asset; returns { rows, label, months:[idx] | null, year | null, exact } */
  function dataWindow(monthly, yearly, c, s){
    const M = (monthly && monthly[c]) || [], Yr = (yearly && yearly[c]) || [], y = Math.floor(s.end / 12);
    const have = new Set(M.map(r => idxOf(r.year_month)));
    const take = list => { const set = new Set(list); return M.filter(r => set.has(idxOf(r.year_month))); };
    const yr = yy => Yr.filter(r => r.year === yy);
    const full = list => list.every(i => have.has(i));
    const span = list => list.length === 1 ? mLabel(list[0]) : (Math.floor(list[0] / 12) === y ? MON[list[0] % 12] : mLabel(list[0])) + '–' + mLabel(list[list.length - 1]);
    if(s.kind === 'month'){                                        // that month, else the latest month before it that has the list (up to 6 months back)
      const upto = [...have].filter(i => i <= s.end).sort((a, b) => a - b), i = upto[upto.length - 1];
      if(i === undefined || s.end - i > 6) return null;
      return { rows:take([i]), label:MONTH[i % 12] + ' ' + Math.floor(i / 12) + (i === s.end ? '' : ' (latest month with this data)'), months:[i], single:true, exact:i === s.end };
    }
    if(s.kind === 'year'){
      if(yr(y).length) return { rows:yr(y), label:'Full year ' + y, year:y, exact:true };
      if(full(range(idx(y, 1), s.end))) return { rows:take(range(idx(y, 1), s.end)), label:'Full year ' + y, months:range(idx(y, 1), s.end), exact:true };
    }else{
      if(s.kind === 't12' && full(range(s.end - 11, s.end))) return { rows:take(range(s.end - 11, s.end)), label:'12 months to ' + mLabel(s.end), months:range(s.end - 11, s.end), exact:true };
      const ytd = range(idx(y, 1), s.end);
      if(full(ytd)) return { rows:take(ytd), label:span(ytd), months:ytd, exact:s.kind === 'ytd' || s.end % 12 === 11 };
      const inYear = [...have].filter(i => Math.floor(i / 12) === y).sort((a, b) => a - b);
      const latestStep = info(c).steps[info(c).steps.length - 1].end;
      if(yr(y).length && (!inYear.length || inYear[inYear.length - 1] <= s.end) && (s.end === latestStep || s.end % 12 === 11))
        return { rows:yr(y), label:s.end % 12 === 11 ? 'Full year ' + y : y + ' year to date' + (inYear.length ? ' (to ' + MON[inYear[inYear.length - 1] % 12] + ')' : ''), year:y, months:inYear.length && s.end % 12 !== 11 ? range(idx(y, 1), inYear[inYear.length - 1]) : null, exact:false };
      const part = inYear.filter(i => i <= s.end);
      if(part.length) return { rows:take(part), label:span(part) + (part.length > 1 && part[part.length - 1] - part[0] + 1 !== part.length ? ' (' + part.length + ' months)' : ''), months:part, exact:false };
    }
    const older = yr(s.kind === 'year' ? y : y - 1);
    if(older.length && s.kind !== 'year') return { rows:older, label:'Full year ' + (y - 1) + ' (nothing more recent for this date)', year:y - 1, exact:false };
    return null;
  }
  /* the comparison window for brand / model shares */
  function prevWindow(monthly, yearly, c, w){
    const M = (monthly && monthly[c]) || [], Yr = (yearly && yearly[c]) || [];
    if(w.months){
      const list = w.months.map(i => i - 12), set = new Set(list), have = new Set(M.map(r => idxOf(r.year_month)));
      if(list.every(i => have.has(i))){ const lab = w.single ? mLabel(list[0]) : 'a year earlier'; return { rows:M.filter(r => set.has(idxOf(r.year_month))), label:lab, short:lab }; }
      if(w.single && have.has(w.months[0] - 1)){ const i = w.months[0] - 1; return { rows:M.filter(r => idxOf(r.year_month) === i), label:mLabel(i), short:mLabel(i) }; }
    }
    const y = (w.year || Math.floor(w.months[w.months.length - 1] / 12)) - 1, rows = Yr.filter(r => r.year === y);
    return rows.length ? { rows, label:'full year ' + y, short:'' + y } : null;
  }
  function group(rows, keyOf){
    const m = new Map(); let total = 0, bev = 0;
    rows.forEach(r => {
      const t = +r.total || 0; total += t; bev += +r.bev || 0;
      const k = keyOf(r); if(!k) return;
      let g = m.get(k.key); if(!g){ g = Object.assign({ total:0 }, k); FUELS.forEach(f => g[f] = 0); m.set(k.key, g); }
      g.total += t; FUELS.forEach(f => g[f] += +r[f] || 0);
    });
    return { list:[...m.values()].filter(g => g.total > 0), total, bev };
  }
  const brandKey = r => OTHER.test(r.brand) ? null : { key:r.brand, brand:r.brand };
  const modelKey = r => { const mm = baseModel(r.model || ''); return !mm || OTHER.test(mm) || OTHER.test(r.brand) ? null : { key:r.brand + '|' + mm.toLowerCase(), brand:r.brand, model:mm }; };
  const mixBar = (g, w) => { const t = FUELS.reduce((a, k) => a + g[k], 0) || 1;
    return '<span class="op-mix" style="width:' + w + '%" title="' + FUELS.filter(k => g[k] > 0).map(k => FUEL_LABEL[k] + ' ' + pct(g[k] / t, 0)).join(' · ') + '">' + FUELS.filter(k => g[k] > 0).map(k => '<i style="width:' + (g[k] / t * 100) + '%;background:' + fc(k) + '"></i>').join('') + '</span>'; };
  const splitKnown = list => { let known = 0, t = 0; list.forEach(g => { known += g.bev + g.phev + g.hev + g.petrol + g.diesel; t += g.total; }); return t && known / t > 0.05; };

  function coverage(sum, w, c){
    const I = info(c);
    let market = null;
    if(w.months){ const d = I.win(w.months); if(d) market = d.total; }
    else if(w.year){ const r = I.annual[w.year] || I.ytdRow[w.year]; if(r) market = +r.total; }
    if(!market) return '';
    const r = sum / market;
    return Math.abs(r - 1) <= 0.02 ? '' : ' The list adds up to ' + pct(r, 0) + ' of the market total (' + num(market) + '): the two sources do not cover exactly the same vehicles.';
  }

  /* share of the country's battery-electric sales that a brand or model list identifies (null = cannot tell). Below LOW the per-name powertrain is not shown. */
  const LOW = 0.75;
  function evCover(g, w){ const m = dataWindowMarketBev(w); return m > 0 ? g.bev / m : null; }

  /* share of one month's brand units that look like a quarterly figure spread evenly over its three months (some sources only report by quarter) */
  function spreadShare(c, i){
    const by = new Map(); (MANUFACTURER_MONTHLY[c] || []).forEach(r => { if(!by.has(r.brand)) by.set(r.brand, new Map()); by.get(r.brand).set(idxOf(r.year_month), +r.total || 0); });
    const q = range(i - i % 3, i - i % 3 + 2); let spread = 0, all = 0;
    by.forEach(m => { const v = m.get(i); if(v === undefined) return; all += v;
      if(q.every(k => m.has(k))){ const t = q.map(k => m.get(k)); if(t[0] > 20 && Math.max(...t) - Math.min(...t) <= 1) spread += v; } });
    return all ? spread / all : 0;
  }
  const spreadWarn = w => { if(!w.single) return ''; const x = spreadShare(S.country, w.months[0]);
    return x > 0.1 ? '<p class="op-warn"><b>Partly estimated.</b> ' + pct(x, 0) + ' of this month\'s units come from brands that report by quarter; each quarter is spread evenly over its three months.</p>' : ''; };

  /* a one-month brand list much shorter than the country's usual one (a source that only publishes its top brands for now):
     returns the usual number of brands (median of the full lists in the 12 months before), else null */
  function usualBrands(w, listed){
    if(!w.single) return null;
    const by = new Map(); (MANUFACTURER_MONTHLY[S.country] || []).forEach(r => { const i = idxOf(r.year_month); if(i < w.months[0] && i >= w.months[0] - 12){ if(!by.has(i)) by.set(i, []); by.get(i).push(r); } });
    const n = [...by.values()].map(rows => group(rows, brandKey).list.length), mx = Math.max(0, ...n);
    const fl = n.filter(v => v >= 0.75 * mx).sort((a, b) => a - b);
    if(fl.length < 3) return null;
    const usual = Math.round((fl[(fl.length - 1) >> 1] + fl[fl.length >> 1]) / 2);
    return listed < 0.75 * usual ? usual : null;
  }

  function renderBrands(s){
    const box = $('op-brands'); if(!box) return;
    const w = dataWindow(MANUFACTURER_MONTHLY, MANUFACTURER_YEARLY, S.country, s);
    const car = $('op-carries');
    if(!w){ box.innerHTML = '<h3>Best-selling brands</h3><p class="op-none">No brand data for this country and period.</p>'; if(car) car.innerHTML = ''; return; }
    const g = group(w.rows, brandKey), pw = prevWindow(MANUFACTURER_MONTHLY, MANUFACTURER_YEARLY, S.country, w);
    const pg = pw && group(pw.rows, brandKey), pshare = pg ? new Map(pg.list.map(x => [x.brand, x.total / pg.total])) : null;
    const top = g.list.slice().sort((a, b) => b.total - a.total).slice(0, 10), cover = evCover(g, w), partial = cover !== null && cover < LOW, withSplit = splitKnown(g.list) && !partial, max = top.length ? top[0].total : 1;
    const mRows = s.kind === 'year' || s.kind === 'month' ? [] : ((MANUFACTURER_MONTHLY[S.country] || []).filter(r => idxOf(r.year_month) === s.end));
    const mm = new Map(group(mRows, brandKey).list.map(x => [x.brand, x.total]));
    const showMonth = mm.size && !(w.months && w.months.length === 1);
    const per = listPeriod(w), usual = usualBrands(w, g.list.length);
    box.innerHTML = head('<h3>Best-selling brands' + (usual ? ' <small class="op-short">only ' + g.list.length + ' brands listed, out of about ' + usual + ' normally reporting</small>' : '') + '</h3>', more('every brand sold in ' + the(S.country), { period:per, anchor:'mfr-section' })) + '<p class="op-sub">' + w.label + (usual ? '' : ' · ' + g.list.length + ' brands listed') + '</p>' + spreadWarn(w) + '<div class="op-scroll"><table class="op-t"><thead><tr><th>#</th><th>Brand</th><th></th><th>Units</th>' +
      (showMonth ? '<th>' + MON[s.end % 12] + ' only</th>' : '') + '<th>Share</th>' + (pshare ? '<th title="Change in market share, percentage points, against ' + pw.label + '">vs ' + pw.short + '</th>' : '') + (withSplit ? '<th title="Share of the brand\'s own sales that is battery electric">BEV</th>' : '') + '</tr></thead><tbody>' +
      top.map((b, i) => { const sh = b.total / g.total, d = pshare && pshare.has(b.brand) ? (sh - pshare.get(b.brand)) * 100 : null;
        return '<tr><td class="rk">' + (i + 1) + '</td><td class="nm"><a href="manufacturers.html" title="Open the Manufacturers page">' + esc(b.brand) + '</a></td><td class="barc"><span class="op-bar">' + (withSplit ? mixBar(b, b.total / max * 100) : '<span class="op-mix" style="width:' + (b.total / max * 100) + '%"><i style="width:100%;background:var(--accent)"></i></span>') + '</span></td><td>' + num(b.total) + '</td>' +
          (showMonth ? '<td class="mut">' + (mm.has(b.brand) ? num(mm.get(b.brand)) : '–') + '</td>' : '') + '<td>' + pct(sh) + '</td>' + (pshare ? '<td class="' + (d === null ? 'mut' : cls(d)) + '">' + (d === null ? 'new' : signed(d)) + '</td>' : '') + (withSplit ? '<td>' + pct(b.bev / b.total, 0) + '</td>' : '') + '</tr>'; }).join('') +
      '</tbody></table></div><p class="op-foot">The ten leaders account for ' + pct(top.reduce((a, b) => a + b.total, 0) / g.total, 0) + ' of the brand list.' + (pshare ? ' “vs” = change in share (points) against ' + pw.label + '.' : '') + coverage(g.total, w, S.country) + (partial ? ' The battery-electric share of each brand is left out: the brand data identifies only ' + pct(cover, 0) + ' of the country\'s electric sales.' : '') + '</p>';

    if(car){
      const evs = g.list.filter(b => b.bev > 0).sort((a, b) => b.bev - a.bev), sum = g.bev;
      if(!evs.length || sum <= 0 || (cover === null && !splitKnown(g.list))){ car.innerHTML = '<h3>Top electric brands</h3><p class="op-none">The brand data for this period has no battery-electric split.</p>'; return; }
      const t5 = evs.slice(0, 5), rest = sum - t5.reduce((a, b) => a + b.bev, 0), mx = t5[0].bev;
      car.innerHTML = head('<h3>Top electric brands</h3>', more('all brands of ' + the(S.country) + ' ranked by electric sales', { period:per, anchor:'mfr-section', sort:'mfr-sort-toggle' })) + '<p class="op-sub">Each brand’s slice of all BEVs sold · ' + w.label + '</p>' + (partial ? '<p class="op-warn"><b>Incomplete.</b> The brand data identifies only ' + pct(cover, 0) + ' of the battery-electric sales: where a source gives the electric and the combustion version one name, they count as combustion. Read the order with care.</p>' : '') + '<table class="op-t op-carry"><thead><tr><th>Brand</th><th title="Battery-electric part of the brand\'s own sales">BEV in own range</th><th></th><th>Slice of BEVs</th></tr></thead><tbody>' +
        t5.map(b => '<tr><td class="nm">' + esc(b.brand) + '</td><td>' + pct(b.bev / b.total) + '</td><td class="barc"><span class="op-bar"><span class="op-mix" style="width:' + (b.bev / mx * 100) + '%"><i style="width:100%;background:var(--f-bev)"></i></span></span></td><td><b>' + pct(b.bev / sum) + '</b></td></tr>').join('') +
        (rest > 0.5 ? '<tr class="mutr"><td class="nm">all others</td><td></td><td></td><td>' + pct(rest / sum) + '</td></tr>' : '') + '</tbody></table>' +
        (!partial && cover !== null && cover < 0.9 ? '<p class="op-foot">Brand data identifies ' + pct(cover, 0) + ' of the country\'s battery-electric sales.</p>' : '');
    }
  }
  function dataWindowMarketBev(w){
    const I = info(S.country);
    if(w.months){ const d = I.win(w.months); return d && d.bev; }
    const r = I.annual[w.year] || I.ytdRow[w.year]; return r && +r.bev;
  }

  function sameWindowTotal(w){
    const c = S.country, sum = rows => rows.reduce((a, r) => a + (+r.total || 0), 0);
    if(w.months){
      const M = MANUFACTURER_MONTHLY[c] || [], set = new Set(w.months), have = new Set(M.map(r => idxOf(r.year_month)));
      if(w.months.every(i => have.has(i))) return sum(M.filter(r => set.has(idxOf(r.year_month))));
    }
    if(w.year){ const rows = (MANUFACTURER_YEARLY[c] || []).filter(r => r.year === w.year); if(rows.length) return sum(rows); }
    const I = info(c), d = w.months ? I.win(w.months) : null, r = w.year && (I.annual[w.year] || I.ytdRow[w.year]);
    return d ? d.total : r ? +r.total : 0;
  }

  const uyTesla = m => S.country === 'Uruguay' && m.brand === 'Tesla';
  function modelTable(title, sub, list, total, field, foot, plain, link){
    const mx = list.length ? list[0][field] : 1;
    return head('<h3>' + title + '</h3>', link) + '<p class="op-sub">' + sub + '</p><div class="op-scroll"><table class="op-t"><thead><tr><th>#</th><th>Model</th><th></th><th>Units</th><th>' + (field === 'bev' ? 'of BEVs' : 'Share') + '</th></tr></thead><tbody>' +
      list.map((m, i) => '<tr><td class="rk">' + (i + 1) + '</td><td class="nm"><span class="br">' + esc(m.brand) + '</span> ' + esc(m.model) + (uyTesla(m) ? '<b style="font-size:22px;line-height:0;color:#e8590c" title="Estimated Model 3 / Model Y split">*</b>' : '') + '</td><td class="barc"><span class="op-bar">' +
        (field === 'bev' || plain ? '<span class="op-mix" style="width:' + (m[field] / mx * 100) + '%"><i style="width:100%;background:var(' + (field === 'bev' ? '--f-bev' : '--accent') + ')"></i></span>' : mixBar(m, m.total / mx * 100)) +
        '</span></td><td>' + num(m[field]) + '</td><td>' + (total ? pct(m[field] / total) : '–') + '</td></tr>').join('') + '</tbody></table></div>' + (foot ? '<p class="op-foot">' + foot + '</p>' : '') +
      (list.some(uyTesla) ? '<p class="op-warn"><b style="font-size:20px;color:#e8590c">*</b> <b>The Model 3 / Model Y split is ESTIMATED: SUCIVE gives only the Tesla total, which we split like Tesla Shanghai\u2019s exports of September to November 2026 (47% Model 3, 53% Model Y).</b></p>' : '') +
      (S.country === 'Uruguay' ? '<p class="op-foot">Tesla is not reported by ACAU: it is added from SUCIVE plate registrations for October (288) and November 2026 (1,496), all battery electric. Our figures do NOT include Tesla before October 2026 (SUCIVE shows 1 registered in June and none in September). The two sources count differently (dealer sales vs plate registrations).</p>' : '');
  }
  function renderModels(s){
    const a = $('op-models'), b = $('op-evmodels'); if(!a) return;
    if(!S.models){ a.innerHTML = '<h3>Best-selling models</h3><p class="op-none">' + (S.models === false ? 'The model data could not be loaded.' : 'Loading models…') + '</p>'; b.innerHTML = ''; return; }
    const mm = S.models.monthly, my = S.models.yearly;
    const w = dataWindow(mm, my, S.country, s);
    if(!w){ a.innerHTML = '<h3>Best-selling models</h3><p class="op-none">No model data for this country and period.</p>'; b.innerHTML = ''; return; }
    const g = group(w.rows, modelKey);
    const total = Math.max(sameWindowTotal(w), g.total), covered = g.total / total;
    const top = g.list.slice().sort((x, y) => y.total - x.total).slice(0, 10);
    if(!top.length){ a.innerHTML = '<h3>Best-selling models</h3><p class="op-none">No model data for this country and period.</p>'; b.innerHTML = ''; return; }
    const covers = covered >= 0.98 ? '' : 'The model list covers ' + pct(covered, 0) + ' of all sales in this window; shares are of all sales.';
    const warn = (covered < 0.5 ? '<p class="op-warn"><b>Partial list.</b> Only ' + pct(covered, 0) + ' of sales are identified by model here, so this is not a ranking of the whole market.</p>' : '') + spreadWarn(w);
    const cover = evCover(g, w), partial = cover !== null && cover < LOW, per = listPeriod(w);
    a.innerHTML = modelTable('Best-selling models', w.label, top, total, 'total', covers, partial || !splitKnown(g.list), more('every model sold in ' + the(S.country), { period:per, anchor:'mfr-model-section' })).replace('</p>', '</p>' + warn);
    const ev = g.list.filter(m => m.bev > 0).sort((x, y) => y.bev - x.bev).slice(0, 10);
    const dEv = dataWindowMarketBev(w), evSum = Math.max(g.bev, dEv || 0);
    b.innerHTML = ev.length && !(cover === null && !splitKnown(g.list)) ? modelTable('Best-selling BEV models', 'Battery electric only · ' + w.label, ev, evSum, 'bev', cover !== null && cover < 0.9 ? (partial ? 'Incomplete: the model data identifies only ' : 'Model data identifies ') + pct(cover, 0) + ' of the country\'s battery-electric sales.' : '', false, more('all models of ' + the(S.country) + ' ranked by electric sales', { period:per, anchor:'mfr-model-section', sort:'mfr-model-sort-toggle' }))
      : '<h3>Best-selling BEV models</h3><p class="op-none">The model data for this period has no battery-electric split.</p>';
  }

  /* ---------- sections ---------- */
  function renderRankings(s){
    const box = $('op-rank'); if(!box) return;
    const all = METRICS.map(m => ({ m, list:ranking(m, s) }));
    const avail = all.filter(a => a.list.length > 2 && a.list.some(x => x.c === S.country));
    if(!avail.length){ box.innerHTML = '<h2>Rankings</h2><p class="op-none">No ranking is possible for this period.</p>'; return; }
    let cur = avail.find(a => a.m.key === S.metric) || avail[0];
    const rows = avail.map(a => {
      const i = a.list.findIndex(x => x.c === S.country), n = a.list.length, me = a.list[i], above = a.list[i - 1], below = a.list[i + 1];
      return '<tr tabindex="0" data-metric="' + a.m.key + '" class="' + (a === cur ? 'sel' : '') + '"><td class="nm">' + a.m.label + '<span class="nb">' + [above ? '▲ ' + esc(above.c) + ' ' + a.m.fmt(above.v) : '', below ? '▼ ' + esc(below.c) + ' ' + a.m.fmt(below.v) : ''].filter(Boolean).join(' &nbsp; ') + '</span></td><td><b>' + a.m.fmt(me.v) + '</b></td><td class="rkv"><b>' + ord(i + 1) + '</b> <span>of ' + n + '</span></td><td class="pos"><span><i style="left:' + (n > 1 ? (1 - i / (n - 1)) * 100 : 100) + '%"></i></span></td></tr>';
    }).join('');
    const L = cur.list, me = L.findIndex(x => x.c === S.country);
    let show = L.map((x, i) => i).slice(0, 10);
    if(me >= 10) show = show.slice(0, 8).concat([-1], [me - 1, me, me + 1].filter(i => i >= 8 && i < L.length));
    const mx = Math.max.apply(null, L.map(x => Math.abs(x.v))) || 1;
    const board = show.map(i => { if(i < 0) return '<tr class="gap"><td colspan="4">⋯</td></tr>'; const x = L[i];
      return '<tr class="go' + (x.c === S.country ? ' me' : '') + '" data-country="' + esc(x.c) + '" title="' + stepLabel(x.p) + ' · click to open this country"><td class="rk">' + (i + 1) + '</td><td class="nm">' + flag(x.c, 'op-mfl') + esc(x.c) + (x.p.end !== s.end ? '<sup>' + MON[x.p.end % 12] + '</sup>' : '') + '</td><td class="barc"><span class="op-bar"><span class="op-mix" style="width:' + (Math.abs(x.v) / mx * 100) + '%"><i style="width:100%;background:' + (x.v < 0 ? 'var(--accent-strong)' : x.c === S.country ? 'var(--f-bev)' : 'var(--op-neutral)') + '"></i></span></span></td><td>' + cur.m.fmt(x.v) + '</td></tr>'; }).join('');
    const basis = s.kind === 'month' && comparison(S.country, s);
    const note = s.kind === 'month' ? 'Compared with each country’s latest single month from ' + mLabel(s.end - 2) + ' to ' + mLabel(s.end) + ' (a small month name marks an earlier one).' +
      (basis ? ' The changes compare each month with ' + (basis.basis === 'yoy' ? 'the same month a year earlier.' : 'the month before.') : '') + ' French overseas departments are not ranked.' :
      (s.kind === 'year' ? 'Compared with every country that has ' + Math.floor(s.end / 12) + ' data.' : 'Compared with each country’s latest 12 months ending ' + mLabel(s.end - 2) + ' to ' + mLabel(s.end) + ' (a small month name marks an earlier end).') +
      (s.kind === 'ytd' ? ' This country has less than 12 months here, so volume rankings are left out.' : '') + ' The changes use each country’s closest like-for-like earlier period. French overseas departments are not ranked.';
    box.innerHTML = head('<h2>' + esc(S.country) + ' on the world scale</h2>', more('the powertrain shares of every country', { period:mixPeriod(s), anchor:'elec-share-card', world:true })) + '<p class="op-sub">Pick a measure to list the countries ahead; pick a country to open its brief.</p><div class="op-two rk2"><div class="op-scroll"><table class="op-t op-ranks"><thead><tr><th>Measure</th><th>Value</th><th>Rank</th><th></th></tr></thead><tbody>' + rows + '</tbody></table></div><div><div class="op-boardh">' + cur.m.label + ' · country table</div><div class="op-scroll"><table class="op-t op-board"><tbody>' + board + '</tbody></table></div></div></div><p class="op-foot">' + note + '</p>';
    box.querySelectorAll('tr[data-metric]').forEach(tr => { const f = () => { S.metric = tr.dataset.metric; renderRankings(s); }; tr.onclick = f; tr.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); f(); } }; });
    box.querySelectorAll('tr[data-country]').forEach(tr => tr.onclick = () => { if(tr.dataset.country !== S.country) pickCountry(tr.dataset.country); });
  }

  function compareStrip(s){
    if(!s.data.split) return '';
    const L = ranking(METRICS[0], s); if(L.length < 5) return '';
    const v = L.map(x => x.v).sort((a, b) => a - b), q = p => { const i = p * (v.length - 1), lo = Math.floor(i); return v[lo] + (v[Math.min(lo + 1, v.length - 1)] - v[lo]) * (i - lo); };
    const top = Math.max(0.5, Math.ceil(v[v.length - 1] * 10) / 10), W = 700, H = 96, X = a => 14 + (W - 28) * a / top, base = 62;
    const mine = L.findIndex(x => x.c === S.country);
    const refs = [S.country].concat(['Norway','China','Germany','United States'].filter(c => c !== S.country && L.some(x => x.c === c))).map(c => ({ c, x:X(L.find(z => z.c === c).v), v:L.find(z => z.c === c).v }));
    const placed = [];
    refs.forEach(r => { let lvl = 0; while(placed.some(p => p.lvl === lvl && Math.abs(p.x - r.x) < 26)) lvl++; r.lvl = lvl; placed.push(r); });
    let o = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="BEV share across countries">';
    o += '<line x1="' + X(v[0]) + '" x2="' + X(v[v.length - 1]) + '" y1="' + base + '" y2="' + base + '" stroke="var(--text-muted)"/><rect x="' + X(q(.25)) + '" y="' + (base - 9) + '" width="' + (X(q(.75)) - X(q(.25))) + '" height="18" fill="var(--surface-alt)" stroke="var(--text-muted)"/><line x1="' + X(q(.5)) + '" x2="' + X(q(.5)) + '" y1="' + (base - 9) + '" y2="' + (base + 9) + '" stroke="var(--text)" stroke-width="2"/>';
    L.forEach(x => o += '<line x1="' + X(x.v) + '" x2="' + X(x.v) + '" y1="' + (base + 13) + '" y2="' + (base + 19) + '" stroke="var(--text-muted)" opacity=".7"><title>' + esc(x.c) + ' ' + pct(x.v) + '</title></line>');
    refs.slice().reverse().forEach(r => { const y = base - 20 - r.lvl * 17, me = r.c === S.country;
      o += '<g><title>' + esc(r.c) + ' ' + pct(r.v) + '</title><line x1="' + r.x + '" x2="' + r.x + '" y1="' + y + '" y2="' + (base + 10) + '" stroke="' + (me ? 'var(--f-bev)' : 'var(--text-muted)') + '" stroke-width="' + (me ? 3 : 1) + '"/>' +
        (iso(r.c) ? '<image href="https://flagcdn.com/w40/' + iso(r.c) + '.png" crossorigin="anonymous" x="' + (r.x - (me ? 12 : 9)) + '" y="' + (y - (me ? 13 : 10)) + '" width="' + (me ? 24 : 18) + '" height="' + (me ? 16 : 12) + '" preserveAspectRatio="none"/>' : '<circle cx="' + r.x + '" cy="' + y + '" r="5" fill="var(--f-bev)"/>') + '</g>'; });
    for(let t = 0; t <= top + 1e-9; t += top > 0.6 ? 0.25 : 0.1) o += '<text x="' + X(t) + '" y="' + (H - 3) + '" text-anchor="middle" class="ax">' + Math.round(t * 100) + '%</text>';
    o += '</svg>';
    return '<section class="op-sec">' + head('<h2>The global spread</h2>', more('the world map of battery-electric shares', { period:mixPeriod(s), anchor:'map-card', world:true })) + '<p class="op-sub">' + L.length + ' countries side by side' + (s.kind === 'month' ? ' (latest single month)' : '') + '. Half of them fall inside the box; the bold line is the median. Flags: ' + refs.map(r => esc(r.c)).join(', ') + '.</p><div class="op-cmp"><div class="op-cmpl"><b>BEV market share</b><span><b>' + esc(S.country) + ' ' + pct(L[mine].v) + '</b> · ' + ord(mine + 1) + ' of ' + L.length + '</span><span>Median country: ' + pct(q(.5)) + '</span></div><div>' + o + '</div></div></section>';
  }

  function longView(s){
    const I = info(S.country), y = Math.floor(s.end / 12);
    const years = Object.keys(I.annual).map(Number).sort((a, b) => a - b).slice(-10);
    const lastY = years.length ? years[years.length - 1] : 0;
    const list = years.map(yy => ({ yy, d:agg([I.annual[yy]]), proj:false }));
    Object.keys(I.proj).map(Number).filter(yy => yy > lastY).forEach(yy => list.push({ yy, d:agg([I.proj[yy]]), proj:true }));
    const sp = list.filter(x => x.d.split), parts = [];
    const lab = x => '’' + String(x.yy).slice(2) + (x.proj ? '*' : '');
    if(sp.length > 1) parts.push('<div><div class="op-boardh">BEV market share, year by year</div>' + barsChart(sp.map(x => ({ label:lab(x), hatched:x.proj, sel:x.yy === y, top:pct(share(x.d, 'bev'), share(x.d, 'bev') < .1 ? 1 : 0), parts:[['bev', share(x.d, 'bev')]], title:x.yy + (x.proj ? ' (projected)' : '') + ': BEV ' + pct(share(x.d, 'bev')) })), { id:'ev', aria:'BEV share of new cars by year' }) + '</div>');
    const vol = list.filter(x => x.d.total > 0);
    if(vol.length > 1) parts.push('<div><div class="op-boardh">Annual new-car volume</div>' + barsChart(vol.map(x => ({ label:lab(x), hatched:x.proj, sel:x.yy === y, top:compact(x.d.total), parts:[['total', x.d.total]], title:x.yy + (x.proj ? ' (projected)' : '') + ': ' + num(x.d.total) + ' new cars' })), { id:'vol', aria:'New car sales by year' }) + '</div>');
    let fleet = '';
    const F = typeof CARS_ON_ROAD !== 'undefined' && CARS_ON_ROAD[S.country];
    if(F){
      const at = yy => F.find(r => r.year === yy), sh = r => r.bev / (r.bev + r.nonBev);
      const pick = [...new Set([y, 2030, 2035, 2040])].filter(yy => yy >= y && at(yy));
      if(pick.length) fleet = '<div class="op-fleet">' + head('<div class="op-boardh">Electric share of the cars in circulation (BEV)</div>', hasTrend(S.country) ? more('the cars on the road in ' + the(S.country) + ', year by year', { period:mixPeriod(s), anchor:'cars-on-road-card' }) : '') + '<div class="op-fleetrow">' + pick.map(yy => { const r = at(yy), real = r.method === 'REAL';
        return '<div><span>' + yy + '</span><b>' + pct(sh(r), sh(r) < .1 ? 1 : 0) + '</b><small>' + compact(r.bev) + ' of ' + compact(r.bev + r.nonBev) + ' cars<br>' + (real ? 'observed' : 'estimate') + '</small></div>'; }).join('') + '</div><p class="op-foot">The fleet turns over far more slowly than new sales. Years ahead come from this site’s own model, not from an official forecast.</p></div>';
    }
    if(!parts.length && !fleet) return '';
    return '<section class="op-sec">' + head('<h2>Past years and road ahead</h2>', hasTrend(S.country) ? more('the powertrain history of ' + the(S.country), { period:mixPeriod(s), anchor:'mix-trend-card' }) : '') + '<div class="op-two even">' + parts.join('') + '</div>' + (list.some(x => x.proj) ? '<p class="op-foot">* Striped bar: our full-year estimate, built on the months published so far.</p>' : '') + fleet + '</section>';
  }

  function render(){
    const c = S.country, I = info(c), a = steps(), k = stepIndex(), s = a[k], d = s.data, y = Math.floor(s.end / 12), cm = comparison(c, s);
    $('op-slider').max = a.length - 1; $('op-slider').value = k; $('op-slider').disabled = a.length < 2;
    $('op-prev').disabled = k === 0; $('op-next').disabled = k === a.length - 1;
    $('op-period').textContent = stepLabel(s) + (k === a.length - 1 ? ' · latest' : '');
    $('op-first').textContent = a[0].kind === 'year' ? Math.floor(a[0].end / 12) : mLabel(a[0].end);
    $('op-last').textContent = a[a.length - 1].kind === 'year' ? Math.floor(a[a.length - 1].end / 12) : mLabel(a[a.length - 1].end);
    $('op-country').value = c;
    document.title = c + ' — Single Country One Pager';
    [...$('op-mode').children].forEach(b => { const m = b.dataset.mode, on = (m === 'month') === monthly(); b.classList.toggle('active', on); b.setAttribute('aria-pressed', on);
      if(m === 'month'){ b.disabled = !I.msteps.length; b.title = I.msteps.length ? 'The same board for one month: the latest available, or the month picked on the slider' : 'No monthly data for ' + c; } });
    const full = $('op-full');                                      // the whole Electrification by Country page for this country
    // (a totals-only country has no trend there: land on its brand section instead)
    full.href = mixHref({ period:mixPeriod(s), anchor:hasTrend(c) ? 'focus-stats-card' : 'mfr-section' });
    full.title = 'Click to see the complete data for ' + the(c) + ' on the Electrification by Country page';

    const through = s.kind === 'year' ? 'December ' + y : MONTH[s.end % 12] + ' ' + y;
    const cont = (typeof POPULATION_ENERGY !== 'undefined' && POPULATION_ENERGY[c] && POPULATION_ENERGY[c].continent) || '';
    let o = '<header class="op-head">' + flag(c, 'op-bigfl') + '<div class="op-name"><div class="op-title">' + esc(c) + '</div><div class="op-kicker">' + (cont ? cont + ' · ' : '') + 'The Road to Electric</div></div><div id="op-map" class="op-map"></div><div class="op-through"><span>Figures up to</span><b>' + through + '</b></div></header>';

    const bevS = share(d, 'bev');
    if(d.split){
      const bits = [];
      if(cm && cm.cur.split && cm.prev.split){
        const ch = f => (share(cm.cur, f) - share(cm.prev, f)) * 100, db = ch('bev');
        const other = ['petrol','diesel','hev','phev'].filter(f => cm.cur[f] || cm.prev[f]).map(f => [f, ch(f)]).sort((x, z) => Math.abs(z[1]) - Math.abs(x[1]))[0];
        const word = v => Math.abs(v) < 0.05 ? 'held steady' : (v > 0 ? 'gained ' : 'lost ') + Math.abs(v).toFixed(1) + ' points';
        bits.push(cm.curLabel + ' against ' + cm.prevLabel + ': battery electric ' + word(db) + (other ? ' of market share, ' + FUEL_LABEL[other[0]].toLowerCase() + ' ' + word(other[1]) : ' of market share') + '.');
      }else bits.push(stepLabel(s) + ': ' + num(d.total) + ' new cars.');
      o += '<h1 class="op-headline">' + fraction(bevS) + '</h1><p class="op-lead">' + bits.join(' ') + '</p>';
    }else{
      const g = cm && cm.same && cm.prev.total ? (cm.cur.total / cm.prev.total - 1) * 100 : null;
      o += '<h1 class="op-headline">' + compact(d.total) + ' new cars' + (g === null ? '' : ', ' + (g >= 0 ? 'up ' : 'down ') + Math.abs(g).toFixed(1) + '%') + '.</h1><p class="op-lead">' + stepLabel(s) + (g === null ? '' : ' · set against ' + cm.prevLabel) + '. Sales here are not broken down by powertrain.</p>';
    }

    // key figures + mix over time
    const monthRow = s.kind === 'month' ? null : I.months.get(s.end);
    const last12 = s.kind === 'month' ? I.win(range(s.end - 11, s.end)) : null, prevM = s.kind === 'month' && cm && cm.basis === 'yoy' ? I.msteps.find(x => x.end === s.end - 1) : null;
    const ytdD = I.win(range(idx(y, 1), s.end)), mo = s.end % 12 + 1;
    const growth = cm && cm.same && cm.prev.total ? (cm.cur.total / cm.prev.total - 1) * 100 : null;
    const pop = popOf(c);
    let key = '<div class="op-key1">';
    if(d.split){
      key += '<div class="op-lab">BEV market share</div><div class="op-big">' + (bevS * 100).toFixed(1) + '<small>%</small></div><div class="op-lab2">' + stepLabel(s) + '</div>';
      if(cm && cm.cur.split && cm.prev.split){ const ch = (share(cm.cur, 'bev') - share(cm.prev, 'bev')) * 100; key += '<div class="op-chip ' + cls(ch) + '">' + signed(ch) + ' pts · ' + versus(cm, s) + '</div>'; }
      if(monthRow && s.kind !== 'year' && +monthRow.total) key += '<div class="op-kv">' + mLabel(s.end) + ' alone: <b>' + pct(monthRow.bev / monthRow.total) + '</b></div>';
      if(prevM && prevM.data.split) key += '<div class="op-kv">Previous month (' + mLabel(prevM.end) + '): <b>' + pct(share(prevM.data, 'bev')) + '</b></div>';
      if(ytdD && (s.kind === 't12' && mo < 12 || s.kind === 'month' && mo > 1) && ytdD.split) key += '<div class="op-kv">So far in ' + y + ' (Jan–' + MON[mo - 1] + '): <b>' + pct(share(ytdD, 'bev')) + '</b></div>';
      if(last12 && last12.split) key += '<div class="op-kv">Rolling 12 months: <b>' + pct(share(last12, 'bev')) + '</b></div>';
    }
    key += '<div class="op-vol"><div class="op-lab">New-car volume</div><div class="op-mid">' + num(d.total) + '</div>' +
      (growth === null ? '' : '<div class="op-kv"><b class="' + cls(growth) + '">' + signed(growth) + '%</b> ' + versus(cm, s) + '</div>') +
      (d.split && d.bev ? '<div class="op-kv">Battery electric: <b>' + num(d.bev) + '</b></div>' : '') +
      (pop && s.kind !== 'ytd' ? '<div class="op-kv">' + (d.total / pop * 1000).toFixed(s.kind === 'month' ? 2 : 1) + ' new cars for every 1,000 residents' + (s.kind === 'month' ? ' in the month' : '') + '</div>' : '') + '</div>' +
      (hasTrend(c) ? '<div class="op-keymore">' + more('market share, growth and ranks of ' + the(c), { period:mixPeriod(s), anchor:'focus-stats-card' }) + '</div>' : '') + '</div>';

    const series = a.slice(0, k + 1).filter(x => x.data.split && x.end > s.end - (s.kind === 'month' ? 36 : 12 * 9));
    let chart = '';
    if(d.split && series.length) chart = '<div class="op-chart"><div class="op-h"><div class="op-boardh">' + (s.kind === 'month' ? 'Powertrain mix, month after month' : series.every(x => x.kind === 'year') ? 'Powertrain mix, year after year' : series.some(x => x.kind === 'year') ? 'Powertrain mix: calendar years, then rolling 12 months' : series.every(x => x.kind === 't12') ? 'Powertrain mix, rolling 12 months' : 'Share by powertrain, year to date') + '</div>' + more('the powertrain trend of ' + the(c), { period:mixPeriod(s), anchor:'mix-trend-card' }) + '</div>' + mixChart(series) + '</div>';
    else if(!d.split) chart = '';
    o += '<div class="op-hero' + (chart ? '' : ' solo') + '">' + key + chart + '</div>';
    if(d.split && s.kind !== 'year'){
      const ms = I.msteps.filter(x => x.end > s.end - 12 && x.end <= s.end && x.data.split).map(x => ({ i:x.end, v:share(x.data, 'bev') }));
      if(ms.length > 2){ const lo = ms.reduce((p, q) => q.v < p.v ? q : p), hi = ms.reduce((p, q) => q.v > p.v ? q : p);
        o += '<p class="op-fluct">Best and weakest of the latest ' + ms.length + ' months for BEV share: <b>' + pct(hi.v) + '</b> in ' + mLabel(hi.i) + ', <b>' + pct(lo.v) + '</b> in ' + mLabel(lo.i) + '.</p>'; }
    }

    // who gained / lost + who sells the BEVs
    let gl = '';
    if(d.split){
      if(cm && cm.cur.split && cm.prev.split){
        const rows = FUELS.filter(f => cm.cur[f] || cm.prev[f]).map(f => ({ f, ch:(share(cm.cur, f) - share(cm.prev, f)) * 100, now:share(cm.cur, f) }));
        const mx = Math.max.apply(null, rows.map(r => Math.abs(r.ch))) || 1, anyNeg = rows.some(r => r.ch < 0), zero = anyNeg ? 50 : 0;
        gl = head('<h3>Powertrain scorecard</h3>', more('every powertrain of ' + the(c) + ', in shares and units', { period:mixPeriod(s), anchor:'elec-share-card' })) + '<p class="op-sub">Market-share points won or lost, ' + cm.curLabel + ' against ' + cm.prevLabel + '.</p><table class="op-t op-gl"><thead><tr><th></th><th></th><th>Shift (pts)</th><th>Share, ' + cm.curLabel + '</th></tr></thead><tbody>' +
          rows.map(r => '<tr><td class="nm">' + FUEL_LABEL[r.f] + '</td><td class="barc"><span class="op-div"><i style="background:' + fc(r.f) + ';' + (r.ch >= 0 ? 'left:' + zero + '%' : 'right:' + (100 - zero) + '%') + ';width:' + (Math.abs(r.ch) / mx * (anyNeg ? 50 : 100)) + '%"></i><em style="left:' + zero + '%"></em></span></td><td><b>' + signed(r.ch) + '</b></td><td>' + pct(r.now) + '</td></tr>').join('') + '</tbody></table>';
      }else{
        gl = head('<h3>Powertrain split</h3>', more('every powertrain of ' + the(c) + ', in shares and units', { period:mixPeriod(s), anchor:'elec-share-card' })) + '<p class="op-sub">There is no earlier period to set this against.</p><table class="op-t op-gl"><tbody>' + FUELS.filter(f => d[f]).map(f => '<tr><td class="nm">' + FUEL_LABEL[f] + '</td><td class="barc"><span class="op-div"><i style="background:' + fc(f) + ';left:0;width:' + share(d, f) * 100 + '%"></i></span></td><td><b>' + pct(share(d, f)) + '</b></td><td>' + num(d[f]) + '</td></tr>').join('') + '</tbody></table>';
      }
    }
    o += '<section class="op-sec op-two' + (gl ? '' : ' solo') + '">' + (gl ? '<div>' + gl + '</div>' : '') + '<div id="op-carries"></div></section>';
    o += '<section class="op-sec"><div id="op-brands"></div></section>';
    o += '<section class="op-sec op-two even op-page2"><div id="op-models"></div><div id="op-evmodels"></div></section>';
    o += '<section class="op-sec" id="op-rank"></section>';
    o += compareStrip(s);
    o += longView(s);

    const srcRow = s.kind === 'year' ? I.annual[y] : (I.ytdRow[y] || I.annual[y]);
    let src = (srcRow && srcRow.source) || ''; if(src.length > 260){ const cut = src.slice(0, 260); src = cut.slice(0, Math.max(cut.lastIndexOf('. '), cut.lastIndexOf('; '), cut.lastIndexOf(' '))) + ' …'; }
    if(s.fromBrands) src += (src ? ' ' : '') + '(Monthly totals here are the sum of the brand list.)';
    o += '<footer class="op-footer"><p><b>Glossary:</b> a BEV runs on its battery alone; a PHEV has an engine and a battery you can plug in; a hybrid’s battery cannot be plugged in; ICE means a combustion engine. Percentages refer to new registrations or sales.</p>' +
      '<p><b>Data from:</b> ' + (src ? esc(src) : 'national and industry sources') + '. Coverage varies from country to country; details are on the Electrification by Country page.</p><p class="op-brandline"><b>Road to Electric</b> · roadtoelectric.github.io · figures up to ' + through + '</p></footer>';
    $('op-sheet').innerHTML = o;
    renderBrands(s); renderModels(s); renderRankings(s); drawMap();
  }

  /* ---------- mini map ---------- */
  let world = null;
  function drawMap(){
    const el = $('op-map'); if(!el || !world || !window.d3) return;
    const name = f => MAP_ALIAS[f.properties.name] || f.properties.name, me = world.find(f => name(f) === S.country);
    if(!me){ el.innerHTML = ''; return; }
    let main = me;
    if(me.geometry.type === 'MultiPolygon') main = me.geometry.coordinates.map(p => ({ type:'Feature', geometry:{ type:'Polygon', coordinates:p } })).sort((a, b) => d3.geoArea(b) - d3.geoArea(a))[0];
    const W = 132, H = 86, ct = d3.geoCentroid(main);
    const pr = d3.geoAzimuthalEqualArea().rotate([-ct[0], -ct[1]]).fitExtent([[30, 18], [W - 30, H - 18]], main).clipExtent([[0, 0], [W, H]]);
    if(pr.scale() > 900) pr.scale(900).translate([W / 2, H / 2]);
    pr.clipAngle(90);
    const path = d3.geoPath(pr);
    el.innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" aria-hidden="true">' + world.map(f => { const d = path(f); return d ? '<path d="' + d + '" fill="' + (f === me ? 'var(--f-bev)' : 'var(--op-land)') + '" stroke="var(--surface)" stroke-width=".4"/>' : ''; }).join('') + '</svg>';
  }

  /* ---------- controls ---------- */
  function setEnd(k){ const a = steps(); k = Math.max(0, Math.min(a.length - 1, k)); S.end = k === a.length - 1 ? 'latest' : ymOf(a[k].end); render(); }
  function pickCountry(c){ S.country = c; render(); if(window.FilterMemory) FilterMemory.sync(); }
  const sel = $('op-country');
  const byCont = {}; allCountries.forEach(c => { const g = (typeof POPULATION_ENERGY !== 'undefined' && POPULATION_ENERGY[c] && POPULATION_ENERGY[c].continent) || (/^France - /.test(c) ? 'French overseas' : 'Other'); (byCont[g] = byCont[g] || []).push(c); });
  sel.innerHTML = Object.keys(byCont).sort((a, b) => (a === 'Other') - (b === 'Other') || a.localeCompare(b)).map(g => '<optgroup label="' + g + '">' + byCont[g].map(c => '<option value="' + esc(c) + '">' + esc(c) + '</option>').join('') + '</optgroup>').join('');
  sel.value = S.country;
  sel.addEventListener('change', () => pickCountry(sel.value));
  $('op-slider').addEventListener('input', e => setEnd(+e.target.value));
  $('op-prev').addEventListener('click', () => setEnd(stepIndex() - 1));
  $('op-next').addEventListener('click', () => setEnd(stepIndex() + 1));
  document.addEventListener('keydown', e => {
    if(e.altKey || e.ctrlKey || e.metaKey || (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') || /^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName)) return;
    e.preventDefault(); setEnd(stepIndex() + (e.key === 'ArrowLeft' ? -1 : 1));
  });
  $('op-print').addEventListener('click', () => window.print());
  $('op-mode').addEventListener('click', e => { const b = e.target.closest('button'); if(!b || b.disabled) return;
    const was = S.mode; S.mode = b.dataset.mode; if(S.mode === 'month' && was !== 'month') S.end = 'latest';          // "Current month" opens on the latest one
    render(); });

  render();
  if(window.FilterMemory){
    FilterMemory.attach([
      { key:'country', sel:'#op-country', type:'select' },
      { key:'mode', type:'fn', get:() => S.mode, set:v => { S.mode = v === 'month' ? 'month' : '12m'; render(); } },
      { key:'period', type:'fn', get:() => S.end, set:v => { S.end = v; render(); } }
    ]);
    FilterMemory.restore();
  }
  const qs = new URLSearchParams(location.search);               // plain links: country-one-pager.html?country=Norway&period=2025-12&mode=month
  if(qs.get('country') && allCountries.includes(qs.get('country'))){ S.country = qs.get('country'); S.end = /^\d{4}-\d{2}$/.test(qs.get('period') || '') ? qs.get('period') : 'latest'; S.mode = qs.get('mode') === 'month' ? 'month' : '12m'; render();
    qs.delete('country'); qs.delete('period'); qs.delete('mode'); qs.delete('fm');   // from here on the address follows the filters (?fm=), so the plain parameters must not override them on reload
    history.replaceState(null, '', location.pathname + (qs.toString() ? '?' + qs : '') + location.hash); if(window.FilterMemory) FilterMemory.sync(); }

  const load = src => new Promise((ok, no) => { const t = document.createElement('script'); t.src = src; t.onload = ok; t.onerror = no; document.head.appendChild(t); });
  Promise.all([load('assets/manufacturer-model-monthly-data.js'), load('assets/manufacturer-model-yearly-data.js')]).then(() => {
    if(window.RTEPrivate) RTEPrivate.merge();                     // local-only data (assets/rte-private.js)
    S.models = { monthly:MANUFACTURER_MODEL_MONTHLY, yearly:MANUFACTURER_MODEL_YEARLY }; renderModels(steps()[stepIndex()]);
  }).catch(e => { console.error(e); S.models = false; renderModels(steps()[stepIndex()]); });
  if(window.d3 && window.topojson) fetch('assets/countries-50m.json').then(r => r.json()).then(t => { world = topojson.feature(t, t.objects.countries).features; drawMap(); }).catch(() => {});
})();
