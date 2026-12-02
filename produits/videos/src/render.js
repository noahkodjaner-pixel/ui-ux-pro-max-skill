// Rend une vidéo : node render.js <nom> (voir scenarios.js) → ../<nom>.mp4
const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path');
const scen = require('./scenarios'); const FPS = 30;
(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(scen);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const name of names) {
    const v = scen[name]; const dir = path.join(process.env.FRAMES || '/tmp', name);
    fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    await p.goto('file://' + path.join(__dirname, 'engine.html'));
    await p.evaluate(v => setup(v), v); await p.evaluate(() => document.fonts.ready);
    const n = Math.round(v.duration * FPS);
    for (let f = 0; f < n; f++) {
      await p.evaluate(t => render(t), f / FPS);
      await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
    }
    const out = path.join(__dirname, '..', name + '.mp4');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg'),
      '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-c:a', 'aac', '-movflags', '+faststart', out]);
    console.log('OK', out, n, 'frames');
  }
  await b.close();
})();
