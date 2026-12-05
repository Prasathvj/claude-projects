"""usb01 hook sample (Tamil, 16:9 Halftone Dossier in the owner's palette). Engine helpers = hf/knight01-dossier/index.html
(lines up to tower()), resized to 1920x1080; scenes/captions/Max/HUD = hf/usb01-sample/scenes.js.
Usage: python3 tools/build_usb01_sample.py   (STILLS=t1,t2 for stills only)"""
import json, os, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

D = Path('hf/usb01-sample')
tl = json.load(open('src/episodes/usb01-sample.timeline.json'))
B = tl['beats']
WT = [[round(b['start'] + w['s'], 3) for w in b['words']] for b in B]
T = lambda b, i: WT[b][i]
DUR = round(B[-1]['start'] + B[-1]['vo'] + 1.4, 2)
K = {'s2': round(T(0, 5) - .1, 3), 's3': round(T(0, 11) - .1, 3), 's4': B[1]['start'], 's5': round(T(1, 7) - .15, 3), 's6': B[2]['start'],
     's7': round(T(2, 4) - .15, 3), 's8': B[3]['start'], 's9': round(T(3, 9) - .15, 3), 'end': DUR}
# captions: Tamil, max 2 words per chunk
chunks = []
for b in B:
    ws = [{'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)} for w in b['words']]
    cur = []
    for w in ws:
        cur.append(w)
        if re.search(r'[.,:;?!]$', w['w']) or len(cur) >= 2 or sum(len(x['w']) + 1 for x in cur) >= 16:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .05 if k + 1 < len(chunks) else DUR
    if k + 1 < len(chunks) and t1 - ch[-1]['e'] > 1.2: t1 = ch[-1]['e'] + 1.2
    CH.append({'t0': round(ch[0]['s'] - .05, 3), 't1': round(t1, 3), 'w': ch})
STAMPS = [T(1, 6) + .1, T(1, 19) + .1, T(2, 15) + .05]
SH = [[s, 14, .3] for s in STAMPS] + [[T(2, 2), 20, .3], [T(2, 3), 24, .35], [T(0, 17) + .6, 16, .3]]
FL = [[T(2, 3), .45], [T(0, 17) + .6, .35]]

src = Path('hf/knight01-dossier/index.html').read_text().split('\n')
head = '\n'.join(src[:112]) + '\n'
for a, b in [('width:1080px;height:1920px', 'width:1920px;height:1080px'), ('viewBox="0 0 1080 1920"', 'viewBox="0 0 1920 1080"'),
             ('width="1080" height="1920"', 'width="1920" height="1080"'), ('background:#F4EDE3', 'background:#FFF8F0'),
             ('const W = 1080, H = 1920, FPS = 30, DUR = 16.3;', f'const W = 1920, H = 1080, FPS = 30, DUR = {DUR};')]:
    assert a in head, a; head = head.replace(a, b)
head = re.sub(r"const C = \{.*?\};", "const C = { paper:'#FFF8F0', ink:'#1F1A17', slate:'#0F172A', slate2:'#1E293B', orange:'#FF6B00', yellow:'#FBBF24', red:'#EF4444', teal:'#FF6B00', cream:'#FFF8F0', green:'#10B981', peach:'#FDBA74', blue:'#3B82F6' };", head, 1)
head = head.replace('<stop offset="0" stop-color="#F87736"/>', '<stop offset="0" stop-color="#FF6B00"/>')
TAF = ("@font-face{font-family:'Slab';src:url(fonts/catamaran-tamil-900-normal.woff2);unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n"
       "@font-face{font-family:'Bagel';src:url(fonts/baloo-thambi-2-tamil-800-normal.woff2);unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n"
       "@font-face{font-family:'JBM';src:url(fonts/mukta-malar-tamil-800-normal.woff2);font-weight:800;unicode-range:U+0B80-0BFF;font-display:block}\n"
       "@font-face{font-family:'Mont';src:url(fonts/mukta-malar-tamil-800-normal.woff2);font-weight:900;unicode-range:U+0B80-0BFF,U+20B9;font-display:block}\n")
head = head.replace("@font-face{font-family:'Slab'", TAF + "@font-face{font-family:'Slab'", 1)
head = head.replace('const arr = [...str];', "const arr = [...new Intl.Segmenter('ta', { granularity: 'grapheme' }).segment(str)].map(s => s.segment);")
body = (D / 'scenes.js').read_text()
for k, v in {'__WT__': WT, '__CUTS__': K, '__CHUNKS__': CH, '__SHAKES__': SH, '__FLASHES__': FL}.items():
    body = body.replace(k, json.dumps(v, ensure_ascii=False))
(D / 'build.html').write_text(head + body)
OUT = D / 'out'; OUT.mkdir(exist_ok=True)
print('DUR', DUR, K)
page = (D / 'build.html').resolve()
if os.environ.get('STILLS'):
    ts = [float(x) for x in os.environ['STILLS'].split(',')]
    js = "const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.error('pageerror',e.message));await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:60000});for(const t of %s){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:'%s/st_'+t+'.png'});}await b.close();})();" % (page, json.dumps(ts), OUT.resolve())
    (OUT / 'st.cjs').write_text(js); subprocess.run(['node', str(OUT / 'st.cjs')], check=True); sys.exit(0)

S = lambda n, t, v=.5: (n, t, v)
CUTS = [K[k] for k in ('s2', 's3', 's4', 's5', 's6', 's7', 's8', 's9')]
SFX = [S('whoosh', c - .15, .4) for c in CUTS] + [S('stamp', s - .02, .8) for s in STAMPS]
SFX += [S('pop', T(0, w) - .15, .35) for w in (0, 1, 3)] + [S('error', K['s2'] + .3, .35), S('error', K['s2'] + .95, .35), S('thud', T(0, 7) - .1, .4)]
SFX += [S('thud', K['s3'] + .1, .45), S('click', T(0, 17) + .05, .6), S('ding', T(0, 17) + .3, .5), S('glitch', T(0, 17) + .6, .6), S('static', T(0, 17) + .62, .35)]
SFX += [S('thud', K['s4'] + .1, .4), S('hum', K['s4'] + .3, .25)]
SFX += [S('whoosh', T(1, w) - .05, .45) for w in (8, 10, 13)] + [S('notify', T(1, w) + .4, .3) for w in (8, 10, 13)] + [S('error', T(1, 16), .45)]
SFX += [S('impact', T(2, 2) - .05, .6), S('glitch', T(2, 2), .5), S('impact', T(2, 3) - .05, .7), S('glitch', T(2, 3) + .1, .5)]
SFX += [S('riser', T(2, 7), .35), S('scan', T(2, 9), .5), S('chirp', T(2, 13), .35)]
SFX += [S('thud', T(3, 2) - .1, .45), S('thud', T(3, 6) - .15, .45), S('static', T(3, 8), .4), S('pop', T(3, 8) + .2, .4)]
SFX += [S('tick', T(3, 15) - .1, .5), S('impact', T(3, 15), .45)] + [S('ding', T(3, 16) + k * .18 + .1, .4) for k in range(3)] + [S('whoosh', T(3, 19) - .1, .5), S('thud', T(3, 19) + .3, .5)]
SR = 48000
def load(p):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + tl['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + tl['music'])[:n] * .14; mix[:len(mu)] += mu
for name, t, v in SFX:
    if t >= DUR: continue
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(max(0, t) * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
mix = np.tanh(mix * 1.1) / 1.1
with wave.open(str(OUT / 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
js = f'''const {{ chromium }} = require('playwright'); const {{ spawn }} = require('child_process');
(async () => {{ const b = await chromium.launch({{ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] }});
 const p = await b.newPage({{ viewport: {{ width: 1920, height: 1080 }} }}); p.on('pageerror', e => console.error('pageerror', e.message));
 await p.goto('file://{page}'); await p.waitForFunction(() => window.READY === true, null, {{ timeout: 60000 }});
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','{(OUT / 'video.mp4').resolve()}']);
 const N = Math.round({DUR} * 30);
 for (let f = 0; f < N; f++) {{ await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 150 === 0) console.log('frame', f, '/', N); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); }})();'''
(OUT / 'render.cjs').write_text(js)
subprocess.run(['node', str(OUT / 'render.cjs')], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(OUT / 'usb01_hook_sample.mp4')], check=True)
print('done')
