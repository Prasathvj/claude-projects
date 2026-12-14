const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
 for (const k of ['a','b','c']) { await p.goto('file://' + __dirname + '/v2_' + k + '.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({ path: __dirname + '/v2_' + k + '_4k.png' }); }
 await b.close(); })();
