// Capture des pages des guides en haute définition pour la vidéo
const { chromium } = require('playwright'); const path = require('path');
const src = path.join(__dirname, '..', '..', 'src');
const pages = { 'guide-cv': [1, 8, 9], 'guide-vinted': [1, 5, 8], 'guide-vinted-pro': [1, 5, 11] };
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  for (const [f, list] of Object.entries(pages)) {
    await p.goto('file://' + path.join(src, f + '.html'));
    for (const n of list) await p.locator('.page').nth(n - 1).screenshot({ path: path.join(__dirname, 'assets', `${f}-${n}.png`) });
  }
  await b.close(); console.log('ok');
})();
