// Rendu de la pub Etsy verticale (même musique que le showreel) : node rendu.js stills t1 t2 ... (STILLS=dossier) ou node rendu.js video (FRAMES=dossier)
const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path'); const FPS = 60, DUR = 15;
(async () => {
  const [mode, ...rest] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERREUR PAGE', e.message));
  await p.goto('file://' + path.join(__dirname, 'reel.html')); await p.evaluate(() => ready());
  if (mode === 'stills') {
    const dir = process.env.STILLS; fs.mkdirSync(dir, { recursive: true });
    for (const t of rest) { await p.evaluate(t => seek(t), parseFloat(t)); await p.screenshot({ path: path.join(dir, `r-${t}.jpg`), type: 'jpeg', quality: 85 }); }
  } else {
    const dir = path.join(process.env.FRAMES, 'etsy-reel'); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const n = DUR * FPS;
    for (let f = 0; f < n; f++) {
      await p.evaluate(t => seek(t), f / FPS);
      await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 });
      if (f % 180 === 0) console.log('image', f, '/', n);
    }
    const out = path.join(__dirname, '..', 'le-filon-etsy-reel.mp4');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg'), '-i', path.join(__dirname, '..', 'showreel', 'mix.wav'),
      '-vf', 'tmix=frames=2:weights=1 1,fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-preset', 'slow',
      '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', out]);
    console.log('OK', out);
  }
  await b.close();
})();
