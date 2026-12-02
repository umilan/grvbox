/* Settings filter for keytones' panel (added by tools/build-host.py and tools/build-keytones.py):
   ktFilter(text) hides the rows whose text doesn't match; a matching section heading keeps its whole section. */
(() => {
  const st = document.createElement('style'); st.textContent = '.kt-filtered { display: none !important; }'; document.head.append(st);
  window.ktFilter = q => {
    q = String(q || '').trim().toLowerCase();
    const body = document.querySelector('#settings-panel .sp-body'); if (!body) return;
    const groups = [];
    [...body.children].forEach(el => {
      if (/\blpgrid-(tabs|ui|find)\b/.test(el.className)) return;
      if (el.classList.contains('sp-section-label')) { groups.push({ head: el, items: [] }); return; }
      if (!groups.length) groups.push({ head: null, items: [] });
      groups[groups.length - 1].items.push(el);
    });
    groups.forEach(g => {
      const headHit = !!q && !!g.head && g.head.textContent.toLowerCase().includes(q);
      let any = false;
      g.items.forEach(el => {
        const deco = el.classList.contains('sp-divider') || el.classList.contains('sp-subsection');
        const hit = !q || headHit || (!deco && el.textContent.toLowerCase().includes(q));
        el.classList.toggle('kt-filtered', !hit); if (hit && !deco) any = true;
      });
      if (g.head) g.head.classList.toggle('kt-filtered', !!q && !any);
    });
  };
})();
