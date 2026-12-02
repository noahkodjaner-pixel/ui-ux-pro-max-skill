// Génère les PDF à partir des fichiers HTML : node produits/src/build.js
const { chromium } = require('playwright');
const path = require('path');
const files = [['guide-cv.html', 'Guide-CV-qui-decroche-des-entretiens.pdf'], ['guide-vinted.html', 'Guide-Achat-Revente-Vinted-Partie-1.pdf'], ['guide-vinted-pro.html', 'Guide-Vinted-Pro-Partie-2.pdf']];
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [src, out] of files) {
    await page.goto('file://' + path.join(__dirname, src));
    await page.pdf({ path: path.join(__dirname, '..', out), format: 'A4', printBackground: true, preferCSSPageSize: true });
    if (process.env.SHOTS) {
      const n = await page.locator('.page').count();
      for (let i = 0; i < n; i++) {
        await page.locator('.page').nth(i).screenshot({ path: path.join(process.env.SHOTS, src.replace('.html', '') + '-' + (i + 1) + '.png') });
      }
    }
    console.log('OK', out);
  }
  await browser.close();
})();
