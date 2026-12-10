"""fin01 Short: "What happens in the 2 seconds after you tap your card" (vertical 1080x1920, PROVEN-REMAKE look:
clean studio dark = THEME=charcoal GRID=plain + radial spotlight #2a2f38 -> #07080a + vignette, no grid, no Max).
FINANCE SHORTS rule (owner 2026-12-10): spoken like + subscribe line at the end + animated like/subscribe outro.
Every scene is code-drawn (card, terminal, bank nodes, calendar), timed to the aligned narration words.
Bank screens are generic illustrations: no real bank UI or logo; card networks appear as plain text only.

Reusable for the Tamil version (fin01ta): everything language- or market-specific lives in CONFIGS[<id>]:
  nets      card networks shown as plain-text chips in scene 3 (cue names 'visa', 'master', 'rupay' in that order)
  texts     headings / chips / labels; fonts (capFont, headFont, coverFont)
  cues      name -> [beat, word index, offset s]  (word index into the aligned timeline words)
Usage:
  THEME=charcoal GRID=plain python3 tools/hf_fin01_short.py fin01            # render MP4 -> out/fin01_short.mp4
  STILLS=1.0,6.2 python3 tools/hf_fin01_short.py fin01                       # stills only
  COVER=1 python3 tools/hf_fin01_short.py fin01                              # cover image only
Pipeline before this: audio.py -> align.py -> check_vo.py (PASS). Tamil: tamil_audio.py -> align_ta.py -> check_vo_ta.py,
then fill CONFIGS['fin01ta']['cues'] from src/episodes/fin01ta-short.timeline.json (stills check first)."""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np

EP = sys.argv[1] if len(sys.argv) > 1 else 'fin01'
os.environ.setdefault('THEME', 'charcoal'); os.environ.setdefault('GRID', 'plain')
assert os.environ['THEME'] == 'charcoal' and os.environ['GRID'] == 'plain', 'owner-approved look: THEME=charcoal GRID=plain'

CUES_EN = {
    'tap': [0, 1, 0], 'card': [0, 3, 0], 'two': [0, 6, 0], 'chain': [0, 10, 0],
    'request': [1, 4, 0], 'shops': [1, 7, 0],
    'passes': [2, 2, 0], 'network': [2, 7, 0], 'visa': [2, 9, 0], 'master': [2, 11, 0],
    'finds': [3, 2, 0], 'yourbank': [3, 5, 0], 'balance': [3, 9, 0], 'fraud': [3, 11, 0], 'yes': [3, 15, 0], 'no': [3, 17, 0],
    'chip': [4, 2, 0], 'code': [4, 6, 0], 'copy': [4, 10, 0], 'useless': [4, 15, 0],
    'twist': [5, 2, 0], 'approved': [5, 6, 0], 'nomoney': [5, 7, 0],
    'settles': [6, 4, 0], 'next': [6, 8, 0], 'business': [6, 9, 0], 'beep': [6, 12, 0], 'promise': [6, 15, 0],
    'like': [7, 0, 0], 'subscribe': [7, 2, 0], 'chan': [7, 4, 0], 'decoded': [7, 10, 0],
}
CONFIGS = {
    'fin01': dict(
        timeline='fin01-short', cues=CUES_EN, nets=['VISA', 'MASTERCARD'],
        capFont="'Pop'", headFont="'Mont'", coverFont='Mont', cover='APPROVED?',
        texts=dict(h1=['WHAT HAPPENS IN ', '2 SECONDS?'], h2=['REQUEST → ', "SHOP'S BANK"], h3=['→ CARD ', 'NETWORK'],
                   h4=['YOUR BANK SAYS ', 'YES'], h5=['ONE-TIME ', 'CODE'], h6=["HERE'S THE ", 'TWIST'], h7=['MONEY MOVES ', 'LATER'],
                   h8=['TECH, ', 'DECODED'],
                   tap='TAP', proc='PROCESSING', approved='APPROVED', term='TERMINAL', shop="SHOP'S BANK", net='CARD NETWORK',
                   your='YOUR BANK', request='REQUEST', balance='BALANCE', fraud='FRAUD CHECK', yes='YES', no='NO',
                   code='CODE', copy='COPIED TAP', used='USED', still='NOT MOVED YET', today=['TODAY', ''],
                   nextday=['NEXT', 'BUSINESS DAY'], settle='SETTLEMENT', beep='BEEP', promise='= A PROMISE',
                   like='LIKE', subscribe='SUBSCRIBE', subscribed='SUBSCRIBED', chan='TechDecoded with Max', illus='ILLUSTRATION')),
    # Tamil (fin01ta, owner-approved script 2026-12-10, text in episodes/SCRIPTS_fin.md). Indian example: RuPay joins the
    # network chips (plain text). Cues are Tamil word indexes in src/episodes/fin01ta-short.timeline.json (align_ta.py). Voice: ElevenLabs cloned Orus
    # (Gemini quota ran out and its batch take mis-split, 2026-12-10). Tamil says 'shop's bank' before 'request': cues keep the visual order.
    'fin01ta': dict(
        timeline='fin01ta-short', cues={
            'tap': [0, 2, 0], 'card': [0, 1, 0], 'two': [0, 4, 0], 'chain': [0, 6, 0],
            'request': [1, 0, .4], 'shops': [1, 3, 0],
            'passes': [2, 0, .3], 'network': [2, 2, 0], 'visa': [2, 3, 0], 'master': [2, 4, 0], 'rupay': [2, 5, 0],
            'finds': [3, 0, 0], 'yourbank': [3, 2, 0], 'balance': [3, 6, 0], 'fraud': [3, 7, 0], 'yes': [3, 10, 0], 'no': [3, 12, 0],
            'chip': [4, 2, 0], 'code': [4, 7, 0], 'copy': [4, 12, 0], 'useless': [4, 17, 0],
            'twist': [5, 2, 0], 'approved': [5, 4, 0], 'nomoney': [5, 6, 0],
            'settles': [6, 1, 0], 'next': [6, 3, 0], 'business': [6, 4, 0], 'beep': [6, 9, 0], 'promise': [6, 11, 0],
            'like': [7, 1, 0], 'subscribe': [7, 9, 0], 'chan': [7, 7, 0], 'decoded': [7, 9, 0]}, nets=['VISA', 'MASTERCARD', 'RUPAY'],
        capFont="'Cat'", headFont="'Cat'", coverFont='Cat', capWords=2, capChars=99, capSize=80, cover='APPROVED?',
        texts=dict(h1=['2 second-ல ', 'என்ன நடக்குது?'], h2=['REQUEST → ', 'கடையோட BANK'], h3=['→ CARD ', 'NETWORK'],
                   h4=['உங்க BANK: ', 'YES'], h5=['ஒவ்வொரு தடவையும் ', 'புது CODE'], h6=['இதுல ஒரு ', 'TWIST'],
                   h7=['பணம் போறது ', 'அடுத்த நாள்'], h8=['இன்னும் டெக் ', 'கதைகள்'],
                   tap='TAP', proc='PROCESSING', approved='APPROVED', term='MACHINE', shop='கடையோட BANK', net='CARD NETWORK',
                   your='உங்க BANK', request='REQUEST', balance='BALANCE', fraud='FRAUD CHECK', yes='YES', no='NO',
                   code='CODE', copy='COPY', used='USED', still='இன்னும் நகரல', today=['இன்று', ''],
                   nextday=['அடுத்த', 'வேலை நாள்'], settle='SETTLEMENT', beep='BEEP', promise='= வாக்குறுதி',
                   like='LIKE', subscribe='சப்ஸ்க்ரைப்', subscribed='SUBSCRIBED', chan='TechDecoded தமிழ்', illus='ILLUSTRATION')),
}
C = CONFIGS[EP]
assert C['cues'], f'{EP}: cues not filled in yet (see CONFIGS)'
ROOT = Path(__file__).resolve().parent.parent; os.chdir(ROOT)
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
IC = {k: ICONS[k]['body'] for k in ['bank-fill', 'globe-hemisphere-west-fill', 'storefront-fill', 'wallet-fill', 'shield-check-fill',
                                    'check-circle-fill', 'x-circle-fill', 'check-bold', 'timer-fill', 'speaker-high-fill',
                                    'thumbs-up-fill', 'bell-fill', 'cursor-fill']}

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
function KF(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],eio((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]}
const icon=(n,x,y,sz,fill,extra='')=>`<g transform="translate(${x-sz/2},${y-sz/2}) scale(${sz/256})" fill="${fill}" ${extra}>${IC[n].replace(/currentColor/g,fill)}</g>`;
const GRN='#22C55E', ORG='#F87736', RED='#EF4444', YEL='#FBBF24', MUT='#9AA3AF', CARD='#23262C', EDGE='#33373F', BLU='#3B82F6';
const DEFS=`<defs>
<linearGradient id="brass" x1="0" x2="1"><stop offset="0" stop-color="#8A6A2A"/><stop offset=".45" stop-color="#F2D488"/><stop offset="1" stop-color="#A9843A"/></linearGradient>
<linearGradient id="cardg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563EB"/><stop offset=".55" stop-color="#4F46E5"/><stop offset="1" stop-color="#7C3AED"/></linearGradient>
<linearGradient id="bill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4ADE80"/><stop offset="1" stop-color="#15803D"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".55"/></filter>
</defs>`;
const MC=document.createElement('canvas').getContext('2d');
const chip=(x,y,txt,bg,fg,sz=40,a=1,sc=1,extra='')=>{if(a<=0)return '';MC.font=`900 ${sz}px Cat`;const w=MC.measureText(txt).width+48;return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${a}"><rect x="${-w/2}" y="${-sz*.8}" width="${w}" height="${sz*1.6}" rx="${sz*.4}" fill="${bg}" ${extra}/><text x="0" y="${sz*.36}" text-anchor="middle" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fg}">${txt}</text></g>`};
const txt=(x,y,t,sz,fill,a=1,anchor='middle')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fill}" opacity="${a}">${t}</text>`;
function spark(x,y,r,a,col=YEL){if(a<=0)return '';let o=`<g opacity="${a}"><circle cx="${x}" cy="${y}" r="${r*.5}" fill="${col}" filter="url(#glow)"/>`;
  for(let k=0;k<8;k++){const an=k*Math.PI/4+.3;o+=`<line x1="${x+Math.cos(an)*r*.35}" y1="${y+Math.sin(an)*r*.35}" x2="${x+Math.cos(an)*r}" y2="${y+Math.sin(an)*r}" stroke="${col}" stroke-width="7" stroke-linecap="round"/>`}
  return o+'</g>'}
const waves=(x,y,s,col,a=1)=>{let o=`<g opacity="${a}">`;for(let k=0;k<3;k++){const r=(12+k*13)*s;o+=`<path d="M${x+k*12*s} ${y-r} A ${r} ${r} 0 0 1 ${x+k*12*s} ${y+r}" stroke="${col}" stroke-width="${5*s}" fill="none" stroke-linecap="round"/>`}return o+'</g>'};
function rings(x,y,t0,t,col=BLU){let o='';for(let k=0;k<3;k++){const u=(t-t0-k*.22)/.9;if(u<=0||u>=1)continue;o+=`<circle cx="${x}" cy="${y}" r="${lerp(40,300,eo(u))}" fill="none" stroke="${col}" stroke-width="${lerp(14,3,u)}" opacity="${(1-u)*.9}"/>`}return o}

// ---------------------------------------------------------------- objects
// generic payment card (no bank, no network logo): local size 428x270, chip at (-131,-20)
function card(cx,cy,s,rot=0,o={}){let r=`<g transform="translate(${cx},${cy}) rotate(${rot}) scale(${s})" filter="url(#sh)" opacity="${o.a??1}">`;
  r+=`<rect x="-214" y="-135" width="428" height="270" rx="22" fill="url(#cardg)" stroke="rgba(255,255,255,.3)" stroke-width="2"/>`;
  r+=`<path d="M-214 50 Q0 -30 214 20 L214 113 Q214 135 192 135 L-192 135 Q-214 135 -214 113 Z" fill="rgba(255,255,255,.08)"/>`;
  if(o.chipGlow>0)r+=`<rect x="-185" y="-65" width="108" height="90" rx="18" fill="${YEL}" opacity="${o.chipGlow*.8}" filter="url(#glow2)"/>`;
  r+=`<rect x="-170" y="-50" width="78" height="60" rx="10" fill="url(#brass)" stroke="#6b5420" stroke-width="2"/>`;
  r+=`<path d="M-170 -30 h26 M-118 -30 h26 M-170 -10 h26 M-118 -10 h26 M-144 -50 v60 M-118 -50 v60" stroke="#6b5420" stroke-width="2.5" fill="none"/>`;
  r+=waves(130,-78,1,'#fff',.9);
  r+=txt(-170,92,'•••• •••• •••• 4821',30,'rgba(255,255,255,.92)',1,'start');
  return r+'</g>'}
// card terminal: local 300x520; screen 'tap' | 'proc' | 'ok'
function terminal(cx,cy,s,screen,t,glow=0){let r=`<g transform="translate(${cx},${cy}) scale(${s})" filter="url(#sh)">`;
  r+=`<rect x="-150" y="-260" width="300" height="520" rx="44" fill="#1B1E24" stroke="#4A505A" stroke-width="4"/>`;
  const bg=screen==='ok'?'#15803D':'#0E2A3F';
  if(glow>0)r+=`<rect x="-130" y="-235" width="260" height="210" rx="20" fill="${screen==='ok'?GRN:BLU}" opacity="${glow*.7}" filter="url(#glow)"/>`;
  r+=`<rect x="-120" y="-225" width="240" height="190" rx="16" fill="${bg}" stroke="#000" stroke-width="2"/>`;
  if(screen==='tap'){r+=waves(-25,-150,1.3,'#7DD3FC',1)+txt(0,-62,TX.tap,34,'#E0F2FE')}
  else if(screen==='proc'){for(let k=0;k<3;k++){const on=Math.floor(t*6)%3===k;r+=`<circle cx="${-40+k*40}" cy="-145" r="14" fill="${on?'#7DD3FC':'#1E4D6B'}"/>`}r+=txt(0,-70,TX.proc,26,'#BAE6FD')}
  else{r+=icon('check-circle-fill',0,-150,84,'#fff')+txt(0,-62,TX.approved,32,'#fff')}
  const kc=['#2C313A','#2C313A','#2C313A'];
  for(let row=0;row<4;row++)for(let col=0;col<3;col++){const last=row===3;const f=last?['#B91C1C','#CA8A04','#15803D'][col]:'#2C313A';
    r+=`<rect x="${-110+col*80}" y="${0+row*62}" width="60" height="44" rx="10" fill="${f}"/>`}
  return r+'</g>'}
// diagram node (bank / network / terminal)
function node(x,y,ic,label,a=1,hl=0,sc=1){if(a<=0)return '';let o=`<g transform="translate(${x},${y}) scale(${sc*lerp(.6,1,back(a))})" opacity="${cl(a*1.5)}">`;
  if(hl>0)o+=`<rect x="-160" y="-118" width="320" height="236" rx="36" fill="${YEL}" opacity="${hl*.35}" filter="url(#glow)"/>`;
  o+=`<rect x="-150" y="-108" width="300" height="216" rx="30" fill="${CARD}" stroke="${hl>0?YEL:EDGE}" stroke-width="${hl>0?6:3}" filter="url(#sh)"/>`;
  o+=icon(ic,0,-22,104,'#fff')+txt(0,76,label,label.length>11?28:34,'#fff');
  return o+'</g>'}
function arrow(x1,y1,x2,y2,u,col=MUT,t=0){if(u<=0)return '';const xe=lerp(x1,x2,eo(u)),ye=lerp(y1,y2,eo(u)),an=Math.atan2(y2-y1,x2-x1);
  let o=`<line x1="${x1}" y1="${y1}" x2="${xe}" y2="${ye}" stroke="${col}" stroke-width="8" stroke-linecap="round" stroke-dasharray="18 14" stroke-dashoffset="${-t*90}"/>`;
  const h=26;o+=`<path d="M${xe} ${ye} L${xe-h*Math.cos(an-.5)} ${ye-h*Math.sin(an-.5)} M${xe} ${ye} L${xe-h*Math.cos(an+.5)} ${ye-h*Math.sin(an+.5)}" stroke="${col}" stroke-width="8" stroke-linecap="round" fill="none"/>`;
  return o}
function bills(x,y,s,a=1){let o=`<g transform="translate(${x},${y}) scale(${s})" opacity="${a}">`;for(let k=0;k<4;k++)o+=`<g transform="translate(${k*4},${-k*16})"><rect x="-110" y="-50" width="220" height="100" rx="12" fill="url(#bill)" stroke="#BBF7D0" stroke-width="3"/><circle cx="0" cy="0" r="28" fill="none" stroke="#DCFCE7" stroke-width="5"/><rect x="-95" y="-36" width="190" height="72" rx="8" fill="none" stroke="#DCFCE7" stroke-width="2" opacity=".6"/></g>`;return o+'</g>'}
const bill1=(x,y,s,a=1)=>`<g transform="translate(${x},${y}) scale(${s})" opacity="${a}"><rect x="-110" y="-50" width="220" height="100" rx="12" fill="url(#bill)" stroke="#BBF7D0" stroke-width="3"/><circle cx="0" cy="0" r="28" fill="none" stroke="#DCFCE7" stroke-width="5"/></g>`;

// ---------------------------------------------------------------- scenes
const T=CUE;
function s1(t){ // the tap: card hits the terminal in frame 1, pulses leave, 2-second timer, chain of banks
  const tapT=Math.min(T.tap,.35);
  let o=terminal(540,960,1.15,t<tapT+.15?'tap':'proc',t,P(t,tapT,.1)*(1-P(t,tapT+.5,.6)));
  o+=rings(540,800,tapT,t)+rings(540,800,tapT+1.0,t);
  const cx=KF(t,[[0,830],[tapT,585],[tapT+.45,740],[BS[1],760]]),cy=KF(t,[[0,470],[tapT,720],[tapT+.45,660],[BS[1],650]]),rot=KF(t,[[0,-30],[tapT,-10],[tapT+.45,-18]]);
  o+=card(cx,cy,.95,rot);
  o+=spark(560,760,80*back(P(t,tapT,.3)),1-P(t,tapT+.25,.4),'#7DD3FC');
  const u=P(t,T.two-.05,1.3);
  if(t>=T.two-.05){o+=`<g transform="translate(540,450) scale(${back(P(t,T.two-.05,.3))})"><rect x="-150" y="-55" width="300" height="110" rx="55" fill="${CARD}" stroke="${YEL}" stroke-width="4"/>`+icon('timer-fill',-85,0,64,YEL)+txt(30,22,(2*eo(u)).toFixed(1)+' s',58,'#fff')+'</g>'}
  const xs=[200,427,654,880],ics=['storefront-fill','bank-fill','globe-hemisphere-west-fill','bank-fill'];
  xs.forEach((x,k)=>{const a=P(t,T.chain+k*.15,.25);if(a<=0)return;
    if(k)o+=`<line x1="${xs[k-1]+58}" y1="1370" x2="${x-58}" y2="1370" stroke="${YEL}" stroke-width="7" stroke-dasharray="12 10" stroke-dashoffset="${-t*80}" opacity="${a}"/>`;
    o+=`<g transform="translate(${x},1370) scale(${back(a)})"><circle r="56" fill="${CARD}" stroke="${YEL}" stroke-width="4"/>${icon(ics[k],0,0,62,'#fff')}</g>`});
  return {svg:o,head:t>=T.two-.1?TX.h1:null,hp:P(t,T.two-.1,.3)}}
// shared payment-flow diagram for lines 2-4: terminal -> shop's bank -> card network -> your bank
function flow(t,k){
  const up=k>=3?eio(P(t,BS[3]-.1,.6))*230:0, dim=k>=3?lerp(1,.35,eio(P(t,BS[3],.6))):1;
  const Y=v=>v-up; let o='';
  // top row
  o+=`<g opacity="${dim}">`+terminal(250,Y(620),.48,'proc',t)+txt(250,Y(790),TX.term,30,MUT);
  o+=arrow(400,Y(620),640,Y(620),P(t,T.request-.1,.5),k==1?YEL:MUT,t);
  o+=node(810,Y(620),'bank-fill',TX.shop,P(t,T.shops-.2,.3),k==1?P(t,T.shops-.2,.3):0)+'</g>';
  if(k==1){const u=eio(P(t,T.request,T.shops-T.request));if(u<1)o+=chip(lerp(380,640,u),Y(560),TX.request,YEL,'#1E293B',30,P(t,T.request-.1,.2))}
  // network
  if(k>=2){o+=arrow(760,Y(735),640,Y(860),P(t,T.passes-.1,.5),k==2?YEL:MUT,t);
    o+=node(540,Y(970),'globe-hemisphere-west-fill',TX.net,P(t,T.network-.2,.3),k==2?P(t,T.network-.2,.3):0);
    if(k==2){const u=eio(P(t,T.passes,T.network-T.passes));if(u<1)o+=chip(lerp(760,640,u),lerp(Y(735),Y(860),u)-40,TX.request,YEL,'#1E293B',30,P(t,T.passes-.1,.2))}
    const nc=['visa','master','rupay'];CFG.nets.forEach((n,i)=>{const a=P(t,T[nc[i]]-.1,.25);o+=chip(k>=3?195:200,Y(900+i*92),n,'#E5E7EB','#111827',34,a*(k>=3?.5:1),back(a))})}
  // your bank + checks
  if(k>=3){o+=arrow(540,Y(1090),540,Y(1205),P(t,T.finds-.1,.4),YEL,t);
    o+=node(540,Y(1320),'bank-fill',TX.your,P(t,T.yourbank-.2,.3),P(t,T.yourbank-.2,.3));
    for(const [x,ic,lab,c] of [[195,'wallet-fill',TX.balance,T.balance],[885,'shield-check-fill',TX.fraud,T.fraud]]){const a=P(t,c-.15,.25);if(a<=0)continue;
      o+=`<g transform="translate(${x},${Y(1320)}) scale(${back(a)})"><rect x="-120" y="-90" width="240" height="180" rx="26" fill="${CARD}" stroke="${EDGE}" stroke-width="3"/>${icon(ic,0,-18,80,'#fff')}${txt(0,62,lab,lab.length>9?24:30,MUT)}</g>`;
      const ok=P(t,c+.35,.2);o+=icon('check-circle-fill',x+95,Y(1240),70*back(ok),GRN,`opacity="${ok}"`)}
    const y=Y(1555),ya=P(t,T.yes-.05,.2);
    o+=`<g opacity="${P(t,T.balance,.3)}"><rect x="290" y="${y-60}" width="500" height="120" rx="60" fill="#1A1D22" stroke="${EDGE}" stroke-width="3"/>`;
    o+=`<rect x="${300}" y="${y-50}" width="240" height="100" rx="50" fill="${ya>0?GRN:'#2C313A'}" opacity="${ya>0?1:.6}"/>`+txt(420,y+20,TX.yes,56,ya>0?'#06260F':MUT);
    o+=txt(660,y+20,TX.no,56,'#4B525C')+'</g>';
    o+=spark(420,y,110*back(ya),ya*(1-P(t,T.yes+.4,.5)),GRN)}
  return o}
function s2(t){return {svg:flow(t,1),head:TX.h2,hp:P(t,BS[1]+.02,.25)}}
function s3(t){return {svg:flow(t,2),head:TX.h3,hp:P(t,BS[2]+.02,.25)}}
function s4(t){return {svg:flow(t,3),head:t>=T.yes-.1?TX.h4:null,hp:P(t,T.yes-.1,.25)}}
function s5(t){ // chip close-up: one-time code; a copied tap is refused as USED
  const g=P(t,T.chip-.1,.3)*(.7+.3*Math.sin(t*10));
  let o=card(640,930,1.9,-4,{chipGlow:g});
  const ca=P(t,T.code-.1,.2),cx=540,cy=560;
  const HEX='0123456789ABCDEF',scr=t<T.code+.45;let code='8F3A·1C9E';
  if(scr)code=code.split('').map((c,i)=>c==='·'?c:HEX[Math.floor((t*37+i*7)*3)%16]).join('');
  if(ca>0){o+=`<line x1="${cx-120}" y1="${cy+60}" x2="395" y2="860" stroke="${YEL}" stroke-width="6" stroke-dasharray="10 9" opacity="${ca}"/>`;
    o+=chip(cx,cy,TX.code+'  '+code,YEL,'#1E293B',56,ca,back(P(t,T.code-.1,.35)));
    o+=icon('check-circle-fill',cx+330,cy-60,70,GRN,`opacity="${P(t,T.code+.5,.2)}"`)}
  const cp=P(t,T.copy-.1,.3),y2=1330;
  if(cp>0){o+=`<g opacity="${cp}" transform="translate(${lerp(140,0,eo(cp))},0)">`+txt(540,y2-82,TX.copy,34,MUT);
    o+=chip(540,y2,TX.code+'  8F3A·1C9E','#2C313A','#C4CAD2',50,1,1,'stroke="#C4CAD2" stroke-width="3" stroke-dasharray="12 9"')+'</g>'}
  const us=P(t,T.useless-.1,.15);
  if(us>0){o+=`<g transform="translate(560,${y2}) rotate(-9) scale(${lerp(1.6,1,eo(us))})" opacity="${us}"><rect x="-150" y="-62" width="300" height="124" rx="16" fill="none" stroke="${RED}" stroke-width="10"/><text x="0" y="30" text-anchor="middle" font-family="Cat" font-weight="900" font-size="84" fill="${RED}">${TX.used}</text></g>`;
    o+=icon('x-circle-fill',180,y2,90*back(P(t,T.useless,.3)),RED,`opacity="${us}"`)}
  return {svg:o,head:TX.h5,hp:P(t,BS[4]+.02,.25)}}
function s6(t){ // twist: APPROVED on screen, the money has not moved
  const ok=t>=T.approved-.1;
  let o=terminal(300,950,1.12,ok?'ok':'proc',t,ok?(.6+.4*Math.sin(t*6))*P(t,T.approved-.1,.2):0);
  o+=`<rect x="610" y="640" width="380" height="560" rx="34" fill="${CARD}" stroke="${EDGE}" stroke-width="3" filter="url(#sh)"/>`+icon('bank-fill',800,750,120,'#fff')+txt(800,860,TX.your,36,'#fff');
  const nm=P(t,T.nomoney-.1,.25);
  o+=bills(800,1060,.95+.03*nm*Math.sin(t*18)*(1-P(t,T.nomoney+.5,.3)));
  if(nm>0){o+=`<circle cx="800" cy="1040" r="170" fill="none" stroke="${YEL}" stroke-width="7" stroke-dasharray="${lerp(0,1070,eo(nm))} 1100" transform="rotate(-90 800 1040)"/>`;
    o+=chip(800,1275,TX.still,YEL,'#1E293B',36,nm,back(nm))}
  if(ok)o+=spark(300,780,120*back(P(t,T.approved-.1,.3)),1-P(t,T.approved+.3,.5),GRN);
  return {svg:o,head:t>=T.twist-.15?TX.h6:null,hp:P(t,T.twist-.15,.25)}}
function s7(t){ // settlement later: calendar flips to the next business day, the money moves, the beep = a promise
  const fl=T.next-.1,f=P(t,fl,.35),sy=Math.abs(Math.cos(f*Math.PI)),after=f>=.5;
  const lab=after?TX.nextday:TX.today;
  let o=`<g transform="translate(540,600) scale(1,${Math.max(.02,sy)})" filter="url(#sh)"><rect x="-200" y="-150" width="400" height="300" rx="30" fill="#F3F1EC"/><path d="M-200 -90 L-200 -120 Q-200 -150 -170 -150 L170 -150 Q200 -150 200 -120 L200 -90 Z" fill="${RED}"/>`;
  o+=`<rect x="-120" y="-178" width="22" height="58" rx="11" fill="#4B525C"/><rect x="98" y="-178" width="22" height="58" rx="11" fill="#4B525C"/>`;
  o+=lab[1]?txt(0,20,lab[0],64,'#1E293B')+txt(0,92,lab[1],40,'#1E293B'):txt(0,50,lab[0],72,'#1E293B');
  o+='</g>';
  if(after)o+=chip(800,440,'+1',GRN,'#06260F',44,P(t,fl+.2,.2),back(P(t,fl+.2,.3)));
  const ya=1010;
  o+=node(220,ya,'bank-fill',TX.your,P(t,BS[6]+.05,.3),0,.78)+node(860,ya,'bank-fill',TX.shop,P(t,BS[6]+.15,.3),0,.78);
  const sa=P(t,T.settles-.1,.3);o+=arrow(360,ya,720,ya,sa,MUT,t)+chip(540,ya-80,TX.settle,'#2C313A','#E5E7EB',30,sa);
  const m0=T.business+.15;
  for(let k=0;k<4;k++){const u=eio(P(t,m0+k*.16,.75));if(t<m0+k*.16){o+=bill1(220+k*4,ya+150-k*14,.5);continue}
    o+=bill1(lerp(220,860,u),ya+150-k*14-Math.sin(u*Math.PI)*120,.5)}
  const ba=P(t,T.beep-.1,.25);
  if(ba>0){o+=`<g transform="translate(330,1320) scale(${back(ba)})"><circle r="74" fill="${CARD}" stroke="${BLU}" stroke-width="5"/>${icon('speaker-high-fill',0,0,84,'#fff')}</g>`+waves(420,1320,1.6,BLU,ba*(.5+.5*Math.sin(t*14)))+txt(330,1440,TX.beep,34,'#BAE6FD',ba)}
  const pa=P(t,T.promise-.1,.2);o+=chip(700,1320,TX.promise,YEL,'#1E293B',50,pa,back(P(t,T.promise-.1,.35)));
  return {svg:o,head:TX.h7,hp:P(t,BS[6]+.02,.25)}}
function s8(t){ // outro: like + subscribe (owner 2026-12-10)
  const t0=BS[7];let o='';
  o+=txt(540,560,TX.chan,60,'#fff',P(t,T.chan-.2,.3));
  const la=P(t,t0,.3),lc=T.like+.45,liked=t>lc;
  o+=`<g transform="translate(540,830) scale(${back(la)*(t>lc&&t<lc+.15?.9:1)})"><circle r="130" fill="${liked?BLU:CARD}" stroke="${liked?'#93C5FD':EDGE}" stroke-width="6" filter="url(#sh)"/>${icon('thumbs-up-fill',0,-8,140,'#fff')}</g>`;
  o+=txt(540,1020,TX.like,44,liked?'#93C5FD':MUT,la);
  if(liked)o+=spark(540,830,190*back(P(t,lc,.3)),1-P(t,lc+.3,.4),'#93C5FD');
  const sa=P(t,T.subscribe-.15,.3),sc=T.subscribe+.6,on=t>sc;
  o+=`<g transform="translate(540,1220) scale(${back(sa)*(t>sc&&t<sc+.15?.94:1)})" opacity="${cl(sa*2)}"><rect x="-380" y="-80" width="760" height="160" rx="80" fill="${on?'#4B525C':'#E11D48'}" filter="url(#sh)"/>`;
  o+=`<text x="${on?30:40}" y="26" text-anchor="middle" font-family="Cat" font-weight="900" font-size="${on?58:66}" fill="#fff">${on?TX.subscribed:TX.subscribe}</text>`;
  const br=on?18*Math.sin((t-sc)*20)*Math.exp(-(t-sc)*2):0;
  o+=on?icon('check-bold',-300,0,64,'#fff'):'';o+=`<g transform="translate(${on?310:-300},0) rotate(${br})">${icon('bell-fill',0,0,76,'#fff')}</g></g>`;
  // cursor: to the like button, then to subscribe
  const cxp=KF(t,[[t0,900],[lc-.05,600],[lc+.3,610],[sc-.05,620],[sc+.4,660]]),cyp=KF(t,[[t0,1400],[lc-.05,880],[lc+.3,900],[sc-.05,1260],[sc+.4,1300]]);
  const press=(t>lc-.05&&t<lc+.12)||(t>sc-.05&&t<sc+.12);
  o+=`<g transform="translate(${cxp},${cyp}) scale(${press?.85:1})">${icon('cursor-fill',30,40,110,'#fff','stroke="#000" stroke-width="8"')}</g>`;
  return {svg:o,head:t>=T.decoded-.1?TX.h8:null,hp:P(t,T.decoded-.1,.3)}}
const SC=[s1,s2,s3,s4,s5,s6,s7,s8], NOWHIP=[2,3];   // lines 2-4 share one diagram: no whip between them

function capHTML(t){const c=CH.find(c=>t>=c.t0&&t<c.t1);if(!c)return '';
  let a=-1;c.w.forEach((w,i)=>{if(t>=w.s-.02)a=i});return c.w.map((w,i)=>`<span class="${i==a?'on':''}">${w.w}</span>`).join(' ')}
const sv=document.getElementById('sv'),st=document.getElementById('stage'),hd=document.getElementById('head'),cp=document.getElementById('cap');
document.getElementById('tag').textContent=TX.illus;
window.render=function(t){let k=0;for(let i=0;i<BS.length;i++)if(t>=BS[i]-.12||i==0)k=i;
  const r=SC[k](t),whip=k&&!NOWHIP.includes(k),t0=k?BS[k]-.12:0,u=P(t,t0,.28);
  sv.innerHTML=DEFS+r.svg;
  const z=whip?lerp(1.12,1,eo(u)):1, bl=whip?(1-u)*10:0, dx=whip?(1-eo(u))*-90:0;
  st.style.transform=`translateX(${dx}px) scale(${z})`;st.style.filter=bl>.3?`blur(${bl}px)`:'none';
  if(r.head){hd.innerHTML=r.head[0]+'<b>'+r.head[1]+'</b>';hd.style.top='215px';hd.style.lineHeight='1.15';if(hd.scrollWidth>1150&&r.head[0]){hd.innerHTML=r.head[0]+'<br><b>'+r.head[1]+'</b>';hd.style.top='175px'}hd.style.opacity=r.hp;const fs=Math.min(1,980/Math.max(1,hd.scrollWidth));hd.style.transform=`scale(${fs*lerp(.8,1,back(r.hp))})`}else hd.style.opacity=0;
  cp.innerHTML=window.COVER?'':capHTML(t)};
window.cover=function(){window.COVER=1;render(CUE.approved+.7);hd.style.display='none';cp.innerHTML='';
  sv.innerHTML+=`<text x="540" y="1600" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${CFG.coverFont=='Mont'?128:120}" fill="${YEL}" stroke="#07080a" stroke-width="10" paint-order="stroke">${CFG.cover}</text>`;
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
SFX += [S('whoosh', 0.0, .35), S('chirp', min(cue['tap'], .35), .6), S('ping', min(cue['tap'], .35) + .05, .4), S('scan', cue['two'], .35),
        S('chain', cue['chain'], .45),
        S('notify', cue['request'], .4), S('pop', cue['shops'], .45),
        S('scan', cue['passes'], .35), S('pop', cue['network'], .45),
        S('pop', cue['finds'], .35), S('pop', cue['yourbank'], .45), S('tick2', cue['balance'] + .35, .5), S('lock', cue['fraud'] + .35, .5),
        S('ding', cue['yes'], .5),
        S('hum', cue['chip'], .3), S('keys', cue['code'], .45), S('ping', cue['code'] + .5, .35), S('flip', cue['copy'], .45),
        S('stamp', cue['useless'], .7), S('error', cue['useless'] + .05, .4),
        S('impact', cue['twist'], .5), S('chirp', cue['approved'] - .1, .5), S('ding', cue['approved'], .4), S('thud', cue['nomoney'], .5),
        S('whoosh', cue['settles'], .3), S('flip', cue['next'], .5), S('servo', cue['business'] + .15, .35), S('chirp', cue['beep'], .5),
        S('stamp', cue['promise'], .55),
        S('pop', BS[7], .4), S('click', cue['like'] + .45, .6), S('ding', cue['like'] + .5, .35), S('click', cue['subscribe'] + .6, .6),
        S('notify', cue['subscribe'] + .65, .4), S('impact', cue['decoded'], .35)]
for n, c in zip(['visa', 'master', 'rupay'], C['nets']):
    SFX.append(S('tick', cue[n], .45))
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
