# English resume pack (4 resumes + cover letter), in US Letter AND A4.
# python3 produits/etsy/src/cv_en.py  -> produits/etsy/en/resume-pack/{US-Letter,A4}/*.docx
# Reuses the layout helpers of cv_docx.py (same designs as the French pack, no photo: US/UK/CA norm).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import cv_docx as K
from cv_docx import P, bullet, row_tab, table, shade, cell_pad, bottom_rule, tiny_end, drop_first_empty, rgb
from docx.shared import Pt, Mm
from docx.enum.table import WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT

BASE = os.path.join(os.path.dirname(__file__), '..', 'en', 'resume-pack')
SIZES = {'US-Letter': (215.9, 279.4), 'A4': (210, 297)}
PAGE = 'US-Letter'


def doc(margins):
    d = K.new_doc(margins)
    w, h = SIZES[PAGE]
    s = d.sections[0]; s.page_width, s.page_height = Mm(w), Mm(h)
    return d


def scale(a4, letter):
    K.SC = a4 if PAGE == 'A4' else letter


def save(d, name):
    out = os.path.join(BASE, PAGE); os.makedirs(out, exist_ok=True); d.save(os.path.join(out, name))


def monogram(cell, txt, bg='#1d4750', fg='#F5B82E', size_mm=30):
    t = cell.add_table(rows=1, cols=1); t.autofit = False
    c = t.rows[0].cells[0]; c.width = Mm(size_mm); t.columns[0].width = Mm(size_mm)
    t.rows[0].height = Mm(size_mm); t.rows[0].height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
    c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER; shade(c, bg)
    P(c, txt, 26, True, fg, 'c', first=c.paragraphs[0], spacing=2, font='Georgia')


# ---------------------------------------------------------------- 1. MODERN (sidebar)
def modern():
    scale(1.27, 1.26)
    MAIN, ACC, SIDE = '#13343b', '#F5B82E', '#13343b'
    w, h = SIZES[PAGE]
    d = doc((0, 0, 0, 0)); drop_first_empty(d)
    t = table(d, [w / 3, w - w / 3])
    row = t.rows[0]; row.height = Mm(h - 3); row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    L, R = row.cells; shade(L, SIDE)
    cell_pad(L, 16, 10, 10, 9); cell_pad(R, 16, 10, 11, 13)
    L.vertical_alignment = R.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
    monogram(L, 'EC')

    def side_title(txt):
        p = P(L, txt, 10, True, ACC, before=14, after=4, caps=True, spacing=1.2); bottom_rule(p, '#3c6770', 6, 3)
    side_title('Contact')
    for ic, tx in [('☎', '(555) 214-7830'), ('✉', 'emma.carter@email.com'), ('⌂', 'Austin, TX'), ('in', 'linkedin.com/in/emmacarter')]:
        P(L, f'**{ic}**   {tx}', 9, color='#e8eef0', after=3)
    side_title('Skills')
    for s in ['Customer service & sales', 'POS & cash handling', 'Inventory management', 'Visual merchandising', 'Store social media', 'Excel, Canva']:
        bullet(L, s, 9, '#e8eef0', '▸', ACC, 2.5)
    side_title('Languages')
    for s in ['**English** · native', '**Spanish** · conversational']:
        P(L, s, 9, color='#e8eef0', after=3)
    side_title('Strengths')
    for s in ['Reliable and punctual', 'Calm under pressure', 'Team player']:
        bullet(L, s, 9, '#e8eef0', '▸', ACC, 2.5)

    P(R, 'EMMA', 30, True, MAIN, first=R.paragraphs[0], spacing=1, line=1.0)
    P(R, 'CARTER', 30, True, '#D48A0C', spacing=1, line=1.0, after=3)
    P(R, 'Retail Sales Associate · Fashion', 13, True, '#4a5162', after=8)

    def title(txt):
        p = P(R, txt, 11, True, MAIN, before=10, after=4, caps=True, spacing=1.2); bottom_rule(p, ACC, 12, 3)
    title('Profile')
    P(R, "Sales associate with 3 years of experience in fashion retail. Increased my store's average transaction value by **12%** "
         "in one year through personalized styling advice. Looking for a full-time role to build a loyal customer base.",
      9.8, color='#3a4150', line=1.25, align='j')
    title('Experience')
    exps = [('Sales Associate', 'ZEBRA FASHION · Austin, TX', '2023 – Present',
             ['Assisted **80 to 120 customers a day** during peak sale periods', 'Raised average transaction value by **12%** through add-on sales',
              'Trained **2 new associates** on POS and store procedures']),
            ('Sales Assistant (part-time)', 'SHOE CITY · San Marcos, TX', '2021 – 2023',
             ['Unpacked and merchandised **3 deliveries a week**, floor ready by opening', 'Balanced the register and safe at closing']),
            ('Cashier (summer job)', 'DOWNTOWN MARKET · Austin, TX', '2020',
             ['Checkout and customer service, opening and closing the store'])]
    for poste, ent, dates, items in exps:
        row_tab(R, poste, dates, 10.5, '#1f2430', '#8a90a0', w * 2 / 3 - 24, 6, 0)
        P(R, ent, 9, True, '#D48A0C', after=2, spacing=.5)
        for it in items:
            bullet(R, it, 9.5, '#3a4150', '•', ACC, 1.5)
    title('Education')
    row_tab(R, 'High School Diploma · Business track', '2021', 10.5, '#1f2430', '#8a90a0', w * 2 / 3 - 24, 4, 0)
    P(R, 'Lakeview High School · Austin, TX', 9, color='#6b7280', after=2)
    row_tab(R, 'Visual Merchandising Certificate', '2024', 10.5, '#1f2430', '#8a90a0', w * 2 / 3 - 24, 4, 0)
    P(R, 'Online · 20 hours', 9, color='#6b7280')
    title('Interests')
    P(R, 'Sustainable & thrift fashion · Running (half marathon 2024) · Photography', 9.5, color='#3a4150')
    tiny_end(d)
    save(d, 'Resume-1-Modern.docx')


# ---------------------------------------------------------------- 2. CLASSIC
def classic():
    scale(1.27, 1.26)
    MAIN, ACC = '#1b2a4a', '#b08d57'
    w, h = SIZES[PAGE]; W = w - 36
    d = doc((15, 12, 18, 18))
    first = d.add_paragraph()
    P(d, 'MICHAEL BROOKS', 26, True, MAIN, 'c', first=first, spacing=3, font='Georgia')
    P(d, 'Office & Accounting Administrator', 12.5, False, ACC, 'c', before=3, after=4, italic=True, font='Georgia')
    p = P(d, '(555) 381-0927   ·   michael.brooks@email.com   ·   Columbus, OH', 9.5, color='#5a6172', align='c', after=6)
    bottom_rule(p, ACC, 6, 8)

    def title(txt):
        p = P(d, txt, 11, True, MAIN, before=12, after=5, caps=True, spacing=2, font='Georgia'); bottom_rule(p, '#d8dce4', 4, 3)
    title('Profile')
    P(d, "Detail-oriented administrator with **6 years of experience** in small and mid-sized businesses. I handle bookkeeping, "
         "collections and payroll for 25 employees, and I'm used to cutting payment delays and making month-end numbers reliable.",
      10, color='#3a4150', line=1.3, align='j')
    title('Professional Experience')
    exps = [('**Office & Accounting Administrator** · RIVERSIDE BUILDERS (25 employees)', '2021 – Present',
             ['Bookkeeping and monthly bank reconciliations, month-end close in **5 days** instead of 12', 'Collections: average payment time down from **58 to 41 days**',
              'Payroll preparation and quarterly filings', 'Built a cash-flow dashboard used weekly by management']),
            ('**Accounting Assistant** · MOREL & PARTNERS CPA', '2018 – 2021',
             ['Managed **40 client accounts** (small businesses, contractors, freelancers)', 'Prepared sales tax returns and simplified financial statements']),
            ('**Office Assistant (internship)** · SOUTHEAST LOGISTICS', '2016 – 2018',
             ['Invoicing, vendor follow-up and digital filing'])]
    for l, r, items in exps:
        row_tab(d, l, r, 10.5, '#1f2430', '#8a90a0', W, 7, 2, bold=False)
        for it in items:
            bullet(d, it, 10, '#3a4150', '–', ACC, 1.5)
    title('Education')
    row_tab(d, '**Associate Degree in Accounting** · Columbus State CC', '2018', 10.5, '#1f2430', '#8a90a0', W, 4, 2, bold=False)
    row_tab(d, '**High School Diploma** · Westfield High School', '2016', 10.5, '#1f2430', '#8a90a0', W, 2, 2, bold=False)
    title('Skills')
    t = table(d, [W / 2, W / 2]); a, b = t.rows[0].cells
    P(a, '**Software:** QuickBooks, Excel (pivot tables, VLOOKUP)', 10, color='#3a4150', first=a.paragraphs[0], after=3)
    P(a, '**Finance:** reconciliations, AR/AP, payroll', 10, color='#3a4150', after=3)
    P(b, '**Languages:** English (native), Spanish (basic)', 10, color='#3a4150', first=b.paragraphs[0], after=3)
    P(b, '**Qualities:** accuracy, discretion, organization', 10, color='#3a4150', after=3)
    title('Interests')
    P(d, 'Volunteer treasurer of a youth basketball club (120 members) · Hiking · Chess', 10, color='#3a4150')
    save(d, 'Resume-2-Classic.docx')


# ---------------------------------------------------------------- 3. STUDENT / FIRST JOB
def student():
    scale(1.12, 1.12)
    MAIN, ACC = '#ff6b4a', '#13343b'
    w, h = SIZES[PAGE]
    d = doc((0, 10, 0, 0)); drop_first_empty(d)
    t = table(d, [w]); c = t.rows[0].cells[0]
    shade(c, '#13343b'); cell_pad(c, 14, 11, 16, 16)
    P(c, 'Sophia Martinez', 30, True, '#ffffff', first=c.paragraphs[0], line=1.0)
    P(c, 'Marketing student · looking for a **part-time job or internship**', 12, color='#F5B82E', before=4, after=6)
    P(c, '(555) 642-1183   ·   sophia.martinez@email.com   ·   Chicago, IL   ·   Available from June 1', 9.5, color='#d6e3e6')
    IW = w - 32
    body = table(d, [16, IW, 16]); c = body.rows[0].cells[1]

    def title(txt, first=False):
        kw = {'first': c.paragraphs[0]} if first else {}
        p = P(c, '■  ' + txt, 11.5, True, ACC, before=0 if first else 12, after=5, caps=True, spacing=1.2, **kw)
        p.runs[0].font.color.rgb = rgb(MAIN); return p
    title('Profile', True)
    P(c, "Second-year marketing student, hardworking and comfortable with customers. I've run the register of a busy snack bar on my own "
         "and managed a nonprofit's Instagram account (**+1,800 followers in 6 months**). Looking for a job where I can be useful from day one.",
      10, color='#3a4150', line=1.3, align='j')
    title('Education')
    row_tab(c, 'B.A. in Marketing (sophomore)', '2024 – 2028', 10.5, '#1f2430', '#8a90a0', IW, 2, 1)
    P(c, 'DePaul University · Chicago · Coursework: digital marketing, market research, statistics', 9.5, color='#6b7280', after=4)
    row_tab(c, 'High School Diploma · GPA 3.8', '2024', 10.5, '#1f2430', '#8a90a0', IW, 2, 1)
    P(c, 'Lincoln Park High School · Chicago · Honor Roll', 9.5, color='#6b7280')
    title('Experience')
    exps = [('Crew Member (summer job)', 'THE LIGHTHOUSE SNACK BAR · Lake Geneva, WI', 'Summer 2024',
             ['Took orders and ran the register alone on weekends (**up to 300 customers/day**)', 'Opening, cleaning and closing in line with food safety rules']),
            ('Communications Volunteer', 'SPORTS FOR ALL (nonprofit)', '2023 – Present',
             ['Designed Canva visuals and Instagram posts', 'Grew the account from 400 to **2,200 followers** in 6 months']),
            ('Regular Babysitter', 'Two families · Chicago', '2022 – Present',
             ['Cared for 3 children, homework help, school pick-ups'])]
    for poste, ent, dates, items in exps:
        row_tab(c, poste, dates, 10.5, '#1f2430', '#8a90a0', IW, 6, 0)
        P(c, ent, 9, True, MAIN, after=2)
        for it in items:
            bullet(c, it, 9.8, '#3a4150', '•', MAIN, 1.5)
    title('Skills & Languages')
    t3 = table(c, [IW / 2, IW / 2]); xx, yy = t3.rows[0].cells
    for col, items in ((xx, ['Canva, Instagram, TikTok', 'Word, Excel, Google Sheets', 'Cash handling & customer service']),
                       (yy, ['English · native', 'Spanish · fluent', 'French · basic'])):
        for i, s in enumerate(items):
            bullet(col, s, 9.8, '#3a4150', '✓', MAIN, 2) if i else P(col, '✓  ' + s, 9.8, color='#3a4150', first=col.paragraphs[0], after=2)
    title('Interests')
    P(c, 'Content creation · Club basketball (8 years) · World cooking', 10, color='#3a4150')
    tiny_end(d)
    save(d, 'Resume-3-Student-First-Job.docx')


# ---------------------------------------------------------------- 4. MINIMAL
def minimal():
    scale(1.1, 1.12)
    MAIN, ACC = '#111827', '#2f6f62'
    w, h = SIZES[PAGE]
    d = doc((16, 12, 18, 18)); first = d.add_paragraph()
    P(d, 'Daniel Reed', 28, True, MAIN, first=first, line=1.0)
    P(d, 'Digital Project Manager', 13, False, ACC, before=3, after=5)
    p = P(d, 'daniel.reed@email.com   |   (555) 908-4471   |   Seattle, WA   |   danielreed.com', 9.5, color='#6b7280', after=4)
    bottom_rule(p, MAIN, 12, 10)
    W1 = 38; W2 = w - 36 - W1

    def section(name, fill):
        t = table(d, [W1, W2]); a, b = t.rows[0].cells
        cell_pad(a, 9, 0, 0, 0); cell_pad(b, 9, 0, 0, 0)
        P(a, name, 9.5, True, ACC, first=a.paragraphs[0], caps=True, spacing=1.5); fill(b)

    def profile(b):
        P(b, "Digital project manager with **5 years of experience** on both agency and client side. I lead website redesigns and campaigns "
             "from brief to launch, keeping deadlines and budgets under control.", 10, color='#374151', first=b.paragraphs[0], line=1.3, align='j')

    def exp(b):
        items = [('Digital Project Manager', 'NORTHLIGHT AGENCY · Seattle', '2022 – Now',
                  ['Led **14 web projects** a year (budgets up to $120,000)', 'E-commerce redesign: conversion rate **+27%** in 4 months', 'Coordinated a team of 6 (design, dev, content)']),
                 ('Junior Project Manager', 'HARBOR & CO · Portland', '2020 – 2022',
                  ['Launched the online store and seasonal campaigns', 'Tracked KPIs and delivered monthly reports to leadership']),
                 ('Marketing Intern', 'FLOW STARTUP · Seattle', '2019',
                  ['Email campaigns and A/B tests, open rate from 18% to **26%**'])]
        for i, (poste, ent, dates, its) in enumerate(items):
            row_tab(b, poste, dates, 10.5, '#111827', '#9ca3af', W2, 0 if i == 0 else 8, 0)
            if i == 0: b._tc.remove(b.paragraphs[0]._p)
            P(b, ent, 9, color=ACC, after=2, spacing=.5)
            for it in its:
                bullet(b, it, 9.8, '#374151', '—', '#9ca3af', 1.5, 5)

    def edu(b):
        row_tab(b, 'B.A. in Communication', '2019', 10.5, '#111827', '#9ca3af', W2, 0, 0); b._tc.remove(b.paragraphs[0]._p)
        P(b, 'University of Washington', 9.5, color='#6b7280', after=4)
        row_tab(b, 'Google Analytics 4 Certification', '2023', 10.5, '#111827', '#9ca3af', W2, 2, 0)
        P(b, 'Google Skillshop', 9.5, color='#6b7280')

    def skills(b):
        P(b, 'Project management (Agile, Scrum) · Jira, Notion, Figma · WordPress, Shopify · GA4, Looker Studio · SEO', 10, color='#374151', first=b.paragraphs[0], line=1.3)

    def langs(b):
        P(b, 'English (native) · Spanish (professional) · German (basic)', 10, color='#374151', first=b.paragraphs[0])

    def inter(b):
        P(b, 'Cycling (Seattle to Portland in a day) · Tech podcasts · Repair Café volunteer', 10, color='#374151', first=b.paragraphs[0])
    for n, f in [('Profile', profile), ('Experience', exp), ('Education', edu), ('Skills', skills), ('Languages', langs), ('Interests', inter)]:
        section(n, f)
    save(d, 'Resume-4-Minimal.docx')


# ---------------------------------------------------------------- COVER LETTER
def letter():
    scale(1.0, 1.02)
    MAIN = '#13343b'
    d = doc((18, 16, 22, 22)); first = d.add_paragraph()
    P(d, 'Emma Carter', 20, True, MAIN, first=first)
    p = P(d, '(555) 214-7830  ·  emma.carter@email.com  ·  Austin, TX', 9.5, color='#6b7280', before=2, after=4)
    bottom_rule(p, '#F5B82E', 12, 8)
    P(d, 'December 3, 2026', 10, color='#6b7280', before=4, after=10)
    for l in ['Ms. Sarah Bennett', 'Hiring Manager', 'LUMEN Boutique · 120 Congress Ave', 'Austin, TX 78701']:
        P(d, l, 10, color='#374151')
    P(d, '**Re: Sales Associate position (ref. SA-2026-14)**', 10.5, color=MAIN, before=12, after=12)
    paras = [
        'Dear Ms. Bennett,',
        "Your boutique opened on Congress Avenue a year ago, and every Saturday I see the line outside your window. You need an associate "
        "who can handle those rushes without letting customer service slip, and that is exactly what I have been doing for three years.",
        "At Zebra Fashion, I assist **80 to 120 customers a day** during sale periods. By consistently suggesting the right complementary piece, "
        "I raised the store's average transaction value by **12%** in one year. I also trained two new associates on the register and opening procedures.",
        "What draws me to LUMEN is your commitment to sustainable fashion, which I share outside of work too. I would be proud to present your "
        "collections to customers looking for clothes that last, and to help turn first-time visitors into regulars.",
        "I would love to meet and discuss how I can contribute. I am available for an interview as early as next week, including late afternoons.",
        "Thank you for your time and consideration.",
        'Sincerely,',
    ]
    for t in paras:
        P(d, t, 10.5, color='#2a2f3a', after=9, line=1.35, align='j')
    P(d, 'Emma Carter', 11, True, MAIN, before=6)
    p = P(d, '', 8, before=24); bottom_rule(p, '#e5e7eb', 4, 4)
    P(d, "💡 Structure: 1. what you understood about THEIR need · 2. proof with a number that you can meet it · 3. why THEM · 4. ask for an interview. "
         "Delete this paragraph before sending.", 8.5, color='#9ca3af', italic=True, before=4)
    save(d, 'Cover-Letter.docx')


if __name__ == '__main__':
    for PAGE in SIZES:
        globals()['PAGE'] = PAGE
        modern(); classic(); student(); minimal(); letter()
    print('OK')
