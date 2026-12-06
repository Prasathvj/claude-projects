  // ---------- captions (Tamil, 2 words, spoken word in the orange box) ----------
  const CH = __CHUNKS__;
  const CX = 540, CY = 1335, CS = 64;
  CH.forEach(ch => { const g = el('g', {}, capL); const sp = measure(' ', CS, F.sans, 900);
    const ws = ch.w.map(w => measure(w.w, CS, F.sans, 900)); const tw = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1); let x = -tw / 2;
    ch.items = ch.w.map((w, i) => { const wg = el('g', {}, g);
      const r0 = el('rect', { x: x - 12, y: -CS * .9 + 8, width: ws[i] + 24, height: CS * 1.25, rx: 14, fill: '#A8301A' }, wg);
      const r1 = el('rect', { x: x - 12, y: -CS * .9, width: ws[i] + 24, height: CS * 1.25, rx: 14, fill: 'url(#hlg)' }, wg);
      const te = txt(wg, w.w, { x, y: 0, 'font-size': CS, 'font-family': F.sans, 'font-weight': 900, fill: C.ink, stroke: C.paper, 'stroke-width': 10, 'paint-order': 'stroke', 'stroke-linejoin': 'round' });
      x += ws[i] + sp; return { r: [r0, r1], te, w }; }); ch.g = g; });
  capUpdate = (t) => { const dark = isDark(t);
    CH.forEach(ch => { const on = t >= ch.t0 && t < ch.t1; show(ch.g, on); if (!on) return;
    const p = seg(t, ch.t0, ch.t0 + .3); tf(ch.g, CX, CY + 24 * (1 - E.out(p)), lerp(.85, 1, E.back(p)));
    ch.items.forEach(it => { const hot = t >= it.w.s && t < it.w.e + .05; it.r.forEach(r => show(r, hot));
      it.te.setAttribute('fill', hot ? '#FFFFFF' : (dark ? C.cream : C.ink)); it.te.setAttribute('stroke', dark ? C.slate : C.paper); it.te.setAttribute('stroke-width', hot ? 0 : 10); }); }); };

  // ---------- Max (left, key moments only) ----------
  const MAXC = { skin: '#F0C4A0', hair: 'messy', hairCol: '#5A3A26', glasses: 'round', hood: 'down', top: '#FF6B00', topS: '#D85E25', phones: 'none', beard: 'stubble' };
  const MX = META.max.map(m => [m[0], m[1], m[2]]);
  MX.forEach(m => { const g = el('g', { filter: 'url(#boil)' }, maxL); g.innerHTML = HOST.render(Object.assign({ char: MAXC, w: 400, h: 520 }, m[2])); m.push(g); });
  maxUpdate = (t) => MX.forEach((m, i) => { const on = t >= m[0] && t < m[1]; show(m[3], on); if (on) { const cont = i > 0 && Math.abs(MX[i - 1][1] - m[0]) < .05;
    tf(m[3], 600, 1400 + (cont ? 0 : 520 * (1 - E.back(seg(t, m[0], m[0] + .35)))), .9); } });

  // ---------- HUD ----------
  const hg = el('g', {}, hud);
  const caseNo = txt(hg, 'CASE No. 2026-USB-001', { x: 60, y: 175, 'font-size': 26, 'font-family': F.mono, 'font-weight': 800 });
  const chip = el('g', {}, hg), chipBg = el('rect', { x: 60, y: 191, height: 44, rx: 6 }, chip);
  const chipA = txt(chip, '', { x: 76, y: 222, 'font-size': 26, 'font-family': F.sans, 'font-weight': 900 });
  const date = el('g', {}, hg), dateBg = el('rect', { x: -2000, y: 40, width: 240, height: 56, rx: 8, fill: 'none', 'stroke-width': 4 }, date);
  const rec = el('circle', { cx: -2000, cy: 68, r: 10, fill: C.red }, date), dateT = txt(date, '', { x: -2000, y: 80, 'font-size': 27, 'font-family': F.mono, 'font-weight': 800 });
  const chips = META.chips;
  hudUpdate = (t) => { const c = chips.find(c => t >= c[0] && t < c[1]); show(hg, !!c && !isCard(t)); if (!c) return;
    const dark = isDark(t), ink = dark ? C.cream : C.ink;
    caseNo.setAttribute('fill', ink); chipBg.setAttribute('fill', ink); chipA.textContent = c[2]; chipA.setAttribute('fill', dark ? C.slate : C.cream);
    chipBg.setAttribute('width', measure(c[2], 26, F.sans) + 34); dateT.textContent = c[3]; dateBg.setAttribute('stroke', ink); dateT.setAttribute('fill', ink); op(rec, Math.floor(t * 2) % 2 ? .25 : 1); };

  // ---------- halftone-dot wipes ----------
  const dg = el('g', {}, wipe), dots = [];
  for (let y = 0; y <= H + 80; y += 80) for (let x = 0; x <= W + 80; x += 80) dots.push({ e: el('circle', { cx: x, cy: y, r: 0 }, dg), x, y });
  const WIPES = META.wipes;
  wipeUpdate = (t) => { const w = WIPES.find(([b]) => Math.abs(t - b) < .22); show(dg, !!w); if (!w) return; dg.setAttribute('fill', w[1]);
    const u = (t - w[0] + .22) / .44; dots.forEach(d => { const delay = (d.x / W * .6 + d.y / H * .4) * .35, p = clamp((u - delay) / .65); d.e.setAttribute('r', (Math.sin(p * Math.PI) * 62).toFixed(1)); }); };
}
function buildPaper() {
  const cv = document.getElementById('paper'), ctx = cv.getContext('2d'), r = rng(3);
  const sm = document.createElement('canvas'); sm.width = 54; sm.height = 96; const sx = sm.getContext('2d'), si = sx.createImageData(54, 96);
  for (let i = 0; i < si.data.length; i += 4) { const v = 242 + r() * 13; si.data[i] = si.data[i + 1] = si.data[i + 2] = v; si.data[i + 3] = 255; }
  sx.putImageData(si, 0, 0); ctx.drawImage(sm, 0, 0, W, H);
  const b = ctx.getImageData(0, 0, W, H);
  for (let i = 0; i < b.data.length; i += 4) { const n = (r() - .5) * 24; b.data[i] = clamp(b.data[i] + n, 0, 255); b.data[i + 1] = clamp(b.data[i + 1] + n, 0, 255); b.data[i + 2] = clamp(b.data[i + 2] + n - 4, 0, 255); }
  ctx.putImageData(b, 0, 0);
  const gr = ctx.createRadialGradient(540, 960, 500, 540, 960, 1250); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(120,100,80,0.32)'); ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H);
}
function drawFx(frame) {
  const ctx = document.getElementById('fx').getContext('2d'); ctx.clearRect(0, 0, W, H); const r = rng(1000 + Math.floor(frame / 2));
  ctx.fillStyle = 'rgba(255,248,235,0.7)'; for (let i = 0; i < 700; i++) { ctx.beginPath(); ctx.arc(r() * W, r() * H, .6 + r() * 1.8, 0, 7); ctx.fill(); }
  ctx.fillStyle = 'rgba(31,26,23,0.22)'; for (let i = 0; i < 120; i++) { ctx.beginPath(); ctx.arc(r() * W, r() * H, .6 + r() * 1.3, 0, 7); ctx.fill(); }
}
const SHAKES = __SHAKES__, FLASHES = __FLASHES__;
const boilT = document.getElementById('boilT');
function render(t) {
  const frame = Math.round(t * FPS); boilT.setAttribute('seed', 1 + (Math.floor(t * 10) % 40));
  for (const s of scenes) { const on = t >= s.t0 && t < s.t1; show(s.g, on); if (on) s.update(t); }
  let dx = 0, dy = 0;
  for (const [t0, a, d] of SHAKES) if (t >= t0 && t < t0 + d) { const k = 1 - (t - t0) / d; dx += a * k * k * Math.sin(t * 91 + t0); dy += a * k * k * Math.cos(t * 77 + t0 * 3); }
  const s = (1 + 0.005 * Math.exp(-((t % 0.5) / 0.07))) * (1 + 0.035 * ((t % 4) / 4));
  cam.setAttribute('transform', `translate(${(dx + 540 * (1 - s)).toFixed(2)} ${(dy + 960 * (1 - s)).toFixed(2)}) scale(${s.toFixed(4)})`);
  let fl = 0; for (const [f, a] of FLASHES) if (t >= f && t < f + .3) fl = Math.max(fl, a * Math.pow(1 - (t - f) / .3, 2)); op(flash, fl);
  maxUpdate(t); capUpdate(t); hudUpdate(t); wipeUpdate(t); drawFx(frame);
}
async function init() {
  const fams = ['400 50px "Slab"', '400 50px "Bagel"', '800 50px "JBM"', '900 50px "Mont"'];
  await Promise.all(fams.map(f => document.fonts.load(f, 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789$,.:?!·…%&\'அஆஇஈஉஊஎஏஐஒஓகஙசஞடணதநபமயரலவழளறனஜஷஸஹாிீுூெேைொோௌ்₹')));
  await document.fonts.ready; buildPaper(); buildAll();
  render(parseFloat(new URLSearchParams(location.search).get('t') || '0')); window.READY = true;
}
window.render = render; init();
</script></body></html>
