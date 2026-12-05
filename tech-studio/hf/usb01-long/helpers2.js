  // ---------- extra props for the full video ----------
  const BG = (g, kind = 'cream', cx = 960, cy = 560) => {
    if (kind === 'dark') { bg(g, C.slate); halftone(g, { color: C.slate2, step: 26, angle: 20, f: radial(cx, cy, 1000, .9), maxK: .7 }); halftone(g, { color: '#7F1D1D', step: 22, angle: 60, f: edge(1250, 1.3), maxK: .6 }).setAttribute('class', 'mul'); return; }
    if (kind === 'green') { bg(g, C.paper); halftone(g, { color: '#A7F3D0', step: 24, angle: 15, f: radial(cx, cy, 820, 1.0), maxK: .64 }); halftone(g, { color: '#6EE7B7', step: 22, angle: 60, f: edge(1300, 1.4), maxK: .5 }).setAttribute('class', 'mul'); return; }
    if (kind === 'blue') { bg(g, C.paper); halftone(g, { color: '#BFDBFE', step: 24, angle: 15, f: radial(cx, cy, 800, 1.0), maxK: .62 }); halftone(g, { color: C.peach, step: 22, angle: 60, f: edge(1300, 1.4), maxK: .5 }).setAttribute('class', 'mul'); return; }
    bg(g, C.paper); halftone(g, { color: '#FCD9B6', step: 24, angle: 15, f: radial(cx, cy, 820, 1.0), maxK: .64 }); halftone(g, { color: C.peach, step: 22, angle: 60, f: edge(1300, 1.4), maxK: .5 }).setAttribute('class', 'mul'); };
  const chapterCard = (g, n, title, col = C.orange, bgc = C.ink) => {
    bg(g, bgc); halftone(g, { color: bgc === C.ink ? '#3A2E26' : '#065F46', step: 26, angle: 20, f: radial(960, 540, 900, .9), maxK: .62 });
    const k = chars(g, `CHAPTER ${n}`, { x: 960, y: 430, size: 70, family: F.mono, weight: 800, fill: col, anchor: 'middle' });
    const h = chars(g, title, { x: 960, y: 600, size: Math.min(110, 1700 / measure(title, 100, F.slab, 400) * 100), family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: col, dx: 7, dy: 7 } });
    const bar = el('rect', { x: 560, y: 660, width: 0, height: 14, rx: 7, fill: col }, g);
    return (t, t0) => { charsPop(k, t, t0 + .05, .03, .3, 40); charsPop(h, t, t0 + .25, .025, .35, 60); bar.setAttribute('width', (800 * E.out(seg(t, t0 + .3, t0 + .9))).toFixed(0)); }; };
  const env = (p, col = C.blue) => { const g = el('g', {}, p); el('rect', { x: -28, y: -19, width: 56, height: 38, rx: 5, fill: C.cream, stroke: col, 'stroke-width': 5 }, g); el('path', { d: 'M-28 -19 L0 4 L28 -19', fill: 'none', stroke: col, 'stroke-width': 5 }, g); return g; };
  const bugP = (p, s = 1) => { const g = el('g', { filter: 'url(#boil)' }, p);
    [-1, 1].forEach(d => { for (let k = -1; k <= 1; k++) el('line', { x1: 0, y1: k * 16 * s, x2: d * 44 * s, y2: (k * 22 - 6) * s, stroke: C.ink, 'stroke-width': 6 * s, 'stroke-linecap': 'round' }, g); });
    el('ellipse', { cx: 0, cy: 4 * s, rx: 28 * s, ry: 36 * s, fill: C.red, stroke: C.ink, 'stroke-width': 6 * s }, g); el('circle', { cx: 0, cy: -34 * s, r: 16 * s, fill: C.ink }, g);
    el('line', { x1: 0, y1: -20 * s, x2: 0, y2: 38 * s, stroke: C.ink, 'stroke-width': 4 * s }, g); return g; };
  const popup = (p, title, body, a = 'DENY', b = 'ALLOW', w = 560) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -w / 2, y: -150, width: w, height: 300, rx: 26, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, g);
    txt(g, title, { x: 0, y: -70, 'font-size': 36, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    txt(g, body, { x: 0, y: -20, 'font-size': 26, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'middle' });
    const A = el('g', {}, g), Bt = el('g', {}, g);
    el('rect', { x: -w / 2 + 30, y: 40, width: w / 2 - 45, height: 80, rx: 16, fill: '#E2E8F0', stroke: C.ink, 'stroke-width': 5 }, A); txt(A, a, { x: -w / 4 + 8, y: 92, 'font-size': 34, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    const bR = el('rect', { x: 15, y: 40, width: w / 2 - 45, height: 80, rx: 16, fill: C.blue, stroke: C.ink, 'stroke-width': 5 }, Bt); txt(Bt, b, { x: w / 4 - 8, y: 92, 'font-size': 34, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    return { g, A, Bt, bR }; };
  const mark = (p, ok, s = 1) => { const g = el('g', {}, p); el('circle', { r: 46 * s, fill: ok ? C.green : C.red, stroke: C.ink, 'stroke-width': 6 }, g);
    if (ok) el('path', { d: `M${-22 * s} 0 L${-6 * s} ${18 * s} L${24 * s} ${-18 * s}`, fill: 'none', stroke: C.cream, 'stroke-width': 11 * s, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g);
    else el('path', { d: `M${-18 * s} ${-18 * s} L${18 * s} ${18 * s} M${18 * s} ${-18 * s} L${-18 * s} ${18 * s}`, stroke: C.cream, 'stroke-width': 11 * s, 'stroke-linecap': 'round' }, g); return g; };
  const wires4 = (p, len = 1000) => { const g = el('g', { filter: 'url(#boil)' }, p); const W4 = [];
    [[C.red, -96], ['#111827', -32], [C.green, 32], ['#F8FAFC', 96]].forEach(([col, y]) => { el('path', { d: `M0 ${y} L${len} ${y}`, stroke: C.ink, 'stroke-width': 40, 'stroke-linecap': 'round' }, g);
      W4.push(el('path', { d: `M0 ${y} L${len} ${y}`, stroke: col, 'stroke-width': 28, 'stroke-linecap': 'round' }, g)); }); return { g, W4 }; };
  const socket = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('rect', { x: -150, y: -150, width: 300, height: 300, rx: 30, fill: '#F1F5F9', stroke: C.ink, 'stroke-width': 9 }, g);
    [[-55, 40], [55, 40], [0, -55]].forEach(([x, y], k) => el('circle', { cx: x, cy: y, r: k === 2 ? 30 : 24, fill: C.ink }, g)); return g; };
  const adapter = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('rect', { x: -90, y: -110, width: 180, height: 220, rx: 26, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 8 }, g);
    el('rect', { x: -40, y: 60, width: 80, height: 26, rx: 6, fill: C.ink }, g); txt(g, '⚡', { x: 0, y: 10, 'font-size': 70, 'font-family': F.sans, fill: C.orange, 'text-anchor': 'middle' }); return g; };
  const powerbank = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('rect', { x: -110, y: -190, width: 220, height: 380, rx: 30, fill: C.slate2, stroke: C.ink, 'stroke-width': 8 }, g);
    for (let k = 0; k < 4; k++) el('rect', { x: -60, y: -120 + k * 70, width: 120, height: 48, rx: 8, fill: C.green }, g); txt(g, 'POWER BANK', { x: 0, y: 170, 'font-size': 24, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' }); return g; };
  const toggleP = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); const bgR = el('rect', { x: -70, y: -38, width: 140, height: 76, rx: 38, fill: C.green, stroke: C.ink, 'stroke-width': 6 }, g);
    const knob = el('circle', { cx: 32, cy: 0, r: 28, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 5 }, g); return { g, bgR, knob }; };
  const keyboardP = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('rect', { x: -330, y: -110, width: 660, height: 220, rx: 22, fill: C.slate2, stroke: C.ink, 'stroke-width': 8 }, g); const keys = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 10; c++) keys.push(el('rect', { x: -300 + c * 60, y: -85 + r * 58, width: 50, height: 48, rx: 8, fill: '#CBD5E1' }, g)); return { g, keys }; };
  const house = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('path', { d: 'M-160 -40 L0 -170 L160 -40 Z', fill: C.red, stroke: C.ink, 'stroke-width': 8, 'stroke-linejoin': 'round' }, g);
    el('rect', { x: -130, y: -40, width: 260, height: 200, fill: C.cream, stroke: C.ink, 'stroke-width': 8 }, g); el('rect', { x: -30, y: 60, width: 60, height: 100, fill: C.orange, stroke: C.ink, 'stroke-width': 6 }, g); return g; };
  const plane = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('path', { d: 'M-130 0 L100 -14 C130 -14 140 0 130 8 L100 14 L-130 14 Z M-20 0 L-70 -80 L-40 -80 L40 0 Z M-20 10 L-70 90 L-40 90 L40 10 Z M-120 0 L-150 -50 L-128 -50 L-100 0 Z', fill: C.blue, stroke: C.ink, 'stroke-width': 6, 'stroke-linejoin': 'round' }, g); return g; };
  const cup = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('path', { d: 'M-60 -50 L60 -50 L50 60 L-50 60 Z', fill: C.cream, stroke: C.ink, 'stroke-width': 7 }, g);
    el('path', { d: 'M60 -30 C100 -30 100 30 55 30', fill: 'none', stroke: C.ink, 'stroke-width': 7 }, g); el('path', { d: 'M-20 -70 C-30 -90 -10 -100 -20 -120 M10 -70 C0 -90 20 -100 10 -120', fill: 'none', stroke: '#94A3B8', 'stroke-width': 5 }, g); return g; };
  const wifi = (p, col = C.red) => { const g = el('g', {}, p); const arcs = [30, 60, 90].map(r => el('path', { d: `M${-r} ${-r * .2} A${r} ${r} 0 0 1 ${r} ${-r * .2}`, fill: 'none', stroke: col, 'stroke-width': 12, 'stroke-linecap': 'round' }, g));
    el('circle', { cx: 0, cy: 10, r: 10, fill: col }, g); return { g, arcs }; };
  const whiteCable = (p) => { const g = el('g', { filter: 'url(#boil)' }, p); el('path', { d: 'M-380 0 C-200 -90 0 90 200 0', fill: 'none', stroke: C.ink, 'stroke-width': 28, 'stroke-linecap': 'round' }, g);
    el('path', { d: 'M-380 0 C-200 -90 0 90 200 0', fill: 'none', stroke: '#FFFFFF', 'stroke-width': 16, 'stroke-linecap': 'round' }, g);
    el('rect', { x: 190, y: -36, width: 130, height: 72, rx: 14, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, g); el('rect', { x: 318, y: -16, width: 46, height: 32, rx: 6, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 5 }, g); return g; };
  const sticky = (p, s, col = C.yellow, size = 40) => { const g = el('g', {}, p); const w = measure(s, size, F.sans, 900) + 50;
    el('rect', { x: -w / 2, y: -size * .95, width: w, height: size * 1.6, rx: 8, fill: col, stroke: C.ink, 'stroke-width': 5 }, g);
    txt(g, s, { x: 0, y: size * .3, 'font-size': size, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' }); return g; };
