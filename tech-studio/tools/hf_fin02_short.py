"""fin02 Short: "Why your copier refuses to copy money" (cover: NO COPY). Vertical 1080x1920, finance-Short format
(PROVEN-REMAKE look + spoken like/subscribe line and the like/subscribe outro): clean studio dark = THEME=charcoal
GRID=plain + radial spotlight #2a2f38 -> #07080a + vignette, no grid, no Max.

Every scene is code-drawn and timed to the aligned narration words. The banknote is a STYLISED, clearly fake note
("SPECIMEN", "NOT MONEY", no real currency design); the EURion circles are drawn as a simple 5-ring diagram; the
image-editor scene is a generic app window (no real product UI or logo). No copying instructions anywhere.

Reusable for the Tamil version: everything language-/market-specific lives in CONFIGS[<id>]:
  scene5   'editor' (EN: image editors refuse to print) | 'thread' (TA: Rs 500 colour-shift thread, green -> blue on tilt)
  denom    denomination printed on the fake note
  texts    headings / chips / labels; fonts (capFont, headFont, coverFont)
  cues     name -> [beat, word index, offset s] (EN, word index into the aligned timeline words)
           or name -> [beat, fraction of the line] (TA: align_ta word times are syllable estimates; fractions are safer)
Usage:
  THEME=charcoal GRID=plain python3 tools/hf_fin02_short.py fin02         # render MP4 -> out/fin02_short.mp4
  STILLS=0.3,3.5 python3 tools/hf_fin02_short.py fin02                   # stills only (hf/fin02-short/out/st_<t>.png)
  COVER=1 python3 tools/hf_fin02_short.py fin02                          # cover image only
Pipeline before this: audio.py -> align.py -> check_vo.py (PASS)  [Tamil: tamil_audio.py -> align_ta.py -> check_vo_ta.py]."""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
EP = sys.argv[1] if len(sys.argv) > 1 else 'fin02'
os.environ.setdefault('THEME', 'charcoal'); os.environ.setdefault('GRID', 'plain')
assert os.environ['THEME'] == 'charcoal' and os.environ['GRID'] == 'plain', 'owner-approved look: THEME=charcoal GRID=plain'

CUES_EN = {
    'note': [0, 4, 0], 'copiers': [0, 8, 0], 'refuse': [0, 10, 0],
    'hiding': [1, 3, 0], 'circles': [1, 8, 0], 'scattered': [1, 9, 0], 'design': [1, 12, 0],
    'eurion': [2, 3, 0], 'researcher': [2, 6, 0], 'y2002': [2, 10, 0], 'copier': [2, 13, 0], 'refused': [2, 14, 0], 'ten': [2, 16, 0],
    'look': [3, 1, 0], 'pattern': [3, 4, 0], 'stop': [3, 6, 0],
    'app': [4, 0, 0], 'print': [4, 7, 0], 'blocked': [4, 8, 0], 'secret': [4, 12, 0], 'central': [4, 15, 0],
    'how': [5, 1, 0], 'banks': [5, 7, 0], 'keep': [5, 8, 0],
    'pattern2': [6, 3, 0], 'cash': [6, 6, 0], 'lock': [6, 9, 0],
    'like': [7, 0, 0], 'subscribe': [7, 2, 0], 'chan': [7, 4, 0],
}
CONFIGS = {
    'fin02': dict(
        timeline='fin02-short', scene5='editor', denom='00', cues=CUES_EN,
        capFont="'Pop'", headFont="'Mont'", coverFont='Mont', cover='NO COPY',
        texts=dict(h1=['NO ', 'COPY'], copying='COPYING…', cannot='CANNOT COPY',
                   h2=['HIDING IN ', 'PLAIN SIGHT'], circles='TINY CIRCLES',
                   h3=['EURion ', 'CONSTELLATION'], diagram='DIAGRAM', y2002='2002', ten='10 € NOTE', refused='REFUSED',
                   h4=['SCAN → ', 'STOP'], found='PATTERN FOUND', stop='STOPPED',
                   h5=['EDITORS ', 'REFUSE TOO'], appTitle='Image Editor — scan.png', printBtn='Print…',
                   dlgTitle='Print', dlgPrinting='Preparing…', blockA="This image can't be printed.", blockB='Banknote detected',
                   ok='OK', secretChip='SEPARATE SECRET CHECK', centralChip='MADE FOR CENTRAL BANKS',
                   h6=['KEPT ', 'SECRET'], secretDoc='HOW THE CHECK WORKS', classified='SECRET',
                   h7=["IT'S A ", 'LOCK'],
                   chan='TechDecoded with Max', like='LIKE', liked='LIKED', subscribe='SUBSCRIBE', subscribed='SUBSCRIBED',
                   specimen='SPECIMEN', notMoney='NOT MONEY · ILLUSTRATION', bank='BANK OF NOWHERE', illus='ILLUSTRATION')),
    # Tamil (fin02ta, owner-approved script 2026-12-10, SCRIPTS_fin.md): line 5 = Rs 500 colour-shift security thread
    # (green -> blue on tilt, RBI "Know your banknotes") instead of the image-editor line. Voice: ElevenLabs cloned
    # "Orus" (episodes/fin02ta/short.json). Cues = Tamil word indexes in src/episodes/fin02ta-short.timeline.json (align_ta.py).
    'fin02ta': dict(
        timeline='fin02ta-short', scene5='thread', denom='500', cues={
            'note': [0, 1, 0], 'copiers': [0, 9, 0], 'refuse': [0, 10, 0],
            'hiding': [1, 3, 0], 'circles': [1, 6, 0], 'scattered': [1, 6, .3], 'design': [1, 7, 0],
            'eurion': [2, 2, 0], 'researcher': [2, 6, 0], 'y2002': [2, 4, 0], 'copier': [2, 7, 0], 'refused': [2, 13, 0], 'ten': [2, 9, 0],
            'look': [3, 0, 0], 'pattern': [3, 2, 0], 'stop': [3, 4, 0],
            'app': [4, 0, 0], 'note500': [4, 1, 0], 'thread': [4, 7, 0], 'tilt': [4, 9, 0], 'blue': [4, 12, 0],
            'how': [5, 2, 0], 'banks': [5, 7, 0], 'keep': [5, 8, 0],
            'pattern2': [6, 5, 0], 'cash': [6, 2, 0], 'lock': [6, 9, 0],
            'like': [7, 1, 0], 'subscribe': [7, 9, 0], 'chan': [7, 7, 0]},
        capFont="'Cat'", headFont="'Cat'", coverFont='Cat', capWords=2, capChars=99, capSize=80, cover='COPY முடியாது',
        texts=dict(h1=['COPY ', 'முடியாது'], copying='COPYING…', cannot='CANNOT COPY',
                   h2=['மறைஞ்சிருக்கும் ', 'வட்டங்கள்'], circles='சின்ன வட்டங்கள்',
                   h3=['EURion ', 'CONSTELLATION'], diagram='DIAGRAM', y2002='2002', ten='10 € NOTE', refused='மறுத்தது',
                   h4=['பார்த்தவுடனே ', 'STOP'], found='PATTERN FOUND', stop='STOPPED',
                   h5=['₹500 ', 'SECURITY THREAD'], thread='SECURITY THREAD', green='பச்சை', blue='நீலம்', tilt='சாய்ச்சுப் பாருங்க',
                   h6=['bank-கள் ', 'ரகசியம்'], secretDoc='முழு விவரம்', classified='SECRET',
                   h7=['அது ஒரு ', 'பூட்டு'],
                   chan='TechDecoded தமிழ்', like='LIKE', liked='LIKED', subscribe='SUBSCRIBE', subscribed='SUBSCRIBED',
                   specimen='SPECIMEN', notMoney='NOT MONEY · ILLUSTRATION', bank='BANK OF NOWHERE', illus='விளக்கப்படம்')),
}
C = CONFIGS[EP]
D = Path(f'hf/{EP}-short'); OUT = D / 'out'; OUT.mkdir(parents=True, exist_ok=True)
(D / 'fonts').mkdir(exist_ok=True)
for f in ['poppins-latin-900-normal.woff2', 'montserrat-latin-900-normal.woff2', 'catamaran-tamil-900-normal.woff2']:
    shutil.copy(f'hf/thumbs/fonts/{f}', D / 'fonts' / f)
tl = json.load(open(f'src/episodes/{C["timeline"]}.timeline.json'))
B = tl['beats']; BS = [round(b['start'], 3) for b in B]
END = [round(b['start'] + b['vo'], 3) for b in B]
DUR = round(END[-1] + 1.4, 2)


def cue_t(spec):
    if len(spec) == 2:                                  # [beat, fraction of the line]
        b, f = spec; return round(B[b]['start'] + B[b]['vo'] * f, 3)
    b, i, o = spec; return round(B[b]['start'] + B[b]['words'][i]['s'] + o, 3)


CUE = {k: cue_t(v) for k, v in C['cues'].items()}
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
IC = {k: ICONS[k]['body'] for k in ['thumbs-up-fill', 'bell-fill', 'cursor-fill', 'printer-fill', 'lock-simple-fill', 'lock-key-fill',
                                     'x-circle-fill', 'warning-fill', 'check-bold', 'crop', 'paint-brush-fill', 'eraser-fill',
                                     'text-t-bold', 'selection', 'magnifying-glass-bold', 'arrow-u-up-left-bold']}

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
#head{position:absolute;left:50%;width:max-content;translate:-50% 0;white-space:nowrap;transform-origin:50% 50%;top:215px;text-align:center;font:900 80px __HF__;color:#fff;letter-spacing:1px;text-shadow:0 0 14px rgba(0,0,0,.95),0 6px 24px rgba(0,0,0,.8)}
#head b{color:#FBBF24}
#cap{position:absolute;left:40px;right:40px;top:1500px;text-align:center;font:900 __CS__px __CF__;color:#fff;line-height:1.15;text-shadow:0 6px 18px rgba(0,0,0,.75)}
#cap span{display:inline-block;padding:0 14px;border-radius:16px;margin:0 2px}
#cap span.on{background:#F87736;color:#fff;text-shadow:none}
#tag{position:absolute;left:56px;top:1760px;font:900 24px 'Cat';letter-spacing:3px;color:rgba(196,202,210,.45)}
</style></head><body><div id="bg"></div><div id="stage"><svg id="sv" width="1080" height="1920" viewBox="0 0 1080 1920"></svg></div>
<div id="vig"></div><div id="head"></div><div id="cap"></div><div id="tag"></div>
<script>
const CFG=__CFG__, CUE=__CUE__, BS=__BS__, END=__END__, CH=__CH__, IC=__IC__, DUR=__DUR__, TX=CFG.texts, T=CUE;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,u)=>a+(b-a)*u;
const eo=u=>1-Math.pow(1-cl(u),3), eio=u=>{u=cl(u);return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2};
const back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
const P=(t,t0,d=.3)=>cl((t-t0)/d);
function KF(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return lerp(k[i-1][1],k[i][1],eio((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]}
const icon=(n,x,y,sz,fill,extra='')=>`<g transform="translate(${x-sz/2},${y-sz/2}) scale(${sz/256})" fill="${fill}" ${extra}>${IC[n].replace(/currentColor/g,fill)}</g>`;
const GRN='#22C55E', ORG='#F87736', RED='#EF4444', YEL='#FBBF24', BLU='#3B82F6', MUT='#9AA3AF', CARD='#23262C', EDGE='#33373F';
const DEFS=`<defs>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9E8DF"/><stop offset=".5" stop-color="#C4DCCF"/><stop offset="1" stop-color="#AFCDBE"/></linearGradient>
<linearGradient id="paperTa" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9C2D6"/><stop offset=".5" stop-color="#B8B0C9"/><stop offset="1" stop-color="#A69DBA"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1E3A4C"/><stop offset=".55" stop-color="#132634"/><stop offset="1" stop-color="#0C1822"/></linearGradient>
<linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9E7E2"/><stop offset="1" stop-color="#BDB9B1"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B8F3FF" stop-opacity="0"/><stop offset=".5" stop-color="#E8FCFF"/><stop offset="1" stop-color="#B8F3FF" stop-opacity="0"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur8" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#000" flood-opacity=".55"/></filter>
</defs>`;
const MC=document.createElement('canvas').getContext('2d');
const chip=(x,y,txt,bg,fg,sz=40,a=1,sc=1)=>{if(a<=0)return '';MC.font=`900 ${sz}px Cat`;const w=MC.measureText(txt).width+48;return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${a}"><rect x="${-w/2}" y="${-sz*.8}" width="${w}" height="${sz*1.6}" rx="${sz*.4}" fill="${bg}"/><text x="0" y="${sz*.36}" text-anchor="middle" font-family="Cat" font-weight="900" font-size="${sz}" fill="${fg}">${txt}</text></g>`};
const txt=(x,y,t,sz,fill,a=1,anchor='middle',fam='Cat')=>`<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${fam}" font-weight="900" font-size="${sz}" fill="${fill}" opacity="${a}">${t}</text>`;

// ---------------------------------------------------------------- the fake note (760 x 380, centred on 0,0)
// EURion-style rings: a simple 5-ring DIAGRAM, repeated 3 times across the note (note-local coordinates)
const RING=[[0,0],[44,-30],[92,-8],[26,38],[80,46]];
const GROUPS=[[-300,-60],[60,-40],[-140,90]];
const RINGS=GROUPS.flatMap(([gx,gy])=>RING.map(([x,y])=>[gx+x,gy+y]));
// padlock outline (15 points): shackle arc + body (note-local, centred)
// matches the padlock drawn in s7 (shackle arc r=100 around (0,-122), body -162..162 x -60..148)
const LOCKP=(()=>{const p=[];for(let k=0;k<5;k++){const a=Math.PI+k*Math.PI/4;p.push([Math.cos(a)*100,-122+Math.sin(a)*100])}
  for(const [x,y] of [[-162,-60],[-162,44],[-162,148],[-54,148],[54,148],[162,148],[162,44],[162,-60],[-54,-60],[54,-60]])p.push([x,y]);return p})();
function wavy(y,amp,ph,col,w=3,x0=-360,x1=360){let d=`M${x0} ${y}`;for(let x=x0;x<=x1;x+=12)d+=` L${x} ${y+Math.sin(x/28+ph)*amp}`;return `<path d="${d}" stroke="${col}" stroke-width="${w}" fill="none" opacity=".55"/>`}
// o: glow (rings light 0..1), con (constellation lines 0..1), morph (rings -> padlock 0..1), hideRings, paper, denom
function note(cx,cy,s,o={}){let r=`<g transform="translate(${cx},${cy}) scale(${s}) rotate(${o.rot||0})" filter="url(#sh)">`;
  const paper=o.paper||'paper';
  r+=`<rect x="-380" y="-190" width="760" height="380" rx="22" fill="url(#${paper})" stroke="#7FA894" stroke-width="3"/>`;
  r+=`<rect x="-352" y="-162" width="704" height="324" rx="14" fill="none" stroke="#5E8C77" stroke-width="4" stroke-dasharray="2 7"/>`;
  for(let k=0;k<9;k++)r+=wavy(-130+k*32,10,k*.7,'#5E8C77',2.5,-340,340);
  // emblem (abstract: concentric rosette), not a portrait
  r+=`<circle cx="210" cy="-10" r="104" fill="#E7F1EA" stroke="#5E8C77" stroke-width="4"/>`;
  for(let k=0;k<12;k++){const a=k*Math.PI/6;r+=`<ellipse cx="${210+Math.cos(a)*48}" cy="${-10+Math.sin(a)*48}" rx="40" ry="14" transform="rotate(${k*30} ${210+Math.cos(a)*48} ${-10+Math.sin(a)*48})" fill="none" stroke="#7FA894" stroke-width="3"/>`}
  r+=`<circle cx="210" cy="-10" r="22" fill="#5E8C77"/>`;
  r+=txt(-330,-120,o.denom||CFG.denom,74,'#2F5C49',1,'start','Mont')+txt(330,165,o.denom||CFG.denom,46,'#2F5C49',1,'end','Mont');
  r+=txt(-330,150,TX.bank,26,'#2F5C49',.9,'start','Pop');
  if(o.thread!==undefined){const tc=o.thread;r+=`<rect x="40" y="-190" width="22" height="380" fill="${tc}"/><rect x="40" y="-190" width="22" height="380" fill="${tc}" opacity=".6" filter="url(#glow2)"/>`}
  r+=`<g transform="rotate(-14)"><text x="-40" y="40" text-anchor="middle" font-family="Mont" font-weight="900" font-size="78" fill="none" stroke="#B4442F" stroke-width="3" opacity=".55" letter-spacing="8">${TX.specimen}</text></g>`;
  r+=txt(0,182,TX.notMoney,18,'#2F5C49',.8,'middle','Pop');
  if(!o.hideRings){const g=o.glow||0,m=eio(o.morph||0);
    RINGS.forEach(([x,y],i)=>{const [lx,ly]=LOCKP[i];const X=lerp(x,lx,m),Y=lerp(y,ly,m);
      if(g>0)r+=`<circle cx="${X}" cy="${Y}" r="${16+m*6}" fill="${ORG}" opacity="${g*.7}" filter="url(#glow2)"/>`;
      r+=`<circle cx="${X}" cy="${Y}" r="${9+m*6}" fill="none" stroke="${g>0?(g>.5?YEL:'#C7A24B'):'#C7A24B'}" stroke-width="${4+g*2}"/>`});
    if(o.con>0)GROUPS.forEach(([gx,gy])=>{const L=[[0,1],[1,2],[0,3],[3,4],[2,4]];L.forEach(([a,b],k)=>{const u=cl(o.con*5-k*.7);if(u<=0)return;
      const [x1,y1]=RING[a],[x2,y2]=RING[b];r+=`<line x1="${gx+x1}" y1="${gy+y1}" x2="${gx+lerp(x1,x2,u)}" y2="${gy+lerp(y1,y2,u)}" stroke="${YEL}" stroke-width="3" opacity=".9"/>`})});
  }
  return r+'</g>'}

// ---------------------------------------------------------------- copier platen (top view) with control panel
// o: scan (0..1 bar position, null = no bar), frozen, lcd: 'copy'|'no'|null
function copier(cx,cy,o={}){let r=`<g transform="translate(${cx},${cy})">`;
  r+=`<rect x="-470" y="-360" width="940" height="860" rx="40" fill="url(#body)" stroke="#8E8A83" stroke-width="4" filter="url(#sh)"/>`;
  r+=`<rect x="-470" y="-420" width="940" height="70" rx="20" fill="#CFCBC3" stroke="#8E8A83" stroke-width="3"/>`;           // lid hinge (lid open)
  r+=`<rect x="-420" y="-310" width="840" height="560" rx="14" fill="url(#glass)" stroke="#5B6470" stroke-width="5"/>`;
  r+=`<path d="M-420 -310 L-300 -310 L-420 -150 Z" fill="#fff" opacity=".06"/><path d="M-60 -310 L60 -310 L-160 250 L-280 250 Z" fill="#fff" opacity=".04"/>`;
  r+=`<path d="M-420 -310 L-380 -270" stroke="${YEL}" stroke-width="8"/>`;                                                     // corner guide
  r+=o.inner||'';
  if(o.scan!==null&&o.scan!==undefined){const y=lerp(-300,240,o.scan);
    r+=`<rect x="-420" y="${y-40}" width="840" height="80" fill="url(#bar)" opacity="${o.frozen?.95:.75}"/><rect x="-420" y="${y-3}" width="840" height="6" fill="${o.frozen?RED:'#E8FCFF'}"/>`;
    if(o.frozen)r+=`<rect x="-420" y="${y-30}" width="840" height="60" fill="${RED}" opacity=".25" filter="url(#glow2)"/>`}
  // control panel
  r+=`<rect x="-420" y="290" width="840" height="170" rx="20" fill="#2B2E33"/>`;
  r+=`<rect x="-390" y="315" width="420" height="120" rx="12" fill="${o.lcd==='no'?'#3A0F12':'#0E2A1F'}" stroke="#111" stroke-width="3"/>`;
  if(o.lcd==='copy')r+=txt(-180,392,TX.copying,40,'#7CF0B0',1,'middle','Pop');
  if(o.lcd==='no'){const a=o.lcdA??1;r+=icon('x-circle-fill',-320,375,76,RED,`opacity="${a}"`)+txt(-80,392,TX.cannot,38,'#FF9A9A',a,'middle','Pop')}
  for(const [x,c] of [[110,'#3A3D44'],[200,'#3A3D44'],[290,'#3A3D44']])r+=`<circle cx="${x}" cy="375" r="30" fill="${c}"/>`;
  r+=`<circle cx="380" cy="375" r="36" fill="${o.lcd==='no'?RED:GRN}"/>`;
  return r+'</g>'}

// ---------------------------------------------------------------- scenes
function s1(t){ // the note drops onto the copier glass; the copier refuses
  const drop=eo(P(t,0,.45)),sc=lerp(1.35,1,drop),scan=t<T.refuse-.15?((t-.35)*.55)%1:null;
  const inner=note(0,-40,.98*sc,{rot:lerp(-8,-2,drop)});
  let o=copier(540,960,{inner,scan:t>.35&&scan!==null?eio(scan):null,lcd:t>=T.refuse-.1?'no':(t>.4?'copy':null),lcdA:back(P(t,T.refuse-.1,.3))});
  const x=P(t,T.refuse-.05,.3);
  if(x>0)o+=icon('x-circle-fill',540,880,260*back(x),RED,`opacity="${x*.95}"`)+`<circle cx="540" cy="880" r="140" fill="${RED}" opacity="${x*.25}" filter="url(#glow)"/>`;
  return {svg:o,head:t>=T.refuse-.1?TX.h1:null,hp:P(t,T.refuse-.1,.3)}}
function s2(t){ // zoom into the note; tiny rings light up orange
  const z=lerp(1.15,1.32,eio(P(t,BS[1],END[1]-BS[1]))),g=P(t,T.circles-.1,.35);
  let o=note(540,920,z,{glow:g*(.75+.25*Math.sin(t*9))});
  // magnifier over one group
  const m=P(t,T.hiding-.1,.4),[gx,gy]=GROUPS[1];const mx=540+(gx+46)*z,my=920+(gy+8)*z;
  if(m>0)o+=`<g opacity="${m}"><circle cx="${mx}" cy="${my}" r="${120*back(m)}" fill="none" stroke="#fff" stroke-width="10"/><line x1="${mx+86}" y1="${my+86}" x2="${mx+190}" y2="${my+190}" stroke="#fff" stroke-width="22" stroke-linecap="round"/></g>`;
  o+=chip(540,1330,TX.circles,YEL,'#1E293B',48,g,back(g));
  return {svg:o,head:t>=T.hiding-.1?TX.h2:null,hp:P(t,T.hiding-.1,.3)}}
function s3(t){ // the rings join into a constellation (diagram); 2002 tag; a copier refused a 10-euro note
  const con=P(t,BS[2]+.2,1.2);
  // big diagram of ONE ring group
  const cx=540,cy=760,S=4.2;let o=`<rect x="140" y="470" width="800" height="560" rx="36" fill="${CARD}" stroke="${EDGE}" stroke-width="3" filter="url(#sh)"/>`;
  o+=txt(185,530,TX.diagram,28,MUT,1,'start','Pop');
  const pts=RING.map(([x,y])=>[cx+(x-46)*S,cy+(y-8)*S]);
  for(let k=0;k<40;k++){const sx=160+((k*137)%780),sy=490+((k*71)%520);o+=`<circle cx="${sx}" cy="${sy}" r="2.5" fill="#fff" opacity="${.15+.2*Math.sin(t*3+k)}"/>`}
  [[0,1],[1,2],[0,3],[3,4],[2,4]].forEach(([a,b],k)=>{const u=cl(con*5-k*.8);if(u<=0)return;
    o+=`<line x1="${pts[a][0]}" y1="${pts[a][1]}" x2="${lerp(pts[a][0],pts[b][0],u)}" y2="${lerp(pts[a][1],pts[b][1],u)}" stroke="${YEL}" stroke-width="6" stroke-dasharray="14 10" opacity=".9"/>`});
  pts.forEach(([x,y],k)=>{const a=back(P(t,BS[2]+k*.08,.3));o+=`<circle cx="${x}" cy="${y}" r="${46*a}" fill="${ORG}" opacity=".35" filter="url(#glow2)"/><circle cx="${x}" cy="${y}" r="${34*a}" fill="none" stroke="${YEL}" stroke-width="12"/>`});
  // 2002 tag + mini copier refusing a 10-euro note
  const y2=P(t,T.y2002-.1,.3);o+=chip(270,1120,TX.y2002,'#1E293B','#fff',64,y2,back(y2));
  const cp=P(t,T.copier-.1,.35);
  if(cp>0){o+=`<g opacity="${cp}" transform="translate(760,1150) scale(${.9+.1*back(cp)})"><rect x="-170" y="-60" width="340" height="150" rx="18" fill="url(#body)" stroke="#8E8A83" stroke-width="3"/><rect x="-140" y="-40" width="280" height="70" rx="8" fill="url(#glass)"/>`;
    o+=`<rect x="-80" y="-30" width="160" height="50" rx="6" fill="#C9C2A8"/>`+txt(0,5,'10 €',30,'#5A4A2A',1,'middle','Pop');
    const rf=P(t,T.refused-.05,.25);o+=icon('x-circle-fill',150,-60,90*back(rf),RED,`opacity="${rf}"`)+'</g>'}
  o+=chip(760,1290,TX.refused,RED,'#fff',40,P(t,T.refused,.25));
  return {svg:o,head:TX.h3,hp:P(t,BS[2]+.02,.25)}}
function s4(t){ // the scanner bar sweeps, finds the pattern, freezes
  const stopT=T.stop-.05,y=t<stopT?eio(P(t,BS[3],stopT-BS[3]))*.62:.62;
  const found=P(t,T.pattern-.05,.2);
  const inner=note(0,-40,.98,{glow:found});
  let o=copier(540,960,{inner,scan:y,frozen:t>=stopT,lcd:t>=stopT?'no':'copy'});
  if(found>0){const s=.98;GROUPS.forEach(([gx,gy],k)=>{const x=540+(gx-14)*s,yy=920+(gy-44)*s,a=P(t,T.pattern-.05+k*.08,.2);
    o+=`<rect x="${x}" y="${yy}" width="${130*s}" height="${110*s}" rx="10" fill="none" stroke="${YEL}" stroke-width="6" stroke-dasharray="12 8" opacity="${a}"/>`})}
  o+=chip(540,560,TX.found,YEL,'#1E293B',42,found*(1-P(t,stopT,.2)),back(found));
  const st=P(t,stopT,.25);o+=chip(540,560,TX.stop,RED,'#fff',52,st,back(st));
  return {svg:o,head:TX.h4,hp:P(t,BS[3]+.02,.25)}}
function s5(t){ return CFG.scene5==='thread'?s5thread(t):s5editor(t)}
function s5editor(t){ // generic image-editor window; Print -> blocked; a separate secret check
  const wx=100,wy=420,ww=880,wh=860;
  let o=`<g filter="url(#sh)"><rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" rx="22" fill="#1B1E23" stroke="${EDGE}" stroke-width="3"/>`;
  o+=`<rect x="${wx}" y="${wy}" width="${ww}" height="64" rx="22" fill="#2A2E35"/><rect x="${wx}" y="${wy+40}" width="${ww}" height="24" fill="#2A2E35"/>`;
  for(const [k,c] of [[0,'#EF6B5E'],[1,'#F5BF4F'],[2,'#62C554']])o+=`<circle cx="${wx+40+k*34}" cy="${wy+32}" r="11" fill="${c}"/>`;
  o+=txt(wx+ww/2,wy+42,TX.appTitle,26,'#C9CED6',1,'middle','Pop');
  // toolbar
  o+=`<rect x="${wx}" y="${wy+64}" width="90" height="${wh-64}" fill="#22262C"/>`;
  ['selection','crop','paint-brush-fill','eraser-fill','text-t-bold','magnifying-glass-bold'].forEach((n,k)=>o+=icon(n,wx+45,wy+120+k*84,44,'#9AA3AF'));
  // menu strip with Print button
  o+=`<rect x="${wx+90}" y="${wy+64}" width="${ww-90}" height="64" fill="#262A31"/>`;
  const pb=P(t,T.print-.35,.2);
  o+=`<rect x="${wx+ww-230}" y="${wy+76}" width="200" height="42" rx="10" fill="${pb>0?BLU:'#3A3F47'}"/>`+icon('printer-fill',wx+ww-200,wy+97,28,'#fff')+txt(wx+ww-110,wy+107,TX.printBtn,24,'#fff',1,'middle','Pop');
  // canvas with the fake note
  o+=`<rect x="${wx+110}" y="${wy+148}" width="${ww-130}" height="${wh-170}" fill="#3A3F47"/>`;
  o+='</g>'+note(wx+90+(ww-90)/2,wy+148+(wh-170)/2-60,.92,{});
  // print dialog
  const dg=P(t,T.print-.05,.25),bl=P(t,T.blocked-.05,.2);
  if(dg>0){const dx=540,dy=920;o+=`<g opacity="${dg}" transform="translate(${dx},${dy}) scale(${.85+.15*back(dg)})" filter="url(#sh)">`;
    o+=`<rect x="-360" y="-190" width="720" height="380" rx="24" fill="#F3F4F6" stroke="#D1D5DB" stroke-width="3"/><rect x="-360" y="-190" width="720" height="70" rx="24" fill="#E5E7EB"/><rect x="-360" y="-140" width="720" height="20" fill="#E5E7EB"/>`;
    o+=txt(-320,-142,TX.dlgTitle,32,'#111827',1,'start','Pop');
    if(bl<=0)o+=txt(0,20,TX.dlgPrinting,36,'#4B5563',1,'middle','Pop')+`<rect x="-220" y="60" width="440" height="16" rx="8" fill="#D1D5DB"/><rect x="-220" y="60" width="${440*cl((t-T.print)/.5)*.4}" height="16" rx="8" fill="${BLU}"/>`;
    else{o+=icon('warning-fill',-250,10,120*back(bl),RED,`opacity="${bl}"`)+txt(-160,-5,TX.blockA,32,'#111827',bl,'start','Pop')+txt(-160,45,TX.blockB,30,RED,bl,'start','Pop');
      o+=`<rect x="190" y="100" width="130" height="56" rx="12" fill="${BLU}" opacity="${bl}"/>`+txt(255,138,TX.ok,28,'#fff',bl,'middle','Pop')}
    o+='</g>'}
  // cursor heading to Print
  const cu=eio(P(t,BS[4]+.2,T.print-.35-BS[4]-.2));
  if(t<T.print+.3)o+=icon('cursor-fill',lerp(560,wx+ww-120,cu)+20,lerp(1150,wy+105,cu)+24,64,'#fff');
  const sc=P(t,T.secret-.1,.25),cb=P(t,T.central-.1,.25);
  o+=chip(540,1240,TX.secretChip,'#1E293B','#fff',40,sc,back(sc))+chip(540,1340,TX.centralChip,YEL,'#1E293B',40,cb,back(cb));
  return {svg:o,head:TX.h5,hp:P(t,BS[4]+.02,.25)}}
function s5thread(t){ // Tamil: the 500 note's colour-shift thread turns green -> blue as the note tilts
  const tilt=KF(t,[[BS[4],0],[T.tilt,0],[T.tilt+.6,1],[T.blue+.3,1],[T.blue+.9,.3],[END[4],1]]);
  const col=`rgb(${lerp(34,59,tilt)|0},${lerp(197,130,tilt)|0},${lerp(94,246,tilt)|0})`;
  let o=`<g transform="translate(540,880) scale(${1-tilt*.12},1) skewY(${tilt*-8}) translate(-540,-880)">`+note(540,880,1.2,{paper:'paperTa',denom:'500',thread:col,hideRings:true})+'</g>';
  const th=P(t,T.thread-.1,.3);
  o+=`<path d="M${540+51*1.2} ${880-260} L${540+51*1.2+160} ${560}" stroke="#fff" stroke-width="5" opacity="${th}"/>`+chip(800,530,TX.thread,'#1E293B','#fff',40,th,back(th));
  o+=chip(330,1210,TX.green,GRN,'#06260F',48,P(t,T.thread,.25)*(1-tilt*.6))+chip(750,1210,TX.blue,BLU,'#fff',48,P(t,T.tilt+.3,.25));
  o+=`<path d="M450 1210 L630 1210" stroke="#fff" stroke-width="6" opacity="${P(t,T.tilt,.25)}"/><path d="M610 1192 L634 1210 L610 1228" stroke="#fff" stroke-width="6" fill="none" opacity="${P(t,T.tilt,.25)}"/>`;
  o+=chip(540,1340,TX.tilt,'#23262C','#fff',38,P(t,T.tilt,.25));
  return {svg:o,head:TX.h5,hp:P(t,BS[4]+.02,.25)}}
function s6(t){ // a blurred document under a lock
  let o=`<g filter="url(#sh)"><rect x="230" y="430" width="620" height="800" rx="22" fill="#ECEAE5"/></g>`;
  o+=txt(540,520,TX.secretDoc,34,'#374151',1,'middle','Cat');
  let d='';for(let k=0;k<12;k++)d+=`<rect x="290" y="${580+k*44}" width="${k%4==3?300:500}" height="18" rx="9" fill="#6B7280"/>`;
  d+=`<rect x="290" y="${580+12*44}" width="220" height="110" rx="10" fill="#9CA3AF"/>`;
  const bl=P(t,BS[5],.5);o+=`<g filter="${bl>.2?'url(#blur8)':''}" opacity="${1-bl*.35}">${d}</g>`;
  const lk=P(t,T.banks-.15,.3);
  o+=`<circle cx="540" cy="860" r="${190*back(lk)}" fill="#1E293B" opacity="${lk*.92}"/>`+icon('lock-simple-fill',540,850,230*back(lk),YEL,`opacity="${lk}"`);
  const st=P(t,T.keep-.05,.25);o+=`<g transform="rotate(-10 540 1150)">${chip(540,1150,TX.classified,RED,'#fff',64,st,back(st))}</g>`;
  if(t<T.banks)o+=icon('magnifying-glass-bold',lerp(780,600,eio(P(t,BS[5],1)))-0,lerp(1060,760,eio(P(t,BS[5],1))),150,'#fff',`opacity="${1-P(t,T.banks-.3,.2)}"`);
  return {svg:o,head:TX.h6,hp:P(t,BS[5]+.02,.25)}}
function s7(t){ // back on the note: the rings regroup into a padlock
  const m=P(t,T.cash-.1,T.lock-T.cash+.1);
  let o=note(540,920,1.25,{glow:.6+.4*Math.sin(t*7),morph:m});
  const a=P(t,T.lock-.05,.3);
  if(a>0){o+=`<g transform="translate(540,920) scale(1.25)" opacity="${a}"><path d="M-100 -60 L-100 -122 A100 100 0 0 1 100 -122 L100 -60" stroke="${YEL}" stroke-width="12" fill="none"/><rect x="-162" y="-60" width="324" height="208" rx="18" fill="${YEL}" opacity=".18" stroke="${YEL}" stroke-width="10"/><circle cx="0" cy="40" r="18" fill="${YEL}"/><rect x="-6" y="40" width="12" height="50" fill="${YEL}"/></g>`;
    o+=`<circle cx="540" cy="920" r="${300*back(a)}" fill="${YEL}" opacity="${a*.12}" filter="url(#glow)"/>`}
  const h=t>=T.lock-.1;
  return {svg:o,head:h?TX.h7:null,hp:P(t,T.lock-.1,.3)}}
function s8(t){ // like + subscribe outro
  const t0=BS[7],cLike=T.like+.35,cSub=T.subscribe+.45;
  let o=txt(540,620,TX.chan,64,'#fff',P(t,T.chan-.3,.3),'middle','Cat');
  // like button
  const lk=back(P(t,t0,.35)),liked=t>cLike;
  o+=`<g transform="translate(540,800) scale(${lk*(t>cLike&&t<cLike+.15?.93:1)})"><rect x="-260" y="-75" width="520" height="150" rx="75" fill="${liked?'#2563EB':'#3A3F47'}"/>`;
  o+=icon('thumbs-up-fill',-150,-4,90,'#fff',`transform="rotate(${liked?-14*Math.sin((t-cLike)*16)*Math.exp(-(t-cLike)*3):0} -150 -4)"`)+txt(40,26,liked?TX.liked:TX.like,64,'#fff',1,'middle','Pop')+'</g>';
  if(liked){const u=P(t,cLike,.5);for(let k=0;k<8;k++){const an=k*Math.PI/4;o+=`<circle cx="${390+Math.cos(an)*u*120}" cy="${796+Math.sin(an)*u*120}" r="9" fill="${YEL}" opacity="${1-u}"/>`}}
  // subscribe button
  const sb=back(P(t,t0+.15,.35)),on=t>cSub;
  o+=`<g transform="translate(540,1010) scale(${sb*(t>cSub&&t<cSub+.15?.94:1)})"><rect x="-400" y="-80" width="800" height="160" rx="80" fill="${on?'#4B525C':'#E11D48'}"/>`;
  o+=txt(on?0:40,28,on?TX.subscribed:TX.subscribe,on?64:72,'#fff',1,'middle','Pop');
  if(on)o+=icon('check-bold',-310,0,70,'#fff');
  o+=`<g transform="translate(${on?320:-300},0) rotate(${on?18*Math.sin((t-cSub)*20)*Math.exp(-(t-cSub)*2):0})">${icon('bell-fill',0,0,84,'#fff')}</g></g>`;
  // cursor: like, then subscribe
  const c1=eio(P(t,t0+.1,cLike-.05-t0-.1)),c2=eio(P(t,cLike+.2,cSub-.05-cLike-.2));
  const cx=t<cLike+.2?lerp(900,560,c1):lerp(560,720,c2),cy=t<cLike+.2?lerp(1250,830,c1):lerp(830,1040,c2);
  const press=(t>cLike-.05&&t<cLike+.12)||(t>cSub-.05&&t<cSub+.12);
  o+=icon('cursor-fill',cx+30,cy+40,press?96:110,'#fff');
  return {svg:o,head:null,hp:0}}
const SC=[s1,s2,s3,s4,s5,s6,s7,s8];

function capHTML(t){const c=CH.find(c=>t>=c.t0&&t<c.t1);if(!c)return '';
  let a=-1;c.w.forEach((w,i)=>{if(t>=w.s-.02)a=i});return c.w.map((w,i)=>`<span class="${i==a?'on':''}">${w.w}</span>`).join(' ')}
const sv=document.getElementById('sv'),st=document.getElementById('stage'),hd=document.getElementById('head'),cp=document.getElementById('cap');
const tg=document.getElementById('tag');tg.textContent=TX.illus;
window.render=function(t){let k=0;for(let i=0;i<BS.length;i++)if(t>=BS[i]-.12||i==0)k=i;
  const r=SC[k](t),t0=k?BS[k]-.12:0,u=P(t,t0,.28);
  sv.innerHTML=DEFS+r.svg;
  const z=k?lerp(1.12,1,eo(u)):1, bl=k?(1-u)*10:0, dx=k?(1-eo(u))*-90:0;
  st.style.transform=`translateX(${dx}px) scale(${z})`;st.style.filter=bl>.3?`blur(${bl}px)`:'none';
  tg.style.opacity=k==7?0:1;
  if(r.head){hd.innerHTML=r.head[0]+'<b>'+r.head[1]+'</b>';hd.style.top='215px';hd.style.lineHeight='1.15';if(hd.scrollWidth>1150&&r.head[0]){hd.innerHTML=r.head[0]+'<br><b>'+r.head[1]+'</b>';hd.style.top='175px'}hd.style.opacity=r.hp;const fs=Math.min(1,980/Math.max(1,hd.scrollWidth));hd.style.transform=`scale(${fs*lerp(.8,1,back(r.hp))})`}else hd.style.opacity=0;
  cp.innerHTML=window.COVER?'':capHTML(t)};
window.cover=function(){window.COVER=1;render(CUE.refuse+.5);hd.style.display='none';cp.innerHTML='';tg.style.display='none';
  const w=CFG.cover.split(' '),fs=CFG.coverFont=='Mont'?170:120;
  sv.innerHTML+=`<g><text x="540" y="1560" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${fs}" fill="#fff" stroke="#07080a" stroke-width="12" paint-order="stroke">${w[0]}</text>
  <text x="540" y="1740" text-anchor="middle" font-family="${CFG.coverFont}" font-weight="900" font-size="${fs}" fill="${YEL}" stroke="#07080a" stroke-width="12" paint-order="stroke">${w.slice(1).join(' ')}</text></g>`};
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
SFX += [S('thud', 0.38, .55), S('scan', 0.5, .35), S('servo', cue['copiers'], .3), S('error', cue['refuse'], .6), S('stamp', cue['refuse'] - .1, .6),
        S('ping', cue['circles'], .45), S('pop', cue['scattered'], .35),
        S('chirp', BS[2] + .2, .35), S('tick', cue['y2002'], .5), S('pop', cue['copier'], .4), S('error', cue['refused'], .45),
        S('scan', BS[3] + .05, .45), S('ding', cue['pattern'], .4), S('powerdown', cue['stop'] - .05, .45), S('thud', cue['stop'], .5),
        S('lock', cue['banks'] - .1, .6), S('stamp', cue['keep'], .6),
        S('chain', cue['cash'], .35), S('lock', cue['lock'], .7), S('impact', cue['lock'] + .05, .45),
        S('pop', BS[7], .4), S('click', cue['like'] + .35, .6), S('ding', cue['like'] + .4, .35),
        S('click', cue['subscribe'] + .45, .6), S('notify', cue['subscribe'] + .5, .45)]
if C['scene5'] == 'editor':
    SFX += [S('click', cue['print'] - .05, .55), S('error', cue['blocked'], .55), S('pop', cue['secret'], .35), S('pop', cue['central'], .35)]
else:
    SFX += [S('pop', cue['thread'], .4), S('flip', cue['tilt'], .4), S('ding', cue['blue'], .4)]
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
