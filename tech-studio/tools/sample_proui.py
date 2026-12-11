"""Look sample for the owner (11 Dec): PRO UI style (real-looking phone + chat app, tapping cursor, streaming answer)
on the clean studio dark background, topic "AI on your phone with no internet". About 12 s, captions + SFX, no voice
(Gemini quota was out). Usage: python3 tools/sample_proui.py  -> release/style_samples/PRO_UI_ai_offline.mp4"""
import json, subprocess, wave, shutil
from pathlib import Path
import numpy as np

D = Path('hf/sample-proui'); OUT = D / 'out'; OUT.mkdir(parents=True, exist_ok=True); (D / 'fonts').mkdir(exist_ok=True)
for f in ['poppins-latin-900-normal.woff2', 'montserrat-latin-900-normal.woff2']:
    shutil.copy(f'hf/thumbs/fonts/{f}', D / 'fonts' / f)
ICONS = json.load(open('hf/lib/node_modules/@iconify-json/ph/icons.json'))['icons']
IC = {k: ICONS[k]['body'] for k in ['airplane-tilt-fill', 'wifi-slash-bold', 'cell-signal-slash-bold', 'paper-plane-right-fill', 'cloud-x-fill',
                                     'cpu-fill', 'lock-simple-fill', 'check-bold', 'sparkle-fill', 'cursor-fill']}
DUR = 12.5
# sample captions (what the narration would say), word times in seconds
CAP = [["Your", 0.3], ["phone", 0.55], ["has", 0.85], ["no", 1.0], ["internet.", 1.2], ["Ask", 2.4], ["the", 2.6], ["AI", 2.75], ["anyway.", 3.0],
       ["It", 5.2], ["still", 5.4], ["answers,", 5.7], ["because", 7.0], ["the", 7.3], ["AI", 7.45], ["lives", 7.7], ["on", 7.95], ["a", 8.05], ["chip", 8.15],
       ["inside.", 8.45], ["Nothing", 9.6], ["leaves", 9.95], ["your", 10.25], ["phone.", 10.45]]

HTML = r"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Pop';src:url('fonts/poppins-latin-900-normal.woff2');font-weight:900}
@font-face{font-family:'Mont';src:url('fonts/montserrat-latin-900-normal.woff2');font-weight:900}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#07080a;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 75% 55% at 50% 46%,#2a2f38 0%,#171a20 52%,#07080a 100%)}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse 85% 70% at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.62) 100%)}
#head{position:absolute;left:0;right:0;top:200px;text-align:center;font:900 84px 'Mont';color:#fff;text-shadow:0 0 14px rgba(0,0,0,.95)}
#head b{color:#FBBF24}
#cap{position:absolute;left:40px;right:40px;top:1560px;text-align:center;font:900 92px 'Pop';color:#fff;text-shadow:0 6px 18px rgba(0,0,0,.75)}
#cap span{display:inline-block;padding:0 14px;border-radius:16px;margin:0 2px}#cap span.on{background:#F87736}
#tag{position:absolute;left:56px;top:1790px;font:900 24px 'Pop';letter-spacing:3px;color:rgba(196,202,210,.45)}
#badge{position:absolute;right:56px;top:1790px;font:900 24px 'Pop';letter-spacing:3px;color:#FBBF24}
svg{position:absolute;left:0;top:0}
</style></head><body><div id="bg"></div><svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg><div id="vig"></div>
<div id="head"></div><div id="cap"></div><div id="tag">ILLUSTRATION</div><div id="badge">STYLE SAMPLE: PRO UI</div>
<script>
const IC=__IC__, CAP=__CAP__;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,u)=>a+(b-a)*u, eo=u=>1-Math.pow(1-cl(u),3);
const back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)}, P=(t,t0,d=.3)=>cl((t-t0)/d);
const icon=(n,x,y,sz,fill,extra='')=>`<g transform="translate(${x-sz/2},${y-sz/2}) scale(${sz/256})" fill="${fill}" ${extra}>${IC[n].replace(/currentColor/g,fill)}</g>`;
const T=(x,y,s,sz,fill,w=700,a='start',op=1)=>`<text x="${x}" y="${y}" font-size="${sz}" font-weight="${w}" fill="${fill}" text-anchor="${a}" opacity="${op}" font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">${s}</text>`;
const Q='Summarise my meeting notes';
const ANS=['• Launch moved to Friday','• Budget approved','• Ravi sends the deck'];
window.render=function(t){let o=`<defs><filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="30" stdDeviation="30" flood-color="#000" flood-opacity=".6"/></filter>
 <filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
 <linearGradient id="chip" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1F2937"/><stop offset="1" stop-color="#0B0F14"/></linearGradient></defs>`;
  // phone moves up a bit for the chip reveal
  const up=eo(P(t,6.6,.8)), ph=back(P(t,0,.5)), tilt=lerp(-8,0,eo(P(t,0,.7)));
  const px=540, py=lerp(900,800,up), sc=ph*lerp(1,.8,up);
  o+=`<g transform="translate(${px},${py}) rotate(${tilt}) scale(${sc})" filter="url(#sh)"><rect x="-280" y="-560" width="560" height="1120" rx="70" fill="#0B0C0E" stroke="#3A3F48" stroke-width="6"/>
   <rect x="-258" y="-538" width="516" height="1076" rx="54" fill="#F6F7F9"/><rect x="-60" y="-525" width="120" height="30" rx="15" fill="#0B0C0E"/>`;
  // status bar: airplane on, wifi + cell off
  o+=T(-220,-470,'9:41',30,'#111',800)+icon('airplane-tilt-fill',120,-480,34,'#F87736')+icon('wifi-slash-bold',165,-480,32,'#9CA3AF')+icon('cell-signal-slash-bold',210,-480,32,'#9CA3AF');
  // app header
  o+=`<rect x="-258" y="-440" width="516" height="90" fill="#FFFFFF"/>`+icon('sparkle-fill',-200,-395,44,'#7C3AED')+T(-165,-383,'Assistant',34,'#111',800);
  o+=`<rect x="60" y="-418" width="170" height="46" rx="23" fill="#ECFDF5"/>`+T(145,-386,'ON-DEVICE',22,'#047857',800,'middle');
  // toast: no internet
  const ns=P(t,.9,.3)*(1-P(t,3.4,.3)); o+=`<g opacity="${ns}" transform="translate(0,${lerp(-300,-280,ns)})"><rect x="-200" y="-36" width="400" height="72" rx="36" fill="#111827"/>${icon('wifi-slash-bold',-150,0,34,'#F87171')}${T(20,12,'No internet',30,'#fff',700,'middle')}</g>`;
  // user message typing in the input, then bubble
  const typed=Q.slice(0,Math.round(Q.length*cl((t-2.4)/1.5))); const sent=t>4.2;
  o+=`<rect x="-238" y="430" width="476" height="80" rx="40" fill="#FFFFFF" stroke="#E5E7EB" stroke-width="3"/>`+T(-205,482,sent?'Message':typed+(t>2.3&&!sent&&Math.floor(t*3)%2?'|':''),28,sent?'#9CA3AF':'#111',500);
  o+=`<circle cx="190" cy="470" r="30" fill="${sent?'#7C3AED':'#C4B5FD'}"/>`+icon('paper-plane-right-fill',190,470,30,'#fff');
  if(sent){const b=back(P(t,4.2,.35));o+=`<g transform="translate(220,-230) scale(${b})"><rect x="-420" y="-40" width="420" height="80" rx="30" fill="#7C3AED"/>${T(-210,10,Q,25,'#fff',600,'middle')}</g>`}
  // streaming answer
  if(t>5.0){const n=cl((t-5.0)/2.0); o+=`<g transform="translate(-230,-120)"><rect x="0" y="-50" width="440" height="${70+3*80*eo(P(t,5,.4))}" rx="26" fill="#FFFFFF" stroke="#E5E7EB" stroke-width="3"/>`;
    ANS.forEach((a,i)=>{const s=a.slice(0,Math.round(a.length*cl(n*3-i)));o+=T(28,10+i*70,s,27,'#111',600)}); o+='</g>';
    if(n<1)o+=icon('sparkle-fill',-180,-185,30,'#7C3AED',`opacity="${.5+.5*Math.sin(t*12)}"`)}
  o+='</g>';
  // cursor taps send
  const cu=eo(P(t,3.6,.5)); if(t>3.3&&t<4.9)o+=`<g transform="translate(${lerp(900,px+200,cu)},${lerp(1500,py+500,cu)}) scale(${t>4.1&&t<4.3?.85:1})">${icon('cursor-fill',30,40,110,'#fff')}</g>`;
  // chip reveal below the phone with signal climbing into it
  const ch=P(t,7.0,.5);
  if(ch>0){o+=`<g transform="translate(540,1420) scale(${back(ch)})"><rect x="-150" y="-80" width="300" height="160" rx="22" fill="url(#chip)" stroke="#FBBF24" stroke-width="5"/>
    ${[...Array(7)].map((_,i)=>`<rect x="${-130+i*40}" y="-100" width="14" height="22" fill="#FBBF24"/><rect x="${-130+i*40}" y="78" width="14" height="22" fill="#FBBF24"/>`).join('')}
    ${icon('cpu-fill',-80,0,80,'#FBBF24')}${T(40,-6,'AI CHIP',36,'#fff',900,'middle')}${T(40,36,'(NPU)',26,'#9AA3AF',800,'middle')}</g>`;
    for(let k=0;k<4;k++){const u=((t*1.4)+k/4)%1;o+=`<circle cx="540" cy="${lerp(1330,py+450,u)}" r="10" fill="#FBBF24" opacity="${ch*(1-u)}"/>`}}
  // cloud crossed vs on-device check
  const pr=P(t,9.4,.4);
  if(pr>0){o+=`<g opacity="${pr}" transform="translate(180,${lerp(700,640,pr)})">${icon('cloud-x-fill',0,0,130,'#F87171')}${T(0,100,'NO CLOUD',28,'#F87171',900,'middle')}</g>
    <g opacity="${pr}" transform="translate(900,${lerp(700,640,pr)})">${icon('lock-simple-fill',0,0,120,'#34D399')}${T(0,100,'STAYS ON PHONE',26,'#34D399',900,'middle')}</g>`}
  document.getElementById('sv').innerHTML=o;
  const hd=document.getElementById('head'); const hs=[[0,'NO ','INTERNET'],[4.2,'ASK THE ','AI'],[7.0,'AI ON A ','CHIP'],[9.4,'PRIVATE ','BY DESIGN']];
  let h=hs[0];hs.forEach(x=>{if(t>=x[0])h=x});hd.innerHTML=h[1]+'<b>'+h[2]+'</b>';hd.style.opacity=P(t,h[0],.25);
  // captions: 3-word chunks
  const chunks=[];let cur=[];CAP.forEach(w=>{cur.push(w);if(/[.,]$/.test(w[0])||cur.length>=3){chunks.push(cur);cur=[]}});if(cur.length)chunks.push(cur);
  let ci=-1;chunks.forEach((c,i)=>{if(t>=c[0][1]-.05)ci=i});const c=chunks[ci];
  document.getElementById('cap').innerHTML=!c||t>c[c.length-1][1]+1.2?'':c.map((w,i)=>`<span class="${(t>=w[1]&&(i==c.length-1||t<c[i+1][1]))?'on':''}">${w[0]}</span>`).join(' ')};
document.fonts.ready.then(()=>{window.READY=true});
</script></body></html>"""
(D / 'index.html').write_text(HTML.replace('__IC__', json.dumps(IC)).replace('__CAP__', json.dumps(CAP)))
page = (D / 'index.html').resolve()
js = f"""const {{ chromium }} = require('playwright'); const {{ spawn }} = require('child_process');
(async()=>{{const b=await chromium.launch({{args:['--font-render-hinting=none','--force-color-profile=srgb']}});const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
p.on('pageerror',e=>{{console.error(e.message);process.exit(1)}});await p.goto('file://{page}');await p.waitForFunction(()=>window.READY===true);
for(const t of [1.5,3.8,6.2,8.4,10.6]){{await p.evaluate(t=>window.render(t),t);await p.screenshot({{path:'{OUT.resolve()}/st_'+t+'.png'}});}}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','{(OUT / 'video.mp4').resolve()}']);
for(let f=0;f<Math.round({DUR}*30);f++){{await p.evaluate(t=>window.render(t),f/30);const png=await p.screenshot({{type:'png'}});if(!ff.stdin.write(png))await new Promise(r=>ff.stdin.once('drain',r));}}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();}})();"""
(OUT / 'render.cjs').write_text(js); subprocess.run(['node', str(OUT / 'render.cjs')], check=True)
SR = 48000
def load(p):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
mu = load('public/fuel01/fuel01-short-music.wav')[:n] * .14; mix[:len(mu)] += mu
for name, t, v in [('whoosh', 0, .4), ('error', .9, .4), ('keys', 2.4, .5), ('click', 4.15, .6), ('pop', 4.2, .4), ('chirp', 5.0, .35),
                   ('type', 5.2, .3), ('whoosh', 6.9, .35), ('pop', 7.0, .45), ('hum', 7.2, .3), ('lock', 9.4, .5), ('ding', 9.6, .4)]:
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(t * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
fade = int(.6 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
with wave.open(str(OUT / 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(np.tanh(mix), -1, 1) * 32767).astype('<i2').tobytes())
dst = Path('release/style_samples/PRO_UI_ai_offline.mp4')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(dst)], check=True)
print('done', dst)
