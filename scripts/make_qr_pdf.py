#!/usr/bin/env python3
"""Jüri için QR kod PDF'i üretir: 1. sayfa altı kart, sonraki sayfalar poster boy."""
import io, os, segno
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

BASE = "https://kadri1510.github.io/sorgum-protein-sayfalari"
PAGES = [
    ("caii",   "Karbonik anhidraz II",  "CA II · tümör pH dengesi · docking yapıldı"),
    ("cox2",   "COX-2",                 "İltihap kaynaklı tümör · docking yapıldı"),
    ("ca12",   "Karbonik anhidraz XII", "Meme kanseri · docking yapıldı"),
    # Docking tamamlandığında eklenecek (sayfaları taslak/ altında bekliyor):
    # ("ca9",    "Karbonik anhidraz IX",   "Oksijensiz tümör bölgeleri"),
    ("akr1b1", "AKR1B1",                 "Şeker yolu enzimi · docking yapıldı"),
    # ("esr2",   "Östrojen reseptörü β",   "Hormona duyarlı kanserler"),
]
F = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DJ", f"{F}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", f"{F}/DejaVuSans-Bold.ttf"))
INK, MUTED, BRICK = (0.11, 0.11, 0.10), (0.42, 0.42, 0.40), (0.60, 0.25, 0.14)

def qr_img(url, scale=10):
    buf = io.BytesIO()
    segno.make(url, error="m").save(buf, kind="png", scale=scale, border=2)
    buf.seek(0)
    return ImageReader(buf)

def main(out):
    W, H = A4
    c = canvas.Canvas(out, pagesize=A4)
    # --- 1. sayfa: altı kart ---
    c.setFont("DJB", 17); c.setFillColorRGB(*INK)
    c.drawString(20 * mm, H - 22 * mm, "Sorgum projesi · protein sayfaları")
    c.setFont("DJ", 9.5); c.setFillColorRGB(*MUTED)
    c.drawString(20 * mm, H - 28 * mm, "Telefon kameranızla okutun; 3B protein yapısı ve docking sonuçları açılır.")
    top, row = H - 38 * mm, 38 * mm
    for i, (tag, title, sub) in enumerate(PAGES):
        y = top - i * row
        url = f"{BASE}/{tag}/"
        c.drawImage(qr_img(url), 20 * mm, y - 30 * mm, 30 * mm, 30 * mm)
        c.setFont("DJB", 13); c.setFillColorRGB(*INK)
        c.drawString(56 * mm, y - 9 * mm, title)
        c.setFont("DJ", 9.5); c.setFillColorRGB(*MUTED)
        c.drawString(56 * mm, y - 16 * mm, sub)
        c.setFont("DJ", 8); c.setFillColorRGB(*BRICK)
        c.drawString(56 * mm, y - 24 * mm, url)
        c.setStrokeColorRGB(0.85, 0.83, 0.79); c.setLineWidth(0.5)
        c.line(20 * mm, y - 33 * mm, W - 20 * mm, y - 33 * mm)
    c.showPage()
    # --- poster sayfaları ---
    for tag, title, sub in PAGES:
        url = f"{BASE}/{tag}/"
        c.setFont("DJB", 26); c.setFillColorRGB(*INK)
        c.drawCentredString(W / 2, H - 35 * mm, title)
        c.setFont("DJ", 13); c.setFillColorRGB(*MUTED)
        c.drawCentredString(W / 2, H - 45 * mm, sub)
        s = 110 * mm
        c.drawImage(qr_img(url, 20), (W - s) / 2, (H - s) / 2 - 10 * mm, s, s)
        c.setFont("DJ", 11); c.setFillColorRGB(*BRICK)
        c.drawCentredString(W / 2, (H - s) / 2 - 22 * mm, url)
        c.setFont("DJ", 10); c.setFillColorRGB(*MUTED)
        c.drawCentredString(W / 2, 22 * mm, "Okutmak için telefon kameranızı doğrultun")
        c.showPage()
    c.save()

if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else "sorgum_qr_kodlari.pdf")
