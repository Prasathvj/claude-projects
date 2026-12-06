"""usb01 English Shorts (vertical 1080x1920, Halftone Dossier, owner palette, Eric v4).
Usage: python3 tools/build_usb01en_short.py s1|s2   (STILLS=t1,t2 for stills only)"""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np
S_ID = sys.argv[1]
D = Path('hf/usb01en-shorts'); OUT = D / f'out_{S_ID}'; OUT.mkdir(parents=True, exist_ok=True)
shutil.copytree('hf/usb01-long/fonts', D / 'fonts', dirs_exist_ok=True); shutil.copy('hf/usb01-long/host.js', D / 'host.js')
tl = json.load(open(f'src/episodes/usb01en-{S_ID}.timeline.json'))
B = tl['beats']; BS = [b['start'] for b in B]
WT = [[round(b['start'] + w['s'], 3) for w in b['words']] for b in B]
T = lambda b, i: WT[b][i]
DUR = round(B[-1]['start'] + B[-1]['vo'] + 1.4, 2)
K = dict(zip('bcdefgh', BS[1:])); K['end'] = DUR
if S_ID == 's1':
    K = {'b': BS[1], 'c': round(T(1, 4) - .1, 3), 'd': BS[2], 'e': BS[3], 'f': BS[4], 'g': BS[5], 'h': BS[6], 'end': DUR}
if S_ID == 's1':
    MAXP = [[.15, BS[1] - .05, {'brows': 'high', 'eyes': 'wide', 'mouth': 'shock', 'arms': 'hands-up', 'extra': ['bang']}],
            [BS[5] + .1, BS[6], {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'thumbs', 'extra': ['spark']}],
            [BS[6], DUR + 1, {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'point'}]]
    DARK = [[0, round(T(1, 4) - .1, 3)], [BS[2], BS[4]]]
    CHIPS = [[0, BS[6], 'JUICE JACKING', '']]
    STAMPS = [T(0, 8) + .1, T(3, 10) + .05]
else:
    MAXP = [[.15, BS[1] - .05, {'brows': 'focused', 'eyes': 'squint', 'mouth': 'flat', 'arms': 'chin'}],
            [BS[5] + .1, BS[6], {'brows': 'worried', 'eyes': 'wide', 'mouth': 'shock', 'arms': 'hands-up', 'extra': ['sweat']}],
            [BS[6], DUR + 1, {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'point'}]]
    DARK = [[BS[1], BS[5]]]
    CHIPS = [[0, BS[6], 'HACKING CABLE', '']]
    STAMPS = [T(0, 8) + .05]
cols = ['#FF6B00', '#3B82F6', '#0F172A', '#EF4444', '#1F1A17', '#10B981', '#FBBF24']
META = {'dark': DARK, 'cards': [], 'chips': CHIPS, 'max': MAXP, 'wipes': [[t, cols[k % 7]] for k, t in enumerate(sorted(v for n, v in K.items() if n != 'end'))]}
chunks = []
for b in B:
    ws = [{'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)} for w in b['words']]
    cur = []
    for w in ws:
        cur.append(w)
        if re.search(r'[.,:;?!]$', w['w']) or len(cur) >= 3 or sum(len(x['w']) + 1 for x in cur) >= 17:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .05 if k + 1 < len(chunks) else DUR
    if k + 1 < len(chunks) and t1 - ch[-1]['e'] > 1.2: t1 = ch[-1]['e'] + 1.2
    CH.append({'t0': round(ch[0]['s'] - .05, 3), 't1': round(t1, 3), 'w': ch})
SH = [[s, 16, .3] for s in STAMPS]; FL = [[BS[1], .3]]
src = Path('hf/knight01-dossier/index.html').read_text().split('\n')
head = '\n'.join(src[:112]) + '\n'
head = head.replace('const W = 1080, H = 1920, FPS = 30, DUR = 16.3;', f'const W = 1080, H = 1920, FPS = 30, DUR = {DUR};').replace('background:#F4EDE3', 'background:#FFF8F0')
head = re.sub(r"const C = \{.*?\};", "const C = { paper:'#FFF8F0', ink:'#1F1A17', slate:'#0F172A', slate2:'#1E293B', orange:'#FF6B00', yellow:'#FBBF24', red:'#EF4444', teal:'#FF6B00', cream:'#FFF8F0', green:'#10B981', peach:'#FDBA74', blue:'#3B82F6' };", head, count=1)
head = head.replace('<stop offset="0" stop-color="#F87736"/>', '<stop offset="0" stop-color="#FF6B00"/>')
sample = Path('hf/usb01-sample/scenes.js').read_text()
pre = sample[:sample.index('function buildAll() {')]
body = ''.join([pre, Path('hf/usb01-long/meta_head.js').read_text(), 'function buildAll() {\n', (D / 'helpers.js').read_text(), Path('hf/usb01-long/helpers2.js').read_text(), (D / f'{S_ID}.js').read_text(), (D / 'engine_v.js').read_text()])
for k, v in {'__WT__': WT, '__CUTS__': K, '__CHUNKS__': CH, '__SHAKES__': SH, '__FLASHES__': FL, '__META__': META}.items():
    body = body.replace(k, json.dumps(v, ensure_ascii=False))
(D / f'build_{S_ID}.html').write_text(head + body)
page = (D / f'build_{S_ID}.html').resolve()
print('DUR', DUR)
if os.environ.get('STILLS'):
    ts = [float(x) for x in os.environ['STILLS'].split(',')]
    js = "const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('pageerror',e.message));await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:120000});for(const t of %s){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:'%s/st_'+t+'.png'});}await b.close();})();" % (page, json.dumps(ts), OUT.resolve())
    (OUT / 'st.cjs').write_text(js); subprocess.run(['node', str(OUT / 'st.cjs')], check=True); sys.exit(0)
S = lambda n, t, v=.5: (n, t, v)
SFX = [S('whoosh', t - .15, .4) for t in BS[1:]] + [S('stamp', s - .02, .8) for s in STAMPS]
for b in range(len(B) - 1):
    SFX += [S('pop', T(b, 0) + .05, .3)]
if S_ID == 's1':
    SFX += [S('error', T(0, 6), .45), S('impact', T(1, 2) - .05, .6), S('glitch', T(1, 3), .5), S('hum', T(1, 5), .3), S('scan', T(2, 5), .45)]
    SFX += [S('whoosh', T(3, w) - .05, .35) for w in (4, 5, 7)] + [S('chirp', T(4, 10), .4)] + [S('ding', T(5, 4) + k * .15, .35) for k in range(3)]
else:
    SFX += [S('scan', T(2, 1), .45), S('chirp', T(2, 6), .4), S('keys', T(3, 11), .5), S('static', T(4, 7), .35), S('error', T(5, 2), .5)]
SFX += [S('pop', T(len(B) - 1, 0), .4), S('click', T(len(B) - 1, 6), .6), S('ding', T(len(B) - 1, 6) + .1, .4)]
SR = 48000
def load(p):
    rr = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(rr, dtype=np.float32).reshape(-1, 2).copy()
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
(async () => {{ const br = await chromium.launch({{ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] }});
 const p = await br.newPage({{ viewport: {{ width: 1080, height: 1920 }} }}); p.on('pageerror', e => console.error('pageerror', e.message));
 await p.goto('file://{page}'); await p.waitForFunction(() => window.READY === true, null, {{ timeout: 120000 }});
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','{(OUT / 'video.mp4').resolve()}']);
 const N = Math.round({DUR} * 30);
 for (let f = 0; f < N; f++) {{ await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 300 === 0) console.log('frame', f, '/', N); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close(); }})();'''
(OUT / 'render.cjs').write_text(js)
subprocess.run(['node', str(OUT / 'render.cjs')], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(OUT / f'usb01en_{S_ID}.mp4')], check=True)
print('done')
