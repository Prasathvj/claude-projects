  // ===== usb01en Short 1 (teaser, vertical) =====
  scene(0, K.b, (g) => {
    BG(g, 'dark', 540, 820);
    const h = head(g, 'FREE USB CHARGING', { x: 540, y: 420, anchor: 'middle', max: 110, fill: C.cream, sh: C.red });
    const k = kiosk(g); const glow = el('circle', { r: 360, fill: C.red, opacity: .18, filter: 'url(#sh)' }, g); g.insertBefore(glow, k.g);
    const ph = phone(g, .9, '#FFFFFF'); const al = el('g', {}, g); el('rect', { x: -120, y: -70, width: 240, height: 140, rx: 16, fill: C.red }, al); txt(al, '₹0.00', { x: 0, y: 22, 'font-size': 64, 'font-family': F.bagel, fill: '#FFFFFF', 'text-anchor': 'middle' });
    const st = stampEl(g, 'DRAINED', { size: 96, color: C.red });
    return (t) => {
      charsPop(h, t, .1, .03); tf(glow, 380, 820); tf(k.g, 380, drop(t, .05, 820), .85);
      tf(ph.g, 810, drop(t, T(0, 6) - .3, 860), 1, 6); tf(al, 810, 860, pop(t, T(0, 6), .3) || .001, 6); stampAnim(st, t, T(0, 8) + .1, 560, 1170, -8);
    };
  });
  scene(K.b, K.c, (g) => {
    bg(g, C.slate); halftone(g, { color: '#7F1D1D', step: 26, angle: 30, f: radial(540, 900, 900, .9), maxK: .72 });
    const a = chars(g, 'JUICE', { x: 540, y: 780, size: 230, family: F.slab, weight: 400, fill: C.red, anchor: 'middle', shadow: { fill: C.cream, dx: 10, dy: 10 } });
    const b = chars(g, 'JACKING', { x: 540, y: 1010, size: 190, family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.red, dx: 10, dy: 10 } });
    return (t) => { charsPop(a, t, T(1, 2) - .1, .05, .3, 120); charsPop(b, t, T(1, 3) - .1, .05, .3, 120); const gl = t > T(1, 3) && t < T(1, 3) + .25; tf(a.g, gl ? Math.sin(t * 90) * 16 : 0, 0); };
  });
  scene(K.c, K.d, (g) => {
    BG(g, 'cream', 540, 820);
    const h = head(g, '4 WIRES INSIDE', { x: 540, y: 420, anchor: 'middle', max: 120 });
    const w4 = wires4(g, 800);
    const pw = tag(g, 'POWER', { size: 44, fill: C.ink, col: C.yellow }), dt = tag(g, 'DATA', { size: 44, fill: C.red });
    const bolts = [0, 1, 2].map(() => txt(g, '⚡', { x: 0, y: 0, 'font-size': 60, 'font-family': F.sans, fill: C.yellow, stroke: C.ink, 'stroke-width': 4, 'paint-order': 'stroke', 'text-anchor': 'middle' }));
    const E6 = [0, 1, 2, 3].map(k => env(g, k % 2 ? C.blue : C.red));
    return (t) => {
      charsPop(h, t, K.c + .05, .03); tf(w4.g, 140, 820); op(w4.g, 1);
      w4.W4.forEach((w, i) => op(w, t < T(1, 15) - .2 ? 1 : (i >= 2 ? 1 : .3)));
      bolts.forEach((b, k) => { const u = ((t - K.c) * .5 + k / 3) % 1; tf(b, 140 + u * 800, 744 + (k % 2) * 64); op(b, t < T(1, 15) - .2 ? 1 : .2); });
      E6.forEach((e, k) => { const u = ((t - K.c) * .4 + k / 4) % 1; tf(e, 140 + u * 800, k % 2 ? 916 : 852); op(e, t > T(1, 14) - .2 ? 1 : 0); });
      tf(pw, 300, drop(t, T(1, 16) - .1, 1130, .3), 1, -3); tf(dt, 780, drop(t, T(1, 15) - .1, 1130, .3), 1, 3);
    };
  });
  scene(K.d, K.e, (g) => {
    BG(g, 'dark', 540, 820);
    const h = head(g, 'BEHIND THE PORT?', { x: 540, y: 420, anchor: 'middle', max: 110, fill: C.cream, sh: C.red });
    const pl = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -160, y: -200, width: 320, height: 400, rx: 26, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 9 }, pl); [-70, 70].forEach(y => { el('rect', { x: -90, y: y - 32, width: 180, height: 64, rx: 10, fill: C.ink }, pl); });
    const xr = el('g', {}, g); el('circle', { r: 250, fill: '#05070D', stroke: C.red, 'stroke-width': 10 }, xr);
    const bd = el('g', { filter: 'url(#boil)' }, xr); el('rect', { x: -170, y: -120, width: 340, height: 240, rx: 14, fill: '#065F46', stroke: C.ink, 'stroke-width': 6 }, bd); el('rect', { x: -60, y: -50, width: 120, height: 100, rx: 8, fill: '#111827', stroke: C.red, 'stroke-width': 5 }, bd);
    const led = el('circle', { cx: 140, cy: -90, r: 12, fill: C.red }, bd);
    const lab = tag(g, 'HIDDEN COMPUTER', { size: 40, fill: C.red });
    return (t) => {
      charsPop(h, t, K.d + .05, .03); tf(pl, 260, drop(t, K.d, 760), .9);
      const z = seg(t, T(2, 5) - .2, T(2, 5) + .3); op(xr, z > 0 ? 1 : 0); tf(xr, 700, 900, lerp(.1, 1, E.back(z)) || .001); op(led, Math.floor(t * 4) % 2 ? .3 : 1);
      tf(lab, 700, drop(t, T(2, 10) - .2, 1200, .3));
    };
  });
  scene(K.e, K.f, (g) => {
    BG(g, 'dark', 540, 820);
    const ph = phone(g, 1, '#0B1220'); const lp = laptop(g);
    const wire = el('path', { d: 'M260 1000 C360 1200 640 1200 760 1000', fill: 'none', stroke: C.cream, 'stroke-width': 12, 'stroke-linecap': 'round' }, g);
    const IC = [['photo', T(3, 4)], ['otp', T(3, 5)], ['upi', T(3, 7)]].map(([k, t0]) => ({ c: icon(g, k), t0 }));
    const bat = txt(g, '5%', { x: 260, y: 800, 'font-size': 90, 'font-family': F.bagel, fill: C.red, 'text-anchor': 'middle' });
    const st = stampEl(g, 'COPIED', { size: 100, color: C.red });
    return (t) => {
      tf(ph.g, 260, drop(t, K.e, 800), 1, -4); tf(lp.g, 780, drop(t, K.e + .1, 820), .62, 2);
      IC.forEach(({ c, t0 }) => { const u = seg(t, t0 - .1, t0 + .9); op(c, u > 0 && u < 1 ? 1 : 0); const p = wire.getPointAtLength(wire.getTotalLength() * E.io(u)); tf(c, p.x, p.y - 40, lerp(.9, .5, u)); });
      op(bat, t > T(3, 12) - .1 ? (Math.floor(t * 3) % 2 ? .4 : 1) : 0); stampAnim(st, t, T(3, 10) + .05, 540, 420, -8);
    };
  });
  scene(K.f, K.g, (g) => {
    BG(g, 'cream', 540, 820);
    const h = head(g, 'A FORGOTTEN CABLE?', { x: 540, y: 420, anchor: 'middle', max: 110 });
    const cp = cup(g); const cab = whiteCable(g);
    const xr = el('g', {}, g); el('circle', { r: 200, fill: '#05070D', stroke: C.red, 'stroke-width': 10 }, xr); el('rect', { x: -110, y: -60, width: 220, height: 120, rx: 10, fill: '#065F46' }, xr);
    const wf = wifi(xr, C.red); tf(wf.g, 0, -10, 1.2);
    return (t) => {
      charsPop(h, t, K.f + .05, .03); tf(cp, 240, 1150, 1.2); tf(cab, 470, drop(t, K.f + .1, 700), 1, -3);
      const z = seg(t, T(4, 9) - .3, T(4, 10)); op(xr, z > 0 ? 1 : 0); tf(xr, 720, 980, lerp(.1, 1, E.back(z)) || .001);
      wf.arcs.forEach((a, k) => op(a, (Math.floor(t * 4) % 3) >= k ? 1 : .2));
    };
  });
  scene(K.g, K.h, (g) => {
    BG(g, 'green', 540, 820);
    const h = head(g, 'THE FIX', { x: 540, y: 420, anchor: 'middle', max: 140, sh: C.green });
    const S3 = [1, 2, 3].map(n => shield(g, n));
    const fv = el('g', {}, g); el('rect', { x: -330, y: -80, width: 660, height: 160, rx: 26, fill: C.ink, stroke: C.ink, 'stroke-width': 6 }, fv); txt(fv, '▶  FULL VIDEO', { x: 0, y: 26, 'font-size': 64, 'font-family': F.sans, 'font-weight': 900, fill: C.green, 'text-anchor': 'middle' });
    return (t) => { charsPop(h, t, K.g + .05, .04); S3.forEach((s, k) => tf(s, 260 + k * 280, drop(t, T(5, 4) + k * .15, 760), .95, (k - 1) * 5)); tf(fv, 540, drop(t, T(5, 8) - .2, 1080, .35)); };
  });
  scene(K.h, K.end + 1, (g) => {
    BG(g, 'cream', 540, 820);
    const brand = chars(g, 'TechDecoded', { x: 540, y: 520, size: 120, family: F.slab, weight: 400, fill: C.ink, anchor: 'middle', shadow: { fill: C.orange, dx: 7, dy: 7 } });
    const wm = chars(g, 'with Max', { x: 540, y: 640, size: 80, family: F.bagel, weight: 400, fill: C.orange, anchor: 'middle' });
    const btn = el('g', {}, g); const btR = el('rect', { x: -300, y: -84, width: 600, height: 140, rx: 70, fill: 'url(#hlg)', stroke: C.ink, 'stroke-width': 7 }, btn);
    const btT = txt(btn, 'SUBSCRIBE', { x: 0, y: 8, 'font-size': 70, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    return (t) => { charsPop(brand, t, T(6, 2) - .1, .04); charsPop(wm, t, T(6, 3), .04); const tc = T(6, 6); tf(btn, 540, drop(t, T(6, 0) - .1, 900, .35), t > tc && t < tc + .12 ? .94 : 1);
      if (t > tc) { btT.textContent = 'SUBSCRIBED ✓'; btR.setAttribute('fill', C.ink); } else { btT.textContent = 'SUBSCRIBE'; btR.setAttribute('fill', 'url(#hlg)'); } };
  });
