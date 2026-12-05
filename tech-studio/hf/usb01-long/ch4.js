  // ================= CHAPTER 4: "doesn't my phone ask Allow?" =================
  scene(K.c4card, K.c4a, (g) => { const u = chapterCard(g, 4, '"என் போன்ல Allow கேட்காதா?"', C.blue);
    const q = chars(g, '?', { x: 1560, y: 900, size: 200, family: F.bagel, weight: 400, fill: C.yellow, anchor: 'middle' });
    return (t) => { u(t, K.c4card); charsPop(q, t, T(18, 5) - .1, .05); }; });
  // c4a: the pop-up: Trust this computer / Allow data transfer -> Deny
  scene(K.c4a, K.c4b, (g) => {
    BG(g, 'blue', 1150, 560);
    const ph = phone(g, 1.7, '#1E293B');
    const pp = popup(g, 'Allow access to phone data?', 'Trust this computer?', 'DENY', 'ALLOW', 600);
    const logos = [['Android', C.green, T(18, 11)], ['iPhone', C.ink, T(18, 13)]].map(([s, c, t0]) => ({ c: sticky(g, s, c === C.ink ? '#E2E8F0' : '#BBF7D0', 44), t0 }));
    const fin = txt(g, '', { x: 0, y: 0 });
    const hand = el('circle', { r: 26, fill: C.orange, stroke: C.ink, 'stroke-width': 5, opacity: .9 }, g);
    return (t) => {
      tf(ph.g, 1180, drop(t, K.c4a, 580), 1);
      tf(pp.g, 1180, 560, pop(t, T(18, 18) - .2, .35) || .001, 0);
      logos.forEach(({ c, t0 }, k) => tf(c, 380, drop(t, t0 - .2, 420 + k * 160, .3), 1, (k ? 3 : -3)));
      const tap = t > T(18, 28) - .1; tf(hand, lerp(1600, 1093, E.out(seg(t, T(18, 27), T(18, 28)))), lerp(900, 652, E.out(seg(t, T(18, 27), T(18, 28)))), tap && t < T(18, 28) + .15 ? .8 : 1); op(hand, t > T(18, 27) - .05 ? 1 : 0);
      pp.A.setAttribute('opacity', tap ? .6 : 1);
    };
  });
  // c4b: fair question... but there are 3 reasons people still get caught
  scene(K.c4b, K.c4c, (g) => {
    BG(g, 'cream', 960, 560);
    const big = chars(g, '3', { x: 700, y: 720, size: 480, family: F.bagel, weight: 400, fill: C.red, anchor: 'middle', shadow: { fill: C.ink, dx: 12, dy: 12 } });
    const r = chars(g, 'REASONS', { x: 1250, y: 560, size: 150, family: F.slab, weight: 400, fill: C.ink, anchor: 'middle', shadow: { fill: C.orange, dx: 8, dy: 8 } });
    const t2 = chars(g, 'மக்கள் ஏமாறுறாங்க', { x: 1250, y: 700, size: 70, family: F.slab, weight: 400, fill: C.red, anchor: 'middle' });
    return (t) => { charsPop(t2, t, T(18, 36) - .1, .03); charsPop(big, t, T(18, 40) - .1, .05, .4, 140); charsPop(r, t, T(18, 41) - .1, .03); };
  });
  // c4c: reason 1 - rush: final call, tap ALLOW without reading
  scene(K.c4c, K.c4d, (g) => {
    BG(g, 'cream', 1150, 560);
    const n = tag(g, 'REASON 1 · அவசரம்', { size: 44, fill: C.red });
    const brd = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -330, y: -170, width: 660, height: 340, rx: 18, fill: '#111827', stroke: C.ink, 'stroke-width': 8 }, brd);
    txt(brd, 'DEPARTURES', { x: 0, y: -100, 'font-size': 44, 'font-family': F.mono, 'font-weight': 800, fill: C.yellow, 'text-anchor': 'middle' });
    const rows = [['6E 512 CHENNAI', 'BOARDING'], ['AI 671 MUMBAI', 'FINAL CALL']].map(([a, b], k) => { txt(brd, a, { x: -290, y: -20 + k * 90, 'font-size': 34, 'font-family': F.mono, 'font-weight': 800, fill: C.cream }); return txt(brd, b, { x: 290, y: -20 + k * 90, 'font-size': 34, 'font-family': F.mono, 'font-weight': 800, fill: k ? C.red : C.green, 'text-anchor': 'end' }); });
    const ph = phone(g, 1.1, '#1E293B'); const pp = popup(g, 'Allow?', '', 'DENY', 'ALLOW', 300);
    const st = stampEl(g, 'NOT READ', { size: 80, color: C.red });
    const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      tf(n, 960, drop(t, K.c4c, 150, .3));
      tf(brd, 700, drop(t, T(19, 4) - .3, 480), .9, -2); op(rows[1], Math.floor(t * 3) % 2 ? .3 : 1);
      tf(ph.g, 1500, drop(t, T(19, 10) - .3, 600), 1); tf(pp.g, 1500, 580, pop(t, T(19, 12) - .2, .3) || .001, 0, 1); pp.g.setAttribute('transform', pp.g.getAttribute('transform') + ' scale(.62)');
      if (t > T(19, 19)) pp.bR.setAttribute('fill', C.green); else pp.bR.setAttribute('fill', C.blue);
      stampAnim(st, t, T(19, 15), 1500, 860, -8);
    };
  });
  // c4d: reason 2 - old software, cracked shield
  scene(K.c4d, K.c4e, (g) => {
    BG(g, 'cream', 960, 560);
    const n = tag(g, 'REASON 2 · பழைய சாப்ட்வேர்', { size: 44, fill: C.red });
    const up = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -330, y: -120, width: 660, height: 240, rx: 22, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, up);
    txt(up, 'Software update available', { x: 0, y: -30, 'font-size': 38, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    txt(up, '(2 years ago)', { x: 0, y: 40, 'font-size': 38, 'font-family': F.mono, 'font-weight': 800, fill: C.red, 'text-anchor': 'middle' });
    const sh = el('g', { filter: 'url(#boil)' }, g); el('path', { d: 'M0 -200 L170 -130 C170 40 120 150 0 220 C-120 150 -170 40 -170 -130 Z', fill: C.blue, stroke: C.ink, 'stroke-width': 10 }, sh);
    const crack = el('path', { d: 'M-10 -200 L30 -100 L-30 -20 L40 60 L-10 140 L20 220', fill: 'none', stroke: C.ink, 'stroke-width': 12, 'stroke-dasharray': 600, 'stroke-dashoffset': 600, 'stroke-linejoin': 'round' }, sh);
    const b = bugP(g, 1);
    return (t) => {
      tf(n, 960, drop(t, K.c4d, 150, .3));
      tf(up, 560, drop(t, T(20, 8) - .3, 560), 1, -2); tf(sh, 1350, drop(t, K.c4d + .2, 580));
      crack.setAttribute('stroke-dashoffset', (600 * (1 - E.out(seg(t, T(20, 14) - .1, T(20, 15) + .3)))).toFixed(0));
      const u = seg(t, T(20, 17), T(20, 22)); tf(b, lerp(1700, 1350, u), lerp(900, 580, u), .9, -40); op(b, u > 0 ? 1 - Math.max(0, u - .8) * 4 : 0);
    };
  });
  // c4e: reason 3 - keyboard emulation: the port pretends to be a keyboard
  scene(K.c4e, K.c4f, (g) => {
    BG(g, 'dark', 960, 560);
    const n = tag(g, 'REASON 3 · KEYBOARD EMULATION', { size: 44, fill: C.red });
    const port = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -160, y: -100, width: 320, height: 200, rx: 24, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 8 }, port); el('rect', { x: -90, y: -30, width: 180, height: 60, rx: 8, fill: C.ink }, port);
    const kb = keyboardP(g);
    const b1 = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -380, y: -70, width: 760, height: 140, rx: 40, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, b1);
    txt(b1, '"நான் சார்ஜர் இல்ல, KEYBOARD!"', { x: 0, y: 18, 'font-size': 48, 'font-family': F.slab, fill: C.ink, 'text-anchor': 'middle' });
    return (t) => {
      tf(n, 960, drop(t, K.c4e, 150, .3));
      const m = E.io(seg(t, T(21, 11) - .2, T(21, 13) + .3)); tf(port, 960, 640, 1 - m * .99 || .01); op(port, 1 - m); tf(kb.g, 960, 640, m || .001); op(kb.g, m);
      kb.keys.forEach((k, i) => k.setAttribute('fill', m > .9 && (Math.floor(t * 12) + i * 7) % 11 === 0 ? C.red : '#CBD5E1'));
      tf(b1, 960, drop(t, T(21, 14) - .3, 380, .3));
    };
  });
  // c4f: many un-updated phones ask no permission for a keyboard
  scene(K.c4f, K.c4g, (g) => {
    BG(g, 'cream', 960, 560);
    const h = head(g, 'அப்டேட் ஆகாத போன்கள்', { x: 960, y: 210, anchor: 'middle', max: 110 });
    const P = [0, 1, 2].map(() => phone(g, .8, '#1E293B'));
    const mk = P.map(() => mark(g, false, 1));
    const st = stampEl(g, 'NO PERMISSION ASKED', { size: 64, color: C.red });
    const note = sticky(g, 'iOS 18.4+ / Android 15+: PIN கேட்கும்', '#BBF7D0', 30);
    return (t) => {
      charsPop(h, t, K.c4f + .05, .03);
      P.forEach((p, k) => tf(p.g, 560 + k * 400, drop(t, K.c4f + .1 + k * .1, 560), 1, (k - 1) * 4));
      mk.forEach((m, k) => tf(m, 640 + k * 400, 440, pop(t, T(21, 30) - .1 + k * .12, .25) || .001));
      stampAnim(st, t, T(21, 31) + .05, 960, 860, -5);
      tf(note, 960, drop(t, T(21, 31) + .4, 990, .3));
    };
  });
  // c4g: the browser opens by itself, a link is typed, an app downloads
  scene(K.c4g, K.c5card, (g) => {
    BG(g, 'dark', 960, 560);
    const ph = phone(g, 2, '#FFFFFF');
    const sc = el('g', {}, g); el('rect', { x: -150, y: -300, width: 300, height: 60, rx: 14, fill: '#E2E8F0', stroke: C.ink, 'stroke-width': 4 }, sc);
    const url = txt(sc, '', { x: -135, y: -260, 'font-size': 24, 'font-family': F.mono, 'font-weight': 800, fill: C.ink });
    const dl = el('g', {}, sc); el('rect', { x: -130, y: 60, width: 260, height: 40, rx: 10, fill: '#E2E8F0', stroke: C.ink, 'stroke-width': 4 }, dl); const dlb = el('rect', { x: -130, y: 60, width: 0, height: 40, rx: 10, fill: C.red }, dl);
    txt(dl, 'DOWNLOADING APP...', { x: 0, y: 140, 'font-size': 26, 'font-family': F.mono, 'font-weight': 800, fill: C.red, 'text-anchor': 'middle' });
    const cur = el('rect', { x: 0, y: 0, width: 4, height: 34, fill: C.ink }, sc);
    const t1 = tag(g, 'தானாவே · AUTOMATIC', { size: 40, fill: C.red });
    const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    const U = 'http://hack.example/app';
    return (t) => {
      tf(ph.g, 960, drop(t, K.c4g, 560), 1); tf(sc, 960, 560);
      const n = clamp(Math.floor((t - T(21, 40)) * 12), 0, U.length); url.textContent = U.slice(0, n); tf(cur, -133 + n * 14.4, -285); op(cur, Math.floor(t * 3) % 2 && n < U.length ? 1 : 0);
      op(dl, t > T(21, 45) - .1 ? 1 : 0); dlb.setAttribute('width', (260 * clamp((t - T(21, 45)) / 2)).toFixed(0));
      tf(t1, 1500, drop(t, T(21, 33) - .1, 400, .3), 1, 3);
    };
  });
