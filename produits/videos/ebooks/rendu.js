// Rendu : node rendu.js <cv|vinted|pro> stills t1 t2 ...   ou   node rendu.js <nom> video
const { chromium } = require('playwright'); const { execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path');
const films = require('./scenarios'); const FPS = 60;
(async () => {
  const [name, mode, ...rest] = process.argv.slice(2); const film = films[name];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'film.html'));
  await p.evaluate(f => setup(f), { duration: film.duration, scenes: film.scenes });
  await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))); });
  await p.evaluate(() => Promise.all(['800 10px Geist', 'italic 10px Serif', '900 10px Geist', '600 10px Geist'].map(f => document.fonts.load(f))));
  if (mode === 'stills') {
    const dir = process.env.STILLS; fs.mkdirSync(dir, { recursive: true });
    for (const t of rest) { await p.evaluate(t => seek(t), parseFloat(t)); await p.screenshot({ path: path.join(dir, `${name}-${t}.jpg`), type: 'jpeg', quality: 85 }); }
  } else {
    const dir = path.join(process.env.FRAMES, name); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const n = Math.round(film.duration * FPS);
    for (let f = 0; f < n; f++) {
      await p.evaluate(t => seek(t), f / FPS);
      await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 });
      if (f % 240 === 0) console.log(name, 'image', f, '/', n);
    }
    const out = path.join(__dirname, '..', `le-filon-${name}.mp4`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, '%05d.jpg'),
      '-i', path.join(__dirname, 'audio', name, 'mix.wav'),
      '-vf', 'tmix=frames=2:weights=1 1,fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow',
      '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]);
    console.log('OK', out);
  }
  await b.close();
})();
