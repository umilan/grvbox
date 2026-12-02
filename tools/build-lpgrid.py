# Joins LP grid's source parts (src/lpgrid/, in PARTS order) into one page.
#   python3 tools/build-lpgrid.py [--fragment out.html] [--page lpgrid.html]
# The fragment (no <html>/<head>) is what the claude.ai artifact service wraps; the page adds tools/lp-head.html.
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = [
    'head.html',            # <title> and opening <style>
    'style.css',            # every style rule
    'markup.html',          # </style>, the grid / dialog markup, opening <script>
    '01-data.js',           # presets, FX, kits, built-in sound tables
    '02-state.js',          # tracks, built-in projects, MIDI inputs, settings + saved-data upgrades
    '03-history.js',        # UNDO / REDO
    '04-audio.js',          # voices, ARP / LATCH, effects
    '05-sequencer.js',      # clock, scheduler, metronome, automation, recording
    '06-ui-build.js',       # building the buttons, rename, CLEAR / DUP, tap tempo
    '07-pages.js',          # the pages: each section's desc (how pads look) and down (what a press does)
    '07-actions.js',        # pad layouts, projects, loops, XY, clips, swipe, computer keyboard, presses
    '08-render.js',         # drawing pads, controller layouts, Launchpad, themes
    '09-settings.js',       # Settings dialog, keytones bridge, theme editor
    'tail.html',            # </script>
]
def build():
    return ''.join(open(os.path.join(ROOT, 'src', 'lpgrid', p), encoding='utf-8').read() for p in PARTS)
if __name__ == '__main__':
    args = sys.argv[1:]
    frag = build()
    out = dict(zip(args[::2], args[1::2]))
    if '--fragment' in out: open(out['--fragment'], 'w', encoding='utf-8').write(frag)
    page = out.get('--page', os.path.join(ROOT, 'lpgrid.html'))
    head = open(os.path.join(ROOT, 'tools', 'lp-head.html'), encoding='utf-8').read()
    open(page, 'w', encoding='utf-8').write(head + frag + '\n</body>\n</html>\n')
    print('ok', len(frag))
