#!/usr/bin/env python3
"""
Generates a Certificate of Completion (PNG + single-page PDF) once every
assignment in the course has passed. Reads the student's name from
student.json and a verification ID from the current git commit hash.

Usage:
    python3 scripts/generate_certificate.py [--commit SHORT_SHA] [--date YYYY-MM-DD]

Fonts are bundled under assets/fonts/ specifically so this renders
identically on any machine (a laptop, or a GitHub Actions ubuntu-latest
runner) without depending on whatever fonts happen to be system-installed.
"""
import argparse
import json
import subprocess
from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = REPO_ROOT / "assets" / "fonts"
LOGO_PATH = REPO_ROOT / "assets" / "icem_logo.png"
OUT_DIR = REPO_ROOT / "certificate"

# A4 landscape at 300 DPI
W, H = 3508, 2480

NAVY = (21, 51, 89)
GOLD = (176, 141, 87)
DARK = (30, 30, 30)
CREAM = (253, 251, 245)


def font(name, size):
    return ImageFont.truetype(str(FONTS_DIR / name), size)


def centered_text(draw, y, text, fnt, fill, canvas_w=W):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    w = bbox[2] - bbox[0]
    draw.text(((canvas_w - w) / 2, y), text, font=fnt, fill=fill)
    return bbox[3] - bbox[1]


def draw_seal(draw, cx, cy, r):
    """A simple circular award seal drawn with primitives -- no external asset needed."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=8)
    draw.ellipse([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], outline=GOLD, width=3)
    star_font = font("PlayfairDisplay-Bold.ttf", int(r * 0.9))
    bbox = draw.textbbox((0, 0), "L", font=star_font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - w / 2, cy - h / 2 - bbox[1]), "L", font=star_font, fill=GOLD)
    # ribbon tails
    draw.polygon([(cx - r * 0.55, cy + r - 10), (cx - r * 0.15, cy + r - 10),
                  (cx - r * 0.35, cy + r + 140), (cx - r * 0.65, cy + r + 110)], fill=NAVY)
    draw.polygon([(cx + r * 0.55, cy + r - 10), (cx + r * 0.15, cy + r - 10),
                  (cx + r * 0.35, cy + r + 140), (cx + r * 0.65, cy + r + 110)], fill=NAVY)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", default=None, help="short commit SHA for the verification line")
    ap.add_argument("--date", default=None, help="completion date, YYYY-MM-DD (defaults to today)")
    args = ap.parse_args()

    student = json.loads((REPO_ROOT / "student.json").read_text())
    name = student.get("name", "").strip()
    if not name or name == "Your Full Name":
        raise SystemExit(
            "student.json still has the placeholder name. Edit 'name' to your real name before "
            "the certificate can be generated."
        )

    commit = args.commit
    if commit is None:
        try:
            commit = subprocess.check_output(
                ["git", "rev-parse", "--short", "HEAD"], cwd=REPO_ROOT, text=True
            ).strip()
        except Exception:
            commit = "local"

    completion_date = args.date or date.today().strftime("%d %B %Y")

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Decorative double border
    margin = 70
    d.rectangle([margin, margin, W - margin, H - margin], outline=NAVY, width=10)
    d.rectangle([margin + 26, margin + 26, W - margin - 26, H - margin - 26], outline=GOLD, width=4)

    # Header: logo stacked above the centered college name block (no overlap)
    y = 120
    if LOGO_PATH.exists():
        logo = Image.open(LOGO_PATH).convert("RGBA")
        logo.thumbnail((150, 150))
        img.paste(logo, (int(W / 2 - logo.width / 2), y), logo)
        y += logo.height + 25

    f_college = font("PlayfairDisplay-Bold.ttf", 52)
    f_affil = font("EBGaramond-Regular.ttf", 28)
    f_dept = font("EBGaramond-Regular.ttf", 32)

    centered_text(d, y, "INDIRA COLLEGE OF ENGINEERING AND MANAGEMENT", f_college, NAVY)
    y += 78
    centered_text(d, y, "Approved by AICTE New Delhi, DTE (MS)  |  Affiliated to Savitribai Phule Pune University",
                   f_affil, DARK)
    y += 56
    centered_text(d, y, "Department of Artificial Intelligence & Data Science", f_dept, NAVY)

    y += 80
    d.line([(W / 2 - 500, y), (W / 2 + 500, y)], fill=GOLD, width=3)

    y += 90
    f_title = font("PlayfairDisplay-Bold.ttf", 108)
    centered_text(d, y, "Certificate of Completion", f_title, NAVY)
    y += 190

    f_body = font("EBGaramond-Regular.ttf", 44)
    f_body_i = font("EBGaramond-Italic.ttf", 40)
    centered_text(d, y, "This is to certify that", f_body_i, DARK)
    y += 110

    f_name = font("PlayfairDisplay-Bold.ttf", 90)
    centered_text(d, y, name, f_name, NAVY)
    y += 120
    d.line([(W / 2 - 420, y), (W / 2 + 420, y)], fill=GOLD, width=2)
    y += 80

    course_line1 = "has successfully completed the self-paced course"
    course_line2 = "“LaTeX Mastery — Academic Document Preparation”"
    centered_text(d, y, course_line1, f_body, DARK)
    y += 74
    f_course = font("PlayfairDisplay-Bold.ttf", 50)
    centered_text(d, y, course_line2, f_course, NAVY)
    y += 110

    detail = ("covering document structure, formatting, tables, figures, mathematical typesetting, "
              "bibliography management, and real ICEM document templates, and has completed all 12 "
              "verified assignments on Overleaf and GitHub.")
    f_detail = font("EBGaramond-Regular.ttf", 34)
    # wrap detail text manually across two lines centered
    words = detail.split()
    line1, line2 = [], []
    cur = line1
    running = ""
    for w_ in words:
        trial = (running + " " + w_).strip()
        bbox = d.textbbox((0, 0), trial, font=f_detail)
        if bbox[2] - bbox[0] > 2500 and cur is line1:
            line1 = running.split()
            cur = line2
            running = w_
        else:
            running = trial
    line2 = running.split()
    centered_text(d, y, " ".join(line1), f_detail, DARK)
    y += 52
    centered_text(d, y, " ".join(line2), f_detail, DARK)
    y += 130

    # Seal + signature block, positioned relative to where the text block
    # actually ended so spacing stays balanced regardless of name/text length
    sig_y = y + 300
    draw_seal(d, W - 560, sig_y - 40, 150)

    f_sig_name = font("EBGaramond-Regular.ttf", 38)
    f_sig_title = font("EBGaramond-Italic.ttf", 29)

    d.line([(280, sig_y), (900, sig_y)], fill=DARK, width=2)
    d.text((280, sig_y + 18), "Prof. Tushar Mahore", font=f_sig_name, fill=DARK)
    d.text((280, sig_y + 70), "Course Creator, Department of AI & Data Science", font=f_sig_title, fill=DARK)

    d.line([(1150, sig_y), (1650, sig_y)], fill=DARK, width=2)
    d.text((1150, sig_y + 18), completion_date, font=f_sig_name, fill=DARK)
    d.text((1150, sig_y + 70), "Date of Completion", font=f_sig_title, fill=DARK)

    # Verification footer
    f_verify = font("EBGaramond-Italic.ttf", 26)
    verify_text = f"Automatically issued on verified completion of all assignments  •  Verification ID: {commit}"
    centered_text(d, H - margin - 90, verify_text, f_verify, (100, 100, 100))
    repo_line = "github.com/mahoretushar/latex-mastery"
    centered_text(d, H - margin - 50, repo_line, f_verify, (100, 100, 100))

    OUT_DIR.mkdir(exist_ok=True)
    png_path = OUT_DIR / "certificate.png"
    pdf_path = OUT_DIR / "certificate.pdf"
    img.save(png_path)
    img.convert("RGB").save(pdf_path, "PDF", resolution=300.0)
    print(f"Wrote {png_path}")
    print(f"Wrote {pdf_path}")


if __name__ == "__main__":
    main()
