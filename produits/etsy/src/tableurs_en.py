# English spreadsheets (Excel, Google Sheets, LibreOffice), same logic as tableurs.py, in US dollars.
# python3 produits/etsy/src/tableurs_en.py
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference

ROOT = os.path.join(os.path.dirname(__file__), '..')
EUR = '"$"#,##0.00;[Red]-"$"#,##0.00'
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
    g = wb.active; g.title = "How to use"
    guide(g, 'Budget planner · spreadsheet', [
        '# How it works',
        '1. Go to the tab of the current month (January, February…). Rename the categories however you like.',
        '2. At the start of the month, fill in the "Planned" column. During the month, fill in the "Actual" column.',
        '3. Totals, differences and the summary are calculated for you. Don\'t type in the shaded cells: they contain the formulas.',
        '4. The "Year" tab sums up your 12 months and draws the chart automatically.',
        '',
        '# Reading the differences',
        'Income: a positive difference (black) means you earned more than planned.',
        'Expenses and savings: a negative difference (red) means you spent more than planned on that line.',
        '',
        '# The 50 / 30 / 20 rule',
        'On the right of each month, you see what share of your income goes to needs (fixed bills), wants (variable spending) and savings.',
        'The 50% / 30% / 20% targets are a starting point: adjust them to your situation.',
        '',
        '# Google Sheets',
        'Go to Google Drive › New › File upload, then open the file with Google Sheets. Everything works the same way.',
        '',
        '© Le Filon · personal use only. Reselling or sharing is not allowed.',
    ], '#' + MAIN)

    mois = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    blocks = [  # (titre, première ligne, lignes, libellés, type)
        ('INCOME', 4, ['Take-home pay', 'Bonus / overtime', 'Benefits', 'Side hustle / resale', 'Other', 'Other'], 'rev'),
        ('FIXED BILLS (needs)', 13, ['Rent / mortgage', 'Electricity & gas', 'Water', 'Insurance', 'Phone / internet', 'Transportation',
                                          'Childcare / school', 'Health insurance', 'Car payment', '', '', ''], 'dep'),
        ('VARIABLE SPENDING (wants)', 28, ['Groceries', 'Gas', 'Eating out', 'Shopping', 'Health', 'Gifts', 'Subscriptions (streaming…)',
                                              'Hobbies', 'Beauty / hair', 'Pets', '', '', ''], 'dep'),
        ('SAVINGS & DEBT', 44, ['Emergency fund', 'Savings goal', 'Debt payment', 'Investing', '', ''], 'dep'),
    ]
    for m in mois:
        ws = wb.create_sheet(m)
        ws.sheet_view.showGridLines = False
        for c, w in zip('ABCDEFGHI', [3, 34, 15, 15, 15, 4, 26, 13, 13]):
            ws.column_dimensions[c].width = w
        style_title(ws, 'B1', f'Budget · {m}', '#' + MAIN)
        ws['B2'] = 'Fill in "Planned" at the start of the month, then "Actual" as you go.'; ws['B2'].font = Font(italic=True, color='8A90A0')
        tots = {}
        for title, r0, labels, kind in blocks:
            header(ws, r0 - 1, 'BCDE', [title, 'Planned', 'Actual', 'Difference'], MAIN)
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
        R, F, V, E = tots['INCOME'], tots['FIXED'], tots['VARIABLE'], tots['SAVINGS']
        # Bilan (colonnes G-I)
        header(ws, 3, 'GHI', ['MONTH SUMMARY', 'Planned', 'Actual'], ACC)
        rows = [('Income', R), ('Expenses (fixed + variable)', None), ('Savings & debt', E), ('Left over', 'reste')]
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
        ws['G9'] = 'Goal: a planned "Left over" of $0, every dollar has a job.'; ws['G9'].font = Font(italic=True, size=9, color='8A90A0')
        header(ws, 11, 'GHI', ['50 / 30 / 20 RULE', 'Target', 'You (actual)'], ACC)
        for i, (l, rep, ref) in enumerate([('Needs (fixed bills)', .5, F), ('Wants (variable)', .3, V), ('Savings & debt', .2, E)]):
            r = 12 + i
            ws[f'G{r}'] = l; ws[f'H{r}'] = rep
            ws[f'I{r}'] = f'=IF($D${R}=0,"",D{ref}/$D${R})'
            for c in 'HI':
                ws[f'{c}{r}'].number_format = '0%'; ws[f'{c}{r}'].alignment = Alignment(horizontal='center')
            for c in 'GHI':
                ws[f'{c}{r}'].border = LINE
        red = Font(color='C0392B', bold=True)
        ws.conditional_formatting.add('E4:E60', CellIsRule(operator='lessThan', formula=['0'], font=red))
        ws.conditional_formatting.add('H7:I7', CellIsRule(operator='lessThan', formula=['0'], font=red))
        ws.freeze_panes = 'A4'

    # Année
    an = wb.create_sheet('Year', 1)
    an.sheet_view.showGridLines = False
    for c, w in zip('ABCDEF', [3, 16, 16, 16, 16, 16]):
        an.column_dimensions[c].width = w
    style_title(an, 'B1', 'My year at a glance', '#' + MAIN)
    header(an, 3, 'BCDEF', ['Month', 'Income', 'Expenses', 'Savings', 'Left over'], MAIN)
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
    an['B18'] = 'Savings rate for the year'; an['B18'].font = Font(bold=True)
    an['E18'] = '=IF(C16=0,"",E16/C16)'; an['E18'].number_format = '0.0%'; an['E18'].font = Font(bold=True, size=13, color=ACC)
    ch = BarChart(); ch.type = 'col'; ch.title = 'Income, expenses and savings by month'; ch.height = 9; ch.width = 22
    ch.add_data(Reference(an, min_col=3, max_col=5, min_row=3, max_row=15), titles_from_data=True)
    ch.set_categories(Reference(an, min_col=2, min_row=4, max_row=15))
    for s, col in zip(ch.series, ['1F3D36', 'C9892B', '6B8F7F']):
        s.graphicalProperties.solidFill = col; s.graphicalProperties.line.solidFill = col
    an.add_chart(ch, 'H3')
    out = os.path.join(ROOT, 'en', 'budget-planner', 'Budget-Spreadsheet-Excel-Google-Sheets.xlsx')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out); print('OK', out)


# ====================================================================== REVENDEUR
def revendeur():
    MAIN, ACC, SOFT = '13343B', 'FF6B4A', 'F4F1EA'
    N = 500
    wb = Workbook()
    g = wb.active; g.title = "How to use"
    guide(g, 'Reseller tracker · buy & flip', [
        '# In 3 steps',
        '1. You buy an item → add a row in "Inventory": item, source, purchase date and price, any fees.',
        '2. You list it → enter your listing price and set the status to "Listed".',
        '3. It sells → status "Sold", sale date and price. Profit, multiplier and days to sell are calculated for you.',
        '',
        '# The other tabs',
        'Dashboard: pick the year at the top. See your purchases, sales, revenue and profit month by month, your inventory and your tax thresholds.',
        'Sources: compare where you buy (thrift stores, garage sales, bundles…) to see where you make the most.',
        'Calculator: enter a purchase price to get your recommended price (×3) and your floor price (×2).',
        '',
        '# Tax reporting thresholds',
        'Selling platforms report sellers to the tax office above a yearly threshold. The Dashboard is set to the US rule (Form 1099-K: more than $20,000 AND more than 200 sales). Change the yellow cells for your country, e.g. UK: 30 sales or £1,700 / EU: 30 sales or €2,000 (either one is enough). Thresholds change: check your tax office each year.',
        'Being reported is not a tax: selling your own used things at a loss is usually not taxable. But if you buy items to resell, it is a business and the profit must be declared, with or without a form. This is general information, not tax advice.',
        '',
        '# Tips',
        'Don\'t delete "Sold" rows: they feed the statistics. Just add new items below (500 rows ready).',
        'Google Sheets: Google Drive › New › File upload, then open it with Google Sheets.',
        '',
        '© Le Filon · personal use only. Reselling or sharing is not allowed.',
    ], '#' + MAIN)

    # -------- Stock
    st = wb.create_sheet('Inventory')
    st.sheet_view.showGridLines = False
    cols = ['#', 'Item', 'Brand', 'Category', 'Size', 'Source', 'Purchase date', 'Price paid', 'Fees (cleaning, shipping…)', 'Listing price',
            'Status', 'Sale date', 'Sold for', 'Profit', 'Multiplier', 'Days to sell']
    L = 'ABCDEFGHIJKLMNOP'
    widths = [6, 30, 14, 14, 8, 14, 13, 12, 12, 12, 12, 13, 12, 12, 13, 11]
    for c, w in zip(L, widths):
        st.column_dimensions[c].width = w
    style_title(st, 'A1', 'My inventory', '#' + MAIN)
    st['C1'] = 'One row = one item. Shaded columns are calculated for you.'; st['C1'].font = Font(italic=True, color='8A90A0')
    header(st, 3, L, cols, MAIN)
    st.row_dimensions[3].height = 32
    ex = [('Denim trucker jacket', "Levi's", 'Jacket', 'M', 'Garage sale', '2026-03-08', 4, 0, 25, 'Sold', '2026-03-15', 22),
          ('Air Max 90 sneakers', 'Nike', 'Shoes', '9', 'Thrift store', '2026-03-10', 12, 3, 45, 'Sold', '2026-03-29', 42),
          ('Bundle of 3 wool sweaters', 'Mixed', 'Sweater', 'L', 'Bundle / lot', '2026-03-22', 9, 0, 18, 'Listed', None, None)]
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
            st[f'{c}{r}'].number_format = 'MM/DD/YYYY'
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
    dv1 = DataValidation(type='list', formula1='"In stock,Listed,On hold,Sold,Donated / lost"', allow_blank=True)
    dv2 = DataValidation(type='list', formula1='"Thrift store,Garage sale,Estate sale,Flea market,Bundle / lot,Online,Clearance,Other"', allow_blank=True)
    dv1.add(f'K4:K{last}'); dv2.add(f'F4:F{last}')
    st.add_data_validation(dv1); st.add_data_validation(dv2)
    for val, col in [('Sold', 'D7F5E6'), ('Listed', 'DCEBFF'), ('On hold', 'FFF1C7'), ('In stock', 'EFEFEF')]:
        st.conditional_formatting.add(f'K4:K{last}', CellIsRule(operator='equal', formula=[f'"{val}"'], fill=fill(col)))
    st.conditional_formatting.add(f'O4:O{last}', FormulaRule(formula=['AND(ISNUMBER(O4),O4>=3)'], font=Font(bold=True, color='1E8449')))
    st.conditional_formatting.add(f'N4:N{last}', CellIsRule(operator='lessThan', formula=['0'], font=Font(bold=True, color='C0392B')))
    st.freeze_panes = 'C4'
    st.auto_filter.ref = f'A3:P{last}'

    rng = lambda c: f'Inventory!${c}$4:${c}${last}'

    # -------- Tableau de bord
    tb = wb.create_sheet('Dashboard', 1)
    tb.sheet_view.showGridLines = False
    for c, w in zip('ABCDEFGHIJ', [3, 14, 12, 14, 12, 16, 14, 14, 4, 30]):
        tb.column_dimensions[c].width = w
    style_title(tb, 'B1', 'Dashboard', '#' + MAIN)
    tb['B2'] = 'Year:'; tb['B2'].font = Font(bold=True)
    tb['C2'] = 2026; tb['C2'].font = Font(bold=True, size=13, color=ACC); tb['C2'].fill = fill('FFF1EC')
    tb['D2'] = '← change the year here'; tb['D2'].font = Font(italic=True, color='8A90A0')
    header(tb, 4, 'BCDEFGH', ['Month', 'Bought', 'Spent', 'Sales', 'Revenue', 'Profit', 'Profit / sale'], MAIN)
    mois = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    for i, m in enumerate(mois):
        r = 5 + i
        k = i + 1
        ya = f'(YEAR({rng("G")})=$C$2)*(MONTH({rng("G")})={k})*({rng("G")}<>"")'
        yv = f'({rng("K")}="Sold")*(YEAR({rng("L")})=$C$2)*(MONTH({rng("L")})={k})*({rng("L")}<>"")'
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
    header(tb, 4, 'J', ['RIGHT NOW'], ACC)
    kpi = [
        ('Items not sold yet', f'=COUNTIFS({rng("B")},"<>",{rng("K")},"<>Sold",{rng("K")},"<>Donated / lost")', '0'),
        ('Money tied up in inventory', f'=SUMPRODUCT(({rng("B")}<>"")*({rng("K")}<>"Sold")*({rng("K")}<>"Donated / lost")*({rng("H")}+{rng("I")}))', EUR),
        ('Items sold (all time)', f'=COUNTIF({rng("K")},"Sold")', '0'),
        ('Average multiplier', f'=IFERROR(AVERAGE({rng("O")}),"")', '"×"0.0'),
        ('Average days to sell', f'=IFERROR(AVERAGE({rng("P")}),"")', '0'),
    ]
    r = 5
    for lab, f, fmt in kpi:
        tb[f'J{r}'] = lab; tb[f'J{r}'].font = Font(size=9, color='8A90A0')
        tb[f'J{r + 1}'] = f; tb[f'J{r + 1}'].number_format = fmt; tb[f'J{r + 1}'].font = Font(bold=True, size=14, color=MAIN)
        tb[f'J{r + 1}'].alignment = Alignment(horizontal='left')
        r += 2
    header(tb, 19, 'BCDEFGH', ['TAX REPORTING THRESHOLDS FOR THE YEAR', '', '', '', '', '', ''], ACC)
    tb.merge_cells('B19:H19')
    tb['B20'] = 'Sales:'; tb['C20'] = '=E17'; tb['D20'] = 'threshold:'; tb['E20'] = 200
    tb['B21'] = 'Amount:'; tb['C21'] = '=F17'; tb['C21'].number_format = EUR; tb['D21'] = 'threshold:'; tb['E21'] = 20000; tb['E21'].number_format = EUR
    tb['B22'] = 'Both needed?'; tb['E22'] = 'Yes'
    tb['F20'] = '← US 1099-K rule. Change the yellow cells for your country'; tb['F21'] = '(UK: 30 / 1,700 · EU: 30 / 2,000, set "Both needed?" to No)'
    for c in ('F20', 'F21'):
        tb[c].font = Font(italic=True, size=9, color='8A90A0')
    for c in ('E20', 'E21', 'E22'):
        tb[c].fill = fill('FFF4C2'); tb[c].alignment = Alignment(horizontal='center')
    tb.add_data_validation(dv := DataValidation(type='list', formula1='"Yes,No"', allow_blank=False)); dv.add('E22')
    hit = 'IF($E$22="Yes",AND(E17>$E$20,F17>$E$21),OR(E17>=$E$20,F17>=$E$21))'
    near = 'IF($E$22="Yes",AND(E17>=0.8*$E$20,F17>=0.8*$E$21),OR(E17>=0.8*$E$20,F17>=0.8*$E$21))'
    tb['B24'] = f'=IF({hit},"⚠ Threshold reached: platforms will report this year\'s sales. Check your tax situation (see How to use).",IF({near},"Heads up: you are getting close to a reporting threshold.","OK: you are under the automatic reporting thresholds."))'
    tb['B24'].font = Font(bold=True, color=ACC)
    for c in 'BCDE':
        for rr in (20, 21, 22):
            tb[f'{c}{rr}'].font = Font(bold=True, size=12, color=MAIN)
    ch = BarChart(); ch.type = 'col'; ch.title = 'Revenue and profit by month'; ch.height = 8; ch.width = 20
    ch.add_data(Reference(tb, min_col=6, max_col=7, min_row=4, max_row=16), titles_from_data=True)
    ch.set_categories(Reference(tb, min_col=2, min_row=5, max_row=16))
    for s, col in zip(ch.series, [MAIN, ACC]):
        s.graphicalProperties.solidFill = col; s.graphicalProperties.line.solidFill = col
    tb.add_chart(ch, 'B27')

    # -------- Sources
    so = wb.create_sheet('Sources', 2)
    so.sheet_view.showGridLines = False
    for c, w in zip('ABCDEFG', [3, 24, 12, 12, 14, 14, 15]):
        so.column_dimensions[c].width = w
    style_title(so, 'B1', 'Where do I make the most?', '#' + MAIN)
    header(so, 3, 'BCDEFG', ['Source', 'Bought', 'Sold', 'Spent', 'Total profit', 'Profit / item sold'], MAIN)
    srcs = ['Thrift store', 'Garage sale', 'Estate sale', 'Flea market', 'Bundle / lot', 'Online', 'Clearance', 'Other']
    for i, s in enumerate(srcs):
        r = 4 + i
        so[f'B{r}'] = s
        so[f'C{r}'] = f'=COUNTIF({rng("F")},B{r})'
        so[f'D{r}'] = f'=COUNTIFS({rng("F")},B{r},{rng("K")},"Sold")'
        so[f'E{r}'] = f'=SUMIF({rng("F")},B{r},{rng("H")})+SUMIF({rng("F")},B{r},{rng("I")})'
        so[f'F{r}'] = f'=SUMIFS({rng("N")},{rng("F")},B{r},{rng("K")},"Sold")'
        so[f'G{r}'] = f'=IF(D{r}=0,"",F{r}/D{r})'
        for c in 'EFG':
            so[f'{c}{r}'].number_format = EUR
        for c in 'BCDEFG':
            so[f'{c}{r}'].border = LINE
            if c != 'B':
                so[f'{c}{r}'].alignment = Alignment(horizontal='center')
    so.conditional_formatting.add('G4:G11', FormulaRule(formula=['AND(ISNUMBER(G4),G4=MAX($G$4:$G$11))'], fill=fill('D7F5E6'), font=Font(bold=True, color='1E8449')))
    so['B13'] = 'Green row = your most profitable source per item. Go there more often!'; so['B13'].font = Font(italic=True, color='8A90A0')

    # -------- Calculateur
    ca = wb.create_sheet('Calculator', 3)
    ca.sheet_view.showGridLines = False
    ca.column_dimensions['A'].width = 3; ca.column_dimensions['B'].width = 34; ca.column_dimensions['C'].width = 16
    style_title(ca, 'B1', 'Pricing calculator', '#' + MAIN)
    rows = [('Price paid', 5, True), ('Fees (cleaning, repairs…)', 0, True), ('Target multiplier', 3, True),
            ('Total cost', '=C3+C4', False), ('Recommended price', '=ROUND(C6*C5,0)', False), ('Floor price (×2, never go below)', '=ROUND(C6*2,0)', False),
            ('Profit at recommended price', '=C7-C6', False)]
    for i, (l, v, inp) in enumerate(rows):
        r = 3 + i
        ca[f'B{r}'] = l; ca[f'C{r}'] = v
        ca[f'C{r}'].number_format = '"×"0.0' if r == 5 else EUR
        ca[f'C{r}'].fill = fill('FFF1EC' if inp else SOFT)
        ca[f'C{r}'].font = Font(bold=True, size=12, color=ACC if inp else MAIN)
        for c in 'BC':
            ca[f'{c}{r}'].border = LINE
    ca['B11'] = 'Orange cells = fill in. The rest is calculated.'; ca['B11'].font = Font(italic=True, color='8A90A0')
    ca['B12'] = 'Tip: list 10 to 15% above the recommended price to keep your margin when buyers make offers. Remember platform fees (often 10 to 20%).'; ca['B12'].font = Font(italic=True, color='8A90A0')

    out = os.path.join(ROOT, 'en', 'reseller-kit', 'Reseller-Tracker-Excel-Google-Sheets.xlsx')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out); print('OK', out)


if __name__ == '__main__':
    budget(); revendeur()
