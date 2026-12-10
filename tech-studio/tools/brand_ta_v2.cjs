// Render the TechDecoded தமிழ் brand kit v2 proposals (no Max) from hf/brand-ta-v2/brand_ta_v2.html.
// Usage: node tools/brand_ta_v2.cjs   -> brand/tamil/v2/*.png (3 logo options, banner with each mark, banner safe-area guide, watermarks)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const page = 'file://' + path.resolve(__dirname, '../hf/brand-ta-v2/brand_ta_v2.html');
  const out = path.resolve(__dirname, '../brand/tamil/v2') + '/';
  const jobs = [];
  const FINAL = process.env.FINAL;   // FINAL=<option> writes the chosen kit to brand/tamil/ (owner picked option 2, 2026-12-10)
  if (FINAL) {
    const fo = path.resolve(__dirname, '../brand/tamil') + '/';
    for (const [m, w, h, f, tr] of [[`logo${FINAL}`, 800, 800, 'profile_800x800.png', false], [`banner&k=${FINAL}`, 2560, 1440, 'banner_2560x1440.png', false], [`wm${FINAL}`, 150, 150, 'watermark_150x150.png', true]]) {
      const p = await b.newPage({ viewport: { width: w, height: h } });
      await p.goto(`${page}?m=${m}`); await p.waitForFunction(() => window.READY === true); await p.waitForTimeout(300);
      await p.screenshot({ path: fo + f, omitBackground: tr }); await p.close(); console.log('final', f);
    }
    await b.close(); return;
  }
  for (const k of [1, 2, 3]) jobs.push([`logo${k}`, 800, 800, `logo${k}_800x800.png`, false], [`wm${k}`, 150, 150, `watermark${k}_150x150.png`, true],
                                         [`banner&k=${k}`, 2560, 1440, `banner_logo${k}_2560x1440.png`, false]);
  for (const k of [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) jobs.push([`logo${k}`, 800, 800, `logo${k}_800x800.png`, false], [`banner&k=${k}`, 2560, 1440, `banner_logo${k}_2560x1440.png`, false]);
  jobs.push(['banner&k=1&guide=1', 2560, 1440, 'banner_safe_area_guide.png', false]);
  for (const [m, w, h, f, tr] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    p.on('pageerror', e => { console.error('pageerror', e.message); process.exit(1); });
    await p.goto(`${page}?m=${m}`);
    await p.waitForFunction(() => window.READY === true);
    await p.waitForTimeout(300);
    await p.screenshot({ path: out + f, omitBackground: tr });
    await p.close();
    console.log(f);
  }
  await b.close();
})();
