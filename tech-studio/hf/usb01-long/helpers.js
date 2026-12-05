  const head = (g, s, { x = 90, y = 230, max = 120, fill = C.ink, sh = C.orange, anchor = 'start' } = {}) => {
    y = Math.max(y, 255); const avail = anchor === 'middle' ? 2 * Math.min(x, 1920 - x) - 160 : 1840 - x;
    const sz = Math.min(max, avail / measure(s, 100, F.slab, 400) * 100);
    return chars(g, s, { x, y, size: sz, family: F.slab, weight: 400, fill, anchor, shadow: { fill: sh, dx: 7, dy: 7 } }); };
  const tag = (p, s, { size = 32, fill = C.ink, col = C.cream } = {}) => { const g = el('g', {}, p); const w = measure(s, size, F.mono, 800) + 40;
    el('rect', { x: -w / 2, y: -size * .9, width: w, height: size * 1.5, rx: 10, fill, stroke: C.ink, 'stroke-width': 5 }, g);
    txt(g, s, { x: 0, y: size * .2, 'font-size': size, 'font-family': F.mono, 'font-weight': 800, fill: col, 'text-anchor': 'middle' }); return g; };
  const drop = (t, t0, y1, d = .4) => lerp(1500, y1, E.back(seg(t, t0, t0 + d)));
  const slideX = (t, t0, x1, from = 2300, d = .4) => lerp(from, x1, E.back(seg(t, t0, t0 + d)));
  const phone = (p, s = 1, scr = '#334155') => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -95 * s, y: -190 * s, width: 190 * s, height: 380 * s, rx: 32 * s, fill: C.ink }, g);
    const screen = el('rect', { x: -80 * s, y: -165 * s, width: 160 * s, height: 315 * s, rx: 14 * s, fill: scr }, g);
    el('rect', { x: -26 * s, y: -180 * s, width: 52 * s, height: 8 * s, rx: 4 * s, fill: '#475569' }, g); return { g, screen }; };
  const laptop = (p) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -230, y: -170, width: 460, height: 300, rx: 18, fill: C.ink }, g);
    const scr = el('rect', { x: -206, y: -148, width: 412, height: 256, rx: 8, fill: '#111827' }, g);
    el('path', { d: 'M-290 130 L290 130 L260 170 L-260 170 Z', fill: '#475569', stroke: C.ink, 'stroke-width': 6, 'stroke-linejoin': 'round' }, g);
    for (let k = 0; k < 6; k++) el('rect', { x: -180, y: -125 + k * 36, width: 120 + (k * 53) % 200, height: 14, rx: 4, fill: k % 2 ? '#22C55E' : '#16A34A', opacity: .8 }, g);
    return { g, scr }; };
  const hacker = (p) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('path', { d: 'M-200 320 C-200 160 -130 80 0 80 C130 80 200 160 200 320 Z', fill: '#111827', stroke: C.red, 'stroke-width': 6 }, g);
    el('path', { d: 'M-120 110 C-130 -50 -60 -130 0 -130 C60 -130 130 -50 120 110 C100 160 -100 160 -120 110 Z', fill: '#1F2937', stroke: C.red, 'stroke-width': 6 }, g);
    el('ellipse', { cx: 0, cy: 20, rx: 72, ry: 90, fill: '#05070D' }, g); el('rect', { x: -44, y: 4, width: 88, height: 14, rx: 7, fill: C.red }, g); return g; };
  const kiosk = (p) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -230, y: -330, width: 460, height: 660, rx: 30, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 10 }, g);
    el('rect', { x: -230, y: -330, width: 460, height: 110, rx: 30, fill: C.blue, stroke: C.ink, 'stroke-width': 10 }, g);
    txt(g, 'FREE CHARGING', { x: 0, y: -258, 'font-size': 44, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    const ports = [-120, 0, 120].map(y => { el('rect', { x: -100, y: y - 35, width: 200, height: 70, rx: 12, fill: C.ink }, g); el('rect', { x: -74, y: y - 17, width: 148, height: 34, rx: 6, fill: '#64748B' }, g); return y; });
    txt(g, 'USB', { x: 0, y: 260, 'font-size': 52, 'font-family': F.bagel, fill: C.ink, 'text-anchor': 'middle' }); return { g, ports }; };
  const icon = (p, kind) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -70, y: -70, width: 140, height: 140, rx: 30, fill: kind === 'upi' ? C.green : kind === 'otp' ? C.blue : C.orange, stroke: C.ink, 'stroke-width': 7 }, g);
    if (kind === 'photo') { el('rect', { x: -40, y: -30, width: 80, height: 60, rx: 6, fill: C.cream }, g); el('path', { d: 'M-34 24 L-10 -6 L8 14 L18 2 L34 24 Z', fill: C.green }, g); el('circle', { cx: 18, cy: -14, r: 8, fill: C.yellow }, g); }
    if (kind === 'otp') { el('path', { d: 'M-22 -6 L-22 -26 C-22 -50 22 -50 22 -26 L22 -6', fill: 'none', stroke: C.cream, 'stroke-width': 10 }, g); el('rect', { x: -36, y: -8, width: 72, height: 54, rx: 8, fill: C.cream }, g); txt(g, 'OTP', { x: 0, y: 30, 'font-size': 24, 'font-family': F.mono, 'font-weight': 800, fill: C.blue, 'text-anchor': 'middle' }); }
    if (kind === 'upi') { txt(g, '₹', { x: 0, y: 32, 'font-size': 96, 'font-family': F.sans, 'font-weight': 900, fill: C.cream, 'text-anchor': 'middle' }); }
    return g; };
  const shield = (p, n) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('path', { d: 'M0 -120 L100 -80 C100 20 70 90 0 130 C-70 90 -100 20 -100 -80 Z', fill: C.green, stroke: C.ink, 'stroke-width': 9, 'stroke-linejoin': 'round' }, g);
    txt(g, String(n), { x: 0, y: 40, 'font-size': 120, 'font-family': F.bagel, fill: C.cream, 'text-anchor': 'middle' }); return g; };
  const cableTo = (p, d, col = C.cream, w = 16) => el('path', { d, fill: 'none', stroke: col, 'stroke-width': w, 'stroke-linecap': 'round', 'stroke-dasharray': 2000, 'stroke-dashoffset': 2000 }, p);

