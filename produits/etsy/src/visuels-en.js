// English Etsy listing images (2400x1800): node produits/etsy/src/visuels-en.js
// Needs SHOTS=folder with page PNGs (node build.js resume-guide-en.html budget-planner-en.html reseller-kit-en.html with SHOTS) and src/apercus-en/
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const SHOTS = process.env.SHOTS;
const OUT = path.join(__dirname, '..', 'en', 'images-etsy'); fs.mkdirSync(OUT, { recursive: true });
const img = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
const page = (n, i) => img(path.join(SHOTS, `${n}-${i}.png`));
const cv = n => img(path.join(__dirname, 'apercus-en', n + '.png'));
const font = w => 'data:font/woff2;base64,' + fs.readFileSync(path.join(__dirname, '../../videos/ebooks/fonts', w)).toString('base64');
const CSS = `
@font-face{font-family:G;font-weight:400;src:url(${font('geist-sans-latin-400-normal.woff2')})}
@font-face{font-family:G;font-weight:500;src:url(${font('geist-sans-latin-500-normal.woff2')})}
@font-face{font-family:G;font-weight:700;src:url(${font('geist-sans-latin-700-normal.woff2')})}
@font-face{font-family:G;font-weight:800;src:url(${font('geist-sans-latin-800-normal.woff2')})}
@font-face{font-family:S;font-style:italic;src:url(${font('instrument-serif-latin-400-italic.woff2')})}
@font-face{font-family:S;font-style:normal;src:url(${font('instrument-serif-latin-400-normal.woff2')})}
*{margin:0;padding:0;box-sizing:border-box}
body{width:2400px;height:1800px;overflow:hidden;font-family:G;position:relative}
.sheet{position:absolute;border-radius:10px;box-shadow:0 40px 90px rgba(0,0,0,.28),0 6px 16px rgba(0,0,0,.12);background:#fff}
h1{font-family:S;font-weight:400;letter-spacing:-2px;line-height:.95}
h1 em{font-style:italic}
.badge{display:inline-block;font-weight:800;font-size:34px;letter-spacing:3px;text-transform:uppercase;padding:16px 30px;border-radius:60px}
.chip{display:inline-flex;align-items:center;gap:14px;font-weight:700;font-size:38px;padding:18px 32px;border-radius:60px;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.brand{position:absolute;bottom:56px;font-weight:800;letter-spacing:8px;font-size:30px}
`;
const html = (bg, body, color = '#13343b') => `<html><head><meta charset="utf-8"><style>${CSS}</style></head><body style="background:${bg};color:${color}">${body}</body></html>`;

// faux écran de tableur fidèle aux fichiers fournis
function tableur({ title, cols, widths, rows, tabs, active, main, acc, w = 1500, hl = [] }) {
  const L = 'ABCDEFGHIJKLMNOP';
  const head = `<tr><td class="rn"></td>${cols.map((c, i) => `<td class="cl">${L[i]}</td>`).join('')}</tr>`;
  const th = `<tr><td class="rn">3</td>${cols.map((c, i) => `<td class="th" style="width:${widths[i]}px">${c}</td>`).join('')}</tr>`;
  const body = rows.map((r, j) => `<tr><td class="rn">${4 + j}</td>${r.map((v, i) => `<td class="${hl.includes(i) ? 'calc' : ''}">${v ?? ''}</td>`).join('')}</tr>`).join('');
  return `<div style="width:${w}px;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.3)">
  <div style="height:64px;background:#eef0f3;display:flex;align-items:center;gap:12px;padding:0 24px"><i style="width:18px;height:18px;border-radius:50%;background:#ff5f57"></i><i style="width:18px;height:18px;border-radius:50%;background:#febc2e"></i><i style="width:18px;height:18px;border-radius:50%;background:#28c840"></i><span style="margin-left:20px;font-size:24px;color:#555">${title}</span></div>
  <style>.tb{border-collapse:collapse;font-size:22px;width:100%}.tb td{border:1px solid #e4e6ea;padding:10px 12px;height:74px;font-size:27px;white-space:nowrap;color:#2a2f3a}.tb .rn,.tb .cl{background:#f5f6f8;color:#9aa0aa;text-align:center;font-size:18px;height:34px;padding:4px}.tb .rn{width:44px}.tb .th{background:${main};color:#fff;font-weight:700;font-size:23px;height:80px;white-space:normal;line-height:1.15}.tb .calc{background:#f4f1ea;text-align:center;font-weight:700;color:${main}}</style>
  <table class="tb">${head}<tr><td class="rn">1</td><td colspan="${cols.length}" style="font-weight:800;font-size:34px;color:${main};border-color:transparent">${title.split(' — ')[1] || ''}</td></tr>${th}${body}</table>
  <div style="display:flex;gap:4px;background:#f5f6f8;padding:10px 20px">${tabs.map(t => `<span style="font-size:20px;padding:8px 18px;border-radius:8px;${t === active ? `background:#fff;color:${main};font-weight:700;box-shadow:0 2px 6px rgba(0,0,0,.1)` : 'color:#888'}">${t}</span>`).join('')}</div></div>`;
}

const IMAGES = {
  // ===================================================== PACK CV
  'cv-1': () => html('#f4f1ea', `
    <div style="position:absolute;left:150px;top:320px;width:900px">
      <span class="badge" style="background:#13343b;color:#F5B82E">Word · Google Docs</span>
      <h1 style="font-size:180px;margin:50px 0 40px;color:#13343b">Resume<br><em style="color:#D48A0C">templates</em></h1>
      <div style="font-size:52px;line-height:1.35;color:#3a4150;font-weight:500">4 editable resumes<br>+ matching cover letter<br>+ step-by-step guide</div>
      <div style="margin-top:230px;display:flex;gap:20px;flex-wrap:wrap"><span class="chip">📄 US Letter + A4</span><span class="chip">⚡ Instant download</span></div>
    </div>
    <img class="sheet" src="${cv('Resume-2-Classic')}" style="width:600px;left:1080px;top:500px;transform:rotate(-7deg)">
    <img class="sheet" src="${cv('Resume-3-Student-First-Job')}" style="width:600px;left:1660px;top:520px;transform:rotate(6deg)">
    <img class="sheet" src="${cv('Resume-1-Modern')}" style="width:700px;left:1300px;top:400px;transform:rotate(-1deg);z-index:3">
    <div class="brand" style="left:150px">LE FILON</div>`),
  'cv-2': () => html('#13343b', `
    <div style="position:absolute;top:110px;left:0;right:0;text-align:center;color:#f4f1ea">
      <h1 style="font-size:130px">5 files, <em style="color:#F5B82E">100% editable</em></h1>
      <div style="font-size:46px;opacity:.8;margin-top:24px">Replace the sample text with yours, export to PDF, apply.</div></div>
    ${['Resume-1-Modern', 'Resume-2-Classic', 'Resume-3-Student-First-Job', 'Resume-4-Minimal', 'Cover-Letter'].map((n, i) => `
      <div style="position:absolute;left:${110 + i * 446}px;top:470px;width:400px;text-align:center;color:#f4f1ea">
        <img src="${cv(n)}" style="width:400px;border-radius:8px;box-shadow:0 30px 60px rgba(0,0,0,.4)">
        <div style="font-size:40px;font-weight:700;margin-top:34px">${['Modern', 'Classic', 'Student', 'Minimal', 'Cover letter'][i]}</div>
        <div style="font-size:28px;opacity:.7;margin-top:8px">${['Retail, service, admin', 'Accounting, banking', 'Part-time, internship', 'Manager, digital, tech', 'Matches the resume'][i]}</div></div>`).join('')}`, '#f4f1ea'),
  'cv-3': () => html('#f4f1ea', `
    <img class="sheet" src="${cv('Resume-1-Modern')}" style="width:1060px;left:670px;top:110px">
    ${[['✏️', 'Everything is editable', 180, 300], ['🌎', 'US Letter + A4 sizes', 180, 620], ['🤖', 'ATS-friendly real text', 1800, 520], ['🎨', 'Change the colors', 1800, 840], ['📄', 'Fits on one page', 180, 940], ['⏱️', 'Ready in 30 min', 1800, 1160]].map(([e, t, x, y]) => `
      <div style="position:absolute;left:${x}px;top:${y}px;width:440px;background:#fff;border-radius:28px;padding:30px 34px;box-shadow:0 20px 50px rgba(19,52,59,.15)">
        <div style="font-size:60px">${e}</div><div style="font-size:40px;font-weight:700;color:#13343b;margin-top:10px;line-height:1.15">${t}</div></div>`).join('')}`),
  'cv-4': () => html('#f4f1ea', `
    <div style="position:absolute;left:150px;top:150px;width:1000px">
      <h1 style="font-size:130px;color:#13343b">What you <em style="color:#D48A0C">get</em></h1>
      <div style="margin-top:60px;font-size:44px;line-height:1.9;color:#2a2f3a">
        <b style="color:#D48A0C">✓</b> Modern resume · .docx<br><b style="color:#D48A0C">✓</b> Classic resume · .docx<br><b style="color:#D48A0C">✓</b> Student / first job resume · .docx<br><b style="color:#D48A0C">✓</b> Minimal resume · .docx<br><b style="color:#D48A0C">✓</b> Cover letter · .docx<br><b style="color:#D48A0C">✓</b> 6-page PDF guide: tips, email, follow-up</div>
      <div style="margin-top:56px;font-size:34px;color:#6b7280;font-weight:500">Opens in Word · Google Docs (free) · Pages · LibreOffice</div></div>
    <img class="sheet" src="${page('resume-guide-en', 4)}" style="width:620px;left:1250px;top:330px;transform:rotate(-5deg)">
    <img class="sheet" src="${page('resume-guide-en', 1)}" style="width:660px;left:1600px;top:220px;transform:rotate(4deg)">
    <div class="brand" style="left:150px;color:#13343b">LE FILON</div>`),

  // ===================================================== PLANNER BUDGET
  'budget-1': () => html('#f6f1e7', `
    <div style="position:absolute;left:150px;top:320px;width:950px">
      <span class="badge" style="background:#1f3d36;color:#f6f1e7">Printable · undated</span>
      <h1 style="font-size:180px;margin:50px 0 40px;color:#1f3d36">Budget<br><em style="color:#c9892b">planner</em></h1>
      <div style="font-size:52px;line-height:1.35;color:#3a4150;font-weight:500">15 printable pages<br>+ spreadsheet that does the math</div>
      <div style="margin-top:230px;display:flex;gap:20px;flex-wrap:wrap"><span class="chip">🖨️ A4 & Letter</span><span class="chip">📱 GoodNotes</span><span class="chip">📊 Excel / Sheets</span></div>
    </div>
    <img class="sheet" src="${page('budget-planner-en', 6)}" style="width:600px;left:1080px;top:520px;transform:rotate(-8deg)">
    <img class="sheet" src="${page('budget-planner-en', 8)}" style="width:600px;left:1660px;top:540px;transform:rotate(7deg)">
    <img class="sheet" src="${page('budget-planner-en', 1)}" style="width:700px;left:1300px;top:400px;transform:rotate(-1deg);z-index:3">
    <div class="brand" style="left:150px;color:#1f3d36">LE FILON</div>`),
  'budget-2': () => html('#1f3d36', `
    <div style="position:absolute;top:80px;left:0;right:0;text-align:center;color:#f6f1e7"><h1 style="font-size:120px">15 pages to <em style="color:#c9892b">take control</em></h1></div>
    ${Array.from({ length: 15 }, (_, i) => `<img src="${page('budget-planner-en', i + 1)}" style="position:absolute;width:330px;left:${210 + (i % 5) * 410}px;top:${300 + Math.floor(i / 5) * 490}px;border-radius:6px;box-shadow:0 20px 40px rgba(0,0,0,.35)">`).join('')}`, '#f6f1e7'),
  'budget-3': () => html('#f6f1e7', `
    <img class="sheet" src="${page('budget-planner-en', 3)}" style="width:900px;left:240px;top:140px;transform:rotate(-2deg)">
    <img class="sheet" src="${page('budget-planner-en', 12)}" style="width:900px;left:1260px;top:160px;transform:rotate(2deg)">
    <div style="position:absolute;left:0;right:0;bottom:70px;text-align:center"><span class="chip" style="font-size:44px">The 50/30/20 rule explained + the 52-week challenge ($1,378)</span></div>`),
  'budget-4': () => html('#f6f1e7', `
    <div style="position:absolute;left:150px;top:320px;width:700px">
      <span class="badge" style="background:#c9892b;color:#fff">Bonus included</span>
      <h1 style="font-size:130px;margin:50px 0 40px;color:#1f3d36">The spreadsheet<br><em style="color:#c9892b">does the math</em></h1>
      <div style="font-size:42px;line-height:1.5;color:#3a4150">12 months, totals, differences, 50/30/20 rule and a yearly chart.<br><br>Excel, Google Sheets or LibreOffice.</div></div>
    <div style="position:absolute;left:880px;top:430px">${tableur({ title: 'Budget-Spreadsheet.xlsx — Budget · March', main: '#1f3d36', acc: '#c9892b', w: 1420,
      cols: ['INCOME', 'Planned', 'Actual', 'Difference'], widths: [470, 280, 280, 280], hl: [3],
      rows: [['Take-home pay', '$3,000.00', '$3,000.00', '$0.00'], ['Side hustle / resale', '$150.00', '$214.00', '$64.00'], ['<b>Total</b>', '<b>$3,150.00</b>', '<b>$3,214.00</b>', '$64.00'],
        ['<b style="color:#1f3d36">VARIABLE SPENDING</b>', '', '', ''], ['Groceries', '$450.00', '$500.00', '<span style="color:#c0392b">-$50.00</span>'], ['Eating out', '$180.00', '$145.00', '$35.00'], ['Gas', '$140.00', '$140.00', '$0.00']],
      tabs: ['How to use', 'Year', 'January', 'February', 'March', 'April', 'May', '…'], active: 'March' })}</div>`),

  // ===================================================== KIT REVENDEUR
  'kit-1': () => html('#13343b', `
    <div style="position:absolute;left:150px;top:320px;width:900px;color:#f4f1ea">
      <span class="badge" style="background:#ff6b4a;color:#fff">eBay · Poshmark · Depop</span>
      <h1 style="font-size:170px;margin:50px 0 40px">Reseller<br><em style="color:#F5B82E">tracker</em></h1>
      <div style="font-size:50px;line-height:1.35;opacity:.9;font-weight:500">Inventory spreadsheet that<br>calculates your profit + logbook</div>
      <div style="margin-top:230px;display:flex;gap:20px;flex-wrap:wrap"><span class="chip" style="color:#13343b">📊 Excel / Sheets</span><span class="chip" style="color:#13343b">🖨️ 11-page logbook</span></div></div>
    <img class="sheet" src="${page('reseller-kit-en', 3)}" style="width:580px;left:1640px;top:600px;transform:rotate(8deg)">
    <img class="sheet" src="${page('reseller-kit-en', 1)}" style="width:660px;left:1160px;top:470px;transform:rotate(-6deg);z-index:2">
    <div style="position:absolute;left:1350px;top:1350px;z-index:3;transform:rotate(-2deg)"><span class="chip" style="font-size:52px;color:#13343b">Profit <b style="color:#1e8449">+$27</b> · <b style="color:#ff6b4a">×2.8</b></span></div>
    <div class="brand" style="left:150px;color:#f4f1ea;opacity:.7">LE FILON</div>`, '#f4f1ea'),
  'kit-2': () => html('#f4f1ea', `
    <div style="position:absolute;top:200px;left:0;right:0;text-align:center"><h1 style="font-size:120px;color:#13343b">You log it. <em style="color:#ff6b4a">It does the math.</em></h1>
      <div style="font-size:42px;color:#555c6a;margin-top:130px">Profit, multiplier and days to sell, calculated automatically for every item.</div></div>
    <div style="position:absolute;left:150px;top:600px">${tableur({ title: 'Reseller-Tracker.xlsx — My inventory', main: '#13343b', acc: '#ff6b4a', w: 2100,
      cols: ['#', 'Item', 'Source', 'Purchase date', 'Price paid', 'Fees', 'Status', 'Sold for', 'Profit', 'Multiplier', 'Days'], widths: [60, 380, 190, 180, 150, 110, 170, 150, 150, 170, 100], hl: [8, 9, 10],
      rows: [['1', "Levi's denim trucker jacket", 'Garage sale', '03/08/2026', '$4.00', '$0.00', '<span style="background:#D7F5E6;padding:4px 10px;border-radius:6px">Sold</span>', '$22.00', '$18.00', '<span style="color:#1e8449">×5.5</span>', '7'],
        ['2', 'Nike Air Max 90 sneakers', 'Thrift store', '03/10/2026', '$12.00', '$3.00', '<span style="background:#D7F5E6;padding:4px 10px;border-radius:6px">Sold</span>', '$42.00', '$27.00', '×2.8', '19'],
        ['3', 'Bundle of 3 wool sweaters', 'Bundle / lot', '03/22/2026', '$9.00', '$0.00', '<span style="background:#DCEBFF;padding:4px 10px;border-radius:6px">Listed</span>', '', '', '', ''],
        ['4', '', '', '', '', '', '', '', '', '', '']],
      tabs: ['How to use', 'Dashboard', 'Sources', 'Calculator', 'Inventory'], active: 'Inventory' })}</div>
    <div style="position:absolute;left:0;right:0;bottom:70px;text-align:center;display:flex;gap:24px;justify-content:center"><span class="chip">📈 Monthly dashboard</span><span class="chip">📍 Best sources</span><span class="chip">⚠️ Tax threshold alert</span></div>`),
  'kit-3': () => html('#13343b', `
    <div style="position:absolute;top:80px;left:0;right:0;text-align:center;color:#f4f1ea"><h1 style="font-size:120px">+ the printable <em style="color:#F5B82E">logbook</em></h1></div>
    ${[1, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((n, i) => `<img src="${page('reseller-kit-en', n)}" style="position:absolute;width:330px;left:${210 + (i % 5) * 410}px;top:${330 + Math.floor(i / 5) * 620}px;border-radius:6px;box-shadow:0 20px 40px rgba(0,0,0,.4)">`).join('')}`, '#f4f1ea'),
  'kit-4': () => html('#f4f1ea', `
    <img class="sheet" src="${page('reseller-kit-en', 4)}" style="width:900px;left:240px;top:140px;transform:rotate(-2deg)">
    <img class="sheet" src="${page('reseller-kit-en', 7)}" style="width:900px;left:1260px;top:160px;transform:rotate(2deg)">
    <div style="position:absolute;left:0;right:0;bottom:70px;text-align:center"><span class="chip" style="font-size:44px">Checklists: what to buy · listings that sell · the ×3 rule</span></div>`),
};

(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2400, height: 1800 } });
  const only = process.argv.slice(2);
  for (const [k, f] of Object.entries(IMAGES)) {
    if (only.length && !only.includes(k)) continue;
    await p.setContent(f()); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(OUT, k + '.jpg'), type: 'jpeg', quality: 90 });
    console.log('OK', k);
  }
  await b.close();
})();
