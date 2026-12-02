// Les 3 icônes du logo « Le Filon » (SVG, viewBox 0 0 100 100)
const gold = '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#F5B82E"/><stop offset="1" stop-color="#D48A0C"/></linearGradient>';
module.exports = {
  // A : un filon d'or qui monte comme une courbe de croissance
  A: (bg = '#13343b') => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs>${gold}</defs>
    <rect width="100" height="100" rx="24" fill="${bg}"/>
    <path d="M18 74 L38 56 L50 64 L80 28" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M66 26 H82 V42" fill="none" stroke="url(#g)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="38" cy="56" r="3.2" fill="#fff" opacity=".9"/><circle cx="50" cy="64" r="3.2" fill="#fff" opacity=".9"/></svg>`,
  // B : une pépite d'or à facettes
  B: (bg = '#13343b') => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs>${gold}</defs>
    <rect width="100" height="100" rx="24" fill="${bg}"/>
    <polygon points="50,16 80,36 72,76 30,82 18,44" fill="url(#g)"/>
    <polygon points="50,16 56,44 18,44" fill="#fff" opacity=".35"/>
    <polygon points="56,44 80,36 72,76" fill="#000" opacity=".12"/>
    <polygon points="56,44 72,76 30,82" fill="#000" opacity=".05"/>
    <polyline points="50,16 56,44 80,36 M56,44 72,76 M56,44 30,82 M56,44 18,44" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/></svg>`,
  // C : la lettre F traversée par un filon d'or
  C: (bg = '#13343b') => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs>${gold}</defs>
    <rect width="100" height="100" rx="24" fill="${bg}"/>
    <path d="M32 20 H72 V34 H47 V45 H66 V59 H47 V80 H32 Z" fill="#fff"/>
    <path d="M14 70 L34 58 L44 63 L58 50 L70 54 L88 36" fill="none" stroke="url(#g)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
};
