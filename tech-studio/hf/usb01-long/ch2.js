  // ================= CHAPTER 2: two dangers in 3 seconds =================
  scene(K.c2card, K.c2a, (g) => { const u = chapterCard(g, 2, 'அந்த 3 செகண்ட்ல 2 ஆபத்துகள்', C.red); return (t) => u(t, K.c2card); });
  // c2a: split screen DATA THEFT | MALWARE
  scene(K.c2a, K.c2b, (g) => {
    BG(g, 'cream', 960, 560);
    const L = el('g', {}, g), R = el('g', {}, g);
    el('rect', { x: -420, y: -300, width: 840, height: 600, rx: 30, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 8 }, L);
    el('rect', { x: -420, y: -300, width: 840, height: 600, rx: 30, fill: C.slate, stroke: C.ink, 'stroke-width': 8 }, R);
    const fo = el('g', { filter: 'url(#boil)', transform: 'translate(0 -40)' }, L); el('path', { d: 'M-150 -100 L-50 -100 L-20 -70 L150 -70 L150 110 L-150 110 Z', fill: C.yellow, stroke: C.ink, 'stroke-width': 8, 'stroke-linejoin': 'round' }, fo);
    txt(L, '1. DATA THEFT', { x: 0, y: 220, 'font-size': 64, 'font-family': F.slab, fill: C.ink, 'text-anchor': 'middle' });
    const b = bugP(R, 2.2); tf(b, 0, -40); txt(R, '2. MALWARE', { x: 0, y: 220, 'font-size': 64, 'font-family': F.slab, fill: C.red, 'text-anchor': 'middle' });
    const vs = chars(g, 'VS', { x: 960, y: 590, size: 90, family: F.bagel, weight: 400, fill: C.orange, anchor: 'middle', shadow: { fill: C.ink, dx: 5, dy: 5 } });
    return (t) => { tf(L, slideX(t, K.c2a, 500, -800), 540, 1, -1.5); tf(R, slideX(t, T(9, 7) - .1, 1420), 540, 1, 1.5); charsPop(vs, t, T(9, 9) - .1, .05); };
  });
  // c2b: data theft: photos, contacts, passwords, messages fly to the hacker
  scene(K.c2b, K.c2c, (g) => {
    BG(g, 'dark', 960, 560);
    const h = head(g, '1. DATA THEFT', { x: 960, y: 200, anchor: 'middle', max: 110, fill: C.cream, sh: C.red });
    const ph = phone(g, 1.1, '#0B1220'); const lp = laptop(g);
    const wire = el('path', { d: 'M480 760 C760 940 1100 940 1330 760', fill: 'none', stroke: C.cream, 'stroke-width': 14, 'stroke-linecap': 'round' }, g);
    const mk = (s, col) => { const c = el('g', {}, g); const w = measure(s, 34, F.sans, 900) + 40; el('rect', { x: -w / 2, y: -34, width: w, height: 64, rx: 14, fill: col, stroke: C.ink, 'stroke-width': 5 }, c); txt(c, s, { x: 0, y: 10, 'font-size': 34, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' }); return c; };
    const items = [['PHOTOS', C.orange, T(10, 13)], ['CONTACTS', C.blue, T(10, 14)], ['PASSWORDS', C.red, T(10, 18)], ['MESSAGES', C.green, T(10, 19)]].map(([s, c, t0]) => ({ c: mk(s, c), t0 }));
    const st = stampEl(g, 'COPIED', { size: 100, color: C.red });
    return (t) => {
      charsPop(h, t, K.c2b + .05, .04);
      tf(ph.g, 380, drop(t, K.c2b, 600), 1, -4); tf(lp.g, 1480, drop(t, K.c2b + .1, 640), .9, 2);
      items.forEach(({ c, t0 }) => { const u = seg(t, t0 - .1, t0 + 1.0); op(c, u > 0 && u < 1 ? 1 : 0); const p = wire.getPointAtLength(wire.getTotalLength() * E.io(u)); tf(c, p.x, p.y - 60, lerp(1, .6, u)); });
      stampAnim(st, t, T(10, 28) - .1, 1480, 360, -7);
    };
  });
  // c2c: the screen only shows the charging symbol
  scene(K.c2c, K.c2d, (g) => {
    BG(g, 'cream', 960, 560);
    const h = head(g, 'நீங்க பார்க்குறது...', { x: 90, y: 210, max: 100 });
    const ph = phone(g, 1.5, '#1E293B'); const bolt = txt(g, '⚡', { x: 0, y: 0, 'font-size': 160, 'font-family': F.sans, fill: C.yellow, 'text-anchor': 'middle' });
    const xr = el('g', {}, g); el('rect', { x: -330, y: -200, width: 660, height: 400, rx: 24, fill: C.slate, stroke: C.red, 'stroke-width': 8 }, xr);
    txt(xr, 'உள்ள நடக்குறது:', { x: -290, y: -120, 'font-size': 44, 'font-family': F.slab, fill: C.cream });
    const bar = el('rect', { x: -290, y: -40, width: 0, height: 50, rx: 12, fill: C.red }, xr); el('rect', { x: -290, y: -40, width: 580, height: 50, rx: 12, fill: 'none', stroke: C.cream, 'stroke-width': 5 }, xr);
    const pct = txt(xr, 'COPYING 0%', { x: -290, y: 80, 'font-size': 44, 'font-family': F.mono, 'font-weight': 800, fill: C.red });
    return (t) => {
      charsPop(h, t, K.c2c + .05, .03);
      tf(ph.g, 520, drop(t, K.c2c, 600), 1); tf(bolt, 520, 640); op(bolt, Math.floor(t * 2) % 2 ? .6 : 1);
      tf(xr, slideX(t, T(10, 38) - .2, 1350), 600); const p = clamp((t - T(10, 38)) / 3); bar.setAttribute('width', (580 * p).toFixed(0)); pct.textContent = 'COPYING ' + Math.round(p * 100) + '%';
    };
  });
  // c2d: malware: a red bug crawls up the cable and hides in the phone
  scene(K.c2d, K.c2e, (g) => {
    BG(g, 'dark', 960, 560);
    const h = head(g, '2. MALWARE INJECTION', { x: 960, y: 200, anchor: 'middle', max: 110, fill: C.cream, sh: C.red });
    const ph = phone(g, 1.3, '#0B1220');
    const wire = el('path', { d: 'M1700 1000 C1500 700 1200 760 1060 720', fill: 'none', stroke: C.cream, 'stroke-width': 14, 'stroke-linecap': 'round' }, g);
    const b = bugP(g, 1.1);
    const t1 = tag(g, 'SPYWARE', { size: 40, fill: C.red }), t2 = tag(g, 'KEYLOGGER', { size: 40, fill: C.red });
    return (t) => {
      charsPop(h, t, T(11, 7) - .2, .03);
      tf(ph.g, 900, drop(t, K.c2d, 600), 1);
      const u = seg(t, T(11, 9), T(11, 22)); const p = wire.getPointAtLength(wire.getTotalLength() * E.io(Math.min(1, u * 1.15)));
      tf(b, u < .87 ? p.x : lerp(1060, 900, (u - .87) / .13), u < .87 ? p.y : lerp(720, 600, (u - .87) / .13), .9, -60); op(b, u < .87 ? 1 : 1 - (u - .87) / .13 * .85);
      tf(t1, 420, drop(t, T(11, 18) - .1, 520, .3), 1, -4); tf(t2, 420, drop(t, T(11, 20) - .1, 660, .3), 1, 3);
    };
  });
  // c2e: you unplug and go home
  scene(K.c2e, K.c2f, (g) => {
    BG(g, 'blue', 960, 560);
    const h = head(g, 'AIRPORT → HOME', { x: 960, y: 200, anchor: 'middle', max: 110 });
    const k = kiosk(g); const hs = house(g); const pl = plane(g);
    const path = el('path', { d: 'M600 800 C900 700 1100 900 1450 780', fill: 'none', stroke: C.ink, 'stroke-width': 8, 'stroke-dasharray': '24 18', 'stroke-dashoffset': 0 }, g);
    return (t) => {
      charsPop(h, t, K.c2e + .05, .03);
      tf(k.g, 380, drop(t, K.c2e, 560), .7); tf(pl, 380, 220, .6, -6);
      tf(hs, 1600, drop(t, T(12, 11) - .3, 620), 1.1); path.setAttribute('stroke-dashoffset', (-(t - K.c2e) * 120).toFixed(0)); op(path, t > T(12, 8) ? 1 : 0);
    };
  });
  // c2f: but the hacker's app is still inside
  scene(K.c2f, K.c2g, (g) => {
    BG(g, 'dark', 960, 560);
    const h = head(g, 'ஆப் உள்ளயே இருக்கும்!', { x: 960, y: 200, anchor: 'middle', max: 100, fill: C.cream, sh: C.red });
    const hs = house(g); const ph = phone(g, 1.4, '#0B1220');
    const xr = el('circle', { r: 150, fill: 'none', stroke: C.red, 'stroke-width': 8, 'stroke-dasharray': '22 14' }, g);
    const b = bugP(g, 1.2);
    return (t) => {
      charsPop(h, t, K.c2f + .05, .03);
      tf(hs, 420, 640, .9); tf(ph.g, 1150, drop(t, K.c2f, 600), 1);
      tf(xr, 1150, 600, 1, t * 40); op(xr, t > T(12, 15) - .2 ? 1 : 0);
      tf(b, 1150, 600, .9 + .1 * Math.sin(t * 8)); op(b, t > T(12, 15) - .2 ? .5 + .5 * Math.abs(Math.sin(t * 4)) : 0);
    };
  });
  // c2g: POSSIBLE SCENARIO: UPI PIN typed, every digit copied
  scene(K.c2g, K.c2h, (g) => {
    BG(g, 'cream', 960, 560);
    const h = head(g, 'அடுத்த நாள்...', { x: 90, y: 200, max: 100 });
    const ps = tag(g, 'POSSIBLE SCENARIO', { size: 30, fill: C.red });
    const ph = phone(g, 1.45, '#FFFFFF');
    const scr = el('g', {}, g); txt(scr, 'UPI PIN', { x: 0, y: -150, 'font-size': 40, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    const dots = [0, 1, 2, 3].map(k => el('circle', { cx: -66 + k * 44, cy: -80, r: 14, fill: 'none', stroke: C.ink, 'stroke-width': 4 }, scr));
    for (let k = 0; k < 9; k++) { el('rect', { x: -95 + (k % 3) * 68, y: -30 + Math.floor(k / 3) * 66, width: 58, height: 54, rx: 10, fill: '#E2E8F0' }, scr); txt(scr, String(k + 1), { x: -66 + (k % 3) * 68, y: 8 + Math.floor(k / 3) * 66, 'font-size': 32, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' }); }
    const b = bugP(g, .6);
    const hs = el('g', {}, g); el('rect', { x: -230, y: -150, width: 460, height: 300, rx: 18, fill: C.slate, stroke: C.red, 'stroke-width': 7 }, hs); txt(hs, "HACKER'S SCREEN", { x: 0, y: -100, 'font-size': 30, 'font-family': F.mono, 'font-weight': 800, fill: C.red, 'text-anchor': 'middle' });
    const got = txt(hs, '', { x: 0, y: 40, 'font-size': 110, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' });
    const DIG = '4 7 2 9'.split(' ');
    return (t) => {
      charsPop(h, t, K.c2g + .05, .03); tf(ps, 1580, drop(t, K.c2g + .2, 150, .3));
      tf(ph.g, 620, drop(t, K.c2g, 600), 1); tf(scr, 620, 640);
      const n = clamp(Math.floor((t - T(13, 10)) / .45) + 1, 0, 4); dots.forEach((d, k) => d.setAttribute('fill', k < n ? C.ink : 'none'));
      tf(b, 760, 420, 1, Math.sin(t * 9) * 10); op(b, t > T(13, 12) - .2 ? 1 : 0);
      tf(hs, slideX(t, T(13, 18) - .3, 1400), 620); const m = t > T(13, 18) ? n : 0; got.textContent = DIG.slice(0, m).join(' ');
    };
  });
  // c2h: OTP seen live
  scene(K.c2h, K.c2i, (g) => {
    BG(g, 'dark', 960, 560);
    const h = head(g, 'BANK OTP · LIVE', { x: 960, y: 200, anchor: 'middle', max: 110, fill: C.cream, sh: C.red });
    const ph = phone(g, 1.3, '#FFFFFF');
    const sms = el('g', {}, g); el('rect', { x: -150, y: -60, width: 300, height: 120, rx: 18, fill: '#E2E8F0', stroke: C.ink, 'stroke-width': 5 }, sms); txt(sms, 'OTP: 583041', { x: 0, y: 14, 'font-size': 42, 'font-family': F.mono, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' });
    const sms2 = el('g', {}, g); el('rect', { x: -200, y: -70, width: 400, height: 140, rx: 18, fill: '#3F0D0D', stroke: C.red, 'stroke-width': 6 }, sms2); txt(sms2, 'OTP: 583041', { x: 0, y: 16, 'font-size': 52, 'font-family': F.mono, 'font-weight': 800, fill: C.red, 'text-anchor': 'middle' });
    const eye = el('g', {}, g); el('ellipse', { rx: 120, ry: 70, fill: C.cream, stroke: C.ink, 'stroke-width': 7 }, eye); el('circle', { r: 44, fill: C.red }, eye); el('circle', { r: 18, fill: C.ink }, eye);
    const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      charsPop(h, t, K.c2h + .05, .03);
      tf(ph.g, 560, drop(t, K.c2h, 600), 1); tf(sms, 560, 520, pop(t, T(13, 28) - .1, .3) || .001);
      tf(sms2, 1380, 720, pop(t, T(13, 32) - .1, .3) || .001); tf(eye, 1380, 420, (pop(t, T(13, 31) - .2, .35) || .001), 0, Math.abs(Math.sin(t * 3)) < .08 ? .1 : 1);
    };
  });
  // c2i: charged at the airport, account emptied at home
  scene(K.c2i, K.c2j, (g) => {
    BG(g, 'cream', 960, 560);
    const L = el('g', {}, g), R = el('g', {}, g);
    el('rect', { x: -400, y: -300, width: 800, height: 600, rx: 30, fill: '#DBEAFE', stroke: C.ink, 'stroke-width': 8 }, L); el('rect', { x: -400, y: -300, width: 800, height: 600, rx: 30, fill: '#FEE2E2', stroke: C.ink, 'stroke-width': 8 }, R);
    const k = kiosk(L); tf(k.g, -150, 30, .55); const pl = plane(L); tf(pl, 180, -120, .6); txt(L, 'AIRPORT', { x: 0, y: 250, 'font-size': 60, 'font-family': F.slab, fill: C.blue, 'text-anchor': 'middle' });
    const hs = house(R); tf(hs, -160, 0, .8); txt(R, 'HOME', { x: 0, y: 250, 'font-size': 60, 'font-family': F.slab, fill: C.red, 'text-anchor': 'middle' });
    const bal = txt(R, '₹48,250', { x: 170, y: 0, 'font-size': 64, 'font-family': F.bagel, fill: C.ink, 'text-anchor': 'middle' });
    const ill = txt(R, 'ILLUSTRATION', { x: 370, y: 285, 'font-size': 20, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      tf(L, slideX(t, K.c2i, 500, -800), 540, 1, -1.5); tf(R, slideX(t, T(13, 39) - .2, 1420), 540, 1, 1.5);
      const p = seg(t, T(13, 43) - .2, T(13, 45)); const v = Math.round(48250 * (1 - E.in(p))); bal.textContent = '₹' + v.toLocaleString('en-IN'); bal.setAttribute('fill', p >= 1 ? C.red : C.ink);
    };
  });
  // c2j: ₹0.00 + "I won't use public ports... what about a forgotten cable?"
  scene(K.c2j, K.c2k, (g) => {
    BG(g, 'dark', 960, 560);
    const ph = phone(g, 1.3, '#FFFFFF');
    const al = el('g', {}, g); el('rect', { x: -170, y: -90, width: 340, height: 180, rx: 20, fill: C.red, stroke: C.ink, 'stroke-width': 6 }, al); txt(al, 'BALANCE', { x: 0, y: -26, 'font-size': 34, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' });
    txt(al, '₹0.00', { x: 0, y: 50, 'font-size': 80, 'font-family': F.bagel, fill: '#FFFFFF', 'text-anchor': 'middle' });
    const bub = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -470, y: -110, width: 940, height: 220, rx: 40, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, bub);
    txt(bub, 'பப்ளிக் USB போர்ட் வேண்டாம்...', { x: 0, y: -10, 'font-size': 44, 'font-family': F.slab, fill: C.ink, 'text-anchor': 'middle' });
    txt(bub, 'அப்போ இது ஓகேவா?', { x: 0, y: 70, 'font-size': 48, 'font-family': F.slab, fill: C.red, 'text-anchor': 'middle' });
    const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      tf(ph.g, 520, drop(t, K.c2j, 600), 1); tf(al, 520, 600, pop(t, K.c2j + .25, .3) || .001);
      tf(bub, 1330, drop(t, T(14, 3) - .2, 560, .35));
    };
  });
  // c2k: a "forgotten" cable in a café or hotel
  scene(K.c2k, K.c2l, (g) => {
    BG(g, 'cream', 1000, 600);
    const h = head(g, 'யாரோ மறந்து வச்ச கேபிள்?', { x: 1000, y: 210, anchor: 'middle', max: 100 });
    const table = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -620, y: -40, width: 1240, height: 80, rx: 20, fill: '#B45309', stroke: C.ink, 'stroke-width': 8 }, table); el('rect', { x: -560, y: 40, width: 40, height: 300, fill: '#92400E' }, table); el('rect', { x: 520, y: 40, width: 40, height: 300, fill: '#92400E' }, table);
    const cp = cup(g); const cab = whiteCable(g); const pin = txt(g, '?', { x: 1460, y: 560, 'font-size': 200, 'font-family': F.bagel, fill: C.orange, 'text-anchor': 'middle' });
    const plates = [['CAFÉ', T(14, 13)], ['HOTEL', T(14, 15)]].map(([s, t0]) => ({ c: sticky(g, s, C.yellow, 44), t0 }));
    return (t) => {
      charsPop(h, t, T(14, 16) - .1, .03);
      tf(table, 1000, 820); tf(cp, 560, 700); tf(cab, 1080, drop(t, T(14, 22) - .3, 760), 1, -2);
      plates.forEach(({ c, t0 }, k) => tf(c, 380 + k * 300, drop(t, t0 - .2, 380, .3), 1, (k ? 4 : -4)));
      op(pin, t > T(14, 26) ? 1 : 0);
    };
  });
  // c2l: the twist
  scene(K.c2l, K.c3card, (g) => {
    bg(g, C.ink); halftone(g, { color: '#4A3E33', step: 26, angle: 20, f: radial(960, 540, 900, .9), maxK: .66 });
    const tw = chars(g, 'TWIST', { x: 960, y: 620, size: 300, family: F.slab, weight: 400, fill: C.yellow, anchor: 'middle', shadow: { fill: C.red, dx: 12, dy: 12 } });
    const sub = chars(g, 'மிகப்பெரிய ட்விஸ்ட்...', { x: 960, y: 800, size: 80, family: F.slab, weight: 400, fill: C.cream, anchor: 'middle' });
    return (t) => { charsPop(tw, t, T(14, 33) - .15, .06, .35, 120); charsPop(sub, t, K.c2l + .1, .03); };
  });
