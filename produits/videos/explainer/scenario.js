// Scénario de la vidéo explicative « Le Filon » (30 s, 1080x1920).
// Les temps des images-clés sont relatifs au début de chaque scène.
const fs = require('fs'); const path = require('path');
const img = n => 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, 'assets', n + '.png')).toString('base64');
const durees = JSON.parse(fs.readFileSync(path.join(__dirname, 'audio', 'durees.json')));

const LOGO = (size, id) => `<svg viewBox="0 0 100 100" width="${size}" height="${size}" style="display:block"><defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F5B82E"/><stop offset="1" stop-color="#D48A0C"/></linearGradient></defs>
  <rect width="100" height="100" rx="24" fill="#0c262b" stroke="rgba(245,184,46,.35)" stroke-width="1.5"/>
  <path class="draw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0" d="M18 74 L38 56 L50 64 L80 28" fill="none" stroke="url(#${id})" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <path class="draw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0" d="M66 26 H82 V42" fill="none" stroke="url(#${id})" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const page = (n, w) => `<div class="page" style="width:${w}px"><img src="${img(n)}"></div>`;
const letters = s => [...s].map(c => `<span class="lt" style="display:inline-block;white-space:pre">${c}</span>`).join('');
const chip = (ic, txt, cls = '') => `<div class="chip ${cls}"><span class="ic">${ic}</span>${txt}</div>`;

// Moments où commence chaque phrase de la voix off (secondes, temps absolu)
const VOIX = { hook: 0.25, brand: 3.75, cv: 7.85, vinted: 13.95, pro: 20.15, cta: 25.25 };
// Texte affiché en sous-titres (orthographe normale, la voix prononce « Vinntède »)
const SOUS_TITRES = {
  hook: "Tu galères à trouver un job… ou à gagner un peu d'argent en plus ?",
  brand: "Découvre Le Filon : trois guides concrets, étape par étape.",
  cv: "Un : le CV qui décroche des entretiens. Deux modèles prêts à remplir, et ta lettre de motivation.",
  vinted: "Deux : l'achat-revente sur Vinted. Où acheter, comment calculer ta marge, et des annonces qui vendent.",
  pro: "Trois : passer en Vinted Pro, pour en faire un vrai business, en règle.",
  cta: "Téléchargement immédiat. Le lien est dans ma bio !",
};
function captions() {
  const out = []; let id = 0;
  for (const k of Object.keys(SOUS_TITRES)) {
    const words = SOUS_TITRES[k].replace(/ :/g, '\u00a0:').split(/ +/);
    const weights = words.map(w => w.replace(/[^\p{L}\p{N}]/gu, '').length + 2.5 + (/[.,?!…:]$/.test(w) ? 3 : 0));
    const total = weights.reduce((a, b) => a + b, 0);
    const t0 = VOIX[k] + 0.05, span = durees[k] - 0.25;
    let acc = 0; const timed = words.map((w, i) => { const a = t0 + span * acc / total; acc += weights[i]; return { w, t: a, t2: t0 + span * acc / total }; });
    // groupes de 2 à 4 mots, coupés sur la ponctuation
    let cur = [];
    const flush = () => { if (cur.length) { out.push({ id: 'c' + id++, start: cur[0].t - 0.03, end: cur[cur.length - 1].t2, words: cur }); cur = []; } };
    for (const w of timed) { cur.push(w); const len = cur.map(x => x.w).join(' ').length; if (len > 15 || /[.,?!…:]$/.test(w.w)) flush(); }
    flush();
    for (let i = 0; i < out.length - 1; i++) if (out[i + 1].start - out[i].end < 0.35) out[i].end = out[i + 1].start;
  }
  return out;
}

const S = []; // scènes
// ---------- 1. Accroche ----------
S.push({ start: 0, end: 3.6, els: [
  { cls: '', style: 'left:80px;top:250px;font-size:200px', html: '💼', float: 2.2,
    kf: [[0.2, { s: 0, r: -40, o: 0 }], [0.75, { s: 1, r: -12, o: 1 }, 'back'], [3.6, { r: -4, y: -20 }, 'lin']] },
  { cls: 'ctr h3', style: 'top:520px', html: 'Trouver',
    kf: [[0.15, { y: 60, o: 0, b: 12 }], [0.5, { y: 0, o: 1, b: 0 }]] },
  { cls: 'ctr h1 goldtxt', style: 'top:610px', html: 'un JOB ?',
    kf: [[0.35, { s: 3.2, o: 0, b: 30 }], [0.62, { s: 1, o: 1, b: 0 }, 'out5'], [3.6, { s: 1.06 }, 'lin']] },
  { cls: 'ctr h3', style: 'top:860px;opacity:.8', html: 'ou gagner de',
    kf: [[1.35, { y: 60, o: 0, b: 12 }], [1.7, { y: 0, o: 1, b: 0 }]] },
  { cls: 'ctr h1 coral', style: 'top:950px', html: "l'ARGENT ?",
    kf: [[1.75, { s: 3.2, o: 0, b: 30 }], [2.02, { s: 1, o: 1, b: 0 }, 'out5'], [3.6, { s: 1.06 }, 'lin']] },
  { cls: '', style: 'left:770px;top:1130px;font-size:190px', html: '💸', float: 2.6,
    kf: [[2.0, { s: 0, r: 40, o: 0 }], [2.5, { s: 1, r: 10, o: 1 }, 'back']] },
] });
// ---------- 2. Marque ----------
S.push({ start: 3.6, end: 7.6, els: [
  { cls: '', style: 'left:390px;top:270px', html: LOGO(300, 'g1'), draw: [0.35, 1.15],
    kf: [[0, { s: 0, r: -25, o: 0 }], [0.6, { s: 1, r: 0, o: 1 }, 'back'], [4, { s: 1.04 }, 'lin']] },
  { cls: 'ctr h1', style: 'top:620px', html: letters('Le Filon'), letters: [0.55, 0.055], kf: [[0, {}]] },
  ...[['guide-cv-1', -330, 12, -8], ['guide-vinted-1', 0, 0, 0], ['guide-vinted-pro-1', 330, -12, 8]].map(([n, x, ry, r], i) => ({
    cls: '', style: 'left:390px;top:860px', html: page(n, 300), float: 1.8,
    kf: [[1.45 + i * 0.14, { y: 700, x: x * .3, ry: ry * 3, r: r * 2, o: 0, z: -200 }], [2.15 + i * 0.14, { y: 0, x, ry, r, o: 1, z: i === 1 ? 60 : -40 }, 'out5'], [4, { ry: ry * .6 }, 'lin']] })),
] });
// ---------- 3. Guide CV ----------
const titreGuide = (num, titre) => [
  { cls: 'h1 outline', style: 'left:60px;top:200px;font-size:280px', html: num,
    kf: [[0, { x: -220, o: 0 }], [0.6, { x: 0, o: 1 }, 'out5'], [6, { x: 20 }, 'lin']] },
  { cls: 'h3', style: 'left:430px;top:250px;width:590px', html: titre,
    kf: [[0.15, { x: 120, o: 0, b: 10 }], [0.65, { x: 0, o: 1, b: 0 }, 'out5']] },
];
S.push({ start: 7.6, end: 13.7, els: [
  ...titreGuide('01', 'Le CV qui décroche <span class="goldtxt">des entretiens</span>'),
  { cls: '', style: 'left:350px;top:570px', html: page('guide-cv-8', 380), float: 1.5,
    kf: [[0, { o: 0 }], [2.25, { o: 0, z: -60 }], [2.3, { o: 1 }], [3.0, { x: -290, y: 70, r: -11, ry: 14, z: -60 }, 'out5']] },
  { cls: '', style: 'left:350px;top:570px', html: page('guide-cv-9', 380), float: 1.7,
    kf: [[0, { o: 0 }], [2.4, { o: 0, z: -60 }], [2.45, { o: 1 }], [3.15, { x: 290, y: 70, r: 11, ry: -14, z: -60 }, 'out5']] },
  { cls: '', style: 'left:330px;top:540px', html: page('guide-cv-1', 420), float: 1.3,
    kf: [[0.25, { x: 760, ry: -70, r: 8, o: 0 }], [1.05, { x: 0, ry: -16, r: -3, o: 1 }, 'out5'], [6, { ry: -6, r: -1 }, 'lin']] },
  { cls: '', style: 'left:70px;top:1160px', html: chip('📄', '2 modèles de CV', 'gold'),
    kf: [[2.55, { s: 0, o: 0, r: -8 }], [3.0, { s: 1, o: 1, r: -3 }, 'back']] },
  { cls: '', style: 'left:420px;top:1268px', html: chip('✉️', 'Lettre de motivation'),
    kf: [[4.0, { s: 0, o: 0, r: 8 }], [4.45, { s: 1, o: 1, r: 2 }, 'back']] },
] });
// ---------- 4. Guide Vinted ----------
S.push({ start: 13.7, end: 19.9, els: [
  ...titreGuide('02', 'Achat-revente <span class="goldtxt">Vinted</span>'),
  { cls: '', style: 'left:70px;top:560px', html: page('guide-vinted-1', 400), float: 1.4,
    kf: [[0.25, { x: -760, ry: 70, r: -8, o: 0 }], [1.05, { x: 0, ry: 18, r: -3, o: 1 }, 'out5'], [6.2, { ry: 8 }, 'lin']] },
  { cls: '', style: 'left:520px;top:600px;width:490px', float: 1.9,
    html: `<div class="chip" style="display:block;padding:34px 40px;border-radius:34px">
      <div style="font-size:38px;opacity:.75">Acheté</div><div class="price"><b>0</b> €</div>
      <div style="height:20px"></div>
      <div style="font-size:38px;opacity:.75">Revendu</div><div class="price goldtxt"><b>0</b> €</div></div>`,
    kf: [[0.6, { x: 400, o: 0, ry: -30 }], [1.3, { x: 0, o: 1, ry: -8 }, 'out5']] },
  { cls: '', style: 'left:640px;top:1000px;font-size:200px;font-weight:900', html: '<span class="goldtxt">×3</span>',
    kf: [[3.15, { s: 3, o: 0, r: -20, b: 20 }], [3.42, { s: 1, o: 1, r: -8, b: 0 }, 'out5']] },
  { cls: '', style: 'left:70px;top:1180px', html: chip('📍', 'Où acheter', 'gold'),
    kf: [[2.1, { s: 0, o: 0, r: -8 }], [2.55, { s: 1, o: 1, r: -3 }, 'back']] },
  { cls: '', style: 'left:200px;top:1288px', html: chip('📸', 'Annonces qui vendent'),
    kf: [[4.5, { s: 0, o: 0, r: 8 }], [4.95, { s: 1, o: 1, r: 2 }, 'back']] },
] });
// compteurs du prix (Acheté 8 €, Revendu 24 €) : deux éléments b dans la carte
S[3].els[3].countMulti = true;
// ---------- 5. Vinted Pro ----------
S.push({ start: 19.9, end: 25.0, els: [
  ...titreGuide('03', 'Passer en <span class="goldtxt">Vinted Pro</span>'),
  { cls: '', style: 'left:350px;top:570px', html: page('guide-vinted-pro-5', 380), float: 1.6,
    kf: [[0, { o: 0 }], [1.2, { o: 0, z: -60 }], [1.25, { o: 1 }], [1.9, { x: -290, y: 80, r: -11, ry: 14, z: -60 }, 'out5']] },
  { cls: '', style: 'left:350px;top:570px', html: page('guide-vinted-pro-11', 380), float: 1.8,
    kf: [[0, { o: 0 }], [1.35, { o: 0, z: -60 }], [1.4, { o: 1 }], [2.05, { x: 290, y: 80, r: 11, ry: -14, z: -60 }, 'out5']] },
  { cls: '', style: 'left:330px;top:540px', html: page('guide-vinted-pro-1', 420), float: 1.3,
    kf: [[0.2, { z: 900, s: 1.3, o: 0, b: 25, rx: 20 }], [0.95, { z: 0, s: 1, o: 1, b: 0, rx: 4 }, 'out5'], [5, { rx: 0 }, 'lin']] },
  { cls: '', style: 'left:60px;top:1160px', html: chip('🏢', 'Micro-entreprise', 'gold'),
    kf: [[1.7, { s: 0, o: 0, r: -8 }], [2.15, { s: 1, o: 1, r: -3 }, 'back']] },
  { cls: '', style: 'left:520px;top:1160px', html: chip('📈', 'Vrai business'),
    kf: [[2.7, { s: 0, o: 0, r: 8 }], [3.15, { s: 1, o: 1, r: 3 }, 'back']] },
  { cls: '', style: 'left:300px;top:1268px', html: chip('✅', 'En règle 🇫🇷 🇧🇪', 'coral'),
    kf: [[3.55, { s: 0, o: 0 }], [4.0, { s: 1, o: 1 }, 'back']] },
] });
// ---------- 6. Appel à l'action ----------
S.push({ start: 25.0, end: 30.0, tail: 0.1, els: [
  ...[['guide-cv-1', -250, -10], ['guide-vinted-1', 0, 0], ['guide-vinted-pro-1', 250, 10]].map(([n, x, r], i) => ({
    cls: '', style: 'left:410px;top:300px', html: page(n, 260), float: 1.6,
    kf: [[0.1 + i * 0.12, { y: -1100, x, r: r * 3, o: 1 }], [0.6 + i * 0.12, { y: 0, x, r, o: 1 }, 'out5'], [5, { y: -10 }, 'lin']] })),
  { cls: 'ctr', style: 'top:745px', html: chip('⚡', 'Téléchargement immédiat', 'gold'),
    kf: [[0.5, { s: 0, o: 0 }], [0.95, { s: 1, o: 1 }, 'back']] },
  { cls: '', style: 'left:240px;top:900px;display:flex;align-items:center;gap:28px', html: LOGO(130, 'g2') + '<div class="h2">Le Filon</div>', draw: [1.0, 1.6],
    kf: [[0.95, { y: 60, o: 0, b: 12 }], [1.35, { y: 0, o: 1, b: 0 }]] },
  { cls: 'ctr', style: 'top:1080px', html: `<div class="chip coral" style="font-size:66px;padding:30px 60px;border-radius:999px">📌 Lien en bio</div>`, pulse: 1,
    kf: [[1.6, { s: 0, o: 0 }], [2.05, { s: 1, o: 1 }, 'back']] },
  { cls: '', style: 'left:790px;top:1105px;font-size:130px', html: '👆',
    kf: [[2.3, { o: 0, y: 120, x: 60 }], [2.6, { o: 1, y: 0, x: 0 }], [2.8, { y: -40, s: .92 }, 'io'], [3.0, { y: 0, s: 1 }, 'io'], [3.5, { y: -40, s: .92 }, 'io'], [3.7, { y: 0, s: 1 }, 'io'], [4.2, { y: -40, s: .92 }, 'io'], [4.4, { y: 0, s: 1 }, 'io']] },
  { cls: 'ctr', style: 'top:1255px;font-size:44px;font-weight:700;opacity:.8', html: 'Guides PDF dès <span class="goldtxt" style="font-weight:900">7 €</span>',
    kf: [[3.1, { y: 30, o: 0 }], [3.5, { y: 0, o: .85 }]] },
] });

module.exports = {
  duration: 30,
  scenes: S,
  captions: captions(),
  wipes: [3.6, 7.6, 13.7, 19.9, 25.0],
  shakes: [[0.62, 26], [2.02, 26], [7.6 + 1.05, 14], [13.7 + 3.42, 30], [19.9 + 0.95, 18], [25.0 + 0.6, 16], [25.0 + 0.72, 16], [25.0 + 0.84, 22]],
  flashes: [25.0 + 0.84],
  voix: VOIX,
};
