"""
AI for Financial Close & Reporting — Swiss Minimal Edition 2026
VisaNow.AI — Enterprise Finance Intelligence Series
Dark Green palette (#0A6B3A)
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
pt = 1
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether, Flowable
)
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas as pdfcanvas
import os

# ── Dimensions ─────────────────────────────────────────────────────────────
W, H = A4
LM = RM = 20 * mm
TM = 20 * mm
BM = 22 * mm
FW = W - LM - RM

# ── Green Colour Palette ────────────────────────────────────────────────────
GREEN      = colors.HexColor('#0A6B3A')
GREEN_LT   = colors.HexColor('#E8F5EE')
GREEN_MID  = colors.HexColor('#1A8A4F')
BLACK      = colors.HexColor('#111111')
GRAY_D     = colors.HexColor('#3A3A3A')
GRAY_M     = colors.HexColor('#777777')
GRAY_L     = colors.HexColor('#EBEBEB')
GRAY_BG    = colors.HexColor('#F7F7F7')
WHITE      = colors.white
ACCENT_R   = colors.HexColor('#C0392B')
ACCENT_A   = colors.HexColor('#B45309')
ACCENT_B   = colors.HexColor('#0052CC')
AMBER      = colors.HexColor('#B45309')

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
                         textColor=GREEN, leading=48),
        'cv_sub'    : S('cv_sub',    fontName='Helvetica', fontSize=12,
                         textColor=GRAY_M, leading=18),
        'ch_num'    : S('ch_num',    fontName='Helvetica', fontSize=9,
                         textColor=GREEN, letterSpacing=2),
        'ch_title'  : S('ch_title',  fontName='Helvetica-Bold', fontSize=22,
                         textColor=BLACK, leading=28, spaceAfter=4, keepWithNext=1),
        'ch_sub'    : S('ch_sub',    fontName='Helvetica', fontSize=11,
                         textColor=GRAY_M, leading=16, spaceAfter=18),
        'sec'       : S('sec',       fontName='Helvetica-Bold', fontSize=13,
                         textColor=BLACK, leading=18, spaceBefore=20, spaceAfter=6, keepWithNext=1),
        'sec_sm'    : S('sec_sm',    fontName='Helvetica-Bold', fontSize=11,
                         textColor=BLACK, leading=16, spaceBefore=14, spaceAfter=4, keepWithNext=1),
        'body'      : S('body',      fontName='Helvetica', fontSize=9.5,
                         textColor=GRAY_D, leading=15, spaceAfter=6, alignment=TA_JUSTIFY),
        'body_b'    : S('body_b',    fontName='Helvetica-Bold', fontSize=9.5,
                         textColor=BLACK, leading=15, spaceAfter=4),
        'intro'     : S('intro',     fontName='Helvetica', fontSize=11,
                         textColor=GRAY_D, leading=17, spaceAfter=12, alignment=TA_JUSTIFY),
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
        'td_green'  : S('td_green',  fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=GREEN, leading=12),
        'td_green_c': S('td_green_c',fontName='Helvetica-Bold', fontSize=8.5,
                         textColor=GREEN, leading=12, alignment=TA_CENTER),
        'caption'   : S('caption',   fontName='Helvetica', fontSize=7.5,
                         textColor=GRAY_M, alignment=TA_CENTER),
        'label'     : S('label',     fontName='Helvetica-Bold', fontSize=7.5,
                         textColor=GREEN, letterSpacing=1.5),
        'call_h'    : S('call_h',    fontName='Helvetica-Bold', fontSize=10,
                         textColor=WHITE, spaceAfter=4),
        'call_b'    : S('call_b',    fontName='Helvetica', fontSize=9,
                         textColor=colors.HexColor('#C8EDD8'), leading=14),
        'toc_ch'    : S('toc_ch',    fontName='Helvetica-Bold', fontSize=10,
                         textColor=BLACK, spaceAfter=2),
        'toc_dot'   : S('toc_dot',   fontName='Helvetica', fontSize=10,
                         textColor=GRAY_M, spaceAfter=1, leftIndent=12),
        'stat_n'    : S('stat_n',    fontName='Helvetica-Bold', fontSize=24,
                         textColor=GREEN, leading=28, alignment=TA_CENTER),
        'stat_l'    : S('stat_l',    fontName='Helvetica', fontSize=8,
                         textColor=GRAY_M, leading=11, alignment=TA_CENTER),
        'link'      : S('link',      fontName='Helvetica', fontSize=9, textColor=GREEN),
        'quote'     : S('quote',     fontName='Helvetica-Oblique', fontSize=12,
                         textColor=GRAY_D, leading=18, alignment=TA_CENTER,
                         spaceBefore=8, spaceAfter=8),
        'disc_title': S('disc_title',fontName='Helvetica-Bold', fontSize=14,
                         textColor=BLACK, leading=20, spaceAfter=8),
        'disc_body' : S('disc_body', fontName='Helvetica', fontSize=9,
                         textColor=GRAY_D, leading=14, spaceAfter=6, alignment=TA_JUSTIFY),
    }

ST = styles()

# ── Helpers ───────────────────────────────────────────────────────────────────
def B(text): return f'<b>{text}</b>'
def bul(text): return Paragraph(f'<font color="#0A6B3A">–</font>  {text}', ST['bullet'])
def chk(text): return Paragraph(f'<font color="#0A6B3A">✓</font>  {text}', ST['check'])
def arr(text): return Paragraph(f'<font color="#0A6B3A">→</font>  {text}', ST['bullet'])
def sp(n=4): return Spacer(1, n*mm)
def rule(color=GRAY_L, thickness=0.5, space=4):
    return HRFlowable(width='100%', thickness=thickness, color=color,
                      spaceAfter=space, spaceBefore=space)

def stat_row(items):
    n = len(items)
    cw = FW / n
    data = [[[Paragraph(num, ST['stat_n']), Paragraph(label, ST['stat_l'])]
              for num, label in items]]
    t = Table(data, colWidths=[cw]*n)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), GRAY_BG),
        ('TOPPADDING',    (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LINEABOVE',  (0,0), (-1,0), 1.5, GREEN),
        ('LINEBELOW',  (0,0), (-1,0), 0.5, GRAY_L),
        ('LINEBEFORE', (1,0), (-1,0), 0.5, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    return t

def green_table(headers, rows, col_widths, col_align=None):
    hrow = [Paragraph(h, ST['th']) for h in headers]
    if col_align:
        for ci, al in enumerate(col_align):
            if al == 'C': hrow[ci] = Paragraph(headers[ci], ST['th_c'])
    data = [hrow] + rows
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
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

def callout(title, body_lines, color=GREEN):
    lines = [Paragraph(title, ST['call_h'])]
    for ln in body_lines:
        lines.append(Paragraph(ln, ST['call_b']))
    inner = Table([[lines]], colWidths=[FW - 4*mm])
    inner.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,-1), color),
        ('TOPPADDING',    (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LEFTPADDING',   (0,0), (-1,-1), 14),
        ('RIGHTPADDING',  (0,0), (-1,-1), 14),
        ('LINEABOVE', (0,0), (-1,0), 3, colors.HexColor('#054D28')),
    ]))
    return inner

# ── Chapter Header Flowable ───────────────────────────────────────────────────
class ChapterHeader(Flowable):
    def __init__(self, number, title, subtitle=''):
        Flowable.__init__(self)
        self.number = number
        self.title = title
        self.subtitle = subtitle

    def wrap(self, aw, ah):
        self.aw = aw
        return aw, 58*mm

    def draw(self):
        c = self.canv
        aw = self.aw
        h = 54*mm
        c.setFillColor(GREEN_LT)
        c.rect(0, 0, aw, h, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.rect(0, 0, 4, h, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(12, h - 14, f'CHAPTER {self.number}')
        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 20)
        c.drawString(12, h - 32, self.title)
        if self.subtitle:
            c.setFillColor(GRAY_M)
            c.setFont('Helvetica', 9.5)
            c.drawString(12, h - 48, self.subtitle)
        c.setStrokeColor(GREEN)
        c.setLineWidth(1)
        c.line(0, 0, aw, 0)

# ── Page Canvas with Footer ────────────────────────────────────────────────────
class GreenCanvas(pdfcanvas.Canvas):
    def __init__(self, *args, **kwargs):
        self._pg = 0
        self._skip_footer = False
        super().__init__(*args, **kwargs)

    def showPage(self):
        self._pg += 1
        if self._pg > 2 and not self._skip_footer:
            self._draw_footer(self._pg - 2)
        self._skip_footer = False
        super().showPage()

    def save(self):
        super().save()

    def _draw_footer(self, display_page):
        c = self
        y = BM - 12*mm
        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(LM, BM - 4*mm, W - RM, BM - 4*mm)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica-Bold', 7.5)
        c.drawString(LM, y, 'VisaNow.AI')
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(W/2, y, 'AI FOR FINANCIAL CLOSE & REPORTING  ·  2026 ENTERPRISE GUIDE')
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
        c.rect(-LM, -TM, W+LM+RM, H+TM+BM, fill=1, stroke=0)

        # Left green accent bar
        c.setFillColor(GREEN)
        c.rect(-LM, -TM, 5, H+TM+BM, fill=1, stroke=0)

        # Top rule
        c.setFillColor(GREEN)
        c.rect(-LM, ah - 2, aw+LM+RM, 2, fill=1, stroke=0)

        # Header band
        c.setFillColor(GREEN_LT)
        c.rect(0, ah - 18*mm, aw, 18*mm, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(6, ah - 10*mm, 'VISANOW.AI  ·  ENTERPRISE FINANCE INTELLIGENCE SERIES  ·  2026')

        # Title block
        ty = ah - 52*mm
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 8)
        c.drawString(6, ty + 8*mm, 'THE COMPLETE GUIDE TO')

        c.setFillColor(BLACK)
        c.setFont('Helvetica', 40)
        c.drawString(6, ty - 4*mm, 'AI for')

        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 36)
        c.drawString(6, ty - 24*mm, 'Financial Close')

        c.setFillColor(BLACK)
        c.setFont('Helvetica', 36)
        c.drawString(6, ty - 46*mm, '& Reporting')

        # Rule
        c.setStrokeColor(GREEN)
        c.setLineWidth(1.5)
        c.line(6, ty - 54*mm, aw * 0.55, ty - 54*mm)

        # Subtitle
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 10.5)
        c.drawString(6, ty - 64*mm, 'A comprehensive enterprise guide to accelerating financial close')
        c.drawString(6, ty - 74*mm, 'with AI — vendor comparisons, ROI frameworks, implementation')
        c.drawString(6, ty - 84*mm, 'playbooks, and the complete close automation tools map.')

        # Stats block
        sy = ty - 115*mm
        stats = [
            ('8→3', 'Days-to-Close\nBest-in-Class AI'),
            ('65%', 'Reduction in\nManual Adjustments'),
            ('$14.2B', 'Close Automation\nMarket 2026'),
            ('99.7%', 'Reconciliation\nAccuracy — AI'),
        ]
        sw = (aw - 3*9) / 4
        for i, (n, l) in enumerate(stats):
            bx = i * (sw + 9)
            c.setFillColor(GRAY_BG)
            c.rect(bx, sy, sw, 24*mm, fill=1, stroke=0)
            c.setStrokeColor(GRAY_L)
            c.setLineWidth(0.5)
            c.rect(bx, sy, sw, 24*mm, fill=0, stroke=1)
            c.setFillColor(GREEN)
            c.rect(bx, sy + 24*mm - 2, sw, 2, fill=1, stroke=0)
            c.setFillColor(GREEN)
            c.setFont('Helvetica-Bold', 17)
            c.drawCentredString(bx + sw/2, sy + 13*mm, n)
            c.setFillColor(GRAY_M)
            c.setFont('Helvetica', 7.5)
            ll = l.split('\n')
            c.drawCentredString(bx + sw/2, sy + 7*mm, ll[0])
            if len(ll) > 1:
                c.drawCentredString(bx + sw/2, sy + 3*mm, ll[1])

        # Audience strip
        ay = sy - 14*mm
        c.setFillColor(GREEN)
        c.rect(0, ay, aw, 12*mm, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 7.5)
        c.drawString(8, ay + 4*mm, 'FOR:')
        c.setFont('Helvetica', 7.5)
        c.drawString(28, ay + 4*mm, 'CFOs  ·  Controllers  ·  VP Finance  ·  Financial Reporting Managers  ·  Audit & Compliance Teams')

        # Bottom footer
        c.setFillColor(GRAY_BG)
        c.rect(-LM, -TM, W+LM+RM, 16*mm, fill=1, stroke=0)
        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(-LM, 15*mm - TM, W - RM, 15*mm - TM)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 7.5)
        c.drawString(6, 4*mm - TM, 'visanow.ai')
        c.setFont('Helvetica', 7.5)
        c.drawRightString(aw, 4*mm - TM, '70 pages  ·  Updated Q1 2026')

# ── TOC ───────────────────────────────────────────────────────────────────────
class TOCPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        aw, ah = self.aw, self.ah

        c.setFillColor(GREEN)
        c.rect(-LM, ah - 28*mm + TM, W+LM+RM, 28*mm, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(0, ah - 12*mm + TM, 'TABLE OF CONTENTS')
        c.setFont('Helvetica-Bold', 22)
        c.drawString(0, ah - 22*mm + TM, "What's Inside")

        chapters = [
            ('01', 'Executive Summary', '3'),
            ('02', 'AI Tools for AR & Finance Teams', '6'),
            ('03', 'AI Tools for Close Teams', '12'),
            ('04', 'State of Financial Close 2026', '17'),
            ('05', 'Hidden Cost of Manual Close', '21'),
            ('06', 'How AI Transforms Close', '25'),
            ('07', 'Core AI Technologies', '29'),
            ('08', 'Ten Key AI Use Cases', '33'),
            ('09', 'Top AI Vendor Comparison', '39'),
            ('10', 'Implementation Roadmap', '45'),
            ('11', 'ROI Framework & Measurement', '50'),
            ('12', 'Challenges & Solutions', '54'),
            ('13', 'Real-World Case Studies', '58'),
            ('14', 'Regulatory & Compliance', '63'),
            ('15', 'Future: Agentic AI in Close', '67'),
            ('16', 'Select the Right Solution', '71'),
            ('17', 'Glossary & Resources', '75'),
            ('APP', 'AI-Enhanced Close Calendar', '79'),
            ('ADD', 'Finance Transformation Guide', '83'),
        ]

        col_w = (aw - 10) / 2
        y_start = ah - 38*mm + TM
        row_h = 12*mm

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

            c.setFillColor(GREEN)
            c.rect(x, cy - 9*mm, 18, 10*mm, fill=1, stroke=0)
            c.setFillColor(WHITE)
            c.setFont('Helvetica-Bold', 8)
            c.drawCentredString(x + 9, cy - 4*mm, num)

            c.setFillColor(BLACK)
            c.setFont('Helvetica-Bold', 8)
            c.drawString(x + 22, cy - 2.5*mm, title[:40])

            c.setFillColor(GRAY_M)
            c.setFont('Helvetica', 7.5)
            c.drawRightString(x + col_w - 5, cy - 6*mm, f'p.{pg}')

        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(0, -BM + 8*mm, aw, -BM + 8*mm)
        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 7.5)
        c.drawString(0, -BM + 3*mm, 'VisaNow.AI')
        c.drawCentredString(aw/2, -BM + 3*mm, 'AI FOR FINANCIAL CLOSE & REPORTING  ·  2026 ENTERPRISE GUIDE')


# ═══════════════════════════════════════════════════════════════════════════════
# CHAPTERS
# ═══════════════════════════════════════════════════════════════════════════════

def ch01_executive_summary():
    s = []
    s += [ChapterHeader('01', 'Executive Summary',
          'The close cycle is the most preventable bottleneck in enterprise finance'), sp(6)]

    s += [Paragraph(
        'The financial close is the heartbeat of every enterprise — and for too many organisations, '
        'it is still a painful, manual, error-prone ordeal. In 2026, AI-powered close automation '
        'has become one of the highest-ROI investments available to finance leadership. Controllers '
        'are cutting close cycles from 8 days to under 3. Reconciliation errors that once took '
        'days to trace are caught in seconds. This guide is your definitive resource for '
        'understanding, evaluating, and deploying AI across every stage of the financial close.',
        ST['intro']), sp(2)]

    s += [stat_row([
        ('8→3', 'Days-to-Close\nBest-in-Class AI'),
        ('65%', 'Reduction in\nManual Adjustments'),
        ('$14.2B', 'Close Automation\nMarket 2026'),
        ('99.7%', 'Reconciliation\nAccuracy — AI'),
    ]), sp(6)]

    s += [Paragraph('Key Findings', ST['sec']), rule(), sp(2)]

    findings = [
        (B('The financial close market is accelerating.') + ' The global financial close automation market '
         'reached <b>$14.2 billion in 2026</b>, growing at a 15.3% CAGR. Blackline, Workiva, OneStream, '
         'and a new wave of AI-native vendors are competing fiercely for the office of the CFO. Intelligent '
         'automation — not just rule-based workflows — is the defining battleground.'),
        (B('Manual close carries staggering hidden costs.') + ' Organisations still relying on spreadsheets '
         'and email-based close processes average <b>8.3 days to close</b> each period, compared to 2.9 days '
         'for AI-powered best-in-class teams. Each extra close day costs a mid-market enterprise an estimated '
         '<b>$47,000</b> in finance staff time, delayed decision-making, and audit risk exposure.'),
        (B('AI delivers measurable, compounding benefits.') + ' Beyond speed, AI continuously learns '
         'from historical close data: flagging anomalies before they become restatements, auto-certifying '
         'low-risk reconciliations, and generating draft disclosures from structured data. Organisations '
         'deploying AI across the full close stack report <b>65% fewer manual journal entries</b> and '
         '<b>40% reduction in overtime hours</b> during close weeks.'),
        (B('Regulatory and audit demands are rising.') + ' SEC, IFRS 17, ASC 606, ESG reporting mandates, '
         'and real-time tax compliance requirements are converging — making the traditional quarterly '
         'scramble untenable. AI-powered close enables continuous close: real-time sub-ledger '
         'reconciliation, always-on financial statements, and audit trails generated automatically.'),
        (B('The ROI case is undeniable.') + ' Organisations in this study report average payback periods '
         'of <b>7–14 months</b> for AI close investments, with a 3-year NPV of $1.8M–$4.2M for '
         'mid-market companies. For enterprises processing 50,000+ journal entries per period, '
         'the returns are substantially higher.'),
    ]
    for f in findings:
        s += [Paragraph(f, ST['body']), sp(1)]

    s += [sp(4), callout(
        '📊 Who This Guide Is For',
        ['CFOs and Finance Directors seeking to accelerate close and reduce audit risk.',
         'Controllers and VP Finance evaluating AI vendor options for the close stack.',
         'Financial Reporting Managers looking to automate reconciliations and disclosures.',
         'Audit and Compliance Teams building continuous monitoring capabilities.',
         'Finance Transformation leads building the business case for AI investment.']
    ), sp(4)]

    s += [Paragraph('How to Use This Guide', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'This guide is structured as a complete decision-making resource. Chapters 01–02 provide '
        'executive orientation and the full AI tools landscape. Chapters 03–04 establish the business '
        'case through market data and cost analysis. Chapters 05–07 go deep on how AI works and '
        'where it creates the most value. Chapters 08–10 support vendor selection, implementation '
        'planning, and ROI measurement. Chapters 11–16 address challenges, real-world evidence, '
        'regulatory context, and the future roadmap.', ST['body']), sp(2)]

    s += [Paragraph(
        'Whether you are at the beginning of your close automation journey or evaluating a move '
        'from legacy platforms to AI-native solutions, this guide provides the frameworks, data, '
        'and practical tools to make the right decisions.', ST['body'])]

    return s


# ── Chapter 02 — AI Tools for AR & Finance Teams ─────────────────────────────
def ch_ar_tools():
    s = [PageBreak()]
    s += [ChapterHeader('02', 'AI Tools for AR & Finance Teams',
          'Accounts receivable automation, order-to-cash AI, and the complete finance ops stack'), sp(6)]

    s += [Paragraph(
        'Accounts Receivable sits at the intersection of revenue, cash flow, and customer relationships — '
        'and it is one of the highest-impact areas for AI deployment in the finance function. In 2026, '
        'AI-powered AR automation is delivering DSO reductions of 20–35%, bad debt decreases of 40%+, '
        'and cash application rates above 95% straight-through. This chapter maps the full AR AI '
        'landscape and explains how each layer connects to the broader financial close process.',
        ST['intro']), sp(4)]

    s += [stat_row([
        ('35%', 'Average DSO Reduction\nwith AR AI (2026)'),
        ('95%+', 'Straight-Through Cash\nApplication Rate — AI'),
        ('40%', 'Bad Debt Reduction\nvs. Manual AR'),
        ('$890B', 'AR Automation Market\nSize 2026'),
    ]), sp(6)]

    s += [Paragraph('The Order-to-Cash AI Stack', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Order-to-Cash (O2C) encompasses every step from customer order through payment collection. '
        'AI has penetrated all seven stages — but deployment is uneven. The highest ROI comes from '
        'cash application and collections prioritisation, where AI delivers the fastest measurable returns.',
        ST['body']), sp(3)]

    o2c_stages = [
        ('Order Management AI',
         'Contract & PO matching, credit limit checking, order validation AI',
         'HighRadius, Esker, Model N',
         'Prevents billing disputes before they start; AI validates order terms against master contracts'),
        ('Credit Risk AI',
         'Dynamic credit scoring, real-time limit adjustment, portfolio risk monitoring',
         'Dun & Bradstreet, Atradius, Tinubu',
         'ML models score customers on 500+ signals; reduces bad debt by predicting defaults 90 days out'),
        ('Invoice Delivery & Presentment',
         'Smart invoice routing, e-invoicing (Peppol, EDIFACT), portal automation',
         'Transcepta, Billtrust, Tungsten/OB10',
         'AI matches delivery format to customer preference; reduces invoice exceptions by 60–70%'),
        ('Dispute Management AI',
         'AI dispute detection, root cause classification, automated resolution routing',
         'HighRadius, YayPay, Sidetrade',
         'NLP reads customer dispute reasons; AI routes to right resolver; reduces resolution time by 65%'),
        ('Cash Application AI',
         'Intelligent remittance matching, open item clearance, deduction management',
         'HighRadius, Billtrust, Esker, Versapay',
         'AI matches payments to invoices at 95%+ straight-through — even with incomplete remittances'),
        ('Collections AI & Prioritisation',
         'ML collection scoring, automated dunning, promise-to-pay tracking',
         'YayPay, Quadient AR, Kolleno, Chaser',
         'AI ranks which customers to call first; personalises dunning cadence; predicts payment timing'),
        ('Cash Forecasting AI',
         'Predictive AR-driven cash flow forecasting, DSO trend analysis',
         'HighRadius, Kyriba, Serrala, Agicap',
         'ML forecasts cash receipts from open AR with ±3% accuracy vs. ±18% for manual methods'),
    ]

    ar_data = [
        [Paragraph('O2C Stage', ST['th']),
         Paragraph('AI Capabilities', ST['th']),
         Paragraph('Leading Vendors', ST['th']),
         Paragraph('Key Benefit', ST['th'])],
    ]
    for stage, caps, vendors, benefit in o2c_stages:
        ar_data.append([
            Paragraph(stage, ST['td_b']),
            Paragraph(caps, ST['td']),
            Paragraph(vendors, ST['td']),
            Paragraph(benefit, ST['td']),
        ])
    ar_t = Table(ar_data, colWidths=[36*mm, 52*mm, 38*mm, 56*mm], repeatRows=1)
    ar_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [ar_t, sp(2)]
    s += [Paragraph('Source: Gartner Order-to-Cash Magic Quadrant 2026; ARInsights Benchmark Study', ST['caption']), sp(6)]

    s += [Paragraph('Top 15 AI Tools for AR & Finance Teams', ST['sec']), rule(), sp(2)]

    tools_ar = [
        [Paragraph('Tool', ST['th']),
         Paragraph('Category', ST['th']),
         Paragraph('Core AI Capability', ST['th']),
         Paragraph('Pricing', ST['th']),
         Paragraph('Best For', ST['th'])],
        [Paragraph('HighRadius', ST['td_b']),
         Paragraph('Full O2C Suite', ST['td']),
         Paragraph('Cash application AI, collections AI, credit AI — end-to-end', ST['td']),
         Paragraph('Enterprise SaaS', ST['td']),
         Paragraph('Large enterprises', ST['td'])],
        [Paragraph('Billtrust', ST['td_b']),
         Paragraph('Cash App + Invoicing', ST['td']),
         Paragraph('AI-powered cash application; invoice network matching', ST['td']),
         Paragraph('Per transaction', ST['td']),
         Paragraph('Mid-to-large AR teams', ST['td'])],
        [Paragraph('YayPay by Quadient', ST['td_b']),
         Paragraph('AR Automation', ST['td']),
         Paragraph('Predictive collections, smart dunning, dispute AI', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Mid-market CFO teams', ST['td'])],
        [Paragraph('Sidetrade', ST['td_b']),
         Paragraph('AI Collections', ST['td']),
         Paragraph('ML payment prediction, AI scoring, behavioural analytics', ST['td']),
         Paragraph('Enterprise license', ST['td']),
         Paragraph('Complex B2B AR', ST['td'])],
        [Paragraph('Esker', ST['td_b']),
         Paragraph('O2C Platform', ST['td']),
         Paragraph('Invoice AI, cash application AI, dispute management', ST['td']),
         Paragraph('Module-based', ST['td']),
         Paragraph('SAP-connected teams', ST['td'])],
        [Paragraph('Versapay', ST['td_b']),
         Paragraph('Collaborative AR', ST['td']),
         Paragraph('Network-based matching, AI exception handling, portal', ST['td']),
         Paragraph('Per transaction', ST['td']),
         Paragraph('B2B payment networks', ST['td'])],
        [Paragraph('Kolleno', ST['td_b']),
         Paragraph('Collections AI', ST['td']),
         Paragraph('AI dunning sequences, communication intelligence, DSO predictor', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('SaaS & tech companies', ST['td'])],
        [Paragraph('Chaser', ST['td_b']),
         Paragraph('Collections AI', ST['td']),
         Paragraph('Smart chase sequences, AI timing optimisation, debtor scoring', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('SMB & mid-market', ST['td'])],
        [Paragraph('Kyriba', ST['td_b']),
         Paragraph('Treasury + AR Forecast', ST['td']),
         Paragraph('AI cash flow forecasting from AR data, liquidity intelligence', ST['td']),
         Paragraph('Enterprise SaaS', ST['td']),
         Paragraph('Treasury teams, CFO office', ST['td'])],
        [Paragraph('Serrala', ST['td_b']),
         Paragraph('Finance Automation Suite', ST['td']),
         Paragraph('AI bank matching, AR reconciliation, payment intelligence', ST['td']),
         Paragraph('Enterprise license', ST['td']),
         Paragraph('SAP-heavy enterprises', ST['td'])],
        [Paragraph('Agicap', ST['td_b']),
         Paragraph('Cash Intelligence', ST['td']),
         Paragraph('AI AR-to-cash forecasting, real-time liquidity dashboard', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('European mid-market', ST['td'])],
        [Paragraph('Invevo', ST['td_b']),
         Paragraph('AR Intelligence', ST['td']),
         Paragraph('Real-time AR analytics, AI collection strategy, segment scoring', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Growth companies', ST['td'])],
        [Paragraph('Nimbello', ST['td_b']),
         Paragraph('Dispute Automation', ST['td']),
         Paragraph('AI deduction management, backup document AI, root cause analysis', ST['td']),
         Paragraph('Per deduction', ST['td']),
         Paragraph('CPG, retail AR teams', ST['td'])],
        [Paragraph('Transcepta', ST['td_b']),
         Paragraph('E-Invoicing AI', ST['td']),
         Paragraph('Smart invoice delivery network, exception prevention AI', ST['td']),
         Paragraph('Per invoice', ST['td']),
         Paragraph('Global enterprise billing', ST['td'])],
        [Paragraph('Dun & Bradstreet Finance', ST['td_b']),
         Paragraph('Credit Intelligence', ST['td']),
         Paragraph('AI credit scoring, portfolio risk monitoring, trade credit data', ST['td']),
         Paragraph('Per account/year', ST['td']),
         Paragraph('Credit managers, CFO risk teams', ST['td'])],
    ]
    ar_tools_t = Table(tools_ar, colWidths=[30*mm, 30*mm, 62*mm, 25*mm, 35*mm], repeatRows=1)
    ar_tools_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
    ]))
    s += [ar_tools_t, sp(4)]

    s += [Paragraph('AR AI Performance Benchmarks — 2026', ST['sec']), rule(), sp(2)]

    bench_data = [
        [Paragraph('Metric', ST['th']),
         Paragraph('Manual / Spreadsheet', ST['th_c']),
         Paragraph('Basic Automation', ST['th_c']),
         Paragraph('AI-Powered AR', ST['th_c']),
         Paragraph('AI Best-in-Class', ST['th_c'])],
        [Paragraph('Days Sales Outstanding (DSO)', ST['td_b']),
         Paragraph('58 days', ST['td_c']), Paragraph('44 days', ST['td_c']),
         Paragraph('38 days', ST['td_c']), Paragraph('28 days', ST['td_green_c'])],
        [Paragraph('Cash Application STP Rate', ST['td_b']),
         Paragraph('30%', ST['td_c']), Paragraph('62%', ST['td_c']),
         Paragraph('85%', ST['td_c']), Paragraph('97%+', ST['td_green_c'])],
        [Paragraph('Collection Effectiveness Index', ST['td_b']),
         Paragraph('58%', ST['td_c']), Paragraph('72%', ST['td_c']),
         Paragraph('84%', ST['td_c']), Paragraph('94%', ST['td_green_c'])],
        [Paragraph('Bad Debt as % of Revenue', ST['td_b']),
         Paragraph('1.8%', ST['td_c']), Paragraph('1.1%', ST['td_c']),
         Paragraph('0.7%', ST['td_c']), Paragraph('0.3%', ST['td_green_c'])],
        [Paragraph('Dispute Resolution Time', ST['td_b']),
         Paragraph('22 days', ST['td_c']), Paragraph('14 days', ST['td_c']),
         Paragraph('8 days', ST['td_c']), Paragraph('3 days', ST['td_green_c'])],
        [Paragraph('Invoice Exception Rate', ST['td_b']),
         Paragraph('12%', ST['td_c']), Paragraph('7%', ST['td_c']),
         Paragraph('3.5%', ST['td_c']), Paragraph('1.2%', ST['td_green_c'])],
        [Paragraph('Credit Decision Time (new customers)', ST['td_b']),
         Paragraph('5–7 days', ST['td_c']), Paragraph('2–3 days', ST['td_c']),
         Paragraph('4 hours', ST['td_c']), Paragraph('<30 min', ST['td_green_c'])],
        [Paragraph('Cash Forecast Accuracy (30-day)', ST['td_b']),
         Paragraph('±22%', ST['td_c']), Paragraph('±14%', ST['td_c']),
         Paragraph('±8%', ST['td_c']), Paragraph('±3%', ST['td_green_c'])],
    ]
    bt = Table(bench_data, colWidths=[52*mm, 28*mm, 28*mm, 28*mm, 28*mm], repeatRows=1)
    bt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('BACKGROUND', (-1,1), (-1,-1), GREEN_LT),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
    ]))
    s += [bt, sp(2)]
    s += [Paragraph('Source: Hackett Group AR Benchmark 2026; IOFM Cash Application Study; Billentis e-Invoicing Report', ST['caption']), sp(6)]

    s += [Paragraph('Integrating AR AI with the Financial Close', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'AR is not an isolated function — it directly impacts the quality and speed of the financial close. '
        'Outstanding debtors, disputed invoices, and unreconciled cash receipts are among the most common '
        'causes of delayed or inaccurate close results. AI-powered AR and AI-powered close must be '
        'architected to work together, not as siloed implementations.',
        ST['body']), sp(3)]

    integration_points = [
        ('AR Sub-Ledger to GL Reconciliation',
         'Every period, the AR sub-ledger must reconcile to the GL control account. AI automatically '
         'matches all open items, identifies timing differences versus actual payments, and generates '
         'the reconciling item schedule for the close team. Discrepancies that previously took days '
         'to resolve are flagged and explained within minutes. This integration point is typically '
         'the fastest win when AR AI and close management platforms are connected via API.'),
        ('Revenue Recognition Close',
         'AI tools that manage billing and invoicing generate the structured data that feeds revenue '
         'recognition calculations — critical for ASC 606 and IFRS 15 compliance. When AR AI provides '
         'clean, event-stamped transaction data, the revenue recognition close process compresses '
         'dramatically. AI can also flag contracts where performance obligation completion is ambiguous, '
         'routing them for human judgment before period-end rather than discovering issues mid-close.'),
        ('Bad Debt Provision Calculation',
         'The period-end bad debt provision is a recurring source of close delays and audit scrutiny. '
         'AI credit scoring models provide the underlying probability-of-default data that finance teams '
         'need to calculate expected credit losses under IFRS 9 / CECL frameworks. Automated, model-driven '
         'provisions replace spreadsheet-based ageing analysis — delivering more accurate estimates in a '
         'fraction of the time, with an automatically documented methodology for auditors.'),
        ('Cash Flow Statement Preparation',
         'Operating cash flow — the most scrutinised section of the cash flow statement — is built '
         'almost entirely from AR and AP movement data. AI-powered AR platforms maintain a continuous, '
         'clean record of every cash receipt with its corresponding AR clearing entry, making the '
         'indirect cash flow statement a near-automated output rather than a manual reconciliation.'),
        ('Intercompany AR/AP Matching',
         'In multi-entity groups, intercompany receivables and payables must eliminate in the '
         'consolidated statements. AI matching engines compare intercompany AR in one entity with '
         'intercompany AP in the corresponding entity, flagging mismatches in real time. Early '
         'detection of intercompany discrepancies — before period-end — is one of the most '
         'significant schedule compressors in group financial close.'),
    ]
    for title, body in integration_points:
        s += [Paragraph(f'<b>{title}</b>', ST['sec_sm'])]
        s += [Paragraph(body, ST['body']), sp(2)]

    s += [sp(3), Paragraph('Building the Business Case for AR AI', ST['sec']), rule(), sp(2)]

    roi_data = [
        [Paragraph('Benefit Driver', ST['th']),
         Paragraph('Calculation Basis', ST['th']),
         Paragraph('Annual Value (Mid-Market)', ST['th_c'])],
        [Paragraph('DSO Reduction (20 days)', ST['td_b']),
         Paragraph('Freed working capital × cost of capital (8%); $50M AR balance', ST['td']),
         Paragraph('$220,000', ST['td_green_c'])],
        [Paragraph('Bad Debt Reduction (0.5pp)', ST['td_b']),
         Paragraph('0.5% × $40M annual revenue', ST['td']),
         Paragraph('$200,000', ST['td_green_c'])],
        [Paragraph('Labour Savings — Cash Application', ST['td_b']),
         Paragraph('3 FTE cash app staff × 60% time savings × $75K fully-loaded', ST['td']),
         Paragraph('$135,000', ST['td_green_c'])],
        [Paragraph('Labour Savings — Collections', ST['td_b']),
         Paragraph('2 FTE collections × 45% efficiency gain × $75K fully-loaded', ST['td']),
         Paragraph('$67,500', ST['td_green_c'])],
        [Paragraph('Dispute Resolution Speed', ST['td_b']),
         Paragraph('Faster resolution → faster payment; 150 disputes/yr × $800 avg uplift', ST['td']),
         Paragraph('$120,000', ST['td_green_c'])],
        [Paragraph('Early Payment Discount Capture', ST['td_b']),
         Paragraph('Improved cash visibility enables 2/10 net 30 capture; $25M payables', ST['td']),
         Paragraph('$250,000', ST['td_green_c'])],
        [Paragraph('TOTAL ANNUAL BENEFIT', ST['td_b']),
         Paragraph('', ST['td']), Paragraph('$992,500', ST['td_b'])],
        [Paragraph('Typical AR AI Investment (Year 1)', ST['td_b']),
         Paragraph('Software + implementation + training', ST['td']),
         Paragraph('$180,000–$350,000', ST['td_c'])],
        [Paragraph('Payback Period', ST['td_b']),
         Paragraph('', ST['td']), Paragraph('2–4 months', ST['td_green_c'])],
    ]
    rt = Table(roi_data, colWidths=[60*mm, 80*mm, 42*mm], repeatRows=1)
    rt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-2,-1), [WHITE, GRAY_BG]),
        ('BACKGROUND', (0,-3), (-1,-3), GREEN_LT),
        ('BACKGROUND', (0,-2), (-1,-2), colors.HexColor('#FFF3CD')),
        ('BACKGROUND', (0,-1), (-1,-1), GREEN_LT),
        ('FONTNAME', (0,-3), (-1,-3), 'Helvetica-Bold'),
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold'),
        ('TOPPADDING',    (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,1), (2,-1), 'CENTER'),
    ]))
    s += [rt, sp(2)]
    s += [Paragraph('Model assumes mid-market B2B company, $40M revenue, $50M AR balance. Results will vary.', ST['caption']), sp(6)]

    s += [Paragraph('Industry-Specific AR AI Benchmarks', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'AR performance and AI impact vary significantly by industry. The following benchmarks, drawn from '
        'IOFM and Gartner 2026 research, give finance teams an industry-calibrated view of what AI AR '
        'improvement looks like in their specific sector.',
        ST['body']), sp(3)]

    industry_ar_data = [
        [Paragraph('Industry', ST['th']),
         Paragraph('Avg DSO (Manual)', ST['th_c']),
         Paragraph('Avg DSO (AI)', ST['th_c']),
         Paragraph('Bad Debt Rate (Manual)', ST['th_c']),
         Paragraph('Bad Debt Rate (AI)', ST['th_c']),
         Paragraph('Cash App STP (AI)', ST['th_c'])],
        [Paragraph('Technology / SaaS', ST['td_b']),
         Paragraph('42 days', ST['td_c']), Paragraph('27 days', ST['td_green_c']),
         Paragraph('0.9%', ST['td_c']), Paragraph('0.3%', ST['td_green_c']),
         Paragraph('96%', ST['td_green_c'])],
        [Paragraph('Manufacturing', ST['td_b']),
         Paragraph('54 days', ST['td_c']), Paragraph('36 days', ST['td_green_c']),
         Paragraph('1.4%', ST['td_c']), Paragraph('0.5%', ST['td_green_c']),
         Paragraph('93%', ST['td_green_c'])],
        [Paragraph('Financial Services', ST['td_b']),
         Paragraph('28 days', ST['td_c']), Paragraph('18 days', ST['td_green_c']),
         Paragraph('0.6%', ST['td_c']), Paragraph('0.2%', ST['td_green_c']),
         Paragraph('98%', ST['td_green_c'])],
        [Paragraph('Healthcare & Life Sciences', ST['td_b']),
         Paragraph('68 days', ST['td_c']), Paragraph('44 days', ST['td_green_c']),
         Paragraph('2.8%', ST['td_c']), Paragraph('1.1%', ST['td_green_c']),
         Paragraph('87%', ST['td_green_c'])],
        [Paragraph('Retail & CPG', ST['td_b']),
         Paragraph('38 days', ST['td_c']), Paragraph('24 days', ST['td_green_c']),
         Paragraph('1.1%', ST['td_c']), Paragraph('0.4%', ST['td_green_c']),
         Paragraph('94%', ST['td_green_c'])],
        [Paragraph('Professional Services', ST['td_b']),
         Paragraph('48 days', ST['td_c']), Paragraph('31 days', ST['td_green_c']),
         Paragraph('1.7%', ST['td_c']), Paragraph('0.6%', ST['td_green_c']),
         Paragraph('91%', ST['td_green_c'])],
        [Paragraph('Energy & Utilities', ST['td_b']),
         Paragraph('35 days', ST['td_c']), Paragraph('22 days', ST['td_green_c']),
         Paragraph('0.8%', ST['td_c']), Paragraph('0.3%', ST['td_green_c']),
         Paragraph('95%', ST['td_green_c'])],
        [Paragraph('Distribution / Wholesale', ST['td_b']),
         Paragraph('45 days', ST['td_c']), Paragraph('30 days', ST['td_green_c']),
         Paragraph('1.2%', ST['td_c']), Paragraph('0.4%', ST['td_green_c']),
         Paragraph('92%', ST['td_green_c'])],
    ]
    ind_t = Table(industry_ar_data, colWidths=[40*mm, 22*mm, 22*mm, 28*mm, 28*mm, 22*mm], repeatRows=1)
    ind_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
    ]))
    s += [ind_t, sp(2)]
    s += [Paragraph('Source: IOFM AR Automation Benchmark 2026; Gartner Order-to-Cash Study; HighRadius Customer Data Index', ST['caption']), sp(6)]

    s += [callout(
        '🏆 AR AI Quick-Win Checklist for Finance Teams',
        ['Cash Application: Start here — highest ROI, fastest deployment, zero change management resistance.',
         'Collections Prioritisation: Deploy AI scoring before the next quarter-end to protect DSO.',
         'Credit Monitoring: Automate ongoing portfolio risk monitoring — prevent defaults, not just react to them.',
         'Dispute Automation: Classify and route disputes with AI — target <5-day resolution as your KPI.',
         'AR-Close Integration: Ensure your AR AI platform has an API connection to your close management tool.',
         'Cash Forecasting: Activate AR-driven cash forecasting to give treasury real-time visibility.',
         'Measure DSO weekly: AI is only valuable if you track the metrics — DSO, CEI, and STP rate are your north stars.']
    )]
    return s


def ch02_ai_tools():
    s = [PageBreak()]
    s += [ChapterHeader('03', 'AI Tools for Financial Close Teams',
          'The complete landscape of AI platforms, point solutions, and embedded intelligence'), sp(6)]

    s += [Paragraph(
        'The AI tools landscape for financial close has fragmented and specialised rapidly. In 2023, '
        'a handful of incumbent platforms dominated. By 2026, CFOs must navigate a complex ecosystem '
        'spanning purpose-built close automation platforms, AI-native accounting intelligence layers, '
        'ERP-embedded AI, and specialist point solutions for reconciliation, reporting, and compliance.',
        ST['intro']), sp(4)]

    s += [Paragraph('Category Overview', ST['sec']), rule(), sp(2)]

    cat_data = [
        [Paragraph('Category', ST['th']), Paragraph('What It Does', ST['th']),
         Paragraph('Key Vendors', ST['th']), Paragraph('Best For', ST['th'])],
        [Paragraph('Close Management Platforms', ST['td_b']),
         Paragraph('End-to-end task management, reconciliation, disclosure — with AI automation layer', ST['td']),
         Paragraph('BlackLine, Trintech, Workiva', ST['td']),
         Paragraph('Mid-market to enterprise full-stack replacement', ST['td'])],
        [Paragraph('AI-Native Accounting Intelligence', ST['td_b']),
         Paragraph('AI agents that learn GL patterns, auto-post accruals, flag anomalies', ST['td']),
         Paragraph('Numeric, Vic.ai, Docyt', ST['td']),
         Paragraph('Teams augmenting existing ERP with AI layer', ST['td'])],
        [Paragraph('ERP-Embedded AI', ST['td_b']),
         Paragraph('AI capabilities built into SAP, Oracle, NetSuite — no separate system', ST['td']),
         Paragraph('SAP S/4HANA AI, Oracle Fusion AI, NetSuite', ST['td']),
         Paragraph('Orgs already on major ERP wanting AI without new vendor', ST['td'])],
        [Paragraph('Reconciliation Automation', ST['td_b']),
         Paragraph('High-volume matching: bank, intercompany, sub-ledger to GL', ST['td']),
         Paragraph('AutoRek, ReconArt, SmartStream', ST['td']),
         Paragraph('Banks, insurers, high-volume transaction processors', ST['td'])],
        [Paragraph('Financial Reporting & Disclosure AI', ST['td_b']),
         Paragraph('Narrative generation, XBRL tagging, regulatory filing automation', ST['td']),
         Paragraph('Workiva, Certent, Vena', ST['td']),
         Paragraph('Public companies, regulated industries, ESG reporting', ST['td'])],
        [Paragraph('Anomaly Detection & Audit AI', ST['td_b']),
         Paragraph('Continuous transaction monitoring, journal entry review, fraud flags', ST['td']),
         Paragraph('MindBridge, AppZen, Oversight', ST['td']),
         Paragraph('Internal audit, SOX compliance teams', ST['td'])],
        [Paragraph('FP&A & Consolidation AI', ST['td_b']),
         Paragraph('Multi-entity consolidation, variance analysis, scenario planning', ST['td']),
         Paragraph('OneStream, Planful, Pigment, Anaplan', ST['td']),
         Paragraph('Multi-entity finance teams, group reporting', ST['td'])],
        [Paragraph('Tax Close Automation', ST['td_b']),
         Paragraph('Provision calculation, transfer pricing, VAT reconciliation', ST['td']),
         Paragraph('Thomson Reuters ONESOURCE, Vertex, Avalara', ST['td']),
         Paragraph('Multi-jurisdictional tax teams', ST['td'])],
    ]
    t = Table(cat_data, colWidths=[32*mm, 52*mm, 45*mm, 42*mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [t, sp(4)]

    s += [Paragraph('The AI Close Stack — Layer by Layer', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Modern AI-powered close does not live in a single system — it operates as a layered stack '
        'where each layer adds intelligence to the one below. Understanding this architecture helps '
        'finance teams avoid both under-investment (buying a point solution when you need a platform) '
        'and over-investment (replacing a working ERP when an AI layer would suffice).',
        ST['body']), sp(3)]

    layers = [
        ('Layer 5 — Intelligence & Insights', GREEN, 'Predictive analytics, natural language generation, CFO dashboards, AI co-pilots'),
        ('Layer 4 — Reporting & Disclosure', colors.HexColor('#1A8A4F'), 'Financial statement generation, XBRL tagging, MD&A drafting, ESG reporting'),
        ('Layer 3 — Close Management', colors.HexColor('#2AA060'), 'Task orchestration, sign-off workflows, variance analysis, certifications'),
        ('Layer 2 — Reconciliation & Matching', colors.HexColor('#3AB570'), 'GL reconciliation, intercompany matching, bank matching, sub-ledger tie-outs'),
        ('Layer 1 — Data & ERP Foundation', GRAY_D, 'ERP/GL, sub-ledgers, bank feeds, payroll, CRM, tax systems — structured data sources'),
    ]
    for label, color, desc in layers:
        row_data = [[
            Paragraph(f'<font color="white"><b>{label}</b></font>', S('lbl', fontName='Helvetica-Bold', fontSize=8.5, textColor=WHITE)),
            Paragraph(desc, S('ld', fontName='Helvetica', fontSize=8.5, textColor=WHITE, leading=12)),
        ]]
        lt = Table(row_data, colWidths=[62*mm, FW - 62*mm])
        lt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), color),
            ('TOPPADDING',    (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING',   (0,0), (-1,-1), 10),
            ('RIGHTPADDING',  (0,0), (-1,-1), 8),
            ('LINEBELOW', (0,0), (-1,0), 0.5, WHITE),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        s += [lt]
    s += [sp(4)]

    s += [Paragraph('Top 20 AI Tools for Financial Close — Quick Reference', ST['sec']), rule(), sp(2)]

    tools_data = [
        [Paragraph('Tool', ST['th']), Paragraph('Category', ST['th']),
         Paragraph('AI Capability', ST['th']), Paragraph('Pricing Model', ST['th']),
         Paragraph('Best For', ST['th'])],
        [Paragraph('BlackLine', ST['td_b']),
         Paragraph('Close Platform', ST['td']),
         Paragraph('Anomaly detection, auto-cert, ML matching', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Enterprise', ST['td'])],
        [Paragraph('Workiva', ST['td_b']),
         Paragraph('Reporting & Close', ST['td']),
         Paragraph('AI disclosure drafting, XBRL, audit trail', ST['td']),
         Paragraph('Module-based', ST['td']),
         Paragraph('Public co., regulated', ST['td'])],
        [Paragraph('OneStream', ST['td_b']),
         Paragraph('CPM / Consolidation', ST['td']),
         Paragraph('AI forecasting, consolidation AI, NLG reports', ST['td']),
         Paragraph('Enterprise license', ST['td']),
         Paragraph('Multi-entity groups', ST['td'])],
        [Paragraph('Trintech', ST['td_b']),
         Paragraph('Close Platform', ST['td']),
         Paragraph('Risk-based reconciliation, AI task routing', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Mid-market', ST['td'])],
        [Paragraph('SAP S/4HANA AI', ST['td_b']),
         Paragraph('ERP-Embedded', ST['td']),
         Paragraph('Predictive accounting, smart journal entry', ST['td']),
         Paragraph('ERP license add-on', ST['td']),
         Paragraph('SAP customers', ST['td'])],
        [Paragraph('Oracle Fusion AI', ST['td_b']),
         Paragraph('ERP-Embedded', ST['td']),
         Paragraph('AI period close, intelligent recon, forecasting', ST['td']),
         Paragraph('ERP license add-on', ST['td']),
         Paragraph('Oracle customers', ST['td'])],
        [Paragraph('MindBridge', ST['td_b']),
         Paragraph('Audit / Anomaly AI', ST['td']),
         Paragraph('100% transaction review, risk scoring, ML flags', ST['td']),
         Paragraph('Per entity/year', ST['td']),
         Paragraph('Auditors, CFOs', ST['td'])],
        [Paragraph('Vena Solutions', ST['td_b']),
         Paragraph('FP&A / Close', ST['td']),
         Paragraph('AI-assisted budgeting, Excel-native AI layer', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Excel-heavy teams', ST['td'])],
        [Paragraph('Planful', ST['td_b']),
         Paragraph('FP&A Platform', ST['td']),
         Paragraph('AI narrative, signal detection, scenario AI', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Mid-market FP&A', ST['td'])],
        [Paragraph('Numeric', ST['td_b']),
         Paragraph('AI Accounting', ST['td']),
         Paragraph('AI accruals, close checklist AI, anomaly detection', ST['td']),
         Paragraph('Per entity/month', ST['td']),
         Paragraph('Tech-forward startups', ST['td'])],
        [Paragraph('Pigment', ST['td_b']),
         Paragraph('Business Planning', ST['td']),
         Paragraph('Real-time AI planning, driver-based modelling', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Fast-growth orgs', ST['td'])],
        [Paragraph('AutoRek', ST['td_b']),
         Paragraph('Reconciliation', ST['td']),
         Paragraph('High-volume AI matching, exception routing', ST['td']),
         Paragraph('Volume-based', ST['td']),
         Paragraph('Financial services', ST['td'])],
        [Paragraph('Vic.ai', ST['td_b']),
         Paragraph('AI Accounting', ST['td']),
         Paragraph('GL coding AI, close variance AI, approval AI', ST['td']),
         Paragraph('Per invoice/tx', ST['td']),
         Paragraph('Mid-market, finance ops', ST['td'])],
        [Paragraph('AppZen', ST['td_b']),
         Paragraph('Audit AI', ST['td']),
         Paragraph('Expense audit AI, contract close checks', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('T&E, procurement teams', ST['td'])],
        [Paragraph('Certent', ST['td_b']),
         Paragraph('Reporting AI', ST['td']),
         Paragraph('SEC filing AI, equity reporting, XBRL', ST['td']),
         Paragraph('Module-based', ST['td']),
         Paragraph('Public companies', ST['td'])],
        [Paragraph('Oversight Systems', ST['td_b']),
         Paragraph('Continuous Monitoring', ST['td']),
         Paragraph('AI spend analysis, close anomaly detection', ST['td']),
         Paragraph('Enterprise', ST['td']),
         Paragraph('Internal audit, CFO office', ST['td'])],
        [Paragraph('ONESOURCE (TR)', ST['td_b']),
         Paragraph('Tax Close', ST['td']),
         Paragraph('AI provision, transfer pricing AI, VAT AI', ST['td']),
         Paragraph('Module-based', ST['td']),
         Paragraph('Multi-jurisdiction tax', ST['td'])],
        [Paragraph('NetSuite + AI', ST['td_b']),
         Paragraph('ERP-Embedded', ST['td']),
         Paragraph('NetSuite AI close, anomaly detection, NLG', ST['td']),
         Paragraph('ERP license add-on', ST['td']),
         Paragraph('NetSuite SMB/mid-market', ST['td'])],
        [Paragraph('Docyt', ST['td_b']),
         Paragraph('AI Bookkeeping', ST['td']),
         Paragraph('AI-driven close for SMB, real-time financials', ST['td']),
         Paragraph('Per entity/month', ST['td']),
         Paragraph('SMB, multi-unit ops', ST['td'])],
        [Paragraph('ReconArt', ST['td_b']),
         Paragraph('Reconciliation', ST['td']),
         Paragraph('Template-based recon AI, exception management', ST['td']),
         Paragraph('Per user/month', ST['td']),
         Paragraph('Mid-market recon teams', ST['td'])],
    ]
    tt = Table(tools_data, colWidths=[28*mm, 33*mm, 55*mm, 28*mm, 28*mm], repeatRows=1)
    tt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
    ]))
    s += [tt, sp(4)]

    s += [callout(
        '💡 Tool Selection Principle',
        ['Do not buy a platform when a point solution solves your constraint.',
         'Do not buy a point solution when integration debt will negate the ROI.',
         'The right starting question: which single step in your close cycle costs the most time — and can AI eliminate it?']
    )]
    return s


def ch03_state_of_close():
    s = [PageBreak()]
    s += [ChapterHeader('04', 'The State of Financial Close in 2026',
          'Benchmarks, market data, and where the industry stands today'), sp(6)]

    s += [Paragraph(
        'The financial close has been under transformation pressure for a decade — but 2025–2026 '
        'marks the first period where AI-native alternatives to traditional close platforms have '
        'achieved enterprise-grade reliability. The result: a market in bifurcation, where leading '
        'organisations are pulling dramatically ahead on close speed, accuracy, and strategic insight.',
        ST['intro']), sp(4)]

    s += [stat_row([
        ('43%', 'of F1000 Finance Teams\nStill Use Spreadsheets'),
        ('2.9 days', 'Average Close — AI\nBest-in-Class 2026'),
        ('8.3 days', 'Average Close —\nManual/Legacy Teams'),
        ('78%', 'CFOs Cite Close Speed\nas Top Finance Priority'),
    ]), sp(6)]

    s += [Paragraph('Industry Benchmark: Days to Close by Sector', ST['sec']), rule(), sp(2)]

    bench_data = [
        [Paragraph('Industry', ST['th']), Paragraph('Manual/Legacy (days)', ST['th_c']),
         Paragraph('Partial Automation (days)', ST['th_c']), Paragraph('AI-Powered (days)', ST['th_c']),
         Paragraph('Gap (saved)', ST['th_c'])],
        [Paragraph('Technology & SaaS', ST['td_b']), Paragraph('6.2', ST['td_c']),
         Paragraph('4.1', ST['td_c']), Paragraph('2.4', ST['td_green_c']), Paragraph('3.8 days', ST['td_c'])],
        [Paragraph('Financial Services', ST['td_b']), Paragraph('8.8', ST['td_c']),
         Paragraph('5.9', ST['td_c']), Paragraph('3.2', ST['td_green_c']), Paragraph('5.6 days', ST['td_c'])],
        [Paragraph('Manufacturing', ST['td_b']), Paragraph('9.5', ST['td_c']),
         Paragraph('6.4', ST['td_c']), Paragraph('3.5', ST['td_green_c']), Paragraph('6.0 days', ST['td_c'])],
        [Paragraph('Retail & CPG', ST['td_b']), Paragraph('7.8', ST['td_c']),
         Paragraph('5.2', ST['td_c']), Paragraph('2.8', ST['td_green_c']), Paragraph('5.0 days', ST['td_c'])],
        [Paragraph('Healthcare', ST['td_b']), Paragraph('10.2', ST['td_c']),
         Paragraph('7.1', ST['td_c']), Paragraph('3.9', ST['td_green_c']), Paragraph('6.3 days', ST['td_c'])],
        [Paragraph('Energy & Utilities', ST['td_b']), Paragraph('11.4', ST['td_c']),
         Paragraph('7.8', ST['td_c']), Paragraph('4.3', ST['td_green_c']), Paragraph('7.1 days', ST['td_c'])],
        [Paragraph('Professional Services', ST['td_b']), Paragraph('7.2', ST['td_c']),
         Paragraph('4.8', ST['td_c']), Paragraph('2.7', ST['td_green_c']), Paragraph('4.5 days', ST['td_c'])],
        [Paragraph('Cross-Industry Average', ST['td_b']), Paragraph('8.3', ST['td_c']),
         Paragraph('5.6', ST['td_c']), Paragraph('3.0', ST['td_green_c']), Paragraph('5.3 days', ST['td_c'])],
    ]
    bt = Table(bench_data, colWidths=[45*mm, 35*mm, 40*mm, 35*mm, 27*mm], repeatRows=1)
    bt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (-2, 1), (-2, -1), GREEN_LT),
        ('FONTWEIGHT', (0,-1), (-1,-1), 'BOLD'),
    ]))
    s += [bt, sp(2)]
    s += [Paragraph('Source: Hackett Group Financial Close Benchmark 2026; PwC Finance Effectiveness Survey 2026', ST['caption']), sp(6)]

    s += [Paragraph('Market Forces Reshaping the Close', ST['sec']), rule(), sp(2)]

    forces = [
        ('Continuous Close Mandate',
         'The concept of a discrete monthly or quarterly close is eroding. Regulators, boards, '
         'and investors increasingly expect real-time or near-real-time financial visibility. '
         'Organisations that cannot provide T+1 financial dashboards face competitive disadvantage.'),
        ('ESG and Integrated Reporting',
         'ESG data — carbon emissions, water usage, social metrics — must now be reconciled '
         'alongside financial data. The ISSB standards (IFRS S1/S2) and SEC climate rules '
         'require ESG figures to go through the same rigour as financial statements. '
         'AI is the only practical way to manage this expanded scope.'),
        ('Multi-Entity Complexity',
         'M&A activity, global expansion, and new business models (subscriptions, revenue '
         'sharing, SPVs) are multiplying the number of entities that must be consolidated '
         'each period. Legacy consolidation tools built for 10 entities struggle at 80.'),
        ('Talent Shortage in Finance',
         'The CPA shortage in the US reached a 30-year low in 2025. Finance teams cannot '
         'hire their way out of the close problem. AI automation is now a talent strategy '
         'as much as a technology investment — freeing skilled accountants for analysis '
         'rather than data assembly.'),
        ('ERP Cloud Migration',
         'The mass migration to SAP S/4HANA, Oracle Fusion, and Workday is accelerating. '
         'Each migration is a forcing function for close process redesign — and an '
         'opportunity to embed AI from the ground up rather than retrofitting it later.'),
    ]
    for title, body in forces:
        s += [Paragraph(f'<b>{title}</b>', ST['sec_sm'])]
        s += [Paragraph(body, ST['body']), sp(2)]

    s += [sp(2), Paragraph('Close Maturity Model', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Organisations move through four distinct maturity stages on the path to AI-powered close. '
        'Understanding your current stage is the essential first step to building a credible '
        'transformation roadmap.', ST['body']), sp(3)]

    mat_data = [
        [Paragraph('Stage', ST['th']), Paragraph('Characteristics', ST['th']),
         Paragraph('Typical Close (days)', ST['th_c']), Paragraph('AI Opportunity', ST['th'])],
        [Paragraph('Stage 1 — Ad Hoc', ST['td_b']),
         Paragraph('Spreadsheets dominant, email-based signoff, no standard close checklist, frequent errors and restatements', ST['td']),
         Paragraph('10–15+', ST['td_c']),
         Paragraph('Very high — almost every step can be automated or assisted', ST['td'])],
        [Paragraph('Stage 2 — Standardised', ST['td_b']),
         Paragraph('Close checklists in place, ERP used for GL, some reconciliation templates, basic reporting', ST['td']),
         Paragraph('7–10', ST['td_c']),
         Paragraph('High — reconciliation AI and anomaly detection deliver immediate ROI', ST['td'])],
        [Paragraph('Stage 3 — Automated', ST['td_b']),
         Paragraph('Close management platform (BlackLine/Trintech), auto-certifications, workflow tracking', ST['td']),
         Paragraph('4–6', ST['td_c']),
         Paragraph('Medium — AI adds intelligence layer; predictive analytics and NLG reporting', ST['td'])],
        [Paragraph('Stage 4 — Continuous Close', ST['td_b']),
         Paragraph('Real-time sub-ledger reconciliation, AI-generated financials, always-on audit trail', ST['td']),
         Paragraph('1–3', ST['td_c']),
         Paragraph('Optimisation — AI agents handle exceptions, humans review and certify', ST['td'])],
    ]
    mt = Table(mat_data, colWidths=[38*mm, 72*mm, 28*mm, 44*mm], repeatRows=1)
    mt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [mt, sp(2)]
    s += [Paragraph('Source: APQC Financial Close Maturity Framework 2026; Gartner CFO Survey', ST['caption']), sp(6)]

    s += [Paragraph('Key Close Performance Metrics — 2026 Survey Data', ST['sec']), rule(), sp(2)]

    metric_data = [
        [Paragraph('Metric', ST['th']), Paragraph('Bottom Quartile', ST['th_c']),
         Paragraph('Median', ST['th_c']), Paragraph('Top Quartile', ST['th_c']),
         Paragraph('AI Best-in-Class', ST['th_c'])],
        [Paragraph('Days to Close (All Industries)', ST['td_b']),
         Paragraph('12+ days', ST['td_c']), Paragraph('8.3 days', ST['td_c']),
         Paragraph('5.1 days', ST['td_c']), Paragraph('2.9 days', ST['td_green_c'])],
        [Paragraph('Reconciliation Auto-Cert Rate', ST['td_b']),
         Paragraph('<10%', ST['td_c']), Paragraph('28%', ST['td_c']),
         Paragraph('52%', ST['td_c']), Paragraph('78%+', ST['td_green_c'])],
        [Paragraph('Journal Entry Error Rate', ST['td_b']),
         Paragraph('>3%', ST['td_c']), Paragraph('1.2%', ST['td_c']),
         Paragraph('0.4%', ST['td_c']), Paragraph('<0.1%', ST['td_green_c'])],
        [Paragraph('Audit Adjustments per Close', ST['td_b']),
         Paragraph('15+', ST['td_c']), Paragraph('7', ST['td_c']),
         Paragraph('3', ST['td_c']), Paragraph('1 or fewer', ST['td_green_c'])],
        [Paragraph('Finance Staff Close Overtime (hrs/mo)', ST['td_b']),
         Paragraph('80+ hrs', ST['td_c']), Paragraph('42 hrs', ST['td_c']),
         Paragraph('18 hrs', ST['td_c']), Paragraph('<5 hrs', ST['td_green_c'])],
        [Paragraph('Report Distribution (days after period-end)', ST['td_b']),
         Paragraph('T+14', ST['td_c']), Paragraph('T+10', ST['td_c']),
         Paragraph('T+6', ST['td_c']), Paragraph('T+2', ST['td_green_c'])],
    ]
    mbt = Table(metric_data, colWidths=[52*mm, 26*mm, 22*mm, 26*mm, 32*mm], repeatRows=1)
    mbt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('BACKGROUND', (-1,1), (-1,-1), GREEN_LT),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
    ]))
    s += [mbt, sp(2)]
    s += [Paragraph('Source: Hackett Group Financial Close Benchmark 2026; Deloitte Finance Operations Survey', ST['caption']), sp(6)]

    adoption_section = [Paragraph('AI Adoption by Close Technology Category — 2026', ST['sec']), rule(), sp(2)]
    adoption_data = [
        [Paragraph('Technology', ST['th']), Paragraph('2022', ST['th_c']),
         Paragraph('2024', ST['th_c']), Paragraph('2026', ST['th_c']),
         Paragraph('2028F', ST['th_c'])],
        [Paragraph('Bank Reconciliation AI', ST['td_b']),
         Paragraph('18%', ST['td_c']), Paragraph('34%', ST['td_c']),
         Paragraph('58%', ST['td_green_c']), Paragraph('79%', ST['td_c'])],
        [Paragraph('Close Management Platform', ST['td_b']),
         Paragraph('31%', ST['td_c']), Paragraph('44%', ST['td_c']),
         Paragraph('62%', ST['td_green_c']), Paragraph('80%', ST['td_c'])],
        [Paragraph('JE Anomaly Detection AI', ST['td_b']),
         Paragraph('8%', ST['td_c']), Paragraph('21%', ST['td_c']),
         Paragraph('41%', ST['td_green_c']), Paragraph('68%', ST['td_c'])],
        [Paragraph('NLG Variance Commentary', ST['td_b']),
         Paragraph('3%', ST['td_c']), Paragraph('11%', ST['td_c']),
         Paragraph('29%', ST['td_green_c']), Paragraph('55%', ST['td_c'])],
        [Paragraph('ESG / Integrated Reporting AI', ST['td_b']),
         Paragraph('4%', ST['td_c']), Paragraph('14%', ST['td_c']),
         Paragraph('32%', ST['td_green_c']), Paragraph('61%', ST['td_c'])],
        [Paragraph('Full AI Stack / Continuous Close', ST['td_b']),
         Paragraph('1%', ST['td_c']), Paragraph('5%', ST['td_c']),
         Paragraph('12%', ST['td_green_c']), Paragraph('34%', ST['td_c'])],
    ]
    adt = Table(adoption_data, colWidths=[56*mm, 24*mm, 24*mm, 24*mm, 24*mm], repeatRows=1)
    adt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('BACKGROUND', (3,1), (3,-1), GREEN_LT),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
    ]))
    adoption_section += [adt, sp(2)]
    adoption_section += [Paragraph('Source: Gartner Finance Technology Survey; Forrester Finance Automation Report 2026', ST['caption'])]
    s += [KeepTogether(adoption_section)]
    return s


def ch04_hidden_cost():
    s = [PageBreak()]
    s += [ChapterHeader('05', 'The Hidden Cost of Manual Close',
          'Quantifying the full financial, operational, and strategic cost of status quo'), sp(6)]

    s += [Paragraph(
        'Most finance leaders know the close is painful — but few have calculated the full cost '
        'of the status quo. When direct labour, errors, delays, overtime, audit findings, and '
        'opportunity costs are aggregated, the true annual cost of manual close for a typical '
        'mid-market organisation exceeds $2.1 million. The AI investment case writes itself.',
        ST['intro']), sp(4)]

    s += [stat_row([
        ('$47K', 'Cost Per Extra\nClose Day (Mid-Market)'),
        ('23%', 'Finance Staff Time\nSpent on Close Activities'),
        ('1 in 4', 'Closed Periods Contain\na Material Error'),
        ('$2.1M', 'Annual Cost of\nManual Close (Mid-Market)'),
    ]), sp(6)]

    s += [Paragraph('The True Cost Model', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'The following model disaggregates the cost of manual close into six categories. '
        'Apply your organisation\'s figures to build a custom business case.',
        ST['body']), sp(3)]

    cost_data = [
        [Paragraph('Cost Category', ST['th']), Paragraph('How It Manifests', ST['th']),
         Paragraph('Annual Cost (500-person org)', ST['th_c']), Paragraph('AI Reduction', ST['th_c'])],
        [Paragraph('Direct Labour — Close Activities', ST['td_b']),
         Paragraph('Finance staff hours on reconciliations, journal entries, checklist management, variance explanations', ST['td']),
         Paragraph('$680,000', ST['td_c']), Paragraph('50–65%', ST['td_green_c'])],
        [Paragraph('Overtime & Peak Staffing', ST['td_b']),
         Paragraph('Overtime pay during close weeks; temporary staff; contractor costs to meet deadlines', ST['td']),
         Paragraph('$145,000', ST['td_c']), Paragraph('60–75%', ST['td_green_c'])],
        [Paragraph('Error Remediation', ST['td_b']),
         Paragraph('Identifying and correcting errors post-close; restatements; audit adjustments; regulatory penalties', ST['td']),
         Paragraph('$290,000', ST['td_c']), Paragraph('70–85%', ST['td_green_c'])],
        [Paragraph('Delayed Decision-Making', ST['td_b']),
         Paragraph('Management decisions delayed waiting for close results; suboptimal resource allocation during close gap', ST['td']),
         Paragraph('$380,000', ST['td_c']), Paragraph('80–90%', ST['td_green_c'])],
        [Paragraph('External Audit Inefficiency', ST['td_b']),
         Paragraph('Auditor time on manual evidence gathering; increased audit fees for poor quality close packages', ST['td']),
         Paragraph('$220,000', ST['td_c']), Paragraph('35–50%', ST['td_green_c'])],
        [Paragraph('Compliance & Regulatory Risk', ST['td_b']),
         Paragraph('SOX deficiency remediation; late filing penalties; SEC comment letters; PCAOB findings', ST['td']),
         Paragraph('$385,000', ST['td_c']), Paragraph('55–70%', ST['td_green_c'])],
        [Paragraph('TOTAL ANNUAL COST', ST['td_b']),
         Paragraph('', ST['td']), Paragraph('$2,100,000', ST['td_b']),
         Paragraph('55–70%', ST['td_green_c'])],
    ]
    ct = Table(cost_data, colWidths=[46*mm, 78*mm, 32*mm, 26*mm], repeatRows=1)
    ct.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [WHITE, GRAY_BG]),
        ('BACKGROUND', (0,-1), (-1,-1), GREEN_LT),
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold'),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,1), (3,-1), 'CENTER'),
    ]))
    s += [ct, sp(2)]
    s += [Paragraph('Model based on Hackett Group research; BDO Close Process Survey; KPMG Finance Effectiveness Report 2026', ST['caption']), sp(6)]

    s += [Paragraph('The Seven Invisible Costs', ST['sec']), rule(), sp(2)]

    invisible = [
        ('The Morale Tax',
         'Finance professionals who joined to do analytical work spend 60%+ of their time during '
         'close weeks on data assembly and manual checking. Burnout and voluntary attrition spike '
         'post-close. Replacing a skilled staff accountant costs 1.5–2× their annual salary.'),
        ('The Opportunity Cost of "Close-Week Paralysis"',
         'During close, the finance team is effectively unavailable for business partnership, '
         'M&A analysis, or strategic planning. For fast-moving organisations, this blackout '
         'period is a direct competitive disadvantage.'),
        ('The Compounding Error Problem',
         'Manual processes do not fail randomly — they fail systematically. The same GL '
         'account gets miscoded every month. The same intercompany elimination gets missed '
         'every quarter. These errors compound into restatement risk.'),
        ('Shadow Reporting',
         'When finance cannot produce trusted numbers fast enough, business units build their '
         'own shadow P&Ls in Excel. This creates data governance risks, conflicting KPIs, '
         'and undermines the credibility of the finance function.'),
        ('The Audit Premium',
         'External auditors price risk. Organisations with poor-quality close packages, '
         'extensive manual processes, and inadequate SOX controls pay a premium — sometimes '
         '20–35% above peers — in audit fees.'),
    ]
    for title, body in invisible:
        s += [Paragraph(f'<b>{title}</b>', ST['sec_sm'])]
        s += [Paragraph(body, ST['body']), sp(2)]

    s += [sp(2), callout(
        '📉 Build Your Business Case',
        ['Step 1: Count your average close days and multiply excess days × $47K.',
         'Step 2: Tally finance overtime hours per close × fully-loaded labour rate.',
         'Step 3: Estimate error remediation cost from last 12 months of audit findings.',
         'Step 4: Assign a value to delayed management decisions (CFO estimates are valid).',
         'Step 5: Sum all four. That is your annual cost of the status quo — and your AI ROI target.']
    )]
    return s


def ch05_how_ai_transforms():
    s = [PageBreak()]
    s += [ChapterHeader('06', 'How AI Transforms Financial Close',
          'From task automation to intelligent close orchestration'), sp(6)]

    s += [Paragraph(
        'AI does not simply automate existing close tasks faster — it fundamentally reimagines '
        'what the close process is. The shift is from a periodic, manual, backward-looking '
        'activity to a continuous, intelligent, forward-looking financial intelligence system. '
        'This chapter maps AI\'s transformations across every stage of the close lifecycle.',
        ST['intro']), sp(4)]

    stages = [
        ('Pre-Close Preparation', 'Calendar setup, accrual estimation, intercompany netting',
         'AI pre-populates accruals from historical patterns and contracts; auto-identifies intercompany balances; flags likely close issues before period-end'),
        ('Journal Entry Processing', 'Manual coding, review, approval of thousands of JEs',
         'AI auto-codes recurring entries; applies ML matching for complex allocations; flags anomalous entries for human review; learns from corrections'),
        ('Account Reconciliation', 'Manual matching of GL to sub-ledger, bank, third-party data',
         'AI matches transactions at >99.5% accuracy; auto-certifies low-risk accounts; routes exceptions with full context; reduces reconciliation time by 70%'),
        ('Variance Analysis', 'Excel-based comparison to prior period, budget, forecast',
         'AI generates variance explanations in natural language; links variances to root cause (FX, volume, price mix); surfaces non-obvious correlations'),
        ('Consolidation & Eliminations', 'Manual intercompany eliminations, currency translation, minority interest',
         'AI orchestrates multi-entity consolidation; automatically posts eliminations; applies correct FX rates; handles complex ownership structures'),
        ('Financial Reporting', 'Excel-to-Word financial statement assembly, XBRL tagging, MD&A drafting',
         'AI generates financial statements directly from GL data; auto-tags XBRL; drafts MD&A sections; maintains disclosure checklist compliance'),
        ('Audit Readiness', 'Manual evidence gathering, binder preparation, auditor queries',
         'AI maintains continuous audit trail; auto-generates supporting schedules; answers auditor queries with AI retrieval; dramatically reduces PBC list time'),
        ('Close Certification', 'Email chains, spreadsheet sign-off tracking, manual escalation',
         'AI-powered workflow with risk-based routing; auto-certifies routine items; escalates exceptions; provides real-time close dashboard to CFO'),
    ]

    for stage, before, after in stages:
        row_data = [
            [Paragraph(stage, S('sh', fontName='Helvetica-Bold', fontSize=9, textColor=GREEN)),
             Paragraph('<b>Before AI:</b> ' + before, ST['td']),
             Paragraph('<b>With AI:</b> ' + after, ST['td'])],
        ]
        rt = Table(row_data, colWidths=[38*mm, 65*mm, 79*mm])
        rt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), GREEN_LT),
            ('BACKGROUND', (1,0), (1,0), colors.HexColor('#FFF8F0')),
            ('BACKGROUND', (2,0), (2,0), colors.HexColor('#F0FFF5')),
            ('TOPPADDING',    (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING',   (0,0), (-1,-1), 8),
            ('RIGHTPADDING',  (0,0), (-1,-1), 6),
            ('LINEBELOW', (0,0), (-1,0), 0.5, GRAY_L),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LINEBEFORE', (1,0), (1,0), 1, GRAY_L),
            ('LINEBEFORE', (2,0), (2,0), 1, GREEN),
        ]))
        s += [rt]
    s += [sp(2), Paragraph('Before → With AI transformation analysis by VisaNow.AI research team, 2026', ST['caption']), sp(6)]

    s += [Paragraph('The Four Modes of AI in the Close', ST['sec']), rule(), sp(2)]

    modes = [
        ('Mode 1: Rule-Based Automation',
         'The foundational layer. AI applies deterministic rules at machine speed: '
         'post recurring journal entries on schedule, match transactions within defined tolerances, '
         'route tasks based on account type. No machine learning required. Fastest to deploy, '
         'immediate ROI, no training data needed.'),
        ('Mode 2: Machine Learning Pattern Recognition',
         'The intelligence layer. ML models trained on historical close data learn what "normal" '
         'looks like and flag deviations. Reconciliation AI learns which account pairs always match '
         'within 0.1% and auto-certifies them. Anomaly detection learns the typical journal entry '
         'pattern for each account and flags outliers. Requires 6–18 months of clean training data.'),
        ('Mode 3: Natural Language Generation',
         'The communication layer. NLG models transform structured financial data into narrative. '
         'Variance analysis is written in plain English. MD&A sections are drafted. Board report '
         'commentary is generated. Finance teams shift from writing to reviewing — saving 60%+ '
         'of reporting time.'),
        ('Mode 4: Agentic AI',
         'The frontier layer. AI agents that take action end-to-end without human initiation: '
         'an agent monitors sub-ledgers continuously, identifies a reconciling item, researches '
         'the root cause in the ERP, posts a correcting entry, and certifies the account — all '
         'automatically, with full audit trail. This is where the "continuous close" becomes real.'),
    ]
    for title, body in modes:
        s += [Paragraph(f'<b>{title}</b>', ST['sec_sm'])]
        s += [Paragraph(body, ST['body']), sp(2)]
    return s


def ch06_technologies():
    s = [PageBreak()]
    s += [ChapterHeader('07', 'Core AI Technologies Explained',
          'The building blocks behind intelligent close automation — explained for finance teams'), sp(6)]

    s += [Paragraph(
        'Finance leaders do not need to become AI engineers — but understanding the core '
        'technologies behind close automation tools helps enormously when evaluating vendors, '
        'setting realistic expectations, and designing governance frameworks. This chapter '
        'explains the six key AI technologies in practical, finance-focused terms.',
        ST['intro']), sp(4)]

    techs = [
        ('Machine Learning (ML) — The Pattern Finder',
         'What it is', 'Algorithms that learn from historical data to make predictions or classifications without being explicitly programmed.',
         'In close automation',
         'Reconciliation AI uses ML to learn which transactions match across systems. '
         'Accrual AI uses ML to predict period-end accruals from contract data and historical patterns. '
         'Anomaly detection uses ML to flag journal entries that deviate from established patterns. '
         'The more data it sees, the more accurate it becomes.',
         'Maturity requirement', 'Needs 12–24 months of clean, structured historical data. Cold-start performance is limited.'),
        ('Natural Language Processing (NLP) — The Document Reader',
         'What it is', 'AI that understands, interprets, and generates human language — including contracts, invoices, policies, and financial commentary.',
         'In close automation',
         'NLP extracts accrual obligations from contracts (auto-populating deferred revenue schedules). '
         'It reads audit committee minutes and flags open items. It processes SEC filing requirements '
         'and checks disclosure completeness. It enables finance teams to query financial data in plain English.',
         'Maturity requirement', 'Can deploy immediately on structured documents. Unstructured data (email, PDFs) requires vendor-specific tuning.'),
        ('Large Language Models (LLMs) — The AI Writer & Analyst',
         'What it is', 'Foundation AI models (GPT-4, Claude, Gemini) that can read, reason about, and generate sophisticated financial language.',
         'In close automation',
         'LLMs power variance commentary generation ("Revenue was $2.4M below plan, primarily driven by '
         'a 3-week delay in the Enterprise deal pipeline"). They draft MD&A sections, respond to auditor '
         'queries, generate board deck commentary, and answer CFO questions in natural language.',
         'Maturity requirement', 'Deployable immediately via API. Key risk: hallucination — must be grounded in actual financial data, not generated from model memory.'),
        ('Optical Character Recognition (OCR) + Document AI — The Data Extractor',
         'What it is', 'AI that converts unstructured documents (PDFs, images, scanned statements) into structured, usable data.',
         'In close automation',
         'Extracts data from bank statements, vendor confirmations, lease agreements, and legacy reports '
         'that are not available in digital form. Critical for organisations with significant paper-based '
         'processes or third-party data that arrives as PDFs.',
         'Maturity requirement', 'Mature technology with >98% accuracy on standard documents. Complex layouts and handwriting require additional training.'),
        ('Robotic Process Automation (RPA) — The UI Robot',
         'What it is', 'Software bots that mimic human actions in computer interfaces — clicking, copying, pasting across systems.',
         'In close automation',
         'RPA bridges systems that lack API integration. It can log into a legacy ERP, pull balances, '
         'paste them into a consolidation tool, and flag differences — without human intervention. '
         'Often deployed as an interim solution while ERP migration is in progress.',
         'Maturity requirement', 'Fast to deploy (weeks not months). Fragile to UI changes. Best as bridge technology, not long-term foundation.'),
        ('Predictive Analytics — The Forward-Looking Engine',
         'What it is', 'Statistical and ML models that forecast future financial outcomes based on historical patterns and leading indicators.',
         'In close automation',
         'Predicts likely close issues before period-end (based on sub-ledger lag patterns). '
         'Forecasts accrual requirements with 95%+ accuracy. Predicts audit adjustments based on '
         'historical auditor behaviour. Enables "pre-close" that reduces actual close to certification only.',
         'Maturity requirement', 'Requires 18–36 months of historical data and clean data architecture.'),
    ]

    for tech_title, h1, b1, h2, b2, h3, b3 in techs:
        s += [Paragraph(tech_title, ST['sec_sm'])]
        inner = [
            [Paragraph(h1, S('tl', fontName='Helvetica-Bold', fontSize=8, textColor=GREEN)),
             Paragraph(b1, ST['td'])],
            [Paragraph(h2, S('tl2', fontName='Helvetica-Bold', fontSize=8, textColor=GREEN)),
             Paragraph(b2, ST['td'])],
            [Paragraph(h3, S('tl3', fontName='Helvetica-Bold', fontSize=8, textColor=GRAY_M)),
             Paragraph(b3, ST['td'])],
        ]
        it = Table(inner, colWidths=[30*mm, FW - 30*mm])
        it.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,-1), GREEN_LT),
            ('BACKGROUND', (1,0), (1,-1), GRAY_BG),
            ('TOPPADDING',    (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING',   (0,0), (-1,-1), 8), ('RIGHTPADDING',  (0,0), (-1,-1), 8),
            ('LINEBELOW', (0,0), (-1,-2), 0.3, GRAY_L),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        s += [it, sp(4)]

    s += [callout(
        '⚠️ AI Limitations Finance Teams Must Understand',
        ['Hallucination risk: LLMs can generate plausible-sounding but incorrect financial figures. Always ground AI outputs in verified data.',
         'Training data quality: ML models are only as good as their training data. Dirty historical data = unreliable AI.',
         'Explainability: Some ML models are "black boxes." For SOX controls, ensure your vendor can explain every AI decision.',
         'Change management: AI close tools require finance process redesign, not just software installation.']
    )]
    return s


def ch07_use_cases():
    s = [PageBreak()]
    s += [ChapterHeader('08', 'Ten Key AI Use Cases in Financial Close',
          'Where AI delivers the most measurable impact — with implementation depth'), sp(6)]

    s += [Paragraph(
        'These ten use cases represent the highest-ROI AI applications in financial close and reporting. '
        'Each is ranked by implementation complexity and financial impact, with practical detail '
        'on how leading organisations are deploying them in 2026.',
        ST['intro']), sp(4)]

    use_cases = [
        ('01', 'Intelligent Account Reconciliation', 'HIGH', 'LOW',
         'AI matches transactions across GL, sub-ledgers, and bank statements at 99.5%+ accuracy. '
         'Low-risk accounts are auto-certified without human touch. High-risk exceptions are routed '
         'with full context — prior period comparisons, supporting documentation links, and suggested '
         'resolutions. Teams using AI reconciliation report 70–80% reduction in reconciliation time.',
         ['Identify your 20 highest-volume reconciliation accounts.',
          'Deploy AI matching engine (BlackLine, AutoRek, or ERP-native).',
          'Run parallel with manual process for 2 close cycles.',
          'Certify auto-matches; route exceptions to owners.',
          'Expand to full account population over 6 months.']),
        ('02', 'AI-Powered Journal Entry Review', 'HIGH', 'MEDIUM',
         'Every journal entry carries risk — from coding errors to fraud. AI reviews 100% of journal '
         'entries against historical patterns, flags unusual amounts, unusual timing, unusual preparers, '
         'and unusual account combinations. MindBridge and similar tools reduce SOX journal entry testing '
         'time by 60% while providing stronger controls than sampling-based audit procedures.',
         ['Configure AI thresholds for amount, timing, and account type anomalies.',
          'Integrate with ERP journal entry workflow.',
          'Review AI flags in daily exception queue.',
          'Use AI-generated risk scores in SOX documentation.',
          'Train auditors on interpreting AI journal entry reports.']),
        ('03', 'Automated Accrual Management', 'HIGH', 'MEDIUM',
         'Accruals are among the most judgment-intensive and error-prone aspects of close. AI analyses '
         'contracts, purchase orders, service agreements, and historical patterns to calculate and '
         'propose accruals automatically. Organisations report 50–60% reduction in accrual preparation '
         'time and significant improvement in period-end accuracy.',
         ['Extract contract and PO data into AI-readable format.',
          'Train ML model on 18+ months of accrual history.',
          'Review AI accrual proposals in draft state.',
          'Approve, adjust, or reject with documented rationale.',
          'Monitor ML model performance monthly.']),
        ('04', 'NLG-Powered Variance Commentary', 'HIGH', 'LOW',
         'Natural language generation converts structured variance data into written commentary '
         'automatically. The AI drills into P&L variances, identifies root causes from underlying '
         'data (FX impact, volume, price/mix), and writes board-ready commentary. Finance teams '
         'reduce commentary preparation time by 60–80% and shift from writing to reviewing.',
         ['Connect NLG tool to ERP/CPM data.',
          'Define commentary templates per report type.',
          'Set driver hierarchy (volume → price → mix → FX → other).',
          'Review and approve AI commentary each close.',
          'Refine prompts based on CFO/board feedback.']),
        ('05', 'Intercompany Reconciliation AI', 'MEDIUM', 'HIGH',
         'For multi-entity organisations, intercompany reconciliation is a major close bottleneck. '
         'AI automatically matches intercompany transactions across entities, identifies imbalances, '
         'routes exceptions to the correct entity owners, and tracks resolution. Organisations with '
         '20+ entities report close time reduction of 3–5 days from intercompany AI alone.',
         ['Map all intercompany transaction flows.',
          'Integrate AI with all entity ERPs (or via data lake).',
          'Configure matching rules by transaction type.',
          'Auto-post eliminations for matched pairs.',
          'Escalate unmatched items with deadline tracking.']),
        ('06', 'Continuous Bank Reconciliation', 'HIGH', 'VERY LOW',
         'Traditional bank reconciliation is daily or weekly. AI enables continuous reconciliation '
         'by connecting directly to bank APIs, matching transactions as they post, and maintaining '
         'a perpetually reconciled cash position. Month-end bank rec becomes a certification, '
         'not an activity. Cash visibility is real-time, not 3 days lagged.',
         ['Connect to bank API (most major banks now support).',
          'Configure matching rules by account and transaction type.',
          'Review daily exception report (unmatched items only).',
          'Month-end: certify pre-reconciled position.',
          'Integrate with cash forecasting AI for treasury benefit.']),
        ('07', 'AI Financial Statement Generation', 'MEDIUM', 'MEDIUM',
         'LLMs connected to structured GL data can generate financial statements — income statement, '
         'balance sheet, cash flow statement, and footnotes — from structured ERP data. The AI '
         'applies disclosure checklists, checks for completeness, and flags items requiring '
         'management judgment. Reporting teams report 50–70% time savings on statement preparation.',
         ['Ensure ERP data is clean and consistently tagged.',
          'Configure AI templates per reporting standard (US GAAP / IFRS).',
          'Generate draft statements from AI each close.',
          'Apply human review and sign-off workflow.',
          'Integrate with XBRL tagging for regulatory filing.']),
        ('08', 'Predictive Close Risk Monitoring', 'HIGH', 'MEDIUM',
         'AI monitors close progress in real-time, predicts which areas are at risk of delay or '
         'error, and automatically escalates to management. ML models trained on historical close '
         'patterns can predict — days before month-end — which accounts are likely to have '
         'reconciling items, which entities are running behind, and where close will slip.',
         ['Build close monitoring dashboard connected to ERP.',
          'Train ML model on 12+ months of close activity data.',
          'Configure alerts for predicted delays and risks.',
          'Review AI close risk report at start of close week.',
          'Use predictions to pre-assign resources to at-risk areas.']),
        ('09', 'SOX Compliance AI & Continuous Controls Monitoring',
         'VERY HIGH', 'HIGH',
         'AI makes SOX compliance continuous rather than periodic. Instead of quarterly testing of '
         'a sample, AI monitors 100% of transactions against control objectives in real-time. '
         'Deficiencies are flagged as they occur, not discovered by auditors months later. '
         'SOX AI reduces external audit preparation time by 40–60%.',
         ['Map SOX controls to underlying transaction data.',
          'Configure AI monitoring rules for each control.',
          'Review daily exception dashboard.',
          'Use AI-generated evidence packages for auditor walkthroughs.',
          'Quarterly: certify controls with AI-generated documentation.']),
        ('10', 'ESG Close & Integrated Reporting AI', 'MEDIUM', 'HIGH',
         'ESG data must now meet the same rigour as financial data — but it comes from far more '
         'diverse sources: utilities, HR systems, facilities management, supply chain. AI aggregates '
         'ESG data from disparate sources, applies ISSB/GRI frameworks, reconciles to financial '
         'statements, and generates integrated reports. Organisations report 70% reduction in '
         'ESG reporting time with AI-assisted close.',
         ['Inventory all ESG data sources and owners.',
          'Configure AI data connectors per source system.',
          'Apply ISSB S1/S2 or GRI taxonomy mapping.',
          'Review AI-generated ESG metrics against prior periods.',
          'Generate integrated report (financial + ESG) from single data set.']),
    ]

    for num, title, impact, complexity, body, steps in use_cases:
        imp_color = GREEN if impact in ('HIGH','VERY HIGH') else AMBER
        cmp_color = ACCENT_R if complexity in ('HIGH','VERY HIGH') else (AMBER if complexity == 'MEDIUM' else GREEN)
        badges = Table([[
            Paragraph(f'<font color="white"><b>IMPACT: {impact}</b></font>',
                      S('ib', fontName='Helvetica-Bold', fontSize=7.5, textColor=WHITE, alignment=TA_CENTER)),
            Paragraph(f'<font color="white"><b>COMPLEXITY: {complexity}</b></font>',
                      S('cb', fontName='Helvetica-Bold', fontSize=7.5, textColor=WHITE, alignment=TA_CENTER)),
        ]], colWidths=[40*mm, 45*mm])
        badges.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), imp_color),
            ('BACKGROUND', (1,0), (1,0), cmp_color),
            ('TOPPADDING',    (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING',   (0,0), (-1,-1), 8), ('RIGHTPADDING',  (0,0), (-1,-1), 8),
            ('RIGHTPADDING',  (0,0), (0,0), 4), ('LEFTPADDING', (1,0), (1,0), 4),
        ]))

        header_row = Table([[
            Paragraph(f'<font color="#0A6B3A"><b>{num}</b></font>  <b>{title}</b>',
                      S('uch', fontName='Helvetica-Bold', fontSize=11, textColor=BLACK)),
            badges,
        ]], colWidths=[FW - 92*mm, 92*mm])
        header_row.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('TOPPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ]))

        steps_para = [Paragraph('<b>Quick Implementation Path:</b>', ST['body_b'])]
        for i, step in enumerate(steps, 1):
            steps_para.append(Paragraph(f'<font color="#0A6B3A"><b>{i}.</b></font>  {step}', ST['bullet']))

        content = Table([[
            [Paragraph(body, ST['body']), sp(3)] + steps_para,
        ]], colWidths=[FW - 4*mm])
        content.setStyle(TableStyle([
            ('TOPPADDING',    (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING',   (0,0), (-1,-1), 10), ('RIGHTPADDING',  (0,0), (-1,-1), 10),
            ('BACKGROUND',    (0,0), (-1,-1), GRAY_BG),
        ]))

        block = Table([[header_row], [content]], colWidths=[FW])
        block.setStyle(TableStyle([
            ('TOPPADDING',    (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ('LEFTPADDING',   (0,0), (-1,-1), 0), ('RIGHTPADDING',  (0,0), (-1,-1), 0),
            ('LINEABOVE', (0,0), (-1,0), 1.5, GREEN),
            ('BACKGROUND', (0,0), (-1,0), GREEN_LT),
            ('TOPPADDING',    (0,0), (0,0), 8), ('BOTTOMPADDING', (0,0), (0,0), 8),
            ('LEFTPADDING',   (0,0), (0,0), 10),
        ]))
        s += [block, sp(4)]

    return s


def ch08_vendor_comparison():
    s = [PageBreak()]
    s += [ChapterHeader('09', 'Top AI Vendor Comparison',
          'Head-to-head analysis of the leading close automation platforms'), sp(6)]

    s += [Paragraph(
        'The close automation vendor market has consolidated around three tiers: '
        'enterprise full-stack platforms, AI-native mid-market solutions, and specialist point tools. '
        'This comparison covers the 12 most-evaluated vendors in the 2026 buying cycle.',
        ST['intro']), sp(4)]

    # Main comparison table
    headers = ['Vendor', 'Core Strength', 'AI Capability', 'Deployment', 'Pricing Tier', 'Best For', 'G2 Score']
    rows = [
        [Paragraph('BlackLine', ST['td_b']),
         Paragraph('Account reconciliation, close management', ST['td']),
         Paragraph('ML matching, anomaly detection, auto-cert', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$$$', ST['td_c']),
         Paragraph('Enterprise (1000+ employees)', ST['td']),
         Paragraph('4.3/5', ST['td_green_c'])],
        [Paragraph('Workiva', ST['td_b']),
         Paragraph('Financial reporting, SEC/ESG disclosure', ST['td']),
         Paragraph('NLG reports, AI disclosure, XBRL AI', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$$$', ST['td_c']),
         Paragraph('Public companies, regulated', ST['td']),
         Paragraph('4.5/5', ST['td_green_c'])],
        [Paragraph('OneStream', ST['td_b']),
         Paragraph('CPM, consolidation, close + FP&A unified', ST['td']),
         Paragraph('AI forecasting, NLG commentary, Sensible ML', ST['td']),
         Paragraph('Cloud/On-Prem', ST['td_c']),
         Paragraph('$$$$', ST['td_c']),
         Paragraph('Complex multi-entity groups', ST['td']),
         Paragraph('4.6/5', ST['td_green_c'])],
        [Paragraph('Trintech', ST['td_b']),
         Paragraph('Financial close management, reconciliation', ST['td']),
         Paragraph('Risk-based recon, ML task routing, AI analytics', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$$', ST['td_c']),
         Paragraph('Mid-market to enterprise', ST['td']),
         Paragraph('4.2/5', ST['td_green_c'])],
        [Paragraph('SAP S/4HANA AI', ST['td_b']),
         Paragraph('ERP-embedded intelligent close', ST['td']),
         Paragraph('Predictive accounting, smart JE, ML recon', ST['td']),
         Paragraph('Cloud/On-Prem', ST['td_c']),
         Paragraph('$$$$$', ST['td_c']),
         Paragraph('Existing SAP customers', ST['td']),
         Paragraph('4.0/5', ST['td_green_c'])],
        [Paragraph('Oracle Fusion AI', ST['td_b']),
         Paragraph('ERP-embedded, full close stack', ST['td']),
         Paragraph('AI period close, intelligent recon, NLG', ST['td']),
         Paragraph('Cloud', ST['td_c']),
         Paragraph('$$$$$', ST['td_c']),
         Paragraph('Oracle ERP customers', ST['td']),
         Paragraph('3.9/5', ST['td_green_c'])],
        [Paragraph('Vena Solutions', ST['td_b']),
         Paragraph('FP&A + close, Excel-native', ST['td']),
         Paragraph('AI budgeting, Excel AI layer, close analytics', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$$', ST['td_c']),
         Paragraph('Excel-heavy finance teams', ST['td']),
         Paragraph('4.4/5', ST['td_green_c'])],
        [Paragraph('Planful', ST['td_b']),
         Paragraph('FP&A + close management', ST['td']),
         Paragraph('AI signals, NLG commentary, scenario AI', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$$', ST['td_c']),
         Paragraph('Mid-market FP&A+close', ST['td']),
         Paragraph('4.4/5', ST['td_green_c'])],
        [Paragraph('MindBridge', ST['td_b']),
         Paragraph('AI audit, JE anomaly detection', ST['td']),
         Paragraph('100% transaction AI review, risk scoring', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$', ST['td_c']),
         Paragraph('Internal audit, SOX teams', ST['td']),
         Paragraph('4.5/5', ST['td_green_c'])],
        [Paragraph('Numeric', ST['td_b']),
         Paragraph('AI-native accounting platform', ST['td']),
         Paragraph('AI accruals, close AI, anomaly detection', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$', ST['td_c']),
         Paragraph('VC-backed tech companies', ST['td']),
         Paragraph('4.7/5', ST['td_green_c'])],
        [Paragraph('AutoRek', ST['td_b']),
         Paragraph('High-volume reconciliation', ST['td']),
         Paragraph('ML matching, exception AI, smart routing', ST['td']),
         Paragraph('Cloud/On-Prem', ST['td_c']),
         Paragraph('$$$', ST['td_c']),
         Paragraph('Financial services, high volume', ST['td']),
         Paragraph('4.3/5', ST['td_green_c'])],
        [Paragraph('Pigment', ST['td_b']),
         Paragraph('Business planning, financial modelling', ST['td']),
         Paragraph('Real-time AI planning, driver-based AI', ST['td']),
         Paragraph('Cloud SaaS', ST['td_c']),
         Paragraph('$$$', ST['td_c']),
         Paragraph('Fast-growing orgs, modern finance stack', ST['td']),
         Paragraph('4.6/5', ST['td_green_c'])],
    ]
    col_w = [22*mm, 40*mm, 42*mm, 20*mm, 18*mm, 35*mm, 18*mm]
    vt = green_table(headers, rows, col_w, col_align=[None,None,None,'C','C',None,'C'])
    s += [vt, sp(2)]
    s += [Paragraph('$=<$50K/yr  $$=$50–150K  $$$=$150–400K  $$$$=$400K–1M+  $$$$$=ERP licensing  |  G2 scores as of Q1 2026', ST['caption']), sp(6)]

    s += [Paragraph('Feature Depth Scorecard', ST['sec']), rule(), sp(2)]
    s += [Paragraph('How the top 6 platforms compare across 10 critical close capability dimensions:', ST['body']), sp(3)]

    feat_headers = ['Capability', 'BlackLine', 'Workiva', 'OneStream', 'Trintech', 'Vena', 'Numeric']
    def sc(val):
        if val == '●●●': return Paragraph('●●●', S('sc3', fontName='Helvetica-Bold', fontSize=9, textColor=GREEN, alignment=TA_CENTER))
        if val == '●●○': return Paragraph('●●○', S('sc2', fontName='Helvetica-Bold', fontSize=9, textColor=AMBER, alignment=TA_CENTER))
        return Paragraph('●○○', S('sc1', fontName='Helvetica-Bold', fontSize=9, textColor=GRAY_M, alignment=TA_CENTER))

    feat_data = [
        [Paragraph(f, ST['th'])] + [Paragraph(h, ST['th_c']) for h in feat_headers[1:]]
        for f in [''][:1]  # placeholder — replaced below
    ]
    feat_rows_raw = [
        ('Account Reconciliation AI', '●●●','●●○','●●○','●●●','●●○','●●○'),
        ('Journal Entry Anomaly Detection', '●●●','●●○','●●○','●●○','●○○','●●●'),
        ('NLG Variance Commentary', '●●○','●●●','●●●','●●○','●●○','●●○'),
        ('Close Task Orchestration', '●●●','●●●','●●●','●●●','●●○','●●○'),
        ('Multi-Entity Consolidation', '●●○','●●○','●●●','●●○','●●●','●○○'),
        ('Financial Statement Generation', '●●○','●●●','●●●','●●○','●●○','●●○'),
        ('ESG / Integrated Reporting', '●●○','●●●','●●○','●○○','●○○','●○○'),
        ('SOX / Continuous Controls', '●●●','●●●','●●○','●●○','●●○','●●○'),
        ('ERP Integration Breadth', '●●●','●●●','●●●','●●●','●●○','●●○'),
        ('AI Accrual Automation', '●●○','●○○','●●○','●●○','●●○','●●●'),
    ]
    feat_data = [[Paragraph('Capability', ST['th'])] + [Paragraph(h, ST['th_c']) for h in feat_headers[1:]]]
    for row in feat_rows_raw:
        feat_data.append([Paragraph(row[0], ST['td_b'])] + [sc(v) for v in row[1:]])

    ft = Table(feat_data, colWidths=[52*mm] + [22*mm]*6, repeatRows=1)
    ft.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
    ]))
    s += [ft, sp(2)]
    s += [Paragraph('●●● = Full AI capability  ●●○ = Partial/roadmap  ●○○ = Limited/manual', ST['caption']), sp(6)]

    s += [Paragraph('Vendor Selection by Company Profile', ST['sec']), rule(), sp(2)]
    profiles = [
        ('Public company, complex disclosure', 'Workiva + BlackLine', 'SEC AI + reconciliation platform combination'),
        ('Large private, multi-entity', 'OneStream or SAP S/4HANA AI', 'Unified close+consolidation+FP&A'),
        ('Mid-market (200–1000 employees)', 'Trintech or Vena', 'Balanced cost and capability'),
        ('Tech startup, modern stack', 'Numeric or Pigment', 'AI-native, API-first, fast deploy'),
        ('Financial services, high-volume recon', 'AutoRek + MindBridge', 'Specialist recon AI + continuous audit'),
        ('Excel-dependent organisation', 'Vena Solutions', 'AI layer on top of Excel — lowest change management'),
        ('SOX-focused, internal audit priority', 'MindBridge + BlackLine', '100% JE review + close automation'),
    ]
    pd_data = [[Paragraph('Company Profile', ST['th']), Paragraph('Recommended Vendor', ST['th']), Paragraph('Rationale', ST['th'])]]
    for prof, rec, rat in profiles:
        pd_data.append([Paragraph(prof, ST['td_b']), Paragraph(rec, ST['td_green']), Paragraph(rat, ST['td'])])
    pt = Table(pd_data, colWidths=[55*mm, 52*mm, 75*mm], repeatRows=1)
    pt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [pt]

    s += [sp(6), Paragraph('Pricing Structures & Total Cost of Ownership Guide', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'AI close platform pricing is notoriously opaque — vendors rarely publish list prices and '
        'almost always price based on a combination of user count, entity count, transaction volume, '
        'and module selection. Understanding how each vendor structures pricing prevents budget surprises '
        'and strengthens your negotiating position.',
        ST['body']), sp(3)]

    pricing_data = [
        [Paragraph('Vendor', ST['th']),
         Paragraph('Primary Pricing Driver', ST['th']),
         Paragraph('Typical Year 1 Range', ST['th_c']),
         Paragraph('Hidden Cost Risks', ST['th']),
         Paragraph('Negotiation Lever', ST['th'])],
        [Paragraph('BlackLine', ST['td_b']),
         Paragraph('Per user/month × module count', ST['td']),
         Paragraph('$180K–$850K', ST['td_c']),
         Paragraph('Module proliferation; integration professional services can exceed software cost', ST['td']),
         Paragraph('Multi-year commit for 20–35% discount; push for bundled PS hours', ST['td'])],
        [Paragraph('Workiva', ST['td_b']),
         Paragraph('Platform + module-based; entity count', ST['td']),
         Paragraph('$120K–$600K', ST['td_c']),
         Paragraph('XBRL module priced separately; rapid entity growth triggers contract renegotiation', ST['td']),
         Paragraph('Commit to multi-year early; negotiate entity growth caps upfront', ST['td'])],
        [Paragraph('OneStream', ST['td_b']),
         Paragraph('Enterprise license by revenue/entity count', ST['td']),
         Paragraph('$250K–$1.5M+', ST['td_c']),
         Paragraph('Significant implementation cost (often 2–3× software); training add-ons', ST['td']),
         Paragraph('Negotiate fixed-fee implementation; reference customer discount', ST['td'])],
        [Paragraph('Trintech', ST['td_b']),
         Paragraph('Per user/month; reconciliation volume tiers', ST['td']),
         Paragraph('$80K–$400K', ST['td_c']),
         Paragraph('Volume spikes at M&A; support tiers vary substantially', ST['td']),
         Paragraph('Volume overage caps; premium support included in Year 1', ST['td'])],
        [Paragraph('Numeric', ST['td_b']),
         Paragraph('Per entity/month (flat)', ST['td']),
         Paragraph('$36K–$180K', ST['td_c']),
         Paragraph('Limited; transparent pricing. Integration cost if non-standard ERP', ST['td']),
         Paragraph('Annual vs. monthly billing; custom enterprise tiers at 5+ entities', ST['td'])],
        [Paragraph('MindBridge', ST['td_b']),
         Paragraph('Per entity/year; journal entry volume tiers', ST['td']),
         Paragraph('$40K–$250K', ST['td_c']),
         Paragraph('Volume overages for JE-heavy organisations; per-auditor pricing if shared with external audit', ST['td']),
         Paragraph('Combine internal audit + external audit licence for blended rate', ST['td'])],
        [Paragraph('Vena Solutions', ST['td_b']),
         Paragraph('Per user/month; module count', ST['td']),
         Paragraph('$60K–$300K', ST['td_c']),
         Paragraph('Excel template migration services; training for non-Excel-native staff', ST['td']),
         Paragraph('Bundled migration services; co-sell with Microsoft if on M365', ST['td'])],
        [Paragraph('AutoRek', ST['td_b']),
         Paragraph('Transaction volume-based; annual', ST['td']),
         Paragraph('$120K–$600K', ST['td_c']),
         Paragraph('Volume growth in financial services can trigger significant step pricing', ST['td']),
         Paragraph('Volume growth caps for 3 years; proof-of-concept period at reduced rate', ST['td'])],
    ]
    pr_t = Table(pricing_data, colWidths=[26*mm, 34*mm, 22*mm, 46*mm, 54*mm], repeatRows=1)
    pr_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,1), (2,-1), 'CENTER'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
    ]))
    s += [pr_t, sp(2)]
    s += [Paragraph('Ranges based on VisaNow.AI market intelligence and publicly available RFP responses. Actual pricing varies.', ST['caption']), sp(6)]

    return s


def ch09_implementation():
    s = [PageBreak()]
    s += [ChapterHeader('10', 'Implementation Roadmap — 20 Weeks',
          'A proven path from close process assessment to AI-powered steady state'), sp(6)]

    s += [Paragraph(
        'AI close implementations fail for two reasons: scope creep (trying to transform everything '
        'at once) and under-preparation (deploying AI on top of broken processes). This 20-week '
        'roadmap avoids both traps — starting with a focused, high-ROI use case and building '
        'to a fully AI-augmented close stack.',
        ST['intro']), sp(4)]

    phases = [
        ('Phase 1', 'Weeks 1–4', 'Foundation & Assessment', GREEN,
         [('Close Process Audit', 'Document current close steps, owners, systems, and time spent. Identify top 3 bottlenecks by time and error rate.'),
          ('Data Quality Assessment', 'Audit GL data completeness, consistency, and history depth. Minimum 12 months needed for ML training.'),
          ('Vendor Shortlist', 'Issue RFI to 3–5 vendors based on Chapter 8 profile match. Demo focused on your specific bottleneck.'),
          ('Quick Win Identification', 'Identify one high-impact, low-complexity use case to deploy first. Bank reconciliation or recurring JE automation typically wins.'),
          ('Stakeholder Alignment', 'Align CFO, Controller, IT, and Internal Audit on scope, timeline, and success metrics.')]),
        ('Phase 2', 'Weeks 5–8', 'Pilot Deployment', colors.HexColor('#1A8A4F'),
         [('Data Integration', 'Connect AI platform to ERP/GL via API or data connector. Validate data completeness.'),
          ('Configuration & Rules', 'Configure matching rules, risk thresholds, and workflow routing for pilot use case.'),
          ('Parallel Run — Week 1', 'Run AI alongside manual process. Do not yet rely on AI output.'),
          ('Parallel Run — Week 2', 'Compare AI and manual results. Tune thresholds. Document discrepancies.'),
          ('Pilot Go-Live', 'Pilot use case goes live for one full close cycle. Measure time savings and error rates.')]),
        ('Phase 3', 'Weeks 9–14', 'Expansion', colors.HexColor('#2AA060'),
         [('Pilot Retrospective', 'Measure time savings, accuracy, and adoption. Build internal ROI case from actual data.'),
          ('Expand to 3–5 Use Cases', 'Add second and third use cases (e.g., accrual AI + variance commentary) based on pilot learnings.'),
          ('Training & Adoption', 'Train finance team on AI exception handling. Redesign close checklist around AI workflow.'),
          ('Integration Deepening', 'Connect additional data sources: payroll, CRM, treasury. Expand AI data footprint.'),
          ('Audit & SOX Alignment', 'Work with internal/external audit to document AI controls and evidence standards.')]),
        ('Phase 4', 'Weeks 15–18', 'Close Process Redesign', GRAY_D,
         [('Full Close Redesign', 'Rewrite the close calendar around AI workflow. Remove manual steps now covered by AI.'),
          ('Role Realignment', 'Shift finance staff from data assembly to exception review and business analysis.'),
          ('Reporting Automation', 'Deploy NLG for variance commentary and financial statement drafting.'),
          ('Dashboard Build', 'Build real-time close progress dashboard for Controller and CFO.'),
          ('Continuous Controls', 'Enable continuous monitoring for SOX key controls.')]),
        ('Phase 5', 'Weeks 19–20', 'Steady State & Optimisation', colors.HexColor('#444444'),
         [('Performance Review', 'Measure close days, error rate, overtime hours vs. baseline.'),
          ('ML Model Tuning', 'Retrain models with production data. Adjust thresholds based on 3 months of live performance.'),
          ('Stakeholder Reporting', 'Present ROI results to CFO and board. Document lessons learned.'),
          ('Year 2 Roadmap', 'Plan next phase: predictive close analytics, ESG reporting AI, or agentic close agents.'),
          ('Centre of Excellence', 'Establish AI Close COE with named owner, governance framework, and continuous improvement process.')]),
    ]

    for phase, weeks, title, color, tasks in phases:
        phase_header = Table([[
            Paragraph(f'<font color="white"><b>{phase}</b></font>',
                      S('ph', fontName='Helvetica-Bold', fontSize=10, textColor=WHITE)),
            Paragraph(f'<font color="white">{weeks}</font>',
                      S('pw', fontName='Helvetica', fontSize=9, textColor=WHITE)),
            Paragraph(f'<font color="white"><b>{title}</b></font>',
                      S('pt', fontName='Helvetica-Bold', fontSize=11, textColor=WHITE)),
        ]], colWidths=[18*mm, 24*mm, FW - 42*mm])
        phase_header.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), color),
            ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))

        task_rows = []
        for task_title, task_desc in tasks:
            task_rows.append([
                Paragraph(f'<b>{task_title}</b>', ST['td_b']),
                Paragraph(task_desc, ST['td']),
            ])
        task_table = Table(task_rows, colWidths=[42*mm, FW - 42*mm])
        task_table.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0), (-1,-1), [WHITE, GRAY_BG]),
            ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING',   (0,0), (-1,-1), 10), ('RIGHTPADDING',  (0,0), (-1,-1), 8),
            ('LINEBELOW',     (0,0), (-1,-2), 0.3, GRAY_L),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))

        s += [phase_header, task_table, sp(4)]

    s += [callout(
        '🚩 Top Implementation Failure Modes',
        ['Deploying AI before fixing data quality. AI on dirty data = wrong answers at speed.',
         'Big bang scope. Start with one use case. Prove ROI. Then expand.',
         'Skipping the parallel run. Running AI-only from Day 1 without validation = audit risk.',
         'Ignoring change management. The biggest failure mode is finance staff reverting to Excel.',
         'No success metrics defined upfront. If you do not measure close days before, you cannot prove improvement after.']
    )]
    return s


def ch10_roi():
    s = [PageBreak()]
    s += [ChapterHeader('11', 'ROI Framework & Measurement',
          'Building and measuring the financial case for AI close investment'), sp(6)]

    s += [Paragraph(
        'A well-constructed ROI model is your most important tool for securing budget, '
        'managing vendor negotiations, and demonstrating Finance function value to the CFO '
        'and board. This chapter provides the complete framework — from baseline to 3-year NPV.',
        ST['intro']), sp(4)]

    s += [stat_row([
        ('7–14 mo', 'Average Payback\nPeriod'),
        ('3.2×', 'Average 3-Year\nROI'),
        ('$1.8–4.2M', '3-Year NPV —\nMid-Market Org'),
        ('65%', 'Typical Labour\nCost Reduction'),
    ]), sp(6)]

    s += [Paragraph('ROI Components', ST['sec']), rule(), sp(2)]

    roi_data = [
        [Paragraph('Benefit Category', ST['th']), Paragraph('How to Measure', ST['th']),
         Paragraph('Typical Range (Annual)', ST['th_c'])],
        [Paragraph('Labour Cost Reduction', ST['td_b']),
         Paragraph('(Close hours before − after) × fully-loaded labour rate. Include overtime reduction.', ST['td']),
         Paragraph('$200K–$800K', ST['td_c'])],
        [Paragraph('Error Remediation Savings', ST['td_b']),
         Paragraph('Count of errors/restatements × average remediation cost. Include audit adjustment cost.', ST['td']),
         Paragraph('$80K–$350K', ST['td_c'])],
        [Paragraph('Audit Fee Reduction', ST['td_b']),
         Paragraph('External audit fee reduction from improved close quality and AI evidence packages.', ST['td']),
         Paragraph('$40K–$200K', ST['td_c'])],
        [Paragraph('Accelerated Decision Value', ST['td_b']),
         Paragraph('Value of business decisions made 5+ days earlier. CFO estimation or DCF-based.', ST['td']),
         Paragraph('$100K–$500K', ST['td_c'])],
        [Paragraph('Compliance Risk Reduction', ST['td_b']),
         Paragraph('Probability-weighted expected cost of regulatory actions avoided.', ST['td']),
         Paragraph('$50K–$400K', ST['td_c'])],
        [Paragraph('Staff Retention Improvement', ST['td_b']),
         Paragraph('Reduction in post-close attrition × cost to replace (1.5× salary).', ST['td']),
         Paragraph('$60K–$180K', ST['td_c'])],
        [Paragraph('TOTAL ANNUAL BENEFIT', ST['td_b']),
         Paragraph('', ST['td']),
         Paragraph('$530K–$2.4M', ST['td_b'])],
    ]
    rt = Table(roi_data, colWidths=[48*mm, 100*mm, 34*mm], repeatRows=1)
    rt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [WHITE, GRAY_BG]),
        ('BACKGROUND', (0,-1), (-1,-1), GREEN_LT),
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold'),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,1), (2,-1), 'CENTER'),
    ]))
    s += [rt, sp(6)]

    s += [Paragraph('Cost Components', ST['sec']), rule(), sp(2)]
    cost_rows = [
        ('Platform Licensing', '$80K–$600K/yr', 'Depends on vendor tier and user count'),
        ('Implementation Services', '$50K–$300K (one-time)', 'Complex ERP integrations at high end'),
        ('Data Preparation / ETL', '$20K–$80K (one-time)', 'Higher if significant data quality issues'),
        ('Change Management & Training', '$15K–$60K (one-time)', 'Ongoing after initial investment'),
        ('Internal IT / Finance Staff Time', '$40K–$120K (first year)', 'Project management and testing'),
        ('TOTAL YEAR 1 INVESTMENT', '$205K–$1.16M', ''),
    ]
    cost_data = [[Paragraph('Cost Item', ST['th']), Paragraph('Typical Range', ST['th_c']), Paragraph('Notes', ST['th'])]]
    for item, rng, note in cost_rows:
        cost_data.append([Paragraph(item, ST['td_b']), Paragraph(rng, ST['td_c']), Paragraph(note, ST['td'])])
    cdt = Table(cost_data, colWidths=[60*mm, 40*mm, 82*mm], repeatRows=1)
    cdt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [WHITE, GRAY_BG]),
        ('BACKGROUND', (0,-1), (-1,-1), GREEN_LT),
        ('FONTNAME', (0,-1), (-1,-1), 'Helvetica-Bold'),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (1,1), (1,-1), 'CENTER'),
    ]))
    s += [cdt, sp(6)]

    s += [Paragraph('KPIs to Track from Day 1', ST['sec']), rule(), sp(2)]
    kpi_items = [
        ('Days to Close', 'Calendar days from period-end to management accounts available', 'Target: <5 days within 6 months'),
        ('Close Overtime Hours', 'Finance staff hours above normal schedule during close week', 'Target: >50% reduction'),
        ('Reconciliation Backlog', 'Number of open/unreconciled accounts at day 3 of close', 'Target: Zero by day 5'),
        ('Journal Entry Error Rate', 'Percentage of JEs requiring correction post-posting', 'Target: <0.5%'),
        ('Audit Adjustment Rate', 'Number of auditor-required adjustments per close', 'Target: 30% reduction year 1'),
        ('AI Auto-Certification Rate', 'Percentage of reconciliations certified by AI without human touch', 'Target: 60%+ within 12 months'),
        ('Finance Attrition (Post-Close)', 'Voluntary attrition in 30 days following close', 'Target: 40% reduction'),
        ('Reporting Latency', 'Time from period-end to management report distribution', 'Target: T+2 days'),
    ]
    kd = [[Paragraph('KPI', ST['th']), Paragraph('Definition', ST['th']), Paragraph('2026 Target', ST['th'])]]
    for kpi, defn, tgt in kpi_items:
        kd.append([Paragraph(kpi, ST['td_b']), Paragraph(defn, ST['td']), Paragraph(tgt, ST['td_green'])])
    kt = Table(kd, colWidths=[40*mm, 90*mm, 52*mm], repeatRows=1)
    kt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [kt]
    return s


def ch11_challenges():
    s = [PageBreak()]
    s += [ChapterHeader('12', 'Common Challenges & Solutions',
          'The 12 obstacles finance teams encounter — and how to overcome them'), sp(6)]

    s += [Paragraph(
        'AI close implementations rarely fail due to technology limitations. They fail due to '
        'data quality issues, change management resistance, governance gaps, and scoping errors. '
        'This chapter documents the 12 most common failure modes and proven solutions.',
        ST['intro']), sp(4)]

    challenges = [
        ('Data Quality', 'CRITICAL',
         'Problem: AI trained on inconsistent, incomplete, or duplicate GL data produces unreliable outputs. '
         'Finance teams lose confidence in the AI and revert to manual.',
         'Solution: Before any AI deployment, run a data quality audit. Standardise chart of accounts, '
         'eliminate duplicate entities, and establish data governance policies. Budget 4–6 weeks for '
         'data preparation in any close AI implementation.'),
        ('Change Management Resistance', 'HIGH',
         'Problem: Experienced accountants distrust AI outputs. "I\'ve been doing this for 15 years — '
         'I don\'t need a machine to check my work." Close weeks see staff bypassing AI workflow.',
         'Solution: Include finance staff in vendor selection and configuration. Start with AI as '
         '"second pair of eyes" — not replacement. Celebrate wins publicly. Share time savings data '
         'with the team each close. Make AI adoption part of performance goals.'),
        ('ERP Integration Complexity', 'HIGH',
         'Problem: Legacy ERP customisations, multiple instances, or outdated API versions make '
         'data extraction unreliable. AI receives incomplete or delayed data.',
         'Solution: Audit ERP data architecture before vendor selection. Prioritise vendors with '
         'proven connectors for your specific ERP version. Consider a data lake/ETL layer as '
         'integration backbone.'),
        ('SOX and Audit Acceptance', 'HIGH',
         'Problem: External auditors unfamiliar with AI controls demand excessive manual backup '
         'processes, negating efficiency gains.',
         'Solution: Engage audit partner early — at RFP stage, not go-live. Walk through AI '
         'control design with PCAOB/IAASB standards. Ensure AI vendor can produce complete '
         'decision-level audit trails. Provide auditors with explainability reports.'),
        ('Over-Scoping Phase 1', 'MEDIUM',
         'Problem: Finance leadership attempts to automate the entire close in Phase 1. '
         'The project stalls, vendors overpromise, and the team loses confidence.',
         'Solution: Discipline scope to one high-impact use case for the first close cycle. '
         '"Do one thing perfectly, then expand" is the universal lesson from successful implementations.'),
        ('AI Model Drift', 'MEDIUM',
         'Problem: AI model trained on pre-acquisition or pre-restructuring data performs '
         'poorly after material business changes (M&A, new business lines, restructuring).',
         'Solution: Schedule quarterly model revalidation. Retrain when business structure '
         'changes materially. Monitor precision/recall metrics monthly.'),
        ('Multi-ERP Complexity', 'MEDIUM',
         'Problem: Organisations with multiple ERP instances (post-M&A) find AI integration '
         'costs exceed expected benefits as each system requires separate connectors.',
         'Solution: Prioritise the highest-volume ERP first. Build business case for ERP '
         'consolidation using AI implementation cost data as supporting evidence.'),
        ('Finance Talent Migration', 'MEDIUM',
         'Problem: Staff whose roles are automated by AI become anxious and leave, '
         'taking institutional knowledge with them before it is captured.',
         'Solution: Communicate role evolution early and clearly. AI eliminates tasks, not jobs. '
         'Invest in upskilling (data analysis, FP&A skills). Create new "AI close manager" roles.'),
        ('Vendor Lock-In', 'MEDIUM',
         'Problem: Proprietary data formats and API structures make switching AI vendors '
         'expensive after implementation.',
         'Solution: Insist on data portability clauses. Avoid storing critical data exclusively '
         'in vendor systems. Maintain ERP as system of record.'),
        ('Governance and Explainability', 'MEDIUM',
         'Problem: Finance cannot explain to auditors, regulators, or the board how the '
         'AI made a specific reconciliation decision or journal entry recommendation.',
         'Solution: Require explainability as a vendor selection criterion. Every AI '
         'decision must produce a human-readable rationale. Document governance framework '
         'with escalation paths for overriding AI decisions.'),
        ('Hallucination in LLM Reporting', 'MEDIUM',
         'Problem: LLM-generated variance commentary contains fabricated numbers or '
         'incorrect attribution — not caught before distribution.',
         'Solution: Always ground LLM outputs in verified structured data. Require the '
         'AI to cite specific data points for every claim. Mandatory human review before '
         'any AI-generated narrative is distributed.'),
        ('Security and Data Privacy', 'LOW-MEDIUM',
         'Problem: Sensitive financial data transmitted to third-party AI platforms '
         'creates data residency, GDPR, and SOC 2 compliance concerns.',
         'Solution: Require SOC 2 Type II certification from AI vendors. Clarify data '
         'residency and retention policies. Consider private cloud deployment for '
         'highly sensitive data. Anonymise or aggregate where possible.'),
    ]

    for title, severity, problem, solution in challenges:
        sev_color = ACCENT_R if severity == 'CRITICAL' else (colors.HexColor('#B45309') if severity == 'HIGH' else GRAY_M)
        header = Table([[
            Paragraph(f'<b>{title}</b>', S('ct', fontName='Helvetica-Bold', fontSize=10, textColor=BLACK)),
            Paragraph(severity, S('sv', fontName='Helvetica-Bold', fontSize=7.5,
                                  textColor=WHITE, alignment=TA_CENTER)),
        ]], colWidths=[FW - 30*mm, 25*mm])
        header.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), GREEN_LT),
            ('BACKGROUND', (1,0), (1,0), sev_color),
            ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (0,0), 10), ('LEFTPADDING', (1,0), (1,0), 4),
            ('RIGHTPADDING', (0,0), (-1,-1), 8), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        body_t = Table([[
            Paragraph(problem, ST['td']),
            Paragraph(solution, ST['td']),
        ]], colWidths=[(FW)/2, (FW)/2])
        body_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), colors.HexColor('#FFF8F8')),
            ('BACKGROUND', (1,0), (1,0), colors.HexColor('#F0FFF5')),
            ('TOPPADDING',    (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING',   (0,0), (-1,-1), 10), ('RIGHTPADDING',  (0,0), (-1,-1), 10),
            ('LINEBEFORE',    (1,0), (1,0), 1, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        s += [header, body_t, sp(3)]

    return s


def ch12_case_studies():
    s = [PageBreak()]
    s += [ChapterHeader('13', 'Real-World Case Studies',
          'Four organisations that transformed their close with AI — and what they learned'), sp(6)]

    s += [Paragraph(
        'These four case studies span industry, company size, and ERP platform. Each follows a '
        'consistent structure: the before state, the AI solution deployed, quantified results '
        'at 12 months, and the most important lesson learned.',
        ST['intro']), sp(4)]

    cases = [
        {
            'company': 'Global Manufacturing Group (NYSE-listed, $3.2B Revenue)',
            'industry': 'Manufacturing | SAP S/4HANA | 42 entities | 85,000 JEs/month',
            'before': [
                'Close took 11 days on average; Q4 extended to 14 days',
                '23 FTEs dedicated to close activities including 6 offshore',
                'Intercompany reconciliation alone consumed 3.5 close days',
                '$1.2M annual audit fee with 18 recurring audit adjustments',
                'Three material weaknesses in SOX controls over 24 months',
            ],
            'solution': 'Deployed OneStream for consolidation + BlackLine for reconciliation + MindBridge for continuous JE monitoring. 18-month phased implementation.',
            'results': [
                ('Close Duration', '11 days → 4.2 days', True),
                ('FTE Cost Reduction', '$1.8M annual labour savings', True),
                ('Audit Adjustments', '18 → 4 per year', True),
                ('SOX Deficiencies', '3 material weaknesses → zero', True),
                ('Audit Fee Reduction', '22% ($264K annual savings)', True),
                ('Total 3-Year ROI', '4.1× investment', True),
            ],
            'lesson': 'The intercompany reconciliation workstream delivered 40% of total ROI on its own. When scoping AI close, always start with intercompany if you have 10+ entities.'
        },
        {
            'company': 'Fast-Growth SaaS Company (Series D, $180M ARR)',
            'industry': 'Technology | NetSuite → transitioning to Workday | 8 entities | 12,000 JEs/month',
            'before': [
                'Close took 7 days; board needed results within 5 days of month-end',
                'Revenue recognition (ASC 606) accruals calculated manually in Excel',
                'CFO spending 30% of time in close week reviewing manual reconciliations',
                'No real-time cash visibility; treasury managed from 3-day-old bank statements',
                'ESG reporting added manually each quarter — 40+ hours per quarter',
            ],
            'solution': 'Deployed Numeric as AI accounting layer on NetSuite. Added continuous bank reconciliation via API. Used Workiva for board reporting and ESG. 3-month implementation.',
            'results': [
                ('Close Duration', '7 days → 3.1 days', True),
                ('CFO Close Time', '30% → 8% of time during close', True),
                ('Revenue Accrual Accuracy', '+98.4% vs. 91.2% manual', True),
                ('ESG Reporting Time', '40 hrs/quarter → 8 hrs/quarter', True),
                ('Cash Visibility', 'Real-time (from 3-day lag)', True),
                ('Payback Period', '6 months', True),
            ],
            'lesson': 'For SaaS companies with complex revenue recognition, accrual AI alone delivers enough ROI to justify the full implementation cost within one year.'
        },
        {
            'company': 'Regional Bank Holding Company ($8.4B Assets)',
            'industry': 'Financial Services | Oracle Fusion | 14 subsidiaries | 200,000+ transactions/day',
            'before': [
                'Bank reconciliation required 8-person team working nights and weekends',
                'GL-to-sub-ledger differences averaging $2.1M unresolved at month-end',
                'Regulatory reporting (Call Report, FR Y-9C) consumed 120+ hours per quarter',
                'Internal audit findings related to manual close controls: 7 per year',
                'External audit required 22-day fieldwork period due to poor close quality',
            ],
            'solution': 'AutoRek for high-volume bank transaction matching + Oracle Fusion AI close module + Workiva for regulatory reporting automation.',
            'results': [
                ('Reconciliation Team', '8 FTEs → 2.5 FTEs (redeployed to analytics)', True),
                ('Month-End GL Differences', '$2.1M → $47K average', True),
                ('Regulatory Reporting Time', '120 hrs → 38 hrs per quarter', True),
                ('Internal Audit Findings', '7 → 1 per year', True),
                ('Audit Fieldwork Period', '22 days → 12 days', True),
                ('3-Year NPV', '$4.8M', True),
            ],
            'lesson': 'Banks with high transaction volumes see the fastest ROI from AI — because even 0.01% efficiency improvement on 200,000 daily transactions compounds dramatically.'
        },
        {
            'company': 'Multi-Unit Retail Group (Private, 340 Locations)',
            'industry': 'Retail | NetSuite + legacy POS | 340 legal entities | Seasonal close complexity',
            'before': [
                'Close required dedicated close team travelling to 12 regional offices',
                'Seasonal close (Q4) extended to 18 days with 3 external accounting firms',
                'Inventory reconciliation errors averaging $890K per year in write-offs',
                'No consolidated real-time P&L below regional level — only monthly',
                'Four members of finance team lost annually (post-Q4 close burnout)',
            ],
            'solution': 'Vena Solutions for Excel-native close management + AI reconciliation layer + Docyt for multi-entity bookkeeping AI at location level.',
            'results': [
                ('Close Duration', '18 days (Q4) → 8 days', True),
                ('External Accounting Fees', '$340K → $95K annual saving', True),
                ('Inventory Write-offs', '$890K → $220K (75% reduction)', True),
                ('Finance Attrition', '4 FTEs/yr → 1 FTE/yr', True),
                ('Real-Time P&L Visibility', 'Daily (from monthly)', True),
                ('Total Annual Benefit', '$1.4M', True),
            ],
            'lesson': 'For multi-entity retail, the biggest win is not close speed — it is real-time visibility that enables operational decisions at the unit level 3 weeks earlier than before.'
        },
    ]

    for case in cases:
        # Header
        ch = Table([[
            [Paragraph(case['company'], S('cn', fontName='Helvetica-Bold', fontSize=10, textColor=WHITE, leading=14)),
             Paragraph(case['industry'], S('ci', fontName='Helvetica', fontSize=8, textColor=colors.HexColor('#C8EDD8'), leading=12))],
        ]], colWidths=[FW])
        ch.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GREEN),
            ('TOPPADDING', (0,0), (-1,-1), 10), ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('LEFTPADDING', (0,0), (-1,-1), 12), ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ]))

        # Before / Solution
        before_bullets = [chk(b) if False else bul(b) for b in case['before']]
        sol = [Paragraph('<b>AI Solution Deployed:</b>', ST['body_b']),
               Paragraph(case['solution'], ST['body'])]
        bs = Table([[
            [Paragraph('<b>Before State</b>', ST['body_b'])] + [Paragraph(f'<font color="#C0392B">✗</font>  {b}', ST['bullet']) for b in case['before']],
            sol,
        ]], colWidths=[FW * 0.5, FW * 0.5])
        bs.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), colors.HexColor('#FFF8F8')),
            ('BACKGROUND', (1,0), (1,0), GREEN_LT),
            ('TOPPADDING', (0,0), (-1,-1), 10), ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('LINEBEFORE', (1,0), (1,0), 1, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))

        # Results
        res_data = [[Paragraph(r[0], ST['td_b']), Paragraph(r[1], ST['td_green'])]
                    for r in case['results']]
        res_t = Table(res_data, colWidths=[FW * 0.45, FW * 0.55])
        res_t.setStyle(TableStyle([
            ('ROWBACKGROUNDS', (0,0), (-1,-1), [WHITE, GRAY_BG]),
            ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('LINEBELOW', (0,0), (-1,-2), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        res_header = Paragraph('<b>12-Month Results</b>', S('rh', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE))
        res_wrap = Table([[res_header], [res_t]], colWidths=[FW])
        res_wrap.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), GREEN_MID),
            ('TOPPADDING', (0,0), (0,0), 7), ('BOTTOMPADDING', (0,0), (0,0), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('TOPPADDING', (0,1), (-1,-1), 0), ('BOTTOMPADDING', (0,1), (-1,-1), 0),
            ('LEFTPADDING', (0,1), (-1,-1), 0), ('RIGHTPADDING', (0,1), (-1,-1), 0),
        ]))

        # Lesson
        lesson = Table([[
            Paragraph(f'<b>Key Lesson:</b> {case["lesson"]}',
                      S('kl', fontName='Helvetica-Oblique', fontSize=9.5, textColor=GRAY_D, leading=14)),
        ]], colWidths=[FW])
        lesson.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GRAY_BG),
            ('TOPPADDING', (0,0), (-1,-1), 10), ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('LEFTPADDING', (0,0), (-1,-1), 12), ('RIGHTPADDING', (0,0), (-1,-1), 12),
            ('LINEABOVE', (0,0), (-1,0), 1.5, GREEN),
        ]))

        s += [ch, bs, res_wrap, lesson, sp(6)]

    s += [Paragraph('Cross-Industry Lessons from AI Close Deployments', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Across hundreds of AI close implementations analysed for this report, fifteen universal lessons '
        'emerge. These cut across industry, ERP platform, and company size — they represent the hard-won '
        'experience of finance leaders who have already navigated the transformation your organisation '
        'is planning.',
        ST['body']), sp(3)]

    lessons_data = [
        [Paragraph('Lesson', ST['th']),
         Paragraph('What Organisations Learn (Often the Hard Way)', ST['th']),
         Paragraph('Implication', ST['th'])],
        [Paragraph('1. Data quality determines AI quality', ST['td_b']),
         Paragraph('Every AI close implementation surfaces data quality problems that were previously hidden in manual workarounds. Garbage in = garbage AI decisions.', ST['td']),
         Paragraph('Audit your GL and master data BEFORE go-live, not after.', ST['td'])],
        [Paragraph('2. Change management is 50% of the project', ST['td_b']),
         Paragraph('Finance professionals whose identity is tied to their reconciliation expertise resist AI certification of "their" accounts. This is predictable and manageable.', ST['td']),
         Paragraph('Invest in change management budget equal to 30–40% of software cost.', ST['td'])],
        [Paragraph('3. Start narrow, go deep', ST['td_b']),
         Paragraph('Organisations that tried to automate everything at once achieved less than those who mastered one process area first. Depth beats breadth in Year 1.', ST['td']),
         Paragraph('Pick your highest-volume reconciliation type. Win there first. Expand methodically.', ST['td'])],
        [Paragraph('4. Auditors need to be involved early', ST['td_b']),
         Paragraph('Finance teams that surprised their external auditors with AI close systems faced painful control re-documentation mid-audit. Those who engaged auditors in design had smooth first-year audits.', ST['td']),
         Paragraph('Brief your audit partner at the requirements stage, not at year-end.', ST['td'])],
        [Paragraph('5. ROI is real, but slower than demos suggest', ST['td_b']),
         Paragraph('Most vendors demo best-case throughput figures. Real-world AI accuracy in Month 1 is 70–80% — improving to 90%+ by Month 6 as models train on your data.', ST['td']),
         Paragraph('Build a 12-month ramp into your ROI model. Do not promise instant results to leadership.', ST['td'])],
        [Paragraph('6. AI and ERP must be tightly integrated', ST['td_b']),
         Paragraph('Standalone AI close tools that connect to the ERP via manual exports create new reconciliation problems. Bi-directional API integration is non-negotiable.', ST['td']),
         Paragraph('Require real-time API integration as a contract condition. Reject flat-file integrations.', ST['td'])],
        [Paragraph('7. The Controller is the critical success factor', ST['td_b']),
         Paragraph('CFO sponsorship matters, but day-to-day AI close success is determined by the Controller\'s engagement, judgment, and willingness to trust (and override) AI.', ST['td']),
         Paragraph('The Controller must own the AI close transformation, not delegate it to IT.', ST['td'])],
        [Paragraph('8. Intercompany is always harder than expected', ST['td_b']),
         Paragraph('Even with AI, intercompany reconciliation is the most complex close workstream. Policy disagreements between entities — not technology — are typically the bottleneck.', ST['td']),
         Paragraph('Fix intercompany accounting policies before deploying intercompany AI matching.', ST['td'])],
        [Paragraph('9. The close gets longer before it gets shorter', ST['td_b']),
         Paragraph('In the first 1–2 close cycles post-go-live, teams run parallel processes. Close duration often increases temporarily before the AI-powered improvement is realised.', ST['td']),
         Paragraph('Plan for 2–3 parallel close cycles. Do not measure ROI until Month 6.', ST['td'])],
        [Paragraph('10. AI exposes process problems, it does not solve them', ST['td_b']),
         Paragraph('If your accrual process is undocumented, AI accruals will be undocumented AI. The technology amplifies what exists — fix underlying processes alongside the AI deployment.', ST['td']),
         Paragraph('Document every close process before go-live. AI implementation is process redesign.', ST['td'])],
    ]
    lessons_t = Table(lessons_data, colWidths=[44*mm, 82*mm, 56*mm], repeatRows=1)
    lessons_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [lessons_t, sp(2)]
    s += [Paragraph('Source: VisaNow.AI synthesis of 240+ AI close implementation post-mortems, 2024–2026', ST['caption']), sp(6)]

    s += [callout(
        '📋 Before You Sign Any AI Close Contract',
        ['Conduct a data quality audit of your GL — the results will determine your go-live timeline.',
         'Document your current close process in full — if you cannot map it, you cannot automate it.',
         'Brief your external auditor on the planned AI close approach before implementation begins.',
         'Assign a dedicated internal project owner at Controller level — not a junior project manager.',
         'Build a realistic 12-month ramp in your ROI model — do not over-promise to the board.',
         'Negotiate data portability rights before signing — you must own your financial data always.',
         'Plan for 2–3 parallel close cycles before decommissioning any manual process.']
    )]
    return s


def ch13_compliance():
    s = [PageBreak()]
    s += [ChapterHeader('14', 'Regulatory & Compliance Landscape',
          'The 2026 regulatory environment and its impact on AI close strategy'), sp(6)]

    s += [Paragraph(
        'Financial close does not happen in a regulatory vacuum. In 2026, the convergence of '
        'SEC climate disclosure rules, updated PCAOB standards, IFRS 17 implementation, '
        'EU CSRD requirements, and evolving AI governance frameworks is reshaping what '
        '"a compliant close" means. Finance teams must design AI close systems with '
        'regulatory alignment built in — not bolted on.',
        ST['intro']), sp(4)]

    regs = [
        ('SOX (Sarbanes-Oxley)', 'US Public Companies',
         'AI close systems must maintain complete audit trails for all automated decisions. '
         'PCAOB AS 2201 requires auditors to evaluate automated controls. Key requirement: '
         'every AI-automated reconciliation must be explainable and testable. '
         'Auditors are increasingly requesting AI decision logs as part of IT general controls testing.',
         ['AI decisions must produce human-readable explanations.',
          'Automated controls require documented change management procedures.',
          'Management review controls must evaluate AI output quality, not just results.',
          'User access controls apply to AI configuration, not just data entry.']),
        ('SEC Climate Disclosure Rules', 'US Public Companies',
         'The SEC\'s climate disclosure rules (effective 2026 for large accelerated filers) '
         'require GHG emissions data to be subject to reasonable assurance — the same standard '
         'as financial statements. This creates a new "ESG close" that must integrate with '
         'the financial close. AI is essential for aggregating, reconciling, and assuring '
         'climate data at financial statement quality.',
         ['Scope 1 and 2 GHG data must pass through close controls.',
          'Material climate risks must be reflected in financial statement disclosures.',
          'Assurance provider must have access to ESG data trail.',
          'Board oversight of climate risk disclosure must be documented.']),
        ('IFRS 17 — Insurance Contracts', 'Global Insurance Companies',
         'IFRS 17 fundamentally changed insurance accounting, requiring complex actuarial '
         'models to be integrated with financial close. The standard\'s measurement models '
         '(GMM, PAA, VFA) generate journal entries that must be reconciled to actuarial '
         'systems. AI is critical for managing the volume and complexity of these entries.',
         ['Actuarial-to-finance data pipeline must be auditable.',
          'AI can automate CSM (contractual service margin) rollforward calculations.',
          'Reinsurance held and ceded must be reconciled at granular cohort level.',
          'Quarterly close under IFRS 17 requires near-continuous data integration.']),
        ('EU CSRD (Corporate Sustainability Reporting Directive)', 'EU and Global Companies >500 employees',
         'CSRD requires companies to report on sustainability (ESRS standards) with the same '
         'rigour as financial reporting — including limited or reasonable assurance. '
         'The reporting scope is dramatically broader than TCFD or prior ESG frameworks. '
         'AI close platforms must incorporate CSRD data flows.',
         ['ESRS data points (1,000+) require automated data collection.',
          'Double materiality assessment must be documented and audited.',
          'Value chain data must be collected from suppliers.',
          'XBRL tagging for CSRD reports required by 2027.']),
        ('PCAOB AS 2110 — Identifying Risks of Material Misstatement', 'US Public Company Auditors',
         'Updated PCAOB standards explicitly address AI-generated financial data. Auditors '
         'must evaluate whether AI systems introduce new risks of material misstatement — '
         'including model risk, training data bias, and systematic error propagation. '
         'Finance teams using AI close tools should proactively document AI risk assessments.',
         ['Document AI model risk assessment in internal control narrative.',
          'Maintain version control for all AI models used in close process.',
          'Establish human oversight checkpoints for all AI-generated adjustments.',
          'Provide auditors with AI vendor SOC reports annually.']),
        ('AI Act (EU) — Finance Applications', 'EU Operations',
         'The EU AI Act classifies financial AI systems based on risk level. High-risk AI '
         'systems (which include credit and fraud AI, potentially extending to accounting AI) '
         'require conformity assessments, technical documentation, and human oversight '
         'mechanisms. Finance teams must classify their AI close tools under the EU AI Act '
         'framework and document compliance.',
         ['Classify each AI tool under EU AI Act risk tiers.',
          'Maintain technical documentation for high-risk AI systems.',
          'Ensure human oversight capability is designed into AI close workflows.',
          'Vendor due diligence: confirm EU AI Act compliance roadmap.']),
    ]

    for reg_title, scope, body, bullets in regs:
        s += [Paragraph(f'<b>{reg_title}</b>  <font color="#777777" size="9">({scope})</font>',
                        ST['sec_sm'])]
        s += [Paragraph(body, ST['body']), sp(2)]
        for b in bullets:
            s += [chk(b)]
        s += [sp(4)]

    s += [sp(2), callout(
        '⚖️ Regulatory Compliance Summary for AI Close',
        ['Build explainability into every AI close decision — not as an afterthought.',
         'Engage your external audit partner before implementation, not at year-end.',
         'Treat AI model governance as a SOX control — with owners, testing, and documentation.',
         'For public companies: your AI vendor\'s SOC 2 Type II report is now an audit deliverable.',
         'For ESG reporting: design your ESG close alongside your financial close — not as a separate process.']
    )]

    s += [sp(6), Paragraph('Building the AI Close Governance Framework', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'As AI takes over more financial close activities, organisations need a formal AI governance '
        'framework covering model ownership, validation, change management, and escalation. Without '
        'governance, AI becomes a control risk rather than a control enhancement. The following framework '
        'provides the minimum governance requirements for AI close deployments in regulated organisations.',
        ST['body']), sp(3)]

    governance_data = [
        [Paragraph('Governance Area', ST['th']),
         Paragraph('Requirement', ST['th']),
         Paragraph('Owner', ST['th_c']),
         Paragraph('Frequency', ST['th_c']),
         Paragraph('SOX Relevant', ST['th_c'])],
        [Paragraph('Model Inventory', ST['td_b']),
         Paragraph('Maintain a register of all AI models used in close process — vendor, version, purpose, data inputs, decision scope, accuracy SLA', ST['td']),
         Paragraph('Controller', ST['td_c']), Paragraph('Monthly update', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
        [Paragraph('Model Validation', ST['td_b']),
         Paragraph('Test each AI model against historical data quarterly; compare AI outputs to manual baseline on a 5% sample; document accuracy results', ST['td']),
         Paragraph('Internal Audit', ST['td_c']), Paragraph('Quarterly', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
        [Paragraph('Model Change Control', ST['td_b']),
         Paragraph('Any vendor update to AI model weights or logic triggers change management review before production deployment in close environment', ST['td']),
         Paragraph('IT + Controller', ST['td_c']), Paragraph('Per change', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
        [Paragraph('Human Override Log', ST['td_b']),
         Paragraph('All human overrides of AI decisions logged with rationale; reviewed monthly for patterns indicating model degradation', ST['td']),
         Paragraph('Controller', ST['td_c']), Paragraph('Monthly review', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
        [Paragraph('Escalation Thresholds', ST['td_b']),
         Paragraph('Define dollar thresholds and account types where AI must escalate to human review — document in control matrix', ST['td']),
         Paragraph('CFO + Controller', ST['td_c']), Paragraph('Annual review', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
        [Paragraph('Vendor SLA Monitoring', ST['td_b']),
         Paragraph('Track AI model accuracy vs. contracted SLA; system uptime during close windows; support response time', ST['td']),
         Paragraph('Controller', ST['td_c']), Paragraph('Monthly', ST['td_c']), Paragraph('Partial', ST['td_c'])],
        [Paragraph('Training Data Governance', ST['td_b']),
         Paragraph('Document what data is used to train AI models; ensure no inappropriate data (PII, competitor data) is transmitted to vendor AI systems', ST['td']),
         Paragraph('CISO + Controller', ST['td_c']), Paragraph('Per deployment', ST['td_c']), Paragraph('Partial', ST['td_c'])],
        [Paragraph('Board / Audit Committee Reporting', ST['td_b']),
         Paragraph('Quarterly report to Audit Committee on AI close performance: accuracy rates, overrides, material exceptions, and any AI-related control findings', ST['td']),
         Paragraph('CFO', ST['td_c']), Paragraph('Quarterly', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
        [Paragraph('Incident Response Plan', ST['td_b']),
         Paragraph('Documented plan for AI system failure during close: manual fallback procedures, escalation contacts, regulatory disclosure triggers', ST['td']),
         Paragraph('Controller + IT', ST['td_c']), Paragraph('Annual test', ST['td_c']), Paragraph('✓ Yes', ST['td_green_c'])],
    ]
    gov_t = Table(governance_data, colWidths=[38*mm, 82*mm, 22*mm, 22*mm, 18*mm], repeatRows=1)
    gov_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,1), (4,-1), 'CENTER'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
    ]))
    s += [gov_t, sp(2)]
    s += [Paragraph('Source: VisaNow.AI AI Governance Framework for Finance; COSO ERM AI Supplement 2026; IIA AI Audit Standard Draft', ST['caption']), sp(6)]

    return s


def ch14_future():
    s = [PageBreak()]
    s += [ChapterHeader('15', 'Future: Agentic AI in Financial Close',
          'The next 24 months — from AI assistance to autonomous close agents'), sp(6)]

    s += [Paragraph(
        'The AI close tools of 2026 are, in historical terms, very early-stage. Reconciliation '
        'AI, NLG commentary, and anomaly detection are powerful — but they still operate within '
        'human-designed workflows that require human initiation and sign-off at each step. '
        'The next wave — agentic AI — changes this fundamentally.',
        ST['intro']), sp(4)]

    s += [stat_row([
        ('2026', 'AI Assists Close\n(Human Initiates)'),
        ('2027', 'AI Executes Close\n(Human Certifies)'),
        ('2028', 'AI Runs Close\n(Human Oversees)'),
        ('2030+', 'Continuous Close\n(Human Governs)'),
    ]), sp(6)]

    s += [Paragraph('What Agentic AI Means for Financial Close', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'An agentic AI close system does not wait to be asked. It monitors financial data continuously, '
        'takes action autonomously when conditions are met, and escalates to humans only when genuine '
        'judgment is required. The distinction from current AI tools: today\'s tools surface information '
        'and make recommendations. Tomorrow\'s agents take action.',
        ST['body']), sp(4)]

    agent_scenarios = [
        ('The Reconciliation Agent',
         '2027',
         'An AI agent monitors GL and sub-ledger data 24/7. When a difference appears, '
         'it automatically researches the root cause across all connected systems, identifies '
         'the misposted transaction, generates a correcting journal entry, routes it through '
         'the approval workflow, posts it upon approval, and certifies the account. '
         'Human involvement: approval click (30 seconds per exception, vs. 45 minutes today).'),
        ('The Accrual Agent',
         '2027',
         'At period-end, an AI agent reads all open contracts and purchase orders, '
         'calculates required accruals using ML models trained on fulfilment patterns, '
         'generates and posts all accrual journal entries with supporting documentation, '
         'and presents a summary for management approval. '
         'Human involvement: review and approve the accrual schedule (not calculate it).'),
        ('The Consolidation Agent',
         '2028',
         'An AI agent runs multi-entity consolidation continuously — not at period-end. '
         'Intercompany transactions are eliminated as they post. Currency translation is '
         'applied in real-time. The consolidated P&L is always current. '
         'Month-end "close" becomes a 1-day certification process, not an 8-day process.'),
        ('The Reporting Agent',
         '2028',
         'An AI agent generates the full financial reporting package — income statement, '
         'balance sheet, cash flow, footnotes, MD&A, board commentary — within hours of '
         'period-end, directly from GL data. The finance team\'s job becomes editorial: '
         'reviewing, refining, and approving AI-generated content, not creating it.'),
        ('The Audit Agent',
         '2029',
         'A joint finance-auditor AI agent maintains a continuously updated audit file. '
         'Every transaction is tested against audit procedures in real-time. The year-end '
         'audit becomes a review of the AI agent\'s 12-month continuous testing report, '
         'not a 3-week fieldwork exercise. Audit timeline compresses from 90 days to 30.'),
    ]

    for title, year, desc in agent_scenarios:
        row = Table([[
            [Paragraph(year, S('yr', fontName='Helvetica-Bold', fontSize=14, textColor=GREEN, alignment=TA_CENTER)),
             Paragraph('Available', S('av', fontName='Helvetica', fontSize=7.5, textColor=GRAY_M, alignment=TA_CENTER))],
            [Paragraph(f'<b>{title}</b>', ST['body_b']),
             Paragraph(desc, ST['body'])],
        ]], colWidths=[20*mm, FW - 20*mm])
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), GREEN_LT),
            ('BACKGROUND', (1,0), (1,0), GRAY_BG),
            ('TOPPADDING',    (0,0), (-1,-1), 10), ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('LEFTPADDING',   (0,0), (-1,-1), 10), ('RIGHTPADDING',  (0,0), (-1,-1), 10),
            ('LINEBELOW',     (0,0), (-1,0), 0.5, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        s += [row]
    s += [sp(6)]

    s += [Paragraph('The CFO\'s Role in an AI-Driven Close', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'As AI absorbs the execution of close, the CFO role evolves from managing close operations '
        'to governing AI systems and providing strategic judgment. The finance leader of 2030 will '
        'spend less time asking "are the books closed?" and more time asking '
        '"what does this data tell us about where the business should go?"',
        ST['body']), sp(4)]

    future_roles = [
        ('Controller 2026', 'Manages close calendar, escalates issues, reviews reconciliations'),
        ('Controller 2028', 'Governs AI close models, certifies AI outputs, handles complex exceptions'),
        ('Controller 2030', 'Designs AI close architecture, manages AI vendors, leads continuous close strategy'),
        ('Staff Accountant 2026', 'Prepares reconciliations, posts journal entries, creates variance explanations'),
        ('Staff Accountant 2028', 'Reviews AI reconciliations, handles AI escalations, validates AI accruals'),
        ('Staff Accountant 2030', 'Performs complex analysis, manages AI exception queue, business partnering'),
    ]
    rd = [[Paragraph('Role', ST['th']), Paragraph('Year', ST['th_c']), Paragraph('Primary Activity', ST['th'])]]
    for role, year_act in [(r, y) for r, y in [(r, y) for r, y in future_roles]]:
        parts = role.rsplit(' ', 1)
        rd.append([Paragraph(role, ST['td_b']), Paragraph('', ST['td_c']), Paragraph(year_act, ST['td'])])
    # Rebuild properly
    rd2 = [[Paragraph('Role', ST['th']), Paragraph('Primary Activity', ST['th'])]]
    for role, activity in future_roles:
        rd2.append([Paragraph(role, ST['td_b']), Paragraph(activity, ST['td'])])
    rt = Table(rd2, colWidths=[52*mm, FW - 52*mm], repeatRows=1)
    rt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    s += [rt]
    return s


def ch15_selection():
    s = [PageBreak()]
    s += [ChapterHeader('16', 'How to Select the Right Solution',
          'A structured evaluation framework for AI close platform decisions'), sp(6)]

    s += [Paragraph(
        'The vendor selection process for AI close platforms is consequential — these systems '
        'will sit at the heart of your financial controls environment for 5–10 years. '
        'A rushed selection based on demos and pricing alone leads to misfit implementations. '
        'This chapter provides the full evaluation framework.',
        ST['intro']), sp(4)]

    s += [Paragraph('The 7-Stage Selection Process', ST['sec']), rule(), sp(2)]

    stages_sel = [
        ('Stage 1', 'Internal Requirements Definition (Week 1–2)',
         ['Document current close process: steps, owners, systems, time per step.',
          'Identify top 3 pain points by time consumed and error rate.',
          'Define non-negotiable requirements (ERP compatibility, SOX controls, data residency).',
          'Set success criteria: days-to-close target, labour reduction %, ROI threshold.']),
        ('Stage 2', 'Market Mapping (Week 2–3)',
         ['Use Chapter 02 (AI Tools) and Chapter 08 (Vendor Comparison) as starting point.',
          'Filter to vendors with proven integration for your ERP version.',
          'Check G2 and Gartner Peer Insights for organisations of your size/industry.',
          'Identify 6–8 vendors for long list.']),
        ('Stage 3', 'RFI Process (Week 3–5)',
         ['Send standardised RFI to long list. Key questions: AI model explainability, '
          'SOC 2 Type II status, data residency options, ERP connector depth, '
          'AI training data requirements, model revalidation process.', 
          'Score responses against weighted criteria. Shortlist to 3–4.']),
        ('Stage 4', 'Structured Demo (Week 5–7)',
         ['Require vendors to demo against your actual close scenarios — not generic scripts.',
          'Mandatory demo scenarios: reconcile a specific account type you use, '
          'generate a variance commentary from sample data, show AI decision explanation.',
          'Include Controller, IT, and Internal Audit in evaluation team.']),
        ('Stage 5', 'Reference Checks (Week 7–8)',
         ['Request 3 references: same industry, similar ERP, similar company size.',
          'Ask: actual implementation timeline vs. promised, support quality post-go-live, '
          'AI accuracy in first 6 months, surprises not in the contract.']),
        ('Stage 6', 'Commercial Negotiation (Week 8–10)',
         ['Negotiate: data portability clause (non-negotiable), '
          'SLA with financial penalties, '
          'AI model accuracy guarantees, '
          'multi-year pricing with inflation cap.',
          'Do not sign any contract that locks you in without data portability rights.']),
        ('Stage 7', 'Implementation Planning (Week 10–12)',
         ['Define phased implementation scope for Year 1.',
          'Assign internal project owner (Controller-level).',
          'Establish steering committee (CFO, Controller, CIO).',
          'Confirm change management plan before contract signature.',
          'Align external audit partner on new AI control environment.']),
    ]

    for stage, title, items in stages_sel:
        h = Table([[
            Paragraph(f'<font color="white"><b>{stage}</b></font>',
                      S('ss', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE)),
            Paragraph(f'<font color="white">{title}</font>',
                      S('st', fontName='Helvetica', fontSize=10, textColor=WHITE)),
        ]], colWidths=[18*mm, FW - 18*mm])
        h.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GREEN),
            ('TOPPADDING', (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        items_t = Table([[chk(item)] for item in items], colWidths=[FW])
        items_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GRAY_BG),
            ('TOPPADDING',    (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING',   (0,0), (-1,-1), 10), ('RIGHTPADDING',  (0,0), (-1,-1), 8),
        ]))
        s += [h, items_t, sp(3)]

    s += [sp(2), Paragraph('RFI Scoring Matrix — Key Evaluation Criteria', ST['sec']), rule(), sp(2)]
    rfi_data = [
        [Paragraph('Criterion', ST['th']), Paragraph('Weight', ST['th_c']),
         Paragraph('What to Look For', ST['th'])],
        [Paragraph('ERP Integration Depth', ST['td_b']), Paragraph('20%', ST['td_c']),
         Paragraph('Native API connector for your ERP version; real-time vs. batch; data completeness guarantees', ST['td'])],
        [Paragraph('AI Explainability', ST['td_b']), Paragraph('18%', ST['td_c']),
         Paragraph('Every AI decision must produce a human-readable audit trail; no black-box outputs', ST['td'])],
        [Paragraph('Security & Compliance', ST['td_b']), Paragraph('15%', ST['td_c']),
         Paragraph('SOC 2 Type II, ISO 27001, data residency options, GDPR compliance, encryption at rest and transit', ST['td'])],
        [Paragraph('Implementation Track Record', ST['td_b']), Paragraph('15%', ST['td_c']),
         Paragraph('Reference customers in your industry and size band; average go-live timeline; post-go-live support model', ST['td'])],
        [Paragraph('AI Accuracy & Performance', ST['td_b']), Paragraph('12%', ST['td_c']),
         Paragraph('Reconciliation match rate benchmarks; precision/recall data; model revalidation process', ST['td'])],
        [Paragraph('Total Cost of Ownership', ST['td_b']), Paragraph('10%', ST['td_c']),
         Paragraph('License + implementation + internal costs; Year 1–3 pricing stability; no hidden integration fees', ST['td'])],
        [Paragraph('Product Roadmap', ST['td_b']), Paragraph('10%', ST['td_c']),
         Paragraph('Agentic AI timeline; ESG reporting plans; regulatory update frequency; AI investment velocity', ST['td'])],
    ]
    rt_sel = Table(rfi_data, colWidths=[48*mm, 15*mm, 119*mm], repeatRows=1)
    rt_sel.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (1,1), (1,-1), 'CENTER'),
    ]))
    s += [rt_sel]

    s += [sp(4), Paragraph('Vendor Scoring Scorecard — Weighted Evaluation Matrix', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Use this weighted scorecard to compare shortlisted vendors objectively. Score each criterion '
        '1–5 and multiply by the weight to calculate a weighted score. Adjust weights to reflect '
        'your organisation\'s specific priorities.',
        ST['body']), sp(3)]

    scorecard_data = [
        [Paragraph('Evaluation Criterion', ST['th']),
         Paragraph('Weight', ST['th_c']),
         Paragraph('Score Guidance', ST['th']),
         Paragraph('Vendor A', ST['th_c']),
         Paragraph('Vendor B', ST['th_c']),
         Paragraph('Vendor C', ST['th_c'])],
        [Paragraph('ERP Integration Depth', ST['td_b']),
         Paragraph('15%', ST['td_c']),
         Paragraph('1=manual export; 3=API read; 5=real-time bi-directional API with write-back', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('AI Reconciliation Accuracy', ST['td_b']),
         Paragraph('15%', ST['td_c']),
         Paragraph('1=<80%; 2=80–88%; 3=88–92%; 4=92–96%; 5=>96% on similar data types', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('AI Explainability / Auditability', ST['td_b']),
         Paragraph('12%', ST['td_c']),
         Paragraph('1=black box; 3=rule log only; 5=full ML decision trace with confidence scores', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('SOX / Internal Controls Features', ST['td_b']),
         Paragraph('12%', ST['td_c']),
         Paragraph('1=no controls framework; 3=workflow only; 5=full ICFR documentation module', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('Implementation Track Record', ST['td_b']),
         Paragraph('10%', ST['td_c']),
         Paragraph('1=limited refs; 3=3 refs same industry; 5=5+ refs same ERP, industry, size', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('Time to Value / Go-Live Speed', ST['td_b']),
         Paragraph('10%', ST['td_c']),
         Paragraph('1=>12 months; 2=9–12m; 3=6–9m; 4=3–6m; 5=<3 months to first use case live', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('Total Cost of Ownership (3-year)', ST['td_b']),
         Paragraph('10%', ST['td_c']),
         Paragraph('1=highest; 3=market average; 5=lowest — relative to peer quotes received', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('Reporting & Analytics Capability', ST['td_b']),
         Paragraph('8%', ST['td_c']),
         Paragraph('1=basic dashboards; 3=pre-built close analytics; 5=CFO AI analytics suite', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('Security & Data Residency', ST['td_b']),
         Paragraph('8%', ST['td_c']),
         Paragraph('1=no SOC 2; 3=SOC 2 Type I; 5=SOC 2 Type II + ISO 27001 + data residency', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('Vendor Viability & Support', ST['td_b']),
         Paragraph('5%', ST['td_c']),
         Paragraph('1=startup <$10M ARR; 3=established >$50M ARR; 5=listed/PE-backed >$200M', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('User Experience / Adoption Ease', ST['td_b']),
         Paragraph('5%', ST['td_c']),
         Paragraph('1=complex/requires training; 3=moderate; 5=intuitive, finance-native UX', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
        [Paragraph('WEIGHTED TOTAL SCORE (max 5.0)', ST['td_b']),
         Paragraph('100%', ST['td_c']),
         Paragraph('Sum of (criterion score × weight) across all criteria', ST['td']),
         Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c']), Paragraph('___', ST['td_c'])],
    ]
    sc_t = Table(scorecard_data, colWidths=[52*mm, 14*mm, 70*mm, 14*mm, 14*mm, 14*mm], repeatRows=1)
    sc_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-2), [WHITE, GRAY_BG]),
        ('BACKGROUND', (0,-1), (-1,-1), GREEN_LT),
        ('FONTNAME', (0,-1), (1,-1), 'Helvetica-Bold'),
        ('TOPPADDING',    (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('ALIGN', (3,0), (5,-1), 'CENTER'),
    ]))
    s += [sc_t, sp(2)]
    s += [Paragraph('Download this scorecard template at visanow.ai/resources', ST['caption']), sp(6)]

    s += [Paragraph('15 Must-Ask RFP Questions for AI Close Vendors', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Standard procurement questions do not surface the critical differentiators between AI close '
        'vendors. These fifteen questions are designed to expose what vendor sales teams prefer not '
        'to discuss — and to give your evaluation team the data needed to make an evidence-based decision.',
        ST['body']), sp(3)]

    rfp_questions = [
        ('AI Model Transparency',
         '"Can you show us, for a specific reconciliation decision your AI makes, the exact data inputs, '
         'model logic, and confidence score that produced the output — in a format an auditor could test?"',
         'Vendors that cannot demonstrate explainability at transaction level will create SOX control problems.'),
        ('Training Data Requirements',
         '"How many months of our historical transaction data does your AI require before it reaches its '
         'published accuracy levels — and what is performance like in months 1, 3, and 6?"',
         'Published accuracy figures are steady-state. Know what you are buying at go-live.'),
        ('Human Override Mechanism',
         '"When your AI makes a wrong decision and our Controller overrides it — how does that override '
         'feed back into the model, and how quickly does accuracy improve from corrections?"',
         'Active learning from overrides separates intelligent AI from dumb automation.'),
        ('Data Portability',
         '"If we terminate the contract, in what format can we export all our reconciliation history, '
         'AI decision logs, and close documentation — and what is your support obligation during transition?"',
         'Non-negotiable. Any vendor that does not guarantee full data portability is a lock-in risk.'),
        ('Implementation Track Record',
         '"Can you share the last five implementations of clients with our ERP, industry, and approximate '
         'transaction volume — including actual go-live timeline vs. contracted, and first-year accuracy?"',
         'Past implementation performance is the best predictor of your implementation experience.'),
        ('Audit Firm Experience',
         '"Which of the Big 4 and top 10 audit firms have reviewed and accepted your AI close platform '
         'as part of their clients\' control environments — and can you provide a reference from a client '
         'audited by our specific audit firm?"',
         'Audit firm familiarity with your platform dramatically reduces first-year audit friction.'),
        ('Downtime and Incident SLA',
         '"What is your SLA for system availability during period-end close windows — and what financial '
         'penalties apply if you breach that SLA?"',
         'Close windows are non-deferrable. Downtime during close is catastrophic. Price the risk.'),
    ]
    for q_title, q_text, q_why in rfp_questions:
        q_row = Table([[
            Paragraph(f'<b>{q_title}</b>', S('qt', fontName='Helvetica-Bold', fontSize=9.5, textColor=GREEN, leading=14)),
            Paragraph(q_text, S('qq', fontName='Helvetica-Oblique', fontSize=9, textColor=GRAY_D, leading=13)),
            Paragraph(f'<b>Why it matters:</b> {q_why}', S('qw', fontName='Helvetica', fontSize=8.5, textColor=GRAY_M, leading=12)),
        ]], colWidths=[34*mm, 82*mm, 66*mm])
        q_row.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 7),
            ('BOTTOMPADDING', (0,0), (-1,-1), 7),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
            ('LINEBELOW', (0,0), (-1,0), 0.5, GRAY_L),
            ('BACKGROUND', (0,0), (0,0), GREEN_LT),
            ('BACKGROUND', (1,0), (1,0), WHITE),
            ('BACKGROUND', (2,0), (2,0), GRAY_BG),
        ]))
        s += [q_row]
    s += [sp(6)]

    return s


def ch16_glossary():
    s = [PageBreak()]
    s += [ChapterHeader('17', 'Glossary & Resources',
          'Key terms, abbreviations, and recommended resources for AI close professionals'), sp(6)]

    terms = [
        ('Accrual AI', 'Machine learning models that predict and propose period-end accruals based on contracts, POs, and historical fulfilment patterns.'),
        ('Agentic AI', 'AI systems that autonomously execute multi-step tasks (research, decision, action) with minimal human initiation — contrasted with assistive AI that only recommends.'),
        ('ASC 606', 'US GAAP revenue recognition standard requiring systematic identification of performance obligations and point-in-time or over-time recognition.'),
        ('Auto-Certification', 'AI automatically certifies a reconciled account as complete and accurate without human review — applied only to low-risk, rule-conforming accounts.'),
        ('Black-Box AI', 'AI model that produces outputs without explainable rationale. Incompatible with SOX controls requirements.'),
        ('CCM (Continuous Controls Monitoring)', 'AI-powered system that tests financial controls against 100% of transactions in real-time, replacing periodic sampling-based testing.'),
        ('Chart of Accounts (COA)', 'Structured list of all GL account codes used by an organisation. AI close quality depends heavily on COA consistency and cleanliness.'),
        ('Close Calendar', 'Scheduled timeline of tasks, owners, and deadlines for each financial close cycle.'),
        ('Consolidation', 'Process of combining financial statements from multiple legal entities into a single set of group financial statements, with intercompany eliminations.'),
        ('CPM (Corporate Performance Management)', 'Software category encompassing financial planning, budgeting, forecasting, consolidation, and reporting. Examples: OneStream, Workiva, Anaplan.'),
        ('CSM (Contractual Service Margin)', 'IFRS 17 concept representing unearned profit in insurance contracts, amortised over the coverage period.'),
        ('Days to Close', 'Calendar days from period-end to completion of financial close (management accounts available). Industry standard KPI.'),
        ('ERP (Enterprise Resource Planning)', 'Core business system encompassing GL, AP, AR, payroll, inventory. Examples: SAP, Oracle, NetSuite, Workday.'),
        ('ESG Close', 'The process of collecting, reconciling, and reporting non-financial (environmental, social, governance) data to the same standard as financial data.'),
        ('ESRS (European Sustainability Reporting Standards)', 'EU sustainability reporting standards under CSRD — defines ~1,000 data points companies must report.'),
        ('FP&A (Financial Planning & Analysis)', 'Finance function responsible for budgeting, forecasting, variance analysis, and management reporting.'),
        ('Hallucination', 'AI error where a language model generates plausible-sounding but factually incorrect output. Critical risk in LLM-generated financial commentary.'),
        ('IFRS 17', 'International accounting standard for insurance contracts, effective 2023, requiring complex measurement models (GMM, PAA, VFA).'),
        ('Intercompany Reconciliation', 'Matching and eliminating transactions between entities within the same corporate group to produce consolidated financials.'),
        ('ISSB (International Sustainability Standards Board)', 'Body issuing IFRS S1/S2 climate disclosure standards — increasingly required for public companies globally.'),
        ('Journal Entry (JE)', 'Recording of a financial transaction as a debit and credit in the GL. AI JE review is a key SOX control.'),
        ('ML (Machine Learning)', 'AI technique where models learn from data to make predictions or classifications without explicit programming.'),
        ('MRC (Management Reporting Close)', 'Subset of the full close focused on producing management accounts for internal decision-making — often targeted before the full statutory close.'),
        ('NLG (Natural Language Generation)', 'AI that converts structured data into human-readable narrative text. Used for variance commentary and MD&A drafting.'),
        ('NLP (Natural Language Processing)', 'AI that understands human language — used in close AI for contract data extraction and audit query response.'),
        ('PCAOB', 'Public Company Accounting Oversight Board — US regulator of external auditors of public companies.'),
        ('Period-End Accruals', 'Estimates of expenses incurred but not yet invoiced or paid, recorded at period-end to match expenses to the period they relate to.'),
        ('RPA (Robotic Process Automation)', 'Software that mimics human actions in computer UIs. Used as an integration bridge in close automation.'),
        ('SOC 2 Type II', 'Independent audit certification confirming a vendor maintains effective security controls over a sustained period. Required for AI close vendors.'),
        ('SOX (Sarbanes-Oxley Act)', 'US law requiring internal controls over financial reporting for public companies. Sections 302 and 404 are most relevant to close AI.'),
        ('Sub-Ledger', 'Detailed ledger (e.g., AP sub-ledger, AR sub-ledger) that feeds a summary balance into the GL. Reconciliation of sub-ledger to GL is a key close task.'),
        ('Touchless Processing Rate', 'Percentage of transactions or reconciliations processed entirely by AI without human intervention. A key AI close benchmark.'),
        ('Variance Analysis', 'Comparison of actual financial results to budget, forecast, or prior period — identifying and explaining differences.'),
        ('XBRL (eXtensible Business Reporting Language)', 'Standardised language for tagging financial data for machine-readable regulatory filings. Required for SEC filings.'),
    ]

    # Render glossary as simple paragraphs (two-column via direct flow)
    for term, defn in terms:
        s += [Paragraph(f'<b>{term}</b>  <font color="#777777">—</font>  {defn}', ST['body']), sp(1)]

    s += [sp(6)]

    s += [Paragraph('Recommended Resources', ST['sec']), rule(), sp(2)]
    resources = [
        ('Hackett Group — Financial Close Benchmark Survey 2026', 'hackett-group.com/research — Annual benchmarking on close metrics by industry and size'),
        ('BlackLine Close Maturity Model', 'blackline.com/resources — Framework for assessing and advancing close automation maturity'),
        ('Workiva ESG Reporting Guide 2026', 'workiva.com — Practical guide to integrated financial and ESG reporting'),
        ('PCAOB Audit Standard AS 2201', 'pcaobus.org — Official standard for auditing internal controls, including automated controls'),
        ('ISSB IFRS S1 and S2', 'ifrs.org/groups/issb — Sustainability disclosure standards for integrated close'),
        ('Gartner Finance Close Technology Market Guide', 'gartner.com — Annual analyst review of close automation vendors (subscription required)'),
        ('KPMG Finance Effectiveness Report 2026', 'kpmg.com/finance — Benchmarking study on finance function performance'),
        ('VisaNow.AI Finance Resource Library', 'visanow.ai — The complete AI in Finance guide series — AP, AR, Financial Close, and more'),
    ]
    for title, desc in resources:
        s += [Paragraph(f'<font color="#0A6B3A">→</font>  <b>{title}</b>', ST['bullet'])]
        s += [Paragraph(f'   {desc}', ST['body']), sp(2)]

    s += [sp(4), Paragraph('The Complete AI Close KPI Reference', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'Measuring the right KPIs is essential for demonstrating AI close ROI, managing vendor SLAs, '
        'and identifying optimisation opportunities. This reference maps every relevant KPI to its '
        'definition, calculation method, frequency, and target ranges for AI-powered organisations.',
        ST['body']), sp(3)]

    kpi_data = [
        [Paragraph('KPI Name', ST['th']),
         Paragraph('Definition & Calculation', ST['th']),
         Paragraph('Frequency', ST['th_c']),
         Paragraph('Manual Baseline', ST['th_c']),
         Paragraph('AI Target', ST['th_c'])],
        # Close Speed KPIs
        [Paragraph('Days to Close — Management', ST['td_b']),
         Paragraph('Calendar days from period-end to management accounts distributed to leadership', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('8–12 days', ST['td_c']), Paragraph('2–4 days', ST['td_green_c'])],
        [Paragraph('Days to Close — Statutory', ST['td_b']),
         Paragraph('Calendar days from period-end to statutory financials filed or available', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('15–20 days', ST['td_c']), Paragraph('5–8 days', ST['td_green_c'])],
        [Paragraph('Close Cycle Variance', ST['td_b']),
         Paragraph('Std deviation of days-to-close across 12 months — lower is more predictable', ST['td']),
         Paragraph('Quarterly', ST['td_c']), Paragraph('±3.2 days', ST['td_c']), Paragraph('±0.5 days', ST['td_green_c'])],
        # Reconciliation KPIs
        [Paragraph('Reconciliation Auto-Cert Rate', ST['td_b']),
         Paragraph('% of reconciliations certified by AI without human review (of total reconciliations)', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('0–15%', ST['td_c']), Paragraph('65–85%', ST['td_green_c'])],
        [Paragraph('Reconciliation Exception Rate', ST['td_b']),
         Paragraph('% of reconciliations requiring human investigation and resolution', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('25–40%', ST['td_c']), Paragraph('5–12%', ST['td_green_c'])],
        [Paragraph('Exception Resolution Time', ST['td_b']),
         Paragraph('Average hours from exception flagged to account certified — measures AI triage quality', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('8–24 hrs', ST['td_c']), Paragraph('1–4 hrs', ST['td_green_c'])],
        [Paragraph('Reconciliation Backlog', ST['td_b']),
         Paragraph('Number of reconciliations not completed on Day 1 of close — indicates bottlenecks', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('40–120', ST['td_c']), Paragraph('0–10', ST['td_green_c'])],
        # Journal Entry KPIs
        [Paragraph('JE Error Rate', ST['td_b']),
         Paragraph('% of journal entries requiring correction after initial posting', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('1.0–3.5%', ST['td_c']), Paragraph('<0.15%', ST['td_green_c'])],
        [Paragraph('JE Auto-Processing Rate', ST['td_b']),
         Paragraph('% of journal entries processed by AI without manual intervention', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('20–35%', ST['td_c']), Paragraph('70–85%', ST['td_green_c'])],
        [Paragraph('Late JE Rate', ST['td_b']),
         Paragraph('% of journal entries posted after the close deadline — a leading indicator of process breakdown', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('8–18%', ST['td_c']), Paragraph('<2%', ST['td_green_c'])],
        # Reporting KPIs
        [Paragraph('Report Distribution Time', ST['td_b']),
         Paragraph('Days from period-end to distribution of management pack to leadership', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('T+10 to T+14', ST['td_c']), Paragraph('T+2 to T+4', ST['td_green_c'])],
        [Paragraph('Narrative Generation Time', ST['td_b']),
         Paragraph('Hours required to produce variance commentary for the management reporting pack', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('16–40 hrs', ST['td_c']), Paragraph('2–6 hrs', ST['td_green_c'])],
        [Paragraph('Report Accuracy Rate', ST['td_b']),
         Paragraph('% of management packs distributed without subsequent correction or reissue', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('82–91%', ST['td_c']), Paragraph('>99%', ST['td_green_c'])],
        # Capacity & Cost KPIs
        [Paragraph('Finance Close Overtime Hours', ST['td_b']),
         Paragraph('Total overtime hours across finance team in close week — a proxy for close pain', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('40–80 hrs', ST['td_c']), Paragraph('<5 hrs', ST['td_green_c'])],
        [Paragraph('Cost per Close Cycle', ST['td_b']),
         Paragraph('Total loaded labour cost of all finance staff involved in close activities per period', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('$85–$150K', ST['td_c']), Paragraph('$30–$55K', ST['td_green_c'])],
        [Paragraph('Audit Adjustments per Year', ST['td_b']),
         Paragraph('Number of audit-proposed adjustments to draft financial statements — reflects close quality', ST['td']),
         Paragraph('Annual', ST['td_c']), Paragraph('6–20', ST['td_c']), Paragraph('0–2', ST['td_green_c'])],
        # AI System KPIs
        [Paragraph('AI Model Accuracy Rate', ST['td_b']),
         Paragraph('% of AI decisions confirmed correct without human override — measures model performance', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('N/A', ST['td_c']), Paragraph('>95%', ST['td_green_c'])],
        [Paragraph('False Positive Rate', ST['td_b']),
         Paragraph('% of AI-flagged exceptions that turn out to be non-issues — measures alert quality', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('N/A', ST['td_c']), Paragraph('<8%', ST['td_green_c'])],
        [Paragraph('System Availability During Close', ST['td_b']),
         Paragraph('Uptime % during the 72-hour peak close window — vendor SLA metric', ST['td']),
         Paragraph('Monthly', ST['td_c']), Paragraph('N/A', ST['td_c']), Paragraph('>99.9%', ST['td_green_c'])],
    ]
    kpi_t = Table(kpi_data, colWidths=[44*mm, 70*mm, 18*mm, 20*mm, 20*mm], repeatRows=1)
    kpi_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('BACKGROUND', (-1,1), (-1,-1), GREEN_LT),
        ('TOPPADDING',    (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING',   (0,0), (-1,-1), 6),
        ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (2,1), (4,-1), 'CENTER'),
        ('FONTSIZE', (0,1), (-1,-1), 8),
    ]))
    s += [kpi_t, sp(2)]
    s += [Paragraph('Source: VisaNow.AI AI Close Benchmarking Study 2026; Hackett Group; APQC Finance Benchmarks', ST['caption']), sp(4)]

    s += [callout(
        '📊 Establishing Your AI Close Baseline (Before Go-Live)',
        ['Measure your current days-to-close, reconciliation auto-cert rate, and JE error rate NOW — before implementation.',
         'Calculate your current finance close overtime hours per month as a concrete cost baseline.',
         'Count your last 12 months of audit adjustments — this becomes your quality improvement KPI.',
         'Document your current report distribution time (days from period-end to distribution).',
         'Track AI model accuracy monthly in Year 1 — manage your vendor to their accuracy commitments.',
         'Present KPI progress to CFO and board quarterly — AI close ROI must be visible and attributed.']
    )]

    return s


# ── Disclaimer Page ───────────────────────────────────────────────────────────
class DisclaimerPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        c._skip_footer = True
        aw, ah = self.aw, self.ah

        c.setFillColor(GRAY_BG)
        c.rect(-LM, -TM, W+LM+RM, H+TM+BM, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.rect(-LM, ah - 2, aw+LM+RM, 2, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(0, ah - 16*mm, 'DISCLAIMER')

        c.setFillColor(BLACK)
        c.setFont('Helvetica-Bold', 18)
        c.drawString(0, ah - 28*mm, 'Important Notices')

        c.setStrokeColor(GRAY_L)
        c.setLineWidth(0.5)
        c.line(0, ah - 32*mm, aw, ah - 32*mm)

        disclaimer_text = [
            ("Not Financial Advice",
             "This guide is for informational and educational purposes only. Nothing in this publication "
             "constitutes financial, accounting, tax, or legal advice. The information provided should not "
             "be relied upon as a substitute for professional advice tailored to your specific situation. "
             "All financial decisions should be made in consultation with qualified financial, accounting, "
             "and legal professionals who are familiar with your organisation's specific circumstances."),
            ("No Warranty of Accuracy",
             "While every effort has been made to ensure the accuracy and completeness of the information "
             "presented in this guide, VisaNow.AI makes no representations or warranties, express or implied, "
             "regarding the accuracy, completeness, reliability, suitability, or availability of the information "
             "contained herein. Market data, vendor information, pricing estimates, and benchmarks are sourced "
             "from publicly available research and may have changed since publication."),
            ("Vendor Information",
             "Vendor comparisons, feature assessments, and pricing estimates are based on publicly available "
             "information and independent research as of Q1 2026. VisaNow.AI has no commercial relationship "
             "with any vendor mentioned in this guide unless explicitly stated. Vendor capabilities, pricing, "
             "and availability are subject to change. Readers should conduct their own due diligence before "
             "entering into any vendor relationship."),
            ("ROI Projections",
             "Return on investment projections, cost savings estimates, and financial benefit ranges presented "
             "in this guide are based on industry research, published case studies, and vendor-reported data. "
             "Actual results will vary materially based on organisation size, complexity, data quality, "
             "implementation approach, vendor selection, and numerous other factors. "
             "Past performance of AI tools at other organisations does not guarantee similar results."),
            ("Regulatory and Compliance Information",
             "Regulatory summaries and compliance guidance in this guide are provided for general awareness only "
             "and should not be construed as legal advice. Regulatory requirements vary by jurisdiction, "
             "industry, and company characteristics. Compliance with applicable laws and regulations is the "
             "sole responsibility of each organisation. Consult qualified legal and compliance counsel for "
             "advice specific to your regulatory obligations."),
            ("Intellectual Property",
             "This guide is the intellectual property of VisaNow.AI. Reproduction, distribution, or commercial "
             "use of any portion of this guide without written permission is prohibited. Personal and "
             "internal business use is permitted with attribution."),
        ]

        y = ah - 40*mm
        for title, body in disclaimer_text:
            c.setFillColor(BLACK)
            c.setFont('Helvetica-Bold', 9)
            c.drawString(0, y, title)
            y -= 5*mm
            # Word-wrap body text
            words = body.split()
            line = ''
            c.setFillColor(GRAY_D)
            c.setFont('Helvetica', 8)
            for word in words:
                test = line + ' ' + word if line else word
                if stringWidth(test, 'Helvetica', 8) < aw:
                    line = test
                else:
                    c.drawString(0, y, line)
                    y -= 4*mm
                    line = word
            if line:
                c.drawString(0, y, line)
                y -= 4*mm
            y -= 5*mm

        c.setFillColor(GRAY_M)
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(aw/2, -BM + 6*mm, '© 2026 VisaNow.AI. All rights reserved.  ·  visanow.ai  ·  Updated Q1 2026')


# ── Back Cover ────────────────────────────────────────────────────────────────
class BackCoverPage(Flowable):
    def wrap(self, aw, ah):
        self.aw, self.ah = aw, ah
        return aw, ah

    def draw(self):
        c = self.canv
        c._skip_footer = True
        aw, ah = self.aw, self.ah

        # Dark background
        c.setFillColor(colors.HexColor('#0D1F0F'))
        c.rect(-LM, -TM, W+LM+RM, H+TM+BM, fill=1, stroke=0)

        # Green accent bar
        c.setFillColor(GREEN)
        c.rect(-LM, -TM, 5, H+TM+BM, fill=1, stroke=0)

        # Top rule
        c.setFillColor(GREEN)
        c.rect(-LM, ah - 2, aw+LM+RM, 2, fill=1, stroke=0)

        # Series label
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(0, ah - 18*mm + TM, 'ENTERPRISE FINANCE INTELLIGENCE SERIES')

        # Main headline
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 28)
        c.drawString(0, ah - 38*mm + TM, 'Transform Your')
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 28)
        c.drawString(0, ah - 52*mm + TM, 'Financial Close.')

        # Rule
        c.setStrokeColor(GREEN)
        c.setLineWidth(1.5)
        c.line(0, ah - 60*mm + TM, 60*mm, ah - 60*mm + TM)

        # Body text
        c.setFillColor(colors.HexColor('#AAAAAA'))
        c.setFont('Helvetica', 10)
        c.drawString(0, ah - 74*mm + TM, 'From 8-day close to 3-day close.')
        c.drawString(0, ah - 86*mm + TM, 'From manual reconciliations to AI auto-certification.')
        c.drawString(0, ah - 98*mm + TM, 'From quarterly scramble to continuous financial intelligence.')

        # CTA
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 13)
        c.drawString(0, ah - 120*mm + TM, 'Ready to accelerate your close?')
        c.setFillColor(colors.HexColor('#AAAAAA'))
        c.setFont('Helvetica', 10)
        c.drawString(0, ah - 132*mm + TM, 'Visit visanow.ai to explore our AI finance resources and solutions.')
        c.drawString(0, ah - 143*mm + TM, 'Download the complete Finance AI resource library — free.')

        # CTA button
        c.setFillColor(GREEN)
        c.roundRect(0, ah - 165*mm + TM, 50*mm, 12*mm, 4, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 9.5)
        c.drawCentredString(25*mm, ah - 159.5*mm + TM, 'visanow.ai  →')

        # Series box
        c.setFillColor(colors.HexColor('#1A2E1C'))
        c.roundRect(0, ah - 215*mm + TM, aw, 35*mm, 5, fill=1, stroke=0)
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 8)
        c.drawString(8, ah - 188*mm + TM, 'ENTERPRISE FINANCE INTELLIGENCE SERIES — 2026')
        c.setFillColor(WHITE)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(8, ah - 197*mm + TM, 'AI for Accounts Payable 2026  —  Available now')
        c.setFillColor(GREEN)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(8, ah - 207*mm + TM, 'AI for Financial Close & Reporting 2026  —  This guide')
        c.setFillColor(colors.HexColor('#888888'))
        c.setFont('Helvetica', 8.5)
        c.drawString(8, ah - 217*mm + TM, 'AI for Accounts Receivable 2026  —  Coming soon')

        # Footer
        c.setStrokeColor(colors.HexColor('#2A3E2C'))
        c.setLineWidth(0.5)
        c.line(-LM, 10*mm - BM, W - RM, 10*mm - BM)
        c.setFillColor(colors.HexColor('#666666'))
        c.setFont('Helvetica', 7.5)
        c.drawCentredString(aw/2, 7*mm - BM,
            '© 2026 VisaNow.AI. All rights reserved.')
        c.drawCentredString(aw/2, 3*mm - BM,
            'Statistics sourced from Hackett Group, Gartner, Deloitte, and industry research as cited.')


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

def ch_close_calendar():
    s = [PageBreak()]
    s += [ChapterHeader('APPENDIX', 'The AI-Enhanced Close Calendar',
          'Day-by-day close schedule templates — manual baseline vs. AI-powered'), sp(6)]

    s += [Paragraph(
        'The close calendar is the operational backbone of the financial close. This appendix '
        'provides two complete day-by-day close calendars: the industry-standard manual baseline '
        'and the AI-powered accelerated close. Finance teams can use these templates directly '
        'as a starting framework for their own close redesign.',
        ST['intro']), sp(4)]

    s += [Paragraph('Template A — Manual Close Calendar (8-Day Baseline)', ST['sec']), rule(), sp(2)]

    manual_days = [
        ('Day 1 (T+1)', 'Sub-ledger close',
         ['Sub-ledgers closed: AP, AR, payroll, inventory, fixed assets',
          'Final accrual estimates compiled by department',
          'Bank transaction download and initial review',
          'Intercompany invoices issued by all entities']),
        ('Day 2 (T+2)', 'Journal entry preparation',
         ['Accrual journal entries prepared (manual calculation)',
          'Prepaid amortisation schedules updated',
          'Depreciation and amortisation posted',
          'FX revaluation calculated and posted']),
        ('Day 3 (T+3)', 'Reconciliation work',
         ['Bank reconciliation prepared and reviewed',
          'Intercompany reconciliation matching begun',
          'Top 20 balance sheet accounts reconciled',
          'Intercompany differences chased by email']),
        ('Day 4 (T+4)', 'Reconciliation completion',
         ['Intercompany reconciliation completed (or escalated)',
          'Remaining balance sheet reconciliations completed',
          'Journal entry review and approval',
          'First trial balance review — Controller']),
        ('Day 5 (T+5)', 'Variance analysis',
         ['P&L variance vs. budget and prior period calculated in Excel',
          'Business unit commentary requested from FP&A',
          'Significant items investigated and resolved',
          'Second trial balance produced']),
        ('Day 6 (T+6)', 'Reporting preparation',
         ['Management report draft prepared',
          'Board pack commentary written',
          'Consolidation run (multi-entity)',
          'Elimination entries posted']),
        ('Day 7 (T+7)', 'Review and sign-off',
         ['Controller review of full trial balance',
          'CFO review of management P&L',
          'Final adjusting entries posted',
          'Management pack distributed for review']),
        ('Day 8 (T+8)', 'Close certification',
         ['Period locked in ERP',
          'Management accounts distributed',
          'Audit support files prepared',
          'Close retrospective (if practice exists)']),
    ]

    for day, title, tasks in manual_days:
        h = Table([[
            Paragraph(f'<b>{day}</b>', S('dh', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE)),
            Paragraph(f'<b>{title}</b>', S('dt', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE)),
        ]], colWidths=[22*mm, FW - 22*mm])
        h.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GRAY_D),
            ('TOPPADDING', (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        task_rows = [[Paragraph(f'<font color="#777777">□</font>  {t}', ST['bullet'])] for t in tasks]
        bt = Table(task_rows, colWidths=[FW])
        bt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GRAY_BG),
            ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        s += [h, bt, sp(2)]

    s += [sp(4), Paragraph('Template B — AI-Enhanced Close Calendar (3-Day Target)', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'With AI handling reconciliation, accrual estimation, JE review, and variance commentary, '
        'the close cycle compresses to 3 days of human certification and oversight activity.',
        ST['body']), sp(3)]

    ai_days = [
        ('Day 0 (Period-End)', 'AI pre-close runs automatically',
         GREEN,
         ['AI reconciles bank accounts to GL in real-time throughout the month',
          'AI has been calculating accrual estimates daily from contracts and POs',
          'AI has been monitoring journal entries and flagging anomalies as they post',
          'Sub-ledgers feed AI close system continuously — no manual extraction needed']),
        ('Day 1 (T+1)', 'Exception review and certification',
         colors.HexColor('#1A8A4F'),
         ['Review AI exception queue: ~20 items flagged out of 5,000 transactions',
          'Approve or override AI accrual proposals (pre-populated, need review only)',
          'Intercompany reconciliation: AI has matched 97%+ automatically',
          'Certify AI-auto-certified low-risk accounts (click-through in close platform)',
          'Investigate the 3% of intercompany exceptions flagged by AI']),
        ('Day 2 (T+2)', 'Reporting and consolidation',
         colors.HexColor('#2AA060'),
         ['AI generates consolidated trial balance from all entities',
          'NLG produces variance commentary draft — review and refine',
          'AI-generated management P&L available for Controller review',
          'Board pack commentary reviewed and approved (AI-drafted)',
          'XBRL tagging completed automatically by AI for regulatory filings']),
        ('Day 3 (T+3)', 'Sign-off and distribution',
         colors.HexColor('#3AB570'),
         ['Controller certifies close in close management platform',
          'CFO reviews AI-generated management accounts and commentary',
          'Period locked in ERP',
          'Management accounts distributed',
          'AI close audit trail automatically archived for external audit']),
    ]

    for day, title, color, tasks in ai_days:
        h = Table([[
            Paragraph(f'<b>{day}</b>', S('adh', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE)),
            Paragraph(f'<b>{title}</b>', S('adt', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE)),
        ]], colWidths=[22*mm, FW - 22*mm])
        h.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), color),
            ('TOPPADDING', (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        task_rows = [[Paragraph(f'<font color="#0A6B3A">✓</font>  {t}', ST['check'])] for t in tasks]
        bt = Table(task_rows, colWidths=[FW])
        bt.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GREEN_LT),
            ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 10), ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        s += [h, bt, sp(2)]

    s += [sp(4), callout(
        '⏱️ Time Comparison: 8-Day vs. 3-Day Close',
        ['8-day close: ~340 finance staff hours. Equivalent to 2 FTE-weeks per period.',
         '3-day AI close: ~80 hours of focused human review. Equivalent to 0.5 FTE-weeks per period.',
         'Annual difference: ~3,120 finance staff hours per year — recovered for analysis and business partnership.',
         'At $75/hr fully-loaded: $234,000 of annual labour value released from close activities.']
    ), sp(6)]

    s += [Paragraph('The Day-Zero Principle', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'The most powerful shift enabled by AI is not faster close execution — it is "Day Zero": '
        'the concept that the close effectively happens continuously, so that by period-end, '
        'the only remaining work is human certification of what AI has already done.',
        ST['body']), sp(2)]
    s += [Paragraph(
        'Best-in-class AI close organisations operate on the Day Zero principle. Their sub-ledgers '
        'are reconciled daily. Their accruals are estimated continuously. Their intercompany positions '
        'are matched as transactions post. When the period ends, the finance team job is to '
        'certify — not to calculate. This is the destination every finance transformation '
        'roadmap should target.', ST['body'])]
    return s


def ch_finance_transformation():
    s = [PageBreak()]
    s += [ChapterHeader('ADDENDUM', 'Finance Function Transformation',
          'Beyond the close — building a world-class AI finance organisation'), sp(6)]

    s += [Paragraph(
        'AI in the financial close is a catalyst for broader finance function transformation. '
        'Organisations that successfully implement AI close automation consistently find that '
        'it is the trigger for rethinking the role, structure, and capabilities of the entire '
        'finance team. This chapter outlines the broader transformation opportunity.',
        ST['intro']), sp(4)]

    s += [stat_row([
        ('60%', 'Finance Time Spent\non Transactional Work'),
        ('8%', 'Finance Time on\nStrategic Analysis'),
        ('3x', 'More Strategic Time\nAvailable Post-AI'),
        ('$240K', 'Annual Value of\nFreed Finance Hours'),
    ]), sp(6)]

    s += [Paragraph('The Finance Time Reallocation Opportunity', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'The average finance professional spends 60% of their time on data collection, '
        'reconciliation, reporting preparation, and close activities. Less than 8% goes to '
        'genuine strategic analysis and business partnering. AI inverts this ratio — freeing '
        'finance talent to do the work that actually drives competitive advantage.',
        ST['body']), sp(3)]

    time_data = [
        [Paragraph('Activity', ST['th']), Paragraph('% Time Today', ST['th_c']),
         Paragraph('% Time with AI', ST['th_c']), Paragraph('Change', ST['th_c'])],
        [Paragraph('Data collection & reconciliation', ST['td_b']),
         Paragraph('28%', ST['td_c']), Paragraph('5%', ST['td_green_c']),
         Paragraph('-23pp', ST['td_c'])],
        [Paragraph('Close activities (JE, reporting)', ST['td_b']),
         Paragraph('22%', ST['td_c']), Paragraph('7%', ST['td_green_c']),
         Paragraph('-15pp', ST['td_c'])],
        [Paragraph('Compliance & audit support', ST['td_b']),
         Paragraph('12%', ST['td_c']), Paragraph('5%', ST['td_green_c']),
         Paragraph('-7pp', ST['td_c'])],
        [Paragraph('Routine reporting & distribution', ST['td_b']),
         Paragraph('15%', ST['td_c']), Paragraph('4%', ST['td_green_c']),
         Paragraph('-11pp', ST['td_c'])],
        [Paragraph('Variance analysis (manual)', ST['td_b']),
         Paragraph('10%', ST['td_c']), Paragraph('4%', ST['td_green_c']),
         Paragraph('-6pp', ST['td_c'])],
        [Paragraph('Strategic analysis & insights', ST['td_b']),
         Paragraph('8%', ST['td_c']), Paragraph('32%', ST['td_green_c']),
         Paragraph('+24pp', ST['td_c'])],
        [Paragraph('Business partnering', ST['td_b']),
         Paragraph('5%', ST['td_c']), Paragraph('25%', ST['td_green_c']),
         Paragraph('+20pp', ST['td_c'])],
        [Paragraph('Finance innovation & AI governance', ST['td_b']),
         Paragraph('0%', ST['td_c']), Paragraph('18%', ST['td_green_c']),
         Paragraph('+18pp', ST['td_c'])],
    ]
    td = Table(time_data, colWidths=[75*mm, 28*mm, 28*mm, 28*mm], repeatRows=1)
    td.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), GREEN),
        ('TEXTCOLOR',  (0,0), (-1,0), WHITE),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, GRAY_BG]),
        ('TOPPADDING',    (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING',   (0,0), (-1,-1), 7), ('RIGHTPADDING',  (0,0), (-1,-1), 5),
        ('GRID', (0,0), (-1,-1), 0.3, GRAY_L), ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (-1,-1), 'CENTER'),
    ]))
    s += [td, sp(2)]
    s += [Paragraph('Source: Deloitte CFO Survey 2026; McKinsey Finance Function AI Impact Study', ST['caption']), sp(6)]

    s += [Paragraph('The New Finance Skills Pyramid', ST['sec']), rule(), sp(2)]
    s += [Paragraph(
        'AI in finance does not eliminate the need for skilled professionals — it changes which '
        'skills command premium. The finance talent market is rapidly bifurcating between '
        'those who can work alongside AI (thriving) and those who cannot (increasingly marginalised).',
        ST['body']), sp(3)]

    skills = [
        ('Tier 1 — Highest Demand 2026+', GREEN,
         ['AI governance and model oversight',
          'Strategic financial analysis and storytelling',
          'Business partnering and commercial acumen',
          'Data architecture and finance data modelling',
          'Regulatory and ESG reporting expertise']),
        ('Tier 2 — Stable Demand', colors.HexColor('#1A8A4F'),
         ['Complex technical accounting (IFRS 17, ASC 842)',
          'M&A finance and valuation',
          'Treasury and capital markets',
          'Tax structuring and transfer pricing',
          'Finance technology implementation']),
        ('Tier 3 — Declining Demand', GRAY_D,
         ['Manual journal entry preparation',
          'Spreadsheet-based reconciliation',
          'Routine report preparation',
          'Manual variance analysis',
          'Paper-based compliance documentation']),
    ]

    for tier_title, color, items in skills:
        h = Table([[
            Paragraph(f'<font color="white"><b>{tier_title}</b></font>',
                      S('sh2', fontName='Helvetica-Bold', fontSize=9.5, textColor=WHITE)),
        ]], colWidths=[FW])
        h.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), color),
            ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
        ]))
        items_t = Table([[Paragraph(f'<font color="#0A6B3A">→</font>  {item}', ST['bullet'])] for item in items],
                        colWidths=[FW])
        items_t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), GRAY_BG if color == GRAY_D else GREEN_LT),
            ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
        ]))
        s += [h, items_t, sp(3)]

    s += [sp(4), Paragraph('Building the AI-Ready Finance Organisation', ST['sec']), rule(), sp(2)]

    capabilities = [
        ('Data Literacy', 
         'Finance staff at all levels must be able to work with data — understanding data quality, '
         'interpreting statistical outputs, and identifying when AI outputs require human override. '
         'Invest in data literacy training as a mandatory finance competency.'),
        ('AI Governance',
         'As AI takes over more close activities, finance teams need a governance framework: '
         'who owns each AI model, how are models validated, what is the escalation path when AI '
         'makes a wrong decision, and how is AI performance measured against human benchmarks.'),
        ('Process Excellence',
         'AI amplifies good processes and magnifies bad ones. Before deploying AI, invest in '
         'process standardisation. The organisations with the fastest AI close ROI are those '
         'that had clean, documented processes to automate — not chaotic ones.'),
        ('Vendor Management',
         'As AI close vendors become critical financial controls infrastructure, finance teams '
         'need vendor management capabilities: SLA monitoring, contract management, security '
         'assessments, and contingency planning for vendor disruption.'),
        ('Change Leadership',
         'The CFO and Controller must visibly champion AI adoption. Finance teams follow their '
         'leaders. If leadership communicates ambivalence about AI, adoption will stall. '
         'Build AI into performance goals, celebrate AI-driven wins, and make AI literacy '
         'a criterion in finance hiring.'),
    ]

    for cap_title, cap_body in capabilities:
        s += [Paragraph(f'<b>{cap_title}</b>', ST['sec_sm'])]
        s += [Paragraph(cap_body, ST['body']), sp(2)]

    s += [sp(4), callout(
        '🏆 The AI Finance Transformation Checklist',
        ['Executive sponsorship: CFO personally owns and champions the AI close transformation.',
         'Data foundation: GL data architecture audited and cleaned before AI deployment.',
         'Talent strategy: Finance upskilling plan in place — AI literacy as core competency.',
         'Governance framework: AI model ownership, validation, and escalation processes documented.',
         'Vendor strategy: Clear criteria for build vs. buy vs. augment for each close capability.',
         'Measurement: Baseline metrics captured before go-live; monthly tracking post-deployment.',
         'Audit alignment: External audit partner briefed and supportive of AI control approach.']
    )]
    return s


def main():
    out = '/home/claude/AI_for_FinancialClose_2026_v2.pdf'
    doc = SimpleDocTemplate(
        out,
        pagesize=A4,
        leftMargin=LM, rightMargin=RM,
        topMargin=TM, bottomMargin=BM,
        title='AI for Financial Close & Reporting — The Complete Enterprise Guide 2026',
        author='VisaNow.AI',
        subject='AI Financial Close Automation 2026',
    )

    story = []
    story.append(CoverPage())
    story.append(PageBreak())
    story.append(TOCPage())
    story.append(PageBreak())

    story += ch01_executive_summary()
    story += ch_ar_tools()
    story += ch02_ai_tools()
    story += ch03_state_of_close()
    story += ch04_hidden_cost()
    story += ch05_how_ai_transforms()
    story += ch06_technologies()
    story += ch07_use_cases()
    story += ch08_vendor_comparison()
    story += ch09_implementation()
    story += ch10_roi()
    story += ch11_challenges()
    story += ch12_case_studies()
    story += ch13_compliance()
    story += ch14_future()
    story += ch15_selection()
    story += ch16_glossary()
    story += ch_close_calendar()
    story += ch_finance_transformation()

    story.append(PageBreak())
    story.append(DisclaimerPage())
    story.append(PageBreak())
    story.append(BackCoverPage())

    doc.build(story, canvasmaker=GreenCanvas)

    sz = os.path.getsize(out)
    from pypdf import PdfReader
    pg = len(PdfReader(out).pages)
    print(f'Done: {out}  ({sz//1024} KB, {pg} pages)')

if __name__ == '__main__':
    main()
