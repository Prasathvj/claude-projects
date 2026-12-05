"""Tamil version of kodak01 (kodak01ta, TechDecoded தமிழ்). Same method as tools/build_dossier_ta.py: the kodak01 page runs on the
ENGLISH timeline; each Tamil frame time is mapped to English time (piecewise-linear warp on line starts/ends + scene cuts);
visual cues Wt(name, n) are re-pointed at the matching Tamil word (CUE); captions are Tamil; headings translated (TR);
Tamil fonts merged by unicode-range; the outro adds a LIKE button for the spoken like line.
Usage: python3 tools/build_dossier_kodak01_ta.py  (STILLS=t1,t2 for Tamil-time stills)"""
import json, os, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

D = Path('hf/kodak01-dossier')
EN = json.load(open('src/episodes/kodak01-short.timeline.json'))
TA = json.load(open('src/episodes/kodak01ta-short.timeline.json'))
DUR_EN = round(EN['beats'][-1]['start'] + EN['beats'][-1]['vo'] + 1.3, 2)
DUR_TA = round(TA['beats'][-1]['start'] + TA['beats'][-1]['vo'] + 1.6, 2)
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
wen = [{'w': w['w'], 'n': norm(w['w']), 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)} for b in EN['beats'] for w in b['words']]
WtEN = lambda n, i=0: [w for w in wen if w['n'].startswith(n)][i]['s']
bwEN = lambda b, i: EN['beats'][b]['start'] + EN['beats'][b]['words'][i]['s']
tw = lambda b, i: TA['beats'][b]['start'] + TA['beats'][b]['words'][i]['s']
BS = [b['start'] for b in EN['beats']]
K = {'bur': round(WtEN('then') - .12, 3), 'c1': BS[1], 'eng': round(bwEN(1, 2) - .15, 3), 'c2': BS[2], 'c3': BS[3], 'c4': BS[4], 'c5': BS[5], 'c6': BS[6],
     'c7': BS[7], 'c8': BS[8], 'ph': round(WtEN('then', 1) - .15, 3), 'c9': BS[9], 'ir': round(bwEN(9, 6) - .15, 3), 'c10': BS[10], 'c11': BS[11], 'end': DUR_EN}

# ---- warp anchors (english time, tamil time)
A = [(0, 0)]
for be, bt in zip(EN['beats'], TA['beats']):
    A += [(be['start'], bt['start']), (be['start'] + be['vo'], bt['start'] + bt['vo'])]
A += [(K['bur'], tw(0, 4) - .12), (K['eng'], tw(1, 1) - .15), (K['ph'], tw(8, 9) - .15), (K['ir'], tw(9, 5) - .15), (DUR_EN, DUR_TA)]
A = sorted(set(A))
assert all(b[1] > a[1] for a, b in zip(A, A[1:])), A
AE, AT = np.array([a[0] for a in A]), np.array([a[1] for a in A])
warp = lambda te: float(np.interp(te, AE, AT))
unwarp = lambda tt: float(np.interp(tt, AT, AE))

# ---- cue map: english Wt(name, nth) -> tamil (beat, word)
CUE = {('invented', 0): (0, 3), ('digital', 0): (0, 1), ('camera', 0): (0, 2), ('then', 0): (0, 4), ('buried', 0): (0, 6), ('why', 0): (0, 7),
       ('1975', 0): (1, 0), ('kodak', 1): (1, 1), ('engineer', 0): (1, 2), ('steve', 0): (1, 3), ('first', 0): (1, 6), ('portable', 0): (1, 7), ('builds', 0): (1, 8),
       ('looks', 0): (2, 0), ('iphone', 0): (2, 2), ('and', 0): (2, 4), ('toaster', 0): (2, 9), ('college', 0): (2, 11),
       ('36', 0): (3, 1), ('16', 0): (3, 5), ('shocking', 0): (3, 8), ('zero', 0): (3, 9), ('megapixels', 0): (3, 13),
       ('tape', 0): (4, 8), ('takes', 0): (4, 4), ('23', 0): (4, 6), ('seconds', 0): (4, 7), ('yes', 0): (4, 9),
       ('bosses', 0): (5, 2), ('shows', 0): (5, 3), ('reportedly', 0): (5, 5), ('thats', 0): (5, 7), ('dont', 0): (5, 10), ('anyone', 0): (5, 11),
       ('kodak', 2): (6, 6), ('money', 0): (6, 7), ('film', 0): (6, 9),
       ('film', 1): (7, 2), ('developing', 0): (7, 3), ('prints', 0): (7, 4), ('digital', 2): (7, 5), ('no', 0): (7, 7), ('no', 1): (7, 9), ('repeat', 0): (7, 11), ('business', 0): (7, 13),
       ('past', 0): (8, 1), ('protected', 0): (8, 2), ('future', 0): (8, 4), ('loaded', 0): (8, 6), ('then', 1): (8, 9), ('smartphones', 0): (8, 10), ('pocket', 0): (8, 12),
       ('2012', 0): (9, 0), ('kodak', 4): (9, 1), ('bankruptcy', 0): (9, 2), ('photography', 0): (9, 6), ('invented', 1): (9, 7), ('disrupted', 0): (9, 11),
       ('see', 0): (10, 3), ('present', 0): (10, 7), ('afraid', 0): (10, 8),
       ('liketa', 0): (11, 2), ('liked', 0): (11, 3), ('techdecoded', 0): (11, 8), ('subscribe', 0): (11, 10), ('more', 0): (11, 11)}
OVR = {f'{n}|{i}': round(unwarp(tw(*bw)), 3) for (n, i), bw in CUE.items()}
Wt = lambda n, i=0: OVR.get(f'{n}|{i}', WtEN(n, i))

# ---- Tamil caption chunks (english time)
chunks = []
for b in TA['beats']:
    ws = [{'w': w['w'], 's': b['start'] + w['s'], 'e': b['start'] + w['e']} for w in b['words']]
    cur = []
    for w in ws:
        cur.append(w)
        if re.search(r'[.,:;?!]$', w['w']) or len(cur) >= 2 or sum(len(x['w']) + 1 for x in cur) >= 15:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t0 = ch[0]['s'] - .05
    t1 = chunks[k + 1][0]['s'] - .05 if k + 1 < len(chunks) else DUR_TA
    if k + 1 < len(chunks) and chunks[k + 1][0]['s'] - ch[-1]['e'] > 1.2: t1 = ch[-1]['e'] + 1.2
    CH.append({'t0': round(unwarp(t0), 3), 't1': round(unwarp(t1), 3), 'w': [{'w': w['w'], 's': round(unwarp(w['s']), 3), 'e': round(unwarp(w['e']), 3)} for w in ch]})

# ---- shakes / flashes / sfx from the English build script, evaluated with the re-pointed cues
src = Path('tools/build_dossier_kodak01.py').read_text()
ns = {'Wt': Wt, 'K': K, 'BS': BS, 'DUR': DUR_EN}
exec(src[src.index('CUTS = ['):src.index('# ---- page')], ns)
exec(src[src.index('# ---- SFX plan'):src.index('SR = 48000')], ns)
SH, FL, SFX = ns['SH'], ns['FL'], ns['SFX'] + [('pop', Wt('liketa') - .05, .4), ('click', Wt('liked') + .05, .55), ('ding', Wt('liked') + .15, .35)]

# ---- page: the English build.html (regenerate it first so it matches the English render)
subprocess.run([sys.executable, 'tools/build_dossier_kodak01.py'], check=True, env={**os.environ, 'STILLS': '0.5'}, stdout=subprocess.DEVNULL)
html = (D / 'build.html').read_text()
m = re.search(r'const CH = (\[.*?\]);\n', html, re.S); html = html[:m.start(1)] + json.dumps(CH, ensure_ascii=False) + html[m.end(1):]
html = re.sub(r'const SHAKES = .*?;\n', 'const SHAKES = ' + json.dumps(SH) + ';\n', html, 1)
html = re.sub(r'const FLASHES = .*?;\n', 'const FLASHES = ' + json.dumps(FL) + ';\n', html, 1)
html = html.replace('const Wt = (w, n = 0) => WORDS.filter', f'const OVR = {json.dumps(OVR)};\nconst Wt = (w, n = 0) => OVR[w + "|" + n] ?? WORDS.filter')
TAF = ("@font-face{font-family:'Slab';src:url(fonts/catamaran-tamil-900-normal.woff2);unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n"
       "@font-face{font-family:'Bagel';src:url(fonts/baloo-thambi-2-tamil-800-normal.woff2);unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n"
       "@font-face{font-family:'JBM';src:url(fonts/mukta-malar-tamil-800-normal.woff2);font-weight:800;unicode-range:U+0B80-0BFF;font-display:block}\n"
       "@font-face{font-family:'Mont';src:url(fonts/mukta-malar-tamil-800-normal.woff2);font-weight:900;unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n")
html = html.replace("@font-face{font-family:'Slab'", TAF + "@font-face{font-family:'Slab'", 1)
html = html.replace("'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789$,.:?!·…→✓%&\\''", "'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789$,.:?!·…→✓%&\\'அஆஇஈஉஊஎஏஐஒஓகஙசஞடணதநபமயரலவழளறனஜஷஸஹாிீுூெேைொோௌ்₹'")
FIT = "  const ws = arr.map(c => measure(c, size, family, weight)); const total = ws.reduce((a, b) => a + b, 0) + ls * (arr.length - 1);\n"
html = html.replace(FIT, FIT + "  if (!o._fit) { const avail = anchor === 'middle' ? W - 90 : anchor === 'end' ? x - 45 : W - 45 - x; if (total > avail) { parent.removeChild(g); return chars(parent, str, { ...o, size: size * avail / total, _fit: 1 }); } }\n")
assert 'o._fit' in html
html = html.replace('const arr = [...str];', "const arr = [...new Intl.Segmenter('ta', { granularity: 'grapheme' }).segment(str)].map(s => s.segment);")
# outro: folder up a little, LIKE button for the spoken like line
OLD = "tf(fo.g, 540, drop(t, K.c11 + .02, 780), .9, -3); stampAnim(cc, t, K.c11 + .6, 540, 790, -10);"
assert OLD in html
html = html.replace(OLD, "tf(fo.g, 540, drop(t, K.c11 + .02, 690), .85, -3); stampAnim(cc, t, K.c11 + .6, 540, 700, -10);\n"
    "      tf(lk, 540, lerp(2300, 985, E.back(seg(t, Wt('liketa') - .15, Wt('liketa') + .25))), t > Wt('liked') && t < Wt('liked') + .12 ? .92 : 1);\n"
    "      const on = t > Wt('liked'); lkR.setAttribute('fill', on ? 'url(#hlg)' : C.cream); lkT.setAttribute('fill', on ? '#FFFFFF' : C.ink); lkI.setAttribute('fill', on ? '#FFFFFF' : C.ink); lkT.textContent = on ? 'லைக் ✓' : 'லைக்';")
OLD2 = "    const cur = el('path', { d: 'M0 0 L0 90 L24 68 L42 108 L58 100 L40 62 L72 62 Z'"
assert html.count(OLD2) == 1
html = html.replace(OLD2, "    const lk = el('g', {}, g); el('rect', { x: -170, y: -48, width: 340, height: 104, rx: 52, fill: '#A8301A' }, lk); const lkR = el('rect', { x: -170, y: -58, width: 340, height: 104, rx: 52, fill: C.cream, stroke: C.ink, 'stroke-width': 7 }, lk);\n"
    "    const lkI = el('path', { d: 'M-118 -14 L-118 26 L-100 26 L-100 -14 Z M-94 -14 L-80 -46 C-76 -54 -64 -52 -66 -42 L-70 -22 L-48 -22 C-40 -22 -38 -14 -41 -8 L-48 20 C-50 25 -54 26 -58 26 L-94 26 Z', fill: C.ink }, lk);\n"
    "    const lkT = txt(lk, 'லைக்', { x: 30, y: 14, 'font-size': 52, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });\n" + OLD2)
TR = {'INVENTED IT': 'கண்டுபிடிப்பு', 'THE DIGITAL CAMERA': 'டிஜிட்டல் கேமரா', 'THEN...': 'அப்புறம்...', 'BURIED': 'புதைச்சாச்சு', "IT'S 1975": '1975',
      'THE INVENTOR': 'கண்டுபிடிச்சவர்', 'STEVE SASSON': 'ஸ்டீவ் சாஸன்', 'ENGINEER': 'இன்ஜினியர்', "WORLD'S FIRST": 'உலகின் முதல்', 'PORTABLE · SELF-CONTAINED': 'போர்ட்டபிள் டிஜிட்டல் கேமரா',
      'LOOKS LIKE...': 'பார்க்க...', 'A PHONE?': 'ஃபோன்?', 'A TOASTER': 'டோஸ்டர்!', 'THE SPECS': 'ஸ்பெக்ஸ்', 'EXHIBIT 02 · SPEC SHEET': 'சாட்சி 02 · ஸ்பெக்ஸ்',
      'WEIGHT': 'எடை', 'POWER': 'பேட்டரி', 'IMAGE': 'படம்', 'SHOCKING': 'அதிர்ச்சி!', 'ONE PHOTO =': 'ஒரு போட்டோ =', 'SAVING TO TAPE...': 'டேப்ல சேவ் ஆகுது...',
      'YES. A CASSETTE.': 'ஆமா, கேசட்!', 'THE BOSSES': 'பாஸ்கள்', 'REPORTED REACTION · NYT, 2008': 'சொல்லப்படும் ரியாக்ஷன் · NYT 2008', 'CONFIDENTIAL': 'ரகசியம்',
      'WHY HIDE IT?': 'ஏன் மறைக்கணும்?', 'FILM': 'ஃபிலிம்', '1976: KODAK SOLD 90% OF': '1976: அமெரிக்க ஃபிலிம் விற்பனையில்', 'ALL FILM IN THE US': '90% கோடாக்',
      'THE MONEY LOOP': 'பண சுழற்சி', 'DEVELOPING': 'டெவலப்பிங்', 'PRINTS': 'பிரிண்ட்', 'DIGITAL PHOTO': 'டிஜிட்டல் போட்டோ', 'NO REPEAT BUSINESS': 'திரும்ப வியாபாரம் இல்ல',
      'GUARDING FILM': 'ஃபிலிமை காப்பாத்துது', 'ANALYSIS': 'எங்கள் பார்வை', 'FILM BUSINESS': 'ஃபிலிம் பிசினஸ்', 'THE FUTURE': 'எதிர்காலம்', 'SMARTPHONES': 'ஸ்மார்ட்ஃபோன்',
      'A CAMERA IN EVERY POCKET': 'எல்லார் பாக்கெட்லயும் கேமரா', 'JANUARY 2012': 'ஜனவரி 2012', 'BUSINESS NEWS': 'பிசினஸ் செய்தி', 'JANUARY 19, 2012': 'ஜனவரி 19, 2012',
      'KODAK FILES': 'கோடாக்', 'FOR BANKRUPTCY': 'திவால் அறிவிப்பு', 'ILLUSTRATION': 'மாதிரி படம்', 'BANKRUPT': 'திவால்', 'THE IRONY': 'முரண்',
      'INVENTED BY KODAK': 'கோடாக் கண்டுபிடிப்பு', 'DISRUPTED': 'வீழ்ச்சி', 'THE LESSON': 'பாடம்', 'COULD SEE': 'பார்க்க முடிஞ்சது', 'TOO AFRAID TO': 'இழக்க பயம்:',
      'LOSE THE PRESENT': 'இப்போ இருக்குறது', 'REAL CAUSE': 'உண்மை காரணம்', 'CASE CLOSED': 'கேஸ் க்ளோஸ்', 'with Max': 'தமிழ்', 'SUBSCRIBE': 'சப்ஸ்க்ரைப்', 'SUBSCRIBED ✓': 'சப்ஸ்க்ரைப் ✓',
      'THE CAMERA': 'கேமரா', 'FILE': 'கோப்பு', 'THE PROTOTYPE': 'புரோட்டோடைப்', 'THE MEETING': 'மீட்டிங்', 'THE MONEY': 'பணம்', 'THE SHIFT': 'மாற்றம்', 'VERDICT': 'தீர்ப்பு',
      'THE FALL': 'வீழ்ச்சி', 'CLOSED': 'முடிவு'}
for k in range(1, 6): TR[f'EXHIBIT 0{k}'] = f'சாட்சி 0{k}'
for en, ta in TR.items():
    html = html.replace(f"'{en}'", f"'{ta}'")
html = html.replace('"That\'s cute."', "'க்யூட்டா இருக்கு.'").replace('"But don\'t tell anyone."', "'யார்கிட்டயும் சொல்லாதீங்க.'").replace('"WORLD\'S FIRST"', "'உலகின் முதல்'").replace('"IT\'S 1975"', "'1975'")
for left in ("That's cute", "don't tell", "WORLD'S", "IT'S 1975", "'BURIED'", "'SHOCKING'"):
    assert left not in html, left
OUT = D / 'out_ta'; OUT.mkdir(exist_ok=True)
(D / 'build_ta.html').write_text(html)
page = (D / 'build_ta.html').resolve()
print('DUR_TA', DUR_TA)
if os.environ.get('STILLS'):
    ts = [float(x) for x in os.environ['STILLS'].split(',')]
    js = "const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('pageerror',e.message));await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:60000});for(const [t,te] of %s){await p.evaluate(t=>window.render(t),te);await p.screenshot({path:'%s/st_'+t+'.png'});}await b.close();})();" % (page, json.dumps([[t, unwarp(t)] for t in ts]), OUT.resolve())
    (OUT / 'st.cjs').write_text(js); subprocess.run(['node', str(OUT / 'st.cjs')], check=True); sys.exit(0)

SR = 48000
def load(p):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR_TA * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + TA['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + TA['music'])[:n] * .16; mix[:len(mu)] += mu
for name, t, v in SFX:
    tt = warp(t)
    if tt >= DUR_TA: continue
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(max(0, tt) * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
mix = np.tanh(mix * 1.1) / 1.1
with wave.open(str(OUT / 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
N = round(DUR_TA * 30)
(OUT / 'times.json').write_text(json.dumps([round(unwarp(f / 30), 4) for f in range(N)]))
js = f'''const {{ chromium }} = require('playwright'); const {{ spawn }} = require('child_process'); const T = require('{(OUT / 'times.json').resolve()}');
(async () => {{ const b = await chromium.launch({{ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] }});
 const p = await b.newPage({{ viewport: {{ width: 1080, height: 1920 }} }}); p.on('pageerror', e => console.error('pageerror', e.message));
 await p.goto('file://{page}'); await p.waitForFunction(() => window.READY === true, null, {{ timeout: 60000 }});
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','{(OUT / 'video.mp4').resolve()}']);
 for (let f = 0; f < T.length; f++) {{ await p.evaluate(t => window.render(t), T[f]); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 150 === 0) console.log('frame', f, '/', T.length); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); }})();'''
(OUT / 'render.cjs').write_text(js)
subprocess.run(['node', str(OUT / 'render.cjs')], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(OUT / 'kodak01ta_dossier.mp4')], check=True)
print('done')
