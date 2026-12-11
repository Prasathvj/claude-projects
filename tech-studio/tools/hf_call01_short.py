"""call01 / call01ta Short: the journey of one "hello" through the mobile network (vertical 1080x1920, proven-remake look:
clean studio dark = THEME=charcoal GRID=plain + radial spotlight + vignette, no Max). One video (owner, 11 Dec).
Scenes: map Chennai -> Madurai, number -> IMSI database lookup, area report + paging + answer, SIM secret key + puzzle,
20 ms voice slices (50 a second), air hop to the tower then light in hair-thin fibre, handover on a bus, reassembly, LIKE + SUBSCRIBE outro.
Cues: [beat, int] = word index in that beat, [beat, float] = fraction of the beat's voice (works for both languages before alignment).
Usage: THEME=charcoal GRID=plain python3 tools/hf_call01_short.py call01|call01ta   (STILLS=1,5 for stills, COVER=1 for the cover)"""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np

EP = sys.argv[1] if len(sys.argv) > 1 else 'call01'
os.environ.setdefault('THEME', 'charcoal'); os.environ.setdefault('GRID', 'plain')
assert os.environ['THEME'] == 'charcoal' and os.environ['GRID'] == 'plain', 'owner-approved look: THEME=charcoal GRID=plain'
CONFIGS = {
    'call01': dict(
        timeline='call01-short', capFont="'Pop'", headFont="'Mont'", capWords=3, capChars=17, capSize=92, cover=['50 SLICES', 'A SECOND'], coverFont='Mont',
        cues={'go': [0, .2], 'arrive': [0, .55], 'adv': [0, .82], 'number': [1, .05], 'db': [1, .2], 'imsi': [1, .8],
     'move': [2, .05], 'report': [2, .35], 'page': [2, .65], 'reply': [2, .88], 'key': [3, .2], 'puzzle': [3, .55], 'answer': [3, .78],
     'cut': [4, .15], 'fifty': [4, .45], 'numbers': [4, .75], 'fibre': [5, .4], 'hair': [5, .65], 'notice': [6, .75], 'hello2': [7, .7],
     'comment': [8, .02], 'like': [8, .42], 'sub': [8, .52], 'chan': [8, .62]},
        texts=dict(cityA='CITY A', cityB='CITY B', hello='hey!', hello2='hey!', h0=['ONE ','HELLO'], h1=['TWIST 1: ','IMSI'], number='98••• •••37', db='OPERATOR DATABASE',
                   sim='SIM', h2=['IT ','REPORTS IN'], area='AREA', here="I'm here!", lastSeen='LAST SEEN: AREA', yes='Here I am!', h3=['TWIST 2: ','SECRET KEY'],
                   never='NEVER LEAVES THE SIM', puzzle='PUZZLE: 7F3A9C?', answer='ANSWER ✓', real='REAL SIM ✓', h4=['50 SLICES ','A SECOND'], oneSec='1 SECOND',
                   h5=['FLASHES OF ','LIGHT'], air='THROUGH THE AIR', light='LIGHT IN FIBRE', hair='as thin as a hair', h6=['TOWER TO ','TOWER'], handover='HANDOVER',
                   notice='you rarely notice', h7=['BACK ','TOGETHER'], comment='Which part surprised you?', chan='TechDecoded with Max', like='LIKE',
                   subscribe='SUBSCRIBE', subscribed='SUBSCRIBED', illus='ILLUSTRATION')),
    'call01ta': dict(
        timeline='call01ta-short', capFont="'Cat'", headFont="'Cat'", capWords=2, capChars=99, capSize=80, cover=['ஒரு ஹலோ =', '50 துண்டு!'], coverFont='Cat', tamilLogo=True,
        cues={'go': [0, .2], 'arrive': [0, .55], 'adv': [0, .82], 'number': [1, .05], 'db': [1, .2], 'imsi': [1, .8],
     'move': [2, .05], 'report': [2, .35], 'page': [2, .65], 'reply': [2, .88], 'key': [3, .2], 'puzzle': [3, .55], 'answer': [3, .78],
     'cut': [4, .15], 'fifty': [4, .45], 'numbers': [4, .75], 'fibre': [5, .4], 'hair': [5, .65], 'notice': [6, .75], 'hello2': [7, .7],
     'comment': [8, .02], 'like': [8, .55], 'sub': [8, .88], 'chan': [8, .75]},
        texts=dict(cityA='சென்னை', cityB='மதுரை', hello='ஹலோ மச்சான்', hello2='ஹலோ மச்சான்!', h0=['ஒரு ','ஹலோ-வோட பயணம்'], h1=['முதல் ','TWIST'], number='98••• •••37',
                   db='OPERATOR DATABASE', sim='SIM', h2=['ஏரியா ','REPORT'], area='ஏரியா', here='நான் இங்க வந்துட்டேன்!', lastSeen='கடைசியா: ஏரியா', yes='இதோ இருக்கேன்!',
                   h3=['ரகசிய ','சாவி'], never='SIM-ஐ விட்டு வெளிய வராது', puzzle='புதிர்: 7F3A9C?', answer='விடை ✓', real='உண்மையான SIM ✓', h4=['ஒரு second-க்கு ','50 துண்டு'],
                   oneSec='1 SECOND', h5=['ஒளியா ','பாயுது'], air='காத்துல', light='FIBRE-ல ஒளி', hair='முடி அளவு மெல்லிசு', h6=['TOWER-க்கு ','TOWER'], handover='HANDOVER',
                   notice='கவனிக்கவே மாட்டீங்க', h7=['மதுரையில ','ஹலோ!'], comment='எது புதுசு? Comment பண்ணுங்க', chan='TechDecoded தமிழ்', like='LIKE',
                   subscribe='SUBSCRIBE', subscribed='SUBSCRIBED', illus='ILLUSTRATION')),
}
C = CONFIGS[EP]
D = Path(f'hf/{EP}-short'); OUT = D / 'out'; OUT.mkdir(parents=True, exist_ok=True); (D / 'fonts').mkdir(exist_ok=True)
for f in ['poppins-latin-900-normal.woff2', 'montserrat-latin-900-normal.woff2', 'catamaran-tamil-900-normal.woff2']:
    shutil.copy(f'hf/thumbs/fonts/{f}', D / 'fonts' / f)
tl = json.load(open(f'src/episodes/{C["timeline"]}.timeline.json'))
B = tl['beats']; BS = [round(b['start'], 3) for b in B]; END = [round(b['start'] + b['vo'], 3) for b in B]
DUR = round(END[-1] + 1.2, 2)
CUE = {k: round(B[b]['start'] + (B[b]['words'][x]['s'] if isinstance(x, int) else x * B[b]['vo']), 3) for k, (b, x) in C['cues'].items()}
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
IC = {k: ICONS[k]['body'] for k in ['device-mobile-fill', 'database-fill', 'key-fill', 'bus-fill', 'chat-circle-dots-fill', 'thumbs-up-fill', 'bell-fill',
                                     'cursor-fill', 'check-bold', 'x-bold']}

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
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FDE68A"/><stop offset="1" stop-color="#CA8A04"/></linearGradient>
<filter id="sepia"><feColorMatrix type="matrix" values=".39 .77 .19 0 0 .35 .69 .17 0 0 .27 .53 .13 0 0 0 0 0 1 0"/></filter>
</defs>`;

// ---------------------------------------------------------------- shared pieces
const CH_=[760,520], MD_=[330,1180];
const route=(u)=>{const p0=CH_,p2=MD_,p1=[880,980];const x=(1-u)*(1-u)*p0[0]+2*(1-u)*u*p1[0]+u*u*p2[0],y=(1-u)*(1-u)*p0[1]+2*(1-u)*u*p1[1]+u*u*p2[1];return [x,y]};
const phoneAt=(x,y,s=1,glow=0)=>`<g transform="translate(${x},${y}) scale(${s})">${glow>0?`<circle r="80" fill="${CYA}" opacity="${glow*.35}" filter="url(#glow)"/>`:''}<rect x="-38" y="-68" width="76" height="136" rx="14" fill="#111" stroke="#C4CAD2" stroke-width="4"/><rect x="-30" y="-56" width="60" height="104" rx="6" fill="${glow>0?'#1E3A5F':'#1F2937'}"/></g>`;
const tower=(x,y,s=1,flash=0,col=CYA)=>`<g transform="translate(${x},${y}) scale(${s})">${flash>0?`<circle cy="-120" r="${60+90*flash}" fill="none" stroke="${col}" stroke-width="6" opacity="${1-flash}"/><circle cy="-120" r="${30+60*flash}" fill="none" stroke="${col}" stroke-width="6" opacity="${(1-flash)*.8}"/>`:''}
 <path d="M-50 0 L-12 -130 L12 -130 L50 0 M-34 -60 L34 -60 M-22 -100 L22 -100 M-40 -30 L28 -95 M40 -30 L-28 -95" stroke="#9AA3AF" stroke-width="7" fill="none"/>
 <rect x="-30" y="-150" width="14" height="40" rx="3" fill="#C4CAD2"/><rect x="16" y="-150" width="14" height="40" rx="3" fill="#C4CAD2"/><circle cy="-150" r="9" fill="${col}"/></g>`;
const bubble=(x,y,t_,a,sc=1,bg='#fff',fg='#111',sz=40)=>{if(a<=0)return '';MC.font=`900 ${sz}px Cat`;const w=MC.measureText(t_).width*1.12+70;return `<g transform="translate(${x},${y}) scale(${sc})" opacity="${a}"><rect x="${-w/2}" y="-46" width="${w}" height="92" rx="40" fill="${bg}"/><path d="M-20 44 L-36 76 L6 44 Z" fill="${bg}"/>${txt(0,14,t_,sz,fg)}</g>`};
const mapBg=()=>{let o='';for(let y=360;y<1420;y+=60)for(let x=60;x<1040;x+=60)o+=`<circle cx="${x}" cy="${y}" r="2.5" fill="#2E343D"/>`;return o};
const city=(p,name)=>`<circle cx="${p[0]}" cy="${p[1]}" r="16" fill="${YEL}"/><circle cx="${p[0]}" cy="${p[1]}" r="34" fill="none" stroke="${YEL}" stroke-width="4" opacity=".5"/>${txt(p[0]+(p[0]>540?-40:40),p[1]-44,name,40,'#fff',1,p[0]>540?'end':'start')}`;
function wave(x0,x1,y,amp,t,col,w=6,ph=0){let d='';for(let x=x0;x<=x1;x+=6){const u=(x+t*260+ph)/38;const v=Math.sin(u)*.6+Math.sin(u*2.3+1)*.3+Math.sin(u*.7)*.4;d+=(x===x0?'M':'L')+`${x} ${y+v*amp*(0.5+0.5*Math.sin((x+t*120)/140))}`}return `<path d="${d}" stroke="${col}" stroke-width="${w}" fill="none" stroke-linejoin="round"/>`}
const blk=(x,y,s,a,col=CYA)=>`<g transform="translate(${x},${y}) scale(${s})" opacity="${a}"><rect x="-34" y="-22" width="68" height="44" rx="8" fill="${col}"/>${txt(0,10,'0101',22,'#06262A',1,'middle','Pop')}</g>`;

// ---------------------------------------------------------------- scenes
const T=CUE;
function s0(t){ // one hello from Chennai to Madurai
  let o=mapBg()+city(CH_,TX.cityA)+city(MD_,TX.cityB);
  const u=eio(P(t,T.go,T.arrive-T.go));
  let d='';for(let k=0;k<=40;k++){const p=route(k/40*u);d+=(k?'L':'M')+p[0]+' '+p[1]}
  o+=`<path d="${d}" stroke="${CYA}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${CYA}" stroke-width="26" fill="none" opacity=".3" filter="url(#glow2)"/>`;
  o+=phoneAt(CH_[0]+150,CH_[1]+90,1,1)+phoneAt(MD_[0]+150,MD_[1]+90,1,t>T.arrive?1:0);
  const [bx,by]=route(u); o+=bubble(bx,by-80,TX.hello,P(t,0.15,.3),back(P(t,.15,.35)),'#fff','#111',38);
  o+=burst(540,1330,110*back(P(t,T.adv,.3)),P(t,T.adv,.2),'?',YEL);
  return {svg:o,head:TX.h0,hp:P(t,T.adv-.2,.3)}}
function s1(t){ // the number is swapped for the hidden IMSI
  let o='';const n=P(t,T.number,.3), db=P(t,T.db,.35), im=P(t,T.imsi,.35);
  o+=`<g transform="translate(540,470) scale(${back(n)})" opacity="${n}"><rect x="-250" y="-60" width="500" height="120" rx="24" fill="${CARD}" stroke="${EDGE}" stroke-width="4"/>${icon('device-mobile-fill',-190,0,64,'#C4CAD2')}${txt(40,16,TX.number,46,'#fff',1,'middle','Pop')}</g>`;
  o+=`<g transform="translate(540,800)" opacity="${db}"><rect x="-420" y="-170" width="840" height="340" rx="26" fill="#0E1116" stroke="${EDGE}" stroke-width="4"/>${icon('database-fill',-360,-120,56,MUT)}${txt(-310,-104,TX.db,30,MUT,1,'start','Pop')}`;
  const rows=[['98••• •••01','404 •• •••• 1123'],[TX.number,'404 •• •••• 5871'],['97••• •••44','405 •• •••• 0918']];
  rows.forEach((r,i)=>{const y=-40+i*80,hl=i==1&&db>0.6;o+=`<rect x="-390" y="${y-34}" width="780" height="68" rx="12" fill="${hl?'rgba(251,191,36,.18)':'#151920'}" stroke="${hl?YEL:'transparent'}" stroke-width="4"/>${txt(-210,y+12,r[0],32,'#E5E7EB',1,'middle','Pop')}${txt(30,y+12,'→',34,MUT,1,'middle','Pop')}${txt(220,y+12,r[1],32,hl?YEL:'#9AA3AF',1,'middle','Pop')}`});
  o+=`</g>`;
  if(db>0.6){const a=P(t,T.imsi-.4,.4);o+=`<path d="M760 860 Q 860 1000 700 1120" stroke="${YEL}" stroke-width="8" fill="none" stroke-dasharray="${400}" stroke-dashoffset="${400*(1-a)}"/>`}
  o+=`<g transform="translate(540,1240) scale(${back(im)})" opacity="${im}"><path d="M-170 -110 L120 -110 L170 -60 L170 110 L-170 110 Z" fill="#E5E7EB" stroke="#9AA3AF" stroke-width="5"/><rect x="-80" y="-60" width="160" height="120" rx="16" fill="url(#gold)"/>
    ${txt(0,-70,TX.sim,26,'#374151',1,'middle','Pop')}</g>`+chip(540,1400,'IMSI: 404 •• •••• 5871',YEL,'#1E293B',38,im,back(im));
  return {svg:o,head:TX.h1,hp:P(t,BS[1]+.02,.25)}}
function s2(t){ // location update, paging, answer
  let o=mapBg();const zones=[[300,700,'A'],[700,700,'B'],[520,1080,'C']];
  const mv=eio(P(t,T.move,.9)), z=mv>.5?1:0;
  zones.forEach(([x,y,n],i)=>{const on=i==z&&t>T.page;o+=`<polygon points="${[0,1,2,3,4,5].map(k=>`${x+200*Math.cos(k*Math.PI/3)},${y+200*Math.sin(k*Math.PI/3)}`).join(' ')}" fill="${i==z?'rgba(94,234,212,.08)':'rgba(255,255,255,.02)'}" stroke="${i==z?CYA:EDGE}" stroke-width="5"/>${txt(x,y-150,TX.area+' '+n,30,i==z?CYA:MUT)}`;
    [[-80,-40],[90,10],[-20,90]].forEach(([dx,dy],k)=>{o+=tower(x+dx,y+dy+60,.55,on?((t*1.3+k*.2)%1):0)})});
  const px=lerp(330,640,mv),py=lerp(760,800,mv); o+=phoneAt(px,py,.8,t>T.reply?1:0);
  const rp=P(t,T.report,.3); if(rp>0&&t<T.page)o+=`<circle cx="${px}" cy="${py}" r="${40+120*((t*1.5)%1)}" fill="none" stroke="${YEL}" stroke-width="5" opacity="${1-(t*1.5)%1}"/>`;
  o+=bubble(px,py-130,TX.here,rp*(1-P(t,T.page-.2,.2)),back(rp),YEL,'#1E293B',34);
  o+=`<g transform="translate(540,1380)" opacity="${P(t,T.report+.3,.3)}"><rect x="-300" y="-44" width="600" height="88" rx="16" fill="#0E1116" stroke="${EDGE}" stroke-width="4"/>${icon('database-fill',-250,0,44,MUT)}${txt(20,12,TX.lastSeen+' '+(t>T.report+.3?'B':'A'),32,'#fff')}</g>`;
  o+=bubble(px,py-130,TX.yes,P(t,T.reply,.25),back(P(t,T.reply,.3)),GRN,'#06260F',36);
  return {svg:o,head:TX.h2,hp:P(t,BS[2]+.02,.25)}}
function s3(t){ // the SIM's secret key and the puzzle
  let o='';const k=P(t,T.key,.4), pz=P(t,T.puzzle,.6), an=P(t,T.answer,.5);
  o+=tower(540,560,1,pz>0&&pz<1?pz:0,YEL);
  o+=`<g transform="translate(540,1020)"><path d="M-260 -200 L170 -200 L260 -110 L260 200 L-260 200 Z" fill="#E5E7EB" stroke="#9AA3AF" stroke-width="6"/><rect x="-150" y="-110" width="300" height="220" rx="26" fill="url(#gold)"/>
    ${[-60,0,60].map(y=>`<line x1="-150" y1="${y}" x2="150" y2="${y}" stroke="#B8860B" stroke-width="5"/>`).join('')}<line x1="0" y1="-110" x2="0" y2="110" stroke="#B8860B" stroke-width="5"/></g>`;
  const kx=540+Math.sin(Math.min(1,k)*Math.PI)*160, kOut=k>0&&k<1;
  o+=`<g transform="translate(${kx},1020)">${icon('key-fill',0,0,110,'#7C2D12')}</g>`;
  if(kOut)o+=icon('x-bold',740,1020,90,RED,`opacity="${Math.sin(k*Math.PI)}"`);
  o+=chip(540,1300,TX.never,RED,'#fff',36,P(t,T.key+.3,.3));
  if(pz>0){const y=lerp(620,860,eo(pz));o+=chip(540,y,TX.puzzle,'#334155','#fff',40,pz<1?1:1-an)}
  if(an>0){const y=lerp(860,620,eo(an));o+=chip(540,y,TX.answer,GRN,'#06260F',40,1)}
  o+=chip(540,1420,TX.real,GRN,'#06260F',44,P(t,T.answer+.5,.3),back(P(t,T.answer+.5,.35)));
  return {svg:o,head:TX.h3,hp:P(t,BS[3]+.02,.25)}}
function s4(t){ // voice cut into 20 ms slices, 50 a second
  let o='';const c=P(t,T.cut,.5), f=P(t,T.fifty,.4), nb=P(t,T.numbers,.5);
  o+=`<g opacity="${1-nb*.8}">`+wave(80,1000,700,130,t,CYA,7)+'</g>';
  for(let k=0;k<12;k++){const x=120+k*75;o+=`<line x1="${x}" y1="540" x2="${x}" y2="${lerp(540,860,eo(c))}" stroke="${YEL}" stroke-width="4" opacity="${c}"/>`}
  o+=chip(195,500,'20 ms',YEL,'#1E293B',30,c);
  const cnt=Math.round(50*eo(f)); o+=txt(540,1050,TX.oneSec+' = '+cnt,72,'#fff',f,'middle','Pop');
  for(let k=0;k<10;k++){const x=150+(k%5)*190,y=1200+Math.floor(k/5)*110;o+=blk(x,y,back(P(t,T.numbers+k*.05,.3)),P(t,T.numbers+k*.05,.2))}
  return {svg:o,head:TX.h4,hp:P(t,BS[4]+.02,.25)}}
function s5(t){ // air to the tower, then light in hair-thin fibre
  let o='';const fb=P(t,T.fibre,.4), h=P(t,T.hair,.4);
  o+=phoneAt(170,1100,1,1)+tower(360,820,1.4,(t*1.2)%1);
  for(let k=0;k<5;k++){const u=((t*1.1)+k/5)%1;if(fb<1)o+=blk(lerp(200,350,u),lerp(1040,640,u),.6,1-fb)}
  o+=chip(260,1250,TX.air,'#334155','#fff',34,1-fb*.6);
  o+=`<path d="M360 840 L360 960 L1040 960" stroke="#1F2937" stroke-width="54" fill="none"/><path d="M360 840 L360 960 L1040 960" stroke="${CYA}" stroke-width="14" fill="none" opacity="${.25+.5*fb}"/>`;
  if(fb>0)for(let k=0;k<6;k++){const u=((t*1.6)+k/6)%1,x=lerp(360,1040,u);o+=`<circle cx="${x}" cy="960" r="12" fill="#fff" opacity="${fb}"/><circle cx="${x}" cy="960" r="30" fill="${CYA}" opacity="${fb*.5}" filter="url(#glow2)"/>`}
  o+=chip(760,880,TX.light,CYA,'#06262A',36,fb);
  if(h>0){o+=`<g opacity="${h}"><path d="M560 1180 C 680 1120 820 1240 980 1170" stroke="#8B5A2B" stroke-width="5" fill="none"/><line x1="560" y1="1240" x2="980" y2="1240" stroke="${CYA}" stroke-width="5"/>${txt(770,1310,TX.hair,34,'#fff')}</g>`}
  return {svg:o,head:TX.h5,hp:P(t,BS[5]+.02,.25)}}
function s6(t){ // handover: tower to tower on a bus
  let o='';const u=cl((t-BS[6])/(END[6]-BS[6]));const bx=lerp(60,1020,u);
  o+=`<rect x="0" y="1150" width="1080" height="120" fill="#1A1D22"/><line x1="0" y1="1210" x2="1080" y2="1210" stroke="#4B525C" stroke-width="6" stroke-dasharray="40 30" stroke-dashoffset="${t*300}"/>`;
  const tw=[200,540,880], near=bx<370?0:bx<710?1:2;
  tw.forEach((x,i)=>o+=tower(x,820,1.1,i==near?(t*1.2)%1:0));
  o+=`<line x1="${bx}" y1="1100" x2="${tw[near]}" y2="650" stroke="${YEL}" stroke-width="8"/>`+`<g transform="translate(${bx},1130)">${icon('bus-fill',0,0,190,ORG)}</g>`;
  [370,710].forEach(x=>{const a=cl(1-Math.abs(bx-x)/60);if(a>0)o+=chip(x,520,TX.handover,YEL,'#1E293B',44,a,1+.1*a)});
  o+=chip(540,1360,TX.notice,'#334155','#fff',34,P(t,T.notice,.3));
  return {svg:o,head:TX.h6,hp:P(t,BS[6]+.02,.25)}}
function s7(t){ // the pieces join back into your voice in Madurai
  let o=mapBg()+city(MD_,TX.cityB);const j=P(t,BS[7],END[7]-BS[7]-.6), h=P(t,T.hello2,.3);
  for(let k=0;k<10;k++){const sx=150+(k%5)*190,sy=520+Math.floor(k/5)*110;o+=blk(lerp(sx,540,eo(j)),lerp(sy,800,eo(j)),lerp(.8,.2,eo(j)),1-eo(j))}
  o+=`<g opacity="${eo(j)}">`+wave(160,920,820,110,t,GRN,7)+'</g>';
  o+=phoneAt(760,1080,1.3,h)+bubble(700,900,TX.hello2,h,back(h),GRN,'#06260F',44);
  return {svg:o,head:TX.h7,hp:P(t,BS[7]+.02,.25)}}
function s8(t){ // like + subscribe outro
  let o='';const t0=BS[8];
  o+=`<g transform="translate(540,${CFG.tamilLogo?1400:1380}) scale(${back(P(t,T.comment,.3))})" opacity="${P(t,T.comment,.3)*(1-P(t,T.like-.3,.3))}">${icon('chat-circle-dots-fill',-0,-120,110,YEL)}${txt(0,20,TX.comment,40,'#fff')}</g>`;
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
window.cover=function(){window.COVER=1;render(CUE.cut+.8);hd.style.display='none';cp.innerHTML='';document.getElementById('tag').style.display='none';
  const f=CFG.coverFont, fs=f=='Mont'?150:120;
  sv.innerHTML+=`<text x="540" y="1560" text-anchor="middle" font-family="${f}" font-weight="900" font-size="${fs}" fill="#fff" stroke="#07080a" stroke-width="12" paint-order="stroke">${CFG.cover[0]}</text>
  <text x="540" y="1730" text-anchor="middle" font-family="${f}" font-weight="900" font-size="${fs}" fill="${YEL}" stroke="#07080a" stroke-width="12" paint-order="stroke">${CFG.cover[1]}</text>`};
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
SFX += [S('pop', .2, .4), S('scan', c['go'], .35), S('ding', c['arrive'], .4), S('pop', c['adv'], .45),
        S('pop', c['number'], .4), S('scan', c['db'], .4), S('tick', c['db'] + .5, .35), S('chirp', c['imsi'], .45),
        S('servo', c['move'], .3), S('ping', c['report'], .45), S('hum', c['page'], .35), S('chirp', c['page'] + .3, .35), S('ding', c['reply'], .45),
        S('lock', c['key'], .5), S('error', c['key'] + .3, .35), S('glitch', c['puzzle'], .35), S('ding', c['answer'], .45), S('stamp', c['answer'] + .5, .55),
        S('scan', c['cut'], .4), S('tick', c['fifty'], .35), S('tick', c['fifty'] + .25, .35), S('tick', c['fifty'] + .5, .35), S('keys', c['numbers'], .35),
        S('whoosh', c['fibre'] - .1, .35), S('hum', c['fibre'], .35), S('pop', c['hair'], .4), S('switch', c['notice'] - .8, .4), S('ding', c['hello2'], .45),
        S('pop', c['comment'], .4), S('pop', c['like'], .45), S('ding', c['like'] + .25, .4), S('pop', c['sub'], .4), S('click', c['sub'] + .6, .7), S('ding', c['sub'] + .65, .45)]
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
