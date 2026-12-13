  // ================= trend27ta: data-driven scene kit (scenes come from tools/build_trend27ta_long.py) =================
  const SC = __SCENES__, LOGO = __LOGOS__;
  const INR = (v) => Math.round(v).toLocaleString('en-IN');
  const logoEl = (p, name, size) => { const g = el('g', {}, p); g.innerHTML = LOGO[name]; const s = g.firstElementChild;
    const vb = (s.getAttribute('viewBox') || '0 0 1 1').split(/\s+/).map(Number); const ar = vb[3] / vb[2];
    const w = ar > 1 ? size / ar : size, h = ar > 1 ? size : size * ar;
    s.setAttribute('width', w); s.setAttribute('height', h); s.setAttribute('x', -w / 2); s.setAttribute('y', -h / 2); return { g, w, h }; };
  const T2 = (s, a) => txt(s.p, s.s, a);
  // ---------- extra props ----------
  const ram = (p, s = 1) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -330 * s, y: -80 * s, width: 660 * s, height: 160 * s, rx: 10 * s, fill: '#15803D', stroke: C.ink, 'stroke-width': 8 }, g);
    for (let k = 0; k < 8; k++) el('rect', { x: (-300 + k * 76) * s, y: -50 * s, width: 56 * s, height: 70 * s, rx: 4, fill: C.ink }, g);
    for (let k = 0; k < 30; k++) el('rect', { x: (-310 + k * 21) * s, y: 62 * s, width: 12 * s, height: 30 * s, fill: C.yellow, stroke: C.ink, 'stroke-width': 2 }, g);
    el('rect', { x: -14 * s, y: 58 * s, width: 28 * s, height: 40 * s, fill: C.paper }, g); return g; };
  const server = (p, s = 1) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -150 * s, y: -230 * s, width: 300 * s, height: 460 * s, rx: 20 * s, fill: C.slate2, stroke: C.ink, 'stroke-width': 8 }, g);
    for (let k = 0; k < 5; k++) { el('rect', { x: -120 * s, y: (-200 + k * 86) * s, width: 240 * s, height: 66 * s, rx: 8, fill: '#334155' }, g);
      el('circle', { cx: 90 * s, cy: (-167 + k * 86) * s, r: 9 * s, fill: k % 2 ? C.green : C.orange }, g); } return g; };
  const satellite = (p, s = 1, body = '#CBD5E1') => { const g = el('g', { filter: 'url(#boil)' }, p);
    [-1, 1].forEach(d => { el('rect', { x: d > 0 ? 70 * s : -270 * s, y: -60 * s, width: 200 * s, height: 120 * s, fill: C.blue, stroke: C.ink, 'stroke-width': 6 }, g);
      for (let k = 1; k < 4; k++) el('line', { x1: (d > 0 ? 70 : -270) * s + k * 50 * s, y1: -60 * s, x2: (d > 0 ? 70 : -270) * s + k * 50 * s, y2: 60 * s, stroke: '#1E3A8A', 'stroke-width': 3 }, g);
      el('rect', { x: d > 0 ? 50 * s : -70 * s, y: -8 * s, width: 20 * s, height: 16 * s, fill: C.ink }, g); });
    el('rect', { x: -50 * s, y: -80 * s, width: 100 * s, height: 160 * s, rx: 12 * s, fill: body, stroke: C.ink, 'stroke-width': 7 }, g);
    el('circle', { cx: 0, cy: -100 * s, r: 18 * s, fill: C.orange, stroke: C.ink, 'stroke-width': 5 }, g); return g; };
  const earth = (p, r = 220) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('circle', { r, fill: C.blue, stroke: C.ink, 'stroke-width': 8 }, g);
    el('path', { d: `M${-r * .6} ${-r * .3} C${-r * .3} ${-r * .7} ${r * .1} ${-r * .5} ${r * .05} ${-r * .15} C${r * .2} ${r * .1} ${-r * .2} ${r * .3} ${-r * .5} ${r * .2} Z`, fill: C.green, stroke: C.ink, 'stroke-width': 5 }, g);
    el('path', { d: `M${r * .3} ${r * .2} C${r * .6} ${r * .1} ${r * .75} ${r * .4} ${r * .45} ${r * .65} C${r * .3} ${r * .5} ${r * .2} ${r * .4} ${r * .3} ${r * .2} Z`, fill: C.green, stroke: C.ink, 'stroke-width': 5 }, g); return g; };
  const gpu = (p, s = 1, label = 'AI GPU') => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -260 * s, y: -180 * s, width: 520 * s, height: 360 * s, rx: 18 * s, fill: '#1E293B', stroke: C.ink, 'stroke-width': 8 }, g);
    el('rect', { x: -110 * s, y: -110 * s, width: 220 * s, height: 220 * s, rx: 10, fill: '#475569', stroke: C.ink, 'stroke-width': 6 }, g);
    txt(g, label, { x: 0, y: 14 * s, 'font-size': 40 * s, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' });
    const stacks = [-1, 1].map(d => { const st = el('g', {}, g); for (let k = 0; k < 5; k++) el('rect', { x: (d > 0 ? 140 : -230) * s, y: (60 - k * 34) * s, width: 90 * s, height: 28 * s, rx: 4, fill: C.orange, stroke: C.ink, 'stroke-width': 4 }, st); return st; });
    return { g, stacks }; };
  const robot = (p, s = 1, col = '#E2E8F0') => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -70 * s, y: -300 * s, width: 140 * s, height: 120 * s, rx: 40 * s, fill: col, stroke: C.ink, 'stroke-width': 7 }, g);
    el('rect', { x: -50 * s, y: -265 * s, width: 100 * s, height: 40 * s, rx: 20 * s, fill: C.ink }, g);
    [-22, 22].forEach(x => el('circle', { cx: x * s, cy: -245 * s, r: 9 * s, fill: C.blue }, g));
    el('rect', { x: -95 * s, y: -170 * s, width: 190 * s, height: 220 * s, rx: 40 * s, fill: col, stroke: C.ink, 'stroke-width': 7 }, g);
    [-1, 1].forEach(d => { el('rect', { x: (d > 0 ? 100 : -130) * s, y: -160 * s, width: 30 * s, height: 190 * s, rx: 15 * s, fill: col, stroke: C.ink, 'stroke-width': 6 }, g);
      el('rect', { x: (d > 0 ? 18 : -63) * s, y: 55 * s, width: 45 * s, height: 190 * s, rx: 18 * s, fill: col, stroke: C.ink, 'stroke-width': 6 }, g); });
    return g; };
  const operator = (p) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('path', { d: 'M-170 250 C-170 110 -100 50 0 50 C100 50 170 110 170 250 Z', fill: C.blue, stroke: C.ink, 'stroke-width': 7 }, g);
    el('circle', { cx: 0, cy: -40, r: 90, fill: '#F0C4A0', stroke: C.ink, 'stroke-width': 7 }, g);
    el('rect', { x: -105, y: -80, width: 210, height: 70, rx: 26, fill: C.ink }, g); el('rect', { x: -85, y: -66, width: 170, height: 40, rx: 16, fill: '#7C3AED' }, g);
    txt(g, 'VR', { x: 0, y: -36, 'font-size': 30, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' }); return g; };
  const bill = (p, title = 'CLOUD BILL') => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('path', { d: 'M-200 -260 L200 -260 L200 230 L170 260 L140 230 L110 260 L80 230 L50 260 L20 230 L-10 260 L-40 230 L-70 260 L-100 230 L-130 260 L-160 230 L-200 260 Z', fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, g);
    txt(g, title, { x: 0, y: -190, 'font-size': 40, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    for (let k = 0; k < 5; k++) el('rect', { x: -150, y: -140 + k * 50, width: 300 - (k % 2) * 80, height: 16, rx: 8, fill: '#CBD5E1' }, g);
    const tot = txt(g, '$ ? ? ? ?', { x: 0, y: 170, 'font-size': 64, 'font-family': F.bagel, fill: C.red, 'text-anchor': 'middle' }); return g; };
  const pkg = (p, s = 1, col = '#D6A26B', label = '') => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('path', { d: `M0 ${-90 * s} L${100 * s} ${-45 * s} L${100 * s} ${60 * s} L0 ${105 * s} L${-100 * s} ${60 * s} L${-100 * s} ${-45 * s} Z`, fill: col, stroke: C.ink, 'stroke-width': 6, 'stroke-linejoin': 'round' }, g);
    el('path', { d: `M${-100 * s} ${-45 * s} L0 0 L${100 * s} ${-45 * s} M0 0 L0 ${105 * s}`, fill: 'none', stroke: C.ink, 'stroke-width': 5 }, g);
    if (label) txt(g, label, { x: 0, y: 150 * s, 'font-size': 30 * s, 'font-family': F.mono, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' }); return g; };
  const worm = (p) => { const g = el('g', { filter: 'url(#boil)' }, p);
    for (let k = 5; k >= 0; k--) el('circle', { cx: -k * 46, cy: Math.sin(k) * 14, r: 34 - k * 2, fill: k ? '#B91C1C' : C.red, stroke: C.ink, 'stroke-width': 6 }, g);
    el('circle', { cx: 10, cy: -10, r: 7, fill: C.cream }, g); return g; };
  const gauge = (p, label) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('path', { d: 'M-200 0 A200 200 0 0 1 200 0 Z', fill: C.cream, stroke: C.ink, 'stroke-width': 8 }, g);
    [[C.green, -180, -120], [C.yellow, -120, -60], [C.red, -60, 0]].forEach(([c, a0, a1]) => { const r = 170, p0 = [Math.cos(a0 * Math.PI / 180) * r, Math.sin(a0 * Math.PI / 180) * r], p1 = [Math.cos(a1 * Math.PI / 180) * r, Math.sin(a1 * Math.PI / 180) * r];
      el('path', { d: `M${p0[0]} ${p0[1]} A${r} ${r} 0 0 1 ${p1[0]} ${p1[1]}`, fill: 'none', stroke: c, 'stroke-width': 30 }, g); });
    const needle = el('g', {}, g); el('rect', { x: -6, y: -160, width: 12, height: 160, rx: 6, fill: C.ink }, needle); el('circle', { r: 20, fill: C.ink }, g);
    txt(g, label, { x: 0, y: 60, 'font-size': 40, 'font-family': F.mono, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' }); return { g, needle }; };
  const appwin = (p, title, body, w = 520, h = 320, col = C.blue) => { const g = el('g', { filter: 'url(#boil)' }, p);
    el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 18, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, g);
    el('rect', { x: -w / 2, y: -h / 2, width: w, height: 60, rx: 18, fill: col, stroke: C.ink, 'stroke-width': 7 }, g);
    [0, 1, 2].forEach(k => el('circle', { cx: -w / 2 + 34 + k * 30, cy: -h / 2 + 30, r: 9, fill: C.cream }, g));
    txt(g, title, { x: 0, y: -h / 2 + 42, 'font-size': 30, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    txt(g, body, { x: 0, y: 30, 'font-size': 40, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' }); return g; };
  const bubbleEl = (p, s, col = '#FFFFFF', size = 40, right = false) => { const g = el('g', { filter: 'url(#boil)' }, p); const w = measure(s, size, F.sans, 900) + 70, h = size * 2;
    el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 30, fill: col, stroke: C.ink, 'stroke-width': 6 }, g);
    el('path', { d: right ? `M${w / 2 - 60} ${h / 2 - 4} L${w / 2 - 20} ${h / 2 + 40} L${w / 2 - 100} ${h / 2 - 4} Z` : `M${-w / 2 + 60} ${h / 2 - 4} L${-w / 2 + 20} ${h / 2 + 40} L${-w / 2 + 100} ${h / 2 - 4} Z`, fill: col, stroke: C.ink, 'stroke-width': 6, 'stroke-linejoin': 'round' }, g);
    el('rect', { x: right ? w / 2 - 110 : -w / 2 + 50, y: h / 2 - 9, width: 60, height: 12, fill: col }, g);
    txt(g, s, { x: 0, y: size * .35, 'font-size': size, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' }); return g; };
  const PROPS = { phone: (g, e) => phone(g, e.s || 1, e.col || '#334155').g, laptop: (g) => laptop(g).g, hacker: (g) => hacker(g), house: (g) => house(g), keyboard: (g) => keyboardP(g).g,
    shield: (g, e) => shield(g, e.n ?? '✓'), bug: (g, e) => bugP(g, e.s || 1), ram: (g, e) => ram(g, e.s || 1), server: (g, e) => server(g, e.s || 1), satellite: (g, e) => satellite(g, e.s || 1),
    earth: (g, e) => earth(g, e.rad || 220), gpu: (g, e) => gpu(g, e.s || 1, e.label || 'AI GPU').g, robot: (g, e) => robot(g, e.s || 1, e.col), operator: (g) => operator(g), bill: (g, e) => bill(g, e.title),
    pkg: (g, e) => pkg(g, e.s || 1, e.col, e.label), worm: (g) => worm(g), plane: (g) => plane(g) };
  // ---------- element builders: each returns update(t) ----------
  const place = (n, t, e, x, y, s0 = 1, r = 0) => { const at = e.at; if (e.out && t >= e.out) { show(n, false); return false; } show(n, true);
    let sx = x, sy = y, sc = s0; const m = e.anim || 'pop';
    if (m === 'pop') { sc = s0 * (pop(t, at, .35) || .001); }
    else if (m === 'drop') { sy = t < at ? 1500 : drop(t, at, y); }
    else if (m === 'slide') { sx = t < at ? 2400 : slideX(t, at, x); }
    else if (m === 'slideL') { sx = t < at ? -500 : slideX(t, at, x, -500); }
    else if (m === 'fade') { op(n, seg(t, at, at + .3)); }
    if (e.float) sy += Math.sin((t - at) * 2.2) * e.float;
    if (e.shake && t >= e.shake && t < e.shake + .6) { const k = 1 - (t - e.shake) / .6; sx += Math.sin(t * 80) * 14 * k; r += Math.sin(t * 60) * 4 * k; }
    if (e.spin) r += (t - at) * e.spin;
    tf(n, sx, sy, sc, r + (e.r || 0)); return true; };
  const B = {
    head: (g, e) => { const h = head(g, e.s, { x: e.x ?? 1000, y: e.y ?? 255, anchor: e.anchor || 'middle', max: e.max || 110, fill: e.fill ? C[e.fill] : (e.dark ? C.cream : C.ink), sh: C[e.sh || 'orange'] });
      return (t) => { if (e.out && t >= e.out) { show(h.g, false); return; } show(h.g, true); charsPop(h, t, e.at, .03); }; },
    text: (g, e) => { const n = txt(g, e.s, { x: 0, y: 0, 'font-size': e.size || 46, 'font-family': e.mono ? F.mono : F.sans, 'font-weight': e.mono ? 800 : 900, fill: C[e.col || (e.dark ? 'cream' : 'ink')], 'text-anchor': e.anchor || 'middle' });
      return (t) => { if (t < e.at || (e.out && t >= e.out)) { show(n, false); return; } show(n, true); const p = E.out(seg(t, e.at, e.at + .3)); op(n, p); tf(n, e.x, e.y + 24 * (1 - p)); }; },
    card: (g, e) => { const n = el('g', { filter: 'url(#boil)' }, g); const w = e.w || 420, h = e.h || 340;
      el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 26, fill: C[e.bg || 'cream'], stroke: C.ink, 'stroke-width': 8 }, n);
      el('rect', { x: -w / 2, y: -h / 2, width: w, height: 16, rx: 8, fill: C[e.col || 'orange'] }, n);
      if (e.logo) tf(logoEl(n, e.logo, e.lsize || 130).g, 0, -h / 2 + 105);
      if (e.prop) { const pg = el('g', {}, n); PROPS[e.prop](pg, e); tf(pg, 0, -h / 2 + 105, e.ps || .4); }
      txt(n, e.title, { x: 0, y: h / 2 - 85, 'font-size': e.tsize || 46, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
      if (e.sub) txt(n, e.sub, { x: 0, y: h / 2 - 35, 'font-size': e.ssize || 32, 'font-family': F.mono, 'font-weight': 800, fill: C[e.col || 'orange'], 'text-anchor': 'middle' });
      return (t) => place(n, t, e, e.x, e.y); },
    logo: (g, e) => { const n = el('g', {}, g); const sz = e.size || 150;
      if (e.plate !== false) el('rect', { x: -sz * .7, y: -sz * .7, width: sz * 1.4, height: sz * 1.4, rx: sz * .25, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7, filter: 'url(#boil)' }, n);
      logoEl(n, e.name, sz);
      if (e.label) txt(n, e.label, { x: 0, y: sz * .7 + 56, 'font-size': e.lsize || 34, 'font-family': F.mono, 'font-weight': 800, fill: C[e.lcol || (e.dark ? 'cream' : 'ink')], 'text-anchor': 'middle' });
      return (t) => place(n, t, e, e.x, e.y); },
    count: (g, e) => { const n = el('g', {}, g); const size = e.size || 170;
      const v = txt(n, '', { x: 0, y: 0, 'font-size': size, 'font-family': F.bagel, fill: C[e.col || 'orange'], stroke: C.ink, 'stroke-width': 8, 'paint-order': 'stroke', 'text-anchor': e.anchor || 'middle' });
      const lb = e.label ? txt(n, e.label, { x: 0, y: size * .42 + 10, 'font-size': e.lsize || 40, 'font-family': F.sans, 'font-weight': 900, fill: C[e.dark ? 'cream' : 'ink'], 'text-anchor': e.anchor || 'middle' }) : null;
      return (t) => { if (!place(n, t, Object.assign({}, e, { anim: e.anim || 'fade' }), e.x, e.y)) return; if (t < e.at) { op(n, 0); return; }
        const p = E.out(seg(t, e.at, e.at + (e.dur || 1))); const val = lerp(e.from ?? 0, e.to, p);
        v.textContent = (e.pre || '') + (e.fmt === 'dec' ? val.toFixed(1) : e.fmt === 'raw' ? String(Math.round(val)) : INR(val)) + (e.suf || ''); }; },
    bars: (g, e) => { const n = el('g', {}, g); const W0 = e.w || 900, bh = e.bh || 90, gap = e.gap || 40, mx = e.max || Math.max(...e.items.map(i => i[1]));
      const rows = e.items.map((it, k) => { const y = k * (bh + gap);
        txt(n, it[0], { x: -20, y: y + bh * .65, 'font-size': e.lsize || 40, 'font-family': F.sans, 'font-weight': 900, fill: C[e.dark ? 'cream' : 'ink'], 'text-anchor': 'end' });
        el('rect', { x: 0, y, width: W0, height: bh, rx: 14, fill: e.dark ? '#334155' : '#E7DED3' }, n);
        const r = el('rect', { x: 0, y, width: 0, height: bh, rx: 14, fill: C[it[2] || 'orange'], stroke: C.ink, 'stroke-width': 6 }, n);
        const vt = txt(n, it[3] || '', { x: 0, y: y + bh * .7, 'font-size': bh * .62, 'font-family': F.bagel, fill: C[e.dark ? 'cream' : 'ink'] });
        return { r, vt, v: it[1], at: (e.ats && e.ats[k]) ?? e.at + k * .35 }; });
      return (t) => { if (e.out && t >= e.out) { show(n, false); return; } show(n, true); tf(n, e.x, e.y); op(n, seg(t, e.at - .1, e.at + .2));
        rows.forEach(r => { const p = E.out(seg(t, r.at, r.at + .8)); const w = W0 * r.v / mx * p; r.r.setAttribute('width', Math.max(0, w).toFixed(1)); r.vt.setAttribute('x', (w + 20).toFixed(1)); op(r.vt, p); }); }; },
    line: (g, e) => { const n = el('g', {}, g); const w = e.w || 820, h = e.h || 420; const ink = e.dark ? C.cream : C.ink;
      el('path', { d: `M0 0 L0 ${h} L${w} ${h}`, fill: 'none', stroke: ink, 'stroke-width': 7, 'stroke-linecap': 'round' }, n);
      const d = e.pts.map((p, i) => `${i ? 'L' : 'M'}${(p[0] * w).toFixed(1)} ${(h - p[1] * h).toFixed(1)}`).join(' ');
      const pth = el('path', { d, fill: 'none', stroke: C[e.col || 'red'], 'stroke-width': 14, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, n);
      const L = e.pts.reduce((a, p, i) => i ? a + Math.hypot((p[0] - e.pts[i - 1][0]) * w, (p[1] - e.pts[i - 1][1]) * h) : 0, 0);
      pth.setAttribute('stroke-dasharray', L); const last = e.pts[e.pts.length - 1];
      const dot = el('circle', { cx: last[0] * w, cy: h - last[1] * h, r: 18, fill: C[e.col || 'red'], stroke: C.ink, 'stroke-width': 5 }, n);
      if (e.xl) e.xl.forEach(([fx, s]) => txt(n, s, { x: fx * w, y: h + 50, 'font-size': 30, 'font-family': F.mono, 'font-weight': 800, fill: ink, 'text-anchor': 'middle' }));
      if (e.label) txt(n, e.label, { x: 0, y: -26, 'font-size': 34, 'font-family': F.mono, 'font-weight': 800, fill: ink });
      return (t) => { if (e.out && t >= e.out) { show(n, false); return; } show(n, true); tf(n, e.x, e.y); op(n, seg(t, e.at - .1, e.at + .2));
        const p = E.io(seg(t, e.at, e.at + (e.dur || 1.4))); pth.setAttribute('stroke-dashoffset', (L * (1 - p)).toFixed(1)); op(dot, p > .98 ? 1 : 0); }; },
    stamp: (g, e) => { const st = stampEl(g, e.s, { size: e.size || 90, color: C[e.col || 'red'] }); return (t) => { if (e.out && t >= e.out) { show(st.g, false); return; } show(st.g, true); stampAnim(st, t, e.at, e.x, e.y, e.r ?? -7); }; },
    tag: (g, e) => { const n = tag(g, e.s, { size: e.size || 32, fill: C[e.fill || 'ink'], col: C[e.col || 'cream'] }); return (t) => place(n, t, e, e.x, e.y); },
    sticky: (g, e) => { const n = sticky(g, e.s, C[e.col || 'yellow'], e.size || 40); return (t) => place(n, t, Object.assign({ r: -3 }, e), e.x, e.y); },
    mark: (g, e) => { const n = mark(g, e.ok, e.s || 1); return (t) => place(n, t, e, e.x, e.y); },
    prop: (g, e) => { const n = el('g', {}, g); PROPS[e.name](n, e); return (t) => place(n, t, e, e.x, e.y, e.sc || 1); },
    bubble: (g, e) => { const n = bubbleEl(g, e.s, C[e.col || 'cream'], e.size || 40, e.right); return (t) => place(n, t, e, e.x, e.y); },
    win: (g, e) => { const n = appwin(g, e.title, e.body, e.w, e.h, C[e.col || 'blue']); return (t) => place(n, t, e, e.x, e.y); },
    popup: (g, e) => { const P = popup(g, e.title, e.body, e.a || 'REJECT', e.b || 'APPROVE', e.w || 640); const cur = el('path', { d: 'M0 0 L0 60 L16 46 L28 72 L40 66 L28 40 L48 40 Z', fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 4 }, g);
      return (t) => { if (!place(P.g, t, e, e.x, e.y)) { show(cur, false); return; } const c = e.click || 1e9; show(cur, t >= c - .6);
        tf(cur, lerp(e.x + 400, e.x + 150, E.out(seg(t, c - .6, c - .1))), lerp(e.y + 300, e.y + 85, E.out(seg(t, c - .6, c - .1))));
        P.bR.setAttribute('fill', t >= c ? C.green : C.blue); }; },
    term: (g, e) => { const n = el('g', {}, g); const w = e.w || 900, h = e.h || 460;
      el('rect', { x: -w / 2, y: -h / 2, width: w, height: h, rx: 20, fill: '#0B1220', stroke: C.ink, 'stroke-width': 8, filter: 'url(#boil)' }, n);
      el('rect', { x: -w / 2, y: -h / 2, width: w, height: 50, rx: 20, fill: '#1F2937' }, n);
      [C.red, C.yellow, C.green].forEach((c, k) => el('circle', { cx: -w / 2 + 34 + k * 30, cy: -h / 2 + 25, r: 9, fill: c }, n));
      if (e.title) txt(n, e.title, { x: 0, y: -h / 2 + 35, 'font-size': 24, 'font-family': F.mono, 'font-weight': 800, fill: '#94A3B8', 'text-anchor': 'middle' });
      const rows = e.lines.map((L, k) => ({ L, n: txt(n, '', { x: -w / 2 + 34, y: -h / 2 + 100 + k * (e.lh || 52), 'font-size': e.fs || 34, 'font-family': F.mono, 'font-weight': 800, fill: C[L[1]] || L[1] }) }));
      return (t) => { if (!place(n, t, Object.assign({ anim: 'fade' }, e), e.x, e.y)) return;
        rows.forEach(r => { const k = Math.floor(Math.max(0, t - r.L[2]) * (e.cps || 28)); r.n.textContent = t < r.L[2] ? '' : r.L[0].slice(0, k) + (k < r.L[0].length && Math.floor(t * 4) % 2 ? '▌' : ''); }); }; },
    pile: (g, e) => { const n = el('g', {}, g); const r = rng(e.seed || 7);
      const cards = Array.from({ length: e.n || 18 }, (_, k) => { const c = el('g', { filter: 'url(#boil)' }, n);
        el('rect', { x: -170, y: -42, width: 340, height: 84, rx: 12, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 5 }, c); el('rect', { x: -170, y: -42, width: 22, height: 84, rx: 6, fill: C[e.col || 'red'] }, c);
        txt(c, (e.label || 'PR #') + (1000 + Math.floor(r() * 8999)), { x: 10, y: 12, 'font-size': 30, 'font-family': F.mono, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' });
        return { c, x: (r() - .5) * (e.w || 900), y: (r() - .5) * (e.h || 360), rot: (r() - .5) * 40, at: e.at + k * ((e.dur || 3) / (e.n || 18)) }; });
      return (t) => { if (e.out && t >= e.out) { show(n, false); return; } show(n, true); tf(n, e.x, e.y); cards.forEach(c => { const p = seg(t, c.at, c.at + .35); show(c.c, t >= c.at); tf(c.c, c.x, lerp(-900, c.y, E.out(p)), 1, c.rot * p); }); }; },
    orbit: (g, e) => { const n = el('g', {}, g); const R = e.rad || 200; earth(n, R); const r = rng(5);
      const sats = Array.from({ length: e.n || 120 }, (_, k) => { const a = r() * Math.PI * 2, d = R + 30 + r() * (e.spread || 230); return { c: el('circle', { cx: Math.cos(a) * d, cy: Math.sin(a) * d * .8, r: 6, fill: C.yellow, stroke: C.ink, 'stroke-width': 2 }, n), at: e.at + k / (e.n || 120) * (e.dur || 3) }; });
      return (t) => { if (!place(n, t, Object.assign({ anim: 'fade' }, e), e.x, e.y)) return; sats.forEach(s => show(s.c, t >= s.at)); }; },
    arrow: (g, e) => { const n = el('g', {}, g); const L = Math.hypot(e.x2 - e.x1, e.y2 - e.y1), a = Math.atan2(e.y2 - e.y1, e.x2 - e.x1) * 180 / Math.PI;
      const ln = el('path', { d: `M${e.x1} ${e.y1} L${e.x2} ${e.y2}`, stroke: C[e.col || 'ink'], 'stroke-width': 14, 'stroke-linecap': 'round', 'stroke-dasharray': L }, n);
      const hd = el('path', { d: 'M0 0 L-44 -26 L-44 26 Z', fill: C[e.col || 'ink'] }, n);
      return (t) => { if (e.out && t >= e.out) { show(n, false); return; } show(n, t >= e.at); const p = E.out(seg(t, e.at, e.at + .5)); ln.setAttribute('stroke-dashoffset', L * (1 - p));
        tf(hd, lerp(e.x1, e.x2, p), lerp(e.y1, e.y2, p), p > .05 ? 1 : .001, a); }; },
    donut: (g, e) => { const n = el('g', {}, g); const R = e.rad || 170, Cc = 2 * Math.PI * R;
      el('circle', { r: R, fill: 'none', stroke: e.dark ? '#334155' : '#E7DED3', 'stroke-width': 60 }, n);
      const arc = el('circle', { r: R, fill: 'none', stroke: C[e.col || 'red'], 'stroke-width': 60, 'stroke-dasharray': Cc, transform: 'rotate(-90)' }, n);
      const v = txt(n, '', { x: 0, y: 30, 'font-size': 96, 'font-family': F.bagel, fill: C[e.dark ? 'cream' : 'ink'], 'text-anchor': 'middle' });
      if (e.label) txt(n, e.label, { x: 0, y: R + 90, 'font-size': 38, 'font-family': F.sans, 'font-weight': 900, fill: C[e.dark ? 'cream' : 'ink'], 'text-anchor': 'middle' });
      return (t) => { if (!place(n, t, Object.assign({ anim: 'fade' }, e), e.x, e.y)) return; const p = E.out(seg(t, e.at, e.at + 1)); arc.setAttribute('stroke-dashoffset', Cc * (1 - e.pct / 100 * p)); v.textContent = Math.round(e.pct * p) + '%'; }; },
    progress: (g, e) => { const n = el('g', {}, g); const w = e.w || 900;
      el('rect', { x: -w / 2, y: -45, width: w, height: 90, rx: 45, fill: '#E7DED3', stroke: C.ink, 'stroke-width': 7 }, n);
      const r = el('rect', { x: -w / 2 + 8, y: -37, width: 0, height: 74, rx: 37, fill: C[e.col || 'orange'] }, n);
      const v = txt(n, '', { x: 0, y: 18, 'font-size': 50, 'font-family': F.bagel, fill: C.ink, 'text-anchor': 'middle' });
      if (e.label) txt(n, e.label, { x: 0, y: -80, 'font-size': 44, 'font-family': F.sans, 'font-weight': 900, fill: C[e.dark ? 'cream' : 'ink'], 'text-anchor': 'middle' });
      return (t) => { if (!place(n, t, Object.assign({ anim: 'fade' }, e), e.x, e.y)) return; const p = Math.min(e.pct / 100, E.out(seg(t, e.at, e.at + (e.dur || 2))) * e.pct / 100) + .015 * Math.sin(t * 6) * (t > e.at + 2 ? 1 : 0);
        r.setAttribute('width', Math.max(0, (w - 16) * p).toFixed(1)); v.textContent = Math.round(p * 100) + '%'; }; },
    strings: (g, e) => { const n = el('g', {}, g); const ls = e.to.map(([x, y]) => el('path', { d: `M${e.x} ${e.y} Q${(e.x + x) / 2} ${Math.min(e.y, y) - 120} ${x} ${y}`, fill: 'none', stroke: C[e.col || 'ink'], 'stroke-width': 5, 'stroke-dasharray': 1400, 'stroke-dashoffset': 1400 }, n));
      return (t) => { show(n, t >= e.at && !(e.out && t >= e.out)); ls.forEach((l, k) => l.setAttribute('stroke-dashoffset', 1400 * (1 - E.out(seg(t, e.at + k * .12, e.at + k * .12 + .6))))); }; },
    buttons: (g, e) => { const n = el('g', { filter: 'url(#boil)' }, g);
      const like = el('g', {}, n); el('rect', { x: -330, y: -60, width: 280, height: 120, rx: 60, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, like); txt(like, 'LIKE', { x: -190, y: 18, 'font-size': 50, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
      const sub = el('g', {}, n); const sR = el('rect', { x: 0, y: -60, width: 400, height: 120, rx: 60, fill: C.red, stroke: C.ink, 'stroke-width': 7 }, sub); const sT = txt(sub, 'SUBSCRIBE', { x: 200, y: 18, 'font-size': 52, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
      const bell = el('g', {}, n); el('path', { d: 'M-34 30 L34 30 L26 14 L26 -14 C26 -34 12 -46 0 -46 C-12 -46 -26 -34 -26 -14 L-26 14 Z', fill: C.yellow, stroke: C.ink, 'stroke-width': 6 }, bell); el('circle', { cx: 0, cy: 40, r: 10, fill: C.ink }, bell);
      const cur = el('path', { d: 'M0 0 L0 60 L16 46 L28 72 L40 66 L28 40 L48 40 Z', fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 4 }, n);
      return (t) => { if (!place(n, t, e, e.x, e.y)) return; tf(like, 0, 0, t >= e.likeAt ? 1 + .12 * Math.exp(-(t - e.likeAt) * 6) : 1);
        const c = e.subAt; const subbed = t >= c; sR.setAttribute('fill', subbed ? '#64748B' : C.red); sT.textContent = subbed ? 'SUBSCRIBED' : 'SUBSCRIBE';
        tf(cur, lerp(-200, subbed ? 220 : -170, E.out(seg(t, e.likeAt - .5, e.likeAt))) + (t > e.likeAt ? lerp(0, 390, E.out(seg(t, c - .5, c))) : 0), 40);
        tf(bell, 470, 22, 1, t > c + .3 ? Math.sin((t - c) * 30) * 18 * Math.exp(-(t - c - .3) * 3) : 0); }; },
  };
  // ---------- scene cards (chapter) + build every scene ----------
  SC.forEach(s => scene(s.t0, s.t1, (g) => {
    if (s.card) { bg(g, C.ink); halftone(g, { color: '#3A2E26', step: 26, angle: 20, f: radial(960, 540, 900, .9), maxK: .62 });
      const num = chars(g, s.card[0], { x: 960, y: 420, size: 150, family: F.bagel, weight: 400, fill: C.orange, anchor: 'middle', shadow: { fill: '#000', dx: 6, dy: 6 } });
      const h = chars(g, s.card[1], { x: 960, y: 600, size: Math.min(110, 1700 / measure(s.card[1], 100, F.slab, 400) * 100), family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.orange, dx: 7, dy: 7 } });
      const bar = el('rect', { x: 560, y: 660, width: 0, height: 14, rx: 7, fill: C.orange }, g);
      return (t) => { charsPop(num, t, s.t0 + .02, .05, .3, 40); charsPop(h, t, s.t0 + .15, .02, .35, 60); bar.setAttribute('width', (800 * E.out(seg(t, s.t0 + .2, s.t0 + .8))).toFixed(0)); }; }
    BG(g, s.bg || 'cream', s.cx || 1000, s.cy || 560);
    const ups = s.els.map(e => B[e.k](g, Object.assign({ dark: s.bg === 'dark' }, e)));
    return (t) => ups.forEach(u => u(t));
  }));
