# builds grvbox/keytones.html from umilan/keytones index.html: the same app, plus an embed bridge for LP grid
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
head = """<head>
<script>
/* LP grid embed: inside LP grid (an iframe) keytones leaves MIDI alone (LP grid drives the Launchpad) */
window.KT_EMBED = window.parent !== window;
if (window.KT_EMBED) { try { Object.defineProperty(navigator, 'requestMIDIAccess', { value: undefined, configurable: true }); } catch (e) {} }
</script>"""
assert s.count('<head>') == 1
s = s.replace('<head>', head, 1)
bridge = """<script>
/* LP grid embed bridge: LP grid picks the algorithm; keytones sends back the notes it detects (MIDI numbers) */
if (window.KT_EMBED) {
  window.addEventListener('message', e => {
    const d = e.data || {};
    if (e.source !== window.parent || d.kt !== 'algo') return;
    try {
      setPitchAlgo(d.id); algoSeen = d.id;
      if (d.id !== 'off' && mode !== 'outside') setMode('outside');
      if (d.id === 'off' && d.hidden && mode === 'outside') setMode('inner'); // detection off and not on screen: close the mic
      try { getCtx().resume(); } catch (_) {}
    } catch (err) { console.error('[lp-grid bridge]', err); }
  });
  let last = '', algoSeen = null;
  setInterval(() => {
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
