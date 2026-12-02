// Rendu de la vidéo explicative.
//   node rendu.js stills 1.0 5.5 ...   → images fixes de contrôle (dossier STILLS)
//   node rendu.js video                → images 60 i/s (dossier FRAMES), puis MP4 avec flou de mouvement et son
const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path');
const film = require('./scenario');
const FPS = 60;
(async () => {
  const [mode, ...rest] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'film.html'));
  await p.evaluate(f => setup(f), film); await p.evaluate(() => document.fonts.ready);
  if (mode === 'stills') {
    const dir = process.env.STILLS; fs.mkdirSync(dir, { recursive: true });
    for (const t of rest) { await p.evaluate(t => seek(t), parseFloat(t)); await p.screenshot({ path: path.join(dir, `t${t}.jpg`), type: 'jpeg', quality: 85 }); }
  } else {
    const dir = process.env.FRAMES; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const n = Math.round(film.duration * FPS);
    for (let f = 0; f < n; f++) {
      await p.evaluate(t => seek(t), f / FPS);
      await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 });
      if (f % 300 === 0) console.log('image', f, '/', n);
    }
    const out = path.join(__dirname, '..', 'le-filon-explainer.mp4');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg'),
      '-i', path.join(__dirname, 'audio', 'mix.wav'),
      '-vf', 'tmix=frames=2:weights=1 1,fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow',
      '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]);
    console.log('OK', out);
  }
  await b.close();
})();
