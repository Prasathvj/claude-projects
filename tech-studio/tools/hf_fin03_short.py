"""fin03 Short: "Why ATMs never give you 2 stuck notes" (vertical 1080x1920, PROVEN-REMAKE look as plug01/tag01:
clean studio dark = THEME=charcoal GRID=plain + radial spotlight #2a2f38 -> #07080a + vignette, no grid, no Max).
FINANCE SHORTS rule (owner 2026-12-10): spoken like + subscribe line at the end + animated like/subscribe outro.

Mechanism only (owner brief): cassettes, pick rollers, thickness sensor, reject bin, cash slot. Every part is a
generic, code-drawn ILLUSTRATION; nothing about ATM security internals.

Scenes (one per narration line, timed to the aligned words):
  s1 cut-away ATM, two stuck notes ride up the belt, red ?      s5 double note: gauge jumps to 2 NOTES (red)
  s2 three locked cassettes slide out, one note value each       s6 diverter -> REJECT bin, machine picks again
  s3 pick roller peels notes off the stack, numbered 1, 2, 3     s7 screen 'checking', cash slot opens, CHECKED stamp
  s4 single note under the sensor rollers, gauge reads 1 NOTE    s8 like + subscribe outro (cursor clicks both)

Reusable for the Tamil version: everything language- or market-specific lives in CONFIGS[<id>]:
  vals   note values on the cassettes / notes (EN: generic 10/20/50; TA: Indian 100/200/500)
  texts  headings / chips / labels, fonts (capFont, headFont, coverFont), cover text, channel name
  cues   name -> [beat, word index, offset s]  (word index into the aligned timeline words)
Usage:
  THEME=charcoal GRID=plain python3 tools/hf_fin03_short.py fin03            # render MP4 -> out/fin03_short.mp4
  STILLS=1.5,5.6 python3 tools/hf_fin03_short.py fin03                      # stills only (hf/fin03-short/out/st_*.png)
  COVER=1 python3 tools/hf_fin03_short.py fin03                             # cover image only
Pipeline before this: audio.py -> align.py -> check_vo.py (PASS); Tamil: tamil_audio.py -> align_ta.py -> check_vo_ta.py."""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np

EP = sys.argv[1] if len(sys.argv) > 1 else 'fin03'
os.environ.setdefault('THEME', 'charcoal'); os.environ.setdefault('GRID', 'plain')
assert os.environ['THEME'] == 'charcoal' and os.environ['GRID'] == 'plain', 'owner-approved look: THEME=charcoal GRID=plain'

CUES_EN = {
    'atm': [0, 4, 0], 'never': [0, 6, 0], 'two': [0, 9, 0],
    'locked': [1, 2, 0], 'cass': [1, 3, 0], 'each': [1, 4, 0], 'kind': [1, 7, 0],
    'rollers': [2, 0, 0], 'pull': [2, 1, 0], 'one': [2, 6, 0],
    'passes': [3, 3, 0], 'sensor': [3, 5, 0], 'measures': [3, 7, 0], 'thickness': [3, 9, 0],
    'thick': [4, 1, 0], 'two2': [4, 4, 0], 'stuck2': [4, 6, 0],
    'reject': [5, 5, 0], 'bin': [5, 6, 0], 'picks': [5, 10, 0],
    'pause': [6, 3, 0], 'comes': [6, 7, 0], 'checking': [6, 12, 0], 'work': [6, 15, 0],
    'like': [7, 0, 0], 'sub': [7, 2, 0], 'chan': [7, 4, 0],
}
CONFIGS = {
    'fin03': dict(
        timeline='fin03-short', vals=['10', '20', '50'], cues=CUES_EN,
        capFont="'Pop'", headFont="'Mont'", coverFont='Mont', cover='TOO THICK',
        texts=dict(h1=['2 STUCK ', 'NOTES?'], h2=['LOCKED ', 'CASSETTES'], h3=['ONE ', 'AT A TIME'], h4=['THICKNESS ', 'SENSOR'],
                   h5=['TOO ', 'THICK!'], h6=['REJECT ', 'BIN'], h7=['THE PAUSE = ', 'A CHECK'],
                   atm='ATM', wait='PLEASE WAIT', checkingScr='CHECKING...', take='TAKE YOUR CASH', oneValue='ONE VALUE EACH',
                   roller='PICK ROLLER', sensor='SENSOR', n0='0', n1='1 NOTE', n2='2 NOTES', stuck='STUCK', reject='REJECT',
                   again='PICK AGAIN', checked='CHECKED', like='LIKE', chan='TechDecoded with Max',
                   subscribe='SUBSCRIBE', subscribed='SUBSCRIBED', illus='ILLUSTRATION')),
    # Tamil (fin03ta; script approved by the owner 2026-12-10, text in episodes/SCRIPTS_fin.md). Indian 100/200/500 notes.
    # CUES ARE PROVISIONAL: word indexes taken from the approved script split on spaces. After tamil_audio.py + align_ta.py,
    # check them against src/episodes/fin03ta-short.timeline.json (align_ta may split/merge words) and fix before rendering.
    'fin03ta': dict(
        timeline='fin03ta-short', vals=['100', '200', '500'],
        cues={'atm': [0, 0, 0], 'never': [0, 6, 0], 'two': [0, 3, 0],
              'locked': [1, 1, 0], 'cass': [1, 2, 0], 'each': [1, 4, 0], 'kind': [1, 6, 0],
              'rollers': [2, 0, 0], 'pull': [2, 2, 0], 'one': [2, 4, 0],
              'passes': [3, 2, 0], 'sensor': [3, 4, 0], 'measures': [3, 9, 0], 'thickness': [3, 10, 0],
              'thick': [4, 1, 0], 'two2': [4, 3, 0], 'stuck2': [4, 5, 0],
              'reject': [5, 3, 0], 'bin': [5, 4, 0], 'picks': [5, 7, 0],
              'pause': [6, 7, 0], 'comes': [6, 8, 0], 'checking': [6, 11, 0], 'work': [6, 12, 0],
              'like': [7, 1, 0], 'sub': [7, 9, 0], 'chan': [7, 7, 0]},
        capFont="'Cat'", headFont="'Cat'", coverFont='Cat', capWords=2, capChars=99, capSize=80, cover='ரொம்ப தடிமன்',
        texts=dict(h1=['ஒட்டின ', '2 note?'], h2=['பூட்டின ', 'cassette'], h3=['ஒவ்வொண்ணா ', 'இழுக்கும்'], h4=['தடிமன் ', 'sensor'],
                   h5=['ரொம்ப ', 'தடிமன்!'], h6=['REJECT ', 'BIN'], h7=['அந்த pause = ', 'ஒரு check'],
                   atm='ATM', wait='PLEASE WAIT', checkingScr='CHECKING...', take='TAKE YOUR CASH', oneValue='ஒரே மாதிரி note',
                   roller='ROLLER', sensor='SENSOR', n0='0', n1='1 NOTE', n2='2 NOTES', stuck='ஒட்டிக்கிச்சு', reject='REJECT',
                   again='மறுபடியும்', checked='CHECKED', like='LIKE', chan='TechDecoded தமிழ்',
                   subscribe='SUBSCRIBE', subscribed='SUBSCRIBED', illus='ILLUSTRATION')),
}
C = CONFIGS[EP]
assert C['cues'], f'{EP}: cues not filled in yet (see CONFIGS)'
D = Path(f'hf/{EP}-short'); OUT = D / 'out'; OUT.mkdir(parents=True, exist_ok=True)
(D / 'fonts').mkdir(exist_ok=True)
for f in ['poppins-latin-900-normal.woff2', 'montserrat-latin-900-normal.woff2', 'catamaran-tamil-900-normal.woff2']:
    shutil.copy(f'hf/thumbs/fonts/{f}', D / 'fonts' / f)
tl = json.load(open(f'src/episodes/{C["timeline"]}.timeline.json'))
B = tl['beats']; BS = [round(b['start'], 3) for b in B]
END = [round(b['start'] + b['vo'], 3) for b in B]
DUR = round(END[-1] + 1.0, 2)
CUE = {k: round(B[b]['start'] + B[b]['words'][i]['s'] + o, 3) for k, (b, i, o) in C['cues'].items()}
# caption chunks (<=3 words / 17 chars, break on punctuation)
chunks = []
for b in B:
    cur = []
    for w in b['words']:
        cur.append({'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)})
        if re.search(r'[.,:;?!]$', w['w']) or len(cur) >= C.get('capWords', 3) or sum(len(x['w']) + 1 for x in cur) >= C.get('capChars', 17):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .03 if k + 1 < len(chunks) else DUR
    t1 = min(t1, ch[-1]['e'] + 1.0)
    CH.append({'t0': round(ch[0]['s'] - .04, 3), 't1': round(t1, 3), 'w': ch})
ICONS = json.load(open('hf/lib/node_modules/@iconify-json/ph/icons.json'))['icons']
IC = {k: ICONS[k]['body'] for k in ['lock-simple-fill', 'check-circle-fill', 'x-circle-fill', 'seal-check-fill',
                                     'thumbs-up-fill', 'bell-fill', 'cursor-fill', 'check-bold']}

HTML = r"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Pop';src:url('fonts/poppins-latin-900-normal.woff2');font-weight:900}
@font-face{font-family:'Mont';src:url('fonts/montserrat-latin-900-normal.woff2');font-weight:900}
@font-face{font-family:'Cat';src:url('fonts/catamaran-tamil-900-normal.woff2');font-weight:900}
@font-face{font-family:'Cat';src:url('fonts/poppins-latin-900-normal.woff2');font-weight:900;unicode-range:U+0000-0B7F,U+0C00-FFFF}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#07080a}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 75% 55% at 50% 46%,#2a2f38 0%,#171a20 52%,#07080a 100%)}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse 85% 70% at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.62) 100%);pointer-events:none}
#stage{position:absolute;inset:0;transform-origin:540px 900px}
svg{position:absolute;left:0;top:0}
#head{position:absolute;left:50%;width:max-content;margin-left:0;translate:-50% 0;white-space:nowrap;transform-origin:50% 50%;top:215px;text-align:center;font:900 80px __HF__;color:#fff;letter-spacing:1px;text-shadow:0 0 14px rgba(0,0,0,.95),0 6px 24px rgba(0,0,0,.8)}
#head b{color:#FBBF24}
#cap{position:absolute;left:40px;right:40px;top:1500px;text-align:center;font:900 __CS__px __CF__;color:#fff;line-height:1.15;text-shadow:0 6px 18px rgba(0,0,0,.75)}
#cap span{display:inline-block;padding:0 14px;border-radius:16px;margin:0 2px}
#cap span.on{background:#F87736;color:#fff;text-shadow:none}
#tag{position:absolute;left:56px;top:1760px;font:900 24px 'Pop';letter-spacing:3px;color:rgba(196,202,210,.45)}
</style></head><body><div id="bg"></div><div id="stage"><svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg></div>
<div id="vig"></div><div id="head"></div><div id="cap"></div><div id="tag"></div>
<script>
const CFG=__CFG__, CUE=__CUE__, BS=__BS__, END=__END__, CH=__CH__, IC=__IC__, DUR=__DUR__, TX=CFG.texts, V=CFG.vals;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=u=>1-Math.pow(1-cl(u),3), eio=u=>{u=cl(u);return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2};
const back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const P=(t,t0,d=.3)=>cl((t-t0)/d);
// piecewise keyframes [[t,v],...] with ease-in-out (equal times = a jump)
function KF(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0]){const dt=k[i][0]-k[i-1][0];return dt<=0?k[i][1]:lerp(k[i-1][1],k[i][1],eio((t-k[i-1][0])/dt))}return k[k.length-1][1]}
const icon=(n,x,y,sz,fill,extra='')=>`<g transform="translate(${x-sz/2},${y-sz/2}) scale(${sz/256})" fill="${fill}" ${extra}>${IC[n].replace(/currentColor/g,fill)}</g>`;
const GRN='#22C55E', ORG='#F87736', RED='#EF4444', YEL='#FBBF24', MUT='#9AA3AF', CARD='#23262C', EDGE='#33373F';
const DEFS=`<defs>
<linearGradient id="body" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A616C"/><stop offset=".5" stop-color="#3B4049"/><stop offset="1" stop-color="#262A31"/></linearGradient>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16467A"/><stop offset="1" stop-color="#0A2341"/></linearGradient>
<linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#6F767F"/><stop offset=".45" stop-color="#ECEFF2"/><stop offset="1" stop-color="#8F969E"/></linearGradient>
<linearGradient id="cas" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3A3F47"/><stop offset=".5" stop-color="#4E545E"/><stop offset="1" stop-color="#33383F"/></linearGradient>
<radialGradient id="rub"><stop offset="0" stop-color="#3A3D44"/><stop offset=".8" stop-color="#1B1D21"/><stop offset="1" stop-color="#0E0F12"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".55"/></filter>
</defs>`;
const MC=document.createElement('canvas').getContext('2d');
const chip=(x,y,txt,bg,fg,sz=40,a=1,sc=1)=>{if(a<=0)return '';MC.font=`900 ${sz}px Cat`;const w=MC.measureText(txt).width+48;return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${a}"><rect x="${-w/2}" y="${-sz*.8}" width="${w}" height="${sz*1.6}" rx="${sz*.4}" fill="${bg}"/><text x="0" y="${sz*.36}" text-anchor="middle" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fg}">${txt}</text></g>`};
const txt=(x,y,t,sz,fill,a=1,anchor='middle')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fill}" opacity="${a}">${t}</text>`;
const cam=(cx,cy,s,fx,fy,inner)=>`<g transform="translate(${cx},${cy}) scale(${s}) translate(${-fx},${-fy})">${inner}</g>`;

// ---------------------------------------------------------------- notes (generic, no real banknote design)
const NF='#CFE3C4', NS='#5E7F57';
// face view, centre (x,y), width w; o.red = stuck-note outline, o.rot = degrees
function note(x,y,w,val,o={}){const h=w*.46;let s=`<g transform="translate(${x},${y}) rotate(${o.rot||0})" opacity="${o.a??1}">`;
  s+=`<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${h*.08}" fill="${NF}" stroke="${NS}" stroke-width="${Math.max(2,w/80)}"/>`;
  s+=`<rect x="${-w/2+w*.05}" y="${-h/2+h*.1}" width="${w*.9}" height="${h*.8}" rx="${h*.06}" fill="none" stroke="#8FB386" stroke-width="${Math.max(1.5,w/140)}"/>`;
  s+=`<ellipse cx="${-w*.2}" cy="0" rx="${h*.27}" ry="${h*.3}" fill="#A9C99C"/>`;
  if(val)s+=`<text x="${w*.25}" y="${h*.16}" text-anchor="middle" font-family="Pop" font-weight="900" font-size="${h*.46}" fill="#3F5E3A">${val}</text>`;
  if(o.red)s+=`<rect x="${-w/2-8}" y="${-h/2-8}" width="${w+16}" height="${h+16}" rx="${h*.12}" fill="none" stroke="${RED}" stroke-width="7" opacity="${o.red}"/>`;
  return s+'</g>'}
// two notes stuck together (face view): back note offset
const dbl=(x,y,w,val,red=1,sep=0,rot=0)=>`<g transform="translate(${x},${y}) rotate(${rot})">`+note(10+sep,-10-sep,w,val)+note(0,0,w,val,{red})+'</g>';
// side view: note strip(s) sitting on y (bottom), left end x
const LH=13;
function strip(x,y,len,layers,red=0){let s='';for(let i=0;i<layers;i++)s+=`<rect x="${x+i*6}" y="${y-(i+1)*LH}" width="${len}" height="${LH-1}" rx="3" fill="${NF}" stroke="${NS}" stroke-width="2"/>`;
  if(red>0)s+=`<rect x="${x-8}" y="${y-layers*LH-8}" width="${len+layers*6+16}" height="${layers*LH+16}" rx="8" fill="none" stroke="${RED}" stroke-width="6" opacity="${red}"/>`;
  return s}
function roller(x,y,r,ang,col='url(#rub)'){let s=`<circle cx="${x}" cy="${y}" r="${r}" fill="${col}" stroke="#000" stroke-opacity=".5" stroke-width="3"/>`;
  for(let k=0;k<4;k++){const a=ang+k*Math.PI/2;s+=`<line x1="${x}" y1="${y}" x2="${x+Math.cos(a)*r*.72}" y2="${y+Math.sin(a)*r*.72}" stroke="#5A606A" stroke-width="${r*.12}" stroke-linecap="round"/>`}
  return s+`<circle cx="${x}" cy="${y}" r="${r*.2}" fill="url(#steel)"/>`}

// ---------------------------------------------------------------- the ATM (front view, lower half cut away)
// o: {scr: 'wait'|'check'|'take', spin: t, slot: 0..1 open, cut: true = interior visible, inner: svg drawn inside}
function atm(o){let s=`<g filter="url(#sh)"><rect x="190" y="330" width="700" height="1110" rx="46" fill="url(#body)" stroke="#6B717B" stroke-width="3"/></g>`;
  s+=`<rect x="230" y="362" width="620" height="64" rx="16" fill="#1F2329"/>`+txt(540,410,TX.atm,46,'#C4CAD2');
  s+=`<rect x="276" y="448" width="528" height="256" rx="24" fill="#15181D"/><rect x="298" y="468" width="484" height="216" rx="12" fill="url(#scr)"/>`;
  const sc=o.scr||'wait';
  if(sc==='check'){for(let k=0;k<8;k++){const a=k*Math.PI/4+(o.spin||0)*6;s+=`<circle cx="${540+Math.cos(a)*36}" cy="${545+Math.sin(a)*36}" r="9" fill="#fff" opacity="${.25+.75*((k/8+(o.spin||0)*.95)%1)}"/>`}
    s+=txt(540,640,TX.checkingScr,40,'#BFDBFE')}
  else s+=txt(540,590,sc==='take'?TX.take:TX.wait,sc==='take'?46:48,sc==='take'?'#86EFAC':'#BFDBFE');
  // keypad + card slot
  for(let r=0;r<3;r++)for(let c=0;c<3;c++)s+=`<rect x="${300+c*62}" y="${790+r*44}" width="50" height="34" rx="8" fill="#2A2E35" stroke="#4B525C" stroke-width="2"/>`;
  s+=`<rect x="640" y="790" width="160" height="22" rx="11" fill="#0A0B0D" stroke="#6B7280" stroke-width="3"/>`;
  // cash slot
  const sl=o.slot||0;
  s+=`<rect x="360" y="732" width="360" height="40" rx="14" fill="#0A0B0D" stroke="${sl>0?GRN:'#6B7280'}" stroke-width="5"/>`;
  if(sl>0)s+=`<rect x="360" y="732" width="360" height="40" rx="14" fill="none" stroke="${GRN}" stroke-width="14" opacity="${sl*.5}" filter="url(#glow2)"/>`;
  if(o.cut){s+=`<rect x="226" y="940" width="628" height="470" rx="26" fill="#101215" stroke="${EDGE}" stroke-width="4" stroke-dasharray="16 10"/>`;
    s+=`<path d="M226 940 ${Array.from({length:16},(_,k)=>`L${226+(k+1)*39.25} ${k%2?940:924}`).join(' ')}" stroke="#6B717B" stroke-width="4" fill="none"/>`;
    s+=o.inner||''}
  return s}
// interior parts (world coords inside the cut-away). n = picked note state
function interior(t,o={}){let s='';
  // cassettes
  [330,540,750].forEach((x,k)=>{s+=`<rect x="${x-92}" y="1245" width="184" height="150" rx="14" fill="url(#cas)" stroke="#6B7280" stroke-width="3"/>`;
    for(let i=0;i<6;i++)s+=`<rect x="${x-70}" y="${1262+i*9}" width="140" height="6" rx="2" fill="${NF}" opacity=".85"/>`;
    s+=txt(x,1362,V[k],40,'#E5E7EB')+icon('lock-simple-fill',x+66,1270,30,YEL)});
  // pick rollers above the middle cassette, belt up the centre
  s+=`<path d="M528 1230 L528 960 M552 1230 L552 960" stroke="#6B7280" stroke-width="6"/>`;
  s+=roller(500,1222,20,t*9)+roller(580,1222,20,-t*9);
  // thickness sensor
  s+=`<rect x="590" y="1080" width="120" height="46" rx="10" fill="#1E293B" stroke="${o.sensorCol||'#60A5FA'}" stroke-width="3"/>`+roller(510,1103,20,t*7,'#2A2E35')+roller(570,1103,20,-t*7,'#2A2E35');
  s+=`<line x1="590" y1="1103" x2="566" y2="1103" stroke="${o.sensorCol||'#60A5FA'}" stroke-width="4"/>`;
  // diverter + reject bin
  s+=`<path d="M528 1000 L430 1000" stroke="#6B7280" stroke-width="6"/><rect x="262" y="990" width="170" height="130" rx="12" fill="#26292F" stroke="${RED}" stroke-width="3"/>`+txt(347,1070,TX.reject,26,RED);
  return s}

// ---------------------------------------------------------------- scenes
const T=CUE;
function s1(t){ // cut-away ATM: two stuck notes ride up the belt and stop at the sensor; red ?
  const y=KF(t,[[0,1200],[Math.max(.9,T.atm),1103]]),jig=t>T.atm?Math.sin(t*30)*3*cl(1-(t-T.atm)/1.5):0;
  const red=.55+.45*Math.sin(t*12),z=lerp(.98,1.07,eio(t/BS[1]));
  let inner=interior(t,{sensorCol:t>T.atm?RED:'#60A5FA'})+dbl(540+jig,y,120,'',t>T.atm?red:0);
  if(t>T.atm)inner+=`<rect x="590" y="1080" width="120" height="46" rx="10" fill="${RED}" opacity="${red*.5}" filter="url(#glow2)"/>`;
  let o=cam(540,880,z,540,880,atm({scr:'wait',cut:true,inner}));
  const q=P(t,T.never,.3);
  if(q>0)o+=`<g transform="translate(830,1040) scale(${back(q)})" opacity="${q}"><circle r="92" fill="${RED}" opacity=".3" filter="url(#glow)"/><circle r="78" fill="${RED}"/>${txt(0,40,'?',120,'#fff')}</g>`;
  return {svg:o,head:t>=T.two-.1?TX.h1:null,hp:P(t,T.two-.1,.3)}}
function s2(t){ // three locked cassettes slide out, one note value each
  let o='';const xs=[220,540,860];
  xs.forEach((x,k)=>{const a=P(t,BS[1]+k*.12,.45),y=1010+(1-back(a))*700;if(a<=0)return;
    o+=`<g filter="url(#sh)"><rect x="${x-135}" y="${y-200}" width="270" height="400" rx="20" fill="url(#cas)" stroke="#7A818B" stroke-width="4"/></g>`;
    o+=`<rect x="${x-105}" y="${y-170}" width="210" height="230" rx="10" fill="#101215" stroke="#2A2E35" stroke-width="3"/>`;
    for(let i=0;i<14;i++)o+=`<rect x="${x-92}" y="${y-158+i*15.5}" width="184" height="11" rx="3" fill="${NF}" stroke="${NS}" stroke-width="1.5"/>`;
    o+=`<rect x="${x-70}" y="${y+120}" width="140" height="30" rx="15" fill="#22262C" stroke="#7A818B" stroke-width="3"/>`;
    const l=P(t,T.locked+k*.08,.25);o+=icon('lock-simple-fill',x+105,y-190,lerp(0,80,back(l)),YEL,`opacity="${l}"`);
    const vt=lerp(T.each,T.kind,k/2),v=P(t,vt,.3);
    if(v>0){o+=note(x,y-330+(1-back(v))*80,230,V[k],{a:v});o+=chip(x,y+90,V[k],ORG,'#fff',38,v,back(v))}});
  o+=chip(540,1330,TX.oneValue,'#1E293B','#fff',44,P(t,T.kind,.25),back(P(t,T.kind,.35)));
  return {svg:o,head:t>=T.locked-.1?TX.h2:null,hp:P(t,T.locked-.1,.3)}}
function s3(t){ // the pick roller peels notes off the stack, one at a time
  const top=1000,x0=240,len=440,gap=.72;
  let o=`<rect x="200" y="${top-40}" width="540" height="400" rx="18" fill="none" stroke="#7A818B" stroke-width="6"/><rect x="200" y="${top-40}" width="540" height="400" rx="18" fill="rgba(58,63,71,.35)"/>`;
  // spring-loaded plate pushes the stack up
  o+=`<path d="M300 1350 ${Array.from({length:6},(_,k)=>`L${k%2?330:270} ${1340-k*16}`).join(' ')} L300 1240" stroke="#9AA3AF" stroke-width="6" fill="none"/>`;
  o+=`<path d="M640 1350 ${Array.from({length:6},(_,k)=>`L${k%2?670:610} ${1340-k*16}`).join(' ')} L640 1240" stroke="#9AA3AF" stroke-width="6" fill="none"/>`;
  o+=`<rect x="226" y="1226" width="490" height="16" rx="6" fill="#6B7280"/>`;
  for(let i=0;i<17;i++)o+=strip(x0,1226-i*LH,len,1);
  // moving notes: exit right along the belt, numbered
  const n=Math.max(0,Math.floor((t-T.pull)/gap)+1);
  for(let i=0;i<n&&i<6;i++){const u=t-(T.pull+i*gap),x=x0+u*620;if(x>1200)continue;
    o+=strip(x,1226-17*LH,len,1);
    if(i<3)o+=chip(Math.min(x+len/2,980),1226-17*LH-60,String(i+1),GRN,'#06260F',40,P(u,0,.15),back(P(u,0,.3)))}
  // exit belt + pick roller on the top note
  o+=`<path d="M740 ${1226-17*LH} L1080 ${1226-17*LH}" stroke="#6B7280" stroke-width="6"/>`;
  const spin=t>T.pull?(t-T.pull)*10:0;
  o+=roller(620,1226-17*LH-72,70,spin)+roller(830,1226-17*LH-48,46,spin*1.4)+roller(830,1226-17*LH+48,46,-spin*1.4,'#2A2E35');
  const r=P(t,T.rollers,.25);o+=chip(560,top-240,TX.roller,'#1E293B','#fff',42,r,back(r))+`<line x1="590" y1="${top-205}" x2="612" y2="${top-160}" stroke="#fff" stroke-width="5" opacity="${r}"/>`;
  return {svg:o,head:TX.h3,hp:P(t,BS[2]+.02,.25)}}
// sensor station (side view): belt at y=BY, rollers at x=540; gauge above. notes: [{x,layers,red}] ; returns svg + measured layers
const BY=1060;
function station(t,notes,o={}){let s='';
  // guide plate + belt
  s+=`<rect x="0" y="${BY}" width="1080" height="12" fill="#4B525C"/>`;
  // measured thickness under the roller (soft)
  let lift=0;for(const n of notes){const len=300,cx=n.x+len/2,ov=cl((len/2+40-Math.abs(cx-540))/50);lift=Math.max(lift,n.layers*LH*ov)}
  for(const n of notes)s+=strip(n.x,BY,300,n.layers,n.red||0);
  const spin=t*8;
  s+=roller(540,BY+12+58,58,-spin,'#2A2E35')+roller(540,BY-58-lift,58,spin);
  // sensor arm -> gauge
  s+=`<rect x="508" y="${BY-58-lift-150}" width="64" height="90" rx="10" fill="#1E293B" stroke="#60A5FA" stroke-width="3"/><line x1="540" y1="${BY-58-lift-60}" x2="540" y2="${BY-58-lift}" stroke="#9AA3AF" stroke-width="10"/>`;
  s+=`<line x1="540" y1="${BY-58-lift-150}" x2="540" y2="780" stroke="#60A5FA" stroke-width="4" stroke-dasharray="10 10"/>`;
  // gauge (semicircle, centre 540,740)
  const gx=540,gy=740,R=250,arc=(a0,a1,col,w=34)=>{const p=a=>[gx+Math.cos(Math.PI*(1-a))*R,gy-Math.sin(Math.PI*(1-a))*R],[x0,y0]=p(a0),[x1,y1]=p(a1);return `<path d="M${x0} ${y0} A${R} ${R} 0 0 1 ${x1} ${y1}" stroke="${col}" stroke-width="${w}" fill="none"/>`};
  s+=`<path d="M${gx-R-50} ${gy+20} A${R+50} ${R+50} 0 0 1 ${gx+R+50} ${gy+20} Z" fill="${CARD}" stroke="${EDGE}" stroke-width="3"/>`;
  s+=arc(.02,.2,'#4B525C')+arc(.24,.56,GRN)+arc(.62,.98,RED);
  const v=cl(.1+lift/(2*LH)*.7,0,.98),al=gx+Math.cos(Math.PI*(1-v))*(R-40),ay=gy-Math.sin(Math.PI*(1-v))*(R-40);
  const lab=(a,r)=>[gx+Math.cos(Math.PI*(1-a))*r,gy-Math.sin(Math.PI*(1-a))*r+14];{const [a1,b1]=lab(.11,R-80),[a2,b2]=lab(.36,R+80),[a3,b3]=lab(.84,R+80);s+=txt(a1,b1,TX.n0,36,MUT)+chip(a2,b2-14,TX.n1,GRN,'#06260F',36)+chip(a3,b3-14,TX.n2,RED,'#fff',36)}
  s+=`<line x1="${gx}" y1="${gy}" x2="${al}" y2="${ay}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><circle cx="${gx}" cy="${gy}" r="20" fill="#fff"/>`;
  const one=lift>LH*.6&&lift<LH*1.5,two=lift>=LH*1.5;
  if(one)s+=icon('check-circle-fill',gx+175,gy-45,80,GRN);
  if(two){const pl=.6+.4*Math.sin(t*14);s+=icon('x-circle-fill',gx+175,gy-45,80,RED)+`<path d="${'M'+(gx-R-50)+' '+(gy+20)+' A'+(R+50)+' '+(R+50)+' 0 0 1 '+(gx+R+50)+' '+(gy+20)+' Z'}" fill="none" stroke="${RED}" stroke-width="12" opacity="${pl}" filter="url(#glow2)"/>`}
  const sl=P(t,o.sensorAt??1e9,.25);s+=chip(780,BY-250,TX.sensor,'#1E3A8A','#fff',40,sl,back(sl));
  return s}
function s4(t){ // a single note passes the sensor: gauge reads 1 NOTE
  const x=KF(t,[[BS[3],-420],[T.measures,390],[T.thickness+.6,470],[END[3]+.4,1300]]);
  return {svg:station(t,[{x,layers:1}],{sensorAt:T.sensor}),head:TX.h4,hp:P(t,BS[3]+.02,.25)}}
function s5(t){ // two stuck notes: too thick, gauge jumps red
  const x=KF(t,[[BS[4],-420],[T.thick,390]])+(t>T.thick?Math.sin(t*40)*2:0),red=t>T.thick?.6+.4*Math.sin(t*12):0;
  let o=station(t,[{x,layers:2,red}]);
  if(t>T.thick)o+=`<rect x="0" y="0" width="1080" height="1920" fill="${RED}" opacity="${.12*(1-P(t,T.thick+.2,.6))+.04}"/>`;
  o+=chip(250,BY-140,TX.n2,RED,'#fff',44,P(t,T.two2-.1,.2),back(P(t,T.two2-.1,.35)));
  o+=chip(250,BY+130,TX.stuck,'#7F1D1D','#fff',40,P(t,T.stuck2-.1,.2),back(P(t,T.stuck2-.1,.35)));
  return {svg:o,head:t>=T.thick-.1?TX.h5:null,hp:P(t,T.thick-.1,.3)}}
function s6(t){ // diverter sends the double note to the REJECT bin; the machine picks again
  const fall=P(t,T.reject,.7),x=KF(t,[[BS[5],390],[T.reject-.05,700],[T.bin+.2,760]]);
  const y=BY+eio(fall)*230,rot=eio(fall)*20;
  const bi=P(t,BS[5],.35);
  let o='';
  // reject bin (right, below the belt)
  o+=`<g transform="translate(0,${(1-back(bi))*400})"><path d="M720 1180 L720 1420 L1020 1420 L1020 1180" fill="#26292F" stroke="${RED}" stroke-width="6"/>`+txt(870,1400,TX.reject,48,RED)+'</g>';
  const fl=P(t,T.reject-.4,.25)*(1-P(t,T.picks-.4,.25));
  // single note picked again
  const x2=KF(t,[[T.picks-.5,-420],[T.picks+.5,390],[T.picks+.9,430],[END[5]+.6,1300]]);
  o+=station(t,[{x:x2,layers:1}]);
  o+=`<line x1="700" y1="${BY+6}" x2="${700+Math.cos(fl*.7)*160}" y2="${BY+6+Math.sin(fl*.7)*160}" stroke="#E5E7EB" stroke-width="12" stroke-linecap="round"/><circle cx="700" cy="${BY+6}" r="12" fill="url(#steel)"/>`;
  o+=`<g transform="translate(${x+150},${y-LH}) rotate(${rot}) translate(${-x-150},${-y+LH})">${strip(x,y,300,2,.8)}</g>`;
  const ag=P(t,T.picks-.1,.25);o+=chip(230,BY-150,TX.again,GRN,'#06260F',42,ag,back(ag));
  return {svg:o,head:TX.h6,hp:P(t,BS[5]+.02,.25)}}
function s7(t){ // the pause: screen checks, cash slot opens, CHECKED
  const open=P(t,T.comes-.15,.3),cash=P(t,T.comes,.7);
  const scr=t<T.comes?'check':'take';
  let inner=atm({scr,spin:t,slot:open,cut:false});
  // a neat stack of notes slides out of the slot
  if(cash>0){const y=752+eo(cash)*120;inner+=`<g>${note(540,y+16,250,V[1])}${note(540,y+8,250,V[1])}${note(540,y,250,V[1])}</g><rect x="350" y="722" width="380" height="30" fill="#3B4049"/><rect x="360" y="732" width="360" height="20" rx="8" fill="#0A0B0D"/>`}
  const z=lerp(1.35,1.5,eio(P(t,BS[6],4)));
  let o=cam(540,820,z,540,640,inner);
  const st=P(t,T.checking,.25);
  if(st>0)o+=`<g transform="translate(540,1340) rotate(-6) scale(${lerp(1.6,1,eo(st))})" opacity="${st}"><rect x="-260" y="-70" width="520" height="140" rx="24" fill="none" stroke="${GRN}" stroke-width="10"/>${icon('seal-check-fill',-180,0,90,GRN)}${txt(50,26,TX.checked,72,GRN)}</g>`;
  return {svg:o,head:TX.h7,hp:P(t,BS[6]+.02,.25)}}
function s8(t){ // like + subscribe outro
  const t0=BS[7],lc=T.like+.55,sc=T.sub+.6,lOn=t>lc,sOn=t>sc;
  let o='';
  const la=P(t,t0,.35);
  o+=`<g transform="translate(540,560) scale(${la>0?back(la)*(t>lc&&t<lc+.15?.92:1):.001})"><rect x="-210" y="-80" width="420" height="160" rx="80" fill="${lOn?'#2563EB':'#2B2F36'}" stroke="${lOn?'#93C5FD':'#4B525C'}" stroke-width="4"/>`;
  const tb=lOn?1+.25*Math.sin(cl((t-lc)/.3)*Math.PI):1;
  o+=`<g transform="translate(-100,-4) scale(${tb}) rotate(${lOn?-12*Math.sin(cl((t-lc)/.3)*Math.PI):0})">${icon('thumbs-up-fill',0,0,92,'#fff')}</g>`+txt(60,26,TX.like,70,'#fff')+'</g>';
  const sa=P(t,Math.min(T.sub,t0+.5)-.15,.35);
  o+=`<g transform="translate(540,820) scale(${sa>0?back(sa)*(t>sc&&t<sc+.15?.94:1):.001})"><rect x="-400" y="-80" width="800" height="160" rx="80" fill="${sOn?'#4B525C':'#E11D48'}"/>`;
  o+=`<text x="${sOn?0:40}" y="26" text-anchor="middle" font-family="Pop" font-weight="900" font-size="${sOn?64:72}" fill="#fff" letter-spacing="2">${sOn?TX.subscribed:TX.subscribe}</text>`;
  o+=`<g transform="translate(${sOn?320:-300},0) rotate(${sOn?18*Math.sin((t-sc)*20)*Math.exp(-(t-sc)*2):0})">${icon('bell-fill',0,0,84,'#fff')}</g>`;
  if(sOn)o+=icon('check-bold',-310,0,70,'#fff');
  o+='</g>';
  o+=txt(540,1060,TX.chan,66,'#fff',P(t,T.chan-.2,.3));
  // cursor: in from bottom-right -> like -> subscribe
  const c1=eio(P(t,t0+.1,lc-.05-(t0+.1))),c2=eio(P(t,lc+.25,sc-.05-(lc+.25)));
  const cx=lerp(lerp(980,610,c1),660,c2),cy=lerp(lerp(1380,600,c1),860,c2),pr=(t>lc-.05&&t<lc+.12)||(t>sc-.05&&t<sc+.12);
  o+=`<g transform="translate(${cx},${cy}) scale(${pr?.85:1})">${icon('cursor-fill',30,40,110,'#fff')}</g>`;
  return {svg:o,head:null,hp:0}}
const SC=[s1,s2,s3,s4,s5,s6,s7,s8];

function capHTML(t){const c=CH.find(c=>t>=c.t0&&t<c.t1);if(!c)return '';
  let a=-1;c.w.forEach((w,i)=>{if(t>=w.s-.02)a=i});return c.w.map((w,i)=>`<span class="${i==a?'on':''}">${w.w}</span>`).join(' ')}
const sv=document.getElementById('sv'),st=document.getElementById('stage'),hd=document.getElementById('head'),cp=document.getElementById('cap');
document.getElementById('tag').textContent=TX.illus;
window.render=function(t){let k=0;for(let i=0;i<BS.length;i++)if(t>=BS[i]-.12||i==0)k=i;
  const r=SC[k](t),t0=k?BS[k]-.12:0,u=P(t,t0,.28);
  sv.innerHTML=DEFS+r.svg;
  const z=k?lerp(1.12,1,eo(u)):1, bl=k?(1-u)*10:0, dx=k?(1-eo(u))*-90:0;
  st.style.transform=`translateX(${dx}px) scale(${z})`;st.style.filter=bl>.3?`blur(${bl}px)`:'none';
  if(r.head){hd.innerHTML=r.head[0]+'<b>'+r.head[1]+'</b>';hd.style.top='215px';hd.style.lineHeight='1.15';if(hd.scrollWidth>1150&&r.head[0]){hd.innerHTML=r.head[0]+'<br><b>'+r.head[1]+'</b>';hd.style.top='175px'}hd.style.opacity=r.hp;const fs=Math.min(1,980/Math.max(1,hd.scrollWidth));hd.style.transform=`scale(${fs*lerp(.8,1,back(r.hp))})`}else hd.style.opacity=0;
  document.getElementById('tag').style.opacity=k==7?0:1;
  cp.innerHTML=window.COVER?'':capHTML(t)};
window.cover=function(){window.COVER=1;render(CUE.thick+.7);hd.style.display='none';cp.innerHTML='';
  const w=CFG.cover.split(' ');
  sv.innerHTML+=`<g><text x="540" y="1580" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${CFG.coverFont=='Mont'?170:130}" fill="#fff" stroke="#07080a" stroke-width="10" paint-order="stroke">${w[0]}</text>
  <text x="540" y="1760" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${CFG.coverFont=='Mont'?170:130}" fill="${YEL}" stroke="#07080a" stroke-width="10" paint-order="stroke">${w.slice(1).join(' ')}</text></g>`;
  document.getElementById('tag').style.display='none'};
document.fonts.ready.then(()=>{window.READY=true});
</script></body></html>"""
page_html = HTML.replace('__HF__', C['headFont']).replace('__CF__', C['capFont']).replace('__CS__', str(C.get('capSize', 92)))
for k, v in {'__CFG__': C, '__CUE__': CUE, '__BS__': BS, '__END__': END, '__CH__': CH, '__IC__': IC, '__DUR__': DUR}.items():
    page_html = page_html.replace(k, json.dumps(v, ensure_ascii=False))
page = (D / 'index.html'); page.write_text(page_html); page = page.resolve()
print(EP, 'DUR', DUR, 'beats', BS)

def node(js, name):
    (OUT / name).write_text(js); subprocess.run(['node', str(OUT / name)], check=True)
OPEN = "const { chromium } = require('playwright');(async()=>{const b=await chromium.launch({args:['--font-render-hinting=none','--force-color-profile=srgb']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('pageerror',e.message);process.exit(1)});await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:120000});" % page
if os.environ.get('STILLS'):
    ts = [float(x) for x in os.environ['STILLS'].split(',')]
    node(OPEN + "for(const t of %s){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:'%s/st_'+t+'.png'});}await b.close();})();" % (json.dumps(ts), OUT.resolve()), 'st.cjs')
    sys.exit(0)
if os.environ.get('COVER'):
    node(OPEN + "await p.evaluate(()=>window.cover());await p.screenshot({path:'%s/cover.png'});await b.close();})();" % OUT.resolve(), 'cover.cjs')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'cover.png'), '-q:v', '2', str(OUT / f'{EP}_cover.jpg')], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'cover.png'), '-vf', 'scale=168:-1:flags=lanczos', str(OUT / 'cover_168.png')], check=True)
    sys.exit(0)

# ---------------------------------------------------------------- audio mix: VO + quiet music bed + SFX on every beat
cue = CUE
S = lambda n, t, v=.5: (n, t, v)
SFX = [S('whoosh', t - .15, .4) for t in BS[1:]]
SFX += [S('servo', 0.05, .35), S('hum', 0.1, .25), S('error', cue['atm'], .45), S('pop', cue['never'], .5), S('impact', cue['two'], .45),
        S('thud', BS[1] + .25, .5), S('thud', BS[1] + .37, .45), S('thud', BS[1] + .49, .45), S('lock', cue['locked'], .6),
        S('pop', cue['each'], .4), S('pop', (cue['each'] + cue['kind']) / 2, .4), S('pop', cue['kind'], .4), S('ding', cue['kind'] + .1, .3),
        S('servo', cue['rollers'], .4)] + [S('flip', cue['pull'] + i * .72, .45) for i in range(4)] + [
        S('tick', cue['one'], .5), S('scan', cue['sensor'], .45), S('ding', cue['measures'] + .1, .45),
        S('error', cue['thick'], .6), S('thud', cue['thick'], .5), S('glitch', cue['two2'], .4), S('stamp', cue['stuck2'], .5),
        S('switch', cue['reject'] - .4, .6), S('thud', cue['reject'] + .55, .6), S('flip', cue['picks'] - .3, .45), S('ding', cue['picks'] + .5, .45),
        S('tick2', cue['pause'], .4), S('tick2', cue['pause'] + .4, .35), S('servo', cue['comes'] - .1, .45), S('chain', cue['comes'] + .1, .3),
        S('stamp', cue['checking'], .7), S('ding', cue['work'], .4),
        S('pop', BS[7], .45), S('click', cue['like'] + .55, .7), S('click', cue['sub'] + .6, .7), S('notify', cue['sub'] + .65, .45)]
SR = 48000
def load(p):
    rr = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(rr, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + tl['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + tl['music'])[:n] * .10; mix[:len(mu)] += mu
for name, t, v in SFX:
    if t >= DUR: continue
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(max(0, t) * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
mix = np.tanh(mix * 1.1) / 1.1
with wave.open(str(OUT / 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
node(OPEN + f"""const {{ spawn }} = require('child_process');
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','{(OUT / 'video.mp4').resolve()}']);
 const N = Math.round({DUR} * 30);
 for (let f = 0; f < N; f++) {{ await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 300 === 0) console.log('frame', f, '/', N); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); }})();""", 'render.cjs')
final = Path('out') / f'{EP}_short.mp4'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(final)], check=True)
print('done', final)
