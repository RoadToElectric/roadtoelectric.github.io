// Draws the "More markets" card from EVTX (assets/ev-trucks-more.js). Self-contained: the page's class comes from data-pg on #more-markets (truck, van, bus) or EVMore.setPage(). Any page with #more-seg, #more-intro, #more-table and the tk-* styles can show it.
(function(){
  if(typeof EVTX === 'undefined' || !document.getElementById('more-table')) return;
  const $ = id => document.getElementById(id);
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const f = n => n.toLocaleString('en-US'), pc = v => (v >= 10 ? Math.round(v) : v.toFixed(v < 0.3 ? 2 : 1)) + '%';
  document.head.insertAdjacentHTML('beforeend', '<style>#more-table th,#more-table td{white-space:normal;cursor:default;vertical-align:top}#more-table th.l,#more-table td.l{text-align:left}#more-table td.l,#more-table td.src{font-family:inherit}#more-table td small{display:block;font-size:11px;color:var(--text-muted);font-family:inherit;white-space:nowrap}#more-table td.src{min-width:155px}#more-table td.nw{white-space:nowrap}#more-table td.hy{min-width:86px}</style>');
  const seg = $('more-seg'); let pg = $('more-markets').dataset.pg || 'truck', cur = 'sales';
  const groupsOf = k => EVTX.views[k].groups.filter(g => g.pg === pg);
  seg.innerHTML = Object.entries(EVTX.views).map(([k, v], i) => `<button type="button" data-v="${k}"${i ? '' : ' class="active"'}>${esc(v.label)}</button>`).join('');
  function draw(k){
    seg.querySelectorAll('button').forEach(b => { b.style.display = groupsOf(b.dataset.v).length ? '' : 'none'; });
    if(!groupsOf(k).length) k = Object.keys(EVTX.views).find(v => groupsOf(v).length);
    cur = k; const V = EVTX.views[k], G = groupsOf(k), all = G.flatMap(g => g.rows);
    const hasShare = all.some(r => r.tot), hasPrev = all.some(r => r.el0), hasHist = all.some(r => r.h);
    const cols = 4 + (hasShare ? 1 : 0) + (hasPrev ? 1 : 0) + (hasHist ? 1 : 0);
    const td = (s, c) => `<td class="${c || 'nw'}">${s}</td>`;
    let h = '<thead><tr><th class="l">Country</th><th class="l">Vehicles and period</th><th>Electric</th>' + (hasShare ? '<th>Share of all</th>' : '') + (hasPrev ? '<th>Change in a year</th>' : '') + (hasHist ? '<th>Earlier years</th>' : '') + '<th style="text-align:left">Source and notes</th></tr></thead><tbody>';
    G.forEach(g => {
      h += `<tr class="grp"><td colspan="${cols}">${esc(g.t)}</td></tr>`;
      g.rows.forEach(r => {
        const src = EVTX.sources[r.s], up = r.el >= r.el0;
        h += '<tr>' + td(`<b>${esc(r.c)}</b>`, 'l') + td(`${esc(r.v)}<small>${esc(r.p)}</small>`, 'l') + td(`<b>${f(r.el)}${r.more ? '+' : ''}</b>`)
          + (hasShare ? td(r.tot ? pc(100 * r.el / r.tot) + (r.tot0 ? `<small>was ${pc(100 * r.el0 / r.tot0)}</small>` : '') : '–') : '')
          + (hasPrev ? td(r.el0 ? `<span class="${up ? 'tk-up' : 'tk-dn'}">${r.el / r.el0 >= 4 ? '×' + Math.round(r.el / r.el0) : (up ? '+' : '−') + Math.abs(Math.round(100 * (r.el / r.el0 - 1))) + '%'}</span><small>from ${f(r.el0)}</small>` : '–') : '')
          + (hasHist ? td(r.h ? r.h.map(([y, v]) => `<small>${esc(y)}: ${f(v)}</small>`).join('') : '–', 'hy') : '')
          + `<td class="src"><a href="${encodeURI(src.u)}" target="_blank" rel="noopener">${esc(src.n)}</a>${r.s2 ? `, <a href="${encodeURI(EVTX.sources[r.s2].u)}" target="_blank" rel="noopener">${esc(EVTX.sources[r.s2].n)}</a>` : ''}${r.n ? '. ' + esc(r.n) : ''}</td></tr>`;
      });
      if(g.sum) h += `<tr><td style="text-align:left"><b>${esc(g.sum)}</b></td><td></td><td><b>${f(g.rows.reduce((a, r) => a + r.el, 0))}</b></td>${'<td></td>'.repeat(cols - 3)}</tr>`;
    });
    $('more-table').innerHTML = h + '</tbody>';
    $('more-intro').textContent = V.intro;
    seg.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.v === k));
  }
  seg.addEventListener('click', e => { const b = e.target.closest('button'); if(b) draw(b.dataset.v); });
  window.EVMore = { setPage:p => { pg = p; draw(cur); } };
  draw('sales');
})();
