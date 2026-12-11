"""fuel01 / fuel01ta Short: how the fuel nozzle knows the tank is full (vertical 1080x1920, proven-remake look:
clean studio dark = THEME=charcoal GRID=plain + radial spotlight #2a2f38 -> #07080a + vignette, no Max).
Ends with the spoken like + subscribe line and an animated LIKE + SUBSCRIBE outro (owner, 11 Dec).
Every scene is a code-drawn cut-away of the nozzle (sensing hole, air tube, venturi, diaphragm, latch, valve).

Usage:
  THEME=charcoal GRID=plain python3 tools/hf_fuel01_short.py fuel01      # English render
  THEME=charcoal GRID=plain python3 tools/hf_fuel01_short.py fuel01ta    # Tamil render
  STILLS=1.5,9 python3 tools/hf_fuel01_short.py fuel01                    # stills only
  COVER=1 python3 tools/hf_fuel01_short.py fuel01                         # cover image only
Pipeline before this: audio.py / tamil_audio.py -> align(.py|_ta.py) -> check_vo(.py|_ta.py) PASS."""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np

EP = sys.argv[1] if len(sys.argv) > 1 else 'fuel01'
os.environ.setdefault('THEME', 'charcoal'); os.environ.setdefault('GRID', 'plain')
assert os.environ['THEME'] == 'charcoal' and os.environ['GRID'] == 'plain', 'owner-approved look: THEME=charcoal GRID=plain'

CONFIGS = {
    'fuel01': dict(
        timeline='fuel01-short', cur='$', meter=[47.30, 50.00], dec=2, capFont="'Pop'", headFont="'Mont'", capWords=3, capChars=17, capSize=92,
        cover=['NO', 'WIRES'], coverFont='Mont', clickWord='CLICK!',
        cues={'click': [0, 12], 'wire': [1, 7], 'sensor': [1, 12], 'battery': [1, 14], 'hole': [2, 9], 'tube': [2, 17], 'handle': [2, 23],
              'rushes': [3, 2], 'air': [3, 6], 'straw': [3, 13], 'fills': [4, 3], 'covers': [4, 8], 'noair': [4, 13],
              'suction': [5, 1], 'diaphragm': [5, 5], 'latch': [5, 13], 'click2': [5, 16], 'tinyhole': [6, 1], 'patent': [6, 12], 'year': [6, 18],
              'round': [7, 9], 'stop': [7, 13], 'filter': [7, 19], 'like': [8, 0], 'sub': [8, 2], 'chan': [8, 4]},
        texts=dict(h1=['NO ', 'WIRES?'], h2=['THE ', 'TINY HOLE'], h3=['IT SIPS ', 'AIR'], h4=['THE TANK ', 'FILLS UP'], h5=['SUCTION → ', 'CLICK'],
                   h6=['SINCE ', '1937'], h7=['ONE ', 'TIP'], wire='WIRE', sensor='SENSOR', battery='BATTERY', hole='TINY HOLE', tube='AIR TUBE',
                   venturi='VENTURI', straw='STRAW', fuel='FUEL', airb='AIR BLOCKED', dia='DIAPHRAGM', latch='LATCH', valve='VALVE',
                   onehole='1 HOLE + AIR', patent='AUTOMATIC NOZZLE', patentSub='Patent application, 1937', filter='VAPOR FILTER',
                   stop='STOP AT THE CLICK', chan='TechDecoded with Max', like='LIKE', subscribe='SUBSCRIBE', subscribed='SUBSCRIBED',
                   illus='ILLUSTRATION', unit='GALLONS')),
    'fuel01ta': dict(
        timeline='fuel01ta-short', cur='₹', meter=[487, 500], dec=0, capFont="'Cat'", headFont="'Cat'", capWords=2, capChars=99, capSize=80,
        cover=['WIRE', 'இல்ல!'], coverFont='Cat', clickWord='டக்!', tamilLogo=True,
        cues={'click': [0, 12], 'wire': [1, 5], 'sensor': [1, 8], 'battery': [1, 10], 'hole': [2, 10], 'tube': [2, 15], 'handle': [2, 17],
              'rushes': [3, 2], 'straw': [3, 4], 'air': [3, 10], 'fills': [4, 1], 'covers': [4, 9], 'noair': [4, 11],
              'suction': [5, 1], 'diaphragm': [5, 7], 'latch': [5, 10], 'click2': [5, 12], 'tinyhole': [6, 1], 'year': [6, 7], 'patent': [6, 10],
              'round': [7, 6], 'stop': [7, 11], 'filter': [7, 14], 'like': [8, 2], 'chan': [8, 8], 'sub': [8, 10]},
        texts=dict(h1=['WIRE ', 'இல்ல?'], h2=['குட்டி ', 'ஓட்டை'], h3=['காத்தை ', 'உறிஞ்சுது'], h4=['Tank ', 'நிரம்புது'], h5=['இழுப்பு → ', 'டக்!'],
                   h6=['1937-', 'லயே!'], h7=['ஒரு ', 'TIP'], wire='WIRE', sensor='SENSOR', battery='BATTERY', hole='குட்டி ஓட்டை', tube='AIR TUBE',
                   venturi='VENTURI', straw='STRAW', fuel='PETROL', airb='காத்து BLOCK', dia='RUBBER தகடு', latch='LATCH', valve='VALVE',
                   onehole='1 ஓட்டை + காத்து', patent='AUTOMATIC NOZZLE', patentSub='Patent application, 1937', filter='VAPOUR FILTER',
                   stop='டக்-ல நிறுத்துங்க', chan='TechDecoded தமிழ்', like='LIKE', subscribe='SUBSCRIBE', subscribed='SUBSCRIBED',
                   illus='ILLUSTRATION', unit='LITRES')),
}
C = CONFIGS[EP]
D = Path(f'hf/{EP}-short'); OUT = D / 'out'; OUT.mkdir(parents=True, exist_ok=True); (D / 'fonts').mkdir(exist_ok=True)
for f in ['poppins-latin-900-normal.woff2', 'montserrat-latin-900-normal.woff2', 'catamaran-tamil-900-normal.woff2']:
    shutil.copy(f'hf/thumbs/fonts/{f}', D / 'fonts' / f)
tl = json.load(open(f'src/episodes/{C["timeline"]}.timeline.json'))
B = tl['beats']; BS = [round(b['start'], 3) for b in B]; END = [round(b['start'] + b['vo'], 3) for b in B]
DUR = round(END[-1] + 1.2, 2)
CUE = {k: round(B[b]['start'] + B[b]['words'][i]['s'], 3) for k, (b, i) in C['cues'].items()}
chunks = []
for b in B:
    cur = []
    for w in b['words']:
        cur.append({'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)})
        if re.search(r'[.,:;?!]$', w['w']) or len(cur) >= C['capWords'] or sum(len(x['w']) + 1 for x in cur) >= C['capChars']:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .03 if k + 1 < len(chunks) else DUR
    CH.append({'t0': round(ch[0]['s'] - .04, 3), 't1': round(min(t1, ch[-1]['e'] + 1.0), 3), 'w': ch})
ICONS = json.load(open('hf/lib/node_modules/@iconify-json/ph/icons.json'))['icons']
IC = {k: ICONS[k]['body'] for k in ['plug-fill', 'cpu-fill', 'battery-full-fill', 'thumbs-up-fill', 'bell-fill', 'cursor-fill', 'check-bold',
                                     'x-bold', 'device-mobile-fill']}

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
#head{position:absolute;left:50%;width:max-content;translate:-50% 0;white-space:nowrap;transform-origin:50% 50%;top:215px;text-align:center;font:900 80px __HF__;color:#fff;letter-spacing:1px;line-height:1.15;text-shadow:0 0 14px rgba(0,0,0,.95),0 6px 24px rgba(0,0,0,.8)}
#head b{color:#FBBF24}
#cap{position:absolute;left:40px;right:40px;top:1500px;text-align:center;font:900 __CS__px __CF__;color:#fff;line-height:1.15;text-shadow:0 6px 18px rgba(0,0,0,.75)}
#cap span{display:inline-block;padding:0 14px;border-radius:16px;margin:0 2px}
#cap span.on{background:#F87736;color:#fff;text-shadow:none}
#tag{position:absolute;left:56px;top:1760px;font:900 24px 'Pop';letter-spacing:3px;color:rgba(196,202,210,.45)}
#flash{position:absolute;inset:0;background:#fff;opacity:0}
</style></head><body><div id="bg"></div><div id="stage"><svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg></div>
<div id="vig"></div><div id="head"></div><div id="cap"></div><div id="tag"></div><div id="flash"></div>
<script>
const CFG=__CFG__, CUE=__CUE__, BS=__BS__, END=__END__, CH=__CH__, IC=__IC__, DUR=__DUR__, TX=CFG.texts;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=u=>1-Math.pow(1-cl(u),3), eio=u=>{u=cl(u);return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2};
const back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const P=(t,t0,d=.3)=>cl((t-t0)/d);
function KF(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],eio((t-k[i-1][0])/Math.max(.001,k[i][0]-k[i-1][0])));return k[k.length-1][1]}
const icon=(n,x,y,sz,fill,extra='')=>`<g transform="translate(${x-sz/2},${y-sz/2}) scale(${sz/256})" fill="${fill}" ${extra}>${IC[n].replace(/currentColor/g,fill)}</g>`;
const GRN='#22C55E', ORG='#F87736', RED='#EF4444', YEL='#FBBF24', CYA='#5EEAD4', MUT='#9AA3AF', CARD='#23262C', EDGE='#33373F', FUEL='#F59E0B';
const MC=document.createElement('canvas').getContext('2d');
const chip=(x,y,t,bg,fg,sz=40,a=1,sc=1)=>{MC.font=`900 ${sz}px Cat`;const w=MC.measureText(t).width+48;return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${a}"><rect x="${-w/2}" y="${-sz*.8}" width="${w}" height="${sz*1.6}" rx="${sz*.4}" fill="${bg}"/><text x="0" y="${sz*.36}" text-anchor="middle" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fg}">${t}</text></g>`};
const txt=(x,y,t,sz,fill,a=1,anchor='middle',fam='Cat')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${fam}" font-weight="900" font-size="${sz}" fill="${fill}" opacity="${a}">${t}</text>`;
function burst(x,y,r,a,word,col=YEL){if(a<=0)return '';let pts='';for(let k=0;k<24;k++){const an=k*Math.PI/12,rr=k%2?r*.62:r;pts+=`${x+Math.cos(an)*rr},${y+Math.sin(an)*rr} `}
  MC.font=`900 ${r*.42}px Cat`;const fs=Math.min(r*.42,r*1.05/Math.max(1,MC.measureText(word).width/(r*.42)));
  return `<g opacity="${a}"><polygon points="${pts}" fill="${col}" stroke="#07080a" stroke-width="8"/>${txt(x,y+fs*.36,word,fs,'#111')}</g>`}
const DEFS=`<defs>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6EAEE"/><stop offset=".5" stop-color="#A3AAB3"/><stop offset="1" stop-color="#6B727C"/></linearGradient>
<linearGradient id="grip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A3F48"/><stop offset="1" stop-color="#15171B"/></linearGradient>
<linearGradient id="car" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B7BA6"/><stop offset="1" stop-color="#2C3E5C"/></linearGradient>
<linearGradient id="fuelg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBBF24"/><stop offset="1" stop-color="#B45309"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="rgba(200,220,255,.25)"/><stop offset=".5" stop-color="rgba(255,255,255,.08)"/><stop offset="1" stop-color="rgba(200,220,255,.25)"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3E7CF"/><stop offset="1" stop-color="#E0CDA6"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="16" stdDeviation="16" flood-color="#000" flood-opacity=".55"/></filter>
<filter id="sepia"><feColorMatrix type="matrix" values=".39 .77 .19 0 0 .35 .69 .17 0 0 .27 .53 .13 0 0 0 0 0 1 0"/></filter>
</defs>`;

// ---------------------------------------------------------------- the nozzle (local coords; spout tip at 420,60)
const TIP=[420,60], HOLE=[388,50], CHAMBER=[-110,-36];
const TUBE='M388 50 L120 -8 L-40 -36 L-76 -36';
function nozzle(o){ // o: cut 0..1, holeGlow, tubeP (0..1 traced), flow 0..1, bubbles 0..1, t, dia 0..1, latch 0..1, valve 0..1 (1=closed), trig 0..1 (1=pressed), xray 0..1 (x of scan line in local)
  const t=o.t||0; let s='';
  s+=`<path d="M-340 0 C-470 0 -540 -110 -640 -330" stroke="#111317" stroke-width="46" fill="none" stroke-linecap="round"/><path d="M-340 0 C-470 0 -540 -110 -640 -330" stroke="#2A2E35" stroke-width="18" fill="none" opacity=".7"/>`;
  // trigger lever (pressed = up against the handle)
  const tr=o.trig??1; s+=`<g transform="rotate(${lerp(14,0,tr)} -250 62)"><path d="M-250 62 Q-120 ${lerp(150,108,tr)} 10 ${lerp(118,82,tr)}" stroke="url(#metal)" stroke-width="18" fill="none" stroke-linecap="round"/></g>`;
  s+=`<path d="M-280 62 Q-120 170 60 64" stroke="#6B727C" stroke-width="8" fill="none"/>`; // guard
  // spout
  s+=`<path d="M70 -16 L410 40 Q428 44 428 60 Q426 76 408 74 L70 18 Z" fill="url(#metal)" stroke="#545B65" stroke-width="3"/>`;
  s+=`<rect x="404" y="40" width="26" height="36" rx="8" fill="#545B65"/>`;
  // body + grip
  s+=`<path d="M-30 -74 L60 -74 Q96 -74 96 -36 L96 36 Q96 74 60 74 L-30 74 Z" fill="url(#metal)" stroke="#545B65" stroke-width="3"/>`;
  s+=`<path d="M-320 -64 L-30 -64 L-30 64 L-320 64 Q-350 64 -350 34 L-350 -34 Q-350 -64 -320 -64 Z" fill="url(#grip)" stroke="#4B525C" stroke-width="3"/>`;
  for(let k=0;k<6;k++)s+=`<rect x="${-300+k*44}" y="-56" width="10" height="112" rx="5" fill="rgba(255,255,255,.06)"/>`;
  const cut=o.cut||0;
  if(cut>0){ s+=`<g opacity="${cut}">`;
    s+=`<path d="M-300 -50 L-30 -50 L-30 50 L-300 50 Z M-30 -60 L84 -60 L84 60 L-30 60 Z" fill="#101215" stroke="${EDGE}" stroke-width="3" stroke-dasharray="10 8"/>`;
    s+=`<path d="M86 -6 L404 46 L404 62 L86 10 Z" fill="#101215"/>`;
    // fuel channel: valve (30,0) -> venturi throat (70,0) -> spout -> tip
    const fl=o.flow||0; const vy=lerp(0,1,o.valve||0);
    s+=`<path d="M-290 0 L20 0" stroke="#22262C" stroke-width="40"/><path d="M20 -18 Q60 -4 90 -4 L404 50 M20 18 Q60 4 90 4 L404 58" stroke="#5F6873" stroke-width="5" fill="none"/>`;
    if(fl>0){ s+=`<path d="M-290 0 L20 0 Q60 0 90 0 L404 54" stroke="url(#fuelg)" stroke-width="${lerp(30,10,0)}" fill="none" opacity="${fl}"/>`;
      s+=`<path d="M-290 0 L20 0 Q60 0 90 0 L404 54" stroke="#FFF3C4" stroke-width="5" fill="none" stroke-dasharray="16 34" stroke-dashoffset="${-t*420}" opacity="${fl*.9}"/>`;}
    // valve plate
    s+=`<rect x="10" y="${-24+vy*0}" width="16" height="${lerp(14,48,vy)}" rx="4" fill="${vy>.5?RED:'#C4CAD2'}" transform="translate(0,${lerp(-30,-24,vy)})"/>`;
    // air tube
    s+=`<path d="${TUBE}" stroke="#7D8794" stroke-width="7" fill="none"/>`;
    const tp=o.tubeP??0; if(tp>0){const L=560; s+=`<path d="${TUBE}" stroke="${CYA}" stroke-width="9" fill="none" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-tp)}"/><path d="${TUBE}" stroke="${CYA}" stroke-width="20" fill="none" opacity=".45" filter="url(#glow2)" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-tp)}"/>`}
    // bubbles travelling from the hole up the tube
    const bb=o.bubbles||0; if(bb>0){const pts=[[388,50],[120,-8],[-40,-36],[-76,-36]];
      for(let k=0;k<7;k++){let u=((t*.9)+k/7)%1;const seg=u*3,i=Math.min(2,Math.floor(seg)),f=seg-i,x=lerp(pts[i][0],pts[i+1][0],f),y=lerp(pts[i][1],pts[i+1][1],f);
        s+=`<circle cx="${x}" cy="${y}" r="${7}" fill="#E0F2FE" opacity="${bb*(.4+.6*Math.sin(u*Math.PI))}"/>`}}
    // diaphragm chamber + diaphragm + latch
    const [cx,cy]=CHAMBER, d=o.dia||0;
    s+=`<circle cx="${cx}" cy="${cy}" r="30" fill="#1A1D22" stroke="#5F6873" stroke-width="4"/>`;
    s+=`<path d="M${cx-28} ${cy} Q${cx} ${cy+lerp(-4,30,d)} ${cx+28} ${cy}" stroke="${d>.1?ORG:'#C4CAD2'}" stroke-width="7" fill="none"/>`;
    const la=o.latch||0; s+=`<rect x="${cx-60}" y="${10+la*22}" width="70" height="16" rx="6" fill="${la>.5?RED:YEL}"/><line x1="${cx}" y1="${cy+lerp(0,26,d)}" x2="${cx-20}" y2="${10+la*22}" stroke="#C4CAD2" stroke-width="5"/>`;
    s+='</g>';}
  // sensing hole (always drawn on the spout)
  const hg=o.holeGlow||0; s+=`<circle cx="${HOLE[0]}" cy="${HOLE[1]+14}" r="5" fill="#0A0B0D"/>`;
  if(hg>0)s+=`<circle cx="${HOLE[0]}" cy="${HOLE[1]+14}" r="${16+6*Math.sin(t*10)}" fill="none" stroke="${YEL}" stroke-width="5" opacity="${hg}"/><circle cx="${HOLE[0]}" cy="${HOLE[1]+14}" r="24" fill="${YEL}" opacity="${hg*.35}" filter="url(#glow2)"/>`;
  return s}
// place the nozzle so its spout tip sits at (x,y)
const placeTip=(x,y,s,a,inner)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s}) translate(${-TIP[0]},${-TIP[1]})">${inner}</g>`;
const placeAt=(x,y,s,lx,ly,inner)=>`<g transform="translate(${x},${y}) scale(${s}) translate(${-lx},${-ly})">${inner}</g>`;

function car(x,y,s){return `<g transform="translate(${x},${y}) scale(${s})" filter="url(#sh)">
 <path d="M-360 50 L-350 -30 Q-340 -70 -260 -80 L-160 -160 Q-130 -185 -40 -185 L130 -185 Q190 -180 240 -100 L330 -80 Q370 -70 370 -10 L370 50 Z" fill="url(#car)" stroke="#1E2A3E" stroke-width="4"/>
 <path d="M-140 -150 L-60 -150 L-60 -96 L-210 -96 Z M-40 -150 L120 -150 Q160 -146 196 -96 L-40 -96 Z" fill="#9EC5E8" opacity=".75"/>
 <rect x="-330" y="-46" width="44" height="34" rx="6" fill="#1E2A3E"/>
 ${[-210,220].map(wx=>`<circle cx="${wx}" cy="50" r="62" fill="#15171B"/><circle cx="${wx}" cy="50" r="30" fill="#9AA3AF"/>`).join('')}</g>`}
function pump(x,y,s,val,t){return `<g transform="translate(${x},${y}) scale(${s})" filter="url(#sh)">
 <rect x="-110" y="-300" width="220" height="560" rx="22" fill="#E9ECEF" stroke="#9AA3AF" stroke-width="4"/>
 <rect x="-110" y="-300" width="220" height="70" rx="22" fill="${ORG}"/>
 <rect x="-86" y="-200" width="172" height="150" rx="12" fill="#0B0D10"/>
 ${txt(0,-140,val,46,'#7CFFB2',1,'middle','Pop')}${txt(0,-80,TX.unit,20,'#4ADE80',.8,'middle','Pop')}
 <rect x="-80" y="0" width="160" height="40" rx="8" fill="#C9CED6"/><rect x="-60" y="80" width="120" height="120" rx="14" fill="#D5DAE0"/></g>`}
const money=v=>CFG.cur+(CFG.dec?v.toFixed(2):Math.round(v));

// ---------------------------------------------------------------- scenes
const T=CUE;
function s0(t){ // the pump clicks off by itself while you scroll your phone
  const k=t>=T.click; const val=KF(t,[[0,CFG.meter[0]*.82],[T.click,CFG.meter[0]]]);
  let o=pump(170,860,1,money(val),t)+car(700,980,1.0);
  o+=`<path d="M230 720 C 300 720 300 760 330 800" stroke="#111317" stroke-width="30" fill="none"/>`;
  const sh=k&&t<T.click+.35?Math.sin(t*90)*6:0;
  o+=`<g transform="translate(${sh},0)">`+placeTip(370,960,.62,24,nozzle({t,trig:k?1-P(t,T.click,.12):1}))+'</g>';
  // fuel stream into the filler while pumping
  if(!k)o+=`<circle cx="372" cy="962" r="${8+3*Math.sin(t*20)}" fill="${FUEL}" opacity=".8" filter="url(#glow2)"/>`;
  // phone in hand, feed scrolling
  const ph=`<g transform="translate(820,1260) rotate(8)"><rect x="-85" y="-150" width="170" height="300" rx="26" fill="#111" stroke="#3A3F48" stroke-width="5"/>
   <g clip-path="inset(0)">${Array.from({length:7},(_,i)=>{const y=-130+((i*80-(k?(T.click*120):t*120))%560+560)%560-100;return y>-140&&y<130?`<rect x="-70" y="${y}" width="140" height="62" rx="10" fill="${['#3B82F6','#F87736','#22C55E','#A855F7'][i%4]}" opacity=".75"/>`:''}).join('')}</g></g>`;
  o+=ph;
  o+=burst(470,690,150*back(P(t,T.click,.25)),k?1-P(t,T.click+1.4,.4):0,CFG.clickWord);
  if(k&&t<T.click+.12)document.getElementById('flash').style.opacity=.35;
  return {svg:o}}
function s1(t){ // no wire, no sensor, no battery: x-ray scan
  const x=KF(t,[[BS[1],-60],[BS[1]+1.1,1060]]);
  let o=placeTip(1010,880,1.25,6,nozzle({t,cut:cl((x-40)/800)}));
  o+=`<rect x="${x-6}" y="420" width="12" height="760" fill="${CYA}" opacity=".85"/><rect x="${x-40}" y="420" width="80" height="760" fill="${CYA}" opacity=".18" filter="url(#glow)"/>`;
  [['plug-fill',TX.wire,T.wire,250],['cpu-fill',TX.sensor,T.sensor,540],['battery-full-fill',TX.battery,T.battery,830]].forEach(([ic,lab,c,cx])=>{
    const a=P(t,c-.1,.25),st=P(t,c+.25,.2);if(a<=0)return;
    o+=`<g transform="translate(${cx},1230) scale(${back(a)})"><circle r="90" fill="${CARD}" stroke="${EDGE}" stroke-width="4"/>${icon(ic,0,-8,96,'#C4CAD2')}${txt(0,70,lab,28,'#C4CAD2')}
      <line x1="-80" y1="80" x2="${lerp(-80,80,st)}" y2="${lerp(80,-80,st)}" stroke="${RED}" stroke-width="16" stroke-linecap="round"/></g>`});
  return {svg:o,head:TX.h1,hp:P(t,BS[1]+.02,.25)}}
function s2(t){ // the tiny hole and the air tube (magnifier)
  const tp=cl((t-T.tube+.2)/Math.max(.4,T.handle-T.tube+.2));
  const nz=nozzle({t,cut:1,holeGlow:P(t,T.hole-.1,.3),tubeP:tp});
  let o=placeTip(940,980,1.05,6,nz);
  const m=P(t,T.hole-.3,.35);
  if(m>0){const cx=720,cy=560,r=190*back(m);
    o+=`<line x1="${cx+120}" y1="${cy+140}" x2="915" y2="968" stroke="${YEL}" stroke-width="5" opacity="${m}"/>`;
    o+=`<clipPath id="mag"><circle cx="${cx}" cy="${cy}" r="${r}"/></clipPath><circle cx="${cx}" cy="${cy}" r="${r+10}" fill="#0B0D10" stroke="${YEL}" stroke-width="10"/>`;
    o+=`<g clip-path="url(#mag)">${placeAt(cx,cy,3.2,HOLE[0],HOLE[1]+10,nz)}</g>`;
    o+=chip(cx,cy+r+60,TX.hole,YEL,'#1E293B',42,m,back(m))}
  o+=chip(330,700,TX.tube,'#0F766E','#fff',40,P(t,T.tube,.25),back(P(t,T.tube,.3)));
  return {svg:o,head:TX.h2,hp:P(t,BS[2]+.02,.25)}}
function s3(t){ // fuel rushes, pulls air in, like a straw
  const sp=P(t,T.straw-.2,.35);
  let o=placeTip(960,lerp(940,1150,eo(sp)),lerp(1.05,.95,eo(sp)),6,nozzle({t,cut:1,flow:P(t,BS[3],.3),bubbles:P(t,T.air-.2,.3),tubeP:1,holeGlow:.6}));
  o+=chip(300,lerp(1180,1340,eo(sp)),TX.fuel,FUEL,'#1E293B',38,P(t,T.rushes,.25));
  o+=chip(760,lerp(820,1030,eo(sp)),TX.venturi,'#334155','#fff',34,P(t,T.rushes+.4,.25));
  if(sp>0){ // straw panel
    o+=`<g opacity="${sp}" transform="translate(540,${lerp(420,560,eo(sp))})">
      <path d="M-120 -120 L-100 170 Q-98 190 -78 190 L78 190 Q98 190 100 170 L120 -120 Z" fill="url(#glass)" stroke="#C4CAD2" stroke-width="5"/>
      <path d="M-112 -10 L-104 170 Q-102 184 -84 184 L84 184 Q102 184 104 170 L112 -10 Z" fill="#F97316" opacity=".8"/>
      <path d="M40 160 L110 -250" stroke="#F1F5F9" stroke-width="24" stroke-linecap="round"/><path d="M40 160 L110 -250" stroke="#F97316" stroke-width="12" stroke-dasharray="20 22" stroke-dashoffset="${t*200}"/>
      ${chip(-250,-160,TX.straw,'#334155','#fff',36,1)}</g>`;
    o+=`<line x1="80" y1="${lerp(720,880,eo(sp))}" x2="1000" y2="${lerp(720,880,eo(sp))}" stroke="${EDGE}" stroke-width="4" stroke-dasharray="12 10" opacity="${sp}"/>`}
  return {svg:o,head:TX.h3,hp:P(t,BS[3]+.02,.25)}}
function s4(t){ // the tank fills and covers the hole
  const lvl=KF(t,[[BS[4],1230],[T.covers,905],[END[4],890]]), covered=t>=T.covers;
  let o=`<rect x="150" y="620" width="780" height="640" rx="40" fill="#14171C" stroke="#4B525C" stroke-width="6"/>`;
  let wave='M150 '+lvl;for(let x=150;x<=930;x+=20)wave+=` L${x} ${lvl+Math.sin(x/40+t*6)*6}`;wave+=' L930 1260 L150 1260 Z';
  o+=`<clipPath id="tank"><rect x="150" y="620" width="780" height="640" rx="40"/></clipPath><g clip-path="url(#tank)"><path d="${wave}" fill="url(#fuelg)" opacity=".9"/></g>`;
  o+=`<path d="M330 650 L170 505" stroke="#2B2F36" stroke-width="96" stroke-linecap="round"/><path d="M330 650 L170 505" stroke="#14171C" stroke-width="72"/><rect x="250" y="612" width="130" height="16" fill="#14171C"/>`;
  o+=placeTip(560,860,.9,32,nozzle({t,cut:1,flow:1,bubbles:covered?0:1,tubeP:1,holeGlow:covered?0:.7}));
  o+=chip(540,1330,TX.airb,RED,'#fff',50,P(t,T.noair-.1,.2),back(P(t,T.noair-.1,.3)));
  return {svg:o,head:TX.h4,hp:P(t,BS[4]+.02,.25)}}
function s5(t){ // inside the handle: suction, diaphragm, latch, click
  const d=P(t,T.diaphragm-.1,.5),la=P(t,T.latch-.05,.25),v=P(t,T.click2-.05,.12);
  let o=placeAt(560,840,2.3,CHAMBER[0]+40,CHAMBER[1]+20,nozzle({t,cut:1,flow:1-v,tubeP:1,dia:d,latch:la,valve:v,trig:1-v}));
  // suction gauge
  const g=cl(P(t,T.suction-.2,1.2)*.9+d*.1); o+=`<g transform="translate(870,470)"><circle r="92" fill="${CARD}" stroke="${EDGE}" stroke-width="5"/><path d="M-66 30 A72 72 0 1 1 66 30" stroke="#4B525C" stroke-width="12" fill="none"/>
    <path d="M42 50 A72 72 0 0 0 66 30" stroke="${RED}" stroke-width="12" fill="none"/><line x1="0" y1="0" x2="${Math.cos(Math.PI*(.85+1.3*g))*66}" y2="${Math.sin(Math.PI*(.85+1.3*g))*66}" stroke="${YEL}" stroke-width="8" stroke-linecap="round"/><circle r="10" fill="${YEL}"/></g>`;
  o+=chip(330,470,TX.dia,ORG,'#fff',38,P(t,T.diaphragm,.25),back(P(t,T.diaphragm,.3)));
  o+=chip(260,1180,TX.latch,YEL,'#1E293B',38,P(t,T.latch,.25),back(P(t,T.latch,.3)));
  o+=burst(780,1160,140*back(P(t,T.click2,.25)),t>=T.click2?1-P(t,T.click2+1.2,.4):0,CFG.clickWord);
  if(t>=T.click2&&t<T.click2+.1)document.getElementById('flash').style.opacity=.3;
  return {svg:o,head:TX.h5,hp:P(t,BS[5]+.02,.25)}}
function s6(t){ // one hole + air ... patent filed in 1937
  const pc=Math.min(T.patent,T.year)-.3, p=P(t,pc,.5);
  let o=placeTip(lerp(940,900,eo(p)),lerp(860,620,eo(p)),lerp(1.05,.7,eo(p)),6,nozzle({t,cut:0,holeGlow:1}));
  o+=chip(540,lerp(1200,850,eo(p)),TX.onehole,YEL,'#1E293B',44,P(t,T.tinyhole-.1,.25)*(1-p*.0),back(P(t,T.tinyhole-.1,.3)));
  if(p>0){o+=`<g transform="translate(540,${lerp(1900,1060,eo(p))}) rotate(-4)" filter="url(#sh)"><rect x="-300" y="-300" width="600" height="560" fill="url(#paper)"/>
    ${txt(0,-240,'UNITED STATES PATENT',26,'#5B4636',1,'middle','Pop')}${txt(0,-200,TX.patent,34,'#3B2A1E',1,'middle','Pop')}
    <g filter="url(#sepia)" opacity=".85">${placeTip(230,-20,.5,6,nozzle({t:0,cut:1,tubeP:1}))}</g>
    ${txt(0,200,TX.patentSub,26,'#5B4636',1,'middle','Pop')}${txt(250,240,TX.illus,16,'#8A7560',1,'end','Pop')}</g>`;
    const s=P(t,T.year,.2); if(s>0)o+=`<g transform="translate(790,1180) rotate(-14) scale(${lerp(1.6,1,eo(s))})" opacity="${s}"><circle r="105" fill="none" stroke="${RED}" stroke-width="12"/>${txt(0,22,'1937',66,RED,1,'middle','Pop')}</g>`}
  return {svg:o,head:TX.h6,hp:P(t,BS[6]+.02,.25)}}
function s7(t){ // the round-figure / top-off habit floods the vapor filter
  const r=P(t,T.round-.1,1.0), val=lerp(CFG.meter[0],CFG.meter[1],eo(r));
  let o=`<g transform="translate(540,560)"><rect x="-300" y="-140" width="600" height="250" rx="26" fill="#0B0D10" stroke="#4B525C" stroke-width="6"/>${txt(0,30,money(val),130,r>=1?RED:'#7CFFB2',1,'middle','Pop')}${txt(0,90,TX.illus,18,MUT,.8,'middle','Pop')}</g>`;
  // car tank -> pipe -> charcoal canister
  const f=P(t,T.stop,1.0), red=P(t,T.filter-.1,.3);
  o+=`<rect x="140" y="900" width="360" height="300" rx="34" fill="#14171C" stroke="#4B525C" stroke-width="6"/><rect x="146" y="${lerp(980,912,f)}" width="348" height="${lerp(214,282,f)}" rx="28" fill="url(#fuelg)" opacity=".9"/>`;
  o+=`<path d="M440 905 L440 820 L780 820 L780 930" stroke="#4B525C" stroke-width="30" fill="none"/>`;
  if(f>0){const L=560;o+=`<path d="M440 905 L440 820 L780 820 L780 930" stroke="${FUEL}" stroke-width="16" fill="none" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-f)}"/>`}
  o+=`<g transform="translate(780,1060)"><rect x="-130" y="-130" width="260" height="260" rx="40" fill="${red>0?`rgba(239,68,68,${.25+.5*red})`:'#2B2F36'}" stroke="${red>0?RED:'#5F6873'}" stroke-width="6"/>`;
  for(let k=0;k<16;k++)o+=`<circle cx="${-75+(k%4)*50}" cy="${-75+Math.floor(k/4)*50}" r="12" fill="#0A0B0D"/>`;
  o+=`</g>`+chip(780,1250,TX.filter,red>0?RED:'#334155','#fff',36,P(t,T.stop,.3));
  o+=chip(540,1360,TX.stop,GRN,'#06260F',48,P(t,T.filter+.4,.25),back(P(t,T.filter+.4,.3)));
  if(r>=1)o+=icon('x-bold',540,560,260,RED,`opacity="${.85*P(t,T.round+.9,.2)}"`);
  return {svg:o,head:TX.h7,hp:P(t,BS[7]+.02,.25)}}
function s8(t){ // like + subscribe outro
  let o='';const t0=BS[8];
  if(CFG.tamilLogo){o+=`<g transform="translate(540,560) scale(${back(P(t,t0,.4))})"><rect x="-160" y="-110" width="320" height="220" rx="40" fill="#121417" stroke="${EDGE}" stroke-width="5"/>${txt(-50,45,'&lt;/',120,YEL,1,'middle','Pop')}${txt(70,50,'த',130,'#fff')}${txt(140,45,'&gt;',120,YEL,1,'middle','Pop')}</g>`}
  o+=txt(540,CFG.tamilLogo?780:640,TX.chan,64,'#fff',P(t,T.chan-.3,.3));
  const lk=P(t,T.like-.1,.3), lkOn=t>T.like+.25;
  o+=`<g transform="translate(540,960) scale(${back(lk)*(lkOn&&t<T.like+.4?1.1:1)})" opacity="${lk}"><rect x="-230" y="-80" width="460" height="160" rx="80" fill="${lkOn?'#2563EB':'#3A3F48'}"/>${icon('thumbs-up-fill',-110,0,96,'#fff')}${txt(60,28,TX.like,72,'#fff',1,'middle','Pop')}</g>`;
  if(lkOn)o+=burst(760,860,70*back(P(t,T.like+.25,.25)),1-P(t,T.like+1,.4),'+1','#60A5FA');
  const sp=P(t,T.sub-.2,.3), click=T.sub+.6, on=t>click;
  o+=`<g transform="translate(540,1180) scale(${back(sp)*(on&&t<click+.15?.94:1)})" opacity="${sp}"><rect x="-380" y="-80" width="760" height="160" rx="80" fill="${on?'#4B525C':'#E11D48'}"/>
    ${txt(on?10:50,26,on?TX.subscribed:TX.subscribe,on?62:72,'#fff',1,'middle','Pop')}${on?icon('check-bold',-290,0,64,'#fff'):''}
    <g transform="translate(${on?300:-290},0) rotate(${on?18*Math.sin((t-click)*20)*Math.exp(-(t-click)*2):0})">${icon('bell-fill',0,0,80,'#fff')}</g></g>`;
  const cp=eio(P(t,T.sub-.1,click-T.sub+.05)); o+=`<g transform="translate(${lerp(940,600,cp)},${lerp(1500,1220,cp)}) scale(${t>click-.05&&t<click+.12?.85:1})">${icon('cursor-fill',30,40,110,'#fff')}</g>`;
  return {svg:o}}
const SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8];

function capHTML(t){const c=CH.find(c=>t>=c.t0&&t<c.t1);if(!c)return '';let a=-1;c.w.forEach((w,i)=>{if(t>=w.s-.02)a=i});return c.w.map((w,i)=>`<span class="${i==a?'on':''}">${w.w}</span>`).join(' ')}
const sv=document.getElementById('sv'),st=document.getElementById('stage'),hd=document.getElementById('head'),cp=document.getElementById('cap'),fl=document.getElementById('flash');
document.getElementById('tag').textContent=TX.illus;
window.render=function(t){fl.style.opacity=0;let k=0;for(let i=0;i<BS.length;i++)if(t>=BS[i]-.12||i==0)k=i;
  const r=SC[k](t),t0=k?BS[k]-.12:0,u=P(t,t0,.28);
  sv.innerHTML=DEFS+r.svg;
  const z=k?lerp(1.12,1,eo(u)):1, bl=k?(1-u)*10:0, dx=k?(1-eo(u))*-90:0;
  st.style.transform=`translateX(${dx}px) scale(${z})`;st.style.filter=bl>.3?`blur(${bl}px)`:'none';
  if(r.head){hd.innerHTML=r.head[0]+'<b>'+r.head[1]+'</b>';hd.style.top='215px';if(hd.scrollWidth>1150&&r.head[0]){hd.innerHTML=r.head[0]+'<br><b>'+r.head[1]+'</b>';hd.style.top='175px'}
    hd.style.opacity=r.hp;const fs=Math.min(1,980/Math.max(1,hd.scrollWidth));hd.style.transform=`scale(${fs*lerp(.8,1,back(r.hp))})`}else hd.style.opacity=0;
  cp.innerHTML=window.COVER?'':capHTML(t);document.getElementById('tag').style.opacity=k==8?0:1};
window.cover=function(){window.COVER=1;render(CUE.hole+.6);hd.style.display='none';cp.innerHTML='';document.getElementById('tag').style.display='none';
  const f=CFG.coverFont, fs=f=='Mont'?170:140;
  sv.innerHTML+=`<text x="540" y="1560" text-anchor="middle" font-family="${f}" font-weight="900" font-size="${fs}" fill="#fff" stroke="#07080a" stroke-width="12" paint-order="stroke">${CFG.cover[0]}</text>
  <text x="540" y="1740" text-anchor="middle" font-family="${f}" font-weight="900" font-size="${fs}" fill="${YEL}" stroke="#07080a" stroke-width="12" paint-order="stroke">${CFG.cover[1]}</text>`};
document.fonts.ready.then(()=>{window.READY=true});
</script></body></html>"""
page_html = HTML.replace('__HF__', C['headFont']).replace('__CF__', C['capFont']).replace('__CS__', str(C['capSize']))
for k, v in {'__CFG__': C, '__CUE__': CUE, '__BS__': BS, '__END__': END, '__CH__': CH, '__IC__': IC, '__DUR__': DUR}.items():
    page_html = page_html.replace(k, json.dumps(v, ensure_ascii=False))
page = D / 'index.html'; page.write_text(page_html); page = page.resolve()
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
c = CUE
S = lambda n, t, v=.5: (n, t, v)
SFX = [S('whoosh', t - .15, .4) for t in BS[1:]]
SFX += [S('hum', .05, .25), S('snap', c['click'], .8), S('impact', c['click'] + .02, .55),
        S('scan', BS[1] + .05, .45), S('pop', c['wire'], .4), S('error', c['wire'] + .25, .3), S('pop', c['sensor'], .4), S('error', c['sensor'] + .25, .3),
        S('pop', c['battery'], .4), S('error', c['battery'] + .25, .3), S('ping', c['hole'], .45), S('scan', c['tube'], .35),
        S('hiss', c['rushes'], .3), S('chirp', c['air'], .35), S('pop', c['straw'], .35), S('hum', c['fills'], .3), S('stamp', c['noair'] - .1, .6),
        S('servo', c['suction'], .35), S('chirp', c['diaphragm'], .35), S('thud', c['latch'], .55), S('snap', c['click2'], .8), S('impact', c['click2'] + .02, .55),
        S('ping', c['tinyhole'], .35), S('whoosh', min(c['patent'], c['year']) - .3, .35), S('stamp', c['year'], .7),
        S('tick', c['round'], .4), S('tick', c['round'] + .3, .4), S('tick', c['round'] + .6, .4), S('error', c['filter'], .5), S('ding', c['filter'] + .4, .35),
        S('pop', c['like'], .45), S('ding', c['like'] + .25, .4), S('pop', c['sub'], .4), S('click', c['sub'] + .6, .7), S('ding', c['sub'] + .65, .45)]
SR = 48000
def load(p):
    rr = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(rr, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + tl['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + tl['music'])[:n] * .10; mix[:len(mu)] += mu
for name, t, v in SFX:
    if not 0 <= t < DUR: continue
    a = load(f'hf/ast01-short/assets/sfx/{name}.wav') * v; i = int(t * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
fade = int(.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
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
