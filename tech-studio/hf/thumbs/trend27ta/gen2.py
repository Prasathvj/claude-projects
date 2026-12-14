"""Photo-real thumbnails v2 (owner, 14 Dec: v1 looked like cartoons). Plates and faces from SDXL-Turbo (ai/gen_sd.py, local, free),
faces cut with rembg; Tamil text set here with thick outlines. Render: node render2.cjs"""
HEAD = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'TA';src:url('catamaran-tamil-900-normal.woff2');unicode-range:U+0B80-0BFF}
@font-face{font-family:'TA';src:url('anton-latin-400-normal.woff2');unicode-range:U+0000-0B7F,U+20B9}
@font-face{font-family:'AN';src:url('anton-latin-400-normal.woff2')}
*{margin:0;box-sizing:border-box} body{width:1920px;height:1080px;position:relative;overflow:hidden;background:#05070f}
.plate{position:absolute;inset:0;background-size:cover;background-position:center}
.t{position:absolute;font-family:'TA';line-height:.95;z-index:5;-webkit-text-stroke:14px #000;paint-order:stroke fill;filter:drop-shadow(0 10px 0 #000) drop-shadow(0 0 30px rgba(0,0,0,.7))}
.cut{position:absolute;z-index:3;filter:drop-shadow(0 0 0 #fff) drop-shadow(0 20px 40px rgba(0,0,0,.6))}
.badge{position:absolute;left:40px;bottom:36px;z-index:6;font:900 44px 'TA';color:#FBBF24;background:#0B1730;border:5px solid #FBBF24;border-radius:16px;padding:4px 20px}
svg{position:absolute;z-index:6}
</style></head><body>"""
END = '<div class="badge">&lt;/த&gt;</div></body></html>'
V = {}
V['a'] = HEAD + """
<div class="plate" style="background:radial-gradient(ellipse at 30% 60%,#3b0a0a 0%,#0b1226 55%,#03050c 100%)"></div>
<div class="plate" style="background:radial-gradient(circle at 28% 70%,rgba(255,60,0,.55),transparent 40%)"></div>
<img src="ai/ram_stick.png" style="position:absolute;left:-60px;top:700px;width:1100px;transform:rotate(-9deg);z-index:2;filter:drop-shadow(0 0 30px #ff3b00) drop-shadow(0 0 70px #ff6a00) saturate(1.3)">
<img class="cut" src="ai/f_14_cut.png" style="right:-330px;top:110px;height:1000px">
<div class="t" style="left:60px;top:40px;font-size:120px;color:#fff">₹7,000</div>
<svg width="470" height="40" style="left:50px;top:95px"><line x1="5" y1="20" x2="460" y2="20" stroke="#ff2020" stroke-width="20" stroke-linecap="round"/></svg>
<div class="t" style="left:50px;top:200px;font-size:270px;color:#FFE600">₹40,000</div>
<div class="t" style="left:70px;top:470px;font-size:150px;color:#fff">ஏன்?!</div>
""" + END
V['b'] = HEAD + """
<div class="plate" style="background-image:url(ai/b_13.png)"></div>
<div class="plate" style="background:linear-gradient(90deg,transparent 40%,rgba(5,5,15,.85) 75%)"></div>
<svg width="420" height="420" style="left:1120px;top:90px"><ellipse cx="210" cy="200" rx="175" ry="185" fill="none" stroke="#ff2020" stroke-width="16"/></svg>
<div class="t" style="left:1040px;top:610px;font-size:118px;color:#FFE600;white-space:nowrap">உள்ள ஒரு</div>
<div class="t" style="left:1260px;top:780px;font-size:170px;color:#FFE600;white-space:nowrap">ஆள்!</div>
<div style="position:absolute;left:1280px;top:200px;width:260px;height:300px;border-radius:50%;background:radial-gradient(circle,rgba(190,90,255,.55),transparent 70%);z-index:2;mix-blend-mode:screen"></div>
<svg width="300" height="300" style="left:1480px;top:400px"><path d="M250 250 L60 60" stroke="#ff2020" stroke-width="22" stroke-linecap="round"/><path d="M40 40 L130 55 L55 130 Z" fill="#ff2020"/></svg>
""" + END
V['c'] = HEAD + """
<div class="plate" style="background-image:url(ai/c_14.png)"></div>
<div class="plate" style="background:linear-gradient(90deg,rgba(0,0,0,.55) 0%,transparent 55%)"></div>
<img class="cut" src="ai/f_11_face.png" style="right:-40px;top:130px;height:950px">
<div class="t" style="left:50px;top:50px;font-size:380px;color:#FFE600;font-family:'AN'">2027</div>
<div class="t" style="left:60px;top:560px;font-size:150px;color:#fff">பயப்படணுமா?</div>
""" + END
for k, h in V.items(): open(f'v2_{k}.html', 'w').write(h)
