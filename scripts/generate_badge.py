#!/usr/bin/env python3
"""
Generates two badge artifacts:

1. badge/status.svg  -- a small shields.io-style badge embedded in the
   README, showing live progress (e.g. "4/12 modules" or "Complete").
   This is a plain hand-built SVG (no external network call needed at
   render time), so it always renders on GitHub regardless of any
   third-party badge service being up.

2. badge/completion_badge.png -- a shareable square badge image, meant
   to be uploaded as the image for a LinkedIn "Licenses & Certifications"
   entry once the course is complete. Only generated once all 12
   assignments pass.

Usage:
    python3 scripts/generate_badge.py --completed 5 --total 12
    python3 scripts/generate_badge.py --completed 12 --total 12   # issues the PNG badge too
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = REPO_ROOT / "assets" / "fonts"
OUT_DIR = REPO_ROOT / "badge"

NAVY = (21, 51, 89)
GOLD = (176, 141, 87)
GREEN = (34, 139, 87)
GREY = (110, 110, 110)


def font(name, size):
    return ImageFont.truetype(str(FONTS_DIR / name), size)


def make_status_svg(completed: int, total: int) -> str:
    complete = completed >= total
    label = "LaTeX Mastery"
    message = "complete" if complete else f"{completed}/{total} modules"
    color = "#22aa55" if complete else "#dfb317" if completed > 0 else "#9f9f9f"

    label_w = 100
    msg_w = max(70, 12 * len(message) + 20)
    total_w = label_w + msg_w
    h = 28

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{h}">
  <linearGradient id="s" x2="0" y2="100%">
    <stop offset="0" stop-color="#bbb" stop-opacity=".1"/>
    <stop offset="1" stop-opacity=".1"/>
  </linearGradient>
  <rect rx="4" width="{total_w}" height="{h}" fill="#555"/>
  <rect rx="4" x="{label_w}" width="{msg_w}" height="{h}" fill="{color}"/>
  <rect rx="4" width="{total_w}" height="{h}" fill="url(#s)"/>
  <g fill="#fff" text-anchor="middle" font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size="13">
    <text x="{label_w/2}" y="{h/2+4.5}">{label}</text>
    <text x="{label_w + msg_w/2}" y="{h/2+4.5}">{message}</text>
  </g>
</svg>'''


def make_completion_png():
    size = 1000
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    cx, cy, r = size // 2, int(size * 0.42), int(size * 0.36)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
    d.ellipse([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], outline=GOLD, width=10)
    d.ellipse([cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34], outline=(255, 255, 255, 90), width=2)

    f_top = font("EBGaramond-Regular.ttf", 44)
    f_big = font("PlayfairDisplay-Bold.ttf", 90)
    f_bottom = font("EBGaramond-Regular.ttf", 40)

    def centered(y, text, fnt, fill):
        bbox = d.textbbox((0, 0), text, font=fnt)
        w = bbox[2] - bbox[0]
        d.text((cx - w / 2, y), text, font=fnt, fill=fill)

    centered(cy - r + 90, "CERTIFIED", f_top, (255, 255, 255))
    centered(cy - 70, "LaTeX", f_big, GOLD)
    centered(cy + 40, "MASTERY", f_big, GOLD)
    centered(cy + r - 140, "ICEM · AI & DS", f_bottom, (230, 230, 230))

    # ribbon tails below the circle
    d.polygon([(cx - 90, cy + r - 20), (cx - 20, cy + r - 20),
               (cx - 55, cy + r + 220), (cx - 120, cy + r + 170)], fill=NAVY)
    d.polygon([(cx + 90, cy + r - 20), (cx + 20, cy + r - 20),
               (cx + 55, cy + r + 220), (cx + 120, cy + r + 170)], fill=NAVY)

    OUT_DIR.mkdir(exist_ok=True)
    out_path = OUT_DIR / "completion_badge.png"
    img.save(out_path)
    print(f"Wrote {out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--completed", type=int, required=True)
    ap.add_argument("--total", type=int, required=True)
    args = ap.parse_args()

    OUT_DIR.mkdir(exist_ok=True)
    svg = make_status_svg(args.completed, args.total)
    svg_path = OUT_DIR / "status.svg"
    svg_path.write_text(svg)
    print(f"Wrote {svg_path}")

    state_path = OUT_DIR / "status.json"
    state_path.write_text(json.dumps({"completed": args.completed, "total": args.total}, indent=2))

    if args.completed >= args.total:
        make_completion_png()


if __name__ == "__main__":
    main()
