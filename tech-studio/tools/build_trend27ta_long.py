"""trend27ta: '2027 டெக் மாற்றங்கள்' full Tamil long video (16:9, Halftone Dossier look of usb01, ElevenLabs Orus).
Page = knight01 head (resized) + usb01 helpers/engine + hf/trend27ta-long/kit27.js (data-driven scenes defined below).
Usage: python3 tools/build_trend27ta_long.py            (STILLS=auto -> one still per scene in hf/trend27ta-long/out)"""
import json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_assets

D = Path('hf/trend27ta-long'); U = Path('hf/usb01-long')
for f in ['host.js']: shutil.copy(U / f, D / f)
if not (D / 'fonts').exists(): shutil.copytree(U / 'fonts', D / 'fonts')
tl = json.load(open('src/episodes/trend27ta-long.timeline.json'))
BE = tl['beats']
B = lambda b: round(BE[b]['start'], 3)
W = lambda b, w: round(BE[b]['start'] + BE[b]['words'][w]['s'], 3)
DUR = round(BE[-1]['start'] + BE[-1]['vo'] + 2.5, 2)

# ---------------- scene plan ----------------
S = []   # (t0, scene dict)
def sc(t0, bg='cream', *els, cx=1000, cy=560):
    S.append([t0, {'bg': bg, 'cx': cx, 'cy': cy, 'els': list(els)}])
def card(t0, n, title): S.append([t0, {'card': [f'{n:02d} / 10', title]}])
def e(k, at, **kw): return dict(k=k, at=at, **kw)
LG = set()
def L(ref): LG.add(ref); return ref

# HOOK
sc(B(0), 'dark',
   e('card', W(0, 0), x=520, y=520, w=420, h=360, logo=L('ph:student-fill|#3B82F6'), title='Junior Dev', sub='வேலை ↓', col='blue'),
   e('card', W(0, 6), x=1000, y=520, w=420, h=360, prop='ram', ps=.42, title='RAM விலை', sub='×4 ↑', col='orange'),
   e('card', W(0, 14), x=1480, y=520, w=420, h=360, logo=L('ph:skull-fill|#EF4444'), title='AI + Hacking', sub='zero-day', col='red'),
   e('stamp', W(0, 13), s='2027?', x=1000, y=830, size=80))
sc(B(1), 'blue',
   e('count', W(1, 0), x=1000, y=470, from_=2026, to=2027, fmt='raw', size=260, col='orange', dur=.8, label='டெக் உலகம் எப்படி இருக்கும்?'),
   e('bubble', W(1, 9), x=1000, y=780, s='“எதிர்காலத்தை கணிக்க ஒரே வழி: அதை உருவாக்குறது”', size=40, out=None),
   e('tag', W(1, 16), x=1500, y=890, s='ALAN KAY · 1971', size=28))
sc(B(2), 'cream',
   e('term', W(2, 2), x=760, y=600, w=860, h=470, title='ai-agent ~ writing code', lines=[['> generating 2,000 lines...', 'green', W(2, 2)], ['function pay(u){ ... }', '#E2E8F0', W(2, 3)], ['class Order { ... }', '#E2E8F0', W(2, 4)], ['tests: 214 passed', 'green', W(2, 5)]]),
   e('popup', W(2, 7), x=1440, y=620, title='AI wrote 2,000 lines', body='merge to main?', a='REJECT', b='APPROVE', w=600, click=W(2, 11)),
   e('head', W(2, 6), s='மனுஷங்க வேலை = Approve?', y=255, max=90, sh='blue'))
sc(B(3), 'green',
   e('prop', W(3, 0), name='shield', n='✓', x=1000, y=520, sc=1.5),
   e('head', W(3, 0), s='பயப்பட வேண்டாம்!', y=255, max=110, sh='green'),
   e('tag', W(3, 6), x=1000, y=820, s='புரிஞ்சுகிட்டா = ஜெயிக்கலாம்', size=36, fill='green'))
sc(B(4), 'dark',
   e('count', W(4, 7), x=1000, y=520, from_=1, to=10, size=300, col='orange', dur=.9, label='பெரிய மாற்றங்கள் · 2027'),
   *[e('logo', W(4, 8) + k * .12, name=L(r), x=420 + k * 130, y=820, size=70, plate=True) for k, r in enumerate(
       ['ph:student-fill|#3B82F6', 'ph:git-pull-request-bold|#EF4444', 'ph:package-fill|#FF6B00', 'ph:bug-fill|#EF4444', 'ph:robot-fill|#3B82F6',
        'ph:memory-fill|#10B981', 'ph:hard-drives-fill|#0F172A', 'ph:planet-fill|#3B82F6', 'ph:shield-warning-fill|#EF4444', 'ph:person-arms-spread-fill|#FF6B00'])],
   e('stamp', W(4, 12), s='DECODE', x=1500, y=300, size=80, col='orange'))
# CH1
card(B(5), 1, 'Junior Developer-க்கு End-ஆ?')
sc(W(5, 2), 'cream',
   e('head', W(5, 2), s='IT JOB MARKET', y=255, max=110),
   e('logo', W(5, 6), name=L('ph:graduation-cap-fill|#0F172A'), x=640, y=560, size=170, label='college முடிச்சு'),
   e('prop', W(5, 8), name='laptop', x=1250, y=560, sc=.9),
   e('stamp', W(5, 18), s='கசப்பான உண்மை', x=1000, y=820, size=70))
sc(B(6), 'dark',
   e('head', W(6, 0), s='Entry level coder வேலைகள் ↓', y=255, max=80, sh='red'),
   e('tag', W(6, 8), x=1580, y=760, s='STANFORD · ADP PAYROLL DATA', size=28, fill='cream', col='ink'),
   e('line', W(6, 8), x=480, y=440, w=900, h=360, pts=[[0, .55], [.25, .75], [.45, .95], [.7, .8], [1, .62]], col='red', dur=2.2, label='வயசு 22–25 · software developers', xl=[[.05, '2018'], [.45, '2022'], [.95, '2025']]),
   e('count', W(6, 22), x=1580, y=560, from_=0, to=20, pre='-', suf='%', size=170, col='red', dur=.8, label='உச்சத்துல இருந்து'))
sc(B(7), 'blue',
   e('head', W(7, 0), s='நல்ல செய்தி: code வெள்ளம்', y=255, max=90, sh='blue'),
   e('term', W(7, 6), x=860, y=580, w=1000, h=480, title='AI-written code', fs=30, lh=46, lines=[[l, '#E2E8F0', W(7, 6) + k * .35] for k, l in enumerate(
       ['def checkout(cart):', '  total = sum(i.price for i in cart)', '  if total > 0: charge(total)', 'def refund(id): ...', 'def apply_coupon(c): ...', 'async function sync() { ... }', '// 10,000 more lines'])]),
   *[e('prop', W(7, 18) + k * .25, name='bug', x=x, y=y, sc=.9) for k, (x, y) in enumerate([(1300, 470), (1000, 620), (1350, 720)])],
   e('stamp', W(7, 19), s='BUGS?', x=1600, y=380, size=80))
sc(B(8), 'cream',
   e('head', W(8, 0), s='யாருக்கு அதிக சம்பளம்?', y=255, max=100),
   e('logo', W(8, 1), name=L('ph:bank-fill|#0F172A'), x=420, y=560, size=150, label='BANK'),
   e('bars', W(8, 7), x=900, y=430, w=760, bh=100, items=[['Tech', 100, 'blue', ''], ['Bank', 113, 'green', '+13%']], max=118, ats=[W(8, 9), W(8, 13)], lsize=46),
   e('tag', W(8, 18), x=1250, y=820, s='RANDSTAD REPORT · 2026', size=30))
sc(B(9), 'dark',
   e('head', W(9, 2), s='SLOP MAINTAINER', y=260, max=120, sh='orange'),
   e('sticky', W(9, 5), s='கிண்டல் பேரு!', x=1000, y=400, col='yellow', size=38),
   e('prop', W(9, 7), name='bug', x=760, y=640, sc=1.6),
   e('logo', W(9, 10), name=L('ph:wrench-fill|#FF6B00'), x=1180, y=640, size=150, plate=False))
sc(W(9, 12), 'green',
   e('card', W(9, 13), x=620, y=540, w=480, h=400, prop='keyboard', ps=.5, title='Code எழுதுறது', sub='முக்கியம்', col='blue'),
   e('card', W(9, 17), x=1380, y=540, w=480, h=400, logo=L('ph:magnifying-glass-fill|#10B981'), title='AI தப்பை கண்டுபிடி', sub='மதிப்பு அதிகம் ✓', col='green', tsize=40),
   e('stamp', W(9, 24), s='2027 SKILL', x=1380, y=850, size=70, col='green'))
# CH2
card(B(10), 2, 'Open Source நெருக்கடி')
sc(W(10, 2), 'cream',
   e('head', W(10, 2), s='OPEN SOURCE', y=255, max=110),
   *[e('logo', W(10, 3) + k * .15, name=L(r), x=520 + k * 230, y=520, size=120) for k, r in enumerate(['logos:python', 'logos:npm-icon', 'logos:curl', 'logos:github-icon', 'logos:docker-icon'])],
   e('logo', W(10, 11), name=L('ph:users-three-fill|#FF6B00'), x=1000, y=730, size=120, plate=False, label='அக்கறையா code அனுப்புற volunteers'))
sc(B(11), 'dark',
   e('head', W(11, 0), s='AI Pull Request வெள்ளம்', y=255, max=100, sh='red'),
   e('pile', W(11, 2), x=1000, y=640, n=22, dur=4.5, w=1100, h=330, label='AI PR #'),
   e('logo', W(11, 10), name=L('ph:person-simple-fill|#FFF8F0'), x=1700, y=620, size=180, plate=False, shake=W(11, 11)),
   e('stamp', W(11, 11), s='திணறல்!', x=1650, y=380, size=70))
sc(B(12), 'cream',
   e('tag', W(12, 0), x=1000, y=230, s='LINUX FOUNDATION SURVEY · OCT 2026', size=32),
   e('donut', W(12, 8), x=760, y=560, rad=180, pct=25, col='red', label='AI குப்பை PR (maintainers கணக்கு)'),
   e('pile', W(12, 6), x=1450, y=600, n=8, dur=1.6, w=420, h=380, label='PR #', col='orange'))
sc(W(12, 16), 'dark',
   e('head', W(12, 16), s='AI code-க்கு தடை', y=255, max=100, sh='red'),
   e('logo', W(12, 16), name=L('logos:zig'), x=680, y=560, size=170, label='ZIG'),
   e('logo', W(12, 23), name=L('simple-icons:netbsd|#F26711'), x=1320, y=560, size=170, label='NetBSD'),
   e('stamp', W(12, 21), s='NO AI', x=680, y=840, size=66),
   e('stamp', W(12, 26), s='NO AI', x=1320, y=840, size=66))
sc(B(13), 'blue',
   e('logo', W(13, 2), name=L('logos:tailwindcss-icon'), x=420, y=330, size=130, label='Tailwind CSS'),
   e('line', W(13, 6), x=700, y=330, w=800, h=330, pts=[[0, .9], [.3, .82], [.6, .7], [1, .54]], col='red', dur=1.5, label='docs-க்கு வர்ற மனுஷங்க', xl=[[.05, '2023'], [.95, '2026']]),
   e('count', W(13, 11), x=1650, y=470, from_=0, to=40, pre='-', suf='%', size=140, col='red', dur=.7),
   e('bubble', W(13, 15), x=760, y=850, s='AI-கிட்டயே கேட்டுக்கலாம்!', size=38),
   e('stamp', W(13, 21), s='வருமானம்?', x=1500, y=830, size=66))
# CH3
card(B(14), 3, 'Disposable Software')
sc(W(14, 2), 'cream',
   e('head', W(14, 4), s='மாசா மாசம் subscription', y=255, max=90),
   e('bill', W(14, 6), title='BG REMOVER') if False else e('win', W(14, 6), x=480, y=560, title='Photo BG Remover', body='₹ / மாசம்', w=440, h=280, col='blue'),
   e('win', W(14, 12), x=1000, y=560, title='Billing App', body='₹ / மாசம்', w=440, h=280, col='orange'),
   e('win', W(14, 24), x=1520, y=560, title='CRM Software', body='₹ லட்சக்கணக்கு', w=440, h=280, col='red'),
   e('tag', W(14, 17), x=1000, y=840, s='₹100 – ₹1,000 / மாசம்', size=40, fill='red'))
sc(B(15), 'blue',
   e('bubble', W(15, 9), x=640, y=420, s='எனக்கு ஒரு billing app வேணும்', size=40, right=True),
   e('logo', W(15, 11), name=L('ph:chat-teardrop-dots-fill|#3B82F6'), x=640, y=700, size=150, label='AI chatbot'),
   e('arrow', W(15, 13), x1=820, y1=700, x2=1150, y2=600, col='ink'),
   e('win', W(15, 14), x=1450, y=560, title='MY Billing App', body='Ready ✓', w=480, h=320, col='green'),
   e('stamp', W(15, 15), s='உங்களுக்காகவே', x=1450, y=850, size=64, col='green'))
sc(B(16), 'green',
   e('sticky', W(16, 0), s='எங்க கணிப்பு', x=1000, y=230, col='yellow', size=44),
   e('prop', W(16, 4), name='server', x=620, y=580, sc=.85),
   e('win', W(16, 10), x=1080, y=520, title='Own CRM', body='சொந்த server-ல', w=440, h=260, col='green'),
   *[e('logo', W(16, 22) + k * .15, name=L('ph:app-window-fill|#64748B'), x=1450 + (k % 2) * 170, y=430 + (k // 2) * 190, size=110, shake=W(16, 28)) for k in range(4)],
   e('stamp', W(16, 27), s='போட்டி!', x=1540, y=860, size=70))
# CH4
card(B(17), 4, 'Slopsquatting ஆபத்து')
sc(W(17, 2), 'dark',
   e('logo', W(17, 2), name=L('logos:npm-icon'), x=360, y=330, size=130),
   e('term', W(17, 2), x=1050, y=560, w=1000, h=520, title='terminal', fs=32, lh=48, lines=[['$ npm install my-small-app', 'green', W(17, 3)]] + [[f'+ package-{k:03d}', '#CBD5E1', W(17, 10) + k * .18] for k in range(1, 8)]),
   e('count', W(17, 13), x=360, y=700, from_=0, to=100, suf='+', size=130, col='orange', dur=1.2, label='external packages'))
sc(B(18), 'dark',
   e('tag', W(18, 1), x=1000, y=230, s='MAY 2026 · MINI SHAI-HULUD WORM', size=34, fill='red'),
   *[e('prop', W(18, 4) + k * .1, name='pkg', x=480 + k * 240, y=560, sc=.9, col='#D6A26B', shake=W(18, 16)) for k in range(5)],
   e('prop', W(18, 6), name='worm', x=600, y=430, anim='slideL', sc=1.2),
   e('logo', W(18, 8), name=L('simple-icons:tanstack|#FF6B00'), x=460, y=830, size=90, label='TanStack', lsize=28),
   e('count', W(18, 10), x=1200, y=860, from_=0, to=160, suf='+', size=120, col='red', dur=1, label='packages தாக்கப்பட்டது'),
   e('logo', W(18, 13), name=L('logos:npm-icon'), x=1620, y=830, size=80),
   e('logo', W(18, 14), name=L('logos:pypi'), x=1760, y=830, size=80))
sc(B(19), 'cream',
   e('head', W(19, 4), s='SLOPSQUATTING', y=255, max=120, sh='red'),
   e('tag', W(19, 5), x=1000, y=370, s='USENIX SECURITY 2025 STUDY', size=30),
   e('bars', W(19, 13), x=800, y=470, w=820, bh=110, items=[['Open source AI', 21.7, 'red', '≈ 20%'], ['Commercial AI', 5.2, 'orange', '≈ 5%']], max=24, ats=[W(19, 14), W(19, 24)], lsize=42),
   e('text', W(19, 17), x=1000, y=820, s='நிஜத்துல இல்லாத package பெயர்கள்', size=46, col='red'))
sc(B(20), 'dark',
   e('bubble', W(20, 0), x=700, y=330, s='pip install fast-json-helpr', size=38),
   e('prop', W(20, 2), name='pkg', x=700, y=620, sc=1.4, col='#7F1D1D', label='FAKE NAME'),
   e('prop', W(20, 4), name='bug', x=700, y=560, sc=1.3),
   e('prop', W(20, 0), name='hacker', x=1450, y=560, sc=.9),
   e('stamp', W(20, 16), s='HACKED', x=1000, y=820, size=110))
sc(B(21), 'green',
   e('term', W(21, 0), x=900, y=520, w=960, h=380, title='my-utils.js', fs=36, lh=56, lines=[['function isEven(n) {', '#E2E8F0', W(21, 6)], ['  return n % 2 === 0;', 'green', W(21, 7)], ['}', '#E2E8F0', W(21, 8)]]),
   e('mark', W(21, 9), ok=True, x=1500, y=520, s=1.6),
   e('tag', W(21, 4), x=900, y=820, s='தேவையில்லாத package ✗  ·  சின்ன code நாமே ✓', size=34, fill='green'))
# CH5
card(B(22), 5, 'AI Agents → Harness')
sc(W(22, 2), 'blue',
   e('head', W(22, 2), s='AI AGENTS', y=255, max=110, sh='blue'),
   *[e('logo', W(22, 12) + k * .2, name=L('ph:robot-fill|#3B82F6'), x=x, y=y, size=110) for k, (x, y) in enumerate([(1000, 470), (700, 650), (1300, 650), (850, 860), (1150, 860)])],
   e('tag', W(22, 18), x=1000, y=640, s='MULTI-AGENT SWARM', size=32, fill='blue'))
sc(B(23), 'cream',
   e('logo', W(23, 0), name=L('logos:jetbrains-icon'), x=360, y=520, size=150, label='JetBrains survey 2026'),
   e('donut', W(23, 3), x=900, y=500, rad=170, pct=90, col='blue', label='வாரா வாரம் AI agents'),
   e('donut', W(23, 13), x=1440, y=500, rad=170, pct=68, col='orange', label='தினமும்'))
sc(B(24), 'dark',
   e('sticky', W(24, 0), s='எங்க கணிப்பு', x=1000, y=230, col='yellow', size=44),
   e('logo', W(24, 3), name=L('logos:claude-icon'), x=600, y=520, size=150),
   e('logo', W(24, 3) + .2, name=L('logos:openai-icon'), x=1000, y=520, size=150),
   e('logo', W(24, 3) + .4, name=L('logos:google-gemini'), x=1400, y=520, size=150),
   e('text', W(24, 8), x=1000, y=760, s='≈  ≈  ≈   ஒரே அளவு திறமை', size=54, col='cream'),
   e('stamp', W(24, 16), s='HARNESS', x=1000, y=880, size=80, col='orange'))
sc(B(25), 'green',
   e('prop', W(25, 0), name='gpu', x=1000, y=560, sc=.75, label='AI'),
   *[e('card', W(25, 3 + k), x=x, y=y, w=330, h=250, logo=L(r), lsize=90, title=t, tsize=38, col='green') for k, (r, t, x, y) in enumerate([
       ('ph:scales-fill|#0F172A', 'LAW', 420, 380), ('ph:first-aid-kit-fill|#EF4444', 'MEDICINE', 1580, 380), ('ph:factory-fill|#64748B', 'FACTORY', 420, 760), ('ph:code-bold|#3B82F6', 'CODING', 1580, 760)])],
   e('stamp', W(25, 11), s='RULES ✓', x=1000, y=870, size=70, col='green'))
# CH6
card(B(26), 6, 'RAMageddon')
sc(W(26, 2), 'dark',
   e('prop', W(26, 2), name='ram', x=1000, y=560, sc=1.3, shake=W(26, 7)),
   e('stamp', W(26, 7), s='RAMAGEDDON', x=1000, y=300, size=110))
sc(B(27), 'cream',
   e('prop', W(27, 0), name='ram', x=560, y=560, sc=.8),
   e('count', W(27, 4), x=1250, y=470, from_=0, to=70, pre='$', size=150, col='green', dur=.6, label='≈ ₹7,000 (32GB DDR5, US)'),
   e('arrow', W(27, 13), x1=1250, y1=640, x2=1250, y2=760, col='red'),
   e('count', W(27, 14), x=1250, y=880, from_=1, to=4, pre='×', suf='+', size=130, col='red', dur=.6),
   e('tag', W(27, 0), x=1600, y=250, s='≈ ₹95 / $ · APPROX', size=26))
sc(W(27, 19), 'blue',
   e('logo', W(27, 19), name=L('logos:raspberry-pi'), x=560, y=540, size=200, label='Raspberry Pi 5 · 16GB'),
   e('count', W(27, 25), x=1150, y=560, from_=0, to=120, pre='$', size=150, col='green', dur=.6),
   e('arrow', W(27, 28), x1=1300, y1=520, x2=1450, y2=520, col='red'),
   e('count', W(27, 29), x=1640, y=560, from_=120, to=385, pre='$', size=150, col='red', dur=1))
sc(B(28), 'cream',
   e('prop', W(28, 3), name='gpu', x=650, y=520, sc=.9, label='AI GPU'),
   e('tag', W(28, 7), x=650, y=820, s='HBM = High Bandwidth Memory', size=32, fill='orange'),
   e('logo', W(28, 11), name=L('logos:samsung'), x=1350, y=360, size=230, plate=False),
   e('logo', W(28, 12), name=L('logos:sk-hynix'), x=1350, y=520, size=200, plate=False),
   e('logo', W(28, 14), name=L('logos:micron'), x=1350, y=680, size=200, plate=False),
   e('stamp', W(28, 21), s='AI FIRST', x=1350, y=860, size=70))
sc(B(29), 'dark',
   e('count', W(29, 2), x=650, y=520, from_=2026, to=2027, fmt='raw', size=200, col='red', dur=.6, label='தட்டுப்பாடு தொடரும்'),
   e('arrow', W(29, 4), x1=900, y1=500, x2=1150, y2=500, col='cream'),
   e('count', W(29, 5), x=1400, y=520, from_=2027, to=2028, fmt='raw', size=200, col='green', dur=.6, label='விலை இறங்க ஆரம்பிக்கும்?'),
   e('tag', W(29, 10), x=1000, y=820, s='ANALYSTS (TRENDFORCE) FORECAST', size=30, fill='cream', col='ink'))
# CH7
card(B(30), 7, 'Self-Hosting')
sc(W(30, 2), 'cream',
   e('sticky', W(30, 4), s='எங்க பார்வை', x=1000, y=230, col='yellow', size=44),
   e('prop', W(30, 2), name='server', x=1000, y=580, anim='drop'),
   e('arrow', W(30, 8), x1=1250, y1=800, x2=1250, y2=420, col='green'))
sc(B(31), 'dark',
   e('prop', W(31, 0), name='bill', x=700, y=560, shake=W(31, 2)),
   e('logo', W(31, 6), name=L('ph:cloud-fill|#94A3B8'), x=1300, y=420, size=200, plate=False),
   e('stamp', W(31, 2), s='SHOCK BILL', x=1300, y=720, size=90))
sc(W(31, 9), 'blue',
   e('prop', W(31, 11), name='server', x=620, y=560, sc=.9),
   e('tag', W(31, 14), x=620, y=860, s='சொந்த VPS · மாச வாடகை', size=32, fill='blue'),
   e('logo', W(31, 18), name=L('logos:docker-icon'), x=1150, y=420, size=140, label='Docker'),
   e('logo', W(31, 19), name=L('simple-icons:coolify|#6B16ED'), x=1500, y=420, size=140, label='Coolify'),
   *[e('logo', W(31, 25) + k * .15, name=L('ph:app-window-fill|#3B82F6'), x=1150 + k * 175, y=740, size=100) for k in range(3)])
sc(B(32), 'green',
   e('line', W(32, 0), x=420, y=330, w=650, h=360, pts=[[0, .1], [.5, .15], [.75, .4], [1, .98]], col='orange', dur=1, label='App viral traffic'),
   e('win', W(32, 7), x=1450, y=480, title='Monthly bill', body='FIXED ✓', w=440, h=260, col='green'),
   e('sticky', W(32, 15), s='ஆனா server பொறுப்பு உங்க தலையில!', x=1000, y=850, col='yellow', size=38),
   e('logo', W(32, 17), name=L('ph:wrench-fill|#0F172A'), x=1600, y=780, size=110, plate=False))
# CH8
card(B(33), 8, 'விண்வெளியில் Data Center')
sc(W(33, 2), 'dark',
   e('prop', W(33, 2), name='earth', x=1000, y=640, rad=260),
   e('prop', W(33, 6), name='satellite', x=1000, y=300, sc=.9, float=14),
   e('stamp', W(33, 7), s='நிஜம்!', x=1550, y=380, size=100, col='orange'))
sc(B(34), 'cream',
   e('prop', W(34, 0), name='gauge', x=600, y=600) if False else e('logo', W(34, 0), name=L('ph:lightning-fill|#FBBF24'), x=560, y=520, size=190, label='மின்சாரம் பத்தல'),
   e('logo', W(34, 2), name=L('ph:thermometer-hot-fill|#EF4444'), x=1000, y=520, size=190, label='cooling பிரச்சனை'),
   e('arrow', W(34, 8), x1=1300, y1=700, x2=1600, y2=330, col='blue'),
   e('prop', W(34, 9), name='satellite', x=1620, y=300, sc=.55))
sc(B(35), 'dark',
   e('orbit', W(35, 0), x=760, y=580, rad=170, n=160, spread=220, dur=3),
   e('logo', W(35, 0), name=L('simple-icons:spacex|#FFF8F0'), x=1450, y=330, size=260, plate=False),
   e('count', W(35, 4), x=1450, y=600, from_=0, to=1000000, size=120, col='yellow', dur=1.4, label='satellites வரை (FCC application)'),
   e('tag', W(35, 7), x=1450, y=820, s='FCC · JAN 2026', size=30, fill='cream', col='ink'))
sc(W(35, 10), 'blue',
   e('logo', W(35, 10), name=L('logos:google-icon'), x=520, y=480, size=170, label='Project Suncatcher'),
   e('prop', W(35, 15), name='satellite', x=1250, y=480, sc=1.1, float=10),
   e('tag', W(35, 16), x=1250, y=800, s='TPU chips in orbit · TEST', size=34, fill='blue'))
sc(B(36), 'dark',
   e('prop', W(36, 0), name='satellite', x=600, y=480, sc=1, float=10),
   e('logo', W(36, 4), name=L('logos:nvidia'), x=600, y=760, size=120, label='H100', lcol='cream'),
   e('term', W(36, 8), x=1350, y=520, w=760, h=400, title='starcloud-1 · orbit', fs=30, lh=50, lines=[['$ train nanogpt', 'green', W(36, 8)], ['step 100  loss 2.91', '#E2E8F0', W(36, 12)], ['step 500  loss 1.74', '#E2E8F0', W(36, 13)], ['✓ trained in space', 'green', W(36, 14)]]),
   e('tag', W(36, 15), x=1350, y=820, s='STARCLOUD · DEC 2025', size=30, fill='cream', col='ink'))
# CH9
card(B(37), 9, 'AI Hacking போர்')
sc(B(38), 'cream',
   e('logo', W(38, 0), name=L('logos:claude-icon'), x=380, y=500, size=160, label='Claude Mythos Preview'),
   e('count', W(38, 4), x=900, y=470, from_=0, to=1000, suf='+', size=120, col='blue', dur=.7, label='open source projects'),
   e('count', W(38, 10), x=1450, y=470, from_=0, to=23019, size=120, col='orange', dur=1, label='பாதுகாப்பு ஓட்டைகள்?'),
   e('count', W(38, 18), x=1180, y=780, from_=0, to=6202, size=130, col='red', dur=.9, label='ஆபத்தானவை'),
   e('tag', W(38, 0), x=1000, y=230, s='ANTHROPIC · PROJECT GLASSWING · MAY 2026', size=30))
sc(B(39), 'dark',
   e('prop', W(39, 2), name='hacker', x=520, y=560, sc=.9),
   e('term', W(39, 5), x=1150, y=480, w=700, h=340, title='exploit.py', fs=30, lh=50, lines=[['# AI-generated', '#94A3B8', W(39, 5)], ['bypass_2fa(target)', 'red', W(39, 6)], ['mass_exploit(...)', 'red', W(39, 8)]]),
   e('logo', W(39, 14), name=L('logos:google-icon'), x=1600, y=780, size=110, label='Google GTIG', lcol='cream'),
   e('prop', W(39, 15), name='shield', n='✓', x=1150, y=780, sc=.9),
   e('stamp', W(39, 17), s='STOPPED', x=1150, y=480, size=100, col='green'))
sc(B(40), 'cream',
   e('logo', W(40, 7), name=L('logos:curl'), x=420, y=480, size=170),
   e('pile', W(40, 2), x=1150, y=540, n=12, dur=2, w=700, h=300, label='BUG REPORT #', col='orange'),
   e('stamp', W(40, 14), s='BUG BOUNTY: CLOSED', x=1150, y=820, size=70))
sc(W(40, 18), 'dark',
   e('logo', W(40, 18), name=L('ph:robot-fill|#10B981'), x=600, y=560, size=260, plate=False, label='AI defender', lcol='cream'),
   e('text', W(40, 24), x=1000, y=580, s='VS', size=160, col='orange'),
   e('logo', W(40, 18) + .3, name=L('ph:robot-fill|#EF4444'), x=1400, y=560, size=260, plate=False, label='AI attacker', lcol='cream'))
# CH10
card(B(41), 10, 'Humanoid Robots')
sc(W(41, 4), 'cream',
   *[e('prop', W(41, 6) + k * .12, name='robot', x=380 + k * 190, y=680, sc=.55, col=['#E2E8F0', '#CBD5E1'][k % 2]) for k in range(8)],
   e('count', W(41, 10), x=1000, y=300, from_=0, to=60000, size=140, col='orange', dur=1.2, label='2026-ல் விற்பனை (கணிப்பு)'),
   e('tag', W(41, 16), x=1500, y=880, s='JPMORGAN FORECAST', size=30))
sc(B(42), 'dark',
   e('tag', W(42, 0), x=1000, y=230, s='UNITREE · SHANGHAI DEBUT · AUG 2026', size=32, fill='cream', col='ink'),
   e('line', W(42, 3), x=480, y=330, w=900, h=420, pts=[[0, .1], [.2, .12], [.5, .6], [1, .97]], col='green', dur=1.2, label='முதல் நாள்'),
   e('count', W(42, 7), x=1600, y=500, from_=0, to=600, pre='+', suf='%', size=150, col='green', dur=1))
sc(W(42, 14), 'cream',
   e('logo', W(42, 14), name=L('simple-icons:tesla|#E31937'), x=420, y=480, size=170),
   e('logo', W(42, 16), name=L('ph:car-profile-fill|#0F172A'), x=850, y=520, size=220, plate=False, label='Model S · Model X'),
   e('stamp', W(42, 21), s='STOP', x=850, y=520, size=90),
   e('arrow', W(42, 23), x1=1080, y1=520, x2=1300, y2=520, col='orange'),
   e('prop', W(42, 25), name='robot', x=1520, y=640, sc=1),
   e('tag', W(42, 25), x=1520, y=890, s='OPTIMUS', size=40, fill='orange'))
sc(B(43), 'blue',
   e('prop', W(43, 6), name='house', x=600, y=600, sc=1.5),
   e('prop', W(43, 9), name='robot', x=1250, y=640, sc=.95, shake=W(43, 20)),
   e('tag', W(43, 7), x=1250, y=250, s='1X NEO · $20,000 ≈ ₹19 லட்சம்', size=36, fill='blue'),
   e('sticky', W(43, 19), s='??', x=1500, y=380, col='yellow', size=60))
sc(B(44), 'dark',
   e('prop', W(44, 3), name='operator', x=520, y=560),
   e('prop', W(44, 0), name='robot', x=1400, y=700, sc=.95),
   e('strings', W(44, 7), x=640, y=420, to=[[1340, 420], [1400, 430], [1460, 420], [1300, 560], [1500, 560]], col='orange'),
   e('stamp', W(44, 9), s='REMOTE', x=1000, y=260, size=90, col='orange'))
sc(W(44, 11), 'cream',
   e('progress', W(44, 12), x=1000, y=540, w=1100, pct=40, dur=2.5, label='முழுசா தானா வேலை செய்யுற robot', col='orange'),
   e('text', W(44, 19), x=1000, y=760, s='இன்னும் கொஞ்ச காலம்...', size=60, col='ink'))
# OUTRO
sc(B(45), 'green',
   e('head', W(45, 0), s='2027-ல எதிர்காலம் யாருக்கு?', y=255, max=90, sh='green'),
   e('logo', W(45, 11), name=L('ph:robot-fill|#3B82F6'), x=1000, y=560, size=200),
   e('card', W(45, 15), x=1450, y=480, w=420, h=230, title='வழி நடத்து', sub='✓', col='green', tsize=46),
   e('card', W(45, 18), x=1450, y=760, w=420, h=230, title='சரி பாரு', sub='✓', col='green', tsize=46))
sc(B(46), 'cream',
   *[e('logo', W(46, 1) + k * .08, name=L(r), x=760 + (k % 5) * 200, y=380 + (k // 5) * 220, size=90) for k, r in enumerate(
       ['ph:student-fill|#3B82F6', 'ph:git-pull-request-bold|#EF4444', 'ph:package-fill|#FF6B00', 'ph:bug-fill|#EF4444', 'ph:robot-fill|#3B82F6',
        'ph:memory-fill|#10B981', 'ph:hard-drives-fill|#0F172A', 'ph:planet-fill|#3B82F6', 'ph:shield-warning-fill|#EF4444', 'ph:person-arms-spread-fill|#FF6B00'])],
   e('bubble', W(46, 14), x=1150, y=850, s='Comment-ல சொல்லுங்க!', size=44))
sc(B(47), 'dark',
   e('buttons', W(47, 0), x=1000, y=560, likeAt=W(47, 2), subAt=W(47, 10)),
   e('text', W(47, 8), x=1000, y=330, s='</த>  TechDecoded தமிழ்', size=80, col='yellow'))
# times: resolve "from_" keyword, sort, fill t1
for s in S:
    for el in s[1].get('els', []):
        if 'from_' in el: el['from'] = el.pop('from_')
S.sort(key=lambda x: x[0])
for t0, s_ in S:   # lesson: no empty scene openings -> the earliest element lands at t0 + 0.1
    els = s_.get('els', [])
    if els:
        first = min(els, key=lambda x: x['at'])
        if first['at'] > t0 + .3: first['at'] = round(t0 + .1, 3)
SCN = []
for k, (t0, s) in enumerate(S):
    s['t0'] = t0; s['t1'] = S[k + 1][0] if k + 1 < len(S) else DUR + 1; SCN.append(s)
assert all(b['t0'] > a['t0'] for a, b in zip(SCN, SCN[1:])), [(a['t0'], b['t0']) for a, b in zip(SCN, SCN[1:]) if b['t0'] <= a['t0']]
LOGOS = {}
for ref in sorted(LG):
    r, _, col = ref.partition('|')
    LOGOS[ref] = kit_assets.icon(r, 200, col or None)
CARDS = [s for s in SCN if s.get('card')]
CHAP = [(s['t0'], s['card']) for s in CARDS]
# ---------------- META (dark intervals, cards, HUD chips, Max, wipes) ----------------
dark = [[s['t0'], s['t1']] for s in SCN if s.get('bg') == 'dark' or s.get('card')]
chips = [[0, CHAP[0][0], 'INTRO · 2027 டெக் மாற்றங்கள்', '10 TRENDS']]
for k, (t, c) in enumerate(CHAP):
    chips.append([t, CHAP[k + 1][0] if k + 1 < len(CHAP) else B(45), f'#{k + 1} · {c[1]}', '2027'])
chips.append([B(45), DUR + 1, 'OUTRO', 'LIKE'])
MAX = [[W(3, 0), B(4), {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'thumbs', 'extra': ['spark']}],
       [W(4, 11), B(5), {'brows': 'up', 'eyes': 'open', 'mouth': 'smile', 'arms': 'point'}],
       [W(9, 5), W(9, 12), {'brows': 'up', 'eyes': 'happy', 'mouth': 'grin', 'arms': 'shrug'}],
       [W(26, 7), B(27), {'brows': 'high', 'eyes': 'wide', 'mouth': 'shock', 'arms': 'hands-up', 'extra': ['bang']}],
       [W(43, 0), W(43, 6), {'brows': 'focused', 'eyes': 'squint', 'mouth': 'flat', 'arms': 'chin'}],
       [W(46, 0), B(47), {'brows': 'up', 'eyes': 'open', 'mouth': 'smile', 'arms': 'point', 'extra': ['question']}]]
cols = ['#FF6B00', '#3B82F6', '#0F172A', '#EF4444', '#10B981', '#FBBF24']
META = {'dark': dark, 'cards': [[s['t0'], s['t1']] for s in CARDS], 'chips': chips, 'max': MAX,
        'wipes': [[t, cols[k % len(cols)]] for k, (t, _) in enumerate(CHAP)] + [[B(45), '#10B981']]}
# captions (2 words)
chunks = []
for b in BE:
    ws = [{'w': w['w'], 's': round(b['start'] + w['s'], 3), 'e': round(b['start'] + w['e'], 3)} for w in b['words']]
    cur = []
    for w in ws:
        cur.append(w)
        if re.search(r'[.,:;?!…—]$', w['w']) or len(cur) >= 2 or sum(len(x['w']) + 1 for x in cur) >= 16:
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for k, ch in enumerate(chunks):
    t1 = chunks[k + 1][0]['s'] - .05 if k + 1 < len(chunks) else DUR
    if k + 1 < len(chunks) and t1 - ch[-1]['e'] > 1.2: t1 = ch[-1]['e'] + 1.2
    CH.append({'t0': round(ch[0]['s'] - .05, 3), 't1': round(t1, 3), 'w': ch})
STAMPS = [el['at'] for s in SCN for el in s.get('els', []) if el['k'] == 'stamp']
SH = [[s, 14, .3] for s in STAMPS] + [[c[0] + .05, 18, .3] for c in CHAP]
FL = [[c[0], .35] for c in CHAP]

# ---------------- page ----------------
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
eng = (U / 'engine.js').read_text().replace("'CASE No. 2026-USB-001'", "'TechDecoded தமிழ் · 2027 TECH'")
parts = [pre, (U / 'meta_head.js').read_text(), 'function buildAll() {\n', (U / 'helpers.js').read_text(), (U / 'helpers2.js').read_text(), (D / 'kit27.js').read_text(), eng]
body = ''.join(parts)
WT = [[round(b['start'] + w['s'], 3) for w in b['words']] for b in BE]
for k, v in {'__WT__': WT, '__CUTS__': {}, '__SCENES__': SCN, '__LOGOS__': LOGOS, '__CHUNKS__': CH, '__SHAKES__': SH, '__FLASHES__': FL, '__META__': META}.items():
    body = body.replace(k, json.dumps(v, ensure_ascii=False))
(D / 'build.html').write_text(head + body)
OUT = D / 'out'; OUT.mkdir(exist_ok=True)
page = (D / 'build.html').resolve()
print('DUR', DUR, 'scenes', len(SCN))
if os.environ.get('STILLS'):
    ts = [round(s['t1'] - .35, 2) for s in SCN] if os.environ['STILLS'] == 'auto' else [float(x) for x in os.environ['STILLS'].split(',')]
    js = "const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.error('pageerror',e.message));p.on('console',m=>{if(m.type()==='error')console.error('console',m.text())});await p.goto('file://%s');await p.waitForFunction(()=>window.READY===true,null,{timeout:180000});for(const t of %s){await p.evaluate(t=>window.render(t),t);await p.screenshot({path:'%s/st_'+t.toFixed(2)+'.png'});}await b.close();})();" % (page, json.dumps(ts), OUT.resolve())
    (OUT / 'st.cjs').write_text(js); subprocess.run(['node', str(OUT / 'st.cjs')], check=True); sys.exit(0)

# ---------------- audio: VO + music + auto SFX from the scene plan ----------------
SFX = [('whoosh', t - .15, .4) for t, _ in META['wipes']] + [('impact', c[0] + .05, .5) for c in CHAP]
for s in SCN:
    for el in s.get('els', []):
        k, t = el['k'], el['at']
        if k == 'stamp': SFX.append(('stamp', t - .02, .7))
        elif k in ('logo', 'card', 'prop', 'tag', 'sticky', 'bubble', 'win', 'mark'): SFX.append(('pop', t - .05, .25))
        elif k == 'count': SFX += [('tick', t + i * .12, .25) for i in range(int(min(1.2, el.get('dur', 1)) / .12))] + [('ding', t + el.get('dur', 1), .35)]
        elif k == 'term': SFX += [('type', L[2], .3) for L in el['lines']]
        elif k == 'pile': SFX += [('whoosh', t + i * .4, .2) for i in range(int(el.get('dur', 3) / .4))]
        elif k in ('line', 'bars', 'donut', 'progress', 'arrow'): SFX.append(('riser' if k != 'arrow' else 'whoosh', t, .25))
        elif k == 'popup': SFX += [('notify', t, .4), ('click', el['click'], .6), ('ding', el['click'] + .1, .4)]
        elif k == 'buttons': SFX += [('click', el['likeAt'], .6), ('click', el['subAt'], .6), ('ding', el['subAt'] + .3, .5)]
        if el.get('shake'): SFX.append(('error', el['shake'], .35))
SR = 48000
def load(p):
    rr = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(rr, dtype=np.float32).reshape(-1, 2).copy()
n = int(DUR * SR); mix = np.zeros((n, 2), np.float32)
vo = load('public/' + tl['vo'])[:n]; mix[:len(vo)] += vo
mu = load('public/' + tl['music'])[:n] * .12; mix[:len(mu)] += mu
cache = {}
for name, t, v in SFX:
    if t >= DUR: continue
    if name not in cache: cache[name] = load(f'hf/ast01-short/assets/sfx/{name}.wav')
    a = cache[name] * v; i = int(max(0, t) * SR); m = min(len(a), n - i); mix[i:i + m] += a[:m]
mix = np.tanh(mix * 1.1) / 1.1
with wave.open(str(OUT / 'mix.wav'), 'w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
# ---------------- picture: parallel workers, then concat ----------------
N = round(DUR * 30); P = int(os.environ.get('WORKERS', 4)); per = -(-N // P)
js = f'''const {{ chromium }} = require('playwright'); const {{ spawn }} = require('child_process');
const [a, b, out] = [parseInt(process.argv[2]), parseInt(process.argv[3]), process.argv[4]];
(async () => {{ const br = await chromium.launch({{ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] }});
 const p = await br.newPage({{ viewport: {{ width: 1920, height: 1080 }} }}); p.on('pageerror', e => console.error('pageerror', e.message));
 await p.goto('file://{page}'); await p.waitForFunction(() => window.READY === true, null, {{ timeout: 180000 }});
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p', out]);
 for (let f = a; f < b; f++) {{ await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({{ type: 'png' }}); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 600 === 0) console.log('frame', f); }}
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close(); }})();'''
(OUT / 'render.cjs').write_text(js)
procs = [subprocess.Popen(['node', str(OUT / 'render.cjs'), str(k * per), str(min(N, (k + 1) * per)), str((OUT / f'part{k}.mp4').resolve())]) for k in range(P)]
assert all(p.wait() == 0 for p in procs)
(OUT / 'parts.txt').write_text(''.join(f"file '{(OUT / f'part{k}.mp4').resolve()}'\n" for k in range(P)))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(OUT / 'parts.txt'), '-c', 'copy', str(OUT / 'video.mp4')], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'video.mp4'), '-i', str(OUT / 'mix.wav'), '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', str(OUT / 'trend27ta_long.mp4')], check=True)
print('done')
