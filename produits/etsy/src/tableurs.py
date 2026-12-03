# Génère les tableurs Excel (compatibles Google Sheets et LibreOffice).
# python3 produits/etsy/src/tableurs.py
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference

ROOT = os.path.join(os.path.dirname(__file__), '..')
EUR = '#,##0.00 €;[Red]-#,##0.00 €'
thin = Side(style='thin', color='E2DCCF')
LINE = Border(bottom=thin)


def fill(h):
    return PatternFill('solid', start_color=h.lstrip('#'), end_color=h.lstrip('#'))


def style_title(ws, cell, text, color, size=20):
    ws[cell] = text
    ws[cell].font = Font(name='Calibri', size=size, bold=True, color=color.lstrip('#'))


def header(ws, row, cols, labels, bg, fg='FFFFFF'):
    for c, l in zip(cols, labels):
        x = ws[f'{c}{row}']
        x.value = l
        x.font = Font(bold=True, color=fg, size=10)
        x.fill = fill(bg)
        x.alignment = Alignment(vertical='center', horizontal='left' if c == cols[0] else 'center', wrap_text=True)
    ws.row_dimensions[row].height = 24


def guide(ws, title, lines, color, width=110):
    ws.sheet_view.showGridLines = False
    ws.column_dimensions['A'].width = 3
    ws.column_dimensions['B'].width = width
    style_title(ws, 'B2', title, color, 22)
    r = 4
    for l in lines:
        c = ws[f'B{r}']
        if l.startswith('# '):
            c.value = l[2:]; c.font = Font(bold=True, size=12, color=color.lstrip('#')); r += 1
        else:
            c.value = l; c.font = Font(size=11, color='3A4150')
            c.alignment = Alignment(wrap_text=True, vertical='top')
        r += 1


# ====================================================================== BUDGET
def budget():
    MAIN, ACC, SOFT = '1F3D36', 'C9892B', 'F6F1E7'
    wb = Workbook()
    g = wb.active; g.title = "Mode d'emploi"
    guide(g, 'Planner budget · version tableur', [
        '# Comment ça marche',
        "1. Va dans l'onglet du mois en cours (Janvier, Février…). Tu peux renommer les catégories comme tu veux.",
        '2. En début de mois, remplis la colonne « Prévu ». Au fil du mois, remplis la colonne « Réel ».',
        "3. Les totaux, les écarts et le bilan se calculent tout seuls. Ne tape rien dans les cellules grisées : elles contiennent les formules.",
        "4. L'onglet « Année » récapitule tes 12 mois et trace le graphique automatiquement.",
        '',
        '# Lire les écarts',
        'Revenus : un écart positif (en noir) veut dire que tu as gagné plus que prévu.',
        'Dépenses et épargne : un écart négatif (en rouge) veut dire que tu as dépensé plus que prévu sur cette ligne.',
        '',
        '# La règle 50 / 30 / 20',
        'À droite de chaque mois, tu vois quelle part de tes revenus va aux besoins (charges fixes), aux envies (dépenses variables) et à l\'épargne.',
        "Les repères 50 % / 30 % / 20 % sont un point de départ : adapte-les à ta situation.",
        '',
        '# Google Sheets',
        "Ouvre Google Drive › Nouveau › Importer un fichier, puis ouvre le fichier avec Google Sheets. Tout fonctionne de la même façon.",
        '',
        '© Le Filon · usage personnel uniquement, revente et partage interdits.',
    ], '#' + MAIN)

    mois = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
    blocks = [  # (titre, première ligne, lignes, libellés, type)
        ('REVENUS', 4, ['Salaire net', 'Prime / heures sup', 'Allocations', 'Ventes Vinted / extras', 'Autre', 'Autre'], 'rev'),
        ('CHARGES FIXES (besoins)', 13, ['Loyer / crédit', 'Énergie', 'Eau', 'Assurances', 'Téléphone / internet', 'Transport / abonnement',
                                          'Crèche / école', 'Mutuelle', 'Crédit auto', '', '', ''], 'dep'),
        ('DÉPENSES VARIABLES (envies)', 28, ['Courses', 'Carburant', 'Sorties / restos', 'Shopping', 'Santé', 'Cadeaux', 'Abonnements (streaming…)',
                                              'Loisirs', 'Beauté / coiffeur', 'Animaux', '', '', ''], 'dep'),
        ('ÉPARGNE & DETTES', 44, ["Fonds d'urgence", 'Épargne projet', 'Remboursement dette', 'Investissement', '', ''], 'dep'),
    ]
    for m in mois:
        ws = wb.create_sheet(m)
        ws.sheet_view.showGridLines = False
        for c, w in zip('ABCDEFGHI', [3, 34, 15, 15, 15, 4, 26, 13, 13]):
            ws.column_dimensions[c].width = w
        style_title(ws, 'B1', f'Budget · {m}', '#' + MAIN)
        ws['B2'] = 'Remplis « Prévu » en début de mois, puis « Réel » au fil du mois.'; ws['B2'].font = Font(italic=True, color='8A90A0')
        tots = {}
        for title, r0, labels, kind in blocks:
            header(ws, r0 - 1, 'BCDE', [title, 'Prévu', 'Réel', 'Écart'], MAIN)
            for i, l in enumerate(labels):
                r = r0 + i
                ws[f'B{r}'] = l or None
                for c in 'CD':
                    ws[f'{c}{r}'].number_format = EUR
                ws[f'E{r}'] = f'=IF(D{r}="","",D{r}-C{r})' if kind == 'rev' else f'=IF(D{r}="","",C{r}-D{r})'
                ws[f'E{r}'].number_format = EUR; ws[f'E{r}'].fill = fill(SOFT)
                for c in 'BCDE':
                    ws[f'{c}{r}'].border = LINE
            rt = r0 + len(labels)
            ws[f'B{rt}'] = 'Total'
            for c in 'CD':
                ws[f'{c}{rt}'] = f'=SUM({c}{r0}:{c}{rt - 1})'
            ws[f'E{rt}'] = f'=D{rt}-C{rt}' if kind == 'rev' else f'=C{rt}-D{rt}'
            for c in 'BCDE':
                x = ws[f'{c}{rt}']; x.font = Font(bold=True, color=MAIN); x.fill = fill(SOFT)
                if c != 'B':
                    x.number_format = EUR
            tots[title.split()[0]] = rt
        R, F, V, E = tots['REVENUS'], tots['CHARGES'], tots['DÉPENSES'], tots['ÉPARGNE']
        # Bilan (colonnes G-I)
        header(ws, 3, 'GHI', ['BILAN DU MOIS', 'Prévu', 'Réel'], ACC)
        rows = [('Revenus', R), ('Dépenses (fixes + variables)', None), ('Épargne & dettes', E), ('Reste', 'reste')]
        for i, (l, ref) in enumerate(rows):
            r = 4 + i
            ws[f'G{r}'] = l
            for c in 'HI':
                col = 'C' if c == 'H' else 'D'
                if ref == 'reste':
                    ws[f'{c}{r}'] = f'={c}4-{c}5-{c}6'
                elif ref is None:
                    ws[f'{c}{r}'] = f'={col}{F}+{col}{V}'
                else:
                    ws[f'{c}{r}'] = f'={col}{ref}'
                ws[f'{c}{r}'].number_format = EUR
            for c in 'GHI':
                ws[f'{c}{r}'].border = LINE
                if ref == 'reste':
                    ws[f'{c}{r}'].font = Font(bold=True, size=12, color=ACC)
        ws['G9'] = 'Objectif : « Reste » prévu à 0 €, chaque euro a un rôle.'; ws['G9'].font = Font(italic=True, size=9, color='8A90A0')
        header(ws, 11, 'GHI', ['RÈGLE 50 / 30 / 20', 'Repère', 'Toi (réel)'], ACC)
        for i, (l, rep, ref) in enumerate([('Besoins (charges fixes)', .5, F), ('Envies (variables)', .3, V), ('Épargne & dettes', .2, E)]):
            r = 12 + i
            ws[f'G{r}'] = l; ws[f'H{r}'] = rep
            ws[f'I{r}'] = f'=IF($D${R}=0,"",D{ref}/$D${R})'
            for c in 'HI':
                ws[f'{c}{r}'].number_format = '0 %'; ws[f'{c}{r}'].alignment = Alignment(horizontal='center')
            for c in 'GHI':
                ws[f'{c}{r}'].border = LINE
        red = Font(color='C0392B', bold=True)
        ws.conditional_formatting.add('E4:E60', CellIsRule(operator='lessThan', formula=['0'], font=red))
        ws.conditional_formatting.add('H7:I7', CellIsRule(operator='lessThan', formula=['0'], font=red))
        ws.freeze_panes = 'A4'

    # Année
    an = wb.create_sheet('Année', 1)
    an.sheet_view.showGridLines = False
    for c, w in zip('ABCDEF', [3, 16, 16, 16, 16, 16]):
        an.column_dimensions[c].width = w
    style_title(an, 'B1', 'Mon année en un coup d\'œil', '#' + MAIN)
    header(an, 3, 'BCDEF', ['Mois', 'Revenus', 'Dépenses', 'Épargne', 'Reste'], MAIN)
    for i, m in enumerate(mois):
        r = 4 + i
        an[f'B{r}'] = m
        for c, src in zip('CDEF', ['I4', 'I5', 'I6', 'I7']):
            an[f'{c}{r}'] = f"='{m}'!{src}"; an[f'{c}{r}'].number_format = EUR
        for c in 'BCDEF':
            an[f'{c}{r}'].border = LINE
    an['B16'] = 'Total'
    for c in 'CDEF':
        an[f'{c}16'] = f'=SUM({c}4:{c}15)'; an[f'{c}16'].number_format = EUR
    for c in 'BCDEF':
        an[f'{c}16'].font = Font(bold=True, color=MAIN); an[f'{c}16'].fill = fill(SOFT)
    an['B18'] = "Taux d'épargne de l'année"; an['B18'].font = Font(bold=True)
    an['E18'] = '=IF(C16=0,"",E16/C16)'; an['E18'].number_format = '0.0 %'; an['E18'].font = Font(bold=True, size=13, color=ACC)
    ch = BarChart(); ch.type = 'col'; ch.title = 'Revenus, dépenses et épargne par mois'; ch.height = 9; ch.width = 22
    ch.add_data(Reference(an, min_col=3, max_col=5, min_row=3, max_row=15), titles_from_data=True)
    ch.set_categories(Reference(an, min_col=2, min_row=4, max_row=15))
    for s, col in zip(ch.series, ['1F3D36', 'C9892B', '6B8F7F']):
        s.graphicalProperties.solidFill = col; s.graphicalProperties.line.solidFill = col
    an.add_chart(ch, 'H3')
    out = os.path.join(ROOT, 'planner-budget', 'Budget-tableur-Excel-Google-Sheets.xlsx')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out); print('OK', out)


# ====================================================================== REVENDEUR
def revendeur():
    MAIN, ACC, SOFT = '13343B', 'FF6B4A', 'F4F1EA'
    N = 500
    wb = Workbook()
    g = wb.active; g.title = "Mode d'emploi"
    guide(g, 'Suivi du revendeur · achat-revente', [
        '# En 3 gestes',
        "1. Tu achètes un article → ajoute une ligne dans « Stock » : article, source, date et prix d'achat, frais éventuels.",
        "2. Tu le mets en ligne → indique ton prix annoncé et passe le statut sur « En ligne ».",
        "3. Il est vendu → statut « Vendu », date et prix de vente. La marge, le multiplicateur et le nombre de jours se calculent tout seuls.",
        '',
        '# Les autres onglets',
        "Tableau de bord : choisis l'année en haut. Tu vois tes achats, ventes, chiffre d'affaires et marge mois par mois, ton stock et tes seuils.",
        'Sources : compare tes lieux d\'achat (vide-grenier, Emmaüs, lots…) pour savoir où tu gagnes le plus.',
        "Calculateur : entre un prix d'achat, il te donne ton prix de vente conseillé (×3) et ton prix plancher (×2).",
        '',
        '# Seuils de déclaration (DAC7)',
        "Depuis 2023, les plateformes comme Vinted transmettent au fisc les données des vendeurs qui font 30 ventes ou plus, ou 2 000 € ou plus, sur une année.",
        "Le tableau de bord t'avertit quand tu approches de ces seuils. Ça ne veut pas dire que tu dois payer des impôts : vendre tes affaires personnelles reste en principe non imposable. "
        "Mais si tu achètes pour revendre, c'est une activité commerciale qu'il faut déclarer. Renseigne-toi auprès des impôts (France) ou du SPF Finances (Belgique).",
        '',
        '# Conseils',
        'Ne supprime pas les lignes « Vendu » : elles servent aux statistiques. Ajoute simplement les nouveaux articles en dessous (500 lignes prêtes).',
        "Google Sheets : Google Drive › Nouveau › Importer un fichier, puis ouvre-le avec Google Sheets.",
        '',
        '© Le Filon · usage personnel uniquement, revente et partage interdits.',
    ], '#' + MAIN)

    # -------- Stock
    st = wb.create_sheet('Stock')
    st.sheet_view.showGridLines = False
    cols = ['N°', 'Article', 'Marque', 'Catégorie', 'Taille', 'Source', "Date d'achat", "Prix d'achat", 'Frais (nettoyage…)', 'Prix annoncé',
            'Statut', 'Date de vente', 'Prix vendu', 'Marge', 'Multiplicateur', 'Jours pour vendre']
    L = 'ABCDEFGHIJKLMNOP'
    widths = [6, 30, 14, 14, 8, 14, 13, 12, 12, 12, 12, 13, 12, 12, 13, 11]
    for c, w in zip(L, widths):
        st.column_dimensions[c].width = w
    style_title(st, 'A1', 'Mon stock', '#' + MAIN)
    st['C1'] = 'Une ligne = un article. Les colonnes grisées se calculent seules.'; st['C1'].font = Font(italic=True, color='8A90A0')
    header(st, 3, L, cols, MAIN)
    st.row_dimensions[3].height = 32
    ex = [('Veste en jean', "Levi's", 'Veste', 'M', 'Vide-grenier', '2026-03-08', 4, 0, 25, 'Vendu', '2026-03-15', 22),
          ('Baskets Air Max 90', 'Nike', 'Chaussures', '42', 'Emmaüs', '2026-03-10', 12, 3, 45, 'Vendu', '2026-03-29', 42),
          ('Lot 3 pulls laine', 'Divers', 'Pull', 'L', 'Lot', '2026-03-22', 9, 0, 18, 'En ligne', None, None)]
    import datetime
    for i in range(N):
        r = 4 + i
        st[f'A{r}'] = i + 1
        st[f'A{r}'].font = Font(color='A3A8B3')
        if i < len(ex):
            e = ex[i]
            for c, v in zip('BCDEFGHIJKLM', e):
                if v is not None and c in 'GL':
                    v = datetime.date.fromisoformat(v)
                st[f'{c}{r}'] = v
        for c in 'GL':
            st[f'{c}{r}'].number_format = 'DD/MM/YYYY'
        for c in 'HIJM':
            st[f'{c}{r}'].number_format = EUR
        st[f'N{r}'] = f'=IF(M{r}="","",M{r}-H{r}-I{r})'; st[f'N{r}'].number_format = EUR
        st[f'O{r}'] = f'=IF(OR(M{r}="",H{r}+I{r}=0),"",M{r}/(H{r}+I{r}))'; st[f'O{r}'].number_format = '"×"0.0'
        st[f'P{r}'] = f'=IF(OR(L{r}="",G{r}=""),"",L{r}-G{r})'; st[f'P{r}'].number_format = '0'
        for c in 'NOP':
            st[f'{c}{r}'].fill = fill(SOFT); st[f'{c}{r}'].alignment = Alignment(horizontal='center')
        for c in L:
            st[f'{c}{r}'].border = LINE
    last = 3 + N
    dv1 = DataValidation(type='list', formula1='"En stock,En ligne,Réservé,Vendu,Donné / perdu"', allow_blank=True)
    dv2 = DataValidation(type='list', formula1='"Vide-grenier,Emmaüs,Ressourcerie,Lot,Vinted,Leboncoin / 2ememain,Déstockage,Autre"', allow_blank=True)
    dv1.add(f'K4:K{last}'); dv2.add(f'F4:F{last}')
    st.add_data_validation(dv1); st.add_data_validation(dv2)
    for val, col in [('Vendu', 'D7F5E6'), ('En ligne', 'DCEBFF'), ('Réservé', 'FFF1C7'), ('En stock', 'EFEFEF')]:
        st.conditional_formatting.add(f'K4:K{last}', CellIsRule(operator='equal', formula=[f'"{val}"'], fill=fill(col)))
    st.conditional_formatting.add(f'O4:O{last}', FormulaRule(formula=['AND(ISNUMBER(O4),O4>=3)'], font=Font(bold=True, color='1E8449')))
    st.conditional_formatting.add(f'N4:N{last}', CellIsRule(operator='lessThan', formula=['0'], font=Font(bold=True, color='C0392B')))
    st.freeze_panes = 'C4'
    st.auto_filter.ref = f'A3:P{last}'

    rng = lambda c: f'Stock!${c}$4:${c}${last}'

    # -------- Tableau de bord
    tb = wb.create_sheet('Tableau de bord', 1)
    tb.sheet_view.showGridLines = False
    for c, w in zip('ABCDEFGHIJ', [3, 14, 12, 14, 12, 16, 14, 14, 4, 30]):
        tb.column_dimensions[c].width = w
    style_title(tb, 'B1', 'Tableau de bord', '#' + MAIN)
    tb['B2'] = 'Année :'; tb['B2'].font = Font(bold=True)
    tb['C2'] = 2026; tb['C2'].font = Font(bold=True, size=13, color=ACC); tb['C2'].fill = fill('FFF1EC')
    tb['D2'] = "← change l'année ici"; tb['D2'].font = Font(italic=True, color='8A90A0')
    header(tb, 4, 'BCDEFGH', ['Mois', 'Achats', 'Dépensé', 'Ventes', "Chiffre d'affaires", 'Marge', 'Marge / vente'], MAIN)
    mois = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
    for i, m in enumerate(mois):
        r = 5 + i
        k = i + 1
        ya = f'(YEAR({rng("G")})=$C$2)*(MONTH({rng("G")})={k})*({rng("G")}<>"")'
        yv = f'({rng("K")}="Vendu")*(YEAR({rng("L")})=$C$2)*(MONTH({rng("L")})={k})*({rng("L")}<>"")'
        tb[f'B{r}'] = m
        tb[f'C{r}'] = f'=SUMPRODUCT({ya})'
        tb[f'D{r}'] = f'=SUMPRODUCT({ya}*({rng("H")}+{rng("I")}))'
        tb[f'E{r}'] = f'=SUMPRODUCT({yv})'
        tb[f'F{r}'] = f'=SUMPRODUCT({yv}*{rng("M")})'
        tb[f'G{r}'] = f'=SUMPRODUCT({yv}*({rng("M")}-{rng("H")}-{rng("I")}))'
        tb[f'H{r}'] = f'=IF(E{r}=0,"",G{r}/E{r})'
        for c in 'DFGH':
            tb[f'{c}{r}'].number_format = EUR
        for c in 'BCDEFGH':
            tb[f'{c}{r}'].border = LINE
            if c != 'B':
                tb[f'{c}{r}'].alignment = Alignment(horizontal='center')
    tb['B17'] = 'Total'
    for c in 'CDEFG':
        tb[f'{c}17'] = f'=SUM({c}5:{c}16)'
    tb['H17'] = '=IF(E17=0,"",G17/E17)'
    for c in 'BCDEFGH':
        x = tb[f'{c}17']; x.font = Font(bold=True, color=MAIN); x.fill = fill(SOFT)
        if c in 'DFGH':
            x.number_format = EUR
        if c != 'B':
            x.alignment = Alignment(horizontal='center')

    # Indicateurs (colonne J)
    header(tb, 4, 'J', ['EN CE MOMENT'], ACC)
    kpi = [
        ('Articles pas encore vendus', f'=COUNTIFS({rng("B")},"<>",{rng("K")},"<>Vendu",{rng("K")},"<>Donné / perdu")', '0'),
        ('Argent bloqué dans le stock', f'=SUMPRODUCT(({rng("B")}<>"")*({rng("K")}<>"Vendu")*({rng("K")}<>"Donné / perdu")*({rng("H")}+{rng("I")}))', EUR),
        ('Articles vendus (total)', f'=COUNTIF({rng("K")},"Vendu")', '0'),
        ('Multiplicateur moyen', f'=IFERROR(AVERAGE({rng("O")}),"")', '"×"0.0'),
        ('Jours moyens pour vendre', f'=IFERROR(AVERAGE({rng("P")}),"")', '0'),
    ]
    r = 5
    for lab, f, fmt in kpi:
        tb[f'J{r}'] = lab; tb[f'J{r}'].font = Font(size=9, color='8A90A0')
        tb[f'J{r + 1}'] = f; tb[f'J{r + 1}'].number_format = fmt; tb[f'J{r + 1}'].font = Font(bold=True, size=14, color=MAIN)
        tb[f'J{r + 1}'].alignment = Alignment(horizontal='left')
        r += 2
    header(tb, 19, 'BCDEFGH', ['SEUILS DE DÉCLARATION (DAC7) SUR L\'ANNÉE', '', '', '', '', '', ''], ACC)
    tb.merge_cells('B19:H19')
    tb['B20'] = 'Ventes :'; tb['C20'] = '=E17'; tb['D20'] = '/ 30'
    tb['B21'] = 'Montant :'; tb['C21'] = '=F17'; tb['C21'].number_format = EUR; tb['D21'] = '/ 2 000 €'
    tb['B23'] = '=IF(OR(E17>=30,F17>=2000),"⚠ Seuil atteint : Vinted transmettra tes ventes de cette année au fisc. Vérifie ta situation (voir Mode d\'emploi).",IF(OR(E17>=24,F17>=1600),"Attention : tu approches d\'un seuil (30 ventes ou 2 000 €).","OK : tu es sous les seuils de déclaration automatique."))'
    tb['B23'].font = Font(bold=True, color=ACC)
    for c in 'BCD':
        for rr in (20, 21):
            tb[f'{c}{rr}'].font = Font(bold=True, size=12, color=MAIN)
    ch = BarChart(); ch.type = 'col'; ch.title = 'Chiffre d\'affaires et marge par mois'; ch.height = 8; ch.width = 20
    ch.add_data(Reference(tb, min_col=6, max_col=7, min_row=4, max_row=16), titles_from_data=True)
    ch.set_categories(Reference(tb, min_col=2, min_row=5, max_row=16))
    for s, col in zip(ch.series, [MAIN, ACC]):
        s.graphicalProperties.solidFill = col; s.graphicalProperties.line.solidFill = col
    tb.add_chart(ch, 'B26')

    # -------- Sources
    so = wb.create_sheet('Sources', 2)
    so.sheet_view.showGridLines = False
    for c, w in zip('ABCDEFG', [3, 24, 12, 12, 14, 14, 15]):
        so.column_dimensions[c].width = w
    style_title(so, 'B1', 'Où est-ce que je gagne le plus ?', '#' + MAIN)
    header(so, 3, 'BCDEFG', ['Source', 'Achetés', 'Vendus', 'Dépensé', 'Marge totale', 'Marge / article vendu'], MAIN)
    srcs = ['Vide-grenier', 'Emmaüs', 'Ressourcerie', 'Lot', 'Vinted', 'Leboncoin / 2ememain', 'Déstockage', 'Autre']
    for i, s in enumerate(srcs):
        r = 4 + i
        so[f'B{r}'] = s
        so[f'C{r}'] = f'=COUNTIF({rng("F")},B{r})'
        so[f'D{r}'] = f'=COUNTIFS({rng("F")},B{r},{rng("K")},"Vendu")'
        so[f'E{r}'] = f'=SUMIF({rng("F")},B{r},{rng("H")})+SUMIF({rng("F")},B{r},{rng("I")})'
        so[f'F{r}'] = f'=SUMIFS({rng("N")},{rng("F")},B{r},{rng("K")},"Vendu")'
        so[f'G{r}'] = f'=IF(D{r}=0,"",F{r}/D{r})'
        for c in 'EFG':
            so[f'{c}{r}'].number_format = EUR
        for c in 'BCDEFG':
            so[f'{c}{r}'].border = LINE
            if c != 'B':
                so[f'{c}{r}'].alignment = Alignment(horizontal='center')
    so.conditional_formatting.add('G4:G11', FormulaRule(formula=['AND(ISNUMBER(G4),G4=MAX($G$4:$G$11))'], fill=fill('D7F5E6'), font=Font(bold=True, color='1E8449')))
    so['B13'] = 'La ligne en vert = ta source la plus rentable par article. Va plus souvent là-bas !'; so['B13'].font = Font(italic=True, color='8A90A0')

    # -------- Calculateur
    ca = wb.create_sheet('Calculateur', 3)
    ca.sheet_view.showGridLines = False
    ca.column_dimensions['A'].width = 3; ca.column_dimensions['B'].width = 34; ca.column_dimensions['C'].width = 16
    style_title(ca, 'B1', 'Calculateur de prix', '#' + MAIN)
    rows = [("Prix d'achat", 5, True), ('Frais (nettoyage, retouche…)', 0, True), ('Multiplicateur visé', 3, True),
            ('Coût total', '=C3+C4', False), ('Prix de vente conseillé', '=ROUND(C6*C5,0)', False), ('Prix plancher (×2, ne descends pas en dessous)', '=ROUND(C6*2,0)', False),
            ('Marge si vendu au prix conseillé', '=C7-C6', False)]
    for i, (l, v, inp) in enumerate(rows):
        r = 3 + i
        ca[f'B{r}'] = l; ca[f'C{r}'] = v
        ca[f'C{r}'].number_format = '"×"0.0' if r == 5 else EUR
        ca[f'C{r}'].fill = fill('FFF1EC' if inp else SOFT)
        ca[f'C{r}'].font = Font(bold=True, size=12, color=ACC if inp else MAIN)
        for c in 'BC':
            ca[f'{c}{r}'].border = LINE
    ca['B11'] = 'Cases orange = à remplir. Le reste se calcule.'; ca['B11'].font = Font(italic=True, color='8A90A0')
    ca['B12'] = "Astuce : annonce 10 à 15 % au-dessus du prix conseillé pour garder de la marge face aux offres."; ca['B12'].font = Font(italic=True, color='8A90A0')

    out = os.path.join(ROOT, 'kit-revendeur', 'Suivi-revendeur-Excel-Google-Sheets.xlsx')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out); print('OK', out)


if __name__ == '__main__':
    budget(); revendeur()
