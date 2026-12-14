HEAD = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'TA';src:url('catamaran-tamil-900-normal.woff2');unicode-range:U+0B80-0BFF}
@font-face{font-family:'TA';src:url('anton-latin-400-normal.woff2');unicode-range:U+0000-0B7F,U+20B9}
@font-face{font-family:'TB';src:url('baloo-thambi-2-tamil-800-normal.woff2');unicode-range:U+0B80-0BFF}
@font-face{font-family:'TB';src:url('montserrat-latin-900-normal.woff2');unicode-range:U+0000-0B7F}
@font-face{font-family:'AN';src:url('anton-latin-400-normal.woff2')}
*{margin:0;box-sizing:border-box}
body{width:1920px;height:1080px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 62% 50%,#1E3A6E 0%,#0B1730 55%,#050A18 100%)}
body:after{content:'';position:absolute;inset:0;background:radial-gradient(rgba(255,255,255,.07) 2px,transparent 2.4px) 0 0/34px 34px}
.t{position:absolute;font-family:'TA';line-height:1;letter-spacing:-1px;z-index:5}
.badge{position:absolute;right:44px;top:40px;z-index:6;font:900 46px 'TB';color:#FBBF24;background:#0B1730;border:5px solid #FBBF24;border-radius:18px;padding:6px 22px}
.sh{text-shadow:0 8px 0 #000,0 0 40px rgba(0,0,0,.6)}
svg{position:absolute}
</style></head><body><div class="badge">&lt;/த&gt;</div>"""
RAM = """<svg x="0" y="0" viewBox="0 0 900 300" width="{w}" style="left:{x}px;top:{y}px;transform:rotate({r}deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">
<rect x="10" y="20" width="880" height="230" rx="16" fill="#16A34A" stroke="#052e16" stroke-width="10"/>
<rect x="10" y="20" width="880" height="40" rx="12" fill="#22C55E" opacity=".5"/>
""" + "".join(f'<rect x="{40+k*105}" y="70" width="80" height="110" rx="6" fill="#111827"/><rect x="{48+k*105}" y="78" width="64" height="20" fill="#374151"/>' for k in range(8)) + \
"".join(f'<rect x="{22+k*24}" y="250" width="14" height="44" fill="#FBBF24" stroke="#78350f" stroke-width="2"/>' for k in range(36)) + \
"""<rect x="430" y="246" width="40" height="52" fill="#0B1730"/></svg>"""
ROBOT = """<svg viewBox="0 0 400 760" width="{w}" style="left:{x}px;top:{y}px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.6))">
<defs><linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#F8FAFC"/><stop offset=".6" stop-color="#CBD5E1"/><stop offset="1" stop-color="#94A3B8"/></linearGradient></defs>
<rect x="120" y="20" width="160" height="140" rx="50" fill="url(#m)" stroke="#0f172a" stroke-width="8"/>
<rect x="142" y="58" width="116" height="48" rx="24" fill="#0f172a"/><circle cx="175" cy="82" r="12" fill="#38BDF8"/><circle cx="225" cy="82" r="12" fill="#38BDF8"/>
<circle cx="175" cy="82" r="24" fill="#38BDF8" opacity=".25"/><circle cx="225" cy="82" r="24" fill="#38BDF8" opacity=".25"/>
<rect x="170" y="160" width="60" height="30" fill="#94A3B8" stroke="#0f172a" stroke-width="6"/>
<rect x="85" y="185" width="230" height="270" rx="50" fill="url(#m)" stroke="#0f172a" stroke-width="8"/>
<rect x="30" y="200" width="50" height="230" rx="25" fill="url(#m)" stroke="#0f172a" stroke-width="7"/><rect x="320" y="200" width="50" height="230" rx="25" fill="url(#m)" stroke="#0f172a" stroke-width="7"/>
<rect x="115" y="450" width="70" height="290" rx="28" fill="url(#m)" stroke="#0f172a" stroke-width="7"/><rect x="215" y="450" width="70" height="290" rx="28" fill="url(#m)" stroke="#0f172a" stroke-width="7"/>
<circle cx="200" cy="290" r="26" fill="#38BDF8" opacity=".8"/></svg>"""
OPER = """<svg viewBox="0 0 400 420" width="{w}" style="left:{x}px;top:{y}px;opacity:.95">
<path d="M40 420 C40 260 110 200 200 200 C290 200 360 260 360 420 Z" fill="#111827"/>
<circle cx="200" cy="120" r="95" fill="#1F2937"/>
<rect x="90" y="80" width="220" height="80" rx="30" fill="#020617"/><rect x="108" y="96" width="184" height="48" rx="20" fill="#A855F7"/>
<rect x="108" y="96" width="184" height="48" rx="20" fill="#A855F7" filter="blur(14px)"/></svg>"""
SAT = """<svg viewBox="0 0 560 220" width="{w}" style="left:{x}px;top:{y}px;transform:rotate(-12deg)">
<rect x="0" y="50" width="200" height="120" fill="#2563EB" stroke="#0f172a" stroke-width="6"/><rect x="360" y="50" width="200" height="120" fill="#2563EB" stroke="#0f172a" stroke-width="6"/>
<rect x="200" y="100" width="40" height="18" fill="#0f172a"/><rect x="320" y="100" width="40" height="18" fill="#0f172a"/>
<rect x="230" y="20" width="100" height="180" rx="14" fill="#E2E8F0" stroke="#0f172a" stroke-width="7"/><circle cx="280" cy="10" r="16" fill="#F59E0B"/></svg>"""
V = {}
# A: price shock on the hero object
V['a'] = HEAD + RAM.format(w=980, x=50, y=420, r=-8) + """
<div class="t sh" style="left:70px;top:70px;font-size:150px;color:#fff">₹7,000</div>
<svg width="560" height="40" style="left:60px;top:150px;z-index:6"><line x1="0" y1="20" x2="540" y2="20" stroke="#EF4444" stroke-width="22" stroke-linecap="round"/></svg>
<div class="t sh" style="left:1000px;top:300px;font-size:250px;color:#FBBF24">₹40,000</div>
<div class="t sh" style="left:1040px;top:600px;font-size:160px;color:#fff">ஏன்?!</div>
<svg width="380" height="160" style="left:640px;top:120px;z-index:6"><path d="M10 120 C120 40 240 30 330 60" fill="none" stroke="#EF4444" stroke-width="20" stroke-linecap="round"/><path d="M300 25 L370 65 L300 105 Z" fill="#EF4444"/></svg>
</body></html>"""
# B: the robot with a hidden human
V['b'] = HEAD + OPER.format(w=520, x=1420, y=380) + ROBOT.format(w=470, x=1020, y=170) + """
<svg width="1100" height="500" style="left:1020px;top:60px;z-index:4"><path d="M640 340 Q 420 0 230 140" fill="none" stroke="#FBBF24" stroke-width="7" stroke-dasharray="4 14" stroke-linecap="round"/><path d="M680 360 Q 520 -20 280 100" fill="none" stroke="#FBBF24" stroke-width="7" stroke-dasharray="4 14" stroke-linecap="round"/></svg>
<div class="t sh" style="left:60px;top:170px;font-size:160px;color:#FBBF24">உள்ள</div>
<div class="t sh" style="left:60px;top:360px;font-size:160px;color:#FBBF24">ஒரு ஆள்!</div>
<div class="t" style="left:80px;top:600px;font-size:66px;color:#fff;font-family:'TB';background:#EF4444;padding:14px 28px;border-radius:16px">₹19 லட்சம் ROBOT</div>
</body></html>"""
# C: 2027 with 3 objects
V['c'] = HEAD + RAM.format(w=520, x=1230, y=560, r=-10) + ROBOT.format(w=230, x=1560, y=150) + SAT.format(w=400, x=1100, y=120) + """
<div class="t sh" style="left:60px;top:90px;font-size:420px;color:#FBBF24">2027</div>
<svg width="900" height="420" style="left:60px;top:90px;z-index:6"><path d="M420 0 L380 120 L450 170 L390 300 L430 420" fill="none" stroke="#EF4444" stroke-width="16" stroke-linejoin="round"/></svg>
<div class="t sh" style="left:80px;top:610px;font-size:150px;color:#fff">பயப்படணுமா?</div>
</body></html>"""
for k, h in V.items(): open(f'tt_{k}.html', 'w').write(h)
