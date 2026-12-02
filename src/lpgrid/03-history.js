/* ============================== HISTORY ============================== */
const hist = [], fut = [];
// a snapshot = the tracks + the MIDI learn mappings (so learning a control can be undone)
const snap = () => JSON.stringify({ tracks: S.tracks.map(t => ({ preset: t.preset, L: t.L, fxOn: t.fxOn, fxP: t.fxP, fxFocus: t.fxFocus, lp: t.lp, clips: t.clips, split: t.split, kit: t.kit, kitName: t.kitName, active: t.active, stopped: t.stopped })), midiMap: prefs.midiMap || [] });
function commit() { if (S.rec) return; // while recording, everything belongs to the take's single UNDO step
  hist.push(snap()); if (hist.length > 100) hist.shift(); fut.length = 0; }
function restore(json) {
  const st = JSON.parse(json), tracks = Array.isArray(st) ? st : st.tracks;
  if (!Array.isArray(st) && JSON.stringify(st.midiMap) !== JSON.stringify(prefs.midiMap || [])) { prefs.midiMap = st.midiMap; savePrefs(); if (typeof ioLearn === 'function') ioLearn(); }
  tracks.forEach((d, i) => {
    const t = S.tracks[i];
    Object.assign(t, d, { queued: null });
    if (AC) buildFx(i);
  });
  render();
}
function undo() { if (!hist.length) return say('Nothing to undo'); fut.push(snap()); restore(hist.pop()); say('Undo'); }
function redo() { if (!fut.length) return say('Nothing to redo'); hist.push(snap()); restore(fut.pop()); say('Redo'); }

