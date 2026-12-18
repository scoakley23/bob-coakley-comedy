"""Builds the downloadable press kit from the site's data files.

Outputs (in public/press/):
  Bob-Coakley-Press-Kit.pdf   one-page press kit
  Bob-Coakley-Press-Kit.zip   the PDF + hi-res photos + bio text file

Runs automatically before every deploy (see .github/workflows/deploy.yml),
so whatever Bob changes in the admin form shows up here too.
Requires: pip install reportlab
"""
import json
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, FrameBreak, PageTemplate, Paragraph, Spacer

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"
OUT = ROOT / "public" / "press"
FONTS = Path(__file__).resolve().parent / "fonts"

site = json.loads((DATA / "site.json").read_text())
videos = json.loads((DATA / "videos.json").read_text())

for name, file in [("Anton", "Anton-Regular.ttf"), ("Inter", "Inter-Regular.ttf"),
                   ("Inter-Medium", "Inter-Medium.ttf"), ("Inter-Bold", "Inter-Bold.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))

INK, PAPER, GOLD, MUTED, RED = (HexColor(c) for c in ("#0d0b0a", "#f4ecdf", "#f5b841", "#6b5f55", "#c8322b"))
W, H = letter
BAND = 250
M = 40

def yt_id(url):
    m = re.search(r"(?:youtu\.be/|v=|embed/|shorts/|live/)([\w-]{11})", url or "")
    return m.group(1) if m else (url if re.fullmatch(r"[\w-]{11}", url or "") else "")

def paras(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text or "") if p.strip()]

site_url = "www.BobCoakleyComedy.com"
clips = sorted([v for v in videos if yt_id(v.get("url"))], key=lambda v: not v.get("featured"))[:4]

label = ParagraphStyle("label", fontName="Inter-Bold", fontSize=8.5, leading=11, textColor=RED, spaceBefore=0, spaceAfter=6)
body = ParagraphStyle("body", fontName="Inter", fontSize=9.6, leading=14, textColor=INK, spaceAfter=8)
lead = ParagraphStyle("lead", parent=body, fontName="Inter-Medium", fontSize=11.5, leading=16)
side = ParagraphStyle("side", fontName="Inter", fontSize=9, leading=12.5, textColor=INK, spaceAfter=7)
side_b = ParagraphStyle("sideb", parent=side, fontName="Inter-Bold")
intro = ParagraphStyle("intro", parent=body, fontName="Inter", fontSize=9.4, leading=13.5, textColor=INK,
                       backColor=HexColor("#f3ede2"), borderPadding=(8, 9, 8, 9), spaceBefore=4)

def header(c, doc):
    c.saveState()
    c.setFillColor(INK); c.rect(0, H - BAND, W, BAND, stroke=0, fill=1)
    c.setFillColor(GOLD); c.rect(0, H - BAND - 4, W, 4, stroke=0, fill=1)
    # headshot
    img = ROOT / "public" / "images" / "headshot.jpg"
    if img.exists():
        ir = ImageReader(str(img)); iw, ih = ir.getSize()
        bh = BAND - 2 * 28; bw = bh * iw / ih
        c.drawImage(ir, W - M - bw, H - BAND + 28, bw, bh)
    c.setFillColor(GOLD); c.setFont("Inter-Bold", 9)
    c.drawString(M, H - 62, "STAND-UP COMEDIAN  ·  MILWAUKEE, WI")
    c.setFillColor(PAPER); c.setFont("Anton", 50)
    c.drawString(M, H - 116, "BOB")
    c.drawString(M, H - 166, "COAKLEY")
    c.setFont("Inter", 9.5); c.setFillColor(HexColor("#e2d6ca"))
    c.drawString(M, H - 196, site["email"] + "   ·   " + site["phone"])
    c.drawString(M, H - 211, site_url)
    c.setFillColor(GOLD); c.setFont("Inter-Bold", 9)
    c.drawString(M, H - 232, "PRESS KIT")
    # footer
    c.setFillColor(MUTED); c.setFont("Inter", 8)
    c.drawString(M, 24, f"{site['name']} Comedy  ·  {site_url}  ·  Booking: {site['email']}  ·  {site['phone']}")
    c.restoreState()

top = H - BAND - 4 - 22
left = Frame(M, 40, 336, top - 40, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="l")
right = Frame(M + 336 + 26, 40, W - 2 * M - 336 - 26, top - 40, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, id="r")

story = [Paragraph("BIO", label)]
bio = paras(site.get("bioLong"))
for i, p in enumerate(bio):
    story.append(Paragraph(escape(p), lead if i == 0 else body))
if site.get("hostIntro"):
    story += [Spacer(1, 6), Paragraph("INTRO FOR THE HOST", label), Paragraph(escape(site["hostIntro"]), intro)]
story.append(FrameBreak())

story.append(Paragraph("CREDITS", label))
for cr in site.get("credits", []):
    story.append(Paragraph(escape(cr), side))
story += [Spacer(1, 8), Paragraph("WATCH", label)]
for v in clips:
    vid = yt_id(v["url"])
    meta = " · ".join(x for x in [v.get("place"), v.get("when")] if x)
    story.append(Paragraph(f'<a href="https://youtu.be/{vid}" color="#0d0b0a"><u>{escape(v.get("title") or "Stand-up clip")}</u></a>'
                           + (f'<br/><font color="#6b5f55">{escape(meta)}</font>' if meta else ""), side))
story += [Spacer(1, 8), Paragraph("BOOKING", label),
          Paragraph(f'<a href="mailto:{site["email"]}">{escape(site["email"])}</a>', side_b),
          Paragraph(escape(site["phone"]), side_b),
          Paragraph(f'<a href="https://www.bobcoakleycomedy.com">{site_url}</a>', side),
          Spacer(1, 8), Paragraph("FOLLOW", label)]
for name, key in [("Facebook", "facebook"), ("Instagram", "instagram"), ("YouTube", "youtube")]:
    if site.get(key):
        story.append(Paragraph(f'<a href="{escape(site[key])}">{name}</a>', side))

OUT.mkdir(parents=True, exist_ok=True)
pdf_path = OUT / "Bob-Coakley-Press-Kit.pdf"
doc = BaseDocTemplate(str(pdf_path), pagesize=letter, title=f"{site['name']} — Press Kit", author=site["name"],
                      leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=40)
doc.addPageTemplates([PageTemplate(id="p", frames=[left, right], onPage=header)])
doc.build(story)

# Plain-text bios for copy/paste
lines = [f"{site['name'].upper()} — PRESS KIT", "",
         "ONE-LINER", site.get("bioOneLiner", ""), "",
         "SHORT BIO", site.get("bioShort", ""), "",
         "FULL BIO", site.get("bioLong", ""), ""]
if site.get("hostIntro"):
    lines += ["INTRO FOR THE HOST", site["hostIntro"], ""]
lines += ["CREDITS", *[f"- {c}" for c in site.get("credits", [])], "",
          "CLIPS", *[f"- {v.get('title')}: https://youtu.be/{yt_id(v['url'])}" for v in clips], "",
          "BOOKING", site["email"], site["phone"], site_url]
bio_txt = "\n".join(lines) + "\n"

zip_path = OUT / "Bob-Coakley-Press-Kit.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(pdf_path, pdf_path.name)
    z.writestr("Bob-Coakley-Bios.txt", bio_txt)
    for photo in ["Bob-Coakley-headshot-hi-res.jpg", "Bob-Coakley-candid.jpg"]:
        if (OUT / photo).exists():
            z.write(OUT / photo, photo)

print(f"Wrote {pdf_path.relative_to(ROOT)} and {zip_path.relative_to(ROOT)}")
