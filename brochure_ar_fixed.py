"""
AI for Accounts Receivable — Swiss Minimal Edition 2026
VisaNow.AI — Enterprise Finance Intelligence Series
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether, Flowable
)
from reportlab.pdfgen import canvas as pdfcanvas
import os

W, H = A4
LM = RM = 20 * mm
TM = 20 * mm
BM = 22 * mm
FW = W - LM - RM

# ── Teal Colour Palette ──────────────────────────────────────────────────────
TEAL      = colors.HexColor('#007E8C')
TEAL_LT   = colors.HexColor('#E3F5F7')
TEAL_MID  = colors.HexColor('#009EB0')
TEAL_DARK = colors.HexColor('#005A66')
BLACK     = colors.HexColor('#111111')
GRAY_D    = colors.HexColor('#3A3A3A')
GRAY_M    = colors.HexColor('#777777')
GRAY_L    = colors.HexColor('#EBEBEB')
GRAY_BG   = colors.HexColor('#F7F7F7')
WHITE     = colors.white
GREEN     = colors.HexColor('#0A7C42')
RED       = colors.HexColor('#C0392B')
AMBER     = colors.HexColor('#B45309')
PURPLE    = colors.HexColor('#6A1B9A')
NAVY      = colors.HexColor('#1A3A6B')

# ── Typography ────────────────────────────────────────────────────────────────
def S(name, **kw):
    defaults = dict(fontName='Helvetica', fontSize=10, leading=15,
                    textColor=BLACK, spaceAfter=0, spaceBefore=0,
                    splitLongWords=True, wordWrap='CJK')
    defaults.update(kw)
    return ParagraphStyle(name, **defaults)

def styles():
    return {
        'cv_tag'    : S('cv_tag',    fontName='Helvetica', fontSize=8,
                         textColor=GRAY_M, letterSpacing=2.5),
        'cv_title1' : S('cv_title1', fontName='Helvetica', fontSize=44,
                         textColor=BLACK, leading=48),
        'cv_title2' : S('cv_title2', fontName='Helvetica-Bold', fontSize=44,
                         textColor=TEAL, leading=48),
        'cv_sub'    : S('cv_sub',    fontName='Helvetica', fontSize=12,
                         textColor=GRAY_M, leading=18),
        'ch_num'    : S('ch_num',    fontName='Helvetica', fontSize=9,
                         textColor=TEAL, letterSpacing=2),
        'ch_title'  : S('ch_title',  fontName='Helvetica-Bold', fontSize=22,
                         textColor=BLACK, leading=28, spaceAfter=4, keepWithNext=1),
        'ch_sub'    : S('ch_sub',    fontName='Helvetica', fontSize=11,
                         textColor=GRAY_M, leading=16, spaceAfter=18),
        'sec'       : S('sec',       fontName='Helvetica-Bold', fontSize=13,
                         textColor=BLACK, leading=18, spaceBefore=20, spaceAfter=6, keepWithNext=1),
        'sec_sm'    : S('sec_sm',    fontName='Helvetica-Bold', fontSize=11,
                         textColor=BLACK, leading=16, spaceBefore=14, spaceAfter=4, keepWithNext=1),
        'body'      : S('body',      fontName='Helvetica', fontSize=9.5,
                         textColor=GRAY_D, leading=15, spaceAfter=6,
                         alignment=TA_JUSTIFY),
        'body_b'    : S('body_b',    fontName='Helvetica-Bold', fontSize=9.5,
                         textColor=BLACK, leading=15, spaceAfter=4),
        'intro'     : S('intro',     fontName='Helvetica', fontSize=11,
                         textColor=GRAY_D, leading=17, spaceAfter=12,
                         alignment=TA_JUSTIFY),
        'bullet'    : S('bullet',    fontName='Helvetica', fontSize=9.5,
                         textColor=GRAY_D, leading=14, spaceAfter=3,
                         leftIndent=14, firstLineIndent=-8),
        'check'     : S('check',     fontName='Helvetica', fontSize=9.5,
                         textColor=GRAY_D, leading=14, spaceAfter=3,
                         leftIndent=14, firstLineIndent=-8),
        'th'        : S('th',        fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=WHITE, alignment=TA_LEFT),
        'th_c'      : S('th_c',      fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=WHITE, alignment=TA_CENTER),
        'td'        : S('td',        fontName='Helvetica', fontSize=8.5,
                         textColor=GRAY_D, leading=12),
        'td_b'      : S('td_b',      fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=BLACK, leading=12),
        'td_c'      : S('td_c',      fontName='Helvetica', fontSize=8.5,
                         textColor=GRAY_D, leading=12, alignment=TA_CENTER),
        'td_teal'   : S('td_teal',   fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=TEAL, leading=12),
        'td_green'  : S('td_green',  fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=GREEN, leading=12, alignment=TA_CENTER),
        'td_red'    : S('td_red',    fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=RED, leading=12, alignment=TA_CENTER),
        'caption'   : S('caption',   fontName='Helvetica', fontSize=7.5,
                         textColor=GRAY_M, alignment=TA_CENTER),
        'label'     : S('label',     fontName='Helvetica-Bold', fontSize=7.5,
                         textColor=TEAL, letterSpacing=1.5),
        'call_h'    : S('call_h',    fontName='Helvetica-Bold', fontSize=10,
                         textColor=WHITE, spaceAfter=4),
        'call_b'    : S('call_b',    fontName='Helvetica', fontSize=9,
                         textColor=colors.HexColor('#C8EEF2'), leading=14),
        'toc_ch'    : S('toc_ch',    fontName='Helvetica-Bold', fontSize=10,
                         textColor=BLACK, spaceAfter=2),
        'toc_dot'   : S('toc_dot',   fontName='Helvetica', fontSize=10,
                         textColor=GRAY_M, spaceAfter=1, leftIndent=12),
        'stat_n'    : S('stat_n',    fontName='Helvetica-Bold', fontSize=24,
                         textColor=TEAL, leading=28, alignment=TA_CENTER),
        'stat_l'    : S('stat_l',    fontName='Helvetica', fontSize=8,
                         textColor=GRAY_M, leading=11, alignment=TA_CENTER),
        'link'      : S('link',      fontName='Helvetica', fontSize=9,
                         textColor=TEAL),
        'page_title': S('page_title', fontName='Helvetica-Bold', fontSize=9,
                         textColor=GRAY_M, alignment=TA_RIGHT),
        'quote'     : S('quote',     fontName='Helvetica-Oblique', fontSize=12,
                         textColor=GRAY_D, leading=18, alignment=TA_CENTER,
                         spaceBefore=8, spaceAfter=8),
    }

ST = styles()

def B(text): return f'<b>{text}</b>'
def bul(text): return Paragraph(f'<font color="#007E8C">–</font>  {text}', ST['bullet'])
def chk(text): return Paragraph(f'<font color="#0A7C42">✓</font>  {text}', ST['check'])
def arr(text): return Paragraph(f'<font color="#007E8C">→</font>  {text}', ST['bullet'])
def sp(n=4): return Spacer(1, n * mm)
def rule(color=GRAY_L, thickness=0.5, space=4):
    return HRFlowable(width='100%', thickness=thickness, color=color,
                      spaceAfter=space, spaceBefore=space)

def stat_row(items):
    n = len(items)
    cw = FW / n
    data = [[
        [Paragraph(num, ST['stat_n']), Paragraph(label, ST['stat_l'])]
        for num, label in items
    ]]
    t = Table(data, colWidths=[cw] * n)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), GRAY_BG),
        ('TOPPADDING',    (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LINEABOVE', (0,0), (-1,0), 1.5, TEAL),
        ('LINEBELOW', (0,0), (-1,0), 0.5, GRAY_L),
        ('LINEBEFORE', (1,0), (-1,0), 0.5, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    return t

def teal_table(headers, rows, col_widths, col_align=None):
    hrow = [Paragraph(h, ST['th']) for h in headers]
    data = [hrow] + rows
    if col_align:
        for ci, al in enumerate(col_align):
            if al == 'C': data[0][ci] = Paragraph(headers[ci], ST['th_c'])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ('BACKGROUND', (0,0), (-1,0), TEAL),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 7),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]
    if col_align:
        for ci, al in enumerate(col_align):
            if al == 'C': style.append(('ALIGN', (ci,1), (ci,-1), 'CENTER'))
    t.setStyle(TableStyle(style))
    return t

def callout(title, body_lines, color=TEAL):
    lines = [Paragraph(title, ST['call_h'])]
    for ln in body_lines:
        lines.append(Paragraph(ln, ST['call_b']))
    inner = Table([[lines]], colWidths=[FW - 4*mm])
    inner.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), color),
        ('TOPPADDING',    (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LEFTPADDING',   (0,0), (-1,-1), 14),
        ('RIGHTPADDING',  (0,0), (-1,-1), 14),
        ('LINEABOVE', (0,0), (-1,0), 3, TEAL_DARK if color == TEAL else AMBER),
    ]))
    return inner

# ── Chapter Header ────────────────────────────────────────────────────────────
class ChapterHeader(Flowable):
    def __init__(self, number, title, subtitle=''):
        Flowable.__init__(self)
        self.number = number
        self.title = title
        self.subtitle = subtitle

    def wrap(self, aw, ah):
        self.aw = aw
        return aw, 50 * mm

    def draw(self):
        c = self.canv
        aw = self.aw
        h = 46 * mm
        c.setFillColor(TEAL_LT)
        c.rect(0, 0, aw, h, fill=1, stroke=0)
        c.setFillColor(TEAL)
        c.rect(0, 0, 4, h, fill=1, stroke=0)
        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(12, h - 14, f'CHAPTER {self.number}')
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 20)
        c.drawString(12, h - 34, self.title)
        if self.subtitle:
            c.setFillColor(GRAY_M)
            c.setFont('Helvetica', 9.5)
            c.drawString(12, h - 46, self.subtitle)
        c.setStrokeColor(TEAL)
        c.setLineWidth(1)
        c.line(0, 0, aw, 0)

# ── Page Canvas ───────────────────────────────────────────────────────────────
class TealCanvas(pdfcanvas.Canvas):
    def __init__(self, *args, **kwargs):
        self._pg = 0
        super().__init__(*args, **kwargs)

    def showPage(self):
        self._pg += 1
        if self._pg > 2 and self._pg < 59:
            self._draw_footer(self._pg - 2)
        super().showPage()

    def save(self):
        super().save()

    def _draw_footer(self, display_page):
        c = self
        y = BM - 12 * mm
        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(LM, BM - 4*mm, W - RM, BM - 4*mm)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica-Bold', 7.5)
        c.drawString(LM, y, 'VisaNow.AI')
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(W / 2, y, 'AI FOR ACCOUNTS RECEIVABLE  ·  2026 ENTERPRISE GUIDE  ·  visanow.ai')
        c.setFont('Helvetica', 7.5)
        c.drawRightString(W - RM, y, f'Page {display_page}')

# ── Cover ─────────────────────────────────────────────────────────────────────
class CoverPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        aw, ah = self.aw, self.ah

        c.setFillColor(WHITE)
        c.rect(-LM, -TM, W + LM + RM, H + TM + BM, fill=1, stroke=0)

        c.setFillColor(TEAL)
        c.rect(-LM, -TM, 5, H + TM + BM, fill=1, stroke=0)
        c.setFillColor(TEAL)
        c.rect(-LM, ah - 2, aw + LM + RM, 2, fill=1, stroke=0)

        c.setFillColor(TEAL_LT)
        c.rect(0, ah - 18*mm, aw, 18*mm, fill=1, stroke=0)
        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(6, ah - 10*mm, 'VISANOW.AI  ·  ENTERPRISE FINANCE INTELLIGENCE SERIES  ·  2026')

        ty = ah - 52*mm
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 8)
        c.drawString(6, ty + 8*mm, 'THE COMPLETE GUIDE TO')

        c.setFillColor(BLACK)
        c.setFont('Helvetica', 40)
        c.drawString(6, ty - 4*mm, 'AI for')

        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 40)
        c.drawString(6, ty - 26*mm, 'Accounts Receivable')

        c.setFillColor(BLACK)
        c.setFont('Helvetica', 40)
        c.drawString(6, ty - 48*mm, 'Automation')

        c.setStrokeColor(TEAL)
        c.setLineWidth(1.5)
        c.line(6, ty - 56*mm, aw * 0.62, ty - 56*mm)

        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 10.5)
        c.drawString(6, ty - 66*mm, 'A comprehensive enterprise guide to transforming cash collection')
        c.drawString(6, ty - 76*mm, 'with artificial intelligence — with vendor comparisons, DSO reduction')
        c.drawString(6, ty - 86*mm, 'frameworks, implementation playbooks, and the AI finance tools map.')

        sy = ty - 115*mm
        stats = [('$3.21B', 'AR Automation\nMarket 2026'), ('38 Days', 'Average DSO\nGlobal Enterprise'), ('2.5%', 'Revenue Lost to\nBad Debt (Manual)'), ('62%', 'Cash Application\nAI Accuracy Gain')]
        sw = (aw - 3*9) / 4
        for i, (n, l) in enumerate(stats):
            bx = i * (sw + 9)
            c.setFillColor(GRAY_BG)
            c.rect(bx, sy, sw, 24*mm, fill=1, stroke=0)
            c.setStrokeColor(GRAY_L)
            c.setLineWidth(0.5)
            c.rect(bx, sy, sw, 24*mm, fill=0, stroke=1)
            c.setFillColor(TEAL)
            c.rect(bx, sy + 24*mm - 2, sw, 2, fill=1, stroke=0)
            c.setFillColor(TEAL)
            c.setFont('Helvetica-Bold', 18)
            c.drawCentredString(bx + sw/2, sy + 13*mm, n)
            c.setFillColor(GRAY_M)
            c.setFont('Helvetica', 7.5)
            ll = l.split('\n')
            c.drawCentredString(bx + sw/2, sy + 7*mm, ll[0])
            if len(ll) > 1:
                c.drawCentredString(bx + sw/2, sy + 3*mm, ll[1])

        ay = sy - 14*mm
        c.setFillColor(TEAL_LT)
        c.rect(0, ay - 10*mm, aw, 10*mm, fill=1, stroke=0)
        c.setStrokeColor(TEAL)
        c.setLineWidth(0.5)
        c.rect(0, ay - 10*mm, aw, 10*mm, fill=0, stroke=1)
        c.setFillColor(TEAL_DARK)
        c.setFont('Helvetica-Bold', 7.5)
        c.drawString(8, ay - 4*mm, 'FOR:')
        c.setFillColor(GRAY_D)
        c.setFont('Helvetica', 7.5)
        c.drawString(26, ay - 4*mm, 'CFOs  ·  Controllers  ·  AR Managers  ·  Credit Managers  ·  Finance Directors  ·  Treasury Teams')
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 8)
        c.drawString(6, ay - 22*mm, 'visanow.ai')
        c.drawRightString(aw, ay - 22*mm, '60 pages  ·  Updated Q1 2026')


# ── TOC ───────────────────────────────────────────────────────────────────────
class TOCPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        aw, ah = self.aw, self.ah

        c.setFillColor(GRAY_BG)
        c.rect(-LM, -BM, W + LM + RM, H + TM + BM, fill=1, stroke=0)

        c.setFillColor(TEAL)
        c.rect(-LM, ah - 16*mm + TM, W + LM + RM, 16*mm, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(0, ah - 9*mm + TM, 'VISANOW.AI  ·  ENTERPRISE FINANCE INTELLIGENCE SERIES  ·  2026')

        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(0, ah - 26*mm + TM, "TABLE OF CONTENTS")
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 20)
        c.drawString(0, ah - 36*mm + TM, "What's Inside")
        c.setStrokeColor(TEAL)
        c.setLineWidth(1.5)
        c.line(0, ah - 40*mm + TM, 50*mm, ah - 40*mm + TM)

        chapters = [
            ('00', 'Executive Summary',                     'p.1'),
            ('01', 'AI Tools for AR & Finance Teams',       'p.4'),
            ('02', 'The State of AR in 2026',               'p.7'),
            ('03', 'The AR Performance Gap',                'p.10'),
            ('04', 'The Hidden Revenue Drain of Manual AR', 'p.12'),
            ('05', 'The Cash Conversion Cycle',             'p.15'),
            ('06', 'How AI Transforms AR',                  'p.17'),
            ('07', 'Core AI Technologies in AR',            'p.18'),
            ('08', 'Nine Key AI Use Cases in AR',           'p.20'),
            ('09', 'Top AI Vendor Comparison',              'p.24'),
            ('10', 'The CFO Dashboard: AR Metrics',        'p.29'),
            ('11', 'Implementation Roadmap',                'p.32'),
            ('12', 'ROI Framework & Measurement',           'p.36'),
            ('13', 'Industry Spotlight by Sector',          'p.40'),
            ('14', 'Common Challenges & Solutions',         'p.44'),
            ('15', 'Real-World Case Studies',               'p.46'),
            ('16', 'Future: Agentic AI in AR',              'p.49'),
            ('GL', 'Glossary & Resources',                  'p.52'),
        ]

        col_w = (aw - 10) / 2
        y_start = ah - 48*mm + TM
        row_h = 13*mm

        for i, (num, title, pg) in enumerate(chapters):
            col = i % 2
            row = i // 2
            x = col * (col_w + 10)
            cy = y_start - row * row_h

            c.setFillColor(GRAY_BG if i % 2 == 0 else WHITE)
            c.rect(x, cy - 9*mm, col_w, 10*mm, fill=1, stroke=0)
            c.setStrokeColor(GRAY_L)
            c.setLineWidth(0.3)
            c.rect(x, cy - 9*mm, col_w, 10*mm, fill=0, stroke=1)

            c.setFillColor(TEAL)
            c.rect(x, cy - 9*mm, 18, 10*mm, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont('Helvetica-Bold', 8)
            c.drawCentredString(x + 9, cy - 4*mm, num)

            c.setFillColor(BLACK)
            c.setFont('Helvetica-Bold', 8)
            c.drawString(x + 22, cy - 2.5*mm, title[:40])

            c.setFillColor(GRAY_M)
            c.setFont('Helvetica', 7.5)
            c.drawRightString(x + col_w - 5, cy - 6*mm, pg)

        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(0, -BM + 8*mm, aw, -BM + 8*mm)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 7.5)
        c.drawString(0, -BM + 3*mm, 'VisaNow.AI')
        c.drawCentredString(aw/2, -BM + 3*mm, 'AI FOR ACCOUNTS RECEIVABLE  ·  2026 ENTERPRISE GUIDE  ·  visanow.ai')


# ═══════════════════════════════════════════════════════════════════════════
# CHAPTERS
# ═══════════════════════════════════════════════════════════════════════════

def ch00_executive_summary():
    s = [ChapterHeader('00', 'Executive Summary',
          'DSO is the heartbeat of your business — AI is the pacemaker'), sp(6)]

    s += [Paragraph(
        'Accounts receivable is no longer a passive bookkeeping function. In 2026, AI-powered AR '
        'automation has emerged as one of the highest-impact investments available to finance '
        'teams — directly accelerating cash collection, reducing bad debt, predicting payment '
        'behaviour, and transforming the AR function from a cost centre into a strategic revenue '
        'intelligence hub. This guide is your definitive resource for understanding, evaluating, '
        'and implementing AI across the full AR cycle.', ST['intro']), sp(2)]

    s += [stat_row([
        ('$3.21B', 'AR Automation Market 2026'),
        ('38 Days', 'Average Global DSO'),
        ('2.5%', 'Revenue: Bad Debt (Manual AR)'),
        ('62%', 'Cash Application Accuracy Gain with AI'),
    ]), sp(6)]

    s += [Paragraph('Key Findings', ST['sec']), rule(), sp(2)]

    findings = [
        (B('The market is growing fast — but AR lags AP.') +
         ' The global AR automation market reached <b>$3.21 billion in 2026</b>, growing at a '
         '12.9% CAGR toward $5.8B by 2031. Despite this momentum, AR automation adoption trails '
         'AP by 3–5 years — representing an enormous untapped opportunity for finance teams that '
         'move now.'),
        (B('DSO is the primary KPI — and it is too high.') +
         ' The average enterprise DSO sits at <b>38 days globally</b>, with best-in-class '
         'AI-powered teams achieving 22–26 days. Every day of DSO reduction on $100M revenue '
         'frees approximately <b>$274,000 in working capital</b>. Reducing DSO from 38 to 28 '
         'days releases $2.74M — with no new revenue required.'),
        (B('Manual AR carries massive hidden costs.') +
         ' Beyond visible headcount costs, manual AR drives bad debt losses averaging '
         '2.0–2.5% of revenue, missed early-pay discount capture, and customer relationship '
         'damage from aggressive or inconsistent collections. AI reduces bad debt by '
         '<b>up to 40%</b> through predictive risk scoring before disputes escalate.'),
        (B('Cash application is the #1 automation win.') +
         ' Manual cash application — matching incoming payments to open invoices — consumes '
         '30–40% of AR team time. AI achieves <b>85–95% straight-through matching rates</b> '
         'vs. 45–60% manual, dramatically accelerating cash posting and bank reconciliation.'),
        (B('Collections AI delivers compounding returns.') +
         ' AI-powered collections prioritisation, dunning automation, and payment prediction '
         'increase collections efficiency by <b>25–45%</b>. Predictive models identify '
         'at-risk accounts 30–60 days before default — enabling proactive intervention that '
         'manual teams cannot match.'),
        (B('Agentic AR is the next frontier.') +
         ' Autonomous AR agents can now conduct entire collections conversations, negotiate '
         'payment plans, resolve disputes, and provide real-time cash forecasts — with minimal '
         'human intervention. Early adopters report DSO reductions of <b>8–14 days</b> and '
         'collector productivity improvements of <b>3×</b>.'),
    ]
    for f in findings:
        s += [bul(f), sp(2)]

    s += [sp(4), Paragraph('Who Should Read This Guide', ST['sec']), rule(), sp(2)]
    cw = [58*mm, FW - 58*mm]
    roles = [
        ('CFO / VP Finance', 'Understand the strategic DSO reduction case, vendor landscape, and how AI-powered AR unlocks working capital without new debt.'),
        ('Controller / Finance Director', 'Learn how AI transforms close processes, compliance controls, revenue recognition, and AR ageing management.'),
        ('AR Manager / Team Lead', 'Discover practical use cases, tool capabilities, and how to manage the transition from manual to AI-assisted collections.'),
        ('Credit Manager', 'Explore AI-driven credit risk scoring, early warning systems, and bad debt prevention frameworks.'),
        ('Treasury / Cash Management', 'See how AI-powered AR creates real-time cash flow forecasting and working capital optimisation intelligence.'),
        ('IT / Systems Team', 'Review ERP integration requirements, API architecture, data security, and implementation timelines.'),
    ]
    rows = [[Paragraph(B(r), ST['td_b']), Paragraph(d, ST['td'])] for r, d in roles]
    s += [teal_table(['Role', 'What You Will Learn'], rows, cw), sp(6)]

    s += [Paragraph('How to Use This Guide', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'This guide is structured to serve both readers who want a complete understanding of '
        'AR automation and those who need to dive directly into a specific area. Use the guide '
        'in the following ways based on your immediate priority:', ST['body']), sp(3)]

    usage_map = [
        ('Building the CFO business case for AR automation', 'Executive Summary → Chapter 03 (Performance Gap) → Chapter 12 (ROI Framework)'),
        ('Understanding which tools to use for your role', 'Chapter 01 (AI Tools Map)'),
        ('Selecting the right vendor for your organisation', 'Chapter 09 (Vendor Comparison) → Chapter 11 (Vendor Selection Scorecard)'),
        ('Designing your implementation plan', 'Chapter 11 (Implementation Roadmap) → Chapter 14 (Challenges & Solutions)'),
        ('Understanding industry-specific AR challenges', 'Chapter 13 (Industry Spotlight by Sector)'),
        ('Learning the underlying AI technology', 'Chapter 07 (Core Technologies) → Chapter 08 (Use Cases)'),
        ('Planning your metrics and KPI framework', 'Chapter 10 (CFO Dashboard) → Chapter 12 (ROI Calculator)'),
        ('Understanding future AI direction', 'Chapter 16 (Agentic AI in AR)'),
        ('Checking terms and finding further resources', 'Glossary & Resources (Chapter GL)'),
    ]
    cw_u = [FW * 0.40, FW * 0.60]
    usage_rows = [[Paragraph(B(goal), ST['td_b']), Paragraph(path, ST['td_teal'])] for goal, path in usage_map]
    s += [teal_table(['Your Immediate Priority', 'Recommended Reading Path'], usage_rows, cw_u), PageBreak()]
    return s


def ch01_ai_tools():
    s = [ChapterHeader('01', 'AI Tools for AR & Finance Teams',
         'The definitive 2026 toolkit — mapped by role across the AR function'), sp(6)]

    s += [Paragraph(
        'AI is transforming every corner of the AR function. In 2026, AR professionals who know '
        'which tools to use — and when — consistently outperform peers still relying on manual '
        'processes and spreadsheets. This chapter maps the best AI tools to specific roles and '
        'tasks, from cash application to credit risk management to revenue forecasting.', ST['intro']), sp(2)]

    # AR Automation Platforms
    s += [Paragraph('Core AR Automation Platforms', ST['sec']), rule(), sp(2)]

    ar_platforms = [
        ('HighRadius',  'highradius.com',
         'The enterprise standard for end-to-end AR automation. AI-powered cash application with 85–95% straight-through rates. Integrated collections, credit risk scoring, and deductions management. Used by 1,000+ enterprises including Unilever, Danone, and Kimberly-Clark.',
         'Large enterprises seeking unified AR automation across cash application, collections, and credit'),
        ('Billtrust',   'billtrust.com',
         'Leading AR platform with AI-driven invoice delivery, payment automation, and cash application. Business Payments Network connects to 700,000+ buyers. Strong in manufacturing, distribution, and B2B.',
         'Mid-market to enterprise companies with high invoice volumes and complex payment matching needs'),
        ('Versapay',    'versapay.com',
         'Collaborative AR platform focused on buyer-supplier payment portals. AI accelerates dispute resolution and payment matching. Network-based approach reduces DSO through collaborative invoice management.',
         'Companies seeking to transform customer payment experience and reduce dispute-driven delays'),
        ('Tesorio',     'tesorio.com',
         'AI-first cash flow forecasting and collections platform. ML models predict payment dates with high accuracy. Real-time cash position visibility. Strong integration with NetSuite, Sage Intacct, and QuickBooks.',
         'CFOs and treasury teams needing accurate cash flow forecasting driven by AR pipeline data'),
        ('YayPay (Quadient)', 'quadient.com',
         'AI-powered collections and credit management. Predictive analytics rank customer payment risk. Automated multi-channel dunning with personalisation. Strong in SaaS, technology, and professional services.',
         'Mid-market companies wanting intelligent collections automation with CRM-style customer management'),
        ('Upflow',      'upflow.io',
         'Modern AR platform for B2B SaaS and tech companies. Beautiful customer payment portals. Automated dunning sequences. Integrates natively with Stripe, Chargebee, and standard ERPs. Fast deployment.',
         'SaaS and technology companies seeking modern, developer-friendly AR automation with fast time-to-value'),
        ('Esker',       'esker.com',
         'Full order-to-cash suite including AR, collections, and cash application. AI-driven document processing. Strong global e-invoicing compliance coverage. Embedded analytics and AI Assistant.',
         'Global enterprises needing end-to-end order-to-cash automation with strong compliance coverage'),
        ('Kolleno',     'kolleno.com',
         'AI-first receivables management platform. Automated collections workflows, dispute tracking, and payment prediction. Clean UI designed for AR teams. Strong Xero, QuickBooks, and NetSuite integrations.',
         'SME to mid-market companies wanting a modern, easy-to-deploy collections and receivables platform'),
    ]

    cw = [32*mm, 28*mm, FW - 32*mm - 28*mm - 36*mm, 36*mm]
    rows = [[Paragraph(B(n), ST['td_b']),
             Paragraph(w, ST['td_teal']),
             Paragraph(d, ST['td']),
             Paragraph(bf, ST['td'])] for n, w, d, bf in ar_platforms]
    s += [teal_table(['Platform', 'Website', 'AI Capabilities', 'Best For'], rows, cw), sp(4)]

    # FP&A and forecasting
    s += [Paragraph('Cash Flow Forecasting & Financial Planning', ST['sec']), rule(), sp(2)]
    fpa_tools = [
        ('Datarails', 'datarails.com', 'Excel-native FP&A with AI. Generates variance explanations and cash flow forecasts from live AR data.', 'Excel-dependent finance teams'),
        ('Pigment', 'pigment.com', 'Most-recommended CFO planning platform in 2026. Handles ARR, bookings, and collections roll-up.', 'Growth-stage and enterprise planning'),
        ('Cube Software', 'cubesoftware.com', 'Connects ERP and AR systems to Excel/Google Sheets. Fast deployment, AI-assisted logic.', 'Mid-market rapid FP&A deployment'),
        ('Runway', 'runway.com', 'Connects sales pipeline and AR data to financial forecasts. AI scenario modelling.', 'CFOs linking revenue cycle to cash'),
    ]
    cw2 = [28*mm, 30*mm, FW - 28*mm - 30*mm - 40*mm, 40*mm]
    rows2 = [[Paragraph(B(n), ST['td_b']), Paragraph(w, ST['td_teal']), Paragraph(d, ST['td']), Paragraph(b, ST['td'])] for n, w, d, b in fpa_tools]
    s += [teal_table(['Tool', 'Website', 'Key AI Capability', 'Best For'], rows2, cw2), sp(4)]

    # Analytics & Close
    s += [Paragraph('Financial Close, Compliance & Analytics', ST['sec']), rule(), sp(2)]
    close_tools = [
        ('BlackLine', 'blackline.com', 'Enterprise close automation. AI reconciles AR sub-ledger to GL. Anomaly detection on AR ageing.', 'Large enterprises and public companies'),
        ('DataSnipper', 'datasnipper.com', 'Excel-native AI for audit sampling and AR balance testing. DocuMine for automated document review.', 'Finance and audit teams in Excel'),
        ('MindBridge', 'mindbridge.ai', 'ML analyses 100% of AR transactions for anomalies and risk signals. Continuous monitoring.', 'Internal audit and controls teams'),
        ('Power BI + Copilot', 'powerbi.microsoft.com', 'Plain-English AR dashboard queries. Auto-generates DSO trend reports and ageing analysis.', 'Microsoft-ecosystem finance teams'),
        ('AlphaSense', 'alphasense.com', 'Market intelligence AI. Monitors customer financial health signals and sector credit risk.', 'Credit managers tracking customer risk'),
    ]
    rows3 = [[Paragraph(B(n), ST['td_b']), Paragraph(w, ST['td_teal']), Paragraph(d, ST['td']), Paragraph(b, ST['td'])] for n, w, d, b in close_tools]
    s += [teal_table(['Tool', 'Website', 'Key AI Capability', 'Best For'], rows3, cw2), sp(4)]

    # Role map
    s += [Paragraph('The Complete AR AI Tools Map: Role by Role', ST['sec']), rule(), sp(2)]
    cw3 = [40*mm, FW*0.28, FW*0.37, FW*0.15]
    role_map = [
        ('CFO / Finance Director', 'DSO forecasting, cash visibility, board reporting', 'Tesorio, Pigment, AlphaSense, Datarails', '40–60% on reporting cycles'),
        ('AR Manager / Specialist', 'Collections prioritisation, cash application, dispute management', 'HighRadius, Billtrust, Versapay, Kolleno, YayPay', '70–85% on manual AR tasks'),
        ('Credit Manager', 'Credit scoring, risk monitoring, limit management', 'HighRadius Credit, Esker, AlphaSense', '50–65% on credit reviews'),
        ('Controller / Accounting', 'AR-to-GL reconciliation, revenue recognition, close', 'BlackLine, MindBridge, DataSnipper', '30–50% on close cycle'),
        ('Treasury Manager', 'Cash flow forecasting, working capital optimisation', 'Tesorio, Kyriba, HighRadius Treasury', '40–60% on cash reporting'),
        ('Financial Analyst', 'AR ageing analysis, customer risk profiling, reporting', 'Power BI + Copilot, Datarails, AlphaSense', '60% on research and reporting'),
    ]
    rows4 = [[Paragraph(B(r), ST['td_b']), Paragraph(p, ST['td']), Paragraph(t, ST['td']), Paragraph(sv, ST['td_green'])] for r, p, t, sv in role_map]
    s += [teal_table(['Role', 'Primary Pain Points', 'Recommended AI Tools', 'Time Savings'], rows4, cw3), sp(4)]

    s += [callout(
        '💡  Key Takeaway: Build an AR AI Stack, Not a Single Tool',
        ['No single tool covers the full AR function. Leading teams in 2026 build intentional stacks:',
         'one platform for cash application + collections, one for forecasting, shared intelligence tools.',
         'Start with your biggest pain point (usually cash application or DSO), prove ROI, then expand.',
         'The average enterprise uses 3–4 AI tools across the AR function.'])]

    s += [PageBreak()]
    return s


def ch02_state_of_ar():
    s = [ChapterHeader('02', 'The State of AR in 2026',
         'From reactive invoicing to proactive cash intelligence'), sp(6)]

    s += [Paragraph(
        'Accounts receivable has long been the neglected sibling of accounts payable in the '
        'automation journey. While AP automation matured through the 2020s, AR remained '
        'stubbornly manual — reliant on spreadsheet ageing reports, email chasing, and '
        'reactive dispute resolution. In 2026, that gap is closing fast, driven by AI '
        'breakthroughs in payment prediction, cash application, and autonomous collections.',
        ST['intro']), sp(2)]

    s += [Paragraph('Market Overview', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'The global AR automation market is estimated at <b>$3.21 billion in 2026</b>, projected '
        'to reach $5.8 billion by 2031 at a 12.9% CAGR. The collections management software '
        'segment alone accounts for $1.1B. BFSI (banking, financial services, and insurance) '
        'leads with 31.2% of global AR automation revenue. Mid-market enterprises are the '
        'fastest-growing segment at 17.8% CAGR, driven by cloud-native platforms reducing '
        'deployment complexity. North America holds 38% of global market share, with '
        'Europe at 29% — accelerated by e-invoicing mandates.',
        ST['body']), sp(4)]

    s += [stat_row([
        ('$3.21B', 'Global AR Market 2026'),
        ('$5.8B', 'Projected Market 2031'),
        ('12.9%', 'CAGR 2026–2031'),
        ('38 Days', 'Avg Enterprise DSO'),
    ]), sp(6)]

    s += [Paragraph('Why AR Has Lagged AP in Automation', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'AR automation has historically lagged AP for five structural reasons — each of which AI '
        'is now addressing directly:', ST['body']), sp(2)]

    reasons = [
        ('Complexity of payment matching',
         'Unlike AP where you control what you pay, AR requires matching incoming payments from '
         'thousands of customers in wildly varying formats — remittance advices, bank files, '
         'partial payments, deductions. AI-powered cash application finally solves this at scale.'),
        ('Customer relationship sensitivities',
         'Collections requires nuance. Over-aggressive chasing damages relationships; '
         'under-aggressive chasing costs cash. AI enables personalised, data-driven collections '
         'that improve both outcomes — collecting faster while preserving customer satisfaction.'),
        ('Dispute resolution complexity',
         'AR disputes involve cross-functional data: contracts, delivery records, quality issues, '
         'pricing discrepancies. AI with document understanding and NLP can now navigate this '
         'complexity autonomously, routing and resolving disputes that previously required days of '
         'manual investigation.'),
        ('Data fragmentation',
         'AR data sits across ERP, CRM, bank feeds, email, and customer portals. Until recently, '
         'integrating these into a unified intelligence layer was prohibitively complex. '
         'Modern AR platforms use AI to unify these data sources automatically.'),
        ('Revenue recognition requirements',
         'ASC 606 / IFRS 15 compliance requires careful tracking of performance obligations. '
         'AI now automates recognition schedules, identifies reclassification triggers, and '
         'flags non-standard terms — reducing close time and audit risk simultaneously.'),
    ]
    for i, (title, body) in enumerate(reasons):
        s += [KeepTogether([
            Paragraph(f'{i+1}.  {B(title)}', ST['sec_sm']),
            Paragraph(body, ST['body']),
        ]), sp(2)]

    s += [Paragraph('Key Trends Shaping AR in 2026', ST['sec']), rule(), sp(2)]
    trends = [
        ('AI Cash Application Goes Mainstream',
         '78% of large enterprises now use AI-assisted cash application, up from 52% in 2024. '
         'Straight-through posting rates of 85–95% are achievable, eliminating the #1 manual '
         'AR workload. OCR + ML reads remittance data from any format — PDF, email, EDI, '
         'bank portals — and matches to open invoices automatically.'),
        ('Predictive Collections Replaces Reactive Dunning',
         'Rule-based dunning ("send email at 30, 60, 90 days") is being replaced by AI models '
         'that predict payment dates, identify at-risk accounts, and personalise outreach. '
         'Leading platforms predict payment within ±3 days with 80%+ accuracy 30 days out.'),
        ('Credit Risk AI Integrates External Signals',
         'Modern credit scoring now combines internal payment history with external signals: '
         'news sentiment, D&B scores, supply chain data, and even social media indicators of '
         'financial stress. AI refreshes risk assessments continuously — not just at onboarding.'),
        ('AR–Treasury Integration Deepens',
         '72% of AR teams now provide real-time data feeds to treasury for cash positioning. '
         'AI-powered AR platforms generate 30/60/90-day cash forecasts with 85–92% accuracy, '
         'enabling treasury to optimise short-term borrowing and investment decisions.'),
        ('Global E-Invoicing Creates AR Compliance Pressure',
         'As 80+ countries mandate e-invoicing, AR teams face new delivery, format, and '
         'archiving requirements. AI-powered AR platforms automate compliance across jurisdictions, '
         'adapting invoice formats, signatures, and transmission protocols by country.'),
    ]
    for i, (title, body) in enumerate(trends):
        s += [KeepTogether([
            Paragraph(f'{i+1}.  {B(title)}', ST['sec_sm']),
            Paragraph(body, ST['body']),
        ]), sp(2)]

    s += [sp(4), Paragraph('The AR Adoption Gap: Why Now?', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'The single most important strategic insight for finance leaders in 2026: AR automation '
        'is still in the early majority phase. The window for competitive advantage is open — '
        'but it is closing rapidly as best-in-class DSO becomes the table stakes expectation.',
        ST['body']), sp(3)]

    gap_data = [
        ('AP Automation Adoption',    '72%', '28%', 'AP automation reached mainstream 3–5 years ago'),
        ('AR Cash Application AI',    '51%', '49%', 'Adoption accelerating; early movers have DSO advantage now'),
        ('AR Collections AI',         '38%', '62%', 'Large untapped opportunity; early adopters outperform by 10+ DSO days'),
        ('AR Credit Risk AI',         '31%', '69%', 'Most underpenetrated; high ROI available for first movers'),
        ('AR Agentic Autonomous',     '12%', '88%', 'Frontier technology; 3–5 year window to become an early adopter'),
    ]
    gap_cw = [FW*0.38, FW*0.13, FW*0.13, FW*0.36]
    gap_rows = [
        [Paragraph(fn, ST['td_b']),
         Paragraph(B(ad), ST['td_teal']),
         Paragraph(na, ST['td_red']),
         Paragraph(note, ST['td'])]
        for fn, ad, na, note in gap_data
    ]
    s += [teal_table(['AR Function', 'Adopted', 'Not Yet', 'Strategic Insight'],
                     gap_rows, gap_cw, col_align=['L','C','C','L']), PageBreak()]
    return s


def ch03_ar_performance_gap():
    s = [ChapterHeader('03', 'The AR Performance Gap',
         'The measurable distance between manual AR and AI-powered best-in-class'), sp(6)]

    s += [Paragraph(
        'The performance gap between average AR operations and AI-powered best-in-class teams '
        'is stark and widening. Understanding this gap is the starting point for any AR '
        'transformation business case — and for setting realistic improvement targets.',
        ST['intro']), sp(2)]

    s += [Paragraph('Average vs. Best-in-Class: The Key Metrics', ST['sec']), rule(), sp(2)]

    cw = [FW*0.32, FW*0.22, FW*0.24, FW*0.22]
    perf_data = [
        ('Days Sales Outstanding (DSO)',       '38 days',   '22–26 days',  '32–42% lower'),
        ('Cash application match rate',        '45–60%',    '85–95%',      '2× higher'),
        ('Collections effectiveness index',   '72–78%',    '88–95%',      '15–25 pts higher'),
        ('Bad debt as % of revenue',           '2.0–2.5%',  '0.5–0.8%',   '65–75% lower'),
        ('Average days delinquent (ADD)',      '12.4 days', '4.2 days',    '66% lower'),
        ('Dispute resolution time',            '14.2 days', '4.8 days',    '66% faster'),
        ('Time on manual cash application',   '32–38%',    '5–8%',        '85% less'),
        ('Invoice dispute rate',               '8.2%',      '2.9%',        '65% lower'),
        ('Payment prediction accuracy (30d)',  '55–60%',    '82–88%',      '35–50 pts higher'),
        ('Cost to collect per $1,000 revenue', '$14.20',    '$4.10',       '71% lower'),
    ]
    rows = [
        [Paragraph(m, ST['td_b']),
         Paragraph(a, ST['td_red']),
         Paragraph(b, ST['td_teal']),
         Paragraph(g, ST['td_green'])]
        for m, a, b, g in perf_data
    ]
    s += [teal_table(['Metric', 'Average Organisation', 'Best-in-Class (AI)', 'Improvement'],
                     rows, cw, col_align=['L','C','C','C']), sp(4)]

    s += [callout(
        '💡  The DSO Working Capital Equation',
        ['Every 1-day reduction in DSO on $100M annual revenue = $274,000 freed in working capital.',
         'Reducing DSO from 38 to 28 days on $100M revenue releases $2.74M — without new borrowing.',
         'On $500M revenue, the same 10-day DSO reduction unlocks $13.7M in cash.',
         'This is why DSO — not cost per invoice — is the primary AR KPI for CFOs.']), sp(6)]

    s += [Paragraph('Manual AR vs. AI-Powered AR: Workflow Comparison', ST['sec']), rule(), sp(2)]
    cw2 = [FW * 0.48, FW * 0.52]
    before_after = [
        ('Invoice sent via email or post; no delivery confirmation',
         'AI delivers invoice via optimal channel (email, portal, EDI); delivery confirmed instantly'),
        ('Cash receipts entered manually from bank statement',
         'AI reads bank files + remittances; 85–95% of payments matched automatically'),
        ('Collections team reviews ageing report weekly',
         'AI ranks every customer by payment risk daily; highlights highest-priority accounts'),
        ('Dunning emails sent at fixed intervals (30/60/90 days)',
         'AI personalises outreach timing, channel, and tone based on customer behaviour'),
        ('Disputes logged in spreadsheet; manually investigated',
         'AI categorises dispute type, retrieves relevant documents, routes and resolves autonomously'),
        ('Credit limits set at onboarding; reviewed annually',
         'AI continuously monitors customer financial health; adjusts credit limits dynamically'),
        ('Cash flow forecast based on scheduled due dates',
         'AI predicts actual payment dates with ±3 day accuracy; feeds real-time treasury dashboard'),
        ('Bad debt written off after 180+ days',
         'AI identifies at-risk accounts 30–60 days early; triggers intervention before default'),
        ('Month-end close requires manual AR-to-GL reconciliation',
         'AI reconciles continuously; AR sub-ledger matches GL in real time'),
        ('Revenue recognition done manually against contract terms',
         'AI maps performance obligations, automates recognition schedules per ASC 606/IFRS 15'),
    ]
    rows2 = [[Paragraph(b, ST['td']), Paragraph(a, ST['td_teal'])] for b, a in before_after]
    s += [teal_table(['Traditional Manual AR', 'AI-Powered AR'], rows2, cw2), PageBreak()]
    return s


def ch04_hidden_drain():
    s = [ChapterHeader('04', 'The Hidden Revenue Drain of Manual AR',
         'Understanding the true cost of not automating your receivables'), sp(6)]

    s += [Paragraph(
        'Manual AR creates costs and revenue leakage that extend far beyond visible headcount '
        'expenses. The hidden financial drain of unautomated receivables is often 4 to 6 times '
        'larger than the direct costs — and unlike AP, these losses compound directly against '
        'revenue, not just operational costs.', ST['intro']), sp(2)]

    s += [Paragraph('Direct vs. Hidden Revenue Drain', ST['sec']), rule(), sp(2)]

    cw = [FW*0.24, FW*0.36, FW*0.22, FW*0.18]
    drain_data = [
        ('Manual cash application',     'Staff time matching payments to invoices; posting errors requiring rework',                        '$120–$360K/yr*', 'Direct'),
        ('Collections headcount',       'FTEs chasing overdue accounts via phone and email; low value-add activity',                        '$150–$600K/yr*', 'Direct'),
        ('Bad debt write-offs',         'Unrecovered revenue from customer defaults not caught early enough',                                '2.0–2.5% revenue', 'Hidden'),
        ('Late payment losses',         'Revenue-equivalent cost of cash arriving 10–30 days late vs. due date',                            '1.2–1.8% revenue', 'Hidden'),
        ('Dispute-driven delays',       'Revenue delayed 14–45 days while disputes are manually investigated',                              '$80–$400K/yr*',  'Partial'),
        ('Lost early-pay discounts',    'Customers offering early-pay incentives that manual AR cannot efficiently manage',                 '0.5–1.0% spend', 'Hidden'),
        ('Customer attrition',          'Revenue lost from customers who stop buying due to poor billing/collections experience',           '0.5–2.0% revenue', 'Hidden'),
        ('Credit decision errors',      'Losses from extending credit to high-risk customers; opportunity cost of refusing good customers', '0.3–0.8% revenue', 'Hidden'),
        ('Audit & compliance failures', 'Revenue recognition errors triggering restatements; audit findings from poor AR controls',         '$60–$250K/yr*',  'Partial'),
        ('Staff turnover cost',         'High burnout and attrition in manual collections roles',                                           '$40–$120K/yr*',  'Hidden'),
    ]

    def vis_sty(v):
        if v == 'Direct': return ST['td']
        if v == 'Partial': return ST['td_teal']
        return ParagraphStyle('hid2', fontName='Helvetica-Bold', fontSize=8.5, textColor=RED, leading=12)

    rows = [
        [Paragraph(c, ST['td_b']),
         Paragraph(d, ST['td']),
         Paragraph(im, ST['td']),
         Paragraph(v, vis_sty(v))]
        for c, d, im, v in drain_data
    ]
    s += [teal_table(['Cost Category', 'Description', 'Annual Impact', 'Visibility'],
                     rows, cw), sp(2)]
    s += [Paragraph('* Annual estimates based on organisation with $50M revenue processing 3,000+ invoices/month.',
                    ST['caption']), sp(4)]

    s += [Paragraph('The Real Cost to Collect', ST['sec']), rule(), sp(2)]
    s += [Paragraph('When all costs are included, the true cost of manual AR collections is far higher than most teams acknowledge:', ST['body']), sp(2)]

    costs = [
        'Best-in-class AI-powered AR: ' + B('$4.10 per $1,000 revenue collected') + ' (technology, oversight, exceptions)',
        'Average organisation (partially automated): ' + B('$8.50–$11.00 per $1,000 revenue'),
        'Fully manual AR: ' + B('$14.20–$28.00 per $1,000 revenue') + ' (including all hidden costs)',
        'For a company with ' + B('$50M revenue') + ', moving from manual to AI-powered AR represents <b>$250K–$500K</b> in annual savings',
        'For a company with ' + B('$500M revenue') + ', the savings potential reaches <b>$2.5M–$5M annually</b>',
    ]
    for c in costs:
        s += [bul(c), sp(1)]

    s += [sp(4), callout(
        '💡  The Customer Attrition Cost — Unique to AR',
        ['AP automation improves vendor relationships. AR automation improves customer relationships.',
         'Studies show that 23% of B2B customers who experience billing disputes reduce future spend.',
         '8% of disputed customers switch to a competitor within 12 months of an unresolved issue.',
         'On $50M revenue with a 5% dispute rate, this represents $575K–$800K of annual revenue risk.',
         'AI-powered dispute resolution reduces dispute resolution time from 14 days to under 5 — ',
         'protecting both cash flow and customer lifetime value simultaneously.']), sp(6)]

    s += [Paragraph('Bad Debt: The Silent Revenue Killer', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Bad debt is the most painful manifestation of manual AR failure. Unlike AP fraud '
        '(which represents an outflow), bad debt is revenue already recognised but never collected. '
        'AI addresses bad debt at every stage of the credit and collections lifecycle:',
        ST['body']), sp(3)]

    bd_stages = [
        ('Prevention (Credit Scoring AI)',  'ML models assess new customer credit risk using internal + external data signals, preventing high-risk credit extensions before losses occur. Reduces bad debt by 30–40%.'),
        ('Early Warning (Behavioural AI)',   'AI continuously monitors payment behaviour and external financial signals, flagging deteriorating customers 30–60 days before default with sufficient time for intervention.'),
        ('Active Recovery (Collections AI)','Intelligent prioritisation and multi-channel outreach maximises recovery rates on overdue accounts. AI personalises approach based on customer profile and history.'),
        ('Portfolio Analytics (Predictive)','ML models the entire AR portfolio for expected credit loss (ECL), improving IFRS 9 / ASC 326 provisioning accuracy and reducing reserve-level volatility.'),
    ]
    cw2 = [48*mm, FW - 48*mm]
    rows2 = [[Paragraph(B(st), ST['td_b']), Paragraph(de, ST['td'])] for st, de in bd_stages]
    s += [teal_table(['Stage', 'AI Capability & Impact'], rows2, cw2), PageBreak()]
    return s


def ch05_cash_conversion_cycle():
    s = [ChapterHeader('05', 'The Cash Conversion Cycle: Where AR Fits',
         'Understanding the full working capital picture — and AI\'s role in it'), sp(6)]

    s += [Paragraph(
        'Accounts receivable does not exist in isolation. AR is one of three levers in the '
        'Cash Conversion Cycle (CCC) — the financial metric that directly determines how much '
        'working capital your business consumes. Understanding this relationship is essential for '
        'any CFO or finance leader building the case for AR automation investment.',
        ST['intro']), sp(2)]

    s += [Paragraph('The Cash Conversion Cycle Formula', ST['sec']), rule(), sp(2)]

    # CCC visual as table
    cw_ccc = [FW/3]*3
    ccc_data = [
        [Paragraph('DIO', ST['stat_n']),
         Paragraph('DSO', ST['stat_n']),
         Paragraph('DPO', ST['stat_n'])],
        [Paragraph('Days Inventory Outstanding\n(How long inventory sits)', ST['stat_l']),
         Paragraph('Days Sales Outstanding\n(How long to collect)', ST['stat_l']),
         Paragraph('Days Payable Outstanding\n(How long before you pay)', ST['stat_l'])],
    ]
    ccc_t = Table(ccc_data, colWidths=cw_ccc)
    ccc_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0),(-1,-1), TEAL_LT),
        ('BACKGROUND', (1,0),(1,1), TEAL),
        ('TEXTCOLOR', (1,0),(1,1), WHITE),
        ('TOPPADDING', (0,0),(-1,-1), 10),
        ('BOTTOMPADDING', (0,0),(-1,-1), 10),
        ('ALIGN', (0,0),(-1,-1), 'CENTER'),
        ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
        ('LINEABOVE', (0,0),(-1,0), 2, TEAL),
    ]))
    s += [ccc_t, sp(3)]
    s += [Paragraph(
        '<b>CCC = DIO + DSO – DPO</b>   |   Lower CCC = less working capital tied up = more cash available.',
        ParagraphStyle('ccc_formula', fontName='Helvetica-Bold', fontSize=11, textColor=TEAL,
                       alignment=TA_CENTER, leading=16)), sp(4)]

    s += [Paragraph('The Global CCC Benchmark (2026)', ST['sec']), rule(), sp(2)]
    cw2 = [50*mm, FW*0.2, FW*0.2, FW*0.2, FW*0.2 - 50*mm + 0]
    # Recompute
    cw2 = [40*mm, FW*0.22, FW*0.22, FW*0.22, FW - 40*mm - FW*0.22*3]
    bench_data = [
        ('Retail / Consumer Goods', '34 days', '32 days', '45 days', '21 days'),
        ('Manufacturing',           '52 days', '41 days', '52 days', '41 days'),
        ('Technology / SaaS',       '12 days', '38 days', '42 days', '8 days'),
        ('Healthcare',              '8 days',  '55 days', '38 days', '25 days'),
        ('Professional Services',  '0 days',  '42 days', '35 days', '7 days'),
        ('Distribution / Logistics','28 days', '35 days', '48 days', '15 days'),
    ]
    rows2 = [
        [Paragraph(ind, ST['td_b']),
         Paragraph(dio, ST['td_c']),
         Paragraph(dso, ST['td_teal']),
         Paragraph(dpo, ST['td_c']),
         Paragraph(ccc, ST['td_c'])]
        for ind, dio, dso, dpo, ccc in bench_data
    ]
    cw2 = [48*mm, FW*0.17, FW*0.17, FW*0.17, FW - 48*mm - FW*0.51]
    s += [teal_table(['Industry', 'Avg DIO', 'Avg DSO', 'Avg DPO', 'Avg CCC'],
                     rows2, cw2, col_align=['L','C','C','C','C']), sp(4)]

    s += [Paragraph('How AI in AR Impacts the Full CCC', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'AR automation primarily attacks DSO — but its impact cascades across the entire '
        'working capital cycle. When AI reduces DSO, the compounding benefits affect every '
        'dimension of cash management:', ST['body']), sp(2)]

    impacts = [
        ('Direct DSO Reduction', TEAL,
         'AI-powered cash application, intelligent dunning, and predictive collections directly '
         'compress the time between invoice issue and cash receipt. Best-in-class teams achieve '
         'DSO of 22–26 days vs. the 38-day average — a 32–42% improvement.'),
        ('Reduced Credit Facility Reliance', GREEN,
         'Lower DSO means less cash tied up in AR. For every day of DSO reduction, '
         'organisations reduce their effective working capital financing need. A 10-day DSO '
         'reduction on $100M revenue eliminates $2.74M of required credit facility utilisation.'),
        ('Better Payment Term Negotiation', AMBER,
         'Accurate AI cash flow forecasting gives treasury confidence to offer longer payment '
         'terms to key customers as a competitive tool — without compromising cash position. '
         'This directly impacts CCC without changing collections intensity.'),
        ('AP–AR Synchronisation', NAVY,
         'When AR and AP share AI-driven cash forecasting infrastructure, treasury can '
         'synchronise payment timing on both sides — optimising DPO on outgoing payments '
         'while minimising DSO on incoming. This "dual-lever" approach maximises CCC compression.'),
        ('Inventory Financing Intelligence', PURPLE,
         'AI cash flow forecasting from AR enables more precise inventory purchasing decisions '
         '(DIO impact), reducing the need for excess stock held as a cash flow buffer. '
         'This indirect benefit is often overlooked in AR ROI calculations.'),
    ]
    for title, col, body in impacts:
        s += [KeepTogether([
            Paragraph(B(title), ParagraphStyle(f'imp_{title}', fontName='Helvetica-Bold',
                       fontSize=11, textColor=col, leading=16, spaceBefore=10, spaceAfter=4)),
            Paragraph(body, ST['body']),
        ]), sp(2)]

    s += [sp(4), callout(
        '💡  The Dual-Lever Strategy: AR + AP AI Together',
        ['Companies that automate both AR and AP with AI achieve CCC compression of 15–22 days on average.',
         'This represents the highest working capital ROI per dollar of technology investment.',
         'AR AI releases cash in (DSO reduction); AP AI optimises cash out (DPO extension).',
         'The combined effect can eliminate the need for revolving credit facilities entirely for some businesses.']), PageBreak()]
    return s


def ch06_how_ai_transforms():
    s = [ChapterHeader('06', 'How AI Transforms Accounts Receivable',
         'From reactive collections to intelligent, self-improving revenue cycle management'), sp(6)]

    s += [Paragraph(
        'The transformation from manual to AI-powered AR is a journey across four distinct '
        'maturity levels, each building on the last. Understanding this framework helps '
        'finance leaders set realistic expectations and plan their technology roadmap.',
        ST['intro']), sp(2)]

    s += [Paragraph('The Four Levels of AR Automation Maturity', ST['sec']), rule(), sp(2)]

    levels = [
        ('Level 1', 'Basic Automation', GRAY_M,
         'Electronic invoicing, basic OCR on remittances, simple email dunning at fixed intervals. '
         'Ageing reports generated from ERP. Most AR tasks still manual. Cost to collect: $18–$28/$1K.'),
        ('Level 2', 'Intelligent Automation', TEAL_MID,
         'AI cash application with 70–80% auto-match rates. Rule-based collections workflows. '
         'Credit scoring from internal data. Customer portal for self-service payments. Cost: $10–$18/$1K.'),
        ('Level 3', 'Predictive AR', TEAL,
         'ML predicts payment dates and customer risk. Personalised dunning based on behaviour profiles. '
         'Real-time cash flow forecasting. Dynamic credit limit management. Cost: $5–$10/$1K.'),
        ('Level 4', 'Autonomous / Agentic AR', TEAL_DARK,
         'AI agents handle the full AR cycle end-to-end. Autonomous collections conversations, dispute '
         'resolution, payment plan negotiation, and risk monitoring with minimal human input. Cost: $2–$5/$1K.'),
    ]

    for lnum, lname, col, desc in levels:
        bar_data = [[
            Paragraph(f'<b>{lnum}</b>', ParagraphStyle('lb', fontName='Helvetica-Bold', fontSize=10,
                       textColor=WHITE, alignment=TA_CENTER, leading=13)),
            [Paragraph(B(lname), ParagraphStyle('lh', fontName='Helvetica-Bold', fontSize=10,
                         textColor=col, leading=14)),
             Paragraph(desc, ST['body'])]
        ]]
        bar_t = Table(bar_data, colWidths=[18, FW - 18])
        bar_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(0,0), col),
            ('BACKGROUND', (1,0),(1,0), GRAY_BG),
            ('TOPPADDING', (0,0),(-1,-1), 10),
            ('BOTTOMPADDING', (0,0),(-1,-1), 10),
            ('LEFTPADDING', (0,0),(0,0), 4),
            ('LEFTPADDING', (1,0),(1,0), 10),
            ('RIGHTPADDING', (1,0),(1,0), 10),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('LINEBELOW', (0,0),(-1,0), 0.5, GRAY_L),
        ]))
        s += [bar_t, sp(2)]

    s += [sp(4), PageBreak()]
    return s


def ch07_technologies():
    s = [ChapterHeader('07', 'Core AI Technologies in AR',
         'The technology stack powering modern accounts receivable automation'), sp(6)]

    s += [Paragraph(
        'Modern AI-powered AR systems layer multiple AI disciplines together, each handling a '
        'different part of the invoice-to-cash process. This chapter explains each technology '
        'in plain business language, with specific AR applications.', ST['intro']), sp(2)]

    techs = [
        ('Optical Character Recognition (OCR) & Intelligent Document Processing (IDP)', TEAL,
         'OCR converts remittance advices, invoices, and payment notifications from any format into '
         'machine-readable data. IDP extends this with semantic understanding — it knows what a '
         'remittance advice is, regardless of format, and extracts relevant fields intelligently.',
         ['Reads remittance data from PDFs, emails, EDI files, and scanned documents',
          'Extracts payment amounts, invoice references, deduction codes, and customer identifiers',
          'Handles unstructured payments with no remittance — ML infers match from amount and date',
          'Achieves 95–99% field extraction accuracy on standard B2B payment documents']),
        ('Machine Learning for Cash Application', TEAL_MID,
         'ML algorithms learn your specific customers\' payment patterns, deduction behaviours, and '
         'remittance formats. The more transactions processed, the more accurate matching becomes — '
         'creating a compounding accuracy advantage over time.',
         ['Matches incoming payments to open invoices at 85–95% straight-through rate',
          'Handles partial payments, consolidated payments, and deduction payments automatically',
          'Learns each customer\'s unique remittance format and short-pay behaviour over time',
          'Identifies deduction types (pricing, shortage, damaged goods) without manual coding']),
        ('Predictive Analytics for Payment Behaviour', GREEN,
         'ML models analyse historical payment data, customer financial health signals, and macro '
         'indicators to predict when each customer will actually pay — not just when they should pay.',
         ['Predicts payment dates with ±3 day accuracy 30 days out for 80%+ of customers',
          'Identifies deteriorating payment behaviour 45–60 days before a customer goes delinquent',
          'Provides probability-weighted cash flow forecasts for treasury use',
          'Models expected credit loss (ECL) for IFRS 9 / ASC 326 provisioning']),
        ('Natural Language Processing (NLP) for Dispute Resolution', AMBER,
         'NLP enables AI to read and understand customer dispute communications, extract the dispute '
         'type and relevant details, and route or respond intelligently — without human intervention.',
         ['Categorises inbound dispute emails by type: pricing, short-ship, quality, duplicate',
          'Extracts relevant invoice numbers, PO references, and claimed amounts automatically',
          'Drafts contextually accurate dispute responses and resolution communications',
          'Handles supplier/customer portal queries in natural language without AR staff involvement']),
        ('Credit Risk AI & External Signal Integration', PURPLE,
         'Modern credit scoring combines internal payment history with real-time external signals '
         'to generate a continuously updated view of each customer\'s creditworthiness.',
         ['Integrates D&B, Experian, and bureau data with internal payment track record',
          'Monitors news, court filings, and social signals for early distress indicators',
          'Dynamically adjusts credit limits based on current risk score without manual review',
          'Provides sector-level risk overlays (e.g., flagging all customers in distressed industries)']),
        ('Agentic AI for Autonomous Collections', TEAL_DARK,
         'Agentic AI goes beyond automation to autonomous goal pursuit. In AR collections, agents '
         'can independently manage the entire collections lifecycle for individual customers.',
         ['Initiates, manages, and escalates collections contacts across email, SMS, and phone',
          'Negotiates payment plans within pre-approved parameters without human involvement',
          'Resolves standard disputes using company policy logic and retrieved documentation',
          'Escalates complex situations to human collectors with full context and recommended action']),
    ]

    for title, col, desc, bullets in techs:
        s += [KeepTogether([
            Paragraph(B(title), ParagraphStyle(f'tt_{col}', fontName='Helvetica-Bold',
                       fontSize=11, textColor=col, leading=16, spaceBefore=14, spaceAfter=4)),
            Paragraph(desc, ST['body']),
        ] + [bul(b) for b in bullets] + [sp(2)])]

    s += [PageBreak()]
    return s


def ch08_use_cases():
    s = [ChapterHeader('08', 'Nine Key AI Use Cases in AR',
         'Practical applications driving measurable results across the revenue cycle'), sp(6)]

    s += [Paragraph(
        'AI can be applied across every step of the accounts receivable process. The following '
        'nine use cases represent the highest-ROI applications in 2026, based on enterprise '
        'adoption data, analyst research, and vendor case studies.', ST['intro']), sp(2)]

    use_cases = [
        ('01', 'AI Cash Application Automation', TEAL,
         'The highest-volume, highest-impact AR use case. AI eliminates the manual matching '
         'of incoming payments to open invoices — transforming a 30–40% of AR team time activity '
         'into an automated background process.',
         [('How it works',
           'IDP reads remittance advices from any source (email, PDF, EDI, bank file, portal). '
           'ML matches payments to open invoices based on amount, reference, customer ID, and '
           'learned patterns. Exceptions are flagged for human review; matched items post automatically.'),
          ('Key metrics',
           'Straight-through posting rate: 85–95% AI vs. 45–60% manual. Processing speed: '
           'seconds vs. 5–20 minutes per payment. Error rate: <1% AI vs. 3–8% manual posting.'),
          ('Business impact',
           'Eliminates 30–40% of AR team workload. Cash posted same-day vs. 1–3 day lag. '
           'Bank reconciliation time reduced by 70%. Unapplied cash balance drops by 80–90%.')]),
        ('02', 'Intelligent Collections & Dunning Automation', TEAL_MID,
         'Replacing rule-based dunning sequences with AI-driven collections that predict '
         'payment behaviour, personalise outreach, and prioritise collector effort where '
         'it creates the most impact.',
         [('How it works',
           'ML scores every open invoice by payment risk daily. AI selects optimal contact timing, '
           'channel (email, SMS, phone, portal), and message tone based on customer profile and '
           'history. Automated outreach handles standard cases; high-risk accounts flagged for human collectors.'),
          ('Key metrics',
           '25–45% improvement in collections effectiveness index. DSO reduction of 5–12 days. '
           'Collector productivity improves 2–3×. High-priority account response rate increases 40%.'),
          ('Business impact',
           'Same collections results with 30–50% fewer FTEs, or significantly better results '
           'with same team. Early payment rates increase as timing and messaging improve.')]),
        ('03', 'Credit Risk Scoring & Management', PURPLE,
         'Using AI to continuously assess customer creditworthiness, set dynamic credit limits, '
         'and trigger early interventions — preventing bad debt before it occurs.',
         [('How it works',
           'ML models combine internal payment history with external bureau data, news signals, '
           'and sector risk indicators. Risk scores update automatically as new information '
           'arrives. Credit limit recommendations generated without manual analyst review.'),
          ('Key metrics',
           'Bad debt reduction: 30–40% with AI credit scoring. Credit decision time: hours vs. '
           'days. False positive rate (declining good customers) reduced by 45%.'),
          ('Business impact',
           'Finance teams accept more revenue-generating customers while taking less credit risk. '
           'Credit limits stay current without annual review cycles. Early warning triggers '
           'collections intervention 30–60 days before default.')]),
        ('04', 'Dispute & Deduction Management', AMBER,
         'AI-powered classification, routing, and resolution of invoice disputes and customer '
         'deductions — one of the most time-intensive and value-destructive manual AR activities.',
         [('How it works',
           'NLP reads dispute communications, classifies by type (price variance, short-ship, '
           'quality, duplicate, contract term disagreement). AI retrieves relevant documents, '
           'applies resolution logic, and closes standard disputes automatically. Complex '
           'disputes routed with full context.'),
          ('Key metrics',
           'Dispute resolution time: 14+ days manual → 4–6 days AI. Auto-resolution rate '
           'for standard disputes: 40–65%. Deduction coding accuracy: 92% vs. 68% manual.'),
          ('Business impact',
           'Accelerates cash collection on disputed invoices. Reduces dispute backlog. '
           'Preserves customer relationships through faster, more consistent resolution.')]),
        ('05', 'AR Ageing & Prioritisation AI', TEAL,
         'Moving beyond static weekly ageing reports to real-time, risk-adjusted AR portfolio '
         'intelligence that directs collector attention where it matters most.',
         [('How it works',
           'AI generates a dynamic risk-weighted view of the entire AR portfolio, updated daily. '
           'Each customer-invoice combination is scored for payment probability, risk of dispute, '
           'and strategic importance. Collectors see a prioritised work queue, not an ageing report.'),
          ('Key metrics',
           '60–70% of collector time re-directed to highest-risk, highest-value accounts. '
           'Recovery rate on prioritised accounts improves 25–35% vs. time-ordered follow-up.'),
          ('Business impact',
           'Same team achieves materially better DSO. Collector experience improves as '
           'they work on accounts where their intervention has the most impact.')]),
        ('06', 'Payment Prediction & Cash Flow Forecasting', GREEN,
         'Generating accurate, date-level predictions of when each customer will pay — enabling '
         'treasury to manage cash positions with unprecedented precision.',
         [('How it works',
           'ML models analyse each customer\'s historical payment behaviour patterns relative '
           'to invoice terms, seasonality, industry, and economic indicators. Models output '
           'predicted payment date distributions, not just due dates.'),
          ('Key metrics',
           'Payment prediction accuracy (30-day horizon): 82–88% within ±3 days. Cash flow '
           'forecast accuracy: improves by 30–40% vs. due-date-based forecasting.'),
          ('Business impact',
           'Treasury can optimise short-term borrowing, investment, and AP timing with '
           'real AR data. Reduces precautionary cash buffers by 15–25%.')]),
        ('07', 'Customer Self-Service Portal & Communication Automation', TEAL_MID,
         'Empowering customers to view invoices, submit disputes, make payments, and get '
         'status updates without involving AR staff — reducing inbound query volume '
         'while improving the customer payment experience.',
         [('How it works',
           'AI-powered customer portal provides 24/7 access to invoice status, payment history, '
           'and dispute submission. NLP chatbot handles common queries instantly. AI generates '
           'personalised payment communications in the customer\'s preferred format and timing.'),
          ('Key metrics',
           'AR staff time on inbound queries: reduced 60–75%. Portal payment adoption: '
           '45–65% of customers within 90 days. Dispute submission accuracy improves 40%.'),
          ('Business impact',
           'AR team freed from reactive query handling. Customers who pay via portal pay '
           'an average of 3–5 days faster than invoice-by-email customers.')]),
        ('08', 'Bad Debt Prevention & Early Warning AI', RED,
         'Using predictive AI to identify customers at heightened risk of non-payment '
         'weeks or months before default — enabling proactive intervention that manual '
         'teams cannot execute at scale.',
         [('How it works',
           'ML continuously monitors each customer\'s payment behaviour, combined with external '
           'signals (news, credit bureau changes, social indicators, sector stress). '
           'Multi-factor early warning scores trigger automated alerts and escalation workflows.'),
          ('Key metrics',
           'Customers identified at risk 30–60 days before default: 72–85% detection rate. '
           'Bad debt reduction achieved: 30–40% in first year. False positive rate: <12%.'),
          ('Business impact',
           'Finance teams shift from writing off bad debt to preventing it. Earlier intervention '
           'enables payment plan negotiation, credit limit reduction, and secured delivery '
           'terms before the customer\'s situation deteriorates further.')]),
        ('09', 'Revenue Recognition Automation', NAVY,
         'Using AI to automate the complex mapping of contract performance obligations to '
         'revenue recognition events under ASC 606 / IFRS 15 — eliminating a major manual '
         'close bottleneck.',
         [('How it works',
           'AI reads contract terms, identifies performance obligations, and maps invoice '
           'events to recognition milestones. ML flags non-standard terms requiring '
           'controller review. Automated recognition schedules update when contract '
           'modifications occur.'),
          ('Key metrics',
           'Month-end close time for AR revenue: reduced 40–60%. Recognition errors '
           'caught proactively: 85% before close vs. 45% in post-close review.'),
          ('Business impact',
           'Finance close accelerated. Restatement risk reduced. Audit preparation simplified '
           'as recognition decisions are documented automatically with supporting evidence.')]),
    ]

    for uc_num, uc_title, col, intro, sections in use_cases:
        badge_data = [[
            Paragraph(f'<b>{uc_num}</b>', ParagraphStyle('ucn', fontName='Helvetica-Bold',
                       fontSize=12, textColor=WHITE, alignment=TA_CENTER, leading=15)),
            Paragraph(B(uc_title), ParagraphStyle('uct', fontName='Helvetica-Bold',
                       fontSize=12, textColor=col, leading=16))
        ]]
        badge_t = Table(badge_data, colWidths=[20, FW - 20])
        badge_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(0,0), col),
            ('BACKGROUND', (1,0),(1,0), TEAL_LT),
            ('TOPPADDING', (0,0),(-1,-1), 8),
            ('BOTTOMPADDING', (0,0),(-1,-1), 8),
            ('LEFTPADDING', (1,0),(1,0), 10),
            ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
        ]))
        s += [badge_t, sp(1)]
        s += [Paragraph(intro, ST['body']), sp(1)]

        sub_data = [[Paragraph(B(label), ST['td_b']), Paragraph(text, ST['td'])]
                    for label, text in sections]
        sub_t = Table(sub_data, colWidths=[32*mm, FW - 32*mm])
        sub_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0),(-1,-1), [GRAY_BG, WHITE]),
            ('TOPPADDING', (0,0),(-1,-1), 5),
            ('BOTTOMPADDING', (0,0),(-1,-1), 5),
            ('LEFTPADDING', (0,0),(0,-1), 8),
            ('LEFTPADDING', (1,0),(1,-1), 10),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('LINEBELOW', (0,0),(-1,-1), 0.3, GRAY_L),
            ('LINEBEFORE', (1,0),(1,-1), 1, TEAL_LT),
        ]))
        s += [sub_t, sp(4)]

    s += [PageBreak()]
    return s


def ch09_vendor_comparison():
    s = [ChapterHeader('09', 'Top AI Vendor Comparison',
         'An objective evaluation of leading AR automation platforms in 2026'), sp(6)]

    s += [Paragraph(
        'The AR automation market includes dozens of vendors, each with different strengths, '
        'target markets, and approaches to AI. This chapter provides an objective comparison '
        'of the nine most widely adopted platforms in 2026, with profiles, strengths, '
        'limitations, and a feature comparison matrix.', ST['intro']), sp(4)]

    vendors = [
        ('HighRadius', 'Mid-Market to Enterprise',
         'The market leader for end-to-end AR automation. Purpose-built AI across cash application, '
         'collections, credit, and deductions. Freeda AI Copilot provides conversational AR '
         'intelligence. Used by Fortune 500 companies including Walmart, Anheuser-Busch, and 3M.',
         '6–12 weeks',
         'Enterprises needing best-in-class AI across the full order-to-cash cycle',
         'Premium pricing; longer implementation; can be over-engineered for simpler needs'),
        ('Billtrust', 'Mid-Market to Enterprise',
         'Comprehensive AR platform covering invoice delivery, payment networks, and cash '
         'application. Business Payments Network (BPN) connects 700,000+ buyers and sellers. '
         'Strong in manufacturing, distribution, and wholesale.',
         '6–10 weeks',
         'Companies with high B2B invoice volumes wanting network-based payment acceleration',
         'Less focused on collections and credit vs. payments; US-centric network'),
        ('Versapay', 'Mid-Market to Enterprise',
         'Collaborative AR platform focused on reducing friction in the customer payment '
         'experience. AI-driven dispute resolution. Strong customer portal and buyer-supplier '
         'collaboration capabilities. CashApp™ AI for intelligent payment matching.',
         '4–8 weeks',
         'Companies prioritising customer payment experience improvement and dispute reduction',
         'Collections and credit features less deep than HighRadius; smaller vendor ecosystem'),
        ('YayPay (Quadient)', 'SMB to Mid-Market',
         'AI-powered collections intelligence with predictive analytics ranking customer '
         'payment behaviour. Multi-channel automated dunning. CRM-style customer management. '
         'Part of the broader Quadient accounts receivable suite.',
         '3–6 weeks',
         'Mid-market companies wanting intelligent collections with CRM-style customer tracking',
         'Less sophisticated cash application AI vs. enterprise platforms; US/UK focused'),
        ('Tesorio', 'SMB to Mid-Market',
         'AI-first cash flow forecasting and collections platform. ML payment prediction '
         'with high accuracy. Real-time cash position dashboard. Designed for finance teams '
         'who need AR to feed treasury intelligence, not just collections.',
         '2–4 weeks',
         'CFOs and FP&A teams needing AR-driven cash forecasting; NetSuite, Sage, QB users',
         'Collections features less comprehensive than dedicated platforms; US-focused'),
        ('Upflow', 'SMB to Mid-Market',
         'Modern, developer-friendly AR platform for B2B SaaS and technology companies. '
         'Clean customer payment portals, automated dunning, subscription billing integration. '
         'Native integrations with Stripe, Chargebee, Recurly, and standard ERPs.',
         '1–3 weeks',
         'SaaS and technology companies needing fast deployment and modern payment experience',
         'Less suitable for complex manufacturing/distribution with deduction management needs'),
        ('Esker', 'Mid-Market to Large Enterprise',
         'Full order-to-cash suite including AI-powered cash application, collections, and '
         'AR analytics. Global e-invoicing compliance across 60+ countries. Embedded AI '
         'Assistant for AR queries. SAP-certified integration.',
         '6–12 weeks',
         'Global enterprises needing O2C automation with strong compliance and ERP integration',
         'Higher complexity and cost; implementation resource-intensive; less modern UX'),
        ('Kolleno', 'SMB to Mid-Market',
         'AI-first receivables management platform with automated collections, dispute tracking, '
         'and payment prediction. Clean interface designed for lean AR teams. Strong Xero, '
         'QuickBooks, Sage, and NetSuite connectors. Particularly strong in professional services.',
         '1–2 weeks',
         'SME to mid-market companies wanting modern, easy-to-deploy AR automation quickly',
         'Less suitable for complex enterprise needs; smaller vendor with limited global support'),
        ('Order.co', 'SMB to Mid-Market',
         'Unified platform combining procurement, AP, and AR automation. AI reconciles '
         'payments across the full order lifecycle. Strong for companies wanting a single '
         'platform across the procure-to-pay-to-collect cycle.',
         '2–4 weeks',
         'Companies wanting unified AP+AR automation in a single platform; SME-friendly',
         'AR capabilities less deep than dedicated AR specialists; primarily procurement-focused'),
    ]

    for vname, target, desc, impl, best, limits in vendors:
        vdata = [[
            [Paragraph(B(vname), ST['sec_sm']),
             Paragraph(f'Target Market: {target}', ST['label'])],
        ]]
        vhdr = Table(vdata, colWidths=[FW])
        vhdr.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(-1,-1), TEAL_LT),
            ('TOPPADDING', (0,0),(-1,-1), 6),
            ('BOTTOMPADDING', (0,0),(-1,-1), 6),
            ('LEFTPADDING', (0,0),(-1,-1), 8),
            ('LINEABOVE', (0,0),(-1,0), 2, TEAL),
        ]))

        detail_data = [
            [Paragraph('AI Features', ST['td_b']), Paragraph(desc, ST['td'])],
            [Paragraph('Implementation', ST['td_b']), Paragraph(impl, ST['td'])],
            [Paragraph('Best For', ST['td_b']), Paragraph(best, ST['td'])],
            [Paragraph('Limitations', ST['td_b']), Paragraph(limits, ST['td'])],
        ]
        detail_t = Table(detail_data, colWidths=[28*mm, FW - 28*mm])
        detail_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0),(-1,-1), [WHITE, GRAY_BG]),
            ('TOPPADDING', (0,0),(-1,-1), 5),
            ('BOTTOMPADDING', (0,0),(-1,-1), 5),
            ('LEFTPADDING', (0,0),(0,-1), 8),
            ('LEFTPADDING', (1,0),(1,-1), 8),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
        ]))
        s += [KeepTogether([vhdr, detail_t, sp(4)])]

    s += [PageBreak()]

    # Feature comparison matrix
    s += [Paragraph('Feature Comparison Matrix', ST['sec']), rule(), sp(2)]
    s += [Paragraph('✓ = Full support   ~ = Partial / add-on   — = Not available', ST['caption']), sp(3)]

    features = [
        'AI Cash Application',
        'Collections Automation',
        'Credit Risk Scoring',
        'Dispute Management',
        'Customer Portal',
        'Payment Prediction',
        'Agentic Collections',
        'Global Payments',
        'ERP Integrations (10+)',
        'Revenue Recognition AI',
        'Fast Deploy (<4 wks)',
        'Cash Flow Forecasting',
    ]
    # HR=HighRadius, BT=Billtrust, VP=Versapay, YP=YayPay, TS=Tesorio, UP=Upflow, ES=Esker, KO=Kolleno, OR=Order.co
    matrix = {
        'AI Cash Application':       ['✓','✓','✓','~','~','~','~','✓','~'],
        'Collections Automation':    ['✓','~','✓','✓','✓','✓','~','~','~'],
        'Credit Risk Scoring':       ['✓','~','~','✓','~','~','~','~','~'],
        'Dispute Management':        ['✓','~','✓','✓','~','~','~','~','~'],
        'Customer Portal':           ['✓','✓','✓','✓','✓','✓','✓','✓','✓'],
        'Payment Prediction':        ['✓','~','~','✓','✓','~','~','✓','~'],
        'Agentic Collections':       ['✓','—','~','~','—','—','~','—','—'],
        'Global Payments':           ['✓','~','~','—','—','—','✓','—','—'],
        'ERP Integrations (10+)':    ['✓','✓','✓','✓','✓','~','✓','✓','✓'],
        'Revenue Recognition AI':    ['✓','—','—','—','—','—','~','—','—'],
        'Fast Deploy (<4 wks)':      ['—','—','~','✓','✓','✓','—','✓','✓'],
        'Cash Flow Forecasting':     ['✓','~','~','✓','✓','~','~','~','~'],
    }

    def sym_style(v):
        if v == '✓': return ParagraphStyle('sv', fontName='Helvetica-Bold', fontSize=8,
                           textColor=GREEN, alignment=TA_CENTER, leading=11)
        if v == '—': return ParagraphStyle('sd', fontName='Helvetica', fontSize=8,
                           textColor=GRAY_M, alignment=TA_CENTER, leading=11)
        return ParagraphStyle('st', fontName='Helvetica', fontSize=8,
                          textColor=AMBER, alignment=TA_CENTER, leading=11)

    vendor_names = ['HighRadius', 'Billtrust', 'Versapay', 'YayPay', 'Tesorio', 'Upflow', 'Esker', 'Kolleno', 'Order.co']
    n_vendors = len(vendor_names)
    fc = FW / (n_vendors + 1)
    feat_col = FW - fc * n_vendors
    col_widths = [feat_col] + [fc] * n_vendors

    hrow = [Paragraph('Feature', ST['th'])] + [Paragraph(vn.split(' ')[0], ST['th_c']) for vn in vendor_names]
    data_rows = []
    for feat in features:
        row = [Paragraph(feat, ST['td_b'])]
        for v in matrix[feat]:
            row.append(Paragraph(v, sym_style(v)))
        data_rows.append(row)

    mat_t = Table([hrow] + data_rows, colWidths=col_widths, repeatRows=1)
    mat_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0),(-1,0), TEAL),
        ('TEXTCOLOR', (0,0),(-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1),(-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING', (0,0),(-1,-1), 5),
        ('BOTTOMPADDING', (0,0),(-1,-1), 5),
        ('LEFTPADDING', (0,0),(0,-1), 7),
        ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1),(-1,-1), 'CENTER'),
    ]))
    s += [mat_t, sp(6)]

    s += [Paragraph('How to Select the Right AR Vendor', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Selecting an AR automation vendor is one of the most consequential technology decisions '
        'a finance team will make. The wrong choice is costly to reverse. Use this evaluation '
        'scorecard to assess vendors objectively against your specific requirements:',
        ST['body']), sp(3)]

    scorecard_data = [
        ('AI cash application accuracy',       '20%', 'Run 200 of your actual remittances through a demo; measure match rate'),
        ('ERP integration quality',            '15%', 'Request reference from customer on same ERP version'),
        ('Collections intelligence depth',    '15%', 'Demo with 3 months of your actual AR ageing data'),
        ('Ease of use / collector adoption',  '12%', 'Have collections team members test the interface in the demo'),
        ('Customer portal quality',           '10%', 'Test with an actual customer during evaluation process'),
        ('Cash flow forecasting accuracy',    '8%',  'Request 90-day forecast accuracy data from vendor references'),
        ('Implementation speed',              '8%',  'Verify with 3 recent customers of similar size and ERP'),
        ('Customer support quality',          '7%',  'Test support response time and quality during evaluation'),
        ('Total cost of ownership',           '5%',  'Get fully loaded Year 1, 2, 3 cost breakdown including integration'),
    ]
    sc_cw = [FW*0.38, FW*0.08, FW*0.54]
    sc_rows = [[Paragraph(crit, ST['td_b']), Paragraph(B(wt), ST['td_teal']),
                Paragraph(test, ST['td'])] for crit, wt, test in scorecard_data]
    s += [teal_table(['Evaluation Criterion', 'Weight', 'How to Test'], sc_rows, sc_cw), PageBreak()]
    return s


def ch10_cfo_dashboard():
    s = [ChapterHeader('10', 'The CFO Dashboard: AR Metrics That Matter',
         'The KPIs that define AR performance — and how AI transforms each one'), sp(6)]

    s += [Paragraph(
        'AR performance management requires a specific set of KPIs that go beyond basic ageing '
        'buckets. This chapter defines the six core AR metrics every CFO should monitor, '
        'establishes benchmarks, and explains how AI fundamentally changes each one.',
        ST['intro']), sp(2)]

    s += [Paragraph('The Six Core AR KPIs', ST['sec']), rule(), sp(2)]

    kpis = [
        ('DSO — Days Sales Outstanding', TEAL,
         'The average number of days between invoice issue and cash receipt. The primary AR health metric.',
         [('Formula', 'DSO = (Total AR Outstanding ÷ Total Credit Sales) × Number of Days in Period'),
          ('Global Average (2026)', '38 days across all industries; Manufacturing 41d, SaaS 38d, Retail 32d'),
          ('Best-in-Class (AI)', '22–26 days — achievable with AI cash application + intelligent collections'),
          ('AI Impact', 'Every 1-day DSO reduction on $100M revenue = $274K working capital released'),
          ('Warning Threshold', 'DSO trending upward >5% quarter-over-quarter requires immediate investigation')]),
        ('CEI — Collections Effectiveness Index', TEAL_MID,
         'Measures what percentage of collectible AR was actually collected in a given period. '
         'More actionable than DSO as it measures collection effort quality, not just speed.',
         [('Formula', 'CEI = (Beginning AR + Credit Sales – Ending Total AR) ÷ (Beginning AR + Credit Sales – Ending Current AR) × 100'),
          ('Average Organisation', '72–78% CEI is typical for partially automated teams'),
          ('Best-in-Class (AI)', '88–95% CEI — AI prioritisation and personalised outreach drive this'),
          ('AI Impact', 'AI-driven prioritisation increases collector effectiveness per FTE by 2–3×'),
          ('Target', 'CEI above 90% indicates a high-performing AR function')]),
        ('ADD — Average Days Delinquent', GREEN,
         'Measures the average number of days past due that outstanding receivables are sitting. '
         'A more sensitive early warning indicator than DSO alone.',
         [('Formula', 'ADD = DSO – Best Possible DSO (BPDSO)'),
          ('Average Organisation', '12.4 days ADD across mid-market enterprises in 2026'),
          ('Best-in-Class (AI)', '4.2 days ADD — AI identifies and addresses delinquency earlier'),
          ('AI Impact', 'Predictive collections intervenes 30–45 days before delinquency escalates'),
          ('Warning Threshold', 'ADD above 15 days signals systemic collections process failure')]),
        ('Bad Debt % of Revenue', RED,
         'The percentage of revenue written off as uncollectable. The most direct measure of '
         'credit risk management quality.',
         [('Benchmark', '2.0–2.5% bad debt rate for manual AR; 0.5–0.8% for AI-powered AR'),
          ('AI Impact', 'Credit risk AI reduces bad debt by 30–40% through earlier intervention'),
          ('Industry Variation', 'Healthcare: 2.8–4.0%; B2B SaaS: 0.3–0.8%; Distribution: 1.2–2.0%'),
          ('IFRS 9 / ASC 326 Angle', 'AI improves ECL modelling accuracy, reducing provisioning volatility'),
          ('Warning Threshold', 'Bad debt >2% of revenue indicates credit or collections process breakdown')]),
        ('Cash Application Rate (Auto-Match %)', TEAL,
         'The percentage of incoming payments matched to invoices without manual intervention. '
         'A direct measure of cash application AI performance.',
         [('Average Organisation', '45–60% auto-match rate without AI; 85–95% with purpose-built AI'),
          ('AI Impact', 'Each 10% increase in auto-match rate saves approximately 0.5 FTE per $100M revenue'),
          ('Unapplied Cash Risk', 'Unmatched cash inflates DSO falsely and delays revenue recognition'),
          ('Target', '90%+ auto-match rate is achievable with modern AI cash application platforms'),
          ('Measurement', 'Track separately for electronic payments (higher) vs. check/wire (lower)')]),
        ('Dispute Rate & Resolution Time', AMBER,
         'The percentage of invoices disputed and the average time to resolve. High dispute '
         'rates indicate billing quality issues; long resolution times indicate process failures.',
         [('Average Organisation', '8.2% dispute rate; 14.2 days average resolution time'),
          ('Best-in-Class (AI)', '2.9% dispute rate; 4.8 days resolution — AI prevents and accelerates'),
          ('Revenue Impact', '1% reduction in dispute rate on $100M revenue = ~$1M faster collection'),
          ('AI Impact', 'NLP classifies and routes disputes automatically; 40–65% auto-resolved'),
          ('Root Cause', 'AI analytics identify systemic causes of disputes, enabling process fixes')]),
    ]

    for kpi_name, col, desc, metrics in kpis:
        s += [sp(2), Paragraph(B(kpi_name), ParagraphStyle(f'kpi_{kpi_name[:5]}',
               fontName='Helvetica-Bold', fontSize=12, textColor=col, leading=16,
               spaceBefore=8, spaceAfter=4))]
        s += [Paragraph(desc, ST['body']), sp(1)]
        kpi_data = [[Paragraph(B(label), ST['td_b']), Paragraph(val, ST['td'])] for label, val in metrics]
        kpi_t = Table(kpi_data, colWidths=[38*mm, FW - 38*mm])
        kpi_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0),(-1,-1), [GRAY_BG, WHITE]),
            ('TOPPADDING', (0,0),(-1,-1), 5),
            ('BOTTOMPADDING', (0,0),(-1,-1), 5),
            ('LEFTPADDING', (0,0),(0,-1), 8),
            ('LEFTPADDING', (1,0),(1,-1), 8),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
            ('LINEABOVE', (0,0),(-1,0), 1.5, col),
        ]))
        s += [kpi_t, sp(2)]

    s += [sp(4), callout(
        '💡  Building the CFO AR Dashboard: Priority Metrics',
        ['Monitor DSO and CEI weekly — they move fastest and indicate both speed and quality.',
         'Review ADD and bad debt % monthly — they reveal underlying credit and collections health.',
         'Track auto-match rate and dispute rate as leading indicators of process quality.',
         'Set targets before go-live to establish baselines; without baseline you cannot show ROI.',
         'Report all six metrics to the board quarterly with AI-before/after comparisons.']), sp(6)]

    s += [Paragraph('AR KPI Reporting Cadence', ST['sec']), rule(), sp(2)]
    s += [Paragraph('A structured reporting rhythm ensures AR KPIs are acted on, not just observed. '
                    'Use this cadence as a starting template and adapt to your organisation:', ST['body']), sp(3)]

    cadence_data = [
        ('Daily',     'Cash posted / unapplied cash balance',                  'AR Ops Lead',      'Catches posting failures same-day before they inflate DSO'),
        ('Daily',     'Top 20 overdue accounts by AI risk score',              'Collections Lead', 'Ensures highest-risk accounts receive immediate attention'),
        ('Weekly',    'DSO trend (rolling 4-week average)',                    'Finance Director', 'Early signal of collections deterioration'),
        ('Weekly',    'Dispute backlog volume and age distribution',           'AR Manager',       'Prevents disputes becoming aged write-offs'),
        ('Monthly',   'Full 6 KPI dashboard vs. prior month and AI target',   'CFO',              'Primary management reporting metric'),
        ('Monthly',   'Cash application auto-match rate by payment type',     'AR Manager',       'Monitors AI performance; flags model retraining needs'),
        ('Monthly',   'Bad debt provisions vs. actuals (IFRS 9 / ASC 326)',  'Controller',       'Ensures ECL model accuracy and reserve adequacy'),
        ('Quarterly', 'DSO vs. industry benchmark and platform targets',      'CFO',              'Strategic performance evaluation and ROI tracking'),
        ('Quarterly', 'Credit portfolio: limit utilisation, risk distribution','Credit Manager',  'Prevents credit concentration risk buildup'),
        ('Annually',  'AR automation ROI review vs. original business case',  'CFO',              'Justifies continued investment and platform expansion'),
    ]

    cw_cad = [18*mm, FW*0.37, FW*0.20, FW - 18*mm - FW*0.37 - FW*0.20]
    rows_cad = [
        [Paragraph(B(freq), ParagraphStyle(f'cf{i}', fontName='Helvetica-Bold', fontSize=8.5,
                    textColor=TEAL if freq == 'Daily' else (GREEN if freq == 'Weekly' else (AMBER if freq == 'Monthly' else PURPLE)), leading=12)),
         Paragraph(metric, ST['td']),
         Paragraph(owner, ST['td']),
         Paragraph(why, ST['td'])]
        for i, (freq, metric, owner, why) in enumerate(cadence_data)
    ]
    s += [teal_table(['Frequency', 'Metric / Report', 'Owner', 'Why It Matters'], rows_cad, cw_cad), PageBreak()]
    return s


def ch11_implementation():
    s = [ChapterHeader('11', 'Implementation Roadmap',
         'A practical 12-week plan for successful AI AR deployment'), sp(6)]

    s += [Paragraph(
        'Successful AI AR implementation follows a structured approach. Organisations that '
        'achieve the fastest ROI combine technical deployment with data quality preparation, '
        'effective change management, clear success metrics, and executive sponsorship throughout.',
        ST['intro']), sp(2)]

    s += [Paragraph('Phase 1: Foundation (Weeks 1–3)', ST['sec']), rule(), sp(2)]

    s += [Paragraph(B('Week 1: Discovery & Baseline Assessment'), ST['sec_sm'])]
    week1 = [
        'Audit current AR workflow: document all process steps, touch points, and manual activities',
        'Measure baseline metrics: DSO, CEI, ADD, bad debt %, auto-match rate, dispute rate',
        'Assess data quality: customer master, open AR ageing, historical payment data (18+ months)',
        'Map ERP and bank integration requirements; identify custom fields and non-standard data',
        'Interview AR team: identify highest pain points and resistance to change early',
    ]
    for w in week1: s += [chk(w)]
    s += [sp(3)]

    s += [Paragraph(B('Weeks 2–3: Vendor Selection & Contracting'), ST['sec_sm'])]
    week23 = [
        'Issue RFP or run structured demos; test with a sample of your actual invoices and remittances',
        'Score vendors against your specific requirements (volume, ERP, geography, primary use case)',
        'Reference check with 3+ existing customers of similar size, industry, and ERP',
        'Confirm cash application accuracy rates on a sample of your historical payment data',
        'Negotiate contract with accuracy SLAs, uptime guarantees, and data portability rights',
        'Agree on phased implementation scope: cash application first, then collections, then credit',
    ]
    for w in week23: s += [chk(w)]
    s += [sp(4)]

    s += [Paragraph('Phase 2: Deployment (Weeks 4–8)', ST['sec']), rule(), sp(2)]

    s += [Paragraph(B('Weeks 4–5: Configuration & Integration'), ST['sec_sm'])]
    week45 = [
        'Connect AR platform to ERP (SAP, Oracle, NetSuite, Dynamics, or Sage)',
        'Set up bank feed connections for cash application; configure remittance intake channels',
        'Load customer master data; configure credit limits, terms, and contact preferences',
        'Configure collections workflow rules, escalation thresholds, and approval hierarchies',
        'Complete IT security review: SOC 2 compliance, data encryption, access controls',
        'Set up customer self-service portal and configure branding/communication templates',
    ]
    for w in week45: s += [chk(w)]
    s += [sp(3)]

    s += [Paragraph(B('Weeks 6–7: AI Training & Parallel Testing'), ST['sec_sm'])]
    week67 = [
        'Load 12–18 months of historical payment data to train cash application ML models',
        'Run parallel processing: both manual and AI systems simultaneously for 2 weeks',
        'Measure AI auto-match rate on test data — target >80% before go-live',
        'Test collections prioritisation against known historical outcomes for validation',
        'Train AR team, credit team, and approvers (typically 2–4 hours per role)',
        'Pilot customer portal with 5–10 key accounts; gather feedback before broad rollout',
    ]
    for w in week67: s += [chk(w)]
    s += [sp(3)]

    s += [Paragraph(B('Week 8: Phased Go-Live'), ST['sec_sm'])]
    week8 = [
        'Start with electronic payments only — highest auto-match potential, lowest risk',
        'Maintain manual cash application as fallback for check/wire exceptions for first 2 weeks',
        'Activate collections module for top 20% of customers by outstanding AR value first',
        'Daily check-in between AR lead and vendor implementation team for first 2 weeks',
        'Monitor exception rate, auto-match rate, and any ERP posting errors daily',
    ]
    for w in week8: s += [chk(w)]
    s += [sp(4)]

    s += [Paragraph('Phase 3: Optimisation (Weeks 9–12)', ST['sec']), rule(), sp(2)]

    s += [Paragraph(B('Weeks 9–10: Performance Tuning'), ST['sec_sm'])]
    week910 = [
        'Analyse unmatched payment exceptions: identify patterns and train ML models accordingly',
        'Refine collections prioritisation rules based on first 2 weeks of live performance data',
        'Activate credit risk scoring module; compare AI recommendations to existing credit limits',
        'Begin enrolling customers in self-service portal with targeted outreach',
        'Activate cash flow forecasting; validate against treasury\'s manual cash position',
    ]
    for w in week910: s += [chk(w)]
    s += [sp(3)]

    s += [Paragraph(B('Weeks 11–12: Measurement & Scale'), ST['sec_sm'])]
    week1112 = [
        'Calculate initial ROI: compare DSO, auto-match rate, collections time vs. baseline',
        'Present performance dashboard to CFO and finance leadership',
        'Plan Phase 2 expansion: additional entity, dispute management module, or credit scoring',
        'Establish monthly AI model review cadence with vendor',
        'Document lessons learned; update change management plan for Phase 2 rollout',
    ]
    for w in week1112: s += [chk(w)]
    s += [sp(4)]

    s += [Paragraph('Critical Success Factors', ST['sec']), rule(), sp(2)]
    csf = [
        (B('Data Quality First.') + ' 18+ months of clean payment history is essential for AI model training. '
         'Poor customer master data and inconsistent ERP coding are the #1 cause of low auto-match rates at go-live. '
         'Run a data quality audit before you sign the vendor contract.'),
        (B('Cash Application Before Collections.') + ' The fastest ROI comes from cash application automation — '
         'it eliminates a high-volume daily task, posts cash faster, and improves the accuracy of '
         'the AR ageing that collections relies on. Always start here.'),
        (B('Executive Sponsorship.') + ' CFO or Finance Director must actively champion the initiative. '
         'Without senior sponsorship, change management challenges will stall adoption, '
         'particularly in transitioning collectors from manual to AI-guided workflows.'),
        (B('Measure Everything.') + ' Establish all six core AR KPIs before day one. Without pre-implementation '
         'baselines, ROI cannot be demonstrated and performance improvements cannot be attributed to AI.'),
        (B('Change Management Investment.') + ' AR automation changes job roles most visibly in collections, '
         'where staff fear replacement. 70% of implementation resources should go to people and process '
         'change, not technology. Involve the team in vendor selection.'),
    ]
    for csf_item in csf:
        s += [bul(csf_item), sp(2)]

    s += [sp(4), Paragraph('AR Integration Architecture: What Connects to What', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'A successful AR automation deployment depends on clean integration between multiple '
        'systems. Understanding the data flows and integration points before vendor selection '
        'prevents costly surprises during implementation.', ST['body']), sp(3)]

    integrations = [
        ('ERP System\n(SAP / Oracle / NetSuite / Dynamics)', TEAL,
         [('Data to AR Platform', 'Open invoices, payment terms, customer master, credit limits, GL structure'),
          ('Data from AR Platform', 'Posted cash receipts, dispute resolutions, credit decisions, dunning activity log'),
          ('Integration method', 'Pre-built certified connector (preferred) or API; avoid custom point-to-point'),
          ('Key risk', 'Real-time vs. batch sync — AR platform needs near-real-time AR ageing to function accurately')]),
        ('Banking / Treasury System', TEAL_MID,
         [('Data to AR Platform', 'Daily bank files (BAI2, MT940, CAMT.053) with all incoming payment transactions'),
          ('Data from AR Platform', 'Cash application results for bank reconciliation; forecasted cash receipts for treasury'),
          ('Integration method', 'Direct bank feed via SFTP or open banking API; treasury platform middleware'),
          ('Key risk', 'Payment file format variation across banks and geographies — test all bank feeds before go-live')]),
        ('CRM System\n(Salesforce / HubSpot / Dynamics CRM)', GREEN,
         [('Data to AR Platform', 'Customer contacts, contract values, relationship tier, strategic account flags'),
          ('Data from AR Platform', 'Payment behaviour alerts, credit risk changes, collections activity for account teams'),
          ('Integration method', 'Bidirectional API sync; collections alerts pushed to CRM activity timeline'),
          ('Key risk', 'Duplicate customer records between ERP and CRM — resolve master data ownership before integration')]),
        ('Customer Portals / EDI Networks', AMBER,
         [('Data to AR Platform', 'Invoice acknowledgements, remittance advices, dispute submissions, payment confirmations'),
          ('Data from AR Platform', 'Invoice delivery status, payment status queries, dispute resolution responses'),
          ('Integration method', 'EDI (X12 820, EDIFACT REMADV) for large buyers; REST API for modern portals'),
          ('Key risk', 'Large enterprise customers with unique EDI requirements — budget for per-customer mapping')]),
        ('Email & Communication Platforms', NAVY,
         [('Data to AR Platform', 'Inbound customer emails with payment remittances, disputes, and status queries'),
          ('Data from AR Platform', 'Automated dunning emails, dispute acknowledgements, payment confirmation notices'),
          ('Integration method', 'Email parsing via IMAP/SMTP; NLP reads and classifies inbound email content'),
          ('Key risk', 'Email deliverability — collections emails must not be caught in spam filters; configure SPF/DKIM')]),
    ]

    for int_name, col, int_details in integrations:
        name_parts = int_name.split('\n')
        s += [KeepTogether([
            Paragraph(B(name_parts[0]) + (f'<br/><font color="#777777"><i>{name_parts[1]}</i></font>' if len(name_parts) > 1 else ''),
                ParagraphStyle(f'in_{int_name[:5]}', fontName='Helvetica-Bold', fontSize=11,
                               textColor=col, leading=16, spaceBefore=10, spaceAfter=4)),
        ])]
        int_data = [[Paragraph(B(label), ST['td_b']), Paragraph(val, ST['td'])] for label, val in int_details]
        int_t = Table(int_data, colWidths=[30*mm, FW - 30*mm])
        int_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0),(-1,-1), [TEAL_LT if col == TEAL else GRAY_BG, WHITE]),
            ('TOPPADDING', (0,0),(-1,-1), 5),
            ('BOTTOMPADDING', (0,0),(-1,-1), 5),
            ('LEFTPADDING', (0,0),(0,-1), 8),
            ('LEFTPADDING', (1,0),(1,-1), 8),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
            ('LINEABOVE', (0,0),(-1,0), 1.5, col),
        ]))
        s += [int_t, sp(3)]

    s += [PageBreak()]
    return s


def ch12_roi():
    s = [ChapterHeader('12', 'ROI Framework & Measurement',
         'How to build the AR business case and track returns from AI investment'), sp(6)]

    s += [Paragraph(
        'Only 22% of CFOs report clear, measurable ROI from AI investments — not because the '
        'ROI is absent, but because organisations fail to establish baselines and measure the '
        'right metrics. The AR ROI case is compelling: DSO reduction, bad debt elimination, '
        'and staff productivity together deliver returns of 300–600% in Year 1.', ST['intro']), sp(2)]

    s += [Paragraph('The Four-Part AR ROI Framework', ST['sec']), rule(), sp(2)]

    roi_parts = [
        ('Working Capital Release (DSO Reduction)', TEAL,
         ['DSO reduction directly frees trapped working capital without new revenue',
          'Every 1-day DSO reduction on $100M revenue = $274,000 released',
          'Freed capital reduces credit facility utilisation — saving financing costs',
          'Working capital release can fund the AR platform itself within months']),
        ('Revenue Protection (Bad Debt & Dispute Prevention)', RED,
         ['Bad debt elimination: AI reduces write-offs by 30–40% in Year 1',
          'Dispute-driven revenue acceleration: faster resolution = faster payment',
          'Customer retention value: fewer billing disputes = lower attrition',
          'Early payment discount capture: additional 0.5–1.5% of eligible revenue']),
        ('Operational Cost Savings', GREEN,
         ['Cash application labour: 30–40% of AR team time eliminated',
          'Collections efficiency: 2–3× productivity improvement per FTE',
          'Credit review time: 50–65% reduction with AI-assisted scoring',
          'Finance close acceleration: AR sub-ledger closes 1–2 days faster monthly']),
        ('Risk Mitigation Value', PURPLE,
         ['Regulatory compliance risk: automated ASC 606/IFRS 15 recognition tracking',
          'Audit preparation: AI maintains complete audit trail automatically',
          'Credit concentration risk: portfolio-level AI monitoring prevents overexposure',
          'Fraud prevention: AI detects payment diversion attempts in real time']),
    ]

    cw_roi = [FW * 0.5, FW * 0.5]
    for i in range(0, len(roi_parts), 2):
        row_parts = roi_parts[i:i+2]
        cells = []
        for title, col, bullets in row_parts:
            cell_content = [Paragraph(B(title), ParagraphStyle(f'rp_{i}',
                             fontName='Helvetica-Bold', fontSize=10, textColor=col, leading=14))]
            for b in bullets:
                cell_content.append(Paragraph(f'<font color="#007E8C">✓</font>  {b}', ST['check']))
            cells.append(cell_content)
        if len(cells) == 1: cells.append([Paragraph('', ST['body'])])
        rt = Table([cells], colWidths=cw_roi)
        rt.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(-1,-1), GRAY_BG),
            ('TOPPADDING', (0,0),(-1,-1), 10),
            ('BOTTOMPADDING', (0,0),(-1,-1), 10),
            ('LEFTPADDING', (0,0),(-1,-1), 10),
            ('RIGHTPADDING', (0,0),(-1,-1), 10),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('LINEBEFORE', (1,0),(1,-1), 1, WHITE),
        ]))
        s += [rt, sp(2)]

    s += [sp(4), Paragraph('ROI Calculator: Quick Estimate', ST['sec']), rule(), sp(2)]
    s += [Paragraph('Replace the example values with your actual figures to build the AR investment case:', ST['body']), sp(3)]

    calc_data = [
        ('Annual revenue',                           '$100,000,000',    '___________'),
        ('Current DSO',                              '38 days',         '___________'),
        ('Target DSO with AI',                       '26 days',         '___________'),
        ('Bad debt as % of revenue (current)',       '1.8%',            '___________'),
        ('Expected bad debt reduction',              '35%',             '___________'),
        ('AR FTEs (cash application + collections)', '6.0 FTEs',        '___________'),
        ('Average FTE fully-loaded cost',            '$75,000/yr',      '___________'),
        ('', '', ''),
        ('Working capital release (DSO reduction)',  '12 days × $274K = $3,288,000', '___________'),
        ('Bad debt saving (35% of 1.8% × $100M)',   '$630,000',        '___________'),
        ('FTE productivity gain (3× → 2 FTEs freed)', '2.0 × $75K = $150,000', '___________'),
        ('Dispute acceleration (1% faster collection)', '$180,000',     '___________'),
        ('', '', ''),
        ('TOTAL ANNUAL BENEFIT',                     '$4,248,000',      '___________'),
        ('Typical annual platform cost',             '$80,000–$250,000','___________'),
        ('NET ROI (Year 1)',                         '$4.0M–$4.2M',     '___________'),
    ]

    calc_rows = []
    for label, example, blank in calc_data:
        if label == '':
            calc_rows.append([Paragraph('', ST['td']), Paragraph('', ST['td']), Paragraph('', ST['td'])])
        else:
            calc_rows.append([
                Paragraph(label, ST['td_b'] if 'TOTAL' in label or 'NET' in label else ST['td']),
                Paragraph(example, ST['td_teal'] if 'TOTAL' in label or 'NET' in label else ST['td']),
                Paragraph(blank, ST['td']),
            ])

    calc_cw = [FW * 0.52, FW * 0.28, FW * 0.20]
    calc_t = Table(calc_rows, colWidths=calc_cw)
    calc_t.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0),(-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING', (0,0),(-1,-1), 5),
        ('BOTTOMPADDING', (0,0),(-1,-1), 5),
        ('LEFTPADDING', (0,0),(0,-1), 7),
        ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0),(-1,-1), 'TOP'),
        ('BACKGROUND', (0, calc_rows.__len__()-3),(2, calc_rows.__len__()-3), TEAL_LT),
        ('LINEABOVE', (0, calc_rows.__len__()-3),(-1, calc_rows.__len__()-3), 1.5, TEAL),
    ]))
    s += [calc_t, sp(4)]

    s += [Paragraph('DSO Sensitivity Analysis: Working Capital Impact by Revenue Size', ST['sec']), rule(), sp(2)]
    s += [Paragraph('Use the table below to estimate working capital released at different DSO improvement levels and revenue sizes. All values in USD.', ST['body']), sp(3)]

    revenues = ['$25M', '$50M', '$100M', '$250M', '$500M', '$1B']
    dso_reductions = ['5 days', '8 days', '10 days', '12 days', '15 days', '20 days']
    # Working capital released = Revenue / 365 × DSO days
    revenue_vals = [25e6, 50e6, 100e6, 250e6, 500e6, 1000e6]
    dso_vals = [5, 8, 10, 12, 15, 20]

    def fmt_wc(rev, dso):
        val = rev / 365 * dso
        if val >= 1e6: return f'${val/1e6:.1f}M'
        return f'${val/1e3:.0f}K'

    sens_headers = ['DSO Reduction'] + revenues
    sens_rows = []
    for di, ddays in enumerate(dso_vals):
        row = [Paragraph(B(dso_reductions[di]), ST['td_b'])]
        for rev in revenue_vals:
            row.append(Paragraph(fmt_wc(rev, ddays),
                ST['td_green'] if ddays >= 10 else ST['td_c']))
        sens_rows.append(row)

    fc_s = FW / (len(revenues) + 1)
    feat_col_s = FW - fc_s * len(revenues)
    sens_cw = [feat_col_s] + [fc_s] * len(revenues)
    s += [teal_table(sens_headers, sens_rows, sens_cw, col_align=['L'] + ['C']*len(revenues)), sp(4)]

    s += [callout(
        '💡  Beyond Working Capital: The Financing Cost Savings',
        ['Every dollar of working capital released reduces reliance on revolving credit facilities.',
         'At a 6% cost of capital, $3M of released working capital saves $180,000/yr in financing cost.',
         'This financing saving compounds: lower borrowing → stronger balance sheet → better credit terms.',
         'Include financing cost savings in all AR ROI calculations — they are often 15–25% of total return.',
         'For CFOs presenting to boards: the DSO reduction story + financing savings = the most compelling ROI frame.']), sp(6)]

    s += [Paragraph('Building the AR Business Case for the Board', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Only 22% of CFOs succeed in obtaining board approval for AR automation investment in the '
        'first attempt. The primary reason for rejection is not that the ROI is unclear — it is '
        'that the business case is framed in operational language rather than strategic financial '
        'language. Use the following framework to build a board-ready AR investment case:',
        ST['body']), sp(3)]

    bc_sections = [
        ('Frame the Problem in Board Language',
         'Boards respond to strategic framing, not operational detail. Lead with working capital, '
         'not process efficiency. The statement "Reducing our DSO from 38 to 26 days releases '
         '$3.3M in working capital on our $100M revenue base" lands better than "AI will automate '
         'cash application." Connect directly to the company\'s strategic priorities: growth capital, '
         'credit facility reduction, or debt paydown.',
         ['Present DSO gap vs. industry benchmark — boards understand competitive context',
          'Quantify working capital release in absolute dollars at current revenue levels',
          'Show financing cost savings from reduced credit facility reliance',
          'Frame bad debt reduction as margin protection, not operational improvement']),
        ('Lead with a Concrete 12-Month Projection',
         'Present a month-by-month cash release projection for the first year, showing the ramp '
         'from go-live to full AI capability. Boards prefer phased reality over aggressive Year 1 '
         'promises. A credible "12 months to 10-day DSO reduction = $2.7M released" beats an '
         'aggressive "immediate $5M benefit" that triggers scepticism.',
         ['Month 1–2: cash application live; posting speed improves; no DSO impact yet',
          'Month 3–4: collections AI live; DSO begins declining 1–2 days/month',
          'Month 5–6: credit AI live; bad debt provisioning improves',
          'Month 7–12: full optimisation; DSO target achieved; working capital released']),
        ('Address Risk Proactively',
         'Boards will ask about implementation risk, vendor dependency, and what happens if the '
         'AI underperforms. Prepare crisp answers: phased rollout reduces risk, vendor SLAs protect '
         'performance, and parallel running during go-live ensures zero downtime.',
         ['Implementation risk: phased rollout (cash application first) limits exposure',
          'Vendor risk: SLA penalties for accuracy shortfalls protect the organisation',
          'Data risk: AR data remains in ERP; vendor only accesses a working copy',
          'Downside scenario: even at 70% of projected benefit, ROI is still positive in Year 1']),
        ('Show the Alternative Cost',
         'The most compelling board argument is often the cost of inaction. Model what happens '
         'to DSO and bad debt if the organisation does not automate while competitors do. '
         'Show that maintaining the status quo has an increasing cost as the talent market '
         'for manual AR staff tightens and customer payment expectations shift.',
         ['Competitor DSO comparison: what is your DSO vs. industry best-in-class?',
          'Headcount growth required to maintain current AR quality as revenue scales',
          'Customer experience deterioration risk from slow dispute resolution',
          'Increasing audit and compliance exposure from manual controls']),
    ]

    for bc_title, bc_body, bc_bullets in bc_sections:
        s += [KeepTogether([
            Paragraph(B(bc_title), ST['sec_sm']),
            Paragraph(bc_body, ST['body']),
        ] + [chk(b) for b in bc_bullets] + [sp(3)])]

    s += [PageBreak()]
    return s


def ch13_industry_spotlight():
    s = [ChapterHeader('13', 'Industry Spotlight: AR Challenges by Sector',
         'How AI addresses the unique receivables dynamics of four key industries'), sp(6)]

    s += [Paragraph(
        'AR is not one-size-fits-all. The challenges, KPIs, and AI use cases that matter most '
        'vary significantly by industry. This chapter examines the four sectors with the most '
        'distinct AR dynamics — and the AI approaches delivering the best results in each.',
        ST['intro']), sp(4)]

    sectors = [
        ('Retail & FMCG: The Deduction Management Challenge', TEAL,
         'Retail and consumer goods companies face a unique AR challenge: trade deductions. '
         'Retailers routinely deduct from invoice payments for pricing discrepancies, promotional '
         'allowances, shortage claims, damage claims, and compliance violations. '
         'For a $200M FMCG supplier, deductions can represent 8–15% of gross revenue — and '
         'managing them manually is a full-time job for teams of analysts.',
         [('Primary AR challenge', 'Deduction volume, complexity, and manual resolution time'),
          ('Average deduction rate', '8–15% of gross revenue; 60–70% are invalid and should be disputed'),
          ('Manual cost', '2–3 FTEs per $100M revenue dedicated exclusively to deduction management'),
          ('Key AI use case', 'Deduction classification (AI identifies promo allowance vs. shortage vs. pricing), validity scoring, automated dispute generation, and resolution tracking'),
          ('AI result', '40–60% reduction in deduction resolution time; 25–35% improvement in invalid deduction recovery rate'),
         ],
         ['Key vendors with retail deduction strength: HighRadius, Billtrust, Esker, Deductions Manager by Model N',
          'Integration with trade promotion management (TPM) systems is essential for full automation',
          'AI identifies recurring deduction patterns, enabling upstream root cause elimination']),
        ('Manufacturing: Complex POs, Partial Shipments & Multi-Line Matching', TEAL_MID,
         'Manufacturing AR is complicated by complex purchase order structures, partial shipment '
         'billing, multi-line invoice reconciliation, and long payment terms. A single customer '
         'may have dozens of open POs with thousands of line items, and partial shipments '
         'create cascading matching challenges that manual AR cannot handle efficiently.',
         [('Primary AR challenge', 'Multi-line PO matching, partial shipment billing, and long DSO (41-day average)'),
          ('Typical DSO range', '35–55 days; heavily influenced by customer payment terms (Net 45–90 common)'),
          ('Key manual bottleneck', 'Cash application matching on partial PO payments; dispute management on line-item discrepancies'),
          ('Key AI use case', 'Intelligent cash application matching on partial POs; multi-line reconciliation AI; proactive collections on large, long-outstanding balances'),
          ('AI result', '45–60% reduction in unmatched cash; DSO reduction of 6–10 days; 30% fewer disputes'),
         ],
         ['Customer concentration risk monitoring: AI alerts when a single customer represents >15% of AR',
          'Payment terms optimisation: AI identifies customers who consistently pay early, enabling dynamic discount offers',
          'Project billing: AI tracks milestone completion against revenue recognition for project-based manufacturers']),
        ('SaaS & Subscription: Churn Prediction & Revenue Recognition', PURPLE,
         'SaaS and subscription businesses face an AR landscape unlike any other sector. '
         'Revenue recognition is governed by complex contract terms. Churn risk is the primary '
         'business threat. And collections dynamics are unique: customers who stop paying '
         'are usually signalling cancellation intent, not mere payment difficulty.',
         [('Primary AR challenge', 'Subscription revenue recognition (ASC 606), churn prediction, and failed payment recovery'),
          ('Unique dynamic', 'Payment failure often precedes churn by 30–60 days — making AR the earliest churn signal'),
          ('Key AI use case #1', 'Failed payment recovery automation: AI retries at optimal intervals, sends personalised recovery sequences, offers flexible payment options — recovering 40–70% of failed payments automatically'),
          ('Key AI use case #2', 'Churn prediction from AR signals: customers who start paying late, dispute frequency rises, or payment amounts drop are flagged for success team intervention before formal cancellation'),
          ('Key AI use case #3', 'Revenue recognition automation: AI maps contract modifications, usage-based billing, and multi-element arrangements to ASC 606 recognition schedules automatically'),
         ],
         ['Best platforms for SaaS AR: Upflow, YayPay, Tesorio, Chargebee + Stripe Billing',
          'Failed payment recovery sequences should be personalised by customer tier and contract value',
          'AI-generated dunning for SaaS should feel like customer success communication, not collections']),
        ('Healthcare: Insurance Claims, Reimbursements & Compliance', RED,
         'Healthcare AR operates in a uniquely complex regulatory and payment environment. '
         'Revenue comes primarily from insurance payers rather than direct customers, creating '
         'a claims-based AR cycle governed by coding accuracy, medical necessity, and '
         'payer-specific adjudication rules. DSO in healthcare averages 45–65 days.',
         [('Primary AR challenge', 'Claims denial management, payer adjudication complexity, and HIPAA compliance requirements'),
          ('Average DSO', '45–65 days; best-in-class with AI: 32–38 days'),
          ('Revenue leakage', 'Average denial rate: 8–12% of submitted claims; 30–60% of denials never re-submitted, representing permanent revenue loss'),
          ('Key AI use case #1', 'Claims denial prediction: AI identifies high-denial-risk claims before submission, corrects coding errors proactively — reducing initial denial rate by 30–40%'),
          ('Key AI use case #2', 'Denial management automation: AI categorises denied claims, identifies appeal paths, and automates re-submission for standard denial types — recovering 45–65% of initially denied revenue'),
          ('Key AI use case #3', 'Patient billing AI: personalised payment plans, propensity-to-pay scoring, and HIPAA-compliant communication automation for patient balance collections'),
         ],
         ['Key healthcare AR platforms: Waystar, Experian Health, HighRadius Health, nThrive',
          'HIPAA data handling requirements apply to all AR platforms processing patient data',
          'Payer contract management AI identifies underpayments from complex fee schedules automatically']),
        ('Distribution & Logistics: High Volume, Tight Margins, Complex Terms', GREEN,
         'Distribution and logistics companies face high invoice volumes, complex freight billing, '
         'thin margins, and customer concentration risk. A single logistics customer can represent '
         '15–25% of total revenue, making aggressive collections a relationship risk. DSO in '
         'distribution averages 35 days — better than manufacturing, but with far less use of '
         'available AI tools to drive further improvement.',
         [('Primary AR challenge', 'High invoice volume with freight billing complexity; customer concentration making aggressive collections risky'),
          ('Typical DSO range', '28–45 days; carriers and 3PLs tend toward 35–40 days average'),
          ('Key manual bottleneck', 'Fuel surcharge adjustments, accessorial charge disputes, and weight/dimensions corrections create significant dispute volume'),
          ('Key AI use case', 'Automated freight invoice validation before billing (preventing disputes at source), combined with relationship-aware collections that treats top accounts differently from transactional ones'),
          ('AI result', 'Dispute rate reduced 40–55% through pre-billing validation; DSO reduction of 5–8 days'),
         ],
         ['Carrier Invoice AI validates accessorial charges, fuel surcharges, and weight-based rates against contract automatically',
          'Customer segmentation in collections: AI applies different dunning intensity by customer tier and revenue concentration',
          'Cash application complexity is high in logistics — multiple invoice types, partial payments, and accessorial adjustments all require AI matching capability']),
        ('Professional Services & Consulting: Time-Based Billing', NAVY,
         'Professional services firms — consulting, legal, accounting, engineering, staffing — '
         'face AR challenges unique to time-based and milestone billing. Invoices are often '
         'large, infrequent, and contested based on work quality or scope disagreements. '
         'DSO in professional services averages 42 days, with significant variance by firm size '
         'and sector. Collections sensitivity is high: aggressive chasing can damage the '
         'long-term client relationships that the firm depends on.',
         [('Primary AR challenge', 'Large, infrequent invoices with high dispute rates; collections sensitivity due to ongoing client relationships'),
          ('Typical DSO range', '35–55 days; consulting firms commonly see 45–65 days on large engagements'),
          ('Key manual bottleneck', 'Manual matching of time & expenses to invoices; disputes over billing accuracy and scope; delayed approvals from client procurement'),
          ('Key AI use case #1', 'Billing accuracy AI: automatically validates time entries against contract rates, flags billing anomalies before invoice issue — reducing dispute rate by 30–45% through cleaner original invoices'),
          ('Key AI use case #2', 'Relationship-aware collections: AI personalises collections approach by client tier, relationship depth, and strategic importance — ensuring large strategic clients receive white-glove treatment while transactional clients are handled via automated channels'),
          ('Key AI use case #3', 'Engagement-level cash forecasting: AI predicts collection probability for each active engagement based on client payment history, project milestone status, and approval pipeline'),
         ],
         ['Work-in-progress (WIP) AI tracking ensures unbilled work is invoiced promptly, reducing billing lag by 40%',
          'AI dispute prevention: pre-invoice client approval workflows catch scope disagreements before payment delay',
          'Integration with project management tools (Mavenlink, Workday PSA, Salesforce Professional Services) is essential',
          'Collections sequencing must respect partner-level client ownership — AI routes escalations to relationship owners, not generic collections team']),
    ]

    for sec_title, col, intro, metrics, bullets in sectors:
        s += [Paragraph(B(sec_title), ParagraphStyle(f'sec_{sec_title[:5]}',
               fontName='Helvetica-Bold', fontSize=13, textColor=col, leading=18,
               spaceBefore=16, spaceAfter=6))]
        s += [rule(color=col), sp(2)]
        s += [Paragraph(intro, ST['body']), sp(3)]

        met_data = [[Paragraph(B(label), ST['td_b']), Paragraph(val, ST['td'])] for label, val in metrics]
        met_t = Table(met_data, colWidths=[38*mm, FW - 38*mm])
        met_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0),(-1,-1), [TEAL_LT, WHITE]),
            ('TOPPADDING', (0,0),(-1,-1), 5),
            ('BOTTOMPADDING', (0,0),(-1,-1), 5),
            ('LEFTPADDING', (0,0),(0,-1), 8),
            ('LEFTPADDING', (1,0),(1,-1), 8),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
            ('LINEABOVE', (0,0),(-1,0), 1.5, col),
        ]))
        s += [met_t, sp(3)]
        for b in bullets:
            s += [bul(b)]
        s += [sp(4)]

    s += [PageBreak()]
    return s


def ch14_challenges():
    s = [ChapterHeader('14', 'Common Challenges & Solutions',
         'What gets in the way of AR automation — and how high-performing teams overcome it'), sp(6)]

    challenges = [
        ('Data Quality: The #1 Barrier', TEAL,
         '85% of AI leaders cite data quality as the most significant implementation challenge. '
         'In AR, poor customer master data (duplicate records, missing contact info, incorrect '
         'payment terms) directly reduces AI matching accuracy and collections effectiveness.',
         ['Conduct a customer master data audit before implementation — typically 25–35% of records have issues',
          'Standardise payment term coding across ERP entities before AI training begins',
          'Implement data validation at point of entry for new customer onboarding',
          'Use AI deduplication tools to clean existing customer master data automatically',
          'Set data quality KPIs as part of AR team performance metrics going forward']),
        ('Historical Payment Data Gaps', TEAL_MID,
         'AI cash application models require 12–18 months of payment history to achieve '
         'high auto-match rates. Companies with poor historical data documentation, recent '
         'ERP migrations, or limited transaction history face slower model training timelines.',
         ['Prioritise 18+ months of clean payment history over shorter, messier datasets',
          'During parallel testing, human corrections feed the AI model — accelerating learning',
          'For new customers (no history), use industry/sector average patterns initially',
          'Negotiate accuracy SLAs that ramp up: 70% at go-live, 85% at 90 days, 90%+ at 6 months']),
        ('Change Management & Collections Team Resistance', GREEN,
         'AR automation creates the most visible job role changes in the collections team. '
         'Collectors who have worked relationship-based accounts for years may resist AI '
         'prioritisation that reassigns their portfolios algorithmically.',
         ['Communicate early and honestly: AI handles prioritisation; humans manage complex negotiations',
          'Position AI as a tool that makes collectors more effective — not one that replaces them',
          'Involve senior collectors in vendor selection and workflow design',
          'Track and celebrate individual productivity improvements driven by AI',
          'Start AI-assisted collections on lower-value accounts to build confidence']),
        ('ERP Integration Complexity', AMBER,
         'Legacy ERP systems — particularly on-premise SAP, Oracle, or Dynamics — can add '
         '4–8 weeks to implementation timelines and require significant IT involvement. '
         'Custom AR workflows add additional complexity.',
         ['Involve IT from week one, not week six',
          'Prioritise vendors with pre-built, certified integrations for your specific ERP version',
          'Budget for integration work: typically $5,000–$25,000 depending on ERP complexity',
          'Phase the integration: cash application first (simpler), collections and credit later']),
        ('Customer Portal Adoption', PURPLE,
         'Self-service payment portals only deliver value if customers use them. Adoption '
         'rates vary significantly by customer segment — large enterprise customers may '
         'prefer EDI; SMB customers often default to email invoicing.',
         ['Identify your top 50 customers by AR volume for initial portal rollout',
          'Offer early payment incentives for portal registrations in the first 90 days',
          'Ensure portal is mobile-optimised — many AP contacts review invoices on mobile',
          'Measure adoption monthly; trigger outreach campaigns for non-adopting high-value accounts']),
        ('Measurement & ROI Attribution', TEAL,
         'Finance teams that do not measure baseline AR KPIs before implementation cannot '
         'demonstrate ROI afterward — the most common reason AR automation projects lose '
         'executive support in Year 2.',
         ['Measure all six core AR KPIs (DSO, CEI, ADD, bad debt %, auto-match rate, dispute rate) pre-implementation',
          'Establish a monthly AR performance dashboard starting at go-live',
          'Report ROI to CFO monthly for the first 6 months; quarterly thereafter',
          'Separate AI-driven improvement from external factors (economic conditions, customer mix changes)',
          'Calculate both hard ROI (DSO × working capital release) and soft ROI (FTE redeployment)']),
    ]

    for ch_title, col, intro, solutions in challenges:
        s += [Paragraph(B(ch_title), ParagraphStyle(f'ch_{ch_title[:5]}',
               fontName='Helvetica-Bold', fontSize=12, textColor=col,
               leading=17, spaceBefore=14, spaceAfter=4))]
        s += [Paragraph(intro, ST['body']), sp(2)]
        s += [Paragraph('Solutions:', ST['body_b'])]
        for sol in solutions:
            s += [chk(sol)]
        s += [sp(3)]

    s += [PageBreak()]
    return s


def ch15_case_studies():
    s = [ChapterHeader('15', 'Real-World Case Studies',
         'How leading organisations are achieving results with AI-powered AR'), sp(6)]

    s += [Paragraph(
        'The following case studies are compiled from published vendor materials, industry '
        'reports, and analyst research. They illustrate the range of outcomes achievable '
        'with AI AR automation across different industries, sizes, and starting points.',
        ST['intro']), sp(4)]

    cases = [
        ('Global Food & Beverage Manufacturer — Deductions Management at Scale',
         'Consumer Goods  ·  $4.8B Revenue',
         'A major US food manufacturer processed 12,000+ deductions monthly from retail customers '
         'including Walmart, Costco, and Target. The deductions team of 22 FTEs spent 85% of their '
         'time on manual coding, chasing backup documentation, and processing dispute paperwork. '
         'Recovery rate on invalid deductions was below 40%.',
         [('→', 'Deployed AI deduction management platform integrated with SAP S/4HANA'),
          ('→', 'AI classifies 95% of deductions automatically by type and validity'),
          ('→', 'Automated dispute letters generated and submitted within 24 hours of deduction'),
          ('→', '10-week implementation with phased rollout by retailer')],
         [('22 → 9 FTEs', 'Deduction team size'),
          ('38% → 71%', 'Invalid deduction recovery rate'),
          ('18 days → 5 days', 'Deduction resolution time'),
          ('$8.2M/yr', 'Additional recovered revenue')]),
        ('B2B SaaS Scale-Up — Reducing Churn Through AR Intelligence',
         'Technology / SaaS  ·  $85M ARR',
         'A fast-growing B2B SaaS company had a 6.2% monthly payment failure rate and was losing '
         '18% of payment-failed accounts to churn within 60 days — a significant portion of which '
         'was recoverable. The 4-person finance team spent 2+ days per month manually managing '
         'failed payment recovery.',
         [('→', 'Implemented AI-powered subscription billing and AR platform integrated with Stripe'),
          ('→', 'Automated multi-channel failed payment recovery sequences (email, SMS, in-app)'),
          ('→', 'Churn risk scoring from AR signals; alerts to customer success team'),
          ('→', '2-week deployment; zero ERP integration required')],
         [('6.2% → 2.1%', 'Monthly payment failure rate'),
          ('18% → 6%', 'Post-failure churn rate'),
          ('$2.1M/yr', 'Additional ARR retained via recovery'),
          ('2 days/mo → 3 hours/mo', 'Finance time on payment recovery')]),
        ('Regional Wholesale Distributor — DSO Transformation',
         'Distribution  ·  $320M Revenue',
         'A wholesale distributor serving 4,800 customers had a DSO of 44 days — well above the '
         '35-day industry average. The 8-person AR team processed payments manually, ran weekly '
         'ageing reports, and could only actively follow up on the top 150 accounts by outstanding '
         'balance. Bad debt write-offs averaged $2.8M annually.',
         [('→', 'Deployed AI cash application with automated bank feed integration'),
          ('→', 'Collections AI prioritised all 4,800 accounts daily by payment risk score'),
          ('→', 'Automated dunning for low-risk accounts; collectors focused on high-risk'),
          ('→', 'Credit AI replaced annual credit review cycle with continuous monitoring')],
         [('44 → 28 days', 'DSO reduction'),
          ('$4.9M', 'Working capital released'),
          ('$2.8M → $0.9M', 'Annual bad debt write-offs'),
          ('87%', 'Cash application auto-match rate at 6 months')]),
        ('Healthcare System — Claims Denial & Patient Collections',
         'Healthcare  ·  $1.2B Revenue',
         'A regional healthcare system with 8 hospitals faced a 11.4% initial claims denial rate, '
         'with $18M in denied revenue annually. Only 35% of denied claims were re-submitted. '
         'Patient collections were handled by an external agency taking 25–30% of recovered amounts '
         'on accounts over 120 days.',
         [('→', 'Implemented AI claims management platform integrated with Epic EHR'),
          ('→', 'Pre-submission AI scrubbing reduced coding errors before payer submission'),
          ('→', 'Automated denial management with AI-generated appeal letters by denial type'),
          ('→', 'Patient propensity-to-pay scoring and personalised payment plan offers')],
         [('11.4% → 6.8%', 'Initial denial rate'),
          ('35% → 82%', 'Denial re-submission rate'),
          ('$11.4M', 'Additional annual revenue recovered'),
          ('DSO: 58 → 41 days', 'AR cycle time improvement')]),
    ]

    for case_title, context, situation, approach, results in cases:
        # Header
        hdr_data = [[
            Paragraph(B(case_title), ST['sec_sm']),
            Paragraph(context, ST['label']),
        ]]
        hdr_t = Table(hdr_data, colWidths=[FW])
        hdr_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(-1,-1), TEAL_LT),
            ('TOPPADDING', (0,0),(-1,-1), 8),
            ('BOTTOMPADDING', (0,0),(-1,-1), 4),
            ('LEFTPADDING', (0,0),(-1,-1), 10),
            ('LINEABOVE', (0,0),(-1,0), 2, TEAL),
        ]))

        # Content: situation + approach (left) | results (right)
        approach_list = [Paragraph(f'<font color="#007E8C">{sym}</font>  {text}', ST['bullet'])
                         for sym, text in approach]
        results_list = []
        for num, label in results:
            results_list.append(Paragraph(
                f'<font color="#007E8C"><b>{num}</b></font>',
                ParagraphStyle('rn', fontName='Helvetica-Bold', fontSize=16,
                               textColor=TEAL, leading=20, alignment=TA_CENTER)))
            results_list.append(Paragraph(label,
                ParagraphStyle('rl', fontName='Helvetica', fontSize=8,
                               textColor=GRAY_M, leading=11, alignment=TA_CENTER)))

        body_data = [[
            [Paragraph(B('Situation'), ST['td_b']),
             Paragraph(situation, ST['td']),
             sp(2),
             Paragraph(B('Approach'), ST['td_b'])] + approach_list,
            results_list,
        ]]
        body_cw = [FW * 0.62, FW * 0.38]
        body_t = Table(body_data, colWidths=body_cw)
        body_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(0,0), WHITE),
            ('BACKGROUND', (1,0),(1,0), TEAL),
            ('TOPPADDING', (0,0),(-1,-1), 10),
            ('BOTTOMPADDING', (0,0),(-1,-1), 10),
            ('LEFTPADDING', (0,0),(0,0), 10),
            ('LEFTPADDING', (1,0),(1,0), 10),
            ('RIGHTPADDING', (0,0),(0,0), 10),
            ('VALIGN', (0,0),(-1,-1), 'TOP'),
            ('LINEBELOW', (0,0),(-1,0), 0.5, GRAY_L),
        ]))

        s += [KeepTogether([hdr_t, body_t, sp(5)])]

    s += [PageBreak()]
    return s


def ch16_future():
    s = [ChapterHeader('16', 'Future: Agentic AI in AR',
         'From automation to autonomous revenue cycle intelligence'), sp(6)]

    s += [Paragraph(
        'The AR automation market is entering its most transformative phase. Agentic AI — '
        'systems that autonomously pursue goals, make decisions, and adapt without constant '
        'human direction — is moving from pilot to production in leading finance organisations. '
        'In AR, this means AI that does not just process payments but actively manages the '
        'entire revenue cycle: collecting, negotiating, forecasting, and optimising.',
        ST['intro']), sp(2)]

    s += [Paragraph('What Makes AR AI "Agentic"?', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Traditional AR automation follows rules: if invoice is 30 days overdue, send reminder '
        'email. Agentic AR AI understands goals, plans multi-step actions, chooses the right '
        'tools, adapts to customer responses, and improves from outcomes:', ST['body']), sp(3)]

    cw2 = [FW * 0.30, FW * 0.34, FW * 0.36]
    scenarios = [
        ('Customer short-pays invoice',
         'Creates exception in queue; waits for AP team to investigate',
         'Agent identifies deduction type, retrieves POD and PO, calculates valid vs. invalid amounts, files dispute or accepts — within hours'),
        ('Customer misses payment by 7 days',
         'Sends standard 7-day dunning email to all overdue customers',
         'Agent reviews customer history, checks if pattern is new, selects personalised message, offers payment plan if high-risk, escalates if large balance'),
        ('New customer credit application',
         'Credit analyst pulls bureau report; manual scoring takes 2–5 days',
         'Agent retrieves bureau data + news signals, scores against policy, recommends limit with rationale, flags for human approval if borderline'),
        ('Month-end: 400 open invoices',
         'AR manager reviews ageing report; manually prioritises 20 accounts to call',
         'Agent priorities all 400 by risk × value × urgency, handles 300 with automated outreach, flags 100 for human collectors with full briefing'),
        ('Customer disputes invoice pricing',
         'AP email goes to disputes inbox; investigated manually over 10–14 days',
         'Agent reads dispute email, retrieves contract pricing, compares to invoice, resolves or escalates with full documentation within 2 hours'),
    ]
    rows = [
        [Paragraph(sc, ST['td_b']),
         Paragraph(tr, ST['td']),
         Paragraph(ag, ST['td_teal'])]
        for sc, tr, ag in scenarios
    ]
    s += [teal_table(['Scenario', 'Traditional Automation', 'Agentic AI Response'],
                     rows, cw2), sp(4)]

    s += [Paragraph('Market Reality: Agentic AR in 2026', ST['sec']), rule(), sp(2)]
    facts = [
        'Only ' + B('28% of organisations') + ' report significant ROI from agentic AI today — but 58% expect returns within 1–3 years',
        'HighRadius, Billtrust, and Versapay launched dedicated AR agent capabilities in 2025–2026',
        'Early agentic AR adopters report DSO reductions of ' + B('8–14 days') + ' and collector productivity of ' + B('3× or higher'),
        'The AI agents market grows from $8.4B in 2026 to $47.1B by 2030 — AR and collections are top-3 deployment functions',
        B('Autonomous negotiation') + ' of payment plans is now live in production at several enterprise deployments — within pre-approved parameters',
        'AI-generated dispute resolution letters achieve ' + B('90%+ acceptance rate') + ' on standard deduction types without human review',
    ]
    for f in facts:
        s += [bul(f), sp(1)]

    s += [sp(4), Paragraph('Four-Year AR Outlook (2026–2030)', ST['sec']), rule(), sp(2)]

    outlook = [
        ('2026', 'AI Mainstream',
         'AI cash application and intelligent collections become standard. 75%+ of AR teams using AI. '
         'First agentic deployments in leading organisations. E-invoicing compliance drives technology investment.'),
        ('2027', 'Agentic Expansion',
         'Autonomous collections agents reach production at enterprise scale. AI handles 65%+ of standard '
         'AR communications without human involvement. Payment prediction accuracy exceeds 90%.'),
        ('2028', 'AR as Revenue Intelligence',
         'AR transforms from collections function to real-time revenue intelligence hub. AI agents '
         'monitor customer financial health, optimise credit terms dynamically, and feed board-level '
         'cash forecasts with daily accuracy.'),
        ('2030', 'Continuous Revenue Cycle',
         'Month-end AR close becomes obsolete — AR reconciles in real time. AI maintains continuous '
         'cash position. Human AR professionals focus entirely on strategy, complex negotiations, '
         'and judgment-intensive credit decisions.'),
    ]

    for year, phase, desc in outlook:
        row_data = [[
            [Paragraph(B(year), ParagraphStyle('yr', fontName='Helvetica-Bold', fontSize=18,
                         textColor=WHITE, alignment=TA_CENTER, leading=22)),
             Paragraph(phase, ParagraphStyle('ph', fontName='Helvetica', fontSize=8,
                         textColor=colors.HexColor('#C8EEF2'), alignment=TA_CENTER, leading=11))],
            Paragraph(desc, ST['body']),
        ]]
        row_t = Table(row_data, colWidths=[30*mm, FW - 30*mm])
        row_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0),(0,0), TEAL),
            ('BACKGROUND', (1,0),(1,0), TEAL_LT),
            ('TOPPADDING', (0,0),(-1,-1), 10),
            ('BOTTOMPADDING', (0,0),(-1,-1), 10),
            ('LEFTPADDING', (0,0),(0,0), 4),
            ('LEFTPADDING', (1,0),(1,0), 12),
            ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
            ('LINEBELOW', (0,0),(-1,0), 1, WHITE),
        ]))
        s += [row_t, sp(1)]

    s += [sp(6), Paragraph('Responsible AI in Collections: The Governance Imperative', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'As AI becomes more autonomous in collections, finance teams must address a growing set '
        'of governance, compliance, and ethical considerations. Agentic collections systems '
        'that communicate with customers, negotiate payment terms, and make credit decisions '
        'carry regulatory and reputational implications that technology alone cannot manage.',
        ST['body']), sp(3)]

    governance_items = [
        ('Fair Lending & Credit Discrimination Risk',
         'AI credit scoring models trained on historical data can inadvertently encode past '
         'discriminatory patterns. Under ECOA (US) and equivalent regulations globally, '
         'credit decisions must be explainable and non-discriminatory. Ensure any AI credit '
         'scoring vendor provides full model explainability and regular bias audits.',
         ['Require vendors to provide model explainability for adverse credit decisions',
          'Conduct regular disparate impact testing on credit decisions by customer segment',
          'Document AI credit decision logic for regulatory audit readiness']),
        ('Collections Compliance (FDCPA / FCA)',
         'In consumer-facing businesses, AI collections communications must comply with debt '
         'collection regulations — including contact frequency limits, required disclosures, '
         'and cease-communication obligations. B2B is generally less regulated, but professional '
         'communication standards still apply.',
         ['Configure AI dunning systems to respect contact frequency limits by jurisdiction',
          'Maintain human oversight for all escalated collections communications',
          'Audit AI-generated communications for compliance quarterly']),
        ('Data Privacy in AR AI (GDPR / CCPA)',
         'AR systems process significant customer payment and credit data. AI models trained on '
         'this data must comply with data minimisation, purpose limitation, and right-to-erasure '
         'requirements under GDPR, CCPA, and equivalent regulations.',
         ['Ensure vendor data processing agreements cover AR payment and credit data',
          'Confirm AI training data exclusion upon customer data deletion requests',
          'Map AR data flows across all integrated systems for privacy impact assessments']),
        ('Explainability & Human Override',
         'Finance teams should maintain clear human override capability on all AI-driven AR '
         'decisions — particularly credit limit changes, account suspension, and collections '
         'escalation. Document the human-in-the-loop thresholds for each AI function.',
         ['Define explicit thresholds above which AI actions require human approval',
          'Maintain complete audit logs of all AI decisions with reasoning for each action',
          'Train AR team to understand when and how to override AI recommendations']),
    ]

    for gov_title, gov_body, gov_bullets in governance_items:
        s += [KeepTogether([
            Paragraph(B(gov_title), ST['sec_sm']),
            Paragraph(gov_body, ST['body']),
        ] + [bul(b) for b in gov_bullets] + [sp(3)])]

    s += [sp(4), PageBreak()]
    return s


def ch_glossary():
    s = [ChapterHeader('GL', 'Glossary & Resources',
         'Key terms, metrics, and recommended resources for AR automation'), sp(6)]

    s += [Paragraph('Key Terms & Definitions', ST['sec']), rule(), sp(2)]

    terms = [
        ('ADD (Average Days Delinquent)', 'DSO minus Best Possible DSO. Measures how many days past their optimal payment date invoices are sitting. A more sensitive collections health indicator than DSO alone.'),
        ('Agentic AI', 'AI systems that autonomously pursue goals, plan multi-step actions, and adapt to new information — going beyond simple rule-based automation to make independent decisions.'),
        ('AR (Accounts Receivable)', 'The finance function responsible for collecting payment for goods and services already delivered. The primary driver of working capital efficiency.'),
        ('ASC 606 / IFRS 15', 'Accounting standards governing revenue recognition from contracts with customers. Requires identifying performance obligations and recognising revenue as they are satisfied.'),
        ('BPDSO (Best Possible DSO)', 'The theoretically minimum DSO achievable if all current (non-overdue) invoices were paid exactly on time. Used as the baseline for calculating ADD.'),
        ('CAGR', 'Compound Annual Growth Rate — the rate at which a market or metric grows year-over-year, accounting for compounding.'),
        ('Cash Application', 'The process of matching incoming customer payments to specific open invoices in the AR system. The most time-intensive daily AR task in manual environments.'),
        ('CEI (Collections Effectiveness Index)', 'Measures what percentage of collectible AR was actually collected in a period. Formula: (Beginning AR + Credit Sales – Ending Total AR) ÷ (Beginning AR + Credit Sales – Ending Current AR) × 100.'),
        ('CCC (Cash Conversion Cycle)', 'DIO + DSO – DPO. The number of days between paying for inventory/inputs and receiving cash from customers. Lower CCC = less working capital required.'),
        ('DIO (Days Inventory Outstanding)', 'Average number of days inventory is held before being sold. One of three CCC components. Relevant for AR in working capital context.'),
        ('DPO (Days Payable Outstanding)', 'Average number of days a company takes to pay suppliers. Higher DPO conserves cash; AP automation supports DPO optimisation.'),
        ('DSO (Days Sales Outstanding)', 'Average number of days between invoice issue and cash receipt. The primary AR health KPI. Lower = faster collection = less working capital required.'),
        ('Dunning', 'The systematic process of contacting customers for payment of overdue invoices. Ranges from automated reminder emails to collections calls and formal demand letters.'),
        ('ECOA (Equal Credit Opportunity Act)', 'US law prohibiting discrimination in credit decisions. Relevant to AI credit scoring: models must not produce discriminatory outcomes and decisions must be explainable.'),
        ('ECL (Expected Credit Loss)', 'IFRS 9 / ASC 326 concept requiring companies to estimate future credit losses on AR and record provisions accordingly. AI improves ECL model accuracy.'),
        ('ERP (Enterprise Resource Planning)', 'Integrated business software managing finance, HR, procurement, and operations. Examples: SAP, Oracle, NetSuite, Microsoft Dynamics, Sage.'),
        ('FDCPA (Fair Debt Collection Practices Act)', 'US consumer debt collection law regulating contact frequency, disclosure requirements, and harassment prevention. Applies to consumer-facing businesses using AI for collections.'),
        ('IDP (Intelligent Document Processing)', 'AI that understands document content semantically — combining OCR, NLP, and ML — to extract structured data from unstructured documents like remittance advices.'),
        ('IFRS 9', 'International accounting standard requiring companies to measure and provision for expected credit losses on financial assets including trade receivables. AI improves ECL provision accuracy.'),
        ('ML (Machine Learning)', 'AI that learns patterns from historical data to make predictions and automated decisions. Core technology behind cash application matching and payment prediction.'),
        ('NLP (Natural Language Processing)', 'AI enabling computers to understand human language. In AR: reads dispute emails, interprets contract terms, generates collections communications.'),
        ('OCR (Optical Character Recognition)', 'Technology converting scanned documents or images into machine-readable text. Foundational to cash application automation.'),
        ('O2C (Order-to-Cash)', 'The end-to-end process from customer order placement to cash receipt, including order management, fulfilment, invoicing, and AR collection.'),
        ('Remittance Advice', 'A document from a customer detailing which invoices are being paid by a given payment. Accurate remittance processing is essential for cash application.'),
        ('STP (Straight-Through Processing)', 'Automated processing of a transaction from receipt to completion without manual intervention. In AR cash application: payment matched and posted automatically.'),
        ('Trade Deduction', 'An amount deducted from an invoice payment by a customer — typically for pricing disputes, promotional allowances, shortage claims, or compliance violations.'),
        ('WIP (Work-in-Progress)', 'Billable work completed but not yet invoiced. High WIP indicates billing lag — a common hidden AR problem in professional services and project-based businesses.'),
        ('Working Capital', 'Current assets minus current liabilities. AR directly impacts working capital — higher AR balance means more capital tied up waiting to be collected.'),
    ]

    cw = [58*mm, FW - 58*mm]
    rows = [[Paragraph(B(t), ST['td_b']), Paragraph(d, ST['td'])] for t, d in terms]
    s += [teal_table(['Term', 'Definition'], rows, cw), sp(6)]

    s += [Paragraph('Recommended Resources', ST['sec']), rule(), sp(2)]

    resources = [
        ('Industry Research & Reports',
         ['IOFM (Institute of Finance & Management): AR Benchmarking & Best Practices Report 2026',
          'Hackett Group: World-Class Finance Benchmarks — AR Performance Study',
          'Ardent Partners: The State of Accounts Receivable — Annual Report 2026',
          'Gartner: Magic Quadrant for Integrated Invoice-to-Cash Applications',
          'ACFE: Report to the Nations — AR Fraud Statistics and Prevention']),
        ('Standards & Compliance',
         ['FASB ASC 606 — Revenue from Contracts with Customers (US GAAP)',
          'IFRS 15 — Revenue from Contracts with Customers (International)',
          'IFRS 9 / ASC 326 — Expected Credit Loss modelling guidance',
          'COSO Internal Control Framework — AR control design principles']),
        ('Technology Evaluation',
         ['G2: AR Automation Category — Verified user reviews and platform comparisons',
          'Gartner Peer Insights: Order Management Applications — Customer reviews',
          'Forrester Wave: Order-to-Cash Platforms — Analyst evaluation and rankings']),
    ]
    for section_title, items in resources:
        s += [Paragraph(B(section_title), ST['sec_sm'])]
        for item in items:
            s += [bul(item)]
        s += [sp(3)]

    s += [sp(4), Paragraph('AR Automation Readiness Assessment', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Use this self-assessment to gauge your organisation\'s readiness for AR automation '
        'and prioritise the areas where AI will deliver the fastest returns.', ST['body']), sp(3)]

    readiness_categories = [
        ('Data Readiness', [
            ('We have 18+ months of clean payment history in our ERP system', '3 pts'),
            ('Our customer master data has <10% duplicate or incomplete records', '3 pts'),
            ('Payment terms are consistently coded and enforced in our ERP', '2 pts'),
            ('We can export open AR ageing and payment history in structured format', '2 pts'),
        ]),
        ('Process Readiness', [
            ('We have documented our current AR workflow including all exceptions', '2 pts'),
            ('We measure DSO, CEI, or bad debt % on a regular basis', '3 pts'),
            ('We have a defined credit policy with documented approval thresholds', '2 pts'),
            ('Our collections process has defined escalation paths and responsibilities', '2 pts'),
        ]),
        ('Technology Readiness', [
            ('Our ERP is a supported version with available API or connector options', '3 pts'),
            ('We have IT resources available for a 4–8 week integration project', '2 pts'),
            ('Our bank provides electronic payment files (BAI2, MT940, or equivalent)', '3 pts'),
            ('We have a dedicated person who can own the AR platform day-to-day', '2 pts'),
        ]),
        ('Organisational Readiness', [
            ('CFO or Finance Director is actively sponsoring this initiative', '3 pts'),
            ('AR team has been involved in or informed of the automation decision', '2 pts'),
            ('We have a clear budget approved for AR automation in 2026', '3 pts'),
            ('We are prepared to invest time in parallel running during go-live', '2 pts'),
        ]),
    ]

    for cat_title, items in readiness_categories:
        s += [Paragraph(B(cat_title), ST['sec_sm'])]
        cat_rows = [[Paragraph(item, ST['td']), Paragraph(B(pts), ST['td_teal'])] for item, pts in items]
        cat_t = Table(cat_rows, colWidths=[FW - 20*mm, 20*mm])
        cat_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0),(-1,-1), [WHITE, GRAY_BG]),
            ('TOPPADDING', (0,0),(-1,-1), 5),
            ('BOTTOMPADDING', (0,0),(-1,-1), 5),
            ('LEFTPADDING', (0,0),(0,-1), 8),
            ('ALIGN', (1,0),(1,-1), 'CENTER'),
            ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
            ('GRID', (0,0),(-1,-1), 0.3, GRAY_L),
        ]))
        s += [cat_t, sp(3)]

    s += [callout(
        '💡  Scoring Your Readiness',
        ['40–48 points: High readiness — begin vendor evaluation immediately; target 6-week deployment.',
         '28–39 points: Moderate readiness — address 2–3 specific gaps before go-live; 10–12 week timeline.',
         '16–27 points: Building readiness — invest in data quality and process documentation first.',
         'Under 16 points: Foundation needed — focus on ERP standardisation and data quality before automation.',
         'No score is disqualifying — readiness gaps become the implementation workplan, not a reason to delay.']), PageBreak()]
    return s


# ── Disclaimer Page ───────────────────────────────────────────────────────────
class DisclaimerPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        aw, ah = self.aw, self.ah

        c.setFillColor(GRAY_BG)
        c.rect(-LM, -BM, W + LM + RM, H + TM + BM, fill=1, stroke=0)

        c.setFillColor(TEAL)
        c.rect(-LM, ah - 16*mm + TM, W + LM + RM, 16*mm, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(0, ah - 9*mm + TM, 'VISANOW.AI  ·  ENTERPRISE FINANCE INTELLIGENCE SERIES  ·  2026')

        c.setFillColor(TEAL)
        c.rect(-LM, -BM, 5, H + TM + BM, fill=1, stroke=0)

        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(0, ah - 28*mm + TM, 'DISCLAIMER')
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 18)
        c.drawString(0, ah - 40*mm + TM, 'General Information Only —')
        c.drawString(0, ah - 54*mm + TM, 'Not Financial, Legal, or Professional Advice')
        c.setStrokeColor(TEAL)
        c.setLineWidth(1.5)
        c.line(0, ah - 60*mm + TM, 70*mm, ah - 60*mm + TM)

        sections = [
            ('General Information Only',
             'This guide is published for general informational and educational purposes only. The content, statistics, benchmarks, case studies, and vendor profiles contained herein are intended to provide a broad overview of AI-powered accounts receivable automation and related technologies as of Q1 2026. Nothing in this guide constitutes financial advice, investment advice, accounting advice, tax advice, legal advice, or any other form of professional advice.'),
            ('Not a Substitute for Professional Advice',
             "Readers should not rely on this guide as a basis for making financial, investment, procurement, technology, or business decisions. Every organisation's circumstances are unique. Before implementing any AR automation solution, making procurement decisions, or acting on any information contained in this guide, you should seek independent advice from qualified finance, legal, technology, and compliance professionals who are familiar with your specific situation and jurisdiction."),
            ('Accuracy and Completeness',
             'While VisaNow.AI has taken reasonable care to ensure the accuracy of the information presented, we make no representations or warranties — express or implied — regarding the completeness, accuracy, reliability, or suitability of the content for any particular purpose. Market data, vendor capabilities, regulatory requirements, and technology features change rapidly; figures quoted may have changed since publication. Vendor comparisons are based on publicly available information and do not constitute an endorsement of any specific product or provider.'),
            ('Forward-Looking Statements',
             'This guide contains forward-looking statements, projections, and market forecasts sourced from third-party research. These statements involve known and unknown risks and uncertainties. Actual outcomes may differ materially from those projected. VisaNow.AI assumes no obligation to update forward-looking statements to reflect events occurring after the publication date.'),
            ('Limitation of Liability',
             'To the fullest extent permitted by applicable law, VisaNow.AI and its affiliates, officers, employees, and agents shall not be liable for any direct, indirect, incidental, consequential, or special damages arising from your use of or reliance on any information contained in this guide.'),
        ]

        y = ah - 74*mm + TM
        line_h = 5.5*mm
        gap_after_heading = 5*mm
        gap_between = 4*mm
        aw_text = aw

        for heading, body in sections:
            c.setFillColor(TEAL)
            c.setFont('Helvetica-Bold', 9)
            c.drawString(0, y, heading)
            y -= gap_after_heading

            c.setFillColor(GRAY_D)
            c.setFont('Helvetica', 8.5)
            words = body.split()
            line = ''
            for word in words:
                test = (line + ' ' + word).strip()
                if c.stringWidth(test, 'Helvetica', 8.5) > aw_text:
                    c.drawString(0, y, line)
                    y -= line_h
                    line = word
                else:
                    line = test
            if line:
                c.drawString(0, y, line)
                y -= line_h
            y -= gap_between

        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(-LM, 10*mm - BM, W - RM, 10*mm - BM)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(aw/2, 4*mm - BM,
            '© 2026 VisaNow.AI. All rights reserved. This document is for general information purposes only.')


# ── Back Cover ────────────────────────────────────────────────────────────────
class BackCoverPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        aw, ah = self.aw, self.ah

        c.setFillColor(GRAY_BG)
        c.rect(-LM, -BM, W + LM + RM, H + TM + BM, fill=1, stroke=0)

        c.setFillColor(TEAL)
        c.rect(-LM, ah - 16*mm + TM, W + LM + RM, 16*mm, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(0, ah - 9*mm + TM, 'VISANOW.AI  ·  ENTERPRISE FINANCE INTELLIGENCE SERIES  ·  2026')

        c.setFillColor(TEAL)
        c.rect(-LM, -BM, 5, H + TM + BM, fill=1, stroke=0)

        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(0, ah - 30*mm + TM, 'ABOUT VISANOW.AI')
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 22)
        c.drawString(0, ah - 48*mm + TM, 'AI-Powered Solutions')
        c.drawString(0, ah - 62*mm + TM, 'for Modern Enterprises')

        c.setStrokeColor(TEAL)
        c.setLineWidth(1.5)
        c.line(0, ah - 68*mm + TM, 60*mm, ah - 68*mm + TM)

        desc_lines = [
            'VisaNow.AI builds AI-powered tools that help organisations automate',
            'complex, document-intensive workflows — from immigration processing',
            'to enterprise financial operations.',
            '',
            'Our Finance Intelligence resources are designed to help CFOs,',
            'AR directors, and finance teams understand and harness AI to',
            'transform their revenue cycle operations with confidence.',
        ]
        c.setFillColor(GRAY_D)
        c.setFont('Helvetica', 10)
        y = ah - 80*mm + TM
        for ln in desc_lines:
            c.drawString(0, y, ln)
            y -= 7*mm

        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(0, ah - 140*mm + TM, aw, ah - 140*mm + TM)

        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 13)
        c.drawString(0, ah - 153*mm + TM, 'Ready to transform your AR operations?')
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 9.5)
        c.drawString(0, ah - 163*mm + TM, 'Visit visanow.ai to explore our AI finance resources and solutions.')
        c.drawString(0, ah - 172*mm + TM, 'Download the complete Finance AI resource library — free.')

        c.setFillColor(TEAL)
        c.roundRect(0, ah - 192*mm + TM, 50*mm, 12*mm, 4, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 9.5)
        c.drawCentredString(25*mm, ah - 186.5*mm + TM, 'visanow.ai  →')

        c.setFillColor(WHITE)
        c.roundRect(0, ah - 235*mm + TM, aw, 28*mm, 5, fill=1, stroke=0)
        c.setFillColor(TEAL)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(8, ah - 215*mm + TM, 'ENTERPRISE FINANCE INTELLIGENCE SERIES')
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(8, ah - 224*mm + TM, 'AI for Accounts Payable 2026')
        c.setFont('Helvetica-Bold', 9)
        c.drawString(8, ah - 232*mm + TM, 'AI for Accounts Receivable 2026')
        c.setFont('Helvetica', 8.5)
        c.setFillColor(GRAY_M)

        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(-LM, 10*mm - BM, W - RM, 10*mm - BM)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(aw/2, 4*mm - BM,
            '© 2026 VisaNow.AI. All rights reserved. Statistics sourced from IOFM, Ardent Partners, '
            'Hackett Group, Gartner, and industry research as cited.')


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════
def main():
    out = '/home/claude/AI_for_AR_2026.pdf'
    doc = SimpleDocTemplate(
        out,
        pagesize=A4,
        leftMargin=LM, rightMargin=RM,
        topMargin=TM, bottomMargin=BM,
        title='AI for Accounts Receivable — The Complete Enterprise Guide 2026',
        author='VisaNow.AI',
        subject='AI AR Automation 2026',
    )

    story = []
    story.append(CoverPage())
    story.append(PageBreak())
    story.append(TOCPage())
    story.append(PageBreak())

    story += ch00_executive_summary()
    story += ch01_ai_tools()
    story += ch02_state_of_ar()
    story += ch03_ar_performance_gap()
    story += ch04_hidden_drain()
    story += ch05_cash_conversion_cycle()
    story += ch06_how_ai_transforms()
    story += ch07_technologies()
    story += ch08_use_cases()
    story += ch09_vendor_comparison()
    story += ch10_cfo_dashboard()
    story += ch11_implementation()
    story += ch12_roi()
    story += ch13_industry_spotlight()
    story += ch14_challenges()
    story += ch15_case_studies()
    story += ch16_future()
    story += ch_glossary()

    story.append(PageBreak())
    story.append(DisclaimerPage())
    story.append(PageBreak())
    story.append(BackCoverPage())

    doc.build(story, canvasmaker=TealCanvas)
    sz = os.path.getsize(out)
    from pypdf import PdfReader
    pg = len(PdfReader(out).pages)
    print(f'Done: {out}  ({sz//1024} KB, {pg} pages)')


if __name__ == '__main__':
    main()
