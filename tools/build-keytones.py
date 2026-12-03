# builds grvbox/keytones.html from umilan/keytones index.html: the same app, plus an embed bridge for LP grid
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
head = """<head>
<script>
/* LP grid embed: inside LP grid (an iframe) keytones leaves MIDI alone (LP grid drives the Launchpad) */
window.KT_EMBED = window.parent !== window;
if (window.KT_EMBED) { try { Object.defineProperty(navigator, 'requestMIDIAccess', { value: undefined, configurable: true }); } catch (e) {} }
</script>
<style>
  html.kt-settings-only #app { display: none !important; }
  html.kt-settings-only #settings-panel { width: 100% !important; border-left: 0 !important; transition: none !important; }
  html.kt-settings-only .sp-header { display: none !important; }
  html.kt-settings-only .lpgrid-tabs, html.kt-settings-only .lpgrid-ui { display: none !important; } /* (LP grid shows its own tabs above) */
  html.kt-settings-only, html.kt-settings-only body, html.kt-settings-only #settings-panel, html.kt-settings-only .sp-body { background: transparent !important; } /* shows through to LP grid's panel */
  html.kt-settings-only .sp-body { padding-left: 0 !important; padding-right: 0 !important; padding-top: 4px !important; }
</style>"""
assert s.count('<head>') == 1
s = s.replace('<head>', head, 1)
bridge = "<script>\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kt-filter.js'), encoding='utf-8').read() + "</script>\n" + """<script>
/* LP grid embed bridge: LP grid picks the algorithm; keytones sends back the notes it detects (MIDI numbers) */
if (window.KT_EMBED) {
  // back to LP grid: a button at the start of the top bar (before the status dot and the title)
  const back = document.createElement('button');
  back.type = 'button'; back.id = 'lpgrid-back'; back.textContent = '\u2190 LP grid';
  back.style.cssText = 'flex:none;margin-right:10px;padding:5px 9px;border-radius:7px;border:1px solid #ffffff33;background:#ffffff14;color:inherit;font-size:12px;font-weight:600;line-height:1;letter-spacing:.04em;cursor:pointer;white-space:nowrap';
  back.addEventListener('click', () => window.parent.postMessage({ kt: 'back' }, '*'));
  const bar = document.getElementById('topbar'), title = document.getElementById('app-title');
  if (title) back.style.fontFamily = getComputedStyle(title).fontFamily; // the top bar's own font
  if (bar) bar.insertBefore(back, bar.firstChild);
  // Settings tabs (like LP grid's): LP GRID opens LP grid's settings next to this screen
  const body = document.querySelector('#settings-panel .sp-body');
  if (body) {
    const tabs = document.createElement('div'); tabs.className = 'sp-seg lpgrid-tabs'; tabs.setAttribute('role', 'tablist');
    tabs.innerHTML = '<button type="button" role="tab" data-t="lp">LP GRID</button><button type="button" role="tab" class="active" data-t="kt">KEYTONES</button><button type="button" role="tab" data-t="audio">AUDIO</button><button type="button" role="tab" data-t="midi">MIDI</button>';
    tabs.style.cssText = 'margin-bottom:8px'; tabs.querySelectorAll('button').forEach(b => { b.style.flex = '1'; });
    tabs.querySelectorAll('[data-t="lp"], [data-t="audio"], [data-t="midi"]').forEach(b => b.addEventListener('click', () => {
      const sb = document.getElementById('settings-btn'), pn = document.getElementById('settings-panel');
      if (sb && pn && pn.classList.contains('open')) sb.click();
      window.parent.postMessage({ kt: 'lpSettings', tab: b.dataset.t }, '*');
    }));
    body.insertBefore(tabs, body.firstChild);
    // Screen switcher (like LP grid's Settings > Screen): LP GRID goes back to LP grid
    const ui = document.createElement('div'); ui.className = 'sp-row lpgrid-ui';
    ui.innerHTML = '<span class="sp-label">Screen</span><div class="sp-seg" role="radiogroup"><button type="button" data-u="lp">LP GRID</button><button type="button" class="active" data-u="kt">KEYTONES</button></div>';
    ui.querySelector('[data-u="lp"]').addEventListener('click', () => window.parent.postMessage({ kt: 'back' }, '*'));
    body.insertBefore(ui, body.firstChild);
  }
  window.addEventListener('message', e => {
    const d = e.data || {};
    if (e.source !== window.parent) return;
    if (d.kt === 'ver') { back.textContent = '\u2190 LP grid ' + d.v; return; }
    if (d.kt === 'filter') { if (window.ktFilter) ktFilter(d.q); return; } // LP grid's Settings filter box
    if (d.kt === 'openSettings') { const sb = document.getElementById('settings-btn'), pn = document.getElementById('settings-panel'); if (sb && pn && !pn.classList.contains('open')) sb.click(); return; }
    if (d.kt === 'settingsOnly') { // LP grid's Settings > KEYTONES tab: only the settings panel, filling the frame
      document.documentElement.classList.toggle('kt-settings-only', !!d.on);
      const panel = document.getElementById('settings-panel'), sbtn = document.getElementById('settings-btn');
      if (panel && sbtn && !!d.on !== panel.classList.contains('open')) sbtn.click();
      return;
    }
    if (d.kt !== 'algo') return;
    try {
      setPitchAlgo(d.id); algoSeen = d.id;
      if (d.id !== 'off' && mode !== 'outside') setMode('outside');
      if (d.id === 'off' && d.hidden && mode === 'outside') setMode('inner'); // detection off and not on screen: close the mic
      try { getCtx().resume(); } catch (_) {}
    } catch (err) { console.error('[lp-grid bridge]', err); }
  });
  let last = '', algoSeen = null;
  setInterval(() => {
    try { if (mode !== 'outside' && micActive) stopMic(); } catch (_) {} // a mic that finished opening after detection was switched off
    if (algoSeen === null) algoSeen = pitchAlgo;
    else if (pitchAlgo !== algoSeen) { algoSeen = pitchAlgo; window.parent.postMessage({ kt: 'algoNow', id: pitchAlgo }, '*'); } // picked on the keytones screen
    let notes = [];
    try { if (mode === 'outside' && pitchAlgo !== 'off') notes = [...paSoundingNow().keys()].sort((a, b) => a - b); } catch (_) {}
    const k = notes.join(',');
    if (k !== last) { last = k; window.parent.postMessage({ kt: 'notes', notes }, '*'); }
  }, 40);
  window.parent.postMessage({ kt: 'ready' }, '*');
}
</script>
</body>"""
assert s.count('</body>') == 1
s = s.replace('</body>', bridge, 1)
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
