// Génère les fichiers du logo : node produits/logo/build-logo.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const icons = require('./icons');
const font = 'font-family:Inter,Helvetica,Arial,sans-serif';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const shot = async (html, w, h, out, transparent) => {
    await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<html><body style="margin:0;${transparent ? 'background:transparent' : ''}">${html}</body></html>`);
    await p.screenshot({ path: path.join(__dirname, out), omitBackground: !!transparent });
  };
  for (const k of ['A', 'B', 'C']) {
    fs.writeFileSync(path.join(__dirname, `icone-${k}.svg`), icons[k]());
    // Photo de profil (TikTok, Payhip, Instagram)
    await shot(`<div style="width:1000px;height:1000px">${icons[k]().replace('<svg ', '<svg width="1000" height="1000" ')}</div>`, 1000, 1000, `profil-${k}.png`, true);
    // Logo horizontal sur fond clair
    const row = (txt, sub) => `<div style="display:flex;align-items:center;gap:44px;padding:0 70px;height:400px;${font}">
      ${icons[k]().replace('<svg ', '<svg width="260" height="260" ')}
      <div><div style="font-size:150px;font-weight:800;letter-spacing:-4px;color:${txt};line-height:1">Le Filon</div>
      <div style="font-size:40px;color:${sub};margin-top:14px;letter-spacing:1px">Guides pour gagner ta vie</div></div></div>`;
    for (const [bg, txt, sub, out] of [['#fff', '#13343b', '#6b7a80', `logo-horizontal-${k}.png`], ['#13343b', '#fff', '#F5B82E', `logo-horizontal-sombre-${k}.png`]]) {
      await p.setViewportSize({ width: 1600, height: 400 });
      await p.setContent(`<html><body style="margin:0"><div id="l" style="display:inline-block;background:${bg}">${row(txt, sub)}</div></body></html>`);
      await p.locator('#l').screenshot({ path: path.join(__dirname, out) });
    }
  }
  // Planche de comparaison
  const card = k => `<div style="text-align:center;${font}">${icons[k]().replace('<svg ', '<svg width="300" height="300" ')}
    <div style="font-size:54px;font-weight:800;color:#13343b;margin-top:20px;letter-spacing:-1px">Le Filon</div>
    <div style="font-size:30px;color:#F08A24;font-weight:700;margin-top:6px">Version ${k}</div></div>`;
  await shot(`<div style="width:1500px;height:620px;background:#f4f1ea;display:flex;justify-content:space-around;align-items:center">${card('A')}${card('B')}${card('C')}</div>`, 1500, 620, 'choix-logo.png');
  await b.close(); console.log('ok');
})();
