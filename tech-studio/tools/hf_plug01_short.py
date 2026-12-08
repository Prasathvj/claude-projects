"""plug01 Short: "Why one pin on your plug is longer than the others" (vertical 1080x1920, PROVEN-REMAKE look:
clean studio dark = THEME=charcoal GRID=plain + radial spotlight #2a2f38 -> #07080a + vignette, no grid, no Max).
Every scene is a code-drawn cut-away (plug, socket, appliance), timed to the aligned narration words.

Reusable for the Tamil version: everything language- or market-specific lives in CONFIGS[<id>]:
  plug      'uk' | 'us' | 'in'      plug drawn in the close-ups (scene 2 shows CONFIG 'pair')
  appliance 'toaster' | 'iron'
  scene6    'shutters' (UK sockets) | 'thick' (Indian earth pin is thicker: cannot enter the wrong hole)
  texts     headings / chips / labels, fonts (capFont, headFont)
  cues      name -> [beat, word index, offset s]  (word index into the aligned timeline words)
Usage:
  THEME=charcoal GRID=plain python3 tools/hf_plug01_short.py plug01            # render MP4
  STILLS=1.5,5.6 python3 tools/hf_plug01_short.py plug01                      # stills only
  COVER=1 python3 tools/hf_plug01_short.py plug01                             # cover image only
Pipeline before this: audio.py -> align.py -> check_vo.py (PASS)."""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np

EP = sys.argv[1] if len(sys.argv) > 1 else 'plug01'
os.environ.setdefault('THEME', 'charcoal'); os.environ.setdefault('GRID', 'plain')
assert os.environ['THEME'] == 'charcoal' and os.environ['GRID'] == 'plain', 'owner-approved look: THEME=charcoal GRID=plain'

CUES_EN = {
    'first': [0, 3, 0], 'purpose': [0, 4, 0],
    'us': [1, 1, 0], 'uk': [1, 3, 0], 'ground': [1, 6, 0], 'longer': [1, 9, 0],
    'gconn': [2, 3, 0], 'power': [2, 7, 0], 'pull': [2, 8, 0], 'last': [2, 14, 0],
    'why': [3, 0, 0], 'loose': [3, 4, 0], 'touches': [3, 6, 0], 'whole': [3, 12, 0], 'live': [3, 15, 0],
    'drains': [4, 1, 0], 'you': [4, 6, 0], 'trips': [4, 10, 0], 'fuse': [4, 13, 0], 'blows': [4, 14, 0],
    's6a': [5, 0, 0], 'longpin': [5, 7, 0], 'opens': [5, 9, 0], 'others': [5, 14, 0],
    'mm': [6, 2, 0], 'between': [6, 5, 0], 'wall': [6, 9, 0],
}
CONFIGS = {
    'plug01': dict(
        timeline='plug01-short', plug='uk', pair=['us', 'uk'], appliance='toaster', scene6='shutters', cues=CUES_EN,
        capFont="'Pop'", headFont="'Mont'", coverFont='Mont', cover='ON PURPOSE',
        texts=dict(h1=['ON ', 'PURPOSE'], first='1st', h2=['GROUND PIN = ', 'LONGEST'], pairA='US', pairB='UK', longer='LONGER',
                   h3=['FIRST IN, ', 'LAST OUT'], lampG='GROUND', lampP='POWER', firstIn='1st IN', lastOut='LAST OUT',
                   h4=["HERE'S ", 'WHY'], fault='FAULT', live='CASE IS LIVE', h5=['GROUND ', 'SAVES YOU'], safe='SAFE',
                   breaker='BREAKER', on='ON', off='OFF', fuse='FUSE', blown='BLOWN', orw='OR', earth='GROUND',
                   h6=['UK SOCKETS: ', 'SHUTTERS'], shutter='SHUTTER', locked='LOCKED', open='OPEN',
                   h7=['A FEW ', 'MILLIMETRES'], mm='a few mm', illus='ILLUSTRATION')),
    # Tamil (plug01ta, owner-approved script 2026-12-08): Indian 3-pin plug, iron box, "thicker pin" fact in scene 6.
    # Cues are Tamil word indexes in src/episodes/plug01ta-short.timeline.json (align_ta.py). Headings are short Tamil
    # phrases taken from the approved script; tech labels stay English (channel style: English tech words).
    'plug01ta': dict(
        timeline='plug01ta-short', plug='in', pair=['in'], appliance='iron', scene6='thick',
        cues={'first': [0, 4, 0], 'purpose': [0, 6, 0],
              'us': [1, 2, 0], 'uk': [1, 2, 0], 'ground': [1, 7, 0], 'longer': [1, 12, 0], 'thicker': [1, 13, 0],
              'gconn': [2, 5, 0], 'power': [2, 7, .45], 'pull': [2, 8, 0], 'last': [2, 9, 0],
              'why': [3, 0, 0], 'loose': [3, 6, 0], 'touches': [3, 9, 0], 'whole': [3, 12, 0], 'live': [3, 13, 0],
              'drains': [4, 3, 0], 'you': [4, 7, 0], 'trips': [4, 13, 0], 'fuse': [4, 16, 0], 'blows': [4, 17, 0],
              'thick': [5, 1, 0], 's6a': [5, 6, 0], 'opens': [6, 0, 9],
              'mm': [6, 1, 0], 'between': [6, 4, 0], 'wall': [6, 8, 0]},
        capFont="'Cat'", headFont="'Cat'", coverFont='Cat', capWords=2, capChars=99, capSize=80, cover='வேணும்னே செஞ்சது',
        texts=dict(h1=['வேணும்னே ', 'செஞ்சது'], first='1st', h2=['EARTH PIN = ', 'நீளம் + தடிமன்'], pairA='3-PIN PLUG', pairB='',
                   longer='நீளம்', thickL='தடிமன்',
                   h3=['முதல்ல உள்ள, ', 'கடைசியா வெளிய'], lampG='EARTH', lampP='CURRENT', firstIn='1st IN', lastOut='LAST OUT',
                   h4=['ஏன் ', 'தெரியுமா?'], fault='FAULT', live='BODY-ல CURRENT', h5=['EARTH ', 'காப்பாத்தும்'], safe='SAFE',
                   breaker='MCB', on='ON', off='OFF', fuse='FUSE', blown='BLOWN', orw='OR', earth='EARTH',
                   h6=['தப்பான ஓட்டையில ', 'போகாது'], thick='தடிமன்', wrong='தப்பான ஓட்டை',
                   h7=['கொஞ்சம் ', 'extra metal'], mm='extra metal', illus='ILLUSTRATION')),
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
IC = {k: ICONS[k]['body'] for k in ['hand-palm-fill', 'lightning-fill', 'lock-simple-fill', 'lock-simple-open-fill', 'check-circle-fill', 'x-circle-fill']}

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
const CFG=__CFG__, CUE=__CUE__, BS=__BS__, END=__END__, CH=__CH__, IC=__IC__, DUR=__DUR__, TX=CFG.texts;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=u=>1-Math.pow(1-cl(u),3), eio=u=>{u=cl(u);return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2};
const back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const P=(t,t0,d=.3)=>cl((t-t0)/d);
// piecewise keyframes [[t,v],...] with ease-in-out
function KF(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],eio((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]}
const icon=(n,x,y,sz,fill,extra='')=>`<g transform="translate(${x-sz/2},${y-sz/2}) scale(${sz/256})" fill="${fill}" ${extra}>${IC[n].replace(/currentColor/g,fill)}</g>`;
const GRN='#22C55E', ORG='#F87736', RED='#EF4444', YEL='#FBBF24', MUT='#9AA3AF', CARD='#23262C', EDGE='#33373F';
const DEFS=`<defs>
<linearGradient id="brass" x1="0" x2="1"><stop offset="0" stop-color="#8A6A2A"/><stop offset=".45" stop-color="#F2D488"/><stop offset="1" stop-color="#A9843A"/></linearGradient>
<linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#6F767F"/><stop offset=".45" stop-color="#ECEFF2"/><stop offset="1" stop-color="#8F969E"/></linearGradient>
<linearGradient id="plas" x1="0" x2="1"><stop offset="0" stop-color="#BDB9B1"/><stop offset=".35" stop-color="#F6F4F0"/><stop offset="1" stop-color="#C9C5BD"/></linearGradient>
<linearGradient id="plate" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3F1EC"/><stop offset="1" stop-color="#CFCBC3"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D5DAE0"/><stop offset=".5" stop-color="#9AA2AC"/><stop offset="1" stop-color="#6B727C"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".55"/></filter>
<pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#DAD6CE"/><line x1="0" y1="0" x2="0" y2="14" stroke="#B9B4AA" stroke-width="5"/></pattern>
</defs>`;

// ---------------------------------------------------------------- plug + socket geometry
const PINS={uk:{ln:{dx:92,w:30,len:170,sleeve:62},e:{w:36,len:220},mat:'brass'},
            us:{ln:{dx:70,w:40,len:165,hole:1},e:{w:30,len:210,round:1},mat:'steel'},
            in:{ln:{dx:90,w:28,len:170,round:1},e:{w:50,len:215,round:1},mat:'brass'}};
const extra=st=>PINS[st].e.len-PINS[st].ln.len;
function pin(x,y,w,len,mat,o={}){let s=`<rect x="${x-w/2}" y="${y}" width="${w}" height="${len}" rx="${o.round?w/2:4}" fill="url(#${mat})" stroke="rgba(0,0,0,.35)" stroke-width="2"/>`;
  if(o.sleeve)s+=`<rect x="${x-w/2-1}" y="${y}" width="${w+2}" height="${o.sleeve}" rx="3" fill="#1C1D20"/>`;
  if(o.hole)s+=`<circle cx="${x}" cy="${y+len-40}" r="${w*.18}" fill="#2a2f38"/>`;
  if(o.glow>0)s+=`<rect x="${x-w/2-10}" y="${y+len*.3}" width="${w+20}" height="${len*.75}" rx="${w/2}" fill="${o.col}" opacity="${o.glow*.85}" filter="url(#glow)"/><rect x="${x-w/2}" y="${y+len*.55}" width="${w}" height="${len*.45}" rx="${o.round?w/2:4}" fill="${o.col}" opacity="${o.glow*.55}"/>`;
  return s}
// plug with its pin roots (body bottom) at (cx, by), scale s; g/p = ground/power glow 0..1
function plug(cx,by,s,st,g=0,p=0,cord=true){const Q=PINS[st];let o=`<g transform="translate(${cx},${by}) scale(${s})" filter="url(#sh)">`;
  if(cord)o+=`<path d="M0 -250 C0 -420 30 -520 20 -900" stroke="#C9C5BD" stroke-width="64" fill="none"/><path d="M0 -250 C0 -420 30 -520 20 -900" stroke="#E9E6E0" stroke-width="30" fill="none" opacity=".6"/>`;
  o+=`<path d="M-170 0 L-170 -170 Q-170 -250 -90 -250 L90 -250 Q170 -250 170 -170 L170 0 Z" fill="url(#plas)" stroke="#8E8A83" stroke-width="3"/>`;
  for(let k=-2;k<=2;k++)o+=`<rect x="${k*34-4}" y="-215" width="8" height="70" rx="4" fill="#BDB9B1"/>`;
  for(const sg of [-1,1])o+=pin(sg*Q.ln.dx,0,Q.ln.w,Q.ln.len,Q.mat,{sleeve:Q.ln.sleeve,hole:Q.ln.hole,round:Q.ln.round,glow:p,col:ORG});
  o+=pin(0,0,Q.e.w,Q.e.len,Q.mat,{round:Q.e.round,glow:g,col:GRN});
  return o+'</g>'}
// socket cut-away: plate top at ys; contacts start at Yc = ys + 110 s. shutter: 0 closed .. 1 open (or null = none)
const YC=(ys,s)=>ys+110*s;
function socket(cx,ys,s,st,g=0,p=0,shutter=null,wireOn=1){const Q=PINS[st];let o=`<g transform="translate(${cx},${ys}) scale(${s})">`;
  o+=`<rect x="-330" y="50" width="660" height="210" rx="10" fill="#101215" stroke="${EDGE}" stroke-width="3" stroke-dasharray="14 10"/>`;
  const wires=[[-Q.ln.dx,'#8B4513',p],[0,GRN,g],[Q.ln.dx,'#2563EB',p]];
  for(const [x,c,on] of wires){o+=`<path d="M${x} 230 L${x} 262" stroke="${c}" stroke-width="22"/>`;
    if(on>0&&wireOn)o+=`<path d="M${x} 170 L${x} 262" stroke="${x==0?GRN:ORG}" stroke-width="30" opacity="${on*.7}" filter="url(#glow2)"/>`}
  o+=`<path d="M0 240 L0 262" stroke="${YEL}" stroke-width="22" stroke-dasharray="10 12"/>`;
  for(const [x,w,on,col] of [[-Q.ln.dx,Q.ln.w,p,ORG],[0,Q.e.w,g,GRN],[Q.ln.dx,Q.ln.w,p,ORG]]){
    for(const sg of [-1,1]){const xx=x+sg*(w/2+6);
      o+=`<path d="M${xx+sg*14} 108 Q${xx-sg*2} 150 ${xx+sg*12} 232" stroke="url(#brass)" stroke-width="12" fill="none" stroke-linecap="round"/>`}
    if(on>0)o+=`<ellipse cx="${x}" cy="165" rx="${w/2+34}" ry="70" fill="${col}" opacity="${on*.55}" filter="url(#glow)"/>`}
  o+=`<rect x="-330" y="0" width="660" height="50" fill="url(#hatch)" stroke="#8E8A83" stroke-width="3"/>`;
  for(const [x,w] of [[-Q.ln.dx,Q.ln.w],[0,Q.e.w],[Q.ln.dx,Q.ln.w]])o+=`<rect x="${x-w/2-6}" y="-1" width="${w+12}" height="52" fill="#101215"/>`;
  if(shutter!==null)for(const sg of [-1,1]){const x=sg*Q.ln.dx+sg*shutter*(Q.ln.w+26);
    o+=`<rect x="${x-Q.ln.w/2-16}" y="56" width="${Q.ln.w+32}" height="20" rx="4" fill="#5C6BC0" stroke="#C5CAE9" stroke-width="2"/>`}
  return o+'</g>'}
// whole assembly: ins = earth-tip depth past the contact line (px, unscaled). Returns svg.
function assembly(cx,ys,s,st,ins,shutter=null){const Q=PINS[st],dl=extra(st);
  const g=cl(ins/8),p=cl((ins-dl)/8),by=YC(ys,s)+ins*s-Q.e.len*s;
  return socket(cx,ys,s,st,g,p,shutter)+plug(cx,by,s,st,g,p)}
const MC=document.createElement('canvas').getContext('2d');
const chip=(x,y,txt,bg,fg,sz=40,a=1,sc=1)=>{MC.font=`900 ${sz}px Cat`;const w=MC.measureText(txt).width+48;return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${a}"><rect x="${-w/2}" y="${-sz*.8}" width="${w}" height="${sz*1.6}" rx="${sz*.4}" fill="${bg}"/><text x="0" y="${sz*.36}" text-anchor="middle" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fg}">${txt}</text></g>`};
const txt=(x,y,t,sz,fill,a=1,anchor='middle')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fill}" opacity="${a}">${t}</text>`;
function spark(x,y,r,a,col=YEL){if(a<=0)return '';let o=`<g opacity="${a}"><circle cx="${x}" cy="${y}" r="${r*.5}" fill="${col}" filter="url(#glow)"/>`;
  for(let k=0;k<8;k++){const an=k*Math.PI/4+.3;o+=`<line x1="${x+Math.cos(an)*r*.35}" y1="${y+Math.sin(an)*r*.35}" x2="${x+Math.cos(an)*r}" y2="${y+Math.sin(an)*r}" stroke="${col}" stroke-width="7" stroke-linecap="round"/>`}
  return o+'</g>'}

// ---------------------------------------------------------------- appliances (contact point = where the loose wire touches the case)
function toaster(cx,cy,s,o){let r=`<g transform="translate(${cx},${cy}) scale(${s})" filter="url(#sh)">`;
  const live=o.live||0,pulse=live*(.6+.4*Math.sin(o.t*22));
  r+=`<rect x="-330" y="215" width="70" height="26" rx="8" fill="#2B2E33"/><rect x="260" y="215" width="70" height="26" rx="8" fill="#2B2E33"/>`;
  r+=`<rect x="-340" y="-230" width="680" height="450" rx="110" fill="url(#metal)" stroke="#E6EAEE" stroke-width="4"/>`;
  if(live>0)r+=`<rect x="-340" y="-230" width="680" height="450" rx="110" fill="${RED}" opacity="${pulse*.75}"/><rect x="-350" y="-240" width="700" height="470" rx="118" fill="none" stroke="${RED}" stroke-width="26" opacity="${pulse}" filter="url(#glow2)"/>`;
  r+=`<rect x="-250" y="-262" width="190" height="40" rx="18" fill="#1A1C20"/><rect x="60" y="-262" width="190" height="40" rx="18" fill="#1A1C20"/>`;
  r+=`<rect x="330" y="-120" width="44" height="120" rx="14" fill="#2B2E33"/><circle cx="352" cy="${-90+(o.lever||0)*60}" r="26" fill="#3A3D44"/>`;
  // cut-away window
  r+=`<rect x="-270" y="-160" width="540" height="310" rx="40" fill="#121418" stroke="${EDGE}" stroke-width="4" stroke-dasharray="16 10"/>`;
  r+=`<path d="M-220 -90 ${Array.from({length:12},(_,k)=>`L${-200+k*36} ${k%2?-40:-110}`).join(' ')}" stroke="#E0603A" stroke-width="9" fill="none" opacity=".75"/>`;
  r+=`<path d="M-220 60 ${Array.from({length:12},(_,k)=>`L${-200+k*36} ${k%2?110:40}`).join(' ')}" stroke="#E0603A" stroke-width="9" fill="none" opacity=".75"/>`;
  // wires from the cord (bottom left)
  r+=`<path d="M-150 220 C-150 160 -210 160 -220 110" stroke="#2563EB" stroke-width="12" fill="none"/>`;
  const w=o.wire||0, ex=lerp(-60,262,w)+Math.sin(o.t*9)*(1-w)*18, ey=lerp(150,-20,w)+Math.cos(o.t*7)*(1-w)*14;
  r+=`<path d="M-110 220 C-110 170 ${lerp(-80,120,w)} ${lerp(190,100,w)} ${ex} ${ey}" stroke="#8B4513" stroke-width="13" fill="none" stroke-linecap="round"/>`;
  r+=`<rect x="${ex-14}" y="${ey-10}" width="28" height="20" rx="4" fill="url(#brass)"/>`;
  r+=`<path d="M0 220 C0 200 120 200 130 150" stroke="${GRN}" stroke-width="12" fill="none"/><circle cx="130" cy="150" r="11" fill="url(#brass)"/>`;
  r+=spark(270,-20,70,o.spark||0);
  return r+'</g>'}
function iron(cx,cy,s,o){let r=`<g transform="translate(${cx},${cy}) scale(${s})" filter="url(#sh)">`;
  const live=o.live||0,pulse=live*(.6+.4*Math.sin(o.t*22));
  const body='M-360 200 L360 200 Q330 40 200 -20 L-260 -20 Q-360 40 -360 200 Z';
  r+=`<path d="M-200 -20 Q-200 -200 0 -200 L170 -200 Q250 -200 250 -120 L250 -20" stroke="#2B2E33" stroke-width="70" fill="none"/>`;
  r+=`<path d="${body}" fill="url(#metal)" stroke="#E6EAEE" stroke-width="4"/>`;
  if(live>0)r+=`<path d="${body}" fill="${RED}" opacity="${pulse*.75}"/><path d="${body}" fill="none" stroke="${RED}" stroke-width="26" opacity="${pulse}" filter="url(#glow2)"/>`;
  r+=`<rect x="-250" y="20" width="500" height="150" rx="30" fill="#121418" stroke="${EDGE}" stroke-width="4" stroke-dasharray="16 10"/>`;
  r+=`<path d="M-220 120 ${Array.from({length:12},(_,k)=>`L${-200+k*36} ${k%2?140:90}`).join(' ')}" stroke="#E0603A" stroke-width="9" fill="none" opacity=".75"/>`;
  const w=o.wire||0, ex=lerp(-60,242,w)+Math.sin(o.t*9)*(1-w)*18, ey=lerp(60,80,w)+Math.cos(o.t*7)*(1-w)*14;
  r+=`<path d="M-200 50 C-120 40 ${lerp(-80,120,w)} 50 ${ex} ${ey}" stroke="#8B4513" stroke-width="13" fill="none" stroke-linecap="round"/><rect x="${ex-14}" y="${ey-10}" width="28" height="20" rx="4" fill="url(#brass)"/>`;
  r+=spark(250,80,70,o.spark||0);
  return r+'</g>'}
const appliance=(cx,cy,s,o)=>(CFG.appliance==='iron'?iron:toaster)(cx,cy,s,o);

// ---------------------------------------------------------------- scenes
const T=CUE;
function s1(t){ // close-up: the long pin touches first
  const s=1.45,ys=1000,ins=KF(t,[[0,-330],[T.first,0],[T.purpose,22],[BS[1],26]]);
  let o=assembly(540,ys,s,CFG.plug,ins);
  const g=cl(ins/8);
  o+=spark(540,YC(ys,s)+6,90*back(P(t,T.first,.35)),g*(1-P(t,T.first+.5,.6))*1);
  o+=chip(880,YC(ys,s)-70,TX.first,GRN,'#06260F',46,P(t,T.first,.2),back(P(t,T.first,.35)));
  return {svg:o,head:t>=T.purpose-.05?TX.h1:null,hp:P(t,T.purpose-.05,.3)}}
function s2(t){ // US vs UK: ground pin is longer
  let o='',pair=CFG.pair,xs=pair.length==2?[280,800]:[600],cues=[T.us,T.uk];
  pair.forEach((st,k)=>{const a=P(t,cues[k]-.1,.3),Q=PINS[st],s=pair.length==2?1.2:1.6,by=(pair.length==2?930:880)+(1-back(a))*80;
    if(a<=0)return;
    const g=t>=T.ground?.8+.2*Math.sin(t*10):0;
    o+=`<g opacity="${a}">`+plug(xs[k],by,s,st,g,0,false);
    o+=chip(xs[k],by-250*s-60,k?TX.pairB:TX.pairA,'#1E293B','#fff',54,1);
    const yl=by+Q.ln.len*s,ye=by+Q.e.len*s,u=P(t,T.longer,.35);
    if(u>0){o+=`<line x1="${xs[k]-230}" x2="${xs[k]+230}" y1="${yl}" y2="${yl}" stroke="#fff" stroke-width="4" stroke-dasharray="14 10" opacity="${u}"/>`;
      o+=`<path d="M${xs[k]+80} ${yl} L${xs[k]+80} ${lerp(yl,ye,eo(u))}" stroke="${YEL}" stroke-width="8"/><path d="M${xs[k]+60} ${yl} h40 M${xs[k]+60} ${lerp(yl,ye,eo(u))} h40" stroke="${YEL}" stroke-width="8"/>`;
      o+=chip(xs[k],ye+80,TX.longer,YEL,'#1E293B',pair.length==2?40:46,u,back(u))}
    if(T.thicker!==undefined){const v=P(t,T.thicker,.3);o+=`<path d="M${xs[k]-Q.e.w*s/2-14} ${by+40} h-40 M${xs[k]+Q.e.w*s/2+14} ${by+40} h40" stroke="${YEL}" stroke-width="8" opacity="${v}"/>`+chip(xs[k]-Q.e.w*s/2-200,by+70,TX.thickL,YEL,'#1E293B',44,v,back(v))}
    o+='</g>'});
  return {svg:o,head:t>=T.ground-.1?TX.h2:null,hp:P(t,T.ground-.1,.3)}}
function s3(t){ // first in, last out
  const st=CFG.plug,s=1.12,ys=930,dl=extra(st),full=110;
  const ins=KF(t,[[BS[2],-260],[T.gconn,4],[T.power-.15,dl-6],[T.power+.05,dl+6],[T.power+.45,full],[T.pull,full],[T.pull+.45,dl-6],[T.last-.15,3],[T.last+.1,-12],[END[2]+.2,-200]]);
  let o=assembly(540,ys,s,st,ins);
  const g=cl(ins/8),p=cl((ins-dl)/8);
  o+=`<rect x="160" y="400" width="760" height="110" rx="30" fill="${CARD}" stroke="${EDGE}" stroke-width="3"/>`;
  for(const [x,lab,on,col] of [[250,TX.lampG,g,GRN],[600,TX.lampP,p,ORG]]){
    o+=`<circle cx="${x}" cy="455" r="26" fill="${on>0?col:'#3A3F47'}"/>`+(on>0?`<circle cx="${x}" cy="455" r="34" fill="${col}" opacity=".6" filter="url(#glow2)"/>`:'')+txt(x+50,470,lab,42,on>0?'#fff':MUT,1,'start')}
  const y=YC(ys,s)+60;
  o+=chip(850,y-120,TX.firstIn,GRN,'#06260F',40,P(t,T.gconn,.2)*(1-P(t,T.pull,.2)),back(P(t,T.gconn,.35)));
  o+=chip(850,y-120,TX.lastOut,GRN,'#06260F',40,P(t,T.last-.1,.2),back(P(t,T.last-.1,.35)));
  return {svg:o,head:TX.h3,hp:P(t,BS[2]+.05,.3)}}
function s4(t){ // fault: the loose wire makes the case live
  const w=KF(t,[[BS[3],0],[T.loose,.15],[T.touches+.15,1]]),live=P(t,T.whole,.25);
  let o=appliance(540,900,1.15,{t,wire:w,spark:P(t,T.touches+.1,.15)*(1-P(t,T.touches+.6,.4)),live});
  o+=chip(820,560,TX.fault,RED,'#fff',56,P(t,T.live-.2,.15),back(P(t,T.live-.2,.35)));
  if(live>0)for(const [x,y,r] of [[170,700,-20],[920,760,15],[200,1150,10],[900,1170,-12]])o+=icon('lightning-fill',x,y,110*back(P(t,T.whole+.1,.3)),YEL,`opacity="${live}" transform="rotate(${r} ${x} ${y})"`);
  o+=chip(540,1260,TX.live,RED,'#fff',48,P(t,T.live,.2));
  return {svg:o,head:TX.h4,hp:P(t,BS[3]+.02,.25)}}
function s5(t){ // ground drains the fault; breaker trips or fuse blows
  const flow=P(t,T.drains-.1,.4),st=CFG.plug,trip=P(t,T.trips,.12),blow=P(t,T.blows,.12);
  const live=(1-trip)*(t<T.blows?1:.0);
  let o=appliance(360,640,.6,{t,wire:1,live:live*.5});
  // cord -> plug in socket -> ground wire -> earth symbol
  o+=`<path d="M300 772 C300 860 380 860 380 930" stroke="#C9C5BD" stroke-width="26" fill="none"/>`;
  o+=socket(380,1040,.42,st,1,1-trip,null,1)+plug(380,1040-PINS[st].e.len*.42+(110)*.42,.42,st,1,1-trip,false);
  o+=`<path d="M380 1150 L380 1300" stroke="${GRN}" stroke-width="16"/>`;
  for(const [w,y] of [[150,1300],[100,1328],[50,1356]])o+=`<line x1="${380-w/2}" x2="${380+w/2}" y1="${y}" y2="${y}" stroke="${GRN}" stroke-width="12" stroke-linecap="round"/>`;
  o+=txt(380,1430,TX.earth,40,GRN);
  if(flow>0){const path='M330 700 C330 820 300 860 380 930 L380 1150 L380 1300';
    o+=`<path d="${path}" stroke="${YEL}" stroke-width="20" fill="none" opacity="${flow*.5}" filter="url(#glow2)"/><path d="${path}" stroke="${YEL}" stroke-width="12" fill="none" stroke-dasharray="18 30" stroke-dashoffset="${-t*260}" opacity="${flow*(1-P(t,T.blows+.4,.4)*.7)}" stroke-linecap="round"/>`}
  // hand touching the case, safe
  const hx=lerp(720,640,eo(P(t,BS[4],.4)));
  o+=`<g transform="rotate(-90 ${hx} 640)">${icon('hand-palm-fill',hx,640,190,'#E8B48C')}</g>`;
  const sa=P(t,T.you-.1,.25);o+=icon('check-circle-fill',hx+40,520,90*back(sa),GRN,`opacity="${sa}"`)+chip(hx+40,445,TX.safe,GRN,'#06260F',36,sa);
  // breaker (right) and fuse
  o+=`<rect x="700" y="880" width="290" height="250" rx="26" fill="${CARD}" stroke="${EDGE}" stroke-width="3"/>`+txt(845,940,TX.breaker,36,MUT);
  o+=`<rect x="805" y="965" width="80" height="140" rx="14" fill="#14161A"/><rect x="815" y="${lerp(975,1035,eo(trip))}" width="60" height="60" rx="10" fill="${trip>.5?RED:GRN}"/>`;
  o+=txt(930,1050,trip>.5?TX.off:TX.on,34,trip>.5?RED:GRN,1,'start');
  o+=txt(845,1200,TX.orw,40,MUT,P(t,T.fuse-.3,.2));
  const fa=P(t,T.fuse-.2,.25);
  o+=`<g opacity="${fa}"><rect x="720" y="1240" width="250" height="90" rx="45" fill="rgba(200,220,255,.12)" stroke="#C4CAD2" stroke-width="4"/><rect x="700" y="1255" width="40" height="60" rx="8" fill="url(#steel)"/><rect x="950" y="1255" width="40" height="60" rx="8" fill="url(#steel)"/>`;
  o+=blow<.5?`<path d="M740 1285 Q800 1260 845 1285 T950 1285" stroke="#F2D488" stroke-width="6" fill="none"/>`:`<path d="M740 1285 Q790 1265 820 1280" stroke="#6b5a3a" stroke-width="6" fill="none"/><path d="M870 1290 Q910 1300 950 1285" stroke="#6b5a3a" stroke-width="6" fill="none"/>`;
  o+=spark(845,1285,80,blow*(1-P(t,T.blows+.3,.4)))+chip(845,1390,TX.blown,RED,'#fff',34,blow)+'</g>';
  return {svg:o,head:TX.h5,hp:P(t,BS[4]+.02,.25)}}
function s6(t){ return CFG.scene6==='thick'?s6thick(t):s6shutter(t)}
function s6shutter(t){ // UK: the long earth pin opens the shutters
  const st='uk',s=1.0,ys=1010,dl=extra(st);
  const ins=KF(t,[[BS[5],-300],[T.longpin,-40],[T.opens,8],[T.opens+.5,dl-8],[T.others,dl+8],[T.others+.5,110]]);
  const sh=cl((ins-4)/(dl-14));
  let o=assembly(540,ys,s,st,ins,sh);
  // front view inset of the socket face
  const fx=830,fy=560,fa=P(t,BS[5]+.1,.3);
  o+=`<g opacity="${fa}"><rect x="${fx-150}" y="${fy-150}" width="300" height="300" rx="34" fill="url(#plate)" stroke="#8E8A83" stroke-width="3"/>`;
  o+=`<rect x="${fx-14}" y="${fy-105}" width="28" height="70" rx="4" fill="#101215"/>`;
  for(const sg of [-1,1]){o+=`<rect x="${fx+sg*70-35}" y="${fy+50}" width="70" height="26" rx="4" fill="#101215"/>`;
    o+=`<rect x="${fx+sg*70-35+sg*sh*60}" y="${fy+50}" width="70" height="26" rx="4" fill="#5C6BC0" opacity="${1-sh*.85}"/>`}
  o+=icon(sh>.6?'lock-simple-open-fill':'lock-simple-fill',fx,fy+5,56,sh>.6?GRN:'#5C6BC0');
  o+=txt(fx,fy+200,sh>.6?TX.open:TX.locked,38,sh>.6?GRN:'#A5B4FC')+'</g>';
  o+=chip(240,ys+70,TX.shutter,'#3949AB','#fff',36,P(t,T.longpin,.25));
  return {svg:o,head:TX.h6,hp:P(t,BS[5]+.02,.25)}}
function s6thick(t){ // India: the thick earth pin cannot enter a live/neutral hole
  const fx=540,fy=900,R=[[0,-150,58],[-150,90,36],[150,90,36]];
  let o=`<rect x="${fx-330}" y="${fy-330}" width="660" height="660" rx="60" fill="url(#plate)" stroke="#8E8A83" stroke-width="3" filter="url(#sh)"/>`;
  for(const [x,y,r] of R)o+=`<circle cx="${fx+x}" cy="${fy+y}" r="${r}" fill="#101215"/>`;
  const u1=P(t,T.s6a+.3,.6),bump=P(t,T.s6a+.9,.25),u2=P(t,T.opens,.6);
  let px=lerp(fx+150,fx,eo(u2)),py=lerp(fy+90,fy-150,eo(u2)); if(u1<1){px=lerp(fx+380,fx+150,eo(u1));py=lerp(fy+380,fy+90,eo(u1))}
  px+=Math.sin(bump*Math.PI*3)*(1-bump)*20;
  o+=`<circle cx="${px}" cy="${py}" r="62" fill="url(#brass)" stroke="#000" stroke-opacity=".4" stroke-width="3" filter="url(#sh)"/>`;
  const x1=P(t,T.s6a+.9,.2)*(1-u2);o+=icon('x-circle-fill',fx+150,fy+200,110,RED,`opacity="${x1}"`)+chip(fx+150,fy+400,TX.wrong,RED,'#fff',44,x1);
  const ok=P(t,T.opens+.6,.2);o+=icon('check-circle-fill',fx+150,fy-230,100,GRN,`opacity="${ok}"`);
  o+=chip(fx-170,fy-400,TX.thick,YEL,'#1E293B',48,P(t,T.thick??T.s6a,.3),back(P(t,T.thick??T.s6a,.35)));
  return {svg:o,head:TX.h6,hp:P(t,BS[5]+.02,.25)}}
function s7(t){ // back to the close-up: a few millimetres
  const st=CFG.plug,s=lerp(1.45,1.2,eio(P(t,T.between,1.2))),ys=lerp(1000,1040,eio(P(t,T.between,1.2))),dl=extra(st),ins=110;
  const Q=PINS[st];let o=assembly(540,ys,s,st,ins);
  const by=YC(ys,s)+ins*s-Q.e.len*s,yl=by+Q.ln.len*s,ye=by+Q.e.len*s,u=P(t,T.mm-.1,.4),x=540+Q.ln.dx*s+90;
  if(u>0){o+=`<g opacity="${u}"><line x1="${540-Q.e.w*s}" x2="${x}" y1="${yl}" y2="${yl}" stroke="#fff" stroke-width="4" stroke-dasharray="12 9"/><line x1="${540+Q.e.w*s/2}" x2="${x}" y1="${ye}" y2="${ye}" stroke="#fff" stroke-width="4" stroke-dasharray="12 9"/>`;
    o+=`<path d="M${x} ${yl} L${x} ${ye}" stroke="${YEL}" stroke-width="8"/><path d="M${x-20} ${yl} h40 M${x-20} ${ye} h40" stroke="${YEL}" stroke-width="8"/></g>`;
    o+=chip(x-10,ye+80,TX.mm,YEL,'#1E293B',40,u,back(u))}
  const h=t>=T.between-.1;
  return {svg:o,head:h?CFG.texts.h1:TX.h7,hp:h?P(t,T.between-.1,.3):P(t,BS[6]+.02,.25)}}
const SC=[s1,s2,s3,s4,s5,s6,s7];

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
  cp.innerHTML=window.COVER?'':capHTML(t)};
window.cover=function(){window.COVER=1;render(CUE.purpose+.4);hd.style.display='none';cp.innerHTML='';
  sv.innerHTML+=`<g><text x="540" y="1580" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${CFG.coverFont=='Mont'?150:120}" fill="#fff" stroke="#07080a" stroke-width="10" paint-order="stroke">${CFG.cover.split(' ')[0]}</text>
  <text x="540" y="1750" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${CFG.coverFont=='Mont'?150:120}" fill="${YEL}" stroke="#07080a" stroke-width="10" paint-order="stroke">${CFG.cover.split(' ').slice(1).join(' ')}</text></g>`;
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
SFX += [S('servo', 0.05, .35), S('snap', cue['first'], .7), S('ping', cue['first'] + .05, .4), S('impact', cue['purpose'], .55),
        S('pop', cue['us'], .4), S('pop', cue['uk'], .4), S('hum', cue['ground'], .3), S('tick', cue['longer'], .5),
        S('snap', cue['gconn'], .6), S('switch', cue['power'], .5), S('hum', cue['power'] + .1, .3), S('servo', cue['pull'], .35), S('click', cue['last'], .6),
        S('static', cue['touches'], .45), S('glitch', cue['whole'], .5), S('error', cue['live'], .5), S('stamp', cue['live'] - .15, .7),
        S('scan', cue['drains'], .4), S('ding', cue['you'], .35), S('switch', cue['trips'], .7), S('powerdown', cue['trips'] + .05, .35),
        S('snap', cue['blows'], .6), S('hiss', cue['blows'] + .05, .3),
       ]
if C['scene6'] == 'shutters':
    SFX += [S('servo', cue['longpin'], .35), S('lock', cue['opens'], .6), S('click', cue['others'] + .3, .5)]
else:
    SFX += [S('pop', cue['thick'], .4), S('servo', cue['s6a'] + .3, .35), S('thud', cue['s6a'] + .9, .6), S('error', cue['s6a'] + 1.0, .45)]
SFX += [
        S('tick', cue['mm'], .5), S('riser', cue['between'] - .2, .3), S('impact', cue['wall'], .45)]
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
