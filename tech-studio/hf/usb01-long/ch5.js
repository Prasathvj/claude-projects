  // ================= CHAPTER 5: three simple ways (green) =================
  scene(K.c5card, K.c5a, (g) => {
    const u = chapterCard(g, 5, 'பாதுகாப்பா இருக்க 3 வழிகள்', '#6EE7B7', '#064E3B');
    const S3 = [1, 2, 3].map(n => shield(g, n));
    return (t) => { u(t, K.c5card); S3.forEach((s, k) => tf(s, 760 + k * 200, drop(t, T(22, 15) + k * .15, 860, .35), .6, (k - 1) * 5)); };
  });
  // c5a: way 1 - own adapter in a 3-pin wall socket, not a public USB port
  scene(K.c5a, K.c5b, (g) => {
    BG(g, 'green', 960, 560);
    const n = tag(g, 'வழி 1 · OWN CHARGER + WALL SOCKET', { size: 40, fill: C.green });
    const usb = kiosk(g); const xm = mark(g, false, 1.4);
    const sock = socket(g); const ad = adapter(g); const ok = mark(g, true, 1.4);
    const note = sticky(g, 'கரண்ட் மட்டும் · டேட்டா இல்ல', '#BBF7D0', 40);
    return (t) => {
      tf(n, 960, drop(t, K.c5a, 150, .3));
      tf(usb.g, 520, drop(t, T(23, 4) - .3, 600), .75); tf(xm, 620, 560, pop(t, T(23, 7) - .1, .3) || .001);
      tf(sock, 1400, drop(t, T(23, 16) - .3, 560), 1.1); tf(ad, 1400, lerp(260, 540, E.out(seg(t, T(23, 19) - .2, T(23, 20) + .2))), 1); op(ad, t > T(23, 18) ? 1 : 0);
      tf(ok, 1560, 400, pop(t, T(23, 21), .3) || .001); tf(note, 1400, drop(t, T(23, 27) - .2, 880, .3));
    };
  });
  // c5b: or keep a power bank
  scene(K.c5b, K.c5c, (g) => {
    BG(g, 'green', 960, 560);
    const pb = powerbank(g); const ph = phone(g, .9, C.green); const ok = mark(g, true, 1.3);
    const t1 = chars(g, 'POWER BANK', { x: 1350, y: 560, size: 120, family: F.slab, weight: 400, fill: C.ink, anchor: 'middle', shadow: { fill: C.green, dx: 7, dy: 7 } });
    return (t) => { tf(pb, 560, drop(t, K.c5b, 560), 1, -3); tf(ph.g, 760, drop(t, K.c5b + .15, 600), 1, 5); charsPop(t1, t, T(23, 36) - .1, .03); tf(ok, 1350, 760, pop(t, T(23, 38), .3) || .001); };
  });
  // c5c: way 2 - USB data blocker, from about ₹200
  scene(K.c5c, K.c5d, (g) => {
    BG(g, 'green', 960, 560);
    const n = tag(g, 'வழி 2 · USB DATA BLOCKER', { size: 44, fill: C.green });
    const blk = el('g', { filter: 'url(#boil)' }, g); el('rect', { x: -160, y: -90, width: 320, height: 180, rx: 26, fill: C.green, stroke: C.ink, 'stroke-width': 9 }, blk);
    el('rect', { x: 160, y: -50, width: 90, height: 100, rx: 10, fill: '#CBD5E1', stroke: C.ink, 'stroke-width': 7 }, blk); txt(blk, 'DATA', { x: 0, y: -10, 'font-size': 40, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' }); txt(blk, 'BLOCKER', { x: 0, y: 40, 'font-size': 40, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    const cab = whiteCable(g); const tagp = sticky(g, '≈ ₹200 முதல்', C.yellow, 48);
    const ap = txt(g, 'approx. online price, Dec 2026', { x: 1420, y: 870, 'font-size': 24, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'middle' });
    return (t) => {
      tf(n, 960, drop(t, K.c5c, 150, .3));
      tf(cab, 700, 600, 1); const snap = E.back(seg(t, T(24, 14) - .3, T(24, 16))); tf(blk, lerp(1700, 1170, snap), 600, 1); op(blk, t > T(24, 13) ? 1 : 0);
      tf(tagp, 1420, drop(t, T(24, 9) - .2, 800, .3), 1, -4); op(ap, t > T(24, 9) + .2 ? 1 : 0);
    };
  });
  // c5d: inside the blocker: data wires cut, power passes
  scene(K.c5d, K.c5e, (g) => {
    BG(g, 'green', 960, 560);
    const h = head(g, 'டேட்டா BLOCK · பவர் OK', { x: 960, y: 210, anchor: 'middle', max: 110, sh: C.green });
    const w4 = wires4(g, 1100); const wall = el('rect', { x: -40, y: -170, width: 80, height: 340, rx: 14, fill: C.green, stroke: C.ink, 'stroke-width': 7 }, g);
    const xs = [0, 1].map(() => mark(g, false, .7)); const bolts = [0, 1, 2, 3].map(() => txt(g, '⚡', { x: 0, y: 0, 'font-size': 56, 'font-family': F.sans, fill: C.yellow, stroke: C.ink, 'stroke-width': 4, 'paint-order': 'stroke', 'text-anchor': 'middle' }));
    return (t) => {
      charsPop(h, t, K.c5d + .05, .03); tf(w4.g, 410, 600); tf(wall, 960, 600);
      const cut = seg(t, T(24, 26) - .2, T(24, 28)); w4.W4.forEach((w, i) => { if (i >= 2) w.setAttribute('d', `M0 ${i === 2 ? 32 : 96} L${(1100 - 560 * cut).toFixed(0)} ${i === 2 ? 32 : 96}`); });
      xs.forEach((m, k) => tf(m, 1020, 632 + k * 64, pop(t, T(24, 28) + k * .1, .25) || .001));
      bolts.forEach((b, k) => { const u = ((t - K.c5d) * .5 + k / 4) % 1; tf(b, 410 + u * 1100, (k % 2 ? 504 : 568) + 20); op(b, t > T(24, 30) - .2 ? 1 : 0); });
    };
  });
  // c5e: way 3 - lock the phone, choose "Charging only"
  scene(K.c5e, K.c5f, (g) => {
    BG(g, 'green', 960, 560);
    const n = tag(g, 'வழி 3 · LOCK + CHARGING ONLY', { size: 44, fill: C.green });
    const ph = phone(g, 1.7, '#1E293B');
    const lock = el('g', { filter: 'url(#boil)' }, g); el('path', { d: 'M-40 -10 L-40 -50 C-40 -95 40 -95 40 -50 L40 -10', fill: 'none', stroke: C.cream, 'stroke-width': 16 }, lock); el('rect', { x: -60, y: -14, width: 120, height: 100, rx: 14, fill: C.cream }, lock);
    const opt = el('g', {}, g); el('rect', { x: -260, y: -170, width: 520, height: 340, rx: 24, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 7 }, opt);
    txt(opt, 'Use USB for', { x: -220, y: -105, 'font-size': 36, 'font-family': F.sans, 'font-weight': 900, fill: C.ink });
    const rows = ['Charging only', 'File transfer', 'Photo transfer'].map((s, k) => { const r = el('g', {}, opt); const dot = el('circle', { cx: -200, cy: -30 + k * 80, r: 18, fill: 'none', stroke: C.ink, 'stroke-width': 5 }, r); txt(r, s, { x: -160, y: -18 + k * 80, 'font-size': 34, 'font-family': F.sans, 'font-weight': 900, fill: C.ink }); return dot; });
    return (t) => {
      tf(n, 960, drop(t, K.c5e, 150, .3));
      tf(ph.g, 560, drop(t, K.c5e, 600), 1); tf(lock, 560, 600, pop(t, T(25, 16) - .1, .3) || .001);
      tf(opt, slideX(t, T(25, 19) - .2, 1350), 600); rows[0].setAttribute('fill', t > T(25, 24) ? C.green : 'none');
    };
  });
  // c5f: Settings: USB Debugging OFF
  scene(K.c5f, K.o1, (g) => {
    BG(g, 'green', 960, 560);
    const h = head(g, 'USB DEBUGGING → OFF', { x: 960, y: 210, anchor: 'middle', max: 110, sh: C.green });
    const set = el('g', {}, g); el('rect', { x: -420, y: -250, width: 840, height: 500, rx: 26, fill: '#FFFFFF', stroke: C.ink, 'stroke-width': 8 }, set);
    txt(set, 'Settings › Developer options', { x: -380, y: -180, 'font-size': 34, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B' });
    ['Stay awake', 'USB debugging', 'Wireless debugging'].forEach((s, k) => { txt(set, s, { x: -380, y: -70 + k * 120, 'font-size': 44, 'font-family': F.sans, 'font-weight': 900, fill: k === 1 ? C.ink : '#94A3B8' }); el('line', { x1: -380, x2: 380, y1: -20 + k * 120, y2: -20 + k * 120, stroke: '#E2E8F0', 'stroke-width': 4 }, set); });
    const tg = toggleP(set); tf(tg.g, 300, 35);
    const ok = mark(g, true, 1.3); const ill = txt(g, 'ILLUSTRATION', { x: 1860, y: 1050, 'font-size': 22, 'font-family': F.mono, 'font-weight': 800, fill: '#64748B', 'text-anchor': 'end' });
    return (t) => {
      charsPop(h, t, T(25, 31) - .2, .03); tf(set, 960, drop(t, K.c5f, 600), 1);
      const off = E.back(seg(t, T(25, 33) - .1, T(25, 33) + .25)); tg.knob.setAttribute('cx', lerp(32, -32, off).toFixed(1)); tg.bgR.setAttribute('fill', off > .5 ? '#CBD5E1' : C.green);
      tf(ok, 1460, 360, pop(t, T(25, 35), .3) || .001);
    };
  });
  // ================= OUTRO =================
  // o1: recap + like + subscribe
  scene(K.o1, K.o2, (g) => {
    BG(g, 'cream', 1150, 560);
    const list = ['3-Pin Socket / Power Bank', 'USB Data Blocker', 'Lock + Charging Only'].map((s, k) => { const r = el('g', {}, g); const m = mark(r, true, .7); tf(m, 0, 0); txt(r, s, { x: 60, y: 16, 'font-size': 48, 'font-family': F.sans, 'font-weight': 900, fill: C.ink }); return r; });
    const lk = el('g', {}, g); el('rect', { x: -190, y: -62, width: 380, height: 124, rx: 62, fill: C.cream, stroke: C.ink, 'stroke-width': 7 }, lk); txt(lk, 'LIKE · லைக்', { x: 0, y: 18, 'font-size': 52, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, 'text-anchor': 'middle' });
    const sb = el('g', {}, g); const sbR = el('rect', { x: -260, y: -70, width: 520, height: 140, rx: 70, fill: 'url(#hlg)', stroke: C.ink, 'stroke-width': 7 }, sb); const sbT = txt(sb, 'சப்ஸ்க்ரைப்', { x: 0, y: 20, 'font-size': 60, 'font-family': F.sans, 'font-weight': 900, fill: '#FFFFFF', 'text-anchor': 'middle' });
    const brand = chars(g, 'TechDecoded தமிழ்', { x: 1250, y: 230, size: 90, family: F.slab, weight: 400, fill: C.ink, anchor: 'middle', shadow: { fill: C.orange, dx: 6, dy: 6 } });
    return (t) => {
      list.forEach((r, k) => tf(r, slideX(t, K.o1 + .1 + k * .15, 700), 380 + k * 110));
      tf(lk, 900, drop(t, T(26, 3) - .2, 820, .3)); tf(sb, 1420, drop(t, T(26, 11) - .2, 820, .3), t > T(26, 12) && t < T(26, 12) + .12 ? .94 : 1);
      if (t > T(26, 12)) { sbR.setAttribute('fill', C.ink); sbT.textContent = 'சப்ஸ்க்ரைப் ✓'; }
      charsPop(brand, t, T(26, 9) - .1, .03);
    };
  });
  // o2: END SCREEN: Max left, glowing placeholder box right (YouTube end-screen card goes here)
  scene(K.o2, K.end + 1, (g) => {
    BG(g, 'dark', 1250, 540);
    const t1 = chars(g, 'அடுத்த ஸ்கேம்:', { x: 560, y: 200, size: 70, family: F.slab, weight: 400, fill: C.cream, anchor: 'middle', shadow: { fill: C.red, dx: 5, dy: 5 } });
    const t2 = chars(g, 'AI VOICE SCAM', { x: 560, y: 300, size: 76, family: F.slab, weight: 400, fill: C.yellow, anchor: 'middle' });
    const wave = el('g', {}, g); const bars = []; for (let k = 0; k < 18; k++) bars.push(el('rect', { x: k * 26, y: 0, width: 16, height: 10, rx: 8, fill: C.red }, wave));
    const sec = sticky(g, '3 SEC', C.yellow, 40);
    const box = el('g', {}, g); el('rect', { x: -400, y: -225, width: 800, height: 450, rx: 24, fill: 'none', stroke: C.orange, 'stroke-width': 30, opacity: .35, filter: 'url(#sh)' }, box);
    const bx = el('rect', { x: -400, y: -225, width: 800, height: 450, rx: 24, fill: 'rgba(15,23,42,.6)', stroke: C.orange, 'stroke-width': 8, 'stroke-dasharray': '30 18' }, box);
    return (t) => {
      charsPop(t1, t, K.o2 + .1, .03); charsPop(t2, t, T(27, 16) - .2, .04);
      tf(wave, 330, 420); bars.forEach((b, k) => { const h = 20 + Math.abs(Math.sin(t * 6 + k * .7)) * 70; b.setAttribute('height', h.toFixed(0)); b.setAttribute('y', (-h / 2).toFixed(0)); }); op(wave, t > T(27, 13) - .2 ? 1 : 0);
      tf(sec, 830, drop(t, T(27, 11) - .2, 420, .3), 1, 5);
      tf(box, 1400, 520, E.back(seg(t, K.o2 + .2, K.o2 + .7)) || .001); bx.setAttribute('stroke-dashoffset', (-t * 60).toFixed(0)); op(box.firstChild, .25 + .2 * Math.sin(t * 3));
    };
  });
