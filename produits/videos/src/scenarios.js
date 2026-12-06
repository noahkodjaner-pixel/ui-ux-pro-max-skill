// Scénarios des vidéos motion design (format TikTok 1080x1920)
const logo = `<svg viewBox="0 0 100 100" width="230" height="230"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F5B82E"/><stop offset="1" stop-color="#D48A0C"/></linearGradient></defs><rect width="100" height="100" rx="24" fill="#15183a"/><path d="M18 74 L38 56 L50 64 L80 28" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M66 26 H82 V42" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="38" cy="56" r="3.2" fill="#fff" opacity=".9"/><circle cx="50" cy="64" r="3.2" fill="#fff" opacity=".9"/></svg>`;
const cta = (start, end, line) => ({ start, end, last: true, html: `
  <div class="el" data-in="pop">${logo}</div><div class="gap-s"></div>
  <div class="el t-l" data-in="up" data-d=".25">Le Filon</div><div class="gap"></div>
  <div class="el t-m" data-in="up" data-d=".5">${line}</div><div class="gap"></div>
  <div class="el chip gold-bg" data-in="pop" data-d=".9" data-pulse="1">📌 Lien en bio</div>` });

module.exports = {
  'vinted-regle-x3': { duration: 19, scenes: [
    { start: 0, end: 3.2, html: `
      <div class="el chip" data-in="pop">ACHAT-REVENTE</div><div class="gap"></div>
      <div class="el t-xl" data-in="up" data-d=".2">Tu veux revendre sur Vinted ?</div><div class="gap"></div>
      <div class="el t-m gold" data-in="up" data-d=".9">Écoute bien 👇</div>` },
    { start: 3.2, end: 6.4, html: `
      <div class="el t-l" data-in="left">La règle que</div>
      <div class="el t-l" data-in="right" data-d=".2">personne te dit</div><div class="gap"></div>
      <div class="el" data-in="pop" data-d=".6" style="font-size:180px">🤫</div>` },
    { start: 6.4, end: 11.4, html: `
      <div class="el card" data-in="up">
        <div class="t-s">Prix d'achat</div>
        <div class="t-l el" data-in="fade" data-count="0,8"><b>0</b> €</div>
      </div><div class="gap"></div>
      <div class="el card" data-in="up" data-d=".9">
        <div class="t-s">Prix de revente minimum</div>
        <div class="t-l gold el" data-in="fade" data-d="1" data-dur="1.3" data-count="8,24"><b>8</b> €</div>
      </div><div class="gap"></div>
      <div class="el t-xl gold-grad" data-in="zoom" data-d="2.4" data-dur=".5" style="font-size:220px">×3</div>` },
    { start: 11.4, end: 15, html: `
      <div class="el t-m" data-in="up">Pourquoi ? Parce qu'il y a</div><div class="gap"></div>
      <div class="el t-m gold" data-in="left" data-d=".4">la négociation</div><div class="gap-s"></div>
      <div class="el t-m gold" data-in="right" data-d=".7">les invendus</div><div class="gap-s"></div>
      <div class="el t-m gold" data-in="left" data-d="1">et ton temps ⏱️</div><div class="gap"></div>
      <div class="el t-l" data-in="pop" data-d="1.7">Pas cher ≠ rentable ❌</div>` },
    cta(15, 19, 'La méthode complète<br>pour bien démarrer'),
  ]},
  'cv-3-erreurs': { duration: 21, scenes: [
    { start: 0, end: 3.2, html: `
      <div class="el" data-in="pop" style="font-size:150px">🚨</div><div class="gap-s"></div>
      <div class="el t-xl" data-in="up" data-d=".2"><span class="gold">3 erreurs</span> qui tuent ton CV</div><div class="gap"></div>
      <div class="el t-m" data-in="up" data-d=".8">La n°3, tout le monde la fait</div>` },
    ...[
      ['1', 'Juste « CV » en titre', 'Le poste que tu vises'],
      ['2', '« Dynamique et motivé »', 'Une preuve avec un chiffre'],
      ['3', 'Le même CV partout', 'Les mots-clés de l\'annonce'],
    ].map(([n, bad, good], i) => ({ start: 3.2 + i * 4, end: 7.2 + i * 4, html: `
      <div class="el chip" data-in="pop">ERREUR N°${n}</div><div class="gap"></div>
      <div class="el card" data-in="up" data-d=".2">
        <div class="t-s bad">❌ Ce que tu fais</div><div class="gap-s"></div>
        <div class="t-m"><span class="el strike" data-in="fade" data-d=".3">${bad}</span></div>
      </div><div class="gap"></div>
      <div class="el card" data-in="up" data-d="1.3">
        <div class="t-s good">✅ Ce qu'il faut faire</div><div class="gap-s"></div>
        <div class="t-m">${good}</div>
      </div>` })),
    cta(15.2, 21, 'Guide + 2 modèles de CV<br>prêts à remplir'),
  ]},
};
