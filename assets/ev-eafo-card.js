// Draws the "Europe: on the road and sold, year by year" card from EAFO_EV (assets/ev-eafo-data.js). The page's class comes from data-pg on #eafo-card (truck, van, bus) or EVEafo.setPage().
(function(){
  const card = document.getElementById('eafo-card'); if(typeof EAFO_EV === 'undefined' || !card) return;
  const $ = id => document.getElementById(id), D = EAFO_EV, Y = D.years, WORD = { truck:'trucks', van:'vans', bus:'buses' };
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const f = n => Math.round(n).toLocaleString('en-US'), pc = v => (v >= 10 ? Math.round(v) : v === 0 ? '0' : v.toFixed(v < 1 ? 2 : 1)) + '%';
  const VIEW = {
    fl:  { l:'On the road', fmt:f, t:w => `Electric ${w} on the road`, last:'Sep 2026' },
    fls: { l:'Share of the fleet', fmt:pc, t:w => `Electric share of all ${w} on the road`, last:'2026' },
    reg: { l:'Sold per year', fmt:f, t:w => `New electric ${w} registered`, last:'2026 so far' },
    regs:{ l:'Share of new sales', fmt:pc, t:w => `Electric share of new ${w}`, last:'2026 so far' }
  };
  document.head.insertAdjacentHTML('beforeend', '<style>#eafo-table th{cursor:default}#eafo-table th:first-child,#eafo-table td:first-child{text-align:left}@media (max-width:700px){#eafo-table th:first-child,#eafo-table td:first-child{position:sticky;left:0;background:var(--surface);z-index:1}}#eafo-table th:nth-child(2),#eafo-table td:nth-child(2){text-align:right}#eafo-table tr.sel td{background:color-mix(in srgb,#16a34a 14%,var(--surface))}#eafo-table td.now{font-weight:800}</style>');
  const seg = $('eafo-seg'), sel = $('eafo-sel'); let pg = card.dataset.pg || 'truck', view = 'fl', cur = null;
  seg.innerHTML = Object.entries(VIEW).map(([k, v]) => `<button type="button" data-v="${k}">${v.l}</button>`).join('');
  const lastI = a => { for(let i = a.length - 1; i >= 0; i--) if(a[i] != null) return i; return -1; };
  function draw(){
    const C = D.cats[pg], V = VIEW[view], w = WORD[pg];
    const has = Object.keys(C).filter(c => C[c][view] && C[c][view].some(v => v != null));
    const usedI = Y.map((y, i) => i).filter(i => has.some(c => C[c][view][i] != null)), top = Math.max(...usedI);
    const v0 = c => { const a = C[c][view]; return a[top] != null ? a[top] : -1; };
    const list = has.sort((a, b) => (b === 'EU27') - (a === 'EU27') || v0(b) - v0(a) || a.localeCompare(b));
    if(!list.includes(cur)) cur = list[0];
    sel.innerHTML = list.slice().sort((a, b) => (b === 'EU27') - (a === 'EU27') || a.localeCompare(b)).map(c => `<option${c === cur ? ' selected' : ''}>${esc(c)}</option>`).join('');
    seg.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.v === view));
    const lab = i => Y[i] === 2026 ? V.last : String(Y[i]);
    $('eafo-title').textContent = `${V.t(w)} in Europe, year by year`;
    // one country, one bar per year
    const a = C[cur][view], W = 760, H = 230, m = { t:24, r:10, b:26, l:10 }, x = d3.scaleBand(usedI, [m.l, W - m.r]).padding(.22), y = d3.scaleLinear([0, d3.max(a) || 1], [H - m.b, m.t]);
    $('eafo-chart').innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(V.t(w))}, ${esc(cur)}"></svg>`;
    const s = d3.select('#eafo-chart svg');
    usedI.forEach(i => { const v = a[i], part = Y[i] === 2026 && (view === 'reg' || view === 'regs');
      s.append('text').attr('x', x(i) + x.bandwidth() / 2).attr('y', H - 8).attr('text-anchor', 'middle').attr('font-size', 11).attr('fill', 'var(--text-muted)').text(Y[i] === 2026 ? (part ? '2026*' : V.last) : Y[i]);
      if(v == null){ s.append('text').attr('x', x(i) + x.bandwidth() / 2).attr('y', H - m.b - 6).attr('text-anchor', 'middle').attr('font-size', 11).attr('fill', 'var(--text-muted)').text('–'); return; }
      s.append('rect').attr('x', x(i)).attr('width', x.bandwidth()).attr('y', y(v)).attr('height', Math.max(1, y(0) - y(v))).attr('rx', 3).attr('fill', '#16a34a').attr('opacity', part ? .55 : 1).append('title').text(`${cur}, ${lab(i)}: ${V.fmt(v)}`);
      s.append('text').attr('x', x(i) + x.bandwidth() / 2).attr('y', y(v) - 6).attr('text-anchor', 'middle').attr('font-size', 11).attr('font-weight', 700).attr('fill', 'var(--text)').text(V.fmt(v)); });
    const showI = usedI.filter(i => Y[i] >= 2020);
    $('eafo-table').innerHTML = '<thead><tr><th>Country</th>' + showI.map(i => `<th>${lab(i)}</th>`).join('') + '</tr></thead><tbody>' + list.map(c => `<tr data-c="${esc(c)}"${c === cur ? ' class="sel"' : ''}><td><b>${esc(c)}</b></td>` + showI.map(i => `<td${i === top ? ' class="now"' : ''}>${C[c][view][i] == null ? '–' : V.fmt(C[c][view][i])}</td>`).join('') + '</tr>').join('') + '</tbody>';
    $('eafo-foot').innerHTML = (view === 'reg' || view === 'regs' ? '* ' + (pg === 'van' ? D.periodVan : D.period) + ' ' : '') + 'Electric = battery-electric + plug-in hybrid + hydrogen. A dash means EAFO shows no figure, not zero.' + (D.notes[pg] ? ' ' + D.notes[pg] : '') + ' Source: <a href="https://alternative-fuels-observatory.ec.europa.eu/transport-mode/road/european-union-eu27/vehicles-and-fleet" target="_blank" rel="noopener">European Commission, European Alternative Fuels Observatory (EAFO)</a>, CC BY 4.0, categories added up here.';
  }
  seg.addEventListener('click', e => { const b = e.target.closest('button'); if(b){ view = b.dataset.v; draw(); } });
  sel.addEventListener('change', () => { cur = sel.value; draw(); });
  $('eafo-table').addEventListener('click', e => { const r = e.target.closest('tr[data-c]'); if(r){ cur = r.dataset.c; draw(); } });
  window.EVEafo = { setPage:p => { pg = p; draw(); } };
  draw();
})();
