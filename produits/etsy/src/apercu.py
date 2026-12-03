# Construit un PDF d'aperçu des 3 produits Etsy : python3 produits/etsy/src/apercu.py
# -> produits/etsy/Apercu-1-Pack-CV.pdf, Apercu-2-Planner-budget.pdf, Apercu-3-Kit-revendeur.pdf
import os, subprocess, tempfile, datetime, shutil, json
from openpyxl import load_workbook
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__))
ETSY = os.path.join(HERE, '..')
TMP = tempfile.mkdtemp()


def lo_pdf(files, out):
    subprocess.run(['soffice', '--headless', '--convert-to', out.split('.')[-1], '--outdir', os.path.dirname(out)] + files,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


# ---------- 1. tableurs remplis avec un exemple puis recalculés par LibreOffice
b = load_workbook(os.path.join(ETSY, 'planner-budget', 'Budget-tableur-Excel-Google-Sheets.xlsx'))
exemple = {'Janvier': (1800, 700, 420, 150), 'Février': (1800, 700, 380, 200), 'Mars': (1800, 700, 525, 200)}
for m, (rev, fix, var, ep) in exemple.items():
    ws = b[m]
    ws['C4'] = 1800; ws['D4'] = rev
    for r, v in [(13, 650), (14, 50)]:
        ws[f'C{r}'] = v; ws[f'D{r}'] = v
    ws['C28'] = 300; ws['D28'] = var - 175; ws['C30'] = 120; ws['D30'] = 85; ws['C29'] = 90; ws['D29'] = 90
    ws['C44'] = 200; ws['D44'] = ep
b['Mars']['C5'] = 100; b['Mars']['D5'] = 164
b.save(os.path.join(TMP, 'budget.xlsx'))
shutil.copy(os.path.join(ETSY, 'kit-revendeur', 'Suivi-revendeur-Excel-Google-Sheets.xlsx'), os.path.join(TMP, 'revendeur.xlsx'))
os.makedirs(os.path.join(TMP, 'calc'))
lo_pdf([os.path.join(TMP, 'budget.xlsx'), os.path.join(TMP, 'revendeur.xlsx')], os.path.join(TMP, 'calc', 'x.xlsx'))


def fmt(v, nf):
    if v is None or v == '':
        return ''
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.strftime('%d/%m/%Y')
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        if '€' in nf:
            s = f'{abs(v):,.2f}'.replace(',', ' ').replace('.', ',') + ' €'
            return ('-' if v < 0 else '') + s
        if '%' in nf:
            return f'{v * 100:.0f} %' if '0.0' not in nf else f'{v * 100:.1f} %'.replace('.', ',')
        if '×' in nf:
            return f'×{v:.1f}'.replace('.', ',')
        return f'{v:g}'
    return str(v)


def color(c, default):
    try:
        if c is not None and c.type == 'rgb' and c.rgb and c.rgb not in ('00000000',):
            return '#' + c.rgb[-6:]
    except Exception:
        pass
    return default


def render(path, sheet, rng, title, only=None):
    wb = load_workbook(path, data_only=True)
    ws = wb[sheet]
    from openpyxl.utils import range_boundaries, get_column_letter
    c1, r1, c2, r2 = range_boundaries(rng)
    from openpyxl.utils import column_index_from_string
    COLS = [column_index_from_string(x) for x in only] if only else list(range(c1, c2 + 1))
    widths = [(ws.column_dimensions[get_column_letter(c)].width or 9) * 7.2 for c in COLS]
    merged = {str(m).split(':')[0]: m for m in ws.merged_cells.ranges}
    skip = set()
    for m in ws.merged_cells.ranges:
        for row in ws.iter_rows(min_row=m.min_row, max_row=m.max_row, min_col=m.min_col, max_col=m.max_col):
            for c in row:
                if c.coordinate != m.start_cell.coordinate:
                    skip.add(c.coordinate)
    rows = []
    for r in range(r1, r2 + 1):
        tds = []
        for c in COLS:
            cell = ws.cell(r, c)
            if cell.coordinate in skip:
                continue
            st = []
            fg = cell.fill.fgColor if cell.fill and cell.fill.fill_type == 'solid' else None
            if fg is not None:
                st.append('background:' + color(fg, '#fff'))
            f = cell.font
            if f.bold: st.append('font-weight:700')
            if f.italic: st.append('font-style:italic')
            if f.size and f.size != 11: st.append(f'font-size:{f.size * 1.25:.0f}px')
            st.append('color:' + color(f.color, '#2a2f3a'))
            if cell.alignment and cell.alignment.horizontal == 'center': st.append('text-align:center')
            if cell.alignment and cell.alignment.wrap_text and cell.font.bold: st.append('white-space:normal;line-height:1.15')
            if cell.border and cell.border.bottom and cell.border.bottom.style: st.append('border-bottom:1px solid #e2dccf')
            v = fmt(cell.value, cell.number_format or '')
            if isinstance(cell.value, (int, float)) and cell.value < 0 and '€' in (cell.number_format or ''): st.append('color:#c0392b;font-weight:700')
            span = ''
            if cell.coordinate in merged:
                m = merged[cell.coordinate]; span = f' colspan="{m.max_col - m.min_col + 1}"'
            tds.append(f'<td{span} style="{";".join(st)}">{v}</td>')
        h = ws.row_dimensions[r].height
        rows.append(f'<tr style="height:{(h or 18) * 1.3:.0f}px">' + ''.join(tds) + '</tr>')
    cols = ''.join(f'<col style="width:{w:.0f}px">' for w in widths)
    return title, f'<table class="xl" style="width:{sum(widths):.0f}px"><colgroup>{cols}</colgroup>{"".join(rows)}</table>', sum(widths)


calc = os.path.join(TMP, 'calc')
sheets = {
    'budget': [render(os.path.join(calc, 'budget.xlsx'), "Mode d'emploi", 'B2:B21', "Onglet « Mode d'emploi »"),
               render(os.path.join(calc, 'budget.xlsx'), 'Mars', 'B1:I50', 'Onglet « Mars » (rempli avec un exemple)'),
               render(os.path.join(calc, 'budget.xlsx'), 'Année', 'B1:F18', 'Onglet « Année » (+ un graphique dans Excel / Sheets)')],
    'kit': [render(os.path.join(calc, 'revendeur.xlsx'), 'Stock', 'A1:P12', 'Onglet « Stock » · partie gauche (3 articles d\'exemple, 500 lignes prêtes)', list('ABCDEFGHI')),
            render(os.path.join(calc, 'revendeur.xlsx'), 'Stock', 'A1:P12', 'Onglet « Stock » · partie droite (colonnes calculées en gris)', list('ABJKLMNOP')),
            render(os.path.join(calc, 'revendeur.xlsx'), 'Tableau de bord', 'B1:J23', 'Onglet « Tableau de bord » (+ un graphique dans Excel / Sheets)'),
            render(os.path.join(calc, 'revendeur.xlsx'), 'Sources', 'B1:G13', 'Onglet « Sources »'),
            render(os.path.join(calc, 'revendeur.xlsx'), 'Calculateur', 'B1:C12', 'Onglet « Calculateur »')],
}

# ---------- 2. pages HTML (couverture, intercalaires, tableurs) -> PDF via Playwright
font = lambda w: 'file://' + os.path.join(ETSY, '..', 'videos', 'ebooks', 'fonts', w)
img = lambda p: 'file://' + os.path.abspath(p)
CSS = f"""
@font-face{{font-family:G;font-weight:400;src:url({font('geist-sans-latin-400-normal.woff2')})}}
@font-face{{font-family:G;font-weight:700;src:url({font('geist-sans-latin-700-normal.woff2')})}}
@font-face{{font-family:S;font-style:italic;src:url({font('instrument-serif-latin-400-italic.woff2')})}}
@font-face{{font-family:S;font-style:normal;src:url({font('instrument-serif-latin-400-normal.woff2')})}}
@page{{size:A4;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:G;color:#13343b;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;padding:18mm 16mm}}
h1{{font-family:S;font-weight:400;font-size:46pt;line-height:1.02}} h1 em{{font-style:italic;color:#D48A0C}}
h2{{font-family:S;font-weight:400;font-size:30pt;line-height:1.05;margin:2mm 0 4mm}} h2 em{{font-style:italic}}
.k{{font-size:8.5pt;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:#D48A0C}}
.xl{{border-collapse:collapse;font-size:10px;table-layout:fixed;background:#fff}} .xl td{{padding:2px 5px;white-space:nowrap;overflow:visible}}
.win{{border:1px solid #dde0e5;border-radius:3mm;overflow:hidden;box-shadow:0 2mm 6mm rgba(0,0,0,.08);margin-top:4mm;transform-origin:top left}}
.bar{{background:#eef0f3;padding:2mm 3mm;font-size:8pt;color:#666}}
li{{margin-bottom:1.6mm}}
"""
prods = [
    ('cv', 'Pack CV modifiable', '6,90 €', '#f4f1ea', '#13343b', '#D48A0C', 'cv-1.jpg',
     ['4 modèles de CV en .docx (Word, Google Docs, Pages)', '1 lettre de motivation assortie', 'Mode d\'emploi PDF de 6 pages'],
     'Pages suivantes : les 4 CV, la lettre, puis le mode d\'emploi.'),
    ('budget', 'Planner budget', '5,90 €', '#f6f1e7', '#1f3d36', '#c9892b', 'budget-1.jpg',
     ['Planner PDF de 15 pages à imprimer, non daté', 'Tableur Excel / Google Sheets qui calcule tout seul'],
     'Pages suivantes : les 15 pages du planner, puis le tableur.'),
    ('kit', 'Kit du revendeur Vinted', '7,90 €', '#13343b', '#f4f1ea', '#ff6b4a', 'kit-1.jpg',
     ['Tableur de suivi Excel / Google Sheets (500 lignes)', 'Carnet PDF de 11 pages à imprimer'],
     'Pages suivantes : le carnet, puis le tableur.'),
]
pages = {}
pages['cover'] = f"""<div class="p" style="background:#f4f1ea;padding:26mm 20mm">
<div class="k">Le Filon · boutique Etsy</div><h1 style="margin:8mm 0 6mm">Aperçu des<br><em>3 produits</em></h1>
<p style="font-size:12.5pt;color:#555c6a;max-width:150mm">Ce document te montre tout ce que l'acheteur reçoit, page par page. Les fichiers à téléverser sur Etsy sont dans <b>produits/etsy/a-televerser/</b>.</p>
{''.join(f'<div style="display:flex;gap:6mm;align-items:center;margin-top:9mm"><img src="{img(os.path.join(ETSY, "images-etsy", p[6]))}" style="width:78mm;border-radius:2mm;box-shadow:0 2mm 6mm rgba(0,0,0,.12)"><div><div style="font-family:S;font-size:22pt">{p[1]}</div><div style="font-weight:700;color:{p[5] if p[0] != "kit" else "#ff6b4a"};font-size:13pt;margin-top:1mm">{p[2]}</div></div></div>' for p in prods)}
</div>"""
for key, name, price, bg, fg, acc, hero, items, nxt in prods:
    pages[key] = f"""<div class="p" style="background:{bg};color:{fg};padding:24mm 18mm">
<div class="k" style="color:{acc}">Produit {['cv', 'budget', 'kit'].index(key) + 1} / 3 · {price}</div><h2 style="font-size:40pt;color:{fg}">{name}</h2>
<img src="{img(os.path.join(ETSY, 'images-etsy', hero))}" style="width:100%;border-radius:3mm;margin:4mm 0 8mm;box-shadow:0 3mm 10mm rgba(0,0,0,.18)">
<div style="font-weight:700;font-size:12pt;margin-bottom:3mm">L'acheteur reçoit :</div><ul style="font-size:12pt;margin-left:6mm">{''.join(f'<li>{i}</li>' for i in items)}</ul>
<p style="margin-top:8mm;font-size:10.5pt;opacity:.75">{nxt}</p></div>"""
for key, lst in sheets.items():
    html = ''
    for title, tab, w in lst:
        scale = min(1.0, (178 * 3.78) / w)
        rot = ''
        html += f"""<div class="p"><div class="k">Le tableur · aperçu</div><h2 style="max-width:140mm">{title}</h2>
<div class="win" style="width:{w}px;transform:scale({scale:.3f});{rot}"><div class="bar">● ● ●  &nbsp; {'Budget-tableur-Excel-Google-Sheets.xlsx' if key == 'budget' else 'Suivi-revendeur-Excel-Google-Sheets.xlsx'}</div>{tab}</div></div>"""
    pages[key + '-xl'] = html

out_parts = {}
for k, body in pages.items():
    f = os.path.join(TMP, k + '.html')
    open(f, 'w').write(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
    out_parts[k] = os.path.join(TMP, k + '.pdf')
js = """const { chromium } = require('playwright'); const jobs = %s;
(async () => { const b = await chromium.launch(); const p = await b.newPage();
for (const [h, o] of jobs) { await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready); await p.pdf({ path: o, format: 'A4', printBackground: true, preferCSSPageSize: true }); }
await b.close(); })();""" % json.dumps([[os.path.join(TMP, k + '.html'), v] for k, v in out_parts.items()])
open(os.path.join(TMP, 'print.js'), 'w').write(js)
subprocess.run(['node', os.path.join(TMP, 'print.js')], check=True, cwd=HERE)

# ---------- 3. assemblage
cvpdf = os.path.join(TMP, 'cvpdf'); os.makedirs(cvpdf)
lo_pdf(sorted(os.path.join(ETSY, 'pack-cv', f) for f in os.listdir(os.path.join(ETSY, 'pack-cv')) if f.endswith('.docx')), os.path.join(cvpdf, 'x.pdf'))
groupes = {
    'Apercu-1-Pack-CV.pdf': [out_parts['cv']] + [os.path.join(cvpdf, f) for f in sorted(os.listdir(cvpdf))] + [os.path.join(ETSY, 'pack-cv', 'Mode-d-emploi-et-conseils-CV.pdf')],
    'Apercu-2-Planner-budget.pdf': [out_parts['budget'], os.path.join(ETSY, 'planner-budget', 'Planner-Budget-a-imprimer.pdf'), out_parts['budget-xl']],
    'Apercu-3-Kit-revendeur.pdf': [out_parts['kit'], os.path.join(ETSY, 'kit-revendeur', 'Carnet-du-revendeur-a-imprimer.pdf'), out_parts['kit-xl']],
}
for nom, fichiers in groupes.items():
    w = PdfWriter()
    for f in fichiers:
        for p in PdfReader(f).pages:
            w.add_page(p)
    dest = os.path.join(ETSY, nom)
    w.write(dest)
    print('OK', nom, len(w.pages), 'pages')
shutil.rmtree(TMP)
