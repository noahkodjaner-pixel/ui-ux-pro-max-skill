# Génère les 4 modèles de CV + la lettre en .docx (Word / Google Docs / LibreOffice).
# python3 produits/etsy/src/cv_docx.py  -> produits/etsy/pack-cv/*.docx
import os
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join(os.path.dirname(__file__), '..', 'pack-cv')
os.makedirs(OUT, exist_ok=True)
FONT = 'Calibri'
SC = 1.0  # échelle des tailles/espacements, réglée par modèle


def rgb(h):
    return RGBColor.from_string(h.lstrip('#').upper())


def new_doc(margins=(14, 14, 14, 14)):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Mm(210), Mm(297)
    s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = [Mm(m) for m in margins]
    s.header_distance = s.footer_distance = Mm(0)
    st = d.styles['Normal']
    st.font.name = FONT
    st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    st.element.rPr.rFonts.set(qn('w:hAnsi'), FONT)
    st.element.rPr.rFonts.set(qn('w:cs'), FONT)
    pf = st.paragraph_format
    pf.space_before, pf.space_after, pf.line_spacing = Pt(0), Pt(0), 1.1
    # le document commence par un paragraphe vide : on le réutilise comme « fin » minuscule
    return d


def shade(cell, h):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), h.lstrip('#'))
    tcPr.append(shd)


def no_borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'nil'); b.append(x)
    tblPr.append(b)


def cell_pad(cell, top=0, bottom=0, left=0, right=0):
    tcPr = cell._tc.get_or_add_tcPr()
    m = OxmlElement('w:tcMar')
    for k, v in (('top', top), ('bottom', bottom), ('left', left), ('right', right)):
        x = OxmlElement('w:' + k); x.set(qn('w:w'), str(int(v * 56.7))); x.set(qn('w:type'), 'dxa'); m.append(x)
    tcPr.append(m)


def table(container, widths_mm, rows=1):
    t = container.add_table(rows=rows, cols=len(widths_mm))
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = False
    no_borders(t)
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    ind = OxmlElement('w:tblInd'); ind.set(qn('w:w'), '0'); ind.set(qn('w:type'), 'dxa'); tblPr.append(ind)
    cm = OxmlElement('w:tblCellMar')
    for k in ('left', 'right'):
        x = OxmlElement('w:' + k); x.set(qn('w:w'), '0'); x.set(qn('w:type'), 'dxa'); cm.append(x)
    tblPr.append(cm)
    for r in t.rows:
        for i, w in enumerate(widths_mm):
            r.cells[i].width = Mm(w)
    for i, col in enumerate(t.columns):
        col.width = Mm(widths_mm[i])
    return t


def bottom_rule(p, color, sz=8, space=2):
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement('w:pBdr')
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), str(sz)); b.set(qn('w:space'), str(space)); b.set(qn('w:color'), color.lstrip('#'))
    bd.append(b); pPr.append(bd)


def P(container, text='', size=10, bold=False, color='#2a2f3a', align=None, before=0, after=0, italic=False,
      caps=False, spacing=None, font=None, first=None, line=None):
    """Paragraphe. **gras** dans le texte est géré. Si first=True, réutilise le 1er paragraphe vide d'une cellule."""
    if first is not None:
        p = first
    else:
        p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before * SC), Pt(after * SC)
    if line:
        pf.line_spacing = line
    if align:
        p.alignment = {'c': WD_ALIGN_PARAGRAPH.CENTER, 'r': WD_ALIGN_PARAGRAPH.RIGHT, 'j': WD_ALIGN_PARAGRAPH.JUSTIFY}[align]
    parts = text.split('**')
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run(part)
        r.font.size = Pt(size * SC)
        r.font.bold = bold or (i % 2 == 1)
        r.font.italic = italic
        r.font.color.rgb = rgb(color)
        r.font.all_caps = caps
        if font:
            r.font.name = font
            r._r.rPr.rFonts.set(qn('w:hAnsi'), font)
        if spacing is not None:
            sp = OxmlElement('w:spacing'); sp.set(qn('w:val'), str(int(spacing * 20))); r._r.get_or_add_rPr().append(sp)
    return p


def bullet(container, text, size=9.5, color='#2a2f3a', mark='•', mcolor='#2a2f3a', after=1.5, indent=4):
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Mm(indent); pf.first_line_indent = Mm(-indent)
    pf.space_after = Pt(after * SC)
    size = size * SC
    r = p.add_run(mark + '\t'); r.font.color.rgb = rgb(mcolor); r.font.size = Pt(size); r.font.bold = True
    pf.tab_stops.add_tab_stop(Mm(indent))
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part:
            r = p.add_run(part); r.font.size = Pt(size); r.font.color.rgb = rgb(color); r.font.bold = i % 2 == 1
    return p


def row_tab(container, left, right, size=10, color='#1f2430', rcolor='#6b7280', width_mm=120, before=4, after=1, bold=True):
    """Ligne « Poste — entreprise ............ dates » avec tabulation droite."""
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before * SC), Pt(after * SC)
    size = size * SC
    pf.tab_stops.add_tab_stop(Mm(width_mm), alignment=2)  # 2 = droite
    parts = left.split('**')
    for i, part in enumerate(parts):
        if part:
            r = p.add_run(part); r.font.size = Pt(size); r.font.bold = bold if i % 2 == 0 else not bold; r.font.color.rgb = rgb(color)
    r = p.add_run('\t' + right); r.font.size = Pt(size - 1); r.font.color.rgb = rgb(rcolor)
    return p


def tiny_end(d):
    """Le paragraphe obligatoire après un tableau : minuscule pour ne pas créer de 2e page."""
    p = d.add_paragraph()
    pf = p.paragraph_format; pf.space_before = pf.space_after = Pt(0); pf.line_spacing = Pt(1)
    rpr = OxmlElement('w:rPr'); sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '2'); rpr.append(sz)
    p._p.get_or_add_pPr().append(rpr)
    return p


def drop_first_empty(d):
    body = d.element.body
    first = body[0]
    if first.tag.endswith('}p') and not ''.join(first.itertext()).strip():
        body.remove(first)


def photo_box(cell, label='Ta photo\n(facultatif)', size_mm=34, bg='#ffffff', fg='#9aa3b2', border='#c9d0da'):
    t = cell.add_table(rows=1, cols=1)
    t.autofit = False
    c = t.rows[0].cells[0]
    c.width = Mm(size_mm)
    t.columns[0].width = Mm(size_mm)
    tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(size_mm * 56.7))); tw.set(qn('w:type'), 'dxa')
    old = t._tbl.tblPr.find(qn('w:tblW'))
    if old is not None: t._tbl.tblPr.remove(old)
    t._tbl.tblPr.append(tw)
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); t._tbl.tblPr.append(lay)
    t.rows[0].height = Mm(size_mm); t.rows[0].height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
    c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    shade(c, bg)
    tblPr = t._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ['top', 'left', 'bottom', 'right']:
        x = OxmlElement('w:' + e); x.set(qn('w:val'), 'dashed'); x.set(qn('w:sz'), '6'); x.set(qn('w:color'), border.lstrip('#')); b.append(x)
    tblPr.append(b)
    lines = label.split('\n')
    P(c, lines[0], 8.5, color=fg, align='c', first=c.paragraphs[0])
    for l in lines[1:]:
        P(c, l, 7.5, color=fg, align='c')
    return t


# ---------------------------------------------------------------- 1. MODERNE (colonne latérale)
def cv_moderne():
    global SC; SC = 1.27
    MAIN, ACC, SIDE = '#13343b', '#F5B82E', '#13343b'
    d = new_doc((0, 0, 0, 0))
    drop_first_empty(d)
    t = table(d, [70, 140])
    row = t.rows[0]
    row.height = Mm(294); row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    L, R = row.cells
    shade(L, SIDE)
    cell_pad(L, 16, 10, 10, 9); cell_pad(R, 16, 10, 11, 13)
    L.vertical_alignment = R.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP

    # photo
    photo_box(L, 'Ta photo\n(facultatif)', 34, bg='#1d4750', fg='#9cc1c8', border='#4f7c85')
    def side_title(txt):
        p = P(L, txt, 10, True, ACC, before=14, after=4, caps=True, spacing=1.2)
        bottom_rule(p, '#3c6770', 6, 3)
    side_title('Contact')
    for ic, tx in [('☎', '0470 12 34 56'), ('✉', 'camille.laurent@mail.com'), ('⌂', 'Liège, Belgique'), ('in', 'linkedin.com/in/camille-laurent')]:
        P(L, f'**{ic}**   {tx}', 9, color='#e8eef0', after=3)
    side_title('Compétences')
    for s in ['Conseil client & vente', 'Encaissement / caisse', 'Gestion des stocks', 'Merchandising', 'Réseaux sociaux de la boutique', 'Excel, Canva']:
        bullet(L, s, 9, '#e8eef0', '▸', ACC, 2.5)
    side_title('Langues')
    for s in ['**Français** · langue maternelle', '**Néerlandais** · intermédiaire (B1)', '**Anglais** · courant (B2)']:
        P(L, s, 9, color='#e8eef0', after=3)
    side_title('Atouts')
    for s in ['Ponctuelle et fiable', 'Calme en période de rush', 'Permis B']:
        bullet(L, s, 9, '#e8eef0', '▸', ACC, 2.5)

    # colonne droite
    P(R, 'CAMILLE', 30, True, MAIN, first=R.paragraphs[0], spacing=1, line=1.0)
    P(R, 'LAURENT', 30, True, '#D48A0C', spacing=1, line=1.0, after=3)
    P(R, 'Conseillère de vente · prêt-à-porter', 13, True, '#4a5162', after=8)
    def title(txt):
        p = P(R, txt, 11, True, MAIN, before=10, after=4, caps=True, spacing=1.2)
        bottom_rule(p, ACC, 12, 3)
    title('Profil')
    P(R, "Conseillère de vente avec 3 ans d'expérience en boutique de mode. J'ai augmenté le panier moyen de mon magasin "
         "de **12 %** en un an grâce au conseil personnalisé. Je cherche un poste en CDI pour développer une clientèle fidèle.",
      9.8, color='#3a4150', line=1.25, align='j')
    title('Expérience')
    exps = [('Conseillère de vente', 'ZEBRA MODE · Liège', '2023 – aujourd\'hui',
             ['Accueil et conseil de **80 à 120 clients par jour** en période de soldes', 'Panier moyen en hausse de **12 %** grâce aux ventes complémentaires',
              'Formation de **2 nouveaux vendeurs** à la caisse et aux procédures']),
            ('Vendeuse (job étudiant)', 'CHAUSS\'CITY · Namur', '2021 – 2023',
             ['Mise en rayon de **3 arrivages par semaine**, rayon prêt à l\'ouverture', 'Gestion de la caisse et du coffre en fin de journée']),
            ('Hôtesse de caisse (été)', 'SUPERMARCHÉ DU CENTRE · Liège', '2020',
             ['Encaissement et accueil, ouverture et fermeture du magasin'])]
    for poste, ent, dates, items in exps:
        row_tab(R, poste, dates, 10.5, '#1f2430', '#8a90a0', 116, 6, 0)
        P(R, ent, 9, True, '#D48A0C', after=2, spacing=.5)
        for it in items:
            bullet(R, it, 9.5, '#3a4150', '•', ACC, 1.5)
    title('Formation')
    row_tab(R, 'CESS · Technique de qualification Vente', '2021', 10.5, '#1f2430', '#8a90a0', 116, 4, 0)
    P(R, 'Institut Saint-Laurent · Liège', 9, color='#6b7280', after=2)
    row_tab(R, 'Formation « Merchandising visuel »', '2024', 10.5, '#1f2430', '#8a90a0', 116, 4, 0)
    P(R, 'En ligne · 20 heures', 9, color='#6b7280')
    title("Centres d'intérêt")
    P(R, 'Mode durable et seconde main · Course à pied (semi-marathon 2024) · Photographie', 9.5, color='#3a4150')
    tiny_end(d)
    d.save(os.path.join(OUT, 'CV-1-Moderne.docx'))


# ---------------------------------------------------------------- 2. CLASSIQUE (une colonne, élégant)
def cv_classique():
    global SC; SC = 1.27
    MAIN, ACC = '#1b2a4a', '#b08d57'
    d = new_doc((15, 12, 18, 18))
    first = d.add_paragraph()
    P(d, 'THOMAS DUBOIS', 26, True, MAIN, 'c', first=first, spacing=3, font='Georgia')
    P(d, 'Gestionnaire administratif et comptable', 12.5, False, ACC, 'c', before=3, after=4, italic=True, font='Georgia')
    p = P(d, '06 12 34 56 78   ·   thomas.dubois@mail.com   ·   Lyon   ·   Permis B', 9.5, color='#5a6172', align='c', after=6)
    bottom_rule(p, ACC, 6, 8)
    W = 174
    def title(txt):
        p = P(d, txt, 11, True, MAIN, before=12, after=5, caps=True, spacing=2, font='Georgia')
        bottom_rule(p, '#d8dce4', 4, 3)
    title('Profil')
    P(d, "Gestionnaire rigoureux avec **6 ans d'expérience** en PME. Je tiens la comptabilité courante, les relances clients et la paie "
         "de 25 salariés. Habitué à réduire les délais de paiement et à fiabiliser les chiffres de fin de mois.", 10, color='#3a4150', line=1.3, align='j')
    title('Expérience professionnelle')
    exps = [('**Gestionnaire administratif et comptable** · BATI-RHÔNE (BTP, 25 salariés)', '2021 – aujourd\'hui',
             ['Saisie et rapprochements bancaires mensuels, clôture en **J+5** au lieu de J+12', 'Relances clients : délai moyen de paiement passé de **58 à 41 jours**',
              'Préparation des éléments de paie et des déclarations sociales', 'Mise en place d\'un tableau de bord de trésorerie suivi par la direction']),
            ('**Assistant comptable** · CABINET MOREL & ASSOCIÉS', '2018 – 2021',
             ['Tenue de **40 dossiers clients** (TPE, artisans, indépendants)', 'Préparation des déclarations de TVA et des bilans simplifiés']),
            ('**Alternance — assistant de gestion** · LOGISTIQUE SUD-EST', '2016 – 2018',
             ['Facturation, suivi des fournisseurs et classement numérique des pièces'])]
    for l, r, items in exps:
        row_tab(d, l, r, 10.5, '#1f2430', '#8a90a0', W, 7, 2, bold=False)
        for it in items:
            bullet(d, it, 10, '#3a4150', '–', ACC, 1.5)
    title('Formation')
    row_tab(d, '**BTS Comptabilité et gestion** · Lycée Ampère, Lyon', '2018', 10.5, '#1f2430', '#8a90a0', W, 4, 2, bold=False)
    row_tab(d, '**Baccalauréat STMG** · Lycée Jean-Moulin, Lyon', '2016', 10.5, '#1f2430', '#8a90a0', W, 2, 2, bold=False)
    title('Compétences')
    t = table(d, [87, 87])
    a, b = t.rows[0].cells
    P(a, '**Logiciels :** Sage, Cegid, Excel (TCD, RECHERCHEV)', 10, color='#3a4150', first=a.paragraphs[0], after=3)
    P(a, '**Gestion :** rapprochements, relances, paie, TVA', 10, color='#3a4150', after=3)
    P(b, '**Langues :** anglais professionnel (B2)', 10, color='#3a4150', first=b.paragraphs[0], after=3)
    P(b, '**Qualités :** rigueur, discrétion, organisation', 10, color='#3a4150', after=3)
    title("Centres d'intérêt")
    P(d, 'Trésorier bénévole d\'un club de basket (120 licenciés) · Randonnée · Échecs', 10, color='#3a4150')
    d.save(os.path.join(OUT, 'CV-2-Classique.docx'))


# ---------------------------------------------------------------- 3. ÉTUDIANT / PREMIER EMPLOI (bandeau)
def cv_etudiant():
    global SC; SC = 1.12
    MAIN, ACC = '#ff6b4a', '#13343b'
    d = new_doc((0, 10, 0, 0))
    drop_first_empty(d)
    t = table(d, [210])
    c = t.rows[0].cells[0]
    shade(c, '#13343b'); cell_pad(c, 14, 11, 16, 16)
    t2 = table(c, [140, 38])
    a, b = t2.rows[0].cells
    P(a, 'Inès Benali', 30, True, '#ffffff', first=a.paragraphs[0], line=1.0)
    P(a, 'Étudiante en marketing · cherche un **job étudiant ou un stage**', 12, color='#F5B82E', before=4, after=6)
    P(a, '0471 98 76 54   ·   ines.benali@mail.com   ·   Bruxelles   ·   Disponible dès le 1er juillet', 9.5, color='#d6e3e6')
    b.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    photo_box(b, 'Ta photo\n(facultatif)', 32, bg='#1d4750', fg='#9cc1c8', border='#4f7c85')
    b.paragraphs[0].paragraph_format.space_after = Pt(0)

    body = table(d, [16, 178, 16])
    c = body.rows[0].cells[1]
    def title(txt, first=False):
        kw = {'first': c.paragraphs[0]} if first else {}
        p = P(c, '■  ' + txt, 11.5, True, ACC, before=0 if first else 12, after=5, caps=True, spacing=1.2, **kw)
        p.runs[0].font.color.rgb = rgb(MAIN)
        return p
    title('Profil', True)
    P(c, "Étudiante en 2e année de bachelier en marketing, sérieuse et à l'aise avec le public. J'ai déjà géré seule la caisse "
         "d'un snack en été et animé le compte Instagram d'une association (**+1 800 abonnés en 6 mois**). Je cherche un job où "
         "je peux être utile dès le premier jour.", 10, color='#3a4150', line=1.3, align='j')
    title('Formation')
    row_tab(c, 'Bachelier en Marketing (2e année)', '2024 – 2027', 10.5, '#1f2430', '#8a90a0', 178, 2, 1)
    P(c, 'Haute École EPHEC · Bruxelles · Cours : marketing digital, étude de marché, statistiques', 9.5, color='#6b7280', after=4)
    row_tab(c, 'CESS — option Sciences économiques', '2024', 10.5, '#1f2430', '#8a90a0', 178, 2, 1)
    P(c, 'Athénée Royal · Bruxelles · Mention « distinction »', 9.5, color='#6b7280')
    title('Expériences')
    exps = [('Équipière polyvalente (job d\'été)', 'SNACK LE PHARE · Ostende', 'Été 2024',
             ['Prise de commandes et caisse seule le week-end (**jusqu\'à 300 clients/jour**)', 'Ouverture, nettoyage et fermeture en respectant les normes d\'hygiène']),
            ('Bénévole communication', 'ASSOCIATION SPORT POUR TOUS', '2023 – aujourd\'hui',
             ['Création des visuels Canva et des publications Instagram', 'Compte passé de 400 à **2 200 abonnés** en 6 mois']),
            ('Babysitting régulier', 'Deux familles · Bruxelles', '2022 – aujourd\'hui',
             ['Garde de 3 enfants, aide aux devoirs, trajets école'])]
    for poste, ent, dates, items in exps:
        row_tab(c, poste, dates, 10.5, '#1f2430', '#8a90a0', 178, 6, 0)
        P(c, ent, 9, True, MAIN, after=2)
        for it in items:
            bullet(c, it, 9.8, '#3a4150', '•', MAIN, 1.5)
    title('Compétences & langues')
    t3 = table(c, [89, 89])
    x, y = t3.rows[0].cells
    for i, s in enumerate(['Canva, Instagram, TikTok', 'Word, Excel, Google Sheets', 'Caisse et accueil client']):
        bullet(x, s, 9.8, '#3a4150', '✓', MAIN, 2) if i else P(x, '✓  ' + s, 9.8, color='#3a4150', first=x.paragraphs[0], after=2)
    for i, s in enumerate(['Français · langue maternelle', 'Néerlandais · scolaire (A2)', 'Anglais · courant (B2) · Arabe · oral']):
        bullet(y, s, 9.8, '#3a4150', '✓', MAIN, 2) if i else P(y, '✓  ' + s, 9.8, color='#3a4150', first=y.paragraphs[0], after=2)
    title("Centres d'intérêt")
    P(c, 'Création de contenu · Basket en club (8 ans) · Cuisine du monde', 10, color='#3a4150')
    tiny_end(d)
    d.save(os.path.join(OUT, 'CV-3-Etudiant-premier-emploi.docx'))


# ---------------------------------------------------------------- 4. MINIMAL (titres à gauche)
def cv_minimal():
    global SC; SC = 1.1
    MAIN, ACC = '#111827', '#2f6f62'
    d = new_doc((16, 12, 18, 18))
    first = d.add_paragraph()
    P(d, 'Lucas Peeters', 28, True, MAIN, first=first, line=1.0)
    P(d, 'Chef de projet digital', 13, False, ACC, before=3, after=5)
    p = P(d, 'lucas.peeters@mail.com   |   0478 55 44 33   |   Gand · Bruxelles   |   lucaspeeters.be', 9.5, color='#6b7280', after=4)
    bottom_rule(p, MAIN, 12, 10)
    W1, W2 = 38, 136
    def section(name, fill, first=False):
        t = table(d, [W1, W2])
        a, b = t.rows[0].cells
        cell_pad(a, 9, 0, 0, 0); cell_pad(b, 9, 0, 0, 0)
        P(a, name, 9.5, True, ACC, first=a.paragraphs[0], caps=True, spacing=1.5)
        fill(b)
        return t
    def profil(b):
        P(b, "Chef de projet digital avec **5 ans d'expérience** entre agence et annonceur. Je pilote des refontes de sites et des "
             "campagnes du brief à la mise en ligne, en gardant délais et budget sous contrôle.", 10, color='#374151', first=b.paragraphs[0], line=1.3, align='j')
    def exp(b):
        items = [('Chef de projet digital', 'AGENCE NORDLICHT · Gand', '2022 – auj.',
                  ['Pilotage de **14 projets** web par an (budget jusqu\'à 120 000 €)', 'Refonte e-commerce : taux de conversion **+27 %** en 4 mois', 'Coordination d\'une équipe de 6 (design, dev, contenu)']),
                 ('Chef de projet junior', 'MAISON VERHAEGEN · Bruxelles', '2020 – 2022',
                  ['Lancement de la boutique en ligne et des campagnes saisonnières', 'Suivi des KPI et reporting mensuel à la direction']),
                 ('Stage marketing', 'START-UP FLOW · Bruxelles', '2019',
                  ['Emailing et tests A/B, taux d\'ouverture de 18 à **26 %**'])]
        for i, (poste, ent, dates, its) in enumerate(items):
            pp = row_tab(b, f'{poste}', dates, 10.5, '#111827', '#9ca3af', W2, 0 if i == 0 else 8, 0)
            if i == 0:
                b._tc.remove(b.paragraphs[0]._p)
            P(b, ent, 9, color=ACC, after=2, spacing=.5)
            for it in its:
                bullet(b, it, 9.8, '#374151', '—', '#9ca3af', 1.5, 5)
    def form(b):
        row_tab(b, 'Master en communication', '2019', 10.5, '#111827', '#9ca3af', W2, 0, 0)
        b._tc.remove(b.paragraphs[0]._p)
        P(b, 'Université de Gand (UGent)', 9.5, color='#6b7280', after=4)
        row_tab(b, 'Certification Google Analytics 4', '2023', 10.5, '#111827', '#9ca3af', W2, 2, 0)
        P(b, 'Google Skillshop', 9.5, color='#6b7280')
    def comp(b):
        P(b, 'Gestion de projet (Agile, Scrum) · Jira, Notion, Figma · WordPress, Shopify · GA4, Looker Studio · SEO',
          10, color='#374151', first=b.paragraphs[0], line=1.3)
    def lang(b):
        P(b, 'Néerlandais (maternelle) · Français (courant) · Anglais (courant)', 10, color='#374151', first=b.paragraphs[0])
    def inter(b):
        P(b, 'Vélo (Gand – Bruges en une journée) · Podcasts tech · Bénévolat Repair Café', 10, color='#374151', first=b.paragraphs[0])
    for n, f in [('Profil', profil), ('Expérience', exp), ('Formation', form), ('Compétences', comp), ('Langues', lang), ('Intérêts', inter)]:
        section(n, f)
    d.save(os.path.join(OUT, 'CV-4-Minimal.docx'))


# ---------------------------------------------------------------- LETTRE DE MOTIVATION
def lettre():
    global SC; SC = 1.0
    MAIN, ACC = '#13343b', '#D48A0C'
    d = new_doc((18, 16, 22, 22))
    first = d.add_paragraph()
    P(d, 'Camille Laurent', 20, True, MAIN, first=first)
    p = P(d, '0470 12 34 56  ·  camille.laurent@mail.com  ·  Liège', 9.5, color='#6b7280', before=2, after=4)
    bottom_rule(p, '#F5B82E', 12, 8)
    for l in ['Madame Sophie Renard', 'Responsable du recrutement', 'Boutique LUMEN · Rue de la Cathédrale 12', '4000 Liège']:
        P(d, l, 10, color='#374151', align='r')
    P(d, 'Liège, le 3 décembre 2026', 10, color='#6b7280', align='r', before=8, after=12)
    P(d, '**Objet : candidature au poste de conseillère de vente (réf. CV-2026-14)**', 10.5, color=MAIN, after=12)
    paras = [
        'Madame Renard,',
        "Votre boutique a ouvert il y a un an rue de la Cathédrale et je vois chaque semaine la file devant la vitrine le samedi. "
        "Vous cherchez une conseillère capable de gérer ces pics d'affluence sans que le conseil en souffre : c'est exactement ce que je fais depuis trois ans.",
        "Chez Zebra Mode, j'accueille **80 à 120 clients par jour** en période de soldes. En proposant systématiquement une pièce complémentaire adaptée, "
        "j'ai fait progresser le panier moyen du magasin de **12 %** en un an. J'ai aussi formé deux nouveaux vendeurs à la caisse et aux procédures d'ouverture.",
        "Ce qui m'attire chez LUMEN, c'est votre engagement pour la mode durable, que je partage aussi en dehors du travail. Je serais fière de présenter "
        "vos collections à des clients qui cherchent des vêtements qui durent, et de contribuer à fidéliser votre clientèle.",
        "Je serais ravie de vous rencontrer pour en parler. Je suis disponible pour un entretien dès la semaine prochaine, y compris en fin de journée.",
        "Je vous prie d'agréer, Madame Renard, mes salutations distinguées.",
    ]
    for t in paras:
        P(d, t, 10.5, color='#2a2f3a', after=9, line=1.35, align='j')
    P(d, 'Camille Laurent', 11, True, MAIN, align='r', before=14)
    p = P(d, '', 8, before=30)
    bottom_rule(p, '#e5e7eb', 4, 4)
    P(d, "💡 Structure : 1. ce que tu as compris de LEUR besoin · 2. une preuve chiffrée que tu sais y répondre · 3. pourquoi EUX · 4. demande d'entretien. "
         "Supprime ce paragraphe avant d'envoyer.", 8.5, color='#9ca3af', italic=True, before=4)
    d.save(os.path.join(OUT, 'Lettre-de-motivation.docx'))


if __name__ == '__main__':
    cv_moderne(); cv_classique(); cv_etudiant(); cv_minimal(); lettre()
    print('OK', sorted(os.listdir(OUT)))
