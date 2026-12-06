  // ===== usb01en Short 2 (O.MG cable, vertical) =====
  const xmark = (p, r = 120) => { const g = el('g', {}, p); const L = [];
    [[-1, -1, 1, 1], [1, -1, -1, 1]].forEach(([a, b, c, d]) => L.push(el('line', { x1: a * r, y1: b * r, x2: c * r, y2: d * r, stroke: C.red, 'stroke-width': 34, 'stroke-linecap': 'round', 'stroke-dasharray': r * 3, 'stroke-dashoffset': r * 3 }, g)));
    return { g, draw: (t, t0) => L.forEach((l, i) => l.setAttribute('stroke-dashoffset', (r * 3 * (1 - E.out(seg(t, t0 + i * .12, t0 + i * .12 + .15)))).toFixed(0))) }; };
  scene(0, K.b, (g) => {
    BG(g, 'cream', 540, 820);
    const h = head(g, 'A NORMAL CABLE?', { x: 540, y: 420, anchor: 'middle', max: 120 });
    const cab = whiteCable(g);
    const st = stampEl(g, "IT ISN’T", { size: 120, color: C.red });
    return (t) => { charsPop(h, t, .1, .03); tf(cab, 470, drop(t, .05, 820), 1.25, -4); stampAnim(st, t, T(0, 8) + .05, 540, 1120, -8); };
  });
  scene(K.b, K.c, (g) => {
    BG(g, 'dark', 540, 820);
    const h = head(g, 'O.MG CABLE', { x: 540, y: 470, anchor: 'middle', max: 160, fill: C.cream, sh: C.red });
    const cab = whiteCable(g);
    const t1 = tag(g, 'REAL HACKING TOOL', { size: 46, fill: C.red });
    const t2 = tag(g, 'SOLD FOR SECURITY TESTING', { size: 34, fill: C.slate2, col: C.cream });
    return (t) => { charsPop(h, t, T(1, 2) - .15, .05); tf(cab, 470, drop(t, K.b + .1, 760), 1.1, 3); tf(t1, 540, drop(t, T(1, 5) - .1, 1000, .3), 1, -3); tf(t2, 540, drop(t, T(1, 8) - .1, 1120, .3), 1, 2); };
  });
  scene(K.c, K.d, (g) => {
    BG(g, 'dark', 540, 820);
    const h = head(g, 'INSIDE THE PLUG', { x: 540, y: 420, anchor: 'middle', max: 110, fill: C.cream, sh: C.red });
    const tip = el('g', { filter: 'url(#boil)' }, g); const shell = el('rect', { x: -330, y: -170, width: 660, height: 340, rx: 50, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 10 }, tip);
    const inner = el('g', {}, tip); el('rect', { x: -260, y: -110, width: 520, height: 220, rx: 14, fill: '#065F46' }, inner); el('rect', { x: -60, y: -60, width: 120, height: 120, rx: 10, fill: '#111827', stroke: C.red, 'stroke-width': 5 }, inner);
    const wf = wifi(g, C.red); const lab = tag(g, 'HIDDEN WI-FI CHIP', { size: 44, fill: C.red });
    return (t) => {
      charsPop(h, t, K.c + .05, .03); tf(tip, 540, 820, .85);
      const x = seg(t, T(2, 1) - .1, T(2, 3) + .2); shell.setAttribute('fill', `rgba(255,255,255,${(1 - x * .85).toFixed(2)})`); op(inner, x);
      tf(wf.g, 540, 690, 1.3); op(wf.g, t > T(2, 6) - .2 ? 1 : 0); wf.arcs.forEach((a, k) => op(a, (Math.floor(t * 4) % 3) >= k ? 1 : .2));
      tf(lab, 540, drop(t, T(2, 7), 1120, .3));
    };
  });
  scene(K.d, K.e, (g) => {
    BG(g, 'dark', 540, 820);
    const h = head(g, 'FAKE KEYBOARD', { x: 540, y: 420, anchor: 'middle', max: 120, fill: C.cream, sh: C.red });
    const kb = keyboardP(g); const ph = phone(g, .9, '#FFFFFF');
    const typed = txt(g, '', { x: 0, y: 0, 'font-size': 26, 'font-family': F.mono, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' });
    const S = '> open browser_';
    return (t) => {
      charsPop(h, t, T(3, 9) - .2, .04); tf(kb.g, 540, drop(t, T(3, 6) - .2, 1080), 1.4);
      kb.keys.forEach((k, i) => k.setAttribute('fill', t > T(3, 11) && (Math.floor(t * 12) + i * 7) % 11 === 0 ? C.red : '#CBD5E1'));
      tf(ph.g, 540, drop(t, K.d, 660), 1); tf(typed, 540, 640); typed.textContent = S.slice(0, clamp(Math.floor((t - T(3, 12)) * 10), 0, S.length));
    };
  });
  scene(K.e, K.f, (g) => {
    BG(g, 'dark', 540, 820);
    const ph = phone(g, .8, '#0B1220'); const lp = laptop(g); const hk = hacker(g);
    const waves = [0, 1, 2].map(() => el('path', { d: 'M0 0 C100 -70 200 -70 300 0', fill: 'none', stroke: C.red, 'stroke-width': 9, 'stroke-linecap': 'round' }, g));
    const ctl = tag(g, 'CONTROLLED OVER WI-FI', { size: 40, fill: C.red });
    return (t) => {
      tf(ph.g, 230, drop(t, K.e, 620), 1); tf(hk, 820, drop(t, K.e + .1, 960), .6); tf(lp.g, 760, drop(t, K.e + .2, 1130), .6);
      waves.forEach((w, k) => { tf(w, 300 + k * 140, 760 + k * 90, 1, 30); op(w, t > T(4, 7) - .2 ? (Math.floor(t * 6 + k) % 3 ? 1 : .3) : 0); });
      tf(ctl, 540, drop(t, T(4, 9) - .2, 400, .3));
    };
  });
  scene(K.f, K.g, (g) => {
    BG(g, 'cream', 540, 820);
    const h = head(g, 'NEVER PLUG IN', { x: 540, y: 420, anchor: 'middle', max: 130, sh: C.red });
    const cab = whiteCable(g); const x = xmark(g, 260);
    const t1 = tag(g, 'FOUND CABLES', { size: 50, fill: C.red });
    return (t) => { charsPop(h, t, T(5, 1) - .15, .04); tf(cab, 470, drop(t, K.f, 820), 1.2, -3); x.draw(t, T(5, 2)); tf(x.g, 540, 820); tf(t1, 540, drop(t, T(5, 8) - .2, 1130, .3), 1, -3); };
  });
  scene(K.g, K.end + 1, (g) => {
    BG(g, 'cream', 540, 820);
    const brand = chars(g, 'TechDecoded', { x: 540, y: 520, size: 120, family: F.slab, weight: 400, fill: C.ink, anchor: 'middle', shadow: { fill: C.orange, dx: 7, dy: 7 } });
    const wm = chars(g, 'with Max', { x: 540, y: 640, size: 80, family: F.bagel, weight: 400, fill: C.orange, anchor: 'middle' });
    const btn = el('g', {}, g); const btR = el('rect', { x: -300, y: -84, width: 600, height: 140, rx: 70, fill: 'url(#hlg)', stroke: C.ink, 'stroke-width': 7 }, btn);
    const btT = txt(btn, 'SUBSCRIBE', { x: 0, y: 8, 'font-size': 70, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    return (t) => { charsPop(brand, t, T(6, 2) - .1, .04); charsPop(wm, t, T(6, 3), .04); const tc = T(6, 6); tf(btn, 540, drop(t, T(6, 0) - .1, 900, .35), t > tc && t < tc + .12 ? .94 : 1);
      if (t > tc) { btT.textContent = 'SUBSCRIBED ✓'; btR.setAttribute('fill', C.ink); } else { btT.textContent = 'SUBSCRIBE'; btR.setAttribute('fill', 'url(#hlg)'); } };
  });
