  // ---------- S1 AIRPORT · TRAIN · BUS STAND ----------
  scene(0, K.s2, (g) => {
    bg(g, C.paper);
    halftone(g, { color: '#FCD9B6', step: 24, angle: 15, f: radial(960, 560, 900, 1.0), maxK: .66 });
    halftone(g, { color: C.peach, step: 22, angle: 60, f: edge(1300, 1.4), maxK: .55 }).setAttribute('class', 'mul');
    const places = [['AIRPORT', 'M-90 10 L90 -10 L110 0 L90 10 L30 14 L-20 70 L-44 70 L-10 18 L-70 22 L-90 44 L-104 44 L-96 14 Z', 0], ['TRAIN', '', 1], ['BUS STAND', '', 3]].map(([s, d, w], k) => {
      const c = el('g', {}, g); const card = el('g', { filter: 'url(#boil)' }, c);
      el('rect', { x: -230, y: -200, width: 460, height: 400, rx: 26, fill: C.cream, stroke: C.ink, 'stroke-width': 9 }, card);
      el('rect', { x: -230, y: 110, width: 460, height: 90, rx: 0, fill: C.ink }, card);
      txt(c, s, { x: 0, y: 172, 'font-size': 52, 'font-family': F.slab, fill: C.yellow, 'text-anchor': 'middle' });
      const ic = el('g', { transform: 'translate(0 -40) scale(1.5)' }, card);
      if (k === 0) el('path', { d, fill: C.blue, stroke: C.ink, 'stroke-width': 4, 'stroke-linejoin': 'round' }, ic);
      if (k === 1) { el('rect', { x: -80, y: -50, width: 160, height: 100, rx: 24, fill: C.red, stroke: C.ink, 'stroke-width': 5 }, ic); el('rect', { x: -60, y: -34, width: 120, height: 34, rx: 6, fill: C.cream }, ic); el('circle', { cx: -40, cy: 62, r: 12, fill: C.ink }, ic); el('circle', { cx: 40, cy: 62, r: 12, fill: C.ink }, ic); }
      if (k === 2) { el('rect', { x: -90, y: -50, width: 180, height: 100, rx: 16, fill: C.orange, stroke: C.ink, 'stroke-width': 5 }, ic); for (let q = 0; q < 3; q++) el('rect', { x: -76 + q * 52, y: -36, width: 44, height: 34, rx: 5, fill: C.cream }, ic); el('circle', { cx: -50, cy: 58, r: 13, fill: C.ink }, ic); el('circle', { cx: 50, cy: 58, r: 13, fill: C.ink }, ic); }
      return { c, w }; });
    return (t) => places.forEach(({ c, w }, k) => tf(c, 400 + k * 560, drop(t, T(0, w) - .2, 560), 1, (k - 1) * 3));
  });
  // ---------- S2 5% BATTERY ----------
  scene(K.s2, K.s3, (g) => {
    bg(g, C.paper);
    halftone(g, { color: '#FECACA', step: 24, angle: 15, f: radial(1150, 520, 700, 1.0), maxK: .66 });
    halftone(g, { color: C.red, step: 22, angle: 60, f: edge(1250, 1.3), maxK: .5 }).setAttribute('class', 'mul');
    const ph = phone(g, 1.35, C.ink);
    const bat = el('g', {}, g); el('rect', { x: -110, y: -50, width: 220, height: 100, rx: 14, fill: 'none', stroke: C.red, 'stroke-width': 12 }, bat); el('rect', { x: 112, y: -20, width: 20, height: 40, rx: 4, fill: C.red }, bat);
    const fill = el('rect', { x: -96, y: -36, width: 20, height: 72, rx: 6, fill: C.red }, bat);
    const pct = chars(g, '5%', { x: 1160, y: 760, size: 150, family: F.bagel, weight: 400, fill: C.red, anchor: 'middle', shadow: { fill: C.ink, dx: 7, dy: 7 } });
    const lbl = head(g, 'BATTERY LOW!', { x: 1160, y: 230, anchor: 'middle', max: 110, sh: C.red });
    return (t) => {
      tf(ph.g, 1160, drop(t, K.s2, 560), 1, -3); tf(bat, 1160, 470); op(bat, t > K.s2 + .25 ? (Math.floor(t * 3) % 2 ? .35 : 1) : 0);
      charsPop(pct, t, T(0, 7) - .1, .08, .35, 80); charsPop(lbl, t, K.s2 + .05, .04);
    };
  });
  // ---------- S3 PUBLIC USB PORT: plug in ----------
  scene(K.s3, K.s4, (g) => {
    bg(g, C.paper);
    halftone(g, { color: '#BFDBFE', step: 24, angle: 15, f: radial(1100, 560, 760, 1.0), maxK: .62 });
    halftone(g, { color: C.peach, step: 22, angle: 60, f: edge(1300, 1.4), maxK: .5 }).setAttribute('class', 'mul');
    const h = head(g, 'PUBLIC USB PORT', { x: 1150, y: 200, anchor: 'middle', max: 100 });
    const k = kiosk(g); const ph = phone(g, .85, '#1E293B');
    const cab = cableTo(g, 'M1230 440 C1230 650 900 700 820 640');
    const plug = el('rect', { x: -40, y: -20, width: 80, height: 40, rx: 8, fill: C.cream, stroke: C.ink, 'stroke-width': 5 }, g);
    const bolt = txt(g, '⚡', { x: 0, y: 0, 'font-size': 90, 'font-family': F.sans, fill: C.yellow, 'text-anchor': 'middle' });
    return (t) => {
      charsPop(h, t, T(0, 13) - .15, .03);
      tf(k.g, 1230, drop(t, K.s3, 560), .9);
      tf(ph.g, 800, drop(t, K.s3 + .15, 640), 1, 6);
      const pl = seg(t, T(0, 16) - .3, T(0, 17) + .1); cab.setAttribute('stroke-dashoffset', (2000 * (1 - E.out(pl))).toFixed(0));
      tf(plug, lerp(1500, 1230, E.out(pl)), lerp(760, 452, E.out(pl))); op(plug, pl > 0 ? 1 : 0);
      op(bolt, t > T(0, 17) + .3 ? 1 : 0); tf(bolt, 800, 670, pop(t, T(0, 17) + .3, .3) || .001);
    };
  });
  // ---------- S4 (dark) BEFORE IT EVEN CHARGES ----------
  scene(K.s4, K.s5, (g) => {
    bg(g, C.slate);
    halftone(g, { color: C.slate2, step: 26, angle: 20, f: radial(960, 540, 1000, .9), maxK: .7 });
    halftone(g, { color: '#7F1D1D', step: 22, angle: 60, f: edge(1250, 1.3), maxK: .6 }).setAttribute('class', 'mul');
    const h = head(g, 'சார்ஜ் ஏறுறதுக்கு முன்னாடியே...', { x: 960, y: 230, anchor: 'middle', max: 96, fill: C.cream, sh: C.red });
    const ph = phone(g, 1.3, '#0B1220');
    const bat = el('g', {}, g); el('rect', { x: -90, y: -40, width: 180, height: 80, rx: 12, fill: 'none', stroke: C.cream, 'stroke-width': 9 }, bat); el('rect', { x: -78, y: -28, width: 16, height: 56, rx: 4, fill: C.red }, bat);
    const sp = el('g', {}, g); for (let k = 0; k < 8; k++) el('rect', { x: -6, y: -60, width: 12, height: 26, rx: 6, fill: C.cream, opacity: (k + 1) / 8, transform: `rotate(${k * 45})` }, sp);
    const st = stampEl(g, 'CHARGING...?', { size: 70, color: C.red });
    return (t) => {
      charsPop(h, t, K.s4 + .05, .03);
      tf(ph.g, 960, drop(t, K.s4, 600), 1); tf(bat, 960, 520); tf(sp, 960, 700, .9, Math.floor(t * 10) * 45);
      stampAnim(st, t, T(1, 6) + .1, 1440, 760, -8);
    };
  });
  // ---------- S5 (dark) PHOTOS · OTP · UPI pulled into the hacker's laptop ----------
  scene(K.s5, K.s6, (g) => {
    bg(g, C.slate);
    halftone(g, { color: C.slate2, step: 26, angle: 20, f: radial(960, 540, 1000, .9), maxK: .7 });
    halftone(g, { color: '#7F1D1D', step: 22, angle: 60, f: edge(1200, 1.2), maxK: .62 }).setAttribute('class', 'mul');
    const ph = phone(g, 1.05, '#0B1220'); const lp = laptop(g); const hk = hacker(g);
    const wire = el('path', { d: 'M520 680 C800 900 1100 900 1330 700', fill: 'none', stroke: C.cream, 'stroke-width': 14, 'stroke-linecap': 'round' }, g);
    const path = (u) => { const p = wire.getPointAtLength(wire.getTotalLength() * u); return [p.x, p.y]; };
    const IC = [['photo', T(1, 8)], ['otp', T(1, 10)], ['upi', T(1, 13)]].map(([k, t0]) => ({ g: icon(g, k), t0 }));
    const st = stampEl(g, 'AT RISK', { size: 110, color: C.red });
    return (t) => {
      tf(ph.g, 420, drop(t, K.s5, 560), 1, -4); tf(hk, 1560, drop(t, K.s5 + .1, 520), .8); tf(lp.g, 1470, drop(t, K.s5 + .2, 660), .85, 2);
      lp.scr.setAttribute('fill', t > T(1, 8) ? (Math.floor(t * 8) % 2 ? '#3F0D0D' : '#111827') : '#111827');
      IC.forEach(({ g: c, t0 }, k) => { const u = seg(t, t0 - .1, t0 + .9); if (t < t0 - .1) { op(c, 0); return; } op(c, u < 1 ? 1 : 0);
        const [x, y] = u < .15 ? [420, lerp(560, 420, u / .15)] : path(E.io((u - .15) / .85)); tf(c, x, u < .15 ? y : y - 60, lerp(1, .5, u)); });
      stampAnim(st, t, T(1, 19) + .1, 960, 300, -7);
    };
  });
  // ---------- S6 (dark) JUICE JACKING title slam ----------
  scene(K.s6, K.s7, (g) => {
    bg(g, C.slate);
    halftone(g, { color: '#7F1D1D', step: 26, angle: 30, f: radial(960, 540, 900, .9), maxK: .72 });
    const a = chars(g, 'JUICE', { x: 960, y: 470, size: 230, family: F.slab, weight: 400, fill: C.red, anchor: 'middle', shadow: { fill: C.cream, dx: 10, dy: 10 } });
    const b = chars(g, 'JACKING', { x: 960, y: 720, size: 230, family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.red, dx: 10, dy: 10 } });
    const ta = tag(g, 'ஜூஸ் ஜாக்கிங்', { size: 40, fill: C.orange });
    const bars = el('g', {}, g); const B = []; const rr = rng(4); for (let k = 0; k < 7; k++) B.push([el('rect', { x: 0, y: 0, width: 1920, height: 10 + rr() * 40, fill: k % 2 ? C.red : '#22D3EE', opacity: .55 }, bars), rr()]);
    return (t) => {
      charsPop(a, t, T(2, 2) - .1, .05, .3, 120); charsPop(b, t, T(2, 3) - .1, .05, .3, 120);
      tf(ta, 960, drop(t, T(2, 3) + .3, 860, .3));
      const gl = (t > T(2, 2) && t < T(2, 2) + .25) || (t > T(2, 3) + .1 && t < T(2, 3) + .3); op(bars, gl ? 1 : 0);
      B.forEach(([r, q], k) => { r.setAttribute('y', ((q * 1080 + t * 3000 * (k + 1)) % 1080).toFixed(0)); });
      tf(a.g, gl ? Math.sin(t * 90) * 18 : 0, 0); tf(b.g, gl ? -Math.sin(t * 80) * 18 : 0, 0);
    };
  });
  // ---------- S7 (dark) X-RAY behind the port: hidden chip ----------
  scene(K.s7, K.s8, (g) => {
    bg(g, C.slate);
    halftone(g, { color: C.slate2, step: 26, angle: 20, f: radial(1300, 540, 900, .9), maxK: .7 });
    halftone(g, { color: '#7F1D1D', step: 22, angle: 60, f: edge(1250, 1.3), maxK: .6 }).setAttribute('class', 'mul');
    const h = head(g, 'சாதாரண சார்ஜிங் போர்ட்?', { x: 90, y: 200, max: 96, fill: C.cream, sh: C.red });
    const plate = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -200, y: -250, width: 400, height: 500, rx: 28, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 10 }, plate);
    [-80, 80].forEach(y => { el('rect', { x: -100, y: y - 35, width: 200, height: 70, rx: 12, fill: C.ink }, plate); el('rect', { x: -74, y: y - 17, width: 148, height: 34, rx: 6, fill: '#64748B' }, plate); });
    const xr = el('g', {}, g); el('circle', { r: 260, fill: '#05070D', stroke: C.red, 'stroke-width': 10 }, xr);
    const glowR = el('circle', { r: 260, fill: 'none', stroke: C.red, 'stroke-width': 26, opacity: .35, filter: 'url(#sh)' }, xr);
    for (let k = -4; k <= 4; k++) { el('line', { x1: -240, x2: 240, y1: k * 50, y2: k * 50, stroke: '#1E293B', 'stroke-width': 2 }, xr); el('line', { y1: -240, y2: 240, x1: k * 50, x2: k * 50, stroke: '#1E293B', 'stroke-width': 2 }, xr); }
    const chip = el('g', { filter: 'url(#boil)' }, xr); el('rect', { x: -95, y: -85, width: 190, height: 170, rx: 16, fill: '#111827', stroke: C.red, 'stroke-width': 7 }, chip);
    for (let k = 0; k < 5; k++) { el('rect', { x: -125, y: -70 + k * 32, width: 30, height: 12, fill: '#9CA3AF' }, chip); el('rect', { x: 95, y: -70 + k * 32, width: 30, height: 12, fill: '#9CA3AF' }, chip); }
    const core = el('circle', { r: 42, fill: C.red }, chip); const halo = el('circle', { r: 80, fill: C.red, opacity: .35, filter: 'url(#sh)' }, chip);
    const lab = txt(g, 'X-RAY · BEHIND THE WALL', { x: 1340, y: 880, 'font-size': 30, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' });
    const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    const st = stampEl(g, 'HIDDEN CHIP?', { size: 70, color: C.red });
    return (t) => {
      charsPop(h, t, K.s7 + .05, .03);
      tf(plate, lerp(960, 620, E.io(seg(t, T(2, 9) - .3, T(2, 9) + .2))), drop(t, K.s7, 580), 1);
      const z = seg(t, T(2, 9) - .1, T(2, 9) + .4); op(xr, z > 0 ? 1 : 0); tf(xr, 1340, 560, lerp(.1, 1, E.back(z)) || .001);
      const on = t > T(2, 13) - .1; core.setAttribute('fill', on ? (Math.floor(t * 6) % 2 ? '#F87171' : C.red) : '#3F0D0D'); op(halo, on ? .5 + .2 * Math.sin(t * 12) : 0);
      op(lab, z); stampAnim(st, t, T(2, 15) + .05, 1340, 300, -7);
    };
  });
  // ---------- S8 HOW CAN A CABLE CONTROL YOUR PHONE? ----------
  scene(K.s8, K.s9, (g) => {
    bg(g, C.paper);
    halftone(g, { color: '#FCD9B6', step: 24, angle: 15, f: radial(960, 560, 800, 1.0), maxK: .64 });
    halftone(g, { color: C.peach, step: 22, angle: 60, f: edge(1300, 1.4), maxK: .5 }).setAttribute('class', 'mul');
    const h = head(g, 'ஒரு சாதாரண USB CABLE?', { x: 960, y: 210, anchor: 'middle', max: 100 });
    const cab = el('g', { filter: 'url(#boil)' }, g); el('path', { d: 'M-420 0 C-200 -120 200 120 300 0', fill: 'none', stroke: C.ink, 'stroke-width': 30, 'stroke-linecap': 'round' }, cab);
    el('path', { d: 'M-420 0 C-200 -120 200 120 300 0', fill: 'none', stroke: '#F8FAFC', 'stroke-width': 18, 'stroke-linecap': 'round' }, cab);
    el('rect', { x: -520, y: -40, width: 110, height: 80, rx: 12, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 7 }, cab); el('rect', { x: 290, y: -34, width: 100, height: 68, rx: 12, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 7 }, cab);
    const ph = phone(g, 1.05, '#1E293B');
    const strings = el('g', {}, g); for (let k = 0; k < 3; k++) el('line', { x1: -60 + k * 60, y1: -320, x2: -60 + k * 60, y2: -150, stroke: C.red, 'stroke-width': 5 }, strings);
    const bar = el('rect', { x: -130, y: -340, width: 260, height: 26, rx: 10, fill: C.red, stroke: C.ink, 'stroke-width': 5 }, strings);
    const q = chars(g, '?', { x: 1660, y: 700, size: 300, family: F.bagel, weight: 400, fill: C.red, anchor: 'middle', shadow: { fill: C.ink, dx: 8, dy: 8 } });
    return (t) => {
      charsPop(h, t, K.s8 + .05, .03);
      tf(cab, 760, drop(t, T(3, 2) - .15, 640));
      tf(ph.g, 1350, drop(t, T(3, 6) - .2, 640), 1, 4); const c = t > T(3, 8) - .1;
      ph.screen.setAttribute('fill', c ? (Math.floor(t * 6) % 2 ? '#7F1D1D' : C.red) : '#1E293B');
      op(strings, c ? 1 : 0); tf(strings, 1350, 640 + Math.sin(t * 3) * 10, 1, Math.sin(t * 2) * 4);
      charsPop(q, t, T(3, 8) + .2, .05, .35, 100);
    };
  });
  // ---------- S9 3 SIMPLE WAYS -> CHAPTER 1 ----------
  scene(K.s9, K.c1a, (g) => {
    bg(g, C.paper);
    halftone(g, { color: '#A7F3D0', step: 24, angle: 15, f: radial(1150, 560, 800, 1.0), maxK: .64 });
    halftone(g, { color: '#6EE7B7', step: 22, angle: 60, f: edge(1300, 1.4), maxK: .5 }).setAttribute('class', 'mul');
    const h = head(g, 'தப்பிக்க 3 வழிகள்', { x: 1150, y: 220, anchor: 'middle', max: 110, sh: C.green });
    const big = chars(g, '3', { x: 640, y: 720, size: 420, family: F.bagel, weight: 400, fill: C.green, anchor: 'middle', shadow: { fill: C.ink, dx: 12, dy: 12 } });
    const S = [1, 2, 3].map(n => shield(g, n));
    const card = el('g', {}, g); el('rect', { x: -960, y: -540, width: 1920, height: 1080, fill: C.ink }, card);
    halftone(card, { x0: -960, y0: -540, color: '#3A2E26', step: 26, angle: 20, f: (x, y) => radial(0, 0, 900, .9)(x - 960 + 960, y - 540 + 540), maxK: .6 });
    const c1 = txt(card, 'CHAPTER 1', { x: 0, y: -90, 'font-size': 64, 'font-family': F.mono, 'font-weight': 800, fill: C.orange, 'text-anchor': 'middle' });
    const c2 = txt(card, 'USB கேபிளுக்குள்ள என்ன இருக்கு?', { x: 0, y: 40, 'font-size': 76, 'font-family': F.slab, fill: C.cream, 'text-anchor': 'middle' });
    return (t) => {
      charsPop(h, t, T(3, 11) - .15, .03);
      charsPop(big, t, T(3, 15) - .1, .05, .4, 160);
      S.forEach((s, k) => tf(s, 1120 + k * 260, drop(t, T(3, 16) + k * .18, 640), .95, (k - 1) * 5));
      const cp = seg(t, T(3, 19) - .1, T(3, 19) + .35); op(card, cp > 0 ? 1 : 0); tf(card, 960, lerp(-600, 540, E.back(cp)));
    };
  });

