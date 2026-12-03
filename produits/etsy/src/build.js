// Génère les PDF Etsy : node produits/etsy/src/build.js [nom.html ...]   (SHOTS=dossier pour des PNG par page)
const { chromium } = require('playwright');
const path = require('path');
const ALL = [['planner-budget.html', 'planner-budget/Planner-Budget-a-imprimer.pdf'], ['kit-revendeur.html', 'kit-revendeur/Carnet-du-revendeur-a-imprimer.pdf'], ['pack-cv-guide.html', 'pack-cv/Mode-d-emploi-et-conseils-CV.pdf']];
const only = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  for (const [src, out] of ALL.filter(([s]) => !only.length || only.includes(s))) {
    await page.goto('file://' + path.join(__dirname, src));
    await page.evaluate(() => document.fonts.ready);
    const over = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
      const r = p.getBoundingClientRect(); let worst = 0;
      p.querySelectorAll('*').forEach(e => { if (e.closest('.foot') || getComputedStyle(e).position === 'absolute') return; const b = e.getBoundingClientRect(); worst = Math.max(worst, b.bottom - (r.bottom - 15 * 3.78)); });
      return worst > 1 ? `page ${i + 1}: dépasse de ${Math.round(worst / 3.78)} mm` : null; }).filter(Boolean));
    if (over.length) console.log('⚠', src, over.join(' | '));
    const dest = path.join(__dirname, '..', out);
    require('fs').mkdirSync(path.dirname(dest), { recursive: true });
    await page.pdf({ path: dest, format: 'A4', printBackground: true, preferCSSPageSize: true });
    if (process.env.SHOTS) {
      const n = await page.locator('.page').count();
      for (let i = 0; i < n; i++) await page.locator('.page').nth(i).screenshot({ path: path.join(process.env.SHOTS, src.replace('.html', '') + '-' + (i + 1) + '.png') });
    }
    console.log('OK', out);
  }
  await browser.close();
})();
