"""tag01 ink-tag Shorts (vertical 1080x1920, proven-remake look: clean studio dark, no Max, no subscribe line).

Usage:
  python3 tools/hf_tag01_short.py <part 1|2> [en|ta]          render  -> hf/tag01-short/out/<id>.mp4
  STILLS=1.0,5.5 python3 tools/hf_tag01_short.py 1            stills only (hf/tag01-short/out/<id>_st_<t>.png)

Timeline id: tag01-short<part> (English) or tag01ta-short<part> (Tamil); run audio.py → align.py → check_vo.py first.
Background = owner option B (THEME=charcoal GRID=plain): ground #121417, radial spotlight #2a2f38 → #07080a, vignette, no grid.

Language reuse (Tamil): scenes are cut on BEAT starts, so they follow any language with the same number of lines.
Inside a beat, cues use English word indexes (CUE_EN); other languages fall back to the fraction of the beat given
next to each cue, or override them in CUE_LANG[lang][part] = {name: word index (int) or seconds from the beat start (float)}. Captions switch to the
Tamil font automatically; on-screen labels come from LABELS[lang] (Tamil filled for Part 1).

Part 2: add its scenes to PARTS[2] (same scene API: each scene is (beat_from, beat_to, js_draw_function_name)) and
its labels/cues below; the shell (background, PART badge, captions, end card, audio mix, render) is shared.
"""
import json, os, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 1
LANG = sys.argv[2] if len(sys.argv) > 2 else 'en'
TID = f"tag01{'' if LANG == 'en' else LANG}-short{PART}"
D = ROOT / 'hf/tag01-short'; OUT = D / 'out'; OUT.mkdir(parents=True, exist_ok=True)
assert os.environ.get('THEME', 'charcoal') == 'charcoal' and os.environ.get('GRID', 'plain') == 'plain', 'owner look B: THEME=charcoal GRID=plain'

tl = json.load(open(f'src/episodes/{TID}.timeline.json'))
B = tl['beats']
BS = [b['start'] for b in B]
BE = [b['start'] + b['vo'] for b in B]
WT = [[b['start'] + w['s'] for w in b['words']] for b in B]
DUR = round(BE[-1] + 1.6, 2)

# ---------------------------------------------------------------- cues (seconds)
# name: (beat, English word index, fallback fraction of the beat)
CUES = {
    1: {'snip': (0, 5, .42), 'burst': (0, 10, .62), 'reveal': (1, 2, .2), 'vials': (1, 3, .35), 'inklabel': (1, 6, .7),
        'pull': (2, 0, .02), 'crack': (2, 7, .26), 'stain': (2, 11, .54), 'cross': (2, 16, .74),
        'magnet': (3, 5, .27), 'lock': (3, 8, .48), 'free': (3, 13, .8),
        'hidden': (4, 3, .2), 'gates': (4, 9, .64), 'alarm': (5, 0, .05), 'card': (5, 8, .62)},
    2: {'door': (0, 5, .55), 'gates2': (1, 2, .15), 'pulses': (1, 7, .6), 'strip': (2, 5, .28), 'fork': (2, 11, .55),
        'khz': (2, 14, .72), 'ring': (3, 4, .25), 'stops': (3, 8, .5), 'keeps': (3, 11, .68), 'listen': (4, 2, .2),
        'silence': (4, 5, .45), 'hear': (4, 6, .55), 'alarm2': (4, 9, .85), 'coil': (5, 4, .28), 'mhz': (5, 9, .6),
        'same': (5, 11, .75), 'note': (5, 13, .88), 'beep': (6, 2, .15), 'shopping': (6, 10, .7), 'sub': (7, 0, .05),
        'chan': (7, 2, .25), 'like': (7, 99, .12)},
}
# per-language cue overrides: name -> word index inside the cue's beat (int) or seconds from the beat start (float)
CUE_LANG = {'en': {}, 'ta': {
    1: {'snip': 4, 'burst': 7, 'reveal': 1, 'vials': 3, 'inklabel': 6, 'pull': 0, 'crack': 7, 'stain': 8, 'cross': 11,
        'magnet': 4, 'lock': 7, 'free': 9, 'hidden': 3, 'gates': 8, 'alarm': 0, 'card': 6},
    2: {'door': 5, 'gates2': 3, 'pulses': 8, 'strip': 3, 'fork': 7, 'khz': 12, 'ring': 3, 'stops': 6, 'keeps': 12,
        'listen': 4, 'silence': 1, 'hear': 7, 'alarm2': 9, 'coil': 7, 'mhz': 3, 'same': 11, 'note': 13, 'beep': 2,
        'shopping': 8, 'sub': 9, 'chan': 7, 'like': 1}}}   # last line: 'பிடிச்சிருந்தா like பண்ணுங்க, ... TechDecoded தமிழ் சப்ஸ்க்ரைப் பண்ணுங்க.'
LABELS = {
    'en': {'part': f'PART {PART}', 'illus': 'ILLUSTRATION', 'vial': 'GLASS VIAL', 'ink': 'PERMANENT INK', 'force': 'FORCE',
           'ruined': 'RUINED', 'price': 'PRICE', 'magnet': 'MAGNET', 'checkout': 'CHECKOUT', 'lock': 'HIDDEN LOCK',
           'free': 'FREE', 'hidden': 'ONE MORE PART', 'exit': 'EXIT', 'next': 'PART 2', 'nextsub': 'How the door knows',
           'pulse': 'PULSE', 'gap': 'GAP', 'mpulses': 'MAGNETIC PULSES', 'mstrip': 'METAL STRIP', 'fork': 'TUNING FORK',
           'persec': 'per second', 'khz': '58 kHz', 'still': 'STILL RINGING', 'listen': 'LISTENING', 'alarm': 'ALARM',
           'mhz': '8.2 MHz', 'coil': 'FLAT COIL', 'same': 'SAME TRICK', 'diff': 'DIFFERENT NOTE', 'beep': 'BEEP!',
           'chan': 'TechDecoded with Max', 'subscribe': 'SUBSCRIBE', 'subscribed': 'SUBSCRIBED', 'like': 'LIKE', 'liked': 'LIKED'},
    'ta': {'illus': 'விளக்கப்படம்', 'vial': 'கண்ணாடி குப்பி', 'ink': 'அழியாத INK', 'force': 'வலுக்கட்டாயமா', 'ruined': 'வீண்!',
           'price': 'விலை', 'checkout': 'BILLING', 'lock': 'ரகசிய LOCK', 'free': 'வெளியே', 'hidden': 'இன்னொரு பாகம்',
           'exit': 'வாசல்', 'nextsub': 'கதவுக்கு எப்படித் தெரியும்?', 'chan': 'TechDecoded தமிழ்',
           'gap': 'இடைவெளி', 'mpulses': 'MAGNETIC PULSE', 'persec': 'ஒரு second-க்கு', 'still': 'இன்னும் அதிருது',
           'listen': 'கேட்குது', 'same': 'அதே TRICK', 'diff': 'வேற சுருதி'},  # falls back to English per key
}
L = {**LABELS['en'], **LABELS.get(LANG, {})}


def cue(name):
    b, wi, frac = CUES[PART][name]
    o = CUE_LANG.get(LANG, {}).get(PART, {})
    if name in o:
        return WT[b][o[name]] if isinstance(o[name], int) else BS[b] + o[name]
    if LANG == 'en' and wi < len(WT[b]):
        return WT[b][wi]
    return BS[b] + frac * (BE[b] - BS[b])


CUE = {k: round(cue(k), 3) for k in CUES[PART]}
PARTS = {1: [(0, 0, 'sceneHook'), (1, 1, 'sceneVials'), (2, 2, 'sceneForce'), (3, 3, 'sceneCheckout'), (4, 5, 'sceneGates')],
         2: [(0, 0, 'sceneRecap'), (1, 1, 'scenePulses'), (2, 2, 'sceneStrip'), (3, 3, 'sceneRing'), (4, 4, 'sceneListen'),
             (5, 5, 'sceneRF'), (6, 6, 'sceneClose'), (7, 7, 'sceneSub')]}
if not PARTS[PART]:
    sys.exit(f'Part {PART}: no scenes yet. Add them to PARTS[{PART}], CUES[{PART}] and the JS scene functions.')
SCENES = [{'fn': fn, 't0': 0 if a == 0 else BS[a] - .12, 't1': DUR if c == len(B) - 1 else BS[c + 1] - .12} for a, c, fn in PARTS[PART]]

# ---------------------------------------------------------------- caption chunks (2-3 words, cut at punctuation)
chunks = []
for b in B:
    cur = []
    for w in b['words']:
        cur.append({'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)})
        if re.search(r'[.,:;?!]$', w['w']) or len(cur) >= 3 or sum(len(x['w']) + 1 for x in cur) >= 16:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .04 if k + 1 < len(chunks) else DUR
    t1 = min(t1, ch[-1]['e'] + 1.0)
    CH.append({'t0': round(ch[0]['s'] - .06, 3), 't1': round(t1, 3), 'w': ch})

FONTS = ROOT / 'hf/thumbs/fonts'
_IC = json.load(open('hf/lib/node_modules/@iconify-json/ph/icons.json'))['icons']
IC = {k: _IC[k]['body'] for k in ['ear-fill', 'bell-fill', 'music-note-fill', 'cursor-fill', 'check-bold', 'shopping-bag-fill', 'thumbs-up-fill']}
EPJ = json.load(open(f"episodes/tag01{'' if LANG == 'en' else LANG}/short{PART}.json"))
LIKE = bool(EPJ.get('like_line'))   # spoken like line -> like button before subscribe (owner 2026-12-10)
DATA = {'IC': IC, 'DUR': DUR, 'BS': BS, 'CUE': CUE, 'CH': CH, 'SCENES': SCENES, 'L': L, 'PART': PART, 'LAST': len(B) - 1, 'LIKE': LIKE}

HTML = r'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Pop;src:url('file://__FONTS__/poppins-latin-900-normal.woff2');font-weight:900}
@font-face{font-family:Pop;src:url('file://__FONTS__/poppins-latin-800-normal.woff2');font-weight:800}
@font-face{font-family:Pop;src:url('file://__FONTS__/catamaran-tamil-900-normal.woff2');unicode-range:U+0B80-0BFF;font-weight:800 900}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#121417}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 78% 52% at 50% 42%,#2a2f38 0%,#171a20 48%,#07080a 100%)}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse 72% 60% at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.62) 100%);pointer-events:none}
svg{position:absolute;left:0;top:0}
#cap{position:absolute;left:60px;right:60px;top:1360px;display:flex;flex-wrap:wrap;justify-content:center;gap:4px 18px;font:900 88px/1.18 Pop;color:#fff;text-shadow:0 6px 22px rgba(0,0,0,.75)}
#cap span{padding:0 14px;border-radius:14px}
#cap span.on{background:#F87736;color:#fff;text-shadow:none}
#part{position:absolute;left:56px;top:165px;font:900 44px Pop;color:#fff;letter-spacing:3px;padding:10px 24px 8px;border-radius:14px;background:rgba(18,20,23,.72);border:3px solid #F87736}
#illus{position:absolute;right:58px;top:1262px;font:800 26px Pop;color:rgba(255,255,255,.42);letter-spacing:4px}
#card{position:absolute;left:140px;right:140px;top:560px;height:420px;border-radius:40px;background:#F87736;box-shadow:0 30px 90px rgba(0,0,0,.6);display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0}
#card .a{font:900 150px/1 Pop;color:#fff;letter-spacing:2px}
#card .b{font:800 46px Pop;color:#fff;opacity:.92;margin-top:22px}
#flash{position:absolute;inset:0;background:#fff;opacity:0}
</style></head><body>
<div id="bg"></div>
<svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920">
<defs>
 <linearGradient id="gTag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9CED6"/><stop offset=".55" stop-color="#9AA1AB"/><stop offset="1" stop-color="#6C737D"/></linearGradient>
 <linearGradient id="gDome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DDE1E7"/><stop offset="1" stop-color="#7D848E"/></linearGradient>
 <linearGradient id="gShirt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4F6F9"/><stop offset="1" stop-color="#CDD3DB"/></linearGradient>
 <linearGradient id="gMetal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E959F"/><stop offset=".45" stop-color="#F1F3F6"/><stop offset="1" stop-color="#7A818B"/></linearGradient>
 <linearGradient id="gBlade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1F3F6"/><stop offset="1" stop-color="#9097A1"/></linearGradient>
 <linearGradient id="gGate" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9EDF2" stop-opacity=".55"/><stop offset="1" stop-color="#9AA3AF" stop-opacity=".18"/></linearGradient>
 <linearGradient id="gDet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3F48"/><stop offset="1" stop-color="#1B1E23"/></linearGradient>
 <radialGradient id="gGlow"><stop offset="0" stop-color="#5EEAD4" stop-opacity=".9"/><stop offset="1" stop-color="#5EEAD4" stop-opacity="0"/></radialGradient>
 <radialGradient id="gRed"><stop offset="0" stop-color="#EF4444" stop-opacity=".85"/><stop offset="1" stop-color="#EF4444" stop-opacity="0"/></radialGradient>
 <filter id="fInk" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="46"/></filter>
 <filter id="fSh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".55"/></filter>
 <clipPath id="cShirt"><path d="__SHIRT__"/></clipPath>
</defs>
<g id="world"></g>
</svg>
<div id="vig"></div>
<div id="illus"></div><div id="part"></div>
<div id="cap"></div>
<div id="card"><div class="a"></div><div class="b"></div></div>
<div id="flash"></div>
<script>
const D = __DATA__;
const NS = 'http://www.w3.org/2000/svg';
const $ = id => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lin = (t, a, b) => clamp((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - x, 3);
const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const back = x => { const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647, (seed - 1) / 2147483646);
function el(tag, attrs, parent, text) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text != null) e.textContent = text; (parent || $('world')).appendChild(e); return e; }
function set(e, attrs) { for (const k in attrs) e.setAttribute(k, attrs[k]); }
const LBL = [];   // label boxes are re-fitted to the measured text width once fonts load (Tamil glyph widths differ)
function label(parent, x, y, txt, opts = {}) {
  const g = el('g', { transform: `translate(${x},${y})` }, parent);
  const fs = opts.fs || 36, w = txt.length * fs * .66 + 40;
  const r = el('rect', { x: -w / 2, y: -fs * .95, width: w, height: fs * 1.55, rx: 12, fill: opts.bg || 'rgba(18,20,23,.85)', stroke: opts.stroke || '#F87736', 'stroke-width': 3 }, g);
  LBL.push([r, el('text', { x: 0, y: fs * .1, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': fs, fill: opts.fill || '#fff', 'letter-spacing': 1.5 }, g, txt)]);
  return g;
}
const pop = (g, t, t0, base = '') => { const k = lin(t, t0, t0 + .32); g.setAttribute('opacity', k > 0 ? 1 : 0); g.setAttribute('transform', base + ` scale(${k > 0 ? back(k) : .001})`); };

// ---------- reusable objects ----------
// Ink tag, front view, centred at 0,0 (about 460 x 190). parts: shell (opaque body), vials, pin, lock, strip
function makeTag(parent) {
  const g = el('g', {}, parent), o = { g };
  o.shadow = el('ellipse', { cx: 0, cy: 92, rx: 230, ry: 26, fill: 'rgba(0,0,0,.35)' }, g);
  o.inner = el('g', {}, g);                         // cut-away interior (under the shell)
  el('rect', { x: -230, y: -88, width: 460, height: 176, rx: 88, fill: '#1A1D22', stroke: '#5F6873', 'stroke-width': 4 }, o.inner);
  o.vials = [];
  for (const sx of [-1, 1]) {
    const v = el('g', { transform: `translate(${sx * 138},0)` }, o.inner);
    el('rect', { x: -62, y: -30, width: 124, height: 60, rx: 30, fill: 'rgba(190,225,255,.16)', stroke: 'rgba(225,240,255,.9)', 'stroke-width': 4 }, v);
    const ink = el('rect', { x: -56, y: -16, width: 112, height: 40, rx: 20, fill: '#2563EB' }, v);
    el('rect', { x: -44, y: -24, width: 70, height: 7, rx: 3.5, fill: 'rgba(255,255,255,.7)' }, v);
    const cr = el('path', { d: `M-20 -30 L-6 -8 L-16 6 L2 30 M14 -30 L6 -6 L22 10`, stroke: '#fff', 'stroke-width': 4, fill: 'none', 'stroke-linecap': 'round', 'stroke-dasharray': 140, 'stroke-dashoffset': 140 }, v);
    const leak = el('ellipse', { cx: 0, cy: 34, rx: 10, ry: 6, fill: '#2563EB', opacity: 0 }, v);
    o.vials.push({ v, ink, cr, leak });
  }
  o.strip = el('rect', { x: -70, y: 52, width: 140, height: 12, rx: 6, fill: '#5EEAD4', opacity: 0 }, o.inner);
  o.lock = el('g', {}, o.inner);                    // magnetic lock around the pin (simplified clutch)
  el('circle', { cx: 0, cy: 0, r: 46, fill: 'none', stroke: '#5F6873', 'stroke-width': 4, 'stroke-dasharray': '8 8' }, o.lock);
  o.lockParts = [-1, 1].map(s => el('rect', { x: s * 16 - 8, y: -22, width: 16, height: 44, rx: 6, fill: '#F59E0B' }, o.lock));
  o.pin = el('g', {}, g);                           // pin: shaft + head (head sits under the fabric, below the tag)
  el('rect', { x: -7, y: -40, width: 14, height: 150, rx: 7, fill: 'url(#gMetal)' }, o.pin);
  el('circle', { cx: 0, cy: 118, r: 34, fill: 'url(#gMetal)', stroke: '#5F6873', 'stroke-width': 3 }, o.pin);
  o.shell = el('g', {}, g);                         // opaque plastic body
  el('rect', { x: -230, y: -88, width: 460, height: 176, rx: 88, fill: 'url(#gTag)', stroke: '#545B65', 'stroke-width': 4 }, o.shell);
  for (const sx of [-1, 1]) el('ellipse', { cx: sx * 138, cy: -4, rx: 74, ry: 56, fill: 'url(#gDome)', opacity: .85 }, o.shell);
  el('circle', { cx: 0, cy: 0, r: 52, fill: 'url(#gDome)', stroke: '#545B65', 'stroke-width': 4 }, o.shell);
  el('circle', { cx: 0, cy: 0, r: 16, fill: '#545B65' }, o.shell);
  el('rect', { x: -170, y: -70, width: 220, height: 14, rx: 7, fill: 'rgba(255,255,255,.35)' }, o.shell);
  return o;
}
const shellAlpha = (o, a) => { o.shell.setAttribute('opacity', a); o.inner.setAttribute('opacity', 1); };

function makeShirt(parent) {
  const g = el('g', {}, parent);
  el('path', { d: '__SHIRT__', fill: 'url(#gShirt)', stroke: '#AEB6C0', 'stroke-width': 4, filter: 'url(#fSh)' }, g);
  el('path', { d: 'M-150 -400 Q0 -300 150 -400', fill: 'none', stroke: '#AEB6C0', 'stroke-width': 10 }, g);
  for (const d of ['M-200 -120 Q-180 120 -230 380', 'M190 -60 Q230 160 200 380', 'M-40 260 Q40 300 120 250']) el('path', { d, fill: 'none', stroke: 'rgba(120,130,145,.25)', 'stroke-width': 6, 'stroke-linecap': 'round' }, g);
  return g;
}

function makeInk(parent, cx, cy, n, spread) {        // splash blobs + flying droplets, all seeded
  const g = el('g', { filter: 'url(#fInk)' }, parent), blobs = [];
  for (let i = 0; i < n; i++) {
    const a = rnd() * Math.PI * 2, d = Math.pow(rnd(), .7) * spread;
    blobs.push({ e: el('circle', { cx: cx + Math.cos(a) * d, cy: cy + Math.sin(a) * d * .8, r: 0, fill: rnd() < .5 ? '#1E3A8A' : '#2563EB', opacity: .93 }, g), r: 24 + rnd() * 70, delay: d / spread * .55 });
  }
  const drops = [];
  for (let i = 0; i < 26; i++) {
    const a = rnd() * Math.PI * 2, d = spread * (1.1 + rnd() * 1.1);
    drops.push({ e: el('circle', { cx, cy, r: 0, fill: '#2563EB' }, parent), x: Math.cos(a) * d, y: Math.sin(a) * d * .85, r: 6 + rnd() * 14, cx, cy });
  }
  return { g, blobs, drops, show(k) {               // k: 0..1 progress (slow motion)
    for (const b of blobs) set(b.e, { r: b.r * eo(clamp((k - b.delay) / .45)) });
    for (const d of drops) { const q = eo(clamp(k / .7)); set(d.e, { cx: d.cx + d.x * q, cy: d.cy + d.y * q, r: k > 0 ? d.r * (1 - .3 * q) : 0 }); }
  } };
}

// ---------- scenes (each: build(root) once; update(t) every frame) ----------
const SC = {};

SC.sceneHook = root => {                            // frame 1: scissors on the tag, snip, slow-motion ink burst
  const cam = el('g', {}, root);
  const shirt = makeShirt(cam);
  const inkLayer = el('g', { 'clip-path': 'url(#cShirt)' }, cam);
  const tag = makeTag(cam); set(tag.g, { transform: 'translate(0,60) scale(.78)' }); tag.inner.setAttribute('opacity', 0);
  seed = 11; const ink = makeInk(inkLayer, 0, 60, 46, 300);
  const sc = el('g', {}, cam);                      // scissors: two blades pivot at 0,0
  const blade = s => { const b = el('g', {}, sc);
    el('path', { d: 'M0 0 L-250 -14 Q-275 0 -250 14 Z', fill: 'url(#gBlade)', stroke: '#6C737D', 'stroke-width': 3 }, b);
    el('path', { d: `M10 0 Q60 ${s * 10} 120 ${s * 46}`, stroke: '#F87736', 'stroke-width': 20, fill: 'none', 'stroke-linecap': 'round' }, b);
    el('ellipse', { cx: 150, cy: s * 66, rx: 48, ry: 34, fill: 'none', stroke: '#F87736', 'stroke-width': 18 }, b);
    return b; };
  const b1 = blade(1), b2 = blade(-1); el('circle', { cx: 0, cy: 0, r: 10, fill: '#545B65' }, sc);
  const snipFx = el('g', { opacity: 0 }, cam);
  for (let i = 0; i < 6; i++) el('line', { x1: 0, y1: 0, x2: Math.cos(i * 1.05) * 70, y2: Math.sin(i * 1.05) * 70, stroke: '#fff', 'stroke-width': 6, 'stroke-linecap': 'round', transform: 'translate(-150,60)' }, snipFx);
  return t => {
    const zoom = 1.0 - .04 * eo(lin(t, 0, D.CUE.snip)) + .08 * eo(lin(t, D.CUE.burst, D.CUE.burst + 1.4));
    const shake = t > D.CUE.burst && t < D.CUE.burst + .35 ? Math.sin(t * 90) * 10 : 0;
    set(cam, { transform: `translate(${540 + shake},${800}) scale(${zoom})` });
    const ap = eo(lin(t, 0, D.CUE.snip - .25));      // scissors approach from the right
    const open = t < D.CUE.snip - .15 ? 16 + 8 * Math.sin(t * 9) : 16 * (1 - lin(t, D.CUE.snip - .15, D.CUE.snip));
    set(sc, { transform: `translate(${150 + 110 * (1 - ap)},${60 - 70 * (1 - ap)}) rotate(-8)`, opacity: t < D.CUE.burst + .5 ? 1 : 1 - lin(t, D.CUE.burst + .5, D.CUE.burst + .9) });
    set(b1, { transform: `rotate(${-open})` }); set(b2, { transform: `rotate(${open})` });
    set(snipFx, { opacity: t > D.CUE.snip && t < D.CUE.snip + .25 ? 1 : 0 });
    ink.show(lin(t, D.CUE.burst - .1, D.CUE.burst + 2.2));
  };
};

SC.sceneVials = root => {                           // the tag opens into a cut-away: two glass vials of ink
  const cam = el('g', {}, root);
  const tag = makeTag(cam);
  const l1 = label(cam, -150, -190, D.L.vial), l2 = label(cam, 150, -190, D.L.vial);
  const ln = [-1, 1].map(s => el('line', { x1: s * 150, y1: -160, x2: s * 138, y2: -40, stroke: '#F87736', 'stroke-width': 4 }, cam));
  const l3 = label(cam, 0, 250, D.L.ink, { stroke: '#3B82F6' });
  return t => {
    const t0 = D.BS[1];
    set(cam, { transform: `translate(540,780) scale(${1.55 + .12 * eio(lin(t, t0, t0 + 3.5))})` });
    const k = eo(lin(t, D.CUE.reveal, D.CUE.reveal + .6));
    set(tag.shell, { opacity: 1 - .86 * k, transform: `translate(0,${-40 * k})` });
    tag.pin.setAttribute('opacity', .55);
    for (const v of tag.vials) set(v.v.firstChild, { stroke: `rgba(255,255,255,${.6 + .4 * Math.abs(Math.sin(t * 5))})` });
    pop(l1, t, D.CUE.vials); pop(l2, t, D.CUE.vials + .12); pop(l3, t, D.CUE.inklabel, 'translate(0,250)');
    l1.setAttribute('transform', `translate(-150,-190) scale(${t > D.CUE.vials ? back(lin(t, D.CUE.vials, D.CUE.vials + .32)) : .001})`);
    l2.setAttribute('transform', `translate(150,-190) scale(${t > D.CUE.vials + .12 ? back(lin(t, D.CUE.vials + .12, D.CUE.vials + .44)) : .001})`);
    for (const e of ln) e.setAttribute('opacity', lin(t, D.CUE.vials, D.CUE.vials + .3));
  };
};

SC.sceneForce = root => {                           // pin forced out -> vials crack -> stain, price tag crossed
  const A = el('g', {}, root), Bg = el('g', {}, root);
  const tag = makeTag(A); shellAlpha(tag, .16);
  const force = label(A, 0, 330, D.L.force, { stroke: '#EF4444' });
  const arrow = el('path', { d: 'M0 190 L0 270 M-26 244 L0 272 L26 244', stroke: '#EF4444', 'stroke-width': 12, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, A);
  const shirt = makeShirt(Bg);
  const inkLayer = el('g', { 'clip-path': 'url(#cShirt)' }, Bg);
  seed = 29; const ink = makeInk(inkLayer, -30, 80, 60, 360);
  const ptag = el('g', {}, Bg);                     // swing price tag hanging from the sleeve
  el('line', { x1: 0, y1: -70, x2: 0, y2: 0, stroke: '#C4CAD2', 'stroke-width': 4 }, ptag);
  el('rect', { x: -95, y: 0, width: 190, height: 250, rx: 16, fill: '#FFFDF8', stroke: '#C4CAD2', 'stroke-width': 3 }, ptag);
  el('circle', { cx: 0, cy: 22, r: 9, fill: '#C4CAD2' }, ptag);
  el('text', { x: 0, y: 86, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 38, fill: '#23262C' }, ptag, D.L.price);
  for (let i = 0; i < 22; i++) el('rect', { x: -70 + i * 6.5, y: 120, width: i % 3 ? 3 : 5, height: 80, fill: '#23262C' }, ptag);
  const x = el('path', { d: 'M-110 -10 L110 270 M110 -10 L-110 270', stroke: '#EF4444', 'stroke-width': 22, 'stroke-linecap': 'round', fill: 'none', 'stroke-dasharray': 720, 'stroke-dashoffset': 720 }, ptag);
  const ruined = label(Bg, 0, -120, D.L.ruined, { stroke: '#EF4444', fs: 54, fill: '#EF4444' });
  return t => {
    const s = D.CUE.stain - .1, inA = t < s;
    A.setAttribute('opacity', inA ? 1 : 0); Bg.setAttribute('opacity', inA ? 0 : 1);
    const pull = eio(lin(t, D.CUE.pull + .1, D.CUE.crack));
    const jit = t > D.CUE.pull && t < D.CUE.crack + .2 ? Math.sin(t * 70) * 5 : 0;
    set(A, { transform: `translate(${540 + jit},700) scale(1.6)` });
    set(tag.pin, { transform: `translate(0,${30 * pull})` }); tag.pin.setAttribute('opacity', 1);
    set(arrow, { transform: `translate(0,${20 * Math.sin(t * 12)})` });
    pop(force, t, D.CUE.pull + .05, 'translate(0,330)');
    tag.lockParts.forEach(p => p.setAttribute('fill', '#F59E0B'));
    const ck = lin(t, D.CUE.crack, D.CUE.crack + .35);
    for (const v of tag.vials) { set(v.cr, { 'stroke-dashoffset': 140 * (1 - ck) }); set(v.leak, { opacity: ck, rx: 10 + 60 * lin(t, D.CUE.crack + .2, s), ry: 6 + 16 * lin(t, D.CUE.crack + .2, s) }); }
    $('flash').style.opacity = t > D.CUE.crack && t < D.CUE.crack + .12 ? .35 : (t > s && t < s + .08 ? .25 : 0);
    set(Bg, { transform: `translate(540,820) scale(${.9 + .04 * lin(t, s, D.BS[3])})` });
    ink.show(lin(t, s - .3, s + 1.4));
    set(ptag, { transform: `translate(250,-190) rotate(${6 * Math.sin(t * 3)})` });
    set(x, { 'stroke-dashoffset': 720 * (1 - eo(lin(t, D.CUE.cross, D.CUE.cross + .4))) });
    pop(ruined, t, s + .25, 'translate(0,-120) rotate(-6)');
  };
};

SC.sceneCheckout = root => {                        // checkout: a strong magnet releases the hidden lock; pin slides free
  const cam = el('g', {}, root);
  el('path', { d: 'M-520 330 L520 330 L520 520 L-520 520 Z', fill: '#1B1E23' }, cam);
  el('path', { d: 'M-520 330 L520 330', stroke: '#33373F', 'stroke-width': 6 }, cam);
  const det = el('g', {}, cam);                     // generic counter detacher block
  el('rect', { x: -260, y: 120, width: 520, height: 230, rx: 40, fill: 'url(#gDet)', stroke: '#4B525C', 'stroke-width': 4 }, det);
  el('ellipse', { cx: 0, cy: 134, rx: 120, ry: 22, fill: '#0F1114' }, det);
  const led = el('circle', { cx: 200, cy: 300, r: 12, fill: '#EF4444' }, det);
  el('text', { x: -200, y: 312, 'font-family': 'Pop', 'font-weight': 800, 'font-size': 30, fill: '#7D8794', 'letter-spacing': 3 }, det, D.L.checkout);
  const field = el('g', {}, cam);
  const arcs = [];
  for (let i = 0; i < 4; i++) for (const s of [-1, 1]) arcs.push(el('path', { d: `M${s * 14} 130 C ${s * (70 + i * 45)} ${40 - i * 25}, ${s * (70 + i * 45)} ${-120 - i * 20}, ${s * 10} ${-70}`, stroke: '#5EEAD4', 'stroke-width': 5, fill: 'none', 'stroke-dasharray': '14 12', opacity: 0 }, field));
  const tag = makeTag(cam); shellAlpha(tag, .2);
  const magL = label(cam, -300, 60, D.L.magnet, { stroke: '#5EEAD4' });
  const lockL = label(cam, 0, -230, D.L.lock, { stroke: '#F59E0B' });
  const freeL = label(cam, 210, -330, D.L.free + ' ✓', { stroke: '#22C55E', fill: '#22C55E' });
  return t => {
    const t0 = D.BS[3];
    set(cam, { transform: `translate(540,${760}) scale(${1.25 + .1 * eio(lin(t, t0, t0 + 4.5))})` });
    const sit = eo(lin(t, t0, t0 + .5));
    set(tag.g, { transform: `translate(0,${-260 + 260 * sit})` });
    tag.pin.setAttribute('opacity', 1);
    const m = lin(t, D.CUE.magnet, D.CUE.magnet + .4);
    arcs.forEach((a, i) => set(a, { opacity: m * (.5 + .5 * Math.sin(t * 6 + i)), 'stroke-dashoffset': -t * 60 }));
    pop(magL, t, D.CUE.magnet, 'translate(-300,60)');
    const lk = eo(lin(t, D.CUE.lock, D.CUE.lock + .5));           // lock parts pulled down and apart
    tag.lockParts.forEach((p, i) => set(p, { transform: `translate(${(i ? 1 : -1) * 14 * lk},${34 * lk})` }));
    pop(lockL, t, D.CUE.lock, 'translate(0,-230)');
    const fr = eio(lin(t, D.CUE.free - .1, D.CUE.free + .6));   // pin slides up and out
    set(tag.pin, { transform: `translate(0,${-300 * fr}) scale(1,-1)` });   // tag sits dome-down: pin head on top
    led.setAttribute('fill', t > D.CUE.free ? '#22C55E' : '#EF4444');
    pop(freeL, t, D.CUE.free + .2, 'translate(210,-330)');
  };
};

SC.sceneGates = root => {                           // hidden part glows -> pull back to the exit gates -> alarm
  const cam = el('g', {}, root);
  const gates = el('g', {}, cam), gl = [];
  for (const s of [-1, 1]) {
    const g = el('g', { transform: `translate(${s * 300},-520)` }, gates);
    const glow = el('ellipse', { cx: 0, cy: 0, rx: 190, ry: 420, fill: 'url(#gRed)', opacity: 0 }, g);
    el('rect', { x: -48, y: -360, width: 96, height: 720, rx: 40, fill: 'url(#gGate)', stroke: '#C4CAD2', 'stroke-width': 5 }, g);
    el('rect', { x: -20, y: -300, width: 40, height: 600, rx: 20, fill: 'none', stroke: 'rgba(196,202,210,.5)', 'stroke-width': 4 }, g);
    const bar = el('rect', { x: -30, y: -350, width: 60, height: 20, rx: 10, fill: '#5F6873' }, g);
    el('rect', { x: -70, y: 350, width: 140, height: 24, rx: 10, fill: '#33373F' }, g);
    gl.push({ glow, bar });
  }
  const exitL = label(gates, 0, -840, D.L.exit, { stroke: '#22C55E', fill: '#22C55E', fs: 44 });
  const waves = [];
  for (let i = 0; i < 4; i++) waves.push(el('path', { d: '', stroke: '#5EEAD4', 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round', opacity: 0 }, cam));
  const tag = makeTag(cam); shellAlpha(tag, .2);
  const halo = el('ellipse', { cx: 0, cy: 58, rx: 160, ry: 60, fill: 'url(#gGlow)', opacity: 0 }, tag.inner);
  tag.inner.insertBefore(halo, tag.strip);
  const hidL = label(cam, 0, 210, D.L.hidden + ' ?', { stroke: '#5EEAD4' });
  const q = el('text', { x: 0, y: -330, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 220, fill: '#EF4444', opacity: 0 }, cam, '?');
  return t => {
    const t0 = D.BS[4], pb = eio(lin(t, D.CUE.gates - .55, D.CUE.gates + .35));
    // camera: start zoomed on the tag (centre), pull back so the gates fit above it
    const sc = 1.7 - .9 * pb, ty = 760 + 280 * pb;
    set(cam, { transform: `translate(540,${ty}) scale(${sc})` });
    gates.setAttribute('opacity', pb);
    tag.pin.setAttribute('opacity', .5);
    const h = lin(t, D.CUE.hidden, D.CUE.hidden + .4), pulse = .65 + .35 * Math.sin(t * 8);
    set(tag.strip, { opacity: h * pulse }); set(halo, { opacity: h * pulse });
    pop(hidL, t, D.CUE.hidden + .15, 'translate(0,210)'); if (pb > .2) hidL.setAttribute('opacity', 1 - lin(pb, .2, .6));
    waves.forEach((w, i) => {                       // arcs travelling from the tag up to the gates
      const ph = ((t - D.CUE.gates) * 1.2 + i / 4) % 1, on = t > D.CUE.gates && t < D.CUE.alarm + .2;
      const r = 120 + ph * 700;
      set(w, { d: `M${-r * .7} ${-r * .55} Q0 ${-r * 1.05} ${r * .7} ${-r * .55}`, opacity: on ? (1 - ph) * .9 : 0 });
    });
    const al = t > D.CUE.alarm, blink = al ? (Math.sin((t - D.CUE.alarm) * 14) > 0 ? 1 : .35) : 0;
    gl.forEach(g => { g.glow.setAttribute('opacity', blink); g.bar.setAttribute('fill', al ? '#EF4444' : '#5F6873'); });
    pop(exitL, t, D.CUE.gates, 'translate(0,-840)');
    set(q, { opacity: al ? lin(t, D.CUE.alarm + .5, D.CUE.alarm + .8) : 0, transform: `translate(0,0) scale(${1 + .04 * Math.sin(t * 6)})` });
  };
};


// ---------- Part 2 objects ----------
const icon = (parent, n, x, y, sz, fill) => { const g = el('g', { transform: `translate(${x - sz / 2},${y - sz / 2}) scale(${sz / 256})`, fill }, parent); g.innerHTML = D.IC[n].replace(/currentColor/g, fill); return g; };
function makeGate(parent, x, y, s = 1) {
  const g = el('g', { transform: `translate(${x},${y}) scale(${s})` }, parent), o = { g };
  o.glow = el('ellipse', { cx: 0, cy: 0, rx: 190, ry: 420, fill: 'url(#gRed)', opacity: 0 }, g);
  o.tg = el('ellipse', { cx: 0, cy: 0, rx: 150, ry: 400, fill: 'url(#gGlow)', opacity: 0 }, g);
  el('rect', { x: -48, y: -360, width: 96, height: 720, rx: 40, fill: 'url(#gGate)', stroke: '#C4CAD2', 'stroke-width': 5 }, g);
  el('rect', { x: -20, y: -300, width: 40, height: 600, rx: 20, fill: 'none', stroke: 'rgba(196,202,210,.5)', 'stroke-width': 4 }, g);
  o.bar = el('rect', { x: -30, y: -350, width: 60, height: 20, rx: 10, fill: '#5F6873' }, g);
  el('rect', { x: -70, y: 350, width: 140, height: 24, rx: 10, fill: '#33373F' }, g);
  return o;
}
function makeBag(parent) {
  const g = el('g', {}, parent), o = { g };
  el('path', { d: 'M-70 -150 Q-70 -230 0 -230 Q70 -230 70 -150', fill: 'none', stroke: '#8B6A45', 'stroke-width': 14 }, g);
  el('path', { d: 'M-150 -150 L150 -150 L175 170 Q175 190 155 190 L-155 190 Q-175 190 -175 170 Z', fill: '#C8A27A', stroke: '#8B6A45', 'stroke-width': 5 }, g);
  el('rect', { x: -150, y: -150, width: 300, height: 26, fill: 'rgba(0,0,0,.12)' }, g);
  o.tag = el('g', { transform: 'translate(40,40)' }, g);
  o.halo = el('ellipse', { cx: 0, cy: 0, rx: 110, ry: 60, fill: 'url(#gGlow)', opacity: 0 }, o.tag);
  el('rect', { x: -60, y: -18, width: 120, height: 36, rx: 6, fill: '#E9EDF2', stroke: '#9AA1AB', 'stroke-width': 3 }, o.tag);
  o.strip = el('rect', { x: -46, y: -5, width: 92, height: 10, rx: 4, fill: '#5EEAD4', opacity: 0 }, o.tag);
  return o;
}
// pulse / gap timing bar. update(t, ring 0..1, listen 0..1)
function makeBar(parent, y) {
  const g = el('g', { transform: `translate(0,${y})` }, parent);
  el('rect', { x: -420, y: -60, width: 840, height: 120, rx: 22, fill: 'rgba(18,20,23,.85)', stroke: '#33373F', 'stroke-width': 3 }, g);
  const clip = 'cBar' + Math.round(y); const cp = el('clipPath', { id: clip }, g); el('rect', { x: -400, y: -50, width: 800, height: 100 }, cp);
  const inner = el('g', { 'clip-path': `url(#${clip})` }, g);
  const lp = label(g, -250, -100, D.L.pulse, { stroke: '#5EEAD4', fs: 30 }), lg = label(g, 250, -100, D.L.gap, { stroke: '#FBBF24', fs: 30 });
  return { g, update(t, ring = 0, listen = 0) {
    const W = 260, off = (t * 150) % W; let h = '';
    for (let k = -1; k < 5; k++) {
      const x = -400 + k * W - off;
      h += `<rect x="${x}" y="-38" width="80" height="76" rx="8" fill="#5EEAD4"/>`;
      if (ring > 0) h += `<path d="M${x + 80} -30 Q${x + 150} -8 ${x + 230} -2 L${x + 230} 2 Q${x + 150} 8 ${x + 80} 30 Z" fill="#F87736" opacity="${ring * .9}"/>`;
      if (listen > 0) h += `<rect x="${x + 86}" y="-44" width="168" height="88" rx="10" fill="none" stroke="#FBBF24" stroke-width="5" stroke-dasharray="10 8" opacity="${listen}"/>`;
    }
    inner.innerHTML = h;
  } };
}
function wavesFrom(parent, n, col) { const w = []; for (let i = 0; i < n; i++) w.push(el('path', { d: '', stroke: col, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round', opacity: 0 }, parent)); return w; }
function arcs(ws, t, x, y, dir, on, rate = 1.25, span = 360) {   // arcs travelling sideways (dir +1 right / -1 left)
  ws.forEach((w, i) => { const ph = ((t * rate) + i / ws.length) % 1, r = 40 + ph * span;
    set(w, { d: `M${x + dir * r * .55} ${y - r * .8} Q${x + dir * r * 1.05} ${y} ${x + dir * r * .55} ${y + r * .8}`, opacity: on ? (1 - ph) * .9 * on : 0 }); });
}

SC.sceneRecap = root => {                           // 1-s recap of Part 1's ink burst, then a bag walks through the gates
  const A = el('g', {}, root), Bg = el('g', {}, root);
  makeShirt(A); const inkLayer = el('g', { 'clip-path': 'url(#cShirt)' }, A); seed = 11; const ink = makeInk(inkLayer, 0, 60, 46, 300);
  const tag = makeTag(A); set(tag.g, { transform: 'translate(0,60) scale(.78)' }); tag.inner.setAttribute('opacity', 0);
  const g1 = makeGate(Bg, -300, 0), g2 = makeGate(Bg, 300, 0); const bag = makeBag(Bg);
  const q = el('text', { x: 0, y: -470, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 200, fill: '#FBBF24', opacity: 0 }, Bg, '?');
  return t => {
    const cut = .85, inA = t < cut;
    A.setAttribute('opacity', inA ? 1 : 0); Bg.setAttribute('opacity', inA ? 0 : 1);
    set(A, { transform: `translate(540,800) scale(${1 + .06 * t})` }); ink.show(clamp(.35 + t / cut * .65));
    $('flash').style.opacity = t > cut && t < cut + .08 ? .3 : 0;
    set(Bg, { transform: `translate(540,860) scale(${.95 + .03 * lin(t, cut, D.BS[1])})` });
    const bx = -560 + 560 * eio(lin(t, cut, D.CUE.door + .2));
    set(bag.g, { transform: `translate(${bx},170) scale(.8) rotate(${3 * Math.sin(t * 9)})` });
    const pl = .5 + .5 * Math.sin(t * 9); for (const g of [g1, g2]) g.tg.setAttribute('opacity', t > cut ? .25 + .5 * pl : 0);
    set(q, { opacity: lin(t, D.CUE.door, D.CUE.door + .3), transform: `scale(${t > D.CUE.door ? back(lin(t, D.CUE.door, D.CUE.door + .35)) : 1})`, 'transform-origin': '0 -540' });
  };
};

SC.scenePulses = root => {                          // both gates fire short magnetic pulses, again and again
  const cam = el('g', {}, root);
  const g1 = makeGate(cam, -330, -60), g2 = makeGate(cam, 330, -60);
  const wl = wavesFrom(cam, 4, '#5EEAD4'), wr = wavesFrom(cam, 4, '#5EEAD4');
  const lab = label(cam, 0, -250, D.L.mpulses, { stroke: '#5EEAD4', fs: 44 });
  const bar = makeBar(cam, 430);
  return t => {
    const t0 = D.BS[1];
    set(cam, { transform: `translate(540,760) scale(${1.0 + .05 * eio(lin(t, t0, D.BS[2]))})` });
    const on = lin(t, D.CUE.gates2, D.CUE.gates2 + .3), beat = ((t - t0) * 150 % 260) < 80;   // waves only while the bar shows a pulse
    arcs(wl, t, -300, -60, 1, on * (beat ? 1 : .25), 1.6, 300); arcs(wr, t, 300, -60, -1, on * (beat ? 1 : .25), 1.6, 300);
    for (const g of [g1, g2]) g.tg.setAttribute('opacity', on * (beat ? .8 : .15));
    pop(lab, t, D.CUE.pulses, 'translate(0,-250)');
    bar.g.setAttribute('opacity', lin(t, D.CUE.pulses - .3, D.CUE.pulses)); bar.update(t - t0);
  };
};

SC.sceneStrip = root => {                           // a flat label tag: a thin metal strip, like a tuning fork, 58,000 per second
  const cam = el('g', {}, root);
  const lbl = el('g', {}, cam);
  el('rect', { x: -300, y: -110, width: 600, height: 220, rx: 18, fill: '#E9EDF2', stroke: '#9AA1AB', 'stroke-width': 4, filter: 'url(#fSh)' }, lbl);
  for (let i = 0; i < 9; i++) el('rect', { x: -230 + i * 22, y: 50, width: i % 3 ? 6 : 10, height: 40, fill: '#5F6873' }, lbl);
  const cut = el('g', { opacity: 0 }, lbl);
  el('rect', { x: -260, y: -70, width: 520, height: 90, rx: 10, fill: '#1A1D22', stroke: '#5F6873', 'stroke-width': 3, 'stroke-dasharray': '10 8' }, cut);
  const strip = el('rect', { x: -230, y: -36, width: 460, height: 20, rx: 6, fill: 'url(#gMetal)' }, cut);
  const sl = label(cam, 0, -230, D.L.mstrip, { stroke: '#5EEAD4' });
  const fork = el('g', { opacity: 0 }, cam);
  el('path', { d: 'M-40 -200 L-40 0 Q-40 50 0 50 Q40 50 40 0 L40 -200', fill: 'none', stroke: 'url(#gMetal)', 'stroke-width': 22, 'stroke-linecap': 'round' }, fork);
  el('rect', { x: -12, y: 50, width: 24, height: 130, rx: 10, fill: 'url(#gMetal)' }, fork);
  const fv = [-1, 1].map(s => el('path', { d: '', stroke: '#5EEAD4', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, fork));
  const fl = label(fork, 0, 260, D.L.fork, { stroke: '#5EEAD4', fs: 34 });
  const cnt = el('text', { x: 170, y: 170, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 96, fill: '#fff', opacity: 0 }, cam, '0');
  const ps = el('text', { x: 170, y: 225, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 800, 'font-size': 40, fill: '#9AA3AF', opacity: 0 }, cam, D.L.persec);
  const kh = label(cam, 170, 305, D.L.khz, { stroke: '#FBBF24', fill: '#FBBF24', fs: 40 });
  return t => {
    const t0 = D.BS[2], f = eo(lin(t, D.CUE.fork, D.CUE.fork + .4));
    set(cam, { transform: `translate(540,${760}) scale(${1.15})` });
    set(lbl, { transform: `translate(${-170 * f},${-180 * f}) scale(${1 - .25 * f})` });
    cut.setAttribute('opacity', eo(lin(t, D.CUE.strip - .3, D.CUE.strip + .1)));
    const vib = t > D.CUE.strip ? Math.sin(t * 60) * 3 : 0; set(strip, { transform: `translate(0,${vib})` });
    pop(sl, t, D.CUE.strip + .1, `translate(${230 * f},${-230 + 50 * f})`);
    set(fork, { opacity: f, transform: `translate(-250,140) scale(.75)` });
    fv.forEach((v, i) => { const s = i ? 1 : -1, a = 8 + 6 * Math.sin(t * 40); set(v, { d: `M${s * 70} -180 Q${s * (70 + a)} -100 ${s * 70} -20 M${s * 95} -170 Q${s * (95 + a)} -100 ${s * 95} -30` }); });
    const k = eo(lin(t, D.CUE.khz - .1, D.CUE.khz + .9));
    cnt.textContent = Math.round(58000 * k).toLocaleString('en-US'); cnt.setAttribute('opacity', lin(t, D.CUE.khz - .2, D.CUE.khz));
    ps.setAttribute('opacity', lin(t, D.CUE.khz, D.CUE.khz + .3)); pop(kh, t, D.CUE.khz + .9, 'translate(170,305)');
  };
};

SC.sceneRing = root => {                            // each pulse makes it ring; after the pulse, it keeps ringing
  const cam = el('g', {}, root);
  el('rect', { x: -360, y: -80, width: 720, height: 160, rx: 14, fill: '#1A1D22', stroke: '#5F6873', 'stroke-width': 3, 'stroke-dasharray': '10 8' }, cam);
  const strip = el('rect', { x: -320, y: -16, width: 640, height: 32, rx: 8, fill: 'url(#gMetal)' }, cam);
  const vl = [-1, 1].map(() => el('path', { d: '', stroke: '#F87736', 'stroke-width': 6, fill: 'none', 'stroke-linecap': 'round' }, cam));
  const still = label(cam, 0, -200, D.L.still, { stroke: '#F87736', fill: '#F87736', fs: 46 });
  const bar = makeBar(cam, 380);
  return t => {
    const t0 = D.BS[3];
    set(cam, { transform: `translate(540,720) scale(1.2)` });
    const ph = ((t - t0) * 150 % 260), inP = ph < 80, ring = lin(t, D.CUE.ring - .3, D.CUE.ring);
    const after = t > D.CUE.stops - .2 ? 1 : 0;      // before 'stops': rings only during the pulse; after: decays through the gap
    const amp = ring * (inP ? 1 : after * Math.exp(-(ph - 80) / 110));
    set(strip, { transform: `translate(0,${Math.sin(t * 70) * 10 * amp})` });
    vl.forEach((v, i) => { const s = i ? 1 : -1; set(v, { d: `M-300 ${s * 40} Q0 ${s * (40 + 40 * amp * Math.sin(t * 35))} 300 ${s * 40}`, opacity: amp }); });
    pop(still, t, D.CUE.keeps, 'translate(0,-200)');
    bar.update(t - t0, after * ring, 0);
  };
};

SC.sceneListen = root => {                          // the gate listens in the silence; hears the ring; alarm
  const cam = el('g', {}, root);
  const g1 = makeGate(cam, -330, -60), g2 = makeGate(cam, 330, -60);
  const ear = el('g', {}, cam); el('circle', { cx: 0, cy: 0, r: 70, fill: 'rgba(18,20,23,.9)', stroke: '#FBBF24', 'stroke-width': 5 }, ear); icon(ear, 'ear-fill', 0, 0, 90, '#FBBF24');
  const lis = label(cam, -130, -250, D.L.listen, { stroke: '#FBBF24', fill: '#FBBF24', fs: 36 });
  const bag = makeBag(cam);
  const ws = wavesFrom(cam, 3, '#F87736');
  const al = label(cam, 0, -470, D.L.alarm + '!', { stroke: '#EF4444', fill: '#EF4444', fs: 80 });
  const bar = makeBar(cam, 430);
  return t => {
    const t0 = D.BS[4], A = t > D.CUE.alarm2 - .05, blink = A ? (Math.sin((t - D.CUE.alarm2) * 14) > 0 ? 1 : .35) : 0;
    set(cam, { transform: `translate(${540 + (A && t < D.CUE.alarm2 + .3 ? Math.sin(t * 90) * 8 : 0)},760)` });
    set(bag.g, { transform: 'translate(0,120) scale(.7)' }); bag.strip.setAttribute('opacity', 1); bag.halo.setAttribute('opacity', lin(t, D.CUE.hear - .2, D.CUE.hear));
    pop(ear, t, D.CUE.listen, 'translate(-330,-250)'); pop(lis, t, D.CUE.listen + .1, 'translate(-80,-250)');
    arcs(ws, t, -10, 140, -1, t > D.CUE.hear && t < D.CUE.alarm2 + .4 ? 1 : 0, 1.4, 300);
    for (const g of [g1, g2]) { g.glow.setAttribute('opacity', blink); g.bar.setAttribute('fill', A ? '#EF4444' : '#5F6873'); }
    pop(al, t, D.CUE.alarm2, 'translate(0,-470)');
    $('flash').style.opacity = A && t < D.CUE.alarm2 + .08 ? .3 : 0;
    bar.update(t - t0, 1, lin(t, D.CUE.silence - .2, D.CUE.silence + .1));
  };
};

SC.sceneRF = root => {                              // other stores: a flat coil tuned to ~8.2 MHz; same trick, different note
  const cam = el('g', {}, root);
  const st = el('g', {}, cam);
  el('rect', { x: -230, y: -230, width: 460, height: 460, rx: 26, fill: '#F4F6F9', stroke: '#AEB6C0', 'stroke-width': 4, filter: 'url(#fSh)' }, st);
  let d = ''; for (let i = 0; i < 7; i++) { const r = 190 - i * 22; d += `M${-r} ${-r} H${r} V${r} H${-r + 22} V${-r + 22} `; }
  const coil = el('path', { d, fill: 'none', stroke: '#C2410C', 'stroke-width': 9, 'stroke-linejoin': 'round' }, st);
  el('rect', { x: -40, y: -30, width: 80, height: 60, rx: 6, fill: '#7C2D12' }, st);
  const glow = el('rect', { x: -250, y: -250, width: 500, height: 500, rx: 30, fill: 'url(#gGlow)', opacity: 0 }, st); st.insertBefore(glow, st.firstChild);
  const cl = label(cam, 0, -320, D.L.coil, { stroke: '#F87736' });
  const mh = label(cam, 0, 320, D.L.mhz, { stroke: '#FBBF24', fill: '#FBBF24', fs: 60 });
  const sweep = el('path', { d: '', stroke: '#5EEAD4', 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round' }, cam);
  const back1 = wavesFrom(cam, 3, '#F87736');
  const same = label(cam, -170, 470, D.L.same, { stroke: '#5EEAD4', fs: 36 });
  const note = el('g', {}, cam); icon(note, 'music-note-fill', -70, 0, 80, '#FBBF24'); label(note, 120, 14, D.L.diff, { stroke: '#FBBF24', fs: 34 });
  return t => {
    const t0 = D.BS[5];
    set(cam, { transform: `translate(540,620) scale(${1.05 + .05 * eio(lin(t, t0, D.BS[6]))})` });
    const k = eo(lin(t, t0, D.CUE.coil + .3)); set(st, { transform: `rotate(${-8 + 8 * k}) scale(${.8 + .2 * k})` });
    pop(cl, t, D.CUE.coil, 'translate(0,-320)'); pop(mh, t, D.CUE.mhz, 'translate(0,320)');
    let p = ''; const fr = .02 + .05 * (.5 + .5 * Math.sin(t * 2.2));      // sweeping frequency from the left edge
    for (let x = -520; x <= -250; x += 6) p += (x === -520 ? 'M' : 'L') + `${x} ${Math.sin((x + t * 400) * fr) * 30}`;
    set(sweep, { d: p, opacity: lin(t, D.CUE.coil, D.CUE.coil + .3) });
    const r = t > D.CUE.same - .1 ? 1 : 0; glow.setAttribute('opacity', r * (.5 + .5 * Math.sin(t * 10)));
    coil.setAttribute('stroke', r ? '#F87736' : '#C2410C');
    arcs(back1, t, -240, 0, -1, r, 1.3, 240);
    pop(same, t, D.CUE.same, 'translate(-170,470)'); pop(note, t, D.CUE.note, 'translate(-20,560)');
  };
};

SC.sceneClose = root => {                           // pull back: the beep is your shopping, still ringing
  const cam = el('g', {}, root);
  const g1 = makeGate(cam, -300, 0), g2 = makeGate(cam, 300, 0); const bag = makeBag(cam);
  const ws = wavesFrom(cam, 4, '#F87736');
  const bp = label(cam, 0, -470, D.L.beep, { stroke: '#EF4444', fill: '#EF4444', fs: 70 });
  const sr = label(cam, 0, 420, D.L.still, { stroke: '#F87736', fill: '#F87736', fs: 40 });
  return t => {
    const t0 = D.BS[6];
    set(cam, { transform: `translate(540,820) scale(${1.15 - .15 * eio(lin(t, t0, t0 + 2))})` });
    set(bag.g, { transform: `translate(0,170) scale(.8) rotate(${2 * Math.sin(t * 9)})` });
    const s = lin(t, D.CUE.shopping - .2, D.CUE.shopping + .1), pl = .6 + .4 * Math.sin(t * 9);
    bag.strip.setAttribute('opacity', .4 + .6 * s); bag.halo.setAttribute('opacity', s * pl);
    for (let i = 0; i < ws.length; i++) { const ph = ((t * 1.3) + i / ws.length) % 1, r = 40 + ph * 260; set(ws[i], { d: `M${40 - r} ${210 - r * .4} Q40 ${210 - r} ${40 + r} ${210 - r * .4}`, opacity: s * (1 - ph) }); }
    const b = t > D.CUE.beep ? (Math.sin((t - D.CUE.beep) * 14) > 0 ? 1 : .35) * (1 - lin(t, D.CUE.shopping, D.CUE.shopping + .5) * .7) : 0;
    for (const g of [g1, g2]) { g.glow.setAttribute('opacity', b); g.tg.setAttribute('opacity', 0); }
    pop(bp, t, D.CUE.beep, 'translate(0,-470)'); pop(sr, t, D.CUE.shopping + .3, 'translate(0,420)');
  };
};

SC.sceneSub = root => {                             // spoken subscribe line + animated subscribe button (owner 2026-12-08)
  const cam = el('g', {}, root);
  const lk = el('g', { opacity: 0 }, cam);          // like button (only when the script has a like line)
  const lkc = el('circle', { cx: 0, cy: 0, r: 110, fill: '#23262C', stroke: '#4B525C', 'stroke-width': 6, filter: 'url(#fSh)' }, lk);
  const lki = el('g', {}, lk); icon(lki, 'thumbs-up-fill', 0, -6, 120, '#fff');
  const lkt = el('text', { x: 0, y: 175, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 44, fill: '#9AA3AF' }, lk, D.L.like);
  const ch = el('text', { x: 0, y: D.LIKE ? 400 : -170, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 64, fill: '#fff', opacity: 0 }, cam, D.L.chan);
  const btn = el('g', {}, cam);
  const pill = el('rect', { x: -400, y: -80, width: 800, height: 160, rx: 80, fill: '#E11D48' }, btn);
  const bt = el('text', { x: 40, y: 28, 'text-anchor': 'middle', 'font-family': 'Pop', 'font-weight': 900, 'font-size': 72, fill: '#fff', 'letter-spacing': 2 }, btn, D.L.subscribe);
  const bell = el('g', {}, btn); icon(bell, 'bell-fill', 0, 0, 84, '#fff');
  const ok = el('g', { opacity: 0 }, btn); icon(ok, 'check-bold', -310, 0, 70, '#fff');
  const cur = el('g', {}, cam); icon(cur, 'cursor-fill', 30, 40, 110, '#fff');
  return t => {
    const t0 = D.BS[7], click = D.CUE.sub + .7, on = t > click, lc = D.CUE.like + .45, liked = D.LIKE && t > lc;
    set(cam, { transform: 'translate(540,780)' });
    if (D.LIKE) {                                     // like button above, subscribe pill below it
      const la = lin(t, t0, t0 + .3);
      set(lk, { opacity: t > t0 ? 1 : 0, transform: `translate(0,-250) scale(${t > t0 ? back(la) * (t > lc && t < lc + .15 ? .9 : 1) : .001})` });
      set(lkc, { fill: liked ? '#2563EB' : '#23262C', stroke: liked ? '#93C5FD' : '#4B525C' });
      lkt.textContent = liked ? D.L.liked : D.L.like; lkt.setAttribute('fill', liked ? '#93C5FD' : '#9AA3AF');
    }
    ch.setAttribute('opacity', lin(t, D.CUE.chan - .2, D.CUE.chan + .1));
    const k = lin(t, t0, t0 + .35); set(btn, { transform: `translate(0,${D.LIKE ? 170 : 0}) scale(${t > t0 ? back(k) * (t > click && t < click + .15 ? .94 : 1) : .001})` });
    pill.setAttribute('fill', on ? '#4B525C' : '#E11D48'); bt.textContent = on ? D.L.subscribed : D.L.subscribe; set(bt, { x: on ? 0 : 40, 'font-size': on ? 64 : 72 }); ok.setAttribute('opacity', on ? 1 : 0);
    set(bell, { transform: `translate(${on ? 320 : -300},0) rotate(${on ? 18 * Math.sin((t - click) * 20) * Math.exp(-(t - click) * 2) : 0})` });
    if (D.LIKE) {                                     // cursor: to the like button, click, then down to subscribe, click
      const a = eio(lin(t, t0 + .1, lc - .05)), b = eio(lin(t, lc + .25, click - .05));
      const x = 420 - 390 * a + 90 * b, y = 360 - 590 * a + 410 * b;
      const press = (t > lc - .05 && t < lc + .12) || (t > click - .05 && t < click + .12);
      set(cur, { transform: `translate(${x},${y}) scale(${press ? .85 : 1})` });
    } else {
      const cp = eio(lin(t, t0 + .2, click - .05)); set(cur, { transform: `translate(${420 - 330 * cp},${360 - 330 * cp}) scale(${t > click - .05 && t < click + .12 ? .85 : 1})` });
    }
  };
};

// ---------- shell: scenes, transitions, captions, badge, end card ----------
const RUN = D.SCENES.map(s => { const root = el('g', { opacity: 0 }); return { ...s, root, up: SC[s.fn](root) }; });
$('part').textContent = D.L.part; $('illus').textContent = D.L.illus;
$('card').querySelector('.a').textContent = D.L.next + ' →'; $('card').querySelector('.b').textContent = D.L.nextsub;
const capEl = $('cap'); let lastChunk = -1;
window.render = t => {
  for (const s of RUN) {
    const on = t >= s.t0 && t < s.t1;
    s.root.setAttribute('opacity', on ? 1 : 0);
    if (!on) continue;
    s.up(t);
    const k = s.t0 > 0 ? eo(lin(t, s.t0, s.t0 + .28)) : 1;     // whip-in: quick scale + slide on each new scene
    s.root.setAttribute('transform', `translate(${(1 - k) * 160},0) translate(540,800) scale(${.9 + .1 * k}) translate(-540,-800)`);
  }
  const ci = D.CH.findIndex(c => t >= c.t0 && t < c.t1);
  if (ci !== lastChunk) { capEl.innerHTML = ci < 0 ? '' : D.CH[ci].w.map(w => `<span>${w.w}</span>`).join(''); lastChunk = ci; }
  if (ci >= 0) [...capEl.children].forEach((sp, i) => sp.className = (t >= D.CH[ci].w[i].s - .04 && (i + 1 >= D.CH[ci].w.length || t < D.CH[ci].w[i + 1].s - .04)) ? 'on' : '');
  if (ci >= 0) { const k = lin(t, D.CH[ci].t0, D.CH[ci].t0 + .12); capEl.style.transform = `scale(${.92 + .08 * k})`; }
  const CARD = D.CUE.card ?? 1e9, ck = lin(t, CARD, CARD + .35), card = $('card');   // end card: PART 2 → (Part 1 only)
  card.style.opacity = ck; card.style.transform = `translateY(${(1 - eo(ck)) * 80}px) scale(${t > CARD ? back(ck) * (1 + .02 * Math.sin(t * 5)) : .8})`;
  $('illus').style.opacity = t > (D.CUE.card ?? D.CUE.sub ?? 1e9) - .2 ? 0 : 1;
};
document.fonts.ready.then(() => { for (const [r, tx] of LBL) { const w = tx.getComputedTextLength() + 40; set(r, { x: -w / 2, width: w }); } window.render(0); window.READY = true; });
</script></body></html>'''

SHIRT = 'M-150 -400 Q0 -330 150 -400 L380 -300 L470 -60 L330 -20 L320 400 L-320 400 L-330 -20 L-470 -60 L-380 -300 Z'
page = D / f'{TID}.html'
if LANG == 'ta':   # Tamil words are long: slightly smaller captions
    HTML = HTML.replace('font:900 88px/1.18 Pop', 'font:900 78px/1.3 Pop')
page.write_text(HTML.replace('__FONTS__', str(FONTS)).replace('__SHIRT__', SHIRT).replace('__DATA__', json.dumps(DATA, ensure_ascii=False)))
print(TID, 'DUR', DUR, 'cues', CUE)

PW = "const { chromium } = require('playwright');"
if os.environ.get('STILLS'):
    ts = [float(x) for x in os.environ['STILLS'].split(',')]
    js = PW + "(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('pageerror',e.message);process.exit(1)});await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:60000});for(const t of %s){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:'%s/%s_st_'+t+'.png'});}await b.close();})();" % (page, json.dumps(ts), OUT, TID)
    (OUT / 'st.cjs').write_text(js); subprocess.run(['node', str(OUT / 'st.cjs')], check=True); sys.exit(0)

# ---------------------------------------------------------------- audio: VO + music bed + SFX on the cues
SR = 48000
def load(p):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32).reshape(-1, 2).copy()
C = CUE
SFX = {1: lambda: [('whoosh', BS[k] - .2, .35) for k in range(1, len(B))] +
          [('snap', C['snip'] - .03, .8), ('impact', C['burst'] - .05, .7), ('hiss', C['burst'], .35), ('scan', C['reveal'], .35),
           ('pop', C['vials'], .4), ('pop', C['vials'] + .12, .35), ('pop', C['inklabel'], .35), ('servo', C['pull'] + .1, .4),
           ('glitch', C['crack'], .55), ('snap', C['crack'], .6), ('thud', C['stain'] - .1, .55), ('stamp', C['cross'], .6),
           ('hum', C['magnet'], .4), ('lock', C['lock'], .55), ('click', C['free'], .6), ('ding', C['free'] + .2, .4),
           ('chirp', C['hidden'], .4), ('ping', C['gates'], .4), ('error', C['alarm'], .55), ('riser', C['card'] - .6, .35), ('impact', C['card'], .45)],
       2: lambda: [('whoosh', BS[k] - .2, .35) for k in range(1, len(B))] +
          [('glitch', .05, .4), ('impact', .85, .4), ('servo', 1.0, .3), ('error', C['door'], .3), ('hum', C['gates2'], .35),
           ('ping', C['pulses'], .35), ('scan', C['strip'], .4), ('chirp', C['fork'], .4), ('tick', C['khz'], .3), ('ding', C['khz'] + .9, .35),
           ('chirp', C['ring'], .35), ('hum', C['keeps'], .35), ('ping', C['listen'], .35), ('chirp', C['hear'], .4), ('error', C['alarm2'], .6),
           ('pop', C['coil'], .4), ('scan', C['mhz'], .35), ('chirp', C['same'], .35), ('ding', C['note'], .35), ('error', C['beep'], .45),
           ('pop', C['sub'], .4), ('click', C['sub'] + .7, .7), ('ding', C['sub'] + .75, .45)]
          + ([('click', C['like'] + .45, .6), ('ding', C['like'] + .5, .35)] if LIKE else [])}[PART]()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + tl['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + tl['music'])[:n] * .12; mix[:len(mu)] += mu
for name, t, v in SFX:
    if not 0 <= t < DUR: continue
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(t * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
fade = int(.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix = np.tanh(mix * 1.1) / 1.1
with wave.open(str(OUT / f'{TID}_mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())

# ---------------------------------------------------------------- frames -> H.264, then mux + loudness
vid = OUT / f'{TID}_video.mp4'
js = PW + f'''const {{ spawn }} = require('child_process');
(async () => {{ const br = await chromium.launch({{ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] }});
 const p = await br.newPage({{ viewport: {{ width: 1080, height: 1920 }} }}); p.on('pageerror', e => {{ console.error('pageerror', e.message); process.exit(1); }});
 await p.goto('file://{page}'); await p.waitForFunction(() => window.READY === true, null, {{ timeout: 60000 }});
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','{vid}']);
 const N = Math.round({DUR} * 30);
 for (let f = 0; f < N; f++) {{ await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 150 === 0) console.log('frame', f, '/', N); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close(); }})();'''
(OUT / f'{TID}_render.cjs').write_text(js)
subprocess.run(['node', str(OUT / f'{TID}_render.cjs')], check=True)
final = OUT / f'{TID}.mp4'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(vid), '-i', str(OUT / f'{TID}_mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(final)], check=True)
print('done', final)
