// Electrification by Country: hovering the United States or Canada shows a small map of its states / provinces in the tooltip,
// and a button to states-provinces.html once the country is selected. The data files load after the page, so they never slow the map down.
(function(){
  const KEY = { 'United States':'US', 'Canada':'CA' }, FILES = ['assets/na-admin1-geo.js?v=1', 'assets/us-states-data.js?v=1', 'assets/canada-province-data.js', 'assets/states-lib.js?v=3'];
  let ready = false, started = false; const memo = {};
  const add = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  function load(){ if(started) return; started = true; Promise.all(FILES.slice(0, 3).map(add)).then(() => add(FILES[3])).then(() => { ready = true; }).catch(() => { started = false; }); }
  window.addEventListener('load', () => setTimeout(load, 1500));
  const css = document.createElement('style');
  css.textContent = '.st-mini{ display:block; width:270px; max-width:100%; height:auto; margin:7px 0 4px; } .st-mini path{ stroke:rgba(255,255,255,.55); stroke-width:.6; }' +
    '.st-cols{ display:grid; grid-template-columns:1fr 1fr; gap:0 16px; width:270px; max-width:100%; } .st-cols span{ display:flex; justify-content:space-between; gap:8px; } .st-cols em{ font-style:normal; opacity:.7; }' +
    '.map-states-link{ position:absolute; left:12px; bottom:12px; z-index:4; padding:9px 15px; border-radius:999px; background:var(--accent); color:#fff; font-size:13px; font-weight:800; text-decoration:none; box-shadow:0 4px 14px rgba(0,16,40,.25); } .map-states-link.hidden{ display:none; } .map-states-link:hover{ filter:brightness(1.12); } @media (max-width:560px){ .map-states-link{ position:static; display:block; margin:0 0 8px; text-align:center; } }';
  document.head.appendChild(css);
  function html(name){
    const k = KEY[name]; if(!k) return ''; if(!ready){ load(); return ''; } if(memo[k]) return memo[k];
    const R = StatesLib.region(k), i = R.quarters.length - 1, W = 300, H = k === 'US' ? 186 : 160, g = StatesLib.shapes(k, W, H);
    const l = Object.values(R.rows).filter(r => r.q[i]).sort((a, b) => b.q[i].bev - a.q[i].bev), mx = l[0].q[i].bev, c = d3.interpolateLab('#e3f6e8', '#0f5132'), n = k === 'US' ? 5 : 4;   // Canada: 8 provinces with data, so 4 + 4 shows each one once
    const row = r => `<span>${r.name}<strong>${r.q[i].bev.toFixed(1)}%</strong></span>`;
    memo[k] = `<svg class="st-mini" viewBox="0 0 ${W} ${H}">${Object.keys(g.d).map(id => { const r = R.rows[id], q = r && r.q[i]; return `<path d="${g.d[id]}" fill="${q ? c(Math.pow(q.bev / mx, .65)) : '#8b97a6'}"/>`; }).join('')}</svg>` +
      `<span style="opacity:.75">BEV share by ${R.unit}, ${StatesLib.qLabel(R.quarters[i])}${k === 'CA' ? ' (grey: no data)' : ''}</span><div class="st-cols"><div><em>Top ${n}</em>${l.slice(0, n).map(row).join('')}</div><div><em>Bottom ${n}</em>${l.slice(-n).reverse().map(row).join('')}</div></div>`;
    return memo[k];
  }
  function link(a, country){ const k = KEY[country]; a.classList.toggle('hidden', !k); if(k){ a.href = 'states-provinces.html?country=' + k; a.textContent = k === 'US' ? 'See all the US states →' : 'See the Canadian provinces →'; } }
  window.StatesHover = { html, link };
})();
