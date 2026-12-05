  // ================= CHAPTER 3: the cable itself is the hacker =================
  scene(K.c3card, K.c3b, (g) => {
    const u = chapterCard(g, 3, 'Port மட்டும் இல்ல, Cable-ஏ ஒரு Hacker!', C.orange);
    const P = [['CAFÉ', T(15, 0)], ['HOTEL ROOM', T(15, 1)], ['AIRPORT', T(15, 4)]].map(([s, t0]) => ({ c: sticky(g, s, C.yellow, 40), t0 }));
    return (t) => { u(t, K.c3card); P.forEach(({ c, t0 }, k) => tf(c, 560 + k * 400, drop(t, t0 - .1, 820, .3), 1, (k - 1) * 4)); };
  });
  // c3b: a "new original" cable plugged in at the café; Max is pleased
  scene(K.c3b, K.c3c, (g) => {
    BG(g, 'cream', 1150, 600);
    const h = head(g, 'புது ஒரிஜினல் கேபிள்?', { x: 1150, y: 210, anchor: 'middle', max: 100 });
    const sock = socket(g); const cab = whiteCable(g); const cp = cup(g);
    const st = sticky(g, 'சூப்பர்! FREE CABLE', C.green, 40);
    return (t) => {
      charsPop(h, t, K.c3b + .05, .03);
      tf(sock, 1640, drop(t, K.c3b, 520), .8); tf(cab, 1180, drop(t, K.c3b + .15, 640), 1, 4); tf(cp, 760, 780);
      tf(st, 1150, drop(t, T(15, 16) - .1, 880, .3), 1, -3);
    };
  });
  // c3c: please don't
  scene(K.c3c, K.c3d, (g) => {
    bg(g, C.red); halftone(g, { color: '#B91C1C', step: 26, angle: 20, f: radial(960, 540, 900, .9), maxK: .7 });
    const hand = el('g', { filter: 'url(#boil)' }, g); el('path', { d: 'M-110 160 L-110 -40 C-110 -60 -80 -60 -80 -40 L-80 -150 C-80 -175 -45 -175 -45 -150 L-45 -175 C-45 -200 -10 -200 -10 -175 L-10 -160 C-10 -185 25 -185 25 -160 L25 -130 C25 -155 60 -155 60 -130 L60 60 C60 130 20 170 -30 170 Z', fill: C.cream, stroke: C.ink, 'stroke-width': 9, 'stroke-linejoin': 'round' }, hand);
    const t1 = chars(g, 'STOP!', { x: 1250, y: 560, size: 230, family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.ink, dx: 10, dy: 10 } });
    const t2 = chars(g, 'அந்த தப்பை பண்ணாதீங்க', { x: 1250, y: 720, size: 72, family: F.slab, weight: 400, fill: C.yellow, anchor: 'middle' });
    return (t) => { tf(hand, 520, 560, pop(t, K.c3c + .05, .3) || .001, Math.sin(t * 10) * 3); charsPop(t1, t, K.c3c + .1, .05, .3, 80); charsPop(t2, t, T(15, 28) - .1, .03); };
  });
  // c3d: O.MG cable looks 100% like an original
  scene(K.c3d, K.c3e, (g) => {
    BG(g, 'cream', 960, 560);
    const h = head(g, 'O.MG CABLE', { x: 960, y: 210, anchor: 'middle', max: 130, sh: C.red });
    const A = whiteCable(g), Bc = whiteCable(g);
    const la = tag(g, 'ORIGINAL', { size: 40, fill: C.green }), lb = tag(g, 'HACKING CABLE', { size: 40, fill: C.red });
    const eq = chars(g, '100% SAME LOOK', { x: 960, y: 900, size: 76, family: F.slab, weight: 400, fill: C.ink, anchor: 'middle', shadow: { fill: C.orange, dx: 5, dy: 5 } });
    const note = txt(g, 'O.MG = real security-testing tool (Hak5)', { x: 1860, y: 160, 'font-size': 24, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      charsPop(h, t, T(16, 2) - .2, .04);
      tf(A, 560, drop(t, K.c3d + .2, 480), .85); tf(Bc, 1420, drop(t, T(16, 6) - .1, 480), .85);
      tf(lb, 1420, drop(t, T(16, 7) - .1, 650, .3)); tf(la, 560, drop(t, T(16, 15) - .2, 650, .3));
      charsPop(eq, t, T(16, 13) - .1, .03);
    };
  });
  // c3e: X-ray of the connector tip: tiny Wi-Fi chip
  scene(K.c3e, K.c3f, (g) => {
    BG(g, 'dark', 1150, 560);
    const h = head(g, 'பிளாஸ்டிக் தலைக்குள்ள...', { x: 90, y: 200, max: 100, fill: C.cream, sh: C.red });
    const tip = el('g', { filter: 'url(#boil)' }, g); const shell = el('rect', { x: -330, y: -170, width: 660, height: 340, rx: 50, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 10 }, tip);
    el('rect', { x: 330, y: -80, width: 200, height: 160, rx: 14, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 8 }, tip); el('rect', { x: -620, y: -50, width: 300, height: 100, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 8 }, tip);
    const inner = el('g', {}, tip); el('rect', { x: -260, y: -110, width: 520, height: 220, rx: 14, fill: '#065F46' }, inner); el('rect', { x: -60, y: -60, width: 120, height: 120, rx: 10, fill: '#111827', stroke: C.red, 'stroke-width': 5 }, inner);
    const wf = wifi(g, C.red);
    const lab = tag(g, 'HIDDEN WI-FI CHIP', { size: 38, fill: C.red });
    return (t) => {
      charsPop(h, t, K.c3e + .05, .03);
      const z = E.io(seg(t, K.c3e, K.c3e + 1.2)); tf(tip, 1150, 600, lerp(.5, 1.05, z));
      const x = seg(t, T(16, 26) - .1, T(16, 27) + .3); shell.setAttribute('fill', `rgba(255,255,255,${(1 - x * .85).toFixed(2)})`); op(inner, x);
      tf(wf.g, 1150, 480, 1.3); op(wf.g, t > T(16, 33) - .2 ? 1 : 0); wf.arcs.forEach((a, k) => op(a, (Math.floor(t * 4) % 3) >= k ? 1 : .2));
      tf(lab, 1150, drop(t, T(16, 34), 880, .3));
    };
  });
  // c3f: the cable becomes a Wi-Fi hotspot
  scene(K.c3f, K.c3g, (g) => {
    BG(g, 'dark', 960, 560);
    const h = head(g, 'Wi-Fi HOTSPOT', { x: 960, y: 200, anchor: 'middle', max: 120, fill: C.cream, sh: C.red });
    const ph = phone(g, 1.1, '#0B1220'); const cab = whiteCable(g);
    const rings = [0, 1, 2, 3].map(k => el('circle', { r: 10, fill: 'none', stroke: C.red, 'stroke-width': 8 }, g));
    return (t) => {
      charsPop(h, t, T(17, 11) - .2, .04);
      tf(ph.g, 1350, drop(t, K.c3f, 580), 1); tf(cab, 820, 640, .9);
      rings.forEach((r, k) => { const u = ((t - T(17, 11)) * .6 + k / 4) % 1; r.setAttribute('r', (40 + u * 500).toFixed(0)); tf(r, 1150, 640); op(r, t > T(17, 11) - .1 ? (1 - u) : 0); });
    };
  });
  // c3g: a hacker 100 ft away controls the phone
  scene(K.c3g, K.c3h, (g) => {
    BG(g, 'dark', 960, 560);
    const ph = phone(g, .95, '#0B1220'); const lp = laptop(g); const hk = hacker(g);
    const ruler = el('g', {}, g); el('line', { x1: 0, y1: 0, x2: 900, y2: 0, stroke: C.yellow, 'stroke-width': 8, 'stroke-dasharray': '30 16' }, ruler);
    const ft = txt(g, '100 அடி', { x: 0, y: 0, 'font-size': 80, 'font-family': F.bagel, fill: C.yellow, 'text-anchor': 'middle' });
    const waves = [0, 1, 2].map(() => el('path', { d: 'M0 0 C120 -80 240 -80 360 0', fill: 'none', stroke: C.red, 'stroke-width': 9, 'stroke-linecap': 'round' }, g));
    const ctl = tag(g, 'WIRELESS CONTROL', { size: 38, fill: C.red });
    return (t) => {
      tf(ph.g, 360, drop(t, K.c3g, 600), 1); tf(lp.g, 1470, drop(t, T(17, 23) - .3, 660), .85); tf(hk, 1700, drop(t, T(17, 23) - .2, 500), .65);
      tf(ruler, 510, 900); ruler.firstChild.setAttribute('x2', (900 * E.out(seg(t, T(17, 18) - .2, T(17, 19) + .2))).toFixed(0)); tf(ft, 960, 870, pop(t, T(17, 18), .3) || .001);
      waves.forEach((w, k) => { tf(w, 560 + k * 260, 500 + Math.sin(t * 6 + k) * 10); op(w, t > T(17, 27) - .2 ? (Math.floor(t * 6 + k) % 3 ? 1 : .3) : 0); });
      tf(ctl, 960, drop(t, T(17, 30) - .2, 380, .3));
    };
  });
  // c3h: sees what you type, takes your files
  scene(K.c3h, K.c4card, (g) => {
    BG(g, 'dark', 960, 560);
    const ph = phone(g, 1.2, '#FFFFFF'); const scr = el('g', {}, g);
    const typed = txt(scr, '', { x: 0, y: 0, 'font-size': 30, 'font-family': F.mono, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' });
    const mon = el('g', {}, g); el('rect', { x: -330, y: -210, width: 660, height: 420, rx: 20, fill: C.slate, stroke: C.red, 'stroke-width': 8 }, mon);
    txt(mon, 'LIVE: TARGET PHONE', { x: 0, y: -150, 'font-size': 32, 'font-family': F.mono, 'font-weight': 800, fill: C.red, 'text-anchor': 'middle' });
    const mt = txt(mon, '', { x: 0, y: -60, 'font-size': 44, 'font-family': F.mono, 'font-weight': 800, fill: C.cream, 'text-anchor': 'middle' });
    const files = [0, 1, 2, 3, 4].map(k => { const f = el('g', {}, g); el('path', { d: 'M-34 -44 L14 -44 L34 -24 L34 44 L-34 44 Z', fill: C.cream, stroke: C.ink, 'stroke-width': 5 }, f); return f; });
    const S = 'hello, my password is...';
    return (t) => {
      tf(ph.g, 420, drop(t, K.c3h, 580), 1); tf(scr, 420, 560);
      const n = clamp(Math.floor((t - T(17, 33)) * 9), 0, S.length); typed.textContent = S.slice(0, Math.min(n, 12)); mt.textContent = S.slice(0, n).slice(-18);
      tf(mon, slideX(t, K.c3h + .1, 1330), 560);
      files.forEach((f, k) => { const u = seg(t, T(17, 42) + k * .25, T(17, 42) + k * .25 + .9); op(f, u > 0 && u < 1 ? 1 : 0); tf(f, lerp(420, 1330, E.io(u)), 560 - Math.sin(u * Math.PI) * 200, .9); });
    };
  });
