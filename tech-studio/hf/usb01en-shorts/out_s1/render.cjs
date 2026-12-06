const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async () => { const br = await chromium.launch({ args: ['--font-render-hinting=none', '--force-color-profile=srgb'] });
 const p = await br.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.error('pageerror', e.message));
 await p.goto('file:///home/user/claude-projects/tech-studio/hf/usb01en-shorts/build_s1.html'); await p.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
 const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','/home/user/claude-projects/tech-studio/hf/usb01en-shorts/out_s1/video.mp4']);
 const N = Math.round(34.84 * 30);
 for (let f = 0; f < N; f++) { await p.evaluate(t => window.render(t), f / 30); const png = await p.screenshot({ type: 'png' }); if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r)); if (f % 300 === 0) console.log('frame', f, '/', N); }
 ff.stdin.end(); await new Promise(r => ff.on('close', r)); await br.close(); })();