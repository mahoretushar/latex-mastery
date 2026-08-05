#!/usr/bin/env python3
"""
Structural checker for LaTeX Mastery assignments.

This does NOT grade LaTeX quality or content correctness -- it verifies that
each assignment's .tex source actually uses the commands/environments that
module was about, and that the corresponding PDF was produced by the compile
step that runs before this script. This is an honest, lightweight check:
it proves "this assignment was attempted and uses the right tools," not
"this assignment is well-written." That distinction is intentional and is
explained to students in the main README.

Exit code 0 = every assignment passed every one of its checks.
Exit code 1 = at least one assignment is missing, didn't compile, or is
              missing a required element. Details are printed for each.
"""
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSIGNMENTS_DIR = REPO_ROOT / "assignments"

# Each rule is (human_label, regex). ALL regexes in a module's rule list
# must find at least one match in the .tex source for that module to pass.
RULES = {
    "01-document-basics": [
        (r"\documentclass{...}", r"\\documentclass(\[[^\]]*\])?\{[^}]+\}"),
        (r"\title{...}", r"\\title\{[^}]+\}"),
        (r"\author{...}", r"\\author\{[^}]+\}"),
        (r"\maketitle", r"\\maketitle"),
        (r"at least 2 \section{...}", r"(\\section\{[^}]+\}.*){2,}"),
    ],
    "02-text-formatting-and-lists": [
        (r"\textbf{...} (bold)", r"\\textbf\{[^}]+\}"),
        (r"\textit{...} or \emph{...} (italics)", r"\\(textit|emph)\{[^}]+\}"),
        (r"itemize environment", r"\\begin\{itemize\}"),
        (r"enumerate environment", r"\\begin\{enumerate\}"),
    ],
    "03-tables": [
        (r"tabular environment", r"\\begin\{tabular\}"),
        (r"at least one row with 2+ columns (an '&' separator)", r"[^\\]&"),
        (r"\hline or booktabs rule (\\toprule/\\midrule)", r"(\\hline|\\toprule|\\midrule)"),
    ],
    "04-figures-and-graphics": [
        (r"figure environment", r"\\begin\{figure\}"),
        (r"\includegraphics{...}", r"\\includegraphics(\[[^\]]*\])?\{[^}]+\}"),
        (r"\caption{...}", r"\\caption\{[^}]+\}"),
    ],
    "05-math-and-equations": [
        (r"inline math ($...$)", r"(?<!\$)\$[^$]+\$(?!\$)"),
        (r"equation or align environment", r"\\begin\{(equation|align)\*?\}"),
    ],
    "06-references-and-citations": [
        (r"\cite{...}", r"\\cite\{[^}]+\}"),
        (r"\bibliography{...} or \printbibliography", r"(\\bibliography\{[^}]+\}|\\printbibliography)"),
    ],
    "07-capstone-report": [
        (r"\tableofcontents", r"\\tableofcontents"),
        (r"at least 3 \section{...}", r"(\\section\{[^}]+\}.*){3,}"),
        (r"tabular environment", r"\\begin\{tabular\}"),
        (r"figure environment", r"\\begin\{figure\}"),
        (r"\cite{...}", r"\\cite\{[^}]+\}"),
    ],
}

# Placeholder text that ships in the blank scaffolds -- if this is still
# present, the student hasn't started, which we treat as "not attempted"
# rather than "failed" for friendlier messaging.
PLACEHOLDER_MARKER = "% TODO(student):"


def check_one(module_name: str) -> tuple[bool, list[str]]:
    tex_path = ASSIGNMENTS_DIR / module_name / "solution.tex"
    pdf_path = ASSIGNMENTS_DIR / module_name / "solution.pdf"
    messages = []

    if not tex_path.exists():
        return False, [f"solution.tex not found at {tex_path.relative_to(REPO_ROOT)}"]

    source = tex_path.read_text(encoding="utf-8", errors="replace")

    if not pdf_path.exists():
        messages.append(
            "solution.pdf was not produced -- the document did not compile. "
            "Check the 'Compile all assignments' step's log above for the LaTeX error."
        )
        return False, messages

    if PLACEHOLDER_MARKER in source and source.count("\n") < 40:
        messages.append("Looks unattempted (still contains the starter TODO marker and is very short).")
        return False, messages

    ok = True
    for label, pattern in RULES[module_name]:
        if not re.search(pattern, source, flags=re.DOTALL):
            ok = False
            messages.append(f"Missing required element: {label}")

    return ok, messages


def main() -> int:
    results = {}
    all_passed = True

    for module_name in RULES:
        passed, messages = check_one(module_name)
        results[module_name] = {"passed": passed, "messages": messages}
        all_passed = all_passed and passed

        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {module_name}")
        for m in messages:
            print(f"        - {m}")

    summary_path = REPO_ROOT / "scripts" / ".last_check_result.json"
    summary_path.write_text(json.dumps({
        "all_passed": all_passed,
        "results": results,
        "completed_count": sum(1 for r in results.values() if r["passed"]),
        "total_count": len(results),
    }, indent=2))

    print()
    completed = sum(1 for r in results.values() if r["passed"])
    print(f"Summary: {completed}/{len(results)} assignments passed.")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
