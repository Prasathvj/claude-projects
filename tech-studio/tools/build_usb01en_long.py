"""usb01 ENGLISH long video (Eric, ElevenLabs v4): the Tamil page with English captions/headings; scene cues are the Tamil word
cues projected proportionally into each English line. Based on the Tamil (16:9 Halftone Dossier, owner palette, ElevenLabs Orus v4).
Page = knight01 helpers (resized) + hf/usb01-long/{helpers,helpers2,ch0_hook,ch1..ch5,engine}.js.
Usage: python3 tools/build_usb01_long.py   (STILLS=t1,t2 for stills only)"""
import json, os, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

D = Path('hf/usb01-long'); OUTD = Path('hf/usb01en-long')
TA = json.load(open('src/episodes/usb01-long.timeline.json'))
tl = json.load(open('src/episodes/usb01en-long.timeline.json'))
B = tl['beats']; BS = [b['start'] for b in B]
# Tamil word cue (beat b, word i) -> same relative position inside the English line
WT = [[round(be['start'] + (w['s'] / bt['vo']) * be['vo'], 3) for w in bt['words']] for bt, be in zip(TA['beats'], B)]
T = lambda b, i: WT[b][i]
DUR = round(B[-1]['start'] + B[-1]['vo'] + 2.0, 2)
r = lambda x: round(x, 3)
K = {'s2': r(T(0, 5) - .1), 's3': r(T(0, 11) - .1), 's4': BS[1], 's5': r(T(1, 7) - .15), 's6': BS[2], 's7': r(T(2, 4) - .15), 's8': BS[3], 's9': r(T(3, 9) - .15),
     'c1a': BS[4], 'c1b': r(T(4, 17) - .1), 'c1c': BS[5], 'c1d': BS[6], 'c1e': r(T(6, 14) - .1), 'c1f': BS[7], 'c1g': r(T(7, 16) - .1), 'c1h': r(T(7, 37) - .1), 'c1i': BS[8],
     'c2card': BS[9], 'c2a': r(T(9, 4) - .1), 'c2b': BS[10], 'c2c': r(T(10, 29) - .1), 'c2d': BS[11], 'c2e': BS[12], 'c2f': r(T(12, 13) - .1), 'c2g': BS[13],
     'c2h': r(T(13, 25) - .1), 'c2i': r(T(13, 35) - .1), 'c2j': BS[14], 'c2k': r(T(14, 12) - .1), 'c2l': r(T(14, 28) - .1),
     'c3card': BS[15], 'c3b': r(T(15, 5) - .1), 'c3c': r(T(15, 26) - .1), 'c3d': BS[16], 'c3e': r(T(16, 23) - .1), 'c3f': BS[17], 'c3g': r(T(17, 16) - .1), 'c3h': r(T(17, 33) - .1),
     'c4card': BS[18], 'c4a': r(T(18, 8) - .1), 'c4b': r(T(18, 33) - .1), 'c4c': BS[19], 'c4d': BS[20], 'c4e': BS[21], 'c4f': r(T(21, 24) - .1), 'c4g': r(T(21, 32) - .1),
     'c5card': BS[22], 'c5a': BS[23], 'c5b': r(T(23, 33) - .1), 'c5c': BS[24], 'c5d': r(T(24, 20) - .1), 'c5e': BS[25], 'c5f': r(T(25, 27) - .1), 'o1': BS[26], 'o2': BS[27], 'end': DUR}
order = sorted(K.items(), key=lambda kv: kv[1]); names = [n for n, _ in order]
assert all(b[1] > a[1] for a, b in zip(order, order[1:])), order
nxt = lambda n: K[names[names.index(n) + 1]]
DARKS = ['s4', 's5', 's6', 's7', 'c1g', 'c1h', 'c1i', 'c2card', 'c2b', 'c2d', 'c2f', 'c2h', 'c2j', 'c2l', 'c3card', 'c3c', 'c3e', 'c3f', 'c3g', 'c3h', 'c4card', 'c4e', 'c4g', 'c5card', 'o2']
hookcard = r(T(3, 19) - .1)
META = {'dark': [[K[n], nxt(n)] for n in DARKS] + [[hookcard, K['c1a']]],
        'cards': [[hookcard, K['c1a']], [K['c2card'], K['c2a']], [K['c3card'], K['c3b']], [K['c4card'], K['c4a']], [K['c5card'], K['c5a']]],
        'chips': [[0, K['c1a'], 'HOOK · JUICE JACKING', 'AIRPORT'], [K['c1a'], K['c2card'], 'CHAPTER 1 · INSIDE THE CABLE', '4 WIRES'], [K['c2card'], K['c3card'], 'CHAPTER 2 · 2 DANGERS', '3 SEC'],
                  [K['c3card'], K['c4card'], 'CHAPTER 3 · HACKER CABLE', 'O.MG'], [K['c4card'], K['c5card'], 'CHAPTER 4 · ALLOW?', '3 REASONS'], [K['c5card'], K['o1'], 'CHAPTER 5 · 3 WAYS', 'SAFE'],
                  [K['o1'], K['o2'], 'OUTRO', 'LIKE'], [K['o2'], DUR + 1, 'NEXT VIDEO', 'AI SCAM']],
        'max': [[K['s2'] + .05, K['s3'], {'brows': 'worried', 'eyes': 'wide', 'mouth': 'wavy', 'arms': 'phone', 'extra': ['sweat']}],
                [K['s3'], K['s4'], {'brows': 'up', 'eyes': 'open', 'mouth': 'smile', 'arms': 'point'}],
                [T(1, 19) - .2, K['s6'], {'brows': 'high', 'eyes': 'wide', 'mouth': 'shock', 'arms': 'hands-up', 'extra': ['bang']}],
                [T(3, 4), K['s9'], {'brows': 'focused', 'eyes': 'squint', 'mouth': 'flat', 'arms': 'chin'}],
                [K['s9'], hookcard, {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'thumbs', 'extra': ['spark']}],
                [K['c1a'] + .1, K['c1b'], {'brows': 'focused', 'eyes': 'squint', 'mouth': 'flat', 'arms': 'chin'}],
                [K['c1f'] + .1, K['c1g'], {'brows': 'up', 'eyes': 'open', 'mouth': 'smile', 'arms': 'point'}],
                [K['c3b'] + .1, K['c3c'], {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'thumbs'}],
                [K['c4b'] + .1, K['c4c'], {'brows': 'worried', 'eyes': 'open', 'mouth': 'flat', 'arms': 'shrug', 'extra': ['question']}],
                [K['o1'] + .1, K['o2'], {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'point', 'extra': ['spark']}],
                [K['o2'] + .1, DUR + 1, {'brows': 'up', 'eyes': 'open', 'mouth': 'smile', 'arms': 'point'}]],
        'wipes': []}
cols = ['#FF6B00', '#3B82F6', '#0F172A', '#EF4444', '#1F1A17', '#10B981', '#FBBF24']
for k, (n, t) in enumerate(order[:-1]):
    if t > .5: META['wipes'].append([t, cols[k % len(cols)]])
# captions
chunks = []
for b in B:
    ws = [{'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)} for w in b['words']]
    cur = []
    for w in ws:
        cur.append(w)
        if re.search(r'[.,:;?!…—]$', w['w']) or len(cur) >= 3 or sum(len(x['w']) + 1 for x in cur) >= 18:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .05 if k + 1 < len(chunks) else DUR
    if k + 1 < len(chunks) and t1 - ch[-1]['e'] > 1.2: t1 = ch[-1]['e'] + 1.2
    CH.append({'t0': round(ch[0]['s'] - .05, 3), 't1': round(t1, 3), 'w': ch})
STAMPS = [T(1, 6) + .1, T(1, 19) + .1, T(2, 15) + .05, T(4, 20) + .05, T(7, 46) + .05, T(10, 28) - .1, T(19, 15), T(21, 31) + .05]
SH = [[s, 14, .3] for s in STAMPS] + [[T(2, 2), 20, .3], [T(2, 3), 24, .35], [T(0, 17) + .6, 16, .3], [T(14, 33) - .1, 22, .35], [K['c3c'] + .05, 18, .3]]
FL = [[T(2, 3), .45], [T(0, 17) + .6, .35], [T(14, 33) - .1, .45], [K['c1i'], .35]]

# ---- page
src = Path('hf/knight01-dossier/index.html').read_text().split('\n')
head = '\n'.join(src[:112]) + '\n'
for a, b in [('width:1080px;height:1920px', 'width:1920px;height:1080px'), ('viewBox="0 0 1080 1920"', 'viewBox="0 0 1920 1080"'),
             ('width="1080" height="1920"', 'width="1920" height="1080"'), ('background:#F4EDE3', 'background:#FFF8F0'),
             ('const W = 1080, H = 1920, FPS = 30, DUR = 16.3;', f'const W = 1920, H = 1080, FPS = 30, DUR = {DUR};')]:
    assert a in head, a; head = head.replace(a, b)
head = re.sub(r"const C = \{.*?\};", "const C = { paper:'#FFF8F0', ink:'#1F1A17', slate:'#0F172A', slate2:'#1E293B', orange:'#FF6B00', yellow:'#FBBF24', red:'#EF4444', teal:'#FF6B00', cream:'#FFF8F0', green:'#10B981', peach:'#FDBA74', blue:'#3B82F6' };", head, count=1)
head = head.replace('<stop offset="0" stop-color="#F87736"/>', '<stop offset="0" stop-color="#FF6B00"/>')
TAF = ("@font-face{font-family:'Slab';src:url(fonts/catamaran-tamil-900-normal.woff2);unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n"
       "@font-face{font-family:'Bagel';src:url(fonts/baloo-thambi-2-tamil-800-normal.woff2);unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n"
       "@font-face{font-family:'JBM';src:url(fonts/mukta-malar-tamil-800-normal.woff2);font-weight:800;unicode-range:U+0B80-0BFF;font-display:block}\n"
       "@font-face{font-family:'Mont';src:url(fonts/mukta-malar-tamil-800-normal.woff2);font-weight:900;unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n")
head = head.replace("@font-face{font-family:'Slab'", TAF + "@font-face{font-family:'Slab'", 1)
head = head.replace('const arr = [...str];', "const arr = [...new Intl.Segmenter('ta', { granularity: 'grapheme' }).segment(str)].map(s => s.segment);")
sample = Path('hf/usb01-sample/scenes.js').read_text()
pre = sample[:sample.index('function buildAll() {')]
parts = [pre, (D / 'meta_head.js').read_text(), 'function buildAll() {\n'] + [(D / f).read_text() for f in ('helpers.js', 'helpers2.js', 'ch0_hook.js', 'ch1.js', 'ch2.js', 'ch3.js', 'ch4.js', 'ch5.js', 'engine.js')]
body = ''.join(parts)
for k, v in {'__WT__': WT, '__CUTS__': K, '__CHUNKS__': CH, '__SHAKES__': SH, '__FLASHES__': FL, '__META__': META}.items():
    body = body.replace(k, json.dumps(v, ensure_ascii=False))
TR = json.load(open(OUTD / 'tr.json'))
for ta, en in sorted(TR.items(), key=lambda kv: -len(kv[0])):
    body = body.replace("'" + ta + "'", "'" + en + "'")
left = [m for m in re.findall(r"'([^'\n]*)'", body) if re.search('[\u0B80-\u0BFF]', m)]
assert not left, left
OUTD.mkdir(exist_ok=True)
import shutil
shutil.copytree(D / 'fonts', OUTD / 'fonts', dirs_exist_ok=True); shutil.copy(D / 'host.js', OUTD / 'host.js')
(OUTD / 'build.html').write_text(head + body)
OUT = OUTD / 'out'; OUT.mkdir(exist_ok=True)
page = (OUTD / 'build.html').resolve()
print('DUR', DUR, 'scenes', len(K) - 1)
if os.environ.get('STILLS'):
    ts = [float(x) for x in os.environ['STILLS'].split(',')]
    js = "const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.error('pageerror',e.message));await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:120000});for(const t of %s){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:'%s/st_'+t+'.png'});}await b.close();})();" % (page, json.dumps(ts), OUT.resolve())
    (OUT / 'st.cjs').write_text(js); subprocess.run(['node', str(OUT / 'st.cjs')], check=True); sys.exit(0)

# ---- audio
S = lambda n, t, v=.5: (n, t, v)
SFX = [S('whoosh', t - .15, .38) for t, _ in META['wipes']] + [S('stamp', s - .02, .8) for s in STAMPS]
SFX += [S('pop', T(0, w) - .15, .35) for w in (0, 1, 3)] + [S('error', K['s2'] + .3, .35), S('error', K['s2'] + .95, .35), S('thud', T(0, 7) - .1, .4)]
SFX += [S('thud', K['s3'] + .1, .45), S('click', T(0, 17) + .05, .6), S('ding', T(0, 17) + .3, .5), S('glitch', T(0, 17) + .6, .6), S('static', T(0, 17) + .62, .35)]
SFX += [S('whoosh', T(1, w) - .05, .45) for w in (8, 10, 13)] + [S('notify', T(1, w) + .4, .3) for w in (8, 10, 13)] + [S('error', T(1, 16), .45)]
SFX += [S('impact', T(2, 2) - .05, .6), S('glitch', T(2, 2), .5), S('impact', T(2, 3) - .05, .7), S('glitch', T(2, 3) + .1, .5), S('riser', T(2, 7), .35), S('scan', T(2, 9), .5), S('chirp', T(2, 13), .35)]
SFX += [S('thud', T(3, 2) - .1, .45), S('static', T(3, 8), .4), S('tick', T(3, 15) - .1, .5), S('impact', T(3, 15), .45)] + [S('ding', T(3, 16) + k * .18 + .1, .4) for k in range(3)]
# chapter 1
SFX += [S('pop', T(4, 9) - .2, .4), S('snap', T(4, 26) - .1, .5), S('rip', T(4, 29) - .2, .5)] + [S('pop', T(4, 32) - .1 + k * .12, .3) for k in range(4)]
SFX += [S('hum', T(5, 1), .3), S('ding', T(5, 12), .35), S('scan', T(6, 2), .35), S('type', T(6, 12), .35)] + [S('whoosh', T(6, 20) + k * .35, .25) for k in range(0, 5, 2)]
SFX += [S('click', T(7, 10), .55), S('rumble', T(7, 18), .4), S('glitch', T(7, 27) - .1, .5), S('impact', T(7, 39) - .1, .5)] + [S('tick', K['c1i'] + k * .5, .4) for k in range(int((K['c2card'] - K['c1i']) / .5))]
# chapter 2
SFX += [S('impact', K['c2card'] + .1, .5), S('whoosh', T(9, 7) - .1, .4), S('pop', T(9, 9), .4)] + [S('whoosh', T(10, w) - .1, .35) for w in (13, 14, 18, 19)]
SFX += [S('scan', T(10, 38), .4), S('static', T(11, 9), .3), S('pop', T(11, 18), .35), S('pop', T(11, 20), .35), S('click', T(12, 8), .5), S('ding', T(12, 12), .3), S('glitch', T(12, 15), .45)]
SFX += [S('type', T(13, 10) + k * .45, .4) for k in range(4)] + [S('notify', T(13, 28), .4), S('error', T(13, 32), .4), S('chain', T(13, 43), .5)]
SFX += [S('impact', K['c2j'] + .25, .7), S('error', K['c2j'] + .3, .5), S('pop', T(14, 3) - .2, .4), S('thud', T(14, 22) - .2, .4), S('riser', T(14, 28) - .6, .4), S('impact', T(14, 33) - .1, .8)]
# chapter 3
SFX += [S('impact', K['c3card'] + .1, .5)] + [S('pop', T(15, w), .35) for w in (0, 1, 4)] + [S('ding', T(15, 16), .45), S('error', K['c3c'] + .05, .6), S('impact', K['c3c'] + .1, .6)]
SFX += [S('thud', T(16, 11) - .2, .4), S('thud', T(16, 11) - .05, .4), S('ding', T(16, 13), .35), S('scan', T(16, 26), .5), S('chirp', T(16, 33), .4)]
SFX += [S('hum', T(17, 11), .35), S('whoosh', T(17, 18), .35), S('static', T(17, 27), .35)] + [S('type', T(17, 33) + k * .3, .3) for k in range(6)] + [S('whoosh', T(17, 42) + k * .25, .25) for k in range(0, 5, 2)]
# chapter 4
SFX += [S('impact', K['c4card'] + .1, .5), S('pop', T(18, 18) - .2, .45), S('click', T(18, 28), .6), S('impact', T(18, 40) - .1, .5)]
SFX += [S('notify', T(19, 12) - .2, .4), S('click', T(19, 19), .6), S('error', T(19, 10), .35), S('rip', T(20, 14) - .1, .5), S('glitch', T(20, 18), .4)]
SFX += [S('servo', T(21, 11) - .2, .45), S('keys', T(21, 13), .4), S('pop', T(21, 14) - .3, .35)] + [S('error', T(21, 30) - .1 + k * .12, .3) for k in range(3)] + [S('keys', T(21, 40), .5), S('riser', T(21, 45), .3)]
# chapter 5 + outro
SFX += [S('ding', K['c5card'] + .2, .45)] + [S('ding', T(22, 15) + k * .15, .35) for k in range(3)]
SFX += [S('error', T(23, 7) - .1, .4), S('thud', T(23, 16) - .3, .4), S('click', T(23, 20), .5), S('ding', T(23, 21), .45), S('ding', T(23, 38), .45)]
SFX += [S('snap', T(24, 16), .55), S('chain', T(24, 9), .35), S('error', T(24, 28), .35), S('hum', T(24, 30), .3)]
SFX += [S('lock', T(25, 16), .55), S('click', T(25, 24), .55), S('switch', T(25, 33), .55), S('ding', T(25, 35), .45)]
SFX += [S('ding', T(26, 3), .4), S('click', T(26, 12), .6), S('ding', T(26, 12) + .1, .45), S('riser', K['o2'], .3)]
SR = 48000
def load(p):
    rr = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(rr, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + tl['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + tl['music'])[:n] * .12; mix[:len(mu)] += mu
for name, t, v in SFX:
    if t >= DUR: continue
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(max(0, t) * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
mix = np.tanh(mix * 1.1) / 1.1
with wave.open(str(OUT / 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
# ---- picture: 3 parallel workers, then concat
N = round(DUR * 30); P = 3; per = -(-N // P)
js = f'''const {{ chromium }} = require('playwright'); const {{ spawn }} = require('child_process');
const [a, b, out] = [parseInt(process.argv[2]), parseInt(process.argv[3]), process.argv[4]];
(async () => {{ const br = await chromium.launch({{ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] }});
 const p = await br.newPage({{ viewport: {{ width: 1920, height: 1080 }} }}); p.on('pageerror', e => console.error('pageerror', e.message));
 await p.goto('file://{page}'); await p.waitForFunction(() => window.READY === true, null, {{ timeout: 120000 }});
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p', out]);
 for (let f = a; f < b; f++) {{ await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 300 === 0) console.log('frame', f); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close(); }})();'''
(OUT / 'render.cjs').write_text(js)
procs = [subprocess.Popen(['node', str(OUT / 'render.cjs'), str(k * per), str(min(N, (k + 1) * per)), str((OUT / f'part{k}.mp4').resolve())]) for k in range(P)]
assert all(p.wait() == 0 for p in procs)
(OUT / 'parts.txt').write_text(''.join(f"file '{(OUT / f'part{k}.mp4').resolve()}'\n" for k in range(P)))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(OUT / 'parts.txt'), '-c', 'copy', str(OUT / 'video.mp4')], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(OUT / 'usb01en_long.mp4')], check=True)
print('done')
