  // ================= CHAPTER 1: inside the cable =================
  // c1a: "everyone thinks a charging cable carries only power"
  scene(K.c1a, K.c1b, (g) => {
    BG(g, 'cream', 1150, 560);
    const h = head(g, 'நம்ம எல்லாரும் நினைப்போம்...', { x: 1150, y: 220, anchor: 'middle', max: 96 });
    const cab = whiteCable(g);
    const bub = el('g', { filter: 'url(#boil)' }, g); el('ellipse', { cx: 0, cy: 0, rx: 330, ry: 120, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, bub);
    [[-150, 150, 26], [-200, 205, 16]].forEach(([x, y, r]) => el('circle', { cx: x, cy: y, r, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 6 }, bub));
    txt(bub, 'POWER ONLY ⚡', { x: 0, y: 22, 'font-size': 64, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    return (t) => {
      charsPop(h, t, K.c1a + .05, .03);
      tf(cab, 1050, drop(t, K.c1a + .1, 760), 1.1, -3);
      tf(bub, 1250, 470, pop(t, T(4, 9) - .2, .35) || .001);
    };
  });
  // c1b: "but that's not true. Cut it open: four small wires"
  scene(K.c1b, K.c1c, (g) => {
    BG(g, 'cream', 1000, 560);
    const h = head(g, 'உண்மை அது இல்ல!', { x: 1000, y: 220, anchor: 'middle', max: 110, sh: C.red });
    const st = stampEl(g, 'MYTH', { size: 120, color: C.red });
    const top = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: 0, y: -70, width: 1100, height: 70, rx: 30, fill: '#E5E7EB', stroke: C.ink, 'stroke-width': 8 }, top);
    const bot = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: 0, y: 0, width: 1100, height: 70, rx: 30, fill: '#E5E7EB', stroke: C.ink, 'stroke-width': 8 }, bot);
    const w4 = wires4(g, 1000);
    const sc = el('g', { filter: 'url(#boil)' }, g); el('path', { d: 'M0 0 L90 -30 L90 30 Z', fill: '#94A3B8', stroke: C.ink, 'stroke-width': 6 }, sc); el('circle', { cx: -26, cy: -22, r: 22, fill: 'none', stroke: C.red, 'stroke-width': 10 }, sc); el('circle', { cx: -26, cy: 22, r: 22, fill: 'none', stroke: C.red, 'stroke-width': 10 }, sc);
    const nums = [1, 2, 3, 4].map(n => { const c = el('g', {}, g); el('circle', { r: 34, fill: C.orange, stroke: C.ink, 'stroke-width': 6 }, c); txt(c, String(n), { x: 0, y: 14, 'font-size': 44, 'font-family': F.bagel, fill: C.cream, 'text-anchor': 'middle' }); return c; });
    const big = chars(g, '4 WIRES', { x: 1620, y: 880, size: 90, family: F.slab, weight: 400, fill: C.red, anchor: 'middle', shadow: { fill: C.ink, dx: 6, dy: 6 } });
    return (t) => {
      charsPop(h, t, K.c1b + .05, .03); stampAnim(st, t, T(4, 20) + .05, 1500, 360, -8);
      const cut = seg(t, T(4, 26) - .1, T(4, 29)); tf(sc, lerp(360, 1500, cut), 560); op(sc, cut > 0 && cut < 1 ? 1 : 0);
      const open = E.out(seg(t, T(4, 29) - .2, T(4, 30) + .2));
      tf(top, 400, 560 - open * 170); tf(bot, 400, 560 + open * 170); tf(w4.g, 450, 560, 1, 0); op(w4.g, open);
      nums.forEach((c, k) => { const t0 = T(4, 32) - .1 + k * .12; op(c, t > t0 ? 1 : 0); tf(c, 380, 464 + k * 64, pop(t, t0, .25) || .001); });
      charsPop(big, t, T(4, 34) - .1, .05);
    };
  });
  // c1c: red + black = power wires
  scene(K.c1c, K.c1d, (g) => {
    BG(g, 'cream', 960, 560);
    const h = head(g, 'POWER WIRES', { x: 960, y: 220, anchor: 'middle', max: 120, sh: C.yellow });
    const w4 = wires4(g, 1100);
    const bolts = []; for (let k = 0; k < 6; k++) bolts.push(txt(g, '⚡', { x: 0, y: 0, 'font-size': 64, 'font-family': F.sans, fill: C.yellow, stroke: C.ink, 'stroke-width': 4, 'paint-order': 'stroke', 'text-anchor': 'middle' }));
    const ph = phone(g, .8, C.green);
    const pct = txt(g, '5%', { x: 1700, y: 590, 'font-size': 70, 'font-family': F.bagel, fill: C.cream, 'text-anchor': 'middle' });
    return (t) => {
      charsPop(h, t, T(5, 12) - .2, .04);
      tf(w4.g, 330, 560); w4.W4.forEach((w, i) => op(w, i < 2 ? 1 : .25));
      bolts.forEach((b, k) => { const u = ((t - K.c1c) * .5 + k / 6) % 1; tf(b, 330 + u * 1100, (k % 2 ? 464 : 528) + 22); op(b, t > T(5, 1) - .1 ? 1 : 0); });
      tf(ph.g, 1700, 560, 1); const v = Math.min(100, 5 + Math.round(Math.max(0, t - T(5, 9)) * 18)); pct.textContent = v + '%';
    };
  });
  // c1d: green + white = data wires
  scene(K.c1d, K.c1e, (g) => {
    BG(g, 'blue', 960, 560);
    const h = head(g, 'DATA WIRES', { x: 960, y: 220, anchor: 'middle', max: 120, sh: C.blue });
    const w4 = wires4(g, 1100);
    const E8 = []; for (let k = 0; k < 8; k++) E8.push(env(g, k % 2 ? C.blue : C.red));
    const bits = txt(g, '0101 1001 0110', { x: 960, y: 870, 'font-size': 52, 'font-family': F.mono, 'font-weight': 800, fill: C.blue, 'text-anchor': 'middle' });
    return (t) => {
      charsPop(h, t, T(6, 12) - .2, .04);
      tf(w4.g, 410, 560); w4.W4.forEach((w, i) => op(w, i >= 2 ? 1 : .25));
      E8.forEach((e, k) => { const u = ((t - K.c1d) * .35 + k / 8) % 1; tf(e, 410 + u * 1100, (k % 2 ? 656 : 592)); op(e, t > T(6, 2) - .1 ? 1 : 0); });
      op(bits, t > T(6, 12) ? 1 : 0); bits.textContent = Array.from({ length: 3 }, (_, i) => ((Math.floor(t * 8) * 37 + i * 11) % 16).toString(2).padStart(4, '0')).join(' ');
    };
  });
  // c1e: copying photos phone -> laptop uses those two wires
  scene(K.c1e, K.c1f, (g) => {
    BG(g, 'cream', 960, 600);
    const h = head(g, 'PHONE → LAPTOP', { x: 960, y: 220, anchor: 'middle', max: 110 });
    const ph = phone(g, 1, '#1E293B'); const lp = laptop(g);
    const wire = el('path', { d: 'M520 760 C760 900 1080 900 1300 740', fill: 'none', stroke: C.green, 'stroke-width': 14, 'stroke-linecap': 'round' }, g);
    const P = []; for (let k = 0; k < 5; k++) P.push(icon(g, 'photo'));
    const lab = tag(g, 'DATA TRANSFER', { size: 34, fill: C.blue });
    return (t) => {
      charsPop(h, t, K.c1e + .05, .04);
      tf(ph.g, 420, drop(t, K.c1e + .05, 600), 1, -4); tf(lp.g, 1430, drop(t, K.c1e + .15, 620), .9, 2);
      P.forEach((c, k) => { const t0 = T(6, 20) + k * .35, u = seg(t, t0, t0 + 1.1); op(c, u > 0 && u < 1 ? 1 : 0); const p = wire.getPointAtLength(wire.getTotalLength() * E.io(u)); tf(c, p.x, p.y - 50, .5); });
      tf(lab, 960, drop(t, T(6, 27) - .2, 960, .3));
    };
  });
  // c1f: airport charging pillar, Max plugs in
  scene(K.c1f, K.c1g, (g) => {
    BG(g, 'blue', 1150, 560);
    const h = head(g, 'AIRPORT · FREE CHARGING', { x: 1150, y: 210, anchor: 'middle', max: 96 });
    const pl = plane(g); const k = kiosk(g); const ph = phone(g, .8, '#1E293B');
    const cab = cableTo(g, 'M1300 440 C1300 650 1000 720 900 660');
    return (t) => {
      charsPop(h, t, K.c1f + .05, .03);
      tf(pl, lerp(-300, 2300, seg(t, K.c1f, K.c1g)), 330, .7, -8);
      tf(k.g, 1300, drop(t, K.c1f, 580), .9); tf(ph.g, 880, drop(t, K.c1f + .15, 660), 1, 6);
      cab.setAttribute('stroke-dashoffset', (2000 * (1 - E.out(seg(t, T(7, 9) - .2, T(7, 10) + .3)))).toFixed(0));
    };
  });
  // c1g: what is behind the wall? hidden mini computer
  scene(K.c1g, K.c1h, (g) => {
    BG(g, 'dark', 1100, 560);
    const wall = el('g', {}, g); el('rect', { x: 0, y: 0, width: 520, height: 1080, fill: '#CBD5E1' }, wall); for (let r = 0; r < 14; r++) for (let c = 0; c < 4; c++) el('rect', { x: (r % 2 ? 0 : -60) + c * 130, y: r * 80, width: 124, height: 74, fill: '#94A3B8', stroke: '#64748B', 'stroke-width': 4 }, wall);
    const h = head(g, 'சுவருக்கு பின்னாடி?', { x: 620, y: 255, max: 100, fill: C.cream, sh: C.red });
    const q = chars(g, '?', { x: 1300, y: 640, size: 360, family: F.bagel, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.red, dx: 10, dy: 10 } });
    const board = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -260, y: -170, width: 520, height: 340, rx: 18, fill: '#065F46', stroke: C.ink, 'stroke-width': 8 }, board);
    for (let k = 0; k < 10; k++) el('path', { d: `M${-230 + k * 46} -150 L${-230 + k * 46} ${-60 + (k % 3) * 40} L${-200 + k * 40} ${80}`, fill: 'none', stroke: C.yellow, 'stroke-width': 4, opacity: .8 }, board);
    el('rect', { x: -90, y: -70, width: 180, height: 140, rx: 10, fill: '#111827', stroke: C.red, 'stroke-width': 6 }, board); const led = el('circle', { cx: 200, cy: -130, r: 14, fill: C.red }, board);
    const cab = el('path', { d: 'M520 560 L1000 560', stroke: C.cream, 'stroke-width': 14 }, g);
    const lab = tag(g, 'HIDDEN MINI COMPUTER?', { size: 34, fill: C.red });
    const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      charsPop(h, t, K.c1g + .05, .03);
      const pan = E.io(seg(t, K.c1g, K.c1g + .8)); tf(wall, lerp(700, 0, pan), 0);
      const rev = t > T(7, 27) - .1; op(q.g, rev ? 0 : 1); charsPop(q, t, K.c1g + .6, .05, .35, 80);
      op(board, rev ? 1 : 0); tf(board, 1300, 560, rev ? (pop(t, T(7, 27) - .1, .35) || .001) : .001); op(led, Math.floor(t * 4) % 2 ? .3 : 1);
      op(cab, rev ? 1 : 0); tf(lab, 1300, drop(t, T(7, 31) - .1, 830, .3));
    };
  });
  // c1h: = plugging straight into a hacker's computer
  scene(K.c1h, K.c1i, (g) => {
    BG(g, 'dark', 960, 560);
    const ph = phone(g, 1, '#0B1220'); const lp = laptop(g); const hk = hacker(g);
    const eq = chars(g, '=', { x: 860, y: 640, size: 220, family: F.bagel, weight: 400, fill: C.red, anchor: 'middle' });
    const port = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -110, y: -60, width: 220, height: 120, rx: 18, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 7 }, port); el('rect', { x: -70, y: -20, width: 140, height: 40, rx: 6, fill: C.ink }, port);
    txt(port, 'PUBLIC PORT', { x: 0, y: 110, 'font-size': 32, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' });
    const st = stampEl(g, "HACKER'S COMPUTER", { size: 64, color: C.red });
    return (t) => {
      tf(ph.g, 230, drop(t, K.c1h, 560), .8, -4); tf(port, 530, drop(t, K.c1h + .1, 560));
      charsPop(eq, t, T(7, 39) - .1, .05, .3, 60);
      tf(lp.g, 1350, drop(t, T(7, 42) - .3, 620), .8); tf(hk, 1610, drop(t, T(7, 42) - .2, 470), .65);
      stampAnim(st, t, T(7, 46) + .05, 1380, 300, -6);
    };
  });
  // c1i: what happens in just 3 seconds?
  scene(K.c1i, K.c2card, (g) => {
    bg(g, '#7F1D1D'); halftone(g, { color: C.red, step: 26, angle: 20, f: radial(960, 540, 900, .9), maxK: .7 });
    const big = chars(g, '3', { x: 760, y: 720, size: 520, family: F.bagel, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.ink, dx: 14, dy: 14 } });
    const sec = chars(g, 'SECONDS', { x: 1250, y: 640, size: 140, family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.ink, dx: 8, dy: 8 } });
    const sw = stopwatch(g);
    const q = chars(g, 'என்ன நடக்கும்?', { x: 1250, y: 800, size: 80, family: F.slab, weight: 400, fill: C.yellow, anchor: 'middle' });
    return (t) => {
      charsPop(big, t, T(8, 10) - .1, .05, .4, 140); charsPop(sec, t, T(8, 11) - .1, .03);
      tf(sw.g, 1660, 300, .45); sw.hand.setAttribute('transform', `rotate(${Math.floor((t - K.c1i) * 2) * 30})`);
      charsPop(q, t, T(8, 14) - .1, .03);
    };
  });
