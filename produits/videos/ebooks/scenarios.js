// Scénarios des 3 vidéos courtes (une par ebook). Temps en secondes.
const fs = require('fs');
const th = prefix => fs.readdirSync(__dirname + '/thumbs').filter(f => f.startsWith(prefix + '-') && /^\d+\.jpg$/.test(f.slice(prefix.length + 1))).map(f => 'thumbs/' + f);
const ALL = fs.readdirSync(__dirname + '/thumbs').map(f => 'thumbs/' + f);
const COL = { gold: '#F5B82E', coral: '#ff7a5c', mint: '#7ef0c0', sky: '#6cc4ff', pink: '#ff9ec4', lilac: '#b79cff' };

module.exports = {
  // ---------------- CV ----------------
  cv: {
    duration: 16,
    voix: { a: 0.3, b: 2.0, c: 4.25, d: 8.05, e: 13.35 },
    cuts: [4.0, 7.85, 11.7, 12.95],
    scenes: [
      { type: 'cloud', start: 0, end: 4.0, p: { seed: 11, n: 110, images: th('guide-cv'), counts: [[0.15, 1], [1.0, 1], [1.8, 16], [3.3, 200]],
        unit1: 'CV', unit: 'CV', small: 'ENVOYÉS', word: { text: 'Zéro réponse.', t: 2.3, y: 330 } } },
      { type: 'say', start: 4.0, end: 7.85, p: { lines: ['Le problème,', "c'est pas <em class=\"grad\">toi.</em>", '&nbsp;', "C'est ta", '<em class="grad2">structure.</em>'], t0: .15, gap: .2 } },
      { type: 'graph', start: 7.85, end: 11.7, p: { kicker: 'LA MÉTHODE', top: 330, heading: 'Ton CV, <span class="grad">pièce par pièce</span>',
        nodes: [
          { id: 'ti', label: 'Titre précis', c: COL.gold, x: 290, y: 640, t: .25 },
          { id: 'pr', label: 'Profil', c: COL.coral, x: 790, y: 640, t: .4 },
          { id: 'ex', label: 'Résultats chiffrés', c: COL.sky, x: 300, y: 800, t: .55 },
          { id: 'mc', label: 'Mots-clés', c: COL.lilac, x: 800, y: 800, t: .7 },
          { id: 'cv', label: '📄 Ton nouveau CV', c: COL.gold, x: 540, y: 1060, t: 1.25, big: true },
          { id: 'm1', label: '2 modèles prêts', c: COL.mint, x: 255, y: 1290, t: 2.1 },
          { id: 'lm', label: 'Lettre de motivation', c: COL.pink, x: 790, y: 1290, t: 2.35 } ],
        edges: [{ from: 'ti', to: 'cv', t: .9 }, { from: 'pr', to: 'cv', t: 1.0 }, { from: 'ex', to: 'cv', t: 1.05 }, { from: 'mc', to: 'cv', t: 1.15 },
          { from: 'cv', to: 'm1', t: 1.8 }, { from: 'cv', to: 'lm', t: 1.95 }],
        caption: 'Une <em class="grad">méthode claire</em>', capT: 2.6, capY: 1430 } },
      { type: 'pills', start: 11.7, end: 12.95, p: { items: [
        { tx: 'Plus', bg: '#ffd56b', bd: '#F5B82E', y: 560, t: 0, r: -4, dx: -60 },
        { tx: "d'entretiens.", bg: '#ffb3a1', bd: '#ff7a5c', y: 790, t: .18, r: 3, dx: 0 },
        { tx: 'Enfin.', bg: '#a9f5d6', bd: '#4fd9a0', y: 1020, t: .36, r: -2, dx: -20 } ] } },
      { type: 'end', start: 12.95, end: 16, p: { title: 'Le CV qui décroche des entretiens', tag: 'Ton CV, enfin <em class="grad">lu.</em>', price: 'GUIDE PDF · 7 €' } },
    ],
  },
  // ---------------- Vinted, partie 1 ----------------
  vinted: {
    duration: 14.2,
    voix: { a: 0.3, b: 2.25, c: 4.95, d: 9.05, e: 11.65 },
    cuts: [2.45, 4.75, 8.85, 10.95],
    scenes: [
      { type: 'cloud', start: 0, end: 2.45, p: { seed: 5, n: 110, images: th('guide-vinted'), counts: [[0.1, 1], [.5, 1], [1.2, 64], [2.2, 512]], mult: 1,
        unit1: 'annonce', unit: 'annonces', small: 'ET ÇA CONTINUE', word: { text: 'Vinted.', t: 1.0, y: 330 } } },
      { type: 'say', start: 2.45, end: 4.75, p: { lines: ['Tout le monde vend.', 'Personne ne', '<em class="grad">calcule.</em>'], t0: .05, gap: .13 } },
      { type: 'flow', start: 4.75, end: 8.85, p: {
        ins: [{ ic: '🏚️', tx: 'Vide-grenier', x: 220, y: 330, t: .15, r: -4 }, { ic: '♻️', tx: 'Emmaüs', x: 540, y: 290, t: .3 }, { ic: '📦', tx: 'Lots', x: 860, y: 330, t: .45, r: 4 }],
        outs: [{ ic: '📸', tx: 'Photos qui vendent', x: 220, y: 1270, t: 1.9, r: -3 }, { ic: '✍️', tx: 'Annonce parfaite', x: 540, y: 1310, t: 2.05 }, { ic: '×3', tx: 'Ta marge', x: 860, y: 1270, t: 2.2, r: 3 }],
        labels: [] } },
      { type: 'pills', start: 8.85, end: 10.95, p: { items: [
        { tx: 'Achète', bg: '#ffd56b', bd: '#F5B82E', y: 470, t: 0, r: -4, dx: -80 },
        { tx: 'malin.', bg: '#ffb3a1', bd: '#ff7a5c', y: 700, t: .16, r: 3, dx: 40 },
        { tx: 'Revends', bg: '#a9f5d6', bd: '#4fd9a0', y: 960, t: .55, r: -3, dx: -40 },
        { tx: 'mieux.', bg: '#b9dcff', bd: '#6cc4ff', y: 1190, t: .71, r: 2, dx: 60 } ] } },
      { type: 'end', start: 10.95, end: 14.2, p: { title: 'Achat-revente Vinted<br>Partie 1 · la méthode', tag: 'Achète malin, revends <em class="grad">mieux.</em>', price: 'GUIDE PDF · 12 €' } },
    ],
  },
  // ---------------- Vinted Pro, partie 2 ----------------
  pro: {
    duration: 15.4,
    voix: { a: 0.3, b: 1.7, c: 3.75, d: 8.75, e: 12.85 },
    cuts: [3.45, 8.55, 11.65],
    scenes: [
      { type: 'cloud', start: 0, end: 3.45, p: { seed: 21, n: 100, images: th('guide-vinted-pro'), counts: [[0.1, 1], [.4, 1], [1.3, 30], [3.3, 30]],
        unit1: 'vente', unit: 'ventes', small: 'CETTE ANNÉE', word: { text: 'Fisc prévenu.', t: 1.75, y: 330 } } },
      { type: 'graph', start: 3.45, end: 8.55, p: { kicker: 'PARTIE 2', heading: 'Passe <span class="grad">pro</span>, sans stress',
        nodes: [
          { id: 'me', label: '🏢 Ton statut', c: COL.gold, x: 540, y: 560, t: .3 },
          { id: 'vp', label: '🛍️ Compte Vinted Pro', c: COL.coral, x: 540, y: 790, t: 1.6, big: true },
          { id: 'co', label: '🧾 Compta simple', c: COL.sky, x: 290, y: 1040, t: 2.6 },
          { id: 'ob', label: '⚖️ Obligations', c: COL.lilac, x: 800, y: 1040, t: 2.8 },
          { id: 'ok', label: '✅ En règle', c: COL.mint, x: 540, y: 1250, t: 3.6, big: true } ],
        edges: [{ from: 'me', to: 'vp', t: 1.0 }, { from: 'vp', to: 'co', t: 2.2 }, { from: 'vp', to: 'ob', t: 2.35 }, { from: 'co', to: 'ok', t: 3.2 }, { from: 'ob', to: 'ok', t: 3.3 }],
        caption: 'Étape par <em class="grad">étape</em>', capT: 4.0, capY: 1420 } },
      { type: 'say', start: 8.55, end: 11.65, p: { lines: ['France', '<em class="grad">&</em>', 'Belgique.', '&nbsp;', { html: '🇫🇷 Tout est expliqué 🇧🇪', style: 'font-size:64px;font-weight:600;letter-spacing:-1px' }], t0: .1, gap: .22 } },
      { type: 'end', start: 11.65, end: 15.4, p: { title: 'Passer en Vinted Pro<br>Partie 2', tag: 'Ton business, <em class="grad">en règle.</em>', price: 'GUIDE PDF · 15 € · -30 % AVEC LA PARTIE 1' } },
    ],
  },

  // ================= ETSY : Pack CV =================
  'etsy-cv': {
    duration: 15.2,
    voix: { a: 0.3, b: 2.1, c: 4.15, d: 7.15, e: 12.45 },
    cuts: [3.95, 6.95, 8.75, 11.6],
    scenes: [
      { type: 'stamp', start: 0, end: 3.95, p: { q: 'Ton CV,<br>c\'est <em class="grad">ça ?</em>', t: 2.05 } },
      { type: 'fan', start: 3.95, end: 6.95, p: { kicker: '4 MODÈLES PROS', heading: 'Choisis <span class="grad">le tien</span>', top: 220, y: 600, w: 450, R: 820, spread: 19, spreadT: .55, t0: .05, gap: .12,
        images: ['etsy/CV-2-Classique.jpg', 'etsy/CV-1-Moderne.jpg', 'etsy/CV-3-Etudiant-premier-emploi.jpg', 'etsy/CV-4-Minimal.jpg'], labels: ['Classique', 'Moderne', 'Étudiant', 'Minimal'] } },
      { type: 'say', start: 6.95, end: 8.75, p: { lines: ['Tu remplaces', '<em class="grad">le texte.</em>'], t0: .05, gap: .14 } },
      { type: 'pills', start: 8.75, end: 11.6, p: { items: [
        { tx: 'Word.', bg: '#b9dcff', bd: '#6cc4ff', y: 470, t: 0, r: -4, dx: -90 },
        { tx: 'Google Docs.', bg: '#a9f5d6', bd: '#4fd9a0', y: 720, t: .3, r: 3, dx: 0 },
        { tx: '30 min.', bg: '#ffd56b', bd: '#F5B82E', y: 980, t: 1.1, r: -3, dx: 40 } ] } },
      { type: 'end', start: 11.6, end: 15.2, p: { title: 'Pack CV modifiable<br>4 modèles + lettre', tag: 'Ton CV, prêt en <em class="grad">30 min.</em>', price: 'SUR ETSY · 6,90 €' } },
    ],
  },
  // ================= ETSY : Planner budget =================
  'etsy-budget': {
    duration: 14.6,
    voix: { a: 0.3, b: 3.55, c: 8.15, d: 12.35 },
    cuts: [3.35, 7.95, 11.45],
    scenes: [
      { type: 'count', start: 0, end: 3.35, p: { label: 'LE 15 DU MOIS', y: 760, from: 1800, to: 12, t0: .3, t1: 2.5, suffix: ' €', ease: 'io', hotFrom: .55, emoji: '💸', sub: 'Déjà <em class="grad">vide ?</em>', subT: 2.3 } },
      { type: 'bars', start: 3.35, end: 7.95, p: { kicker: 'LA MÉTHODE', heading: 'La règle <span class="grad">50 / 30 / 20</span>', top: 230, x0: 115, dx: 310, unit: 15,
        items: [{ pct: 50, label: 'Besoins', c: '#F5B82E', t: .2 }, { pct: 30, label: 'Envies', c: '#ff7a5c', t: 1.95 }, { pct: 20, label: 'Épargne', c: '#7ef0c0', t: 3.1 }] } },
      { type: 'fan', start: 7.95, end: 11.45, p: { kicker: 'PLANNER À IMPRIMER', heading: '15 pages <span class="grad">+ tableur</span>', top: 220, y: 600, w: 420, R: 900, spread: 15, spreadT: .5, t0: .05, gap: .1,
        images: ['etsy/planner-budget-6.jpg', 'etsy/planner-budget-8.jpg', 'etsy/planner-budget-1.jpg', 'etsy/planner-budget-12.jpg', 'etsy/planner-budget-3.jpg'] } },
      { type: 'end', start: 11.45, end: 14.6, p: { title: 'Planner budget<br>à imprimer + tableur', tag: 'Ton budget, <em class="grad">enfin.</em>', price: 'SUR ETSY · 5,90 €' } },
    ],
  },
  // ================= ETSY : Kit du revendeur =================
  'etsy-kit': {
    duration: 15.2,
    voix: { a: 0.3, b: 2.05, c: 4.6, d: 9.15, e: 12.5 },
    cuts: [1.9, 4.4, 8.95, 11.65],
    scenes: [
      { type: 'cloud', start: 0, end: 1.9, p: { seed: 9, n: 90, images: Array.from({ length: 11 }, (_, i) => `etsy/kit-revendeur-${i + 1}.jpg`), counts: [[0.05, 1], [.3, 1], [1.0, 24], [1.8, 47]],
        unit1: 'article', unit: 'articles', small: 'EN STOCK', word: { text: 'Vinted.', t: .55, y: 330 } } },
      { type: 'say', start: 1.9, end: 4.4, p: { lines: ['Tu gagnes', 'combien,', '<em class="grad">vraiment ?</em>'], t0: .1, gap: .16 } },
      { type: 'sheet', start: 4.4, end: 8.95, p: { kicker: 'LE TABLEUR', heading: 'Tu notes. <span class="grad">Il calcule.</span>', top: 230, y: 560, file: 'Suivi-revendeur.xlsx', empty: 2,
        cols: [{ h: 'Article', w: 330 }, { h: 'Achat', w: 130 }, { h: 'Vendu', w: 130 }, { h: 'Marge', w: 150, calc: 1, good: 1 }, { h: '×', w: 110, calc: 1 }, { h: 'Jours', w: 110, calc: 1 }],
        rows: [{ t: .6, calcT: 1.35, v: ["Veste Levi's", '4 €', '22 €', '+18 €', '×5,5', '7'] },
               { t: 1.7, calcT: 2.4, v: ['Air Max 90', '15 €', '42 €', '+27 €', '×2,8', '19'] },
               { t: 2.75, calcT: 3.4, v: ['Lot 3 pulls', '9 €', '30 €', '+21 €', '×3,3', '12'] }],
        badges: [{ t: 3.75, text: 'Marge : +66 €', x: 330, y: 1320, r: -4 }] } },
      { type: 'count', start: 8.95, end: 11.65, p: { label: 'TES VENTES DE L\'ANNÉE', y: 640, from: 0, to: 28, t0: .2, t1: 1.6, ease: 'out', hotFrom: .8, bar: { max: 32, mark: 30, label: '⚠️ SEUIL DU FISC : 30 VENTES', t: 1.2 } } },
      { type: 'end', start: 11.65, end: 15.2, p: { title: 'Kit du revendeur<br>tableur + carnet', tag: 'Revends, et <em class="grad">compte.</em>', price: 'SUR ETSY · 7,90 €' } },
    ],
  },
};
