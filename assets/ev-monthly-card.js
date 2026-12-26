// Draws the monthly tracker card (#monthly) from EVTM (assets/ev-trucks-monthly.js). Shared by the trucks page and the vans + buses page.
// The card's data-scope sets the first class shown (all, heavy, van, bus); EVMonthly.setScope() changes it from outside.
(function(){
const CARD = document.getElementById('monthly'); if(!CARD) return;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const fmt = n => n == null ? '–' : Math.round(n).toLocaleString('en-US');
const pct = n => n == null ? '–' : (n >= 10 ? Math.round(n) : n >= 1 ? n.toFixed(1).replace(/\.0$/, '') : n.toFixed(2).replace(/0+$/, '').replace(/\.$/, '')) + '%';
function setSeg(id, v, cb){ document.querySelectorAll('#' + id + ' button').forEach(b => b.classList.toggle('active', b.dataset.v === v)); cb(); }

// ---------- monthly tracker (assets/ev-trucks-monthly.js, scripts/ev_trucks/fetch_monthly.py) ----------
let moScope = CARD.dataset.scope || 'all', moView = 'share'; const moOff = new Set();
const MON3 = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const ymLbl = k => MON3[+k.slice(5) - 1] + ' ' + k.slice(0, 4), ymShort = k => MON3[+k.slice(5) - 1];
const ACEA_NAMES = { 'United Kingdom':'UK' };
function moSeries(){
  const M = (typeof EVTM === 'undefined') ? null : EVTM; if(!M) return null;
  const hv = moScope === 'heavy', pre = { all:'', heavy:'heavy_', van:'van_', bus:'bus_' }[moScope], fT = pre + 'total', fE = pre + 'el', win = moScope === 'bus' ? 6 : 3;   // buses: small numbers, longer average
  const xs = M.months.filter(k => k >= '2024-01');
  const ser = Object.entries(M.countries).filter(([, c]) => Object.values(c.rows).some(r => r[fT])).map(([code, c]) => {
    const g = k => c.rows[k] && c.rows[k][fT] ? c.rows[k] : null;
    const vals = xs.map((k, i) => {
      const r = g(k); if(!r) return null;
      if(moView === 'units') return r[fE];
      if(moView === 'share') return 100 * r[fE] / r[fT];
      let e = 0, t = 0, n = 0; for(let j = Math.max(0, i - win + 1); j <= i; j++){ const q = g(xs[j]); if(q){ e += q[fE]; t += q[fT]; n++; } }
      return n === win && t ? 100 * e / t : null;
    });
    const tractor = hv && c.heavyDef === 'tractor';   // these countries publish semi-tractors only: shown dashed, never ranked with the others
    return { code, name:c.name + (tractor ? ' (semi-tractors)' : ''), short:c.name, color:c.color, vals, c, tractor, last:Object.keys(c.rows).filter(k => c.rows[k][fT]).sort().pop() };
  });
  return { M, xs, ser, hv, fT, fE, win };
}
function monthly(){
  const S = moSeries(), host = document.getElementById('mo-chart'); if(!S){ document.getElementById('monthly').style.display = 'none'; return; }
  const { M, xs, ser, hv, fT, fE, win } = S, units = moView === 'units', trucks = moScope === 'all' || hv;
  const ak = moScope, noun = trucks ? 'trucks' : moScope === 'van' ? 'vans' : 'buses';   // ak = key of this class in the ACEA table
  document.getElementById('mo-avg').textContent = win + '-month average';
  const china = !trucks ? [] : Object.entries(M.china.months).map(([k, v]) => ({ k, v: units ? null : v.share })).filter(p => p.v != null && xs.includes(p.k));
  const euPts = units ? [] : hv ? [{ k:'2026-09', v: 100 * M.aceaQ3.rows.EU.heavy[0] / M.aceaQ3.rows.EU.heavy[2], lbl:'EU Jan–Sep' }]
    : (moScope === 'van' ? M.eu.ytdVan : moScope === 'bus' ? M.eu.ytdBus : M.eu.ytd).map(p => ({ k:p.to, v:p.share, lbl:'EU Jan–' + ymShort(p.to) }));
  // legend (click to hide a line)
  const lg = ser.map(s => `<span class="tg${moOff.has(s.code) ? ' off' : ''}" data-c="${s.code}"><i style="background:${s.color}"></i>${esc(s.name)}</span>`);
  if(!units){ if(trucks) lg.push(`<span class="tg${moOff.has('cn') ? ' off' : ''}" data-c="cn"><i style="background:repeating-linear-gradient(90deg,#7c3aed 0 5px,transparent 5px 8px)"></i>China, heavy trucks (press)</span>`);
    lg.push(`<span class="tg${moOff.has('eu') ? ' off' : ''}" data-c="eu"><i class="sq" style="background:#0f172a;transform:rotate(45deg);width:9px;height:9px"></i>EU year to date (ACEA)</span>`); }
  document.getElementById('mo-lg').innerHTML = lg.join('');
  const vis = ser.filter(s => !moOff.has(s.code)), showCn = !units && trucks && !moOff.has('cn'), showEu = !units && !moOff.has('eu');
  const W = 720, H = 300, m = { t:14, r:118, b:30, l:44 };
  const el = d3.select(host).html(''), svg = el.append('svg').attr('viewBox', `0 0 ${W} ${H}`).attr('role', 'img').attr('aria-label', `Monthly electric share of new ${noun} by country`);
  const x = d3.scaleLinear([0, xs.length - 1], [m.l, W - m.r]);
  const all = vis.flatMap(s => s.vals.filter(v => v != null)).concat(showCn ? china.map(p => p.v) : [], showEu ? euPts.map(p => p.v) : []);
  const y = d3.scaleLinear([0, (d3.max(all) || 1) * 1.08], [H - m.b, m.t]).nice();
  svg.append('g').attr('class', 'grid').selectAll('line').data(y.ticks(5)).join('line').attr('x1', m.l).attr('x2', W - m.r).attr('y1', d => y(d)).attr('y2', d => y(d));
  const yi = xs.map((k, i) => k.endsWith('-01') ? i : -1).filter(i => i >= 0);
  svg.append('g').selectAll('line').data(yi).join('line').attr('x1', i => x(i)).attr('x2', i => x(i)).attr('y1', m.t).attr('y2', H - m.b).attr('stroke', 'var(--border)');
  svg.append('g').attr('class', 'ax').attr('transform', `translate(0,${H - m.b})`).call(d3.axisBottom(x).tickValues(xs.map((k, i) => i).filter(i => (+xs[i].slice(5) - 1) % 3 === 0)).tickFormat(i => +xs[i].slice(5) === 1 ? xs[i].slice(0, 4) : ymShort(xs[i])).tickSizeOuter(0));
  svg.append('g').attr('class', 'ax').attr('transform', `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(5).tickFormat(units ? d3.format(',') : (d => d + '%')).tickSizeOuter(0));
  const ln = d3.line().defined(d => d != null).x((d, i) => x(i)).y(d => y(d)).curve(d3.curveMonotoneX);
  const vf = v => units ? fmt(v) : pct(v), ends = [];
  vis.forEach(s => {
    svg.append('path').attr('d', ln(s.vals)).attr('fill', 'none').attr('stroke', s.color).attr('stroke-width', s.tractor ? 1.8 : 2.4).attr('stroke-dasharray', s.tractor ? '3 4' : null).attr('stroke-linejoin', 'round').attr('opacity', s.tractor ? .7 : .95);
    let li = -1; s.vals.forEach((v, i) => { if(v != null) li = i; });
    if(li >= 0){ svg.append('circle').attr('cx', x(li)).attr('cy', y(s.vals[li])).attr('r', 3.6).attr('fill', s.color); ends.push({ y:y(s.vals[li]), x:x(li), t:`${s.short}${s.tractor ? '*' : ''} ${vf(s.vals[li])}`, c:s.color }); }
  });
  if(showCn && china.length){
    const cx = china.map(p => [x(xs.indexOf(p.k)), y(p.v)]);
    svg.append('path').attr('d', d3.line()(cx)).attr('fill', 'none').attr('stroke', '#7c3aed').attr('stroke-width', 2.4).attr('stroke-dasharray', '6 4');
    svg.append('g').selectAll('circle').data(cx).join('circle').attr('cx', d => d[0]).attr('cy', d => d[1]).attr('r', 3.6).attr('fill', '#7c3aed');
    const lp = china[china.length - 1]; ends.push({ y:y(lp.v), x:x(xs.indexOf(lp.k)), t:`China ${pct(lp.v)}`, c:'#7c3aed' });
  }
  if(showEu) euPts.forEach(p => { const i = xs.indexOf(p.k); if(i < 0) return;
    svg.append('rect').attr('x', x(i) - 5).attr('y', y(p.v) - 5).attr('width', 10).attr('height', 10).attr('fill', '#0f172a').attr('stroke', '#fff').attr('stroke-width', 1.5).attr('transform', `rotate(45 ${x(i)} ${y(p.v)})`); });
  if(showEu && euPts.length){ const p = euPts[euPts.length - 1]; ends.push({ y:y(p.v), x:x(xs.indexOf(p.k)), t:`EU YTD ${pct(p.v)}`, c:'var(--text)' }); }
  ends.sort((a, b) => a.y - b.y); for(let i = 1; i < ends.length; i++) if(ends[i].y - ends[i - 1].y < 13) ends[i].y = ends[i - 1].y + 13;
  const over = ends.length ? ends[ends.length - 1].y - (H - m.b + 4) : 0; if(over > 0) ends.forEach(e => e.y -= over);
  ends.forEach(e => svg.append('text').attr('x', W - m.r + 6).attr('y', e.y + 4).attr('font-size', 11).attr('font-weight', 800).attr('fill', e.c).text(e.t));
  // hover
  const tip = el.append('div').attr('class', 'tk-ctip'), cross = svg.append('line').attr('stroke', 'var(--text-muted)').attr('stroke-dasharray', '3 3').attr('y1', m.t).attr('y2', H - m.b).style('opacity', 0);
  svg.append('rect').attr('x', m.l).attr('y', m.t).attr('width', W - m.l - m.r).attr('height', H - m.t - m.b).attr('fill', 'transparent')
    .on('pointermove', e => {
      const bb = svg.node().getBoundingClientRect(), i = Math.max(0, Math.min(xs.length - 1, Math.round(x.invert((e.clientX - bb.left) * W / bb.width)))), k = xs[i];
      cross.attr('x1', x(i)).attr('x2', x(i)).style('opacity', 1);
      const lines = vis.filter(s => s.vals[i] != null).sort((a, b) => b.vals[i] - a.vals[i]).map(s => { const r = s.c.rows[k];
        return `<span style="color:${s.color}">●</span> ${esc(s.name)}: <b>${vf(s.vals[i])}</b>` + (units ? '' : ` <span style="opacity:.7">(${moView === 'avg' ? 'this month ' : ''}${fmt(r[fE])} of ${fmt(r[fT])})</span>`); });
      const cn = showCn && M.china.months[k]; if(cn) lines.push(`<span style="color:#7c3aed">●</span> China heavy: <b>${pct(cn.share)}</b>` + (cn.units ? ` <span style="opacity:.7">(${fmt(cn.units)})</span>` : ''));
      const eu = showEu && euPts.find(p => p.k === k); if(eu) lines.push(`◆ ${eu.lbl}: <b>${pct(eu.v)}</b>`);
      tip.html(`<b>${ymLbl(k)}</b>${moView === 'avg' ? ` <span style="opacity:.7">(${win} months to)</span>` : ''}<br>` + (lines.join('<br>') || 'no data')).style('opacity', 1)
        .style('left', (x(i) * bb.width / W > bb.width / 2 ? Math.max(0, x(i) * bb.width / W - 250) : x(i) * bb.width / W + 12) + 'px').style('top', '8px');
    }).on('pointerleave', () => { tip.style('opacity', 0); cross.style('opacity', 0); });
  // KPIs
  const ytd = (s, f1, f2, y) => { const c = s.c, last = s.last; if(c.ytd && c.ytd[f2] != null && c.ytd.to === last){ if(y !== last.slice(0, 4)) return { e:0, t:0, s:null }; return { e:c.ytd[f1], t:c.ytd[f2], s:100 * c.ytd[f1] / c.ytd[f2] }; }
    const mo = +last.slice(5); let e = 0, t = 0; for(let i = 1; i <= mo; i++){ const r = c.rows[y + '-' + String(i).padStart(2, '0')]; if(r){ e += r[f1] || 0; t += r[f2] || 0; } } return { e, t, s: t ? 100 * e / t : null }; };
  const rowsM = ser.map(s => ({ s, a: ytd(s, fE, fT, '2026'), b: ytd(s, fE, fT, '2025') })).filter(r => r.a.t);
  const rowsC = rowsM.filter(r => !r.s.tractor);   // comparable rows only: semi-tractor countries are never ranked
  const acRank = Object.entries(M.aceaQ3.rows).filter(([n, r]) => !['EU', 'EFTA', 'EU + EFTA + UK'].includes(n) && r.heavy[2] >= 500).map(([n, r]) => [n, 100 * r.heavy[0] / r.heavy[2]]).sort((p, q) => q[1] - p[1])[0];
  const top = rowsC.slice().sort((p, q) => q.a.s - p.a.s)[0], fast = rowsC.filter(r => r.b.e >= 100).sort((p, q) => q.a.e / q.b.e - p.a.e / p.b.e)[0];
  const euQ = M.aceaQ3.rows.EU[ak], euS = 100 * euQ[0] / euQ[2], euP = 100 * euQ[1] / euQ[3];
  const cnL = Object.entries(M.china.months).pop(), cnY = M.china.ytd[M.china.ytd.length - 1];
  document.getElementById('mo-kpis').innerHTML = [
    [`EU, Jan–Sep 2026${hv ? ' (16 t+)' : ''}`, pct(euS), `from ${pct(euP)} a year earlier · ${fmt(euQ[0])} ${noun}`],
    trucks && [`China heavy trucks, ${ymLbl(cnL[0])}`, pct(cnL[1].share), `${pct(cnY.share)} for Jan–${ymShort(cnY.to)} · ${fmt(cnY.units)} trucks, +${cnY.growth}%`],
    hv ? [`Highest share in Europe (ACEA, 16 t+)`, pct(acRank[1]), `${acRank[0]}, Jan–Sep 2026`] : top ? [`Highest share, 2026 so far`, pct(top.a.s), `${top.s.short}, Jan–${ymShort(top.s.last)}`] : null,
    fast ? [`Fastest growth, electric units`, '+' + Math.round(100 * (fast.a.e / fast.b.e - 1)) + '%', `${fast.s.short}: ${fmt(fast.a.e)} vs ${fmt(fast.b.e)}`] : null
  ].filter(Boolean).map(k => `<div><span>${k[0]}</span><b>${k[1]}</b><small style="display:block;font-size:11.5px;color:var(--text-muted);margin-top:2px">${k[2]}</small></div>`).join('');
  // table
  const ch = (a, b) => a == null || b == null ? '–' : Math.abs(a - b) < .05 ? '0.0 pts' : `<span class="${a >= b ? 'tk-up' : 'tk-dn'}">${a >= b ? '+' : '−'}${Math.abs(a - b).toFixed(1)} pts</span>`;
  const gr = (a, b) => !b ? '–' : `<span class="${a >= b ? 'tk-up' : 'tk-dn'}">${a >= b ? '+' : '−'}${Math.abs(Math.round(100 * (a / b - 1)))}%</span>`;
  const tr = (n, thr, e, s, s0, chg, g, src) => `<tr><td>${n}</td><td>${thr}</td><td>${e}</td><td><b>${s}</b></td><td>${s0}</td><td>${chg}</td><td>${g}</td><td class="src">${src}</td></tr>`;
  let h = '<thead><tr><th>Market</th><th>Data through</th><th>Electric 2026</th><th>Share 2026</th><th>Share, same months 2025</th><th>Change</th><th>Units vs 2025</th><th>Source</th></tr></thead><tbody>';
  const grp = (title, list) => { if(!list.length) return; h += `<tr class="grp"><td colspan="8">${title}</td></tr>`;
    list.sort((p, q) => q.a.s - p.a.s).forEach(r => { h += tr(esc(r.s.short), ymLbl(r.s.last), fmt(r.a.e), pct(r.a.s), pct(r.b.s), ch(r.a.s, r.b.s), gr(r.a.e, r.b.e), `<a href="${r.s.c.url}" target="_blank" rel="noopener">${esc(r.s.c.source)}</a>`); }); };
  grp(hv ? 'Published every month: trucks over 12 t (16 t in Sweden and Singapore)' : 'Published every month', rowsC);
  grp('Published every month: semi-tractors only, not comparable with the rows above', rowsM.filter(r => r.s.tractor));
  h += `<tr class="grp"><td colspan="8">${trucks ? 'China and the EU' : 'EU'}</td></tr>`;
  if(trucks) h += tr('China (heavy trucks)', ymLbl(cnY.to), fmt(cnY.units), pct(cnY.share), '–', '–', cnY.growth ? `<span class="tk-up">+${cnY.growth}%</span>` : '–', 'Insurance registrations, trade press');
  h += tr('European Union', 'Sep 2026', fmt(euQ[0]), pct(euS), pct(euP), ch(euS, euP), gr(euQ[0], euQ[1]), `<a href="${M.eu.links[0][1]}" target="_blank" rel="noopener">ACEA, quarterly</a>`);
  const monthlyNames = new Set(hv ? [] : rowsM.map(r => r.s.short));   // heavy: keep every country here, it is the only common definition
  const ac = Object.entries(M.aceaQ3.rows).filter(([n, r]) => !['EU', 'EFTA', 'EU + EFTA + UK'].includes(n) && !monthlyNames.has(n) && r[ak][0] >= (moScope === 'van' ? 500 : hv ? 10 : 50)).sort((p, q) => hv ? q[1][ak][0] / q[1][ak][2] - p[1][ak][0] / p[1][ak][2] : q[1][ak][0] - p[1][ak][0]);
  h += `<tr class="grp"><td colspan="8">${hv ? 'Same definition for every country: ACEA, 16 t and over, January–September' : 'Other European markets, quarterly (ACEA, January–September)'}</td></tr>`;
  ac.forEach(([n, r]) => { const v = r[ak], s = v[2] ? 100 * v[0] / v[2] : null, s0 = v[3] ? 100 * v[1] / v[3] : null;
    h += tr(esc(ACEA_NAMES[n] || n), 'Sep 2026', fmt(v[0]), pct(s), pct(s0), ch(s, s0), gr(v[0], v[1]), 'ACEA, quarterly'); });
  document.getElementById('mo-table').innerHTML = h + '</tbody>';
  // notes
  const bk = moScope === 'van' ? 'vanBasis' : moScope === 'bus' ? 'busBasis' : 'basis';
  const basis = Object.values(M.countries).filter(c => c[bk]).map(c => `<b>${esc(c.name)}</b>: ${esc(c[bk])} (${esc(c.source)}).`).join(' ');
  document.getElementById('mo-foot').innerHTML = (units ? `Electric ${noun} registered per month. ${trucks ? 'China (tens of thousands a month) and the EU are' : 'The EU is'} left out of this view. ` :
    moView === 'avg' ? `Each point is the electric share of the ${win} months ending that month, which irons out the small-number jumps of single months. ` :
    moScope === 'bus' ? 'Bus numbers are small and come in fleet orders (Norway and Sweden register about 50 a month), so single months mean little: use the 6-month average or the year-to-date table. ' :
    `Small markets jump from month to month; switch to the ${win}-month average for the trend. `) +
    (moScope === 'van' ? 'Vans are up to 3.5 t, except India (light goods vehicles up to 7.5 t), Norway (vans and motorhomes together) and South Korea (cargo vehicles of all weights, mostly one-tonne trucks). Germany has no monthly van line (the KBA counts vans together with trucks) and the Spanish registry file covers too few vans to use, so both are in the ACEA rows. ACEA also counts plug-in hybrids, so its van shares read a few points higher than the monthly battery-electric ones. ' :
    moScope === 'bus' ? 'Denmark publishes no monthly bus split by fuel. City buses have their own league table <a href="#city-buses">further down this page</a>. ' :
    '') +
    (hv ? '<b>Weight classes differ.</b> Solid lines: Sweden 16 t and over, the Netherlands and Spain EU class N3 (over 12 t), India, New Zealand and Israel over 12 t, Poland 12 t and over (from January 2026), Singapore over 16 t. Dashed lines (marked *): Germany, Switzerland, Denmark and Malaysia give semi-tractors only, so they are not ranked with the others. The table ends with ACEA\'s figures for 16 t and over, the one definition that is the same for every country. Germany\'s line starts in May 2026. Norway and Finland have no monthly heavy split. ' :
    moScope === 'all' ? 'India counts goods vehicles over 7.5 t (its register has no 3.5 t line). Malaysia counts lorries of every weight plus tractor units (its register gives no weight), so some small lorries are in. Pickups over 3.5 t are left out in Israel and New Zealand: in Israel electric Silverado and Sierra pickups would otherwise be most of the electric trucks. In Singapore most electric trucks are light ones (3.5–16 t class). Germany has no all-trucks line (its monthly truck figure includes vans); see the ACEA rows. Denmark is the official Statistics Denmark count; ACEA counts about a fifth more Danish trucks. The Spanish electric count for 2026 reads below ACEA (254 against 374 for January–September, all of the gap in medium trucks; cause not found). In the Netherlands and Sweden the light end (3.5–6 t) includes heavy electric vans. ' : '') +
    (trucks ? `China: ${esc(M.china.basis)} China points are always single months. ` : '') + `Diamonds: ACEA, EU, electrically chargeable (battery-electric + plug-in hybrid) share of new ${noun}, year to date.`;
  document.getElementById('mo-tnote').innerHTML = basis + ` "Electric" in the ACEA rows = electrically chargeable (battery-electric + plug-in hybrid). Monthly rows run from January to the latest month each country has published and are compared with the same months of 2025. Data refreshed ${esc(M.built)} by <code>scripts/ev_trucks/fetch_monthly.py</code>.`;
}
if(document.getElementById('mo-scope')) document.getElementById('mo-scope').addEventListener('click', e => { const b = e.target.closest('button'); if(!b) return; moScope = b.dataset.v; setSeg('mo-scope', moScope, monthly); });
document.getElementById('mo-view').addEventListener('click', e => { const b = e.target.closest('button'); if(!b) return; moView = b.dataset.v; setSeg('mo-view', moView, monthly); });
document.getElementById('mo-lg').addEventListener('click', e => { const s = e.target.closest('span[data-c]'); if(!s) return; const c = s.dataset.c; moOff.has(c) ? moOff.delete(c) : moOff.add(c); monthly(); });
window.EVMonthly = { setScope:s => { moScope = s; moOff.clear(); monthly(); } };
monthly();
})();
