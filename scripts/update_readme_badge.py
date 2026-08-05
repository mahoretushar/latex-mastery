#!/usr/bin/env python3
"""
Rewrites the auto-managed badge/certificate section of README.md between
the <!-- BADGE:START --> / <!-- BADGE:END --> markers. Run by the
verify-and-certify workflow after every push; safe to run locally too.

Usage: python3 scripts/update_readme_badge.py <completed> <total>
"""
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
README = REPO_ROOT / "README.md"

START = "<!-- BADGE:START -->"
END = "<!-- BADGE:END -->"


def build_block(completed: int, total: int) -> str:
    lines = [START, "", "![LaTeX Mastery progress](badge/status.svg)", ""]
    if completed >= total:
        lines += [
            "**Course complete!** Your certificate has been generated automatically:",
            "",
            "- 📄 Certificate (PDF): [`certificate/certificate.pdf`](certificate/certificate.pdf)",
            "- 🖼️ Certificate (image): [`certificate/certificate.png`](certificate/certificate.png)",
            "- 🏅 Shareable badge for LinkedIn: [`badge/completion_badge.png`](badge/completion_badge.png)",
            "",
            "Add the badge image to your LinkedIn profile under **Licenses & Certifications** "
            "(name: \"LaTeX Mastery\", issuing organization: \"Indira College of Engineering and "
            "Management\"), and link back to this repository as the credential URL.",
        ]
    else:
        lines += [
            f"**Progress: {completed} / {total} modules verified.** Keep going — your certificate "
            "and shareable badge are generated automatically the moment every assignment passes.",
        ]
    lines += ["", END]
    return "\n".join(lines)


def main():
    completed, total = int(sys.argv[1]), int(sys.argv[2])
    text = README.read_text(encoding="utf-8")

    if START not in text or END not in text:
        raise SystemExit(f"README.md is missing the {START} / {END} markers -- cannot update badge section.")

    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    new_block = build_block(completed, total)
    text = pattern.sub(new_block, text, count=1)
    README.write_text(text, encoding="utf-8")
    print(f"README badge section updated: {completed}/{total}")


if __name__ == "__main__":
    main()
