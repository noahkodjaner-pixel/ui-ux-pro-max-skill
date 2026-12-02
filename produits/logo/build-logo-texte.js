// Logo A avec « Le Filon » écrit dessous : node produits/logo/build-logo-texte.js
const { chromium } = require('playwright'); const path = require('path');
const font = 'font-family:Inter,Helvetica,Arial,sans-serif';
const arrow = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 20 80 60" width="440" height="330"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F5B82E"/><stop offset="1" stop-color="#D48A0C"/></linearGradient></defs>
  <path d="M18 74 L38 56 L50 64 L80 28" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M66 26 H82 V42" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="38" cy="56" r="3.2" fill="#fff" opacity=".9"/><circle cx="50" cy="64" r="3.2" fill="#fff" opacity=".9"/></svg>`;
const variants = [
  // Fond plein (photo de profil TikTok, Payhip) : tout tient dans le rond de TikTok
  { out: 'profil-A-texte.png', bg: '#13343b', radius: 0, text: '#fff' },
  // Carré arrondi (comme une icône d'appli)
  { out: 'icone-A-texte.png', bg: '#13343b', radius: 240, text: '#fff', transparent: true },
  // Sur fond blanc
  { out: 'logo-A-texte-blanc.png', bg: '#fff', radius: 0, text: '#13343b' },
];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  for (const v of variants) {
    await p.setContent(`<html><body style="margin:0;background:transparent"><div style="width:1000px;height:1000px;background:${v.bg};border-radius:${v.radius}px;display:flex;flex-direction:column;align-items:center;justify-content:center;${font}">
      ${arrow}<div style="font-size:150px;font-weight:800;letter-spacing:-4px;color:${v.text};line-height:1;margin-top:40px">Le Filon</div></div></body></html>`);
    await p.screenshot({ path: path.join(__dirname, v.out), omitBackground: !!v.transparent });
  }
  await b.close(); console.log('ok');
})();
