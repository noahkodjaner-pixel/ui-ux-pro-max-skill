// Génère les images de présentation (2000x1500) : node produits/src/mockups.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const shots = process.env.SHOTS;
const items = [
  { out: 'cv.png', bg: '#1b2a4a', accent: '#f08a24', title: 'Le CV qui décroche des entretiens', sub: 'Guide 12 pages + 2 modèles de CV + lettre de motivation', pages: ['guide-cv-8', 'guide-cv-1', 'guide-cv-9'], badge: 'PDF · Téléchargement immédiat' },
  { out: 'vinted-partie-1.png', bg: '#0f4c4a', accent: '#ff6b4a', title: 'Achat-revente Vinted · Partie 1', sub: 'La méthode débutant : sourcing, marge, photos, annonces', pages: ['guide-vinted-5', 'guide-vinted-1', 'guide-vinted-8'], badge: 'PDF 13 pages · Débutant' },
  { out: 'vinted-partie-2.png', bg: '#13343b', accent: '#ff6b4a', title: 'Passer en Vinted Pro · Partie 2', sub: 'Micro-entreprise, compte pro, obligations, compta, plan 90 jours', pages: ['guide-vinted-pro-5', 'guide-vinted-pro-1', 'guide-vinted-pro-8'], badge: 'PDF 11 pages · Pour ceux qui vendent déjà' },
  { out: 'pack-vinted.png', bg: '#0f4c4a', accent: '#ff6b4a', title: 'Pack Vinted : Partie 1 + Partie 2', sub: 'De la première vente au compte pro', pages: ['guide-vinted-1', 'guide-vinted-pro-1'], badge: '2 guides PDF · 24 pages' },
  { out: 'pack-complet.png', bg: '#1b2a4a', accent: '#f08a24', title: 'Pack complet : CV + Vinted 1 & 2', sub: 'Trouver un job ET lancer ton business de revente', pages: ['guide-cv-1', 'guide-vinted-pro-1', 'guide-vinted-1'], badge: '3 guides PDF · 36 pages' },
];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2000, height: 1500 } });
  for (const it of items) {
    const imgs = it.pages.map(n => 'data:image/png;base64,' + fs.readFileSync(path.join(shots, n + '.png')).toString('base64'));
    const n = imgs.length;
    const cards = imgs.map((src, i) => {
      const off = i - (n - 1) / 2;
      return `<img src="${src}" style="position:absolute;width:560px;left:${700 + off * 330}px;top:${560 + Math.abs(off) * 40}px;transform:rotate(${off * 7}deg);z-index:${10 - Math.abs(off) * 2};border-radius:10px;box-shadow:0 30px 60px rgba(0,0,0,.45)">`;
    }).join('');
    await p.setContent(`<html><body style="margin:0;width:2000px;height:1500px;background:${it.bg};font-family:Inter,Helvetica,Arial,sans-serif;position:relative;overflow:hidden;color:#fff">
      <div style="position:absolute;left:0;right:0;top:110px;text-align:center">
        <div style="display:inline-block;background:${it.accent};padding:14px 30px;border-radius:8px;font-weight:800;font-size:34px;letter-spacing:1px">${it.badge}</div>
        <div style="font-size:92px;font-weight:800;margin-top:40px;letter-spacing:-1px">${it.title}</div>
        <div style="font-size:44px;opacity:.85;margin-top:20px">${it.sub}</div>
      </div>${cards}</body></html>`);
    await p.screenshot({ path: path.join(__dirname, '..', 'images', it.out) });
    console.log('OK', it.out);
  }
  await b.close();
})();
