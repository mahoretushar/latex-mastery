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

# Each rule is (human_label, regex) or (human_label, regex, mode). Mode
# defaults to "present" (the regex must find at least one match) but can be
# "absent" (the regex must NOT match -- used by modules 08-12, where the
# starter file is already a complete, compiling template rather than a
# blank scaffold, so "attempted" means the placeholder title/name lines
# have been edited away, not that some new command was added).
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
    # Modules 08-12 use the 9 ICEM document templates instead of a blank
    # scaffold (they're already complete, compiling documents on their own).
    # So "attempted" here means something different: the placeholder title/
    # name at the top must have been replaced with real content, which is
    # why these rule lists mix "present" checks (the required structural
    # element from the template must still be there) with "absent" checks
    # (the exact placeholder line must be GONE, 3-tuple with mode="absent").
    "08-practical-record": [
        (r"\SubjectName placeholder replaced", r"\\newcommand\{\\SubjectName\}\{Subject Name\}", "absent"),
        (r"\StudentName placeholder replaced", r"\\newcommand\{\\StudentName\}\{Student Full Name\}", "absent"),
        (r"at least one practical section (\section*{Practical No. ...})", r"\\section\*\{Practical No\."),
        (r"syntax-highlighted program (lstlisting environment)", r"\\begin\{lstlisting\}"),
        (r"an output box (outputbox environment)", r"\\begin\{outputbox\}"),
    ],
    "09-resume-cv": [
        (r"\FullName placeholder replaced", r"\\newcommand\{\\FullName\}\{Student Full Name\}", "absent"),
        (r"Education section present", r"\\section\*?\{Education\}"),
        (r"at least one itemize list (e.g. project/experience bullets)", r"\\begin\{itemize\}"),
    ],
    "10-seminar-report": [
        (r"\SeminarTitle placeholder replaced", r"\\newcommand\{\\SeminarTitle\}\{Title of Your Seminar Topic\}", "absent"),
        (r"\tableofcontents", r"\\tableofcontents"),
        (r"Introduction chapter present", r"\\chapter\{Introduction\}"),
        (r"bibliography present", r"\\begin\{thebibliography\}"),
    ],
    "11-ieee-paper": [
        (r"paper title placeholder replaced", r"\\title\{Title of Your Paper: Be Specific, Not Generic\}", "absent"),
        (r"abstract environment", r"\\begin\{abstract\}"),
        (r"IEEEkeywords environment", r"\\begin\{IEEEkeywords\}"),
        (r"at least one \cite{...}", r"\\cite\{[^}]+\}"),
    ],
    "12-project-report": [
        (r"\ProjectTitle placeholder replaced", r"\\newcommand\{\\ProjectTitle\}\{Title of Your Project\}", "absent"),
        (r"Declaration chapter present", r"\\chapter\*\{Declaration\}"),
        (r"Introduction chapter present", r"\\chapter\{Introduction\}"),
        (r"an implementation code listing (lstlisting environment)", r"\\begin\{lstlisting\}"),
    ],
}

# Every module 1-7 scaffold uses "TODO" (in "% TODO(student):" comments,
# or -- for module 7's capstone skeleton -- inline in placeholder titles,
# section headings, and table/figure captions) to mark what the student
# must replace. Modules 8-12 use the ICEM templates' own "EDIT THESE" block
# and default placeholder values instead, and never contain the word TODO
# at all, so this check is a no-op for them and doesn't false-positive.
#
# NOTE: this used to be a narrower check (exact "% TODO(student):" marker
# AND file under 40 lines) that missed module 7's capstone scaffold, whose
# TODOs are inline rather than comment-only and whose skeleton is long
# enough (67 lines) to clear the old length threshold. That scaffold
# already contains every structural element the RULES below look for
# (\tableofcontents, 3 sections, a table, a figure, and even a literal
# \cite{overleaf2026} in its own instructions), so an entirely untouched
# submission passed every check. Matching on the word TODO anywhere in the
# source closes that gap for every module at once.
PLACEHOLDER_WORD = "TODO"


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

    todo_count = source.count(PLACEHOLDER_WORD)
    if todo_count > 0:
        messages.append(
            f"Still contains {todo_count} 'TODO' placeholder(s) in the source -- "
            "replace every one with your own real content before this will pass."
        )
        return False, messages

    ok = True
    for rule in RULES[module_name]:
        label, pattern, mode = (*rule, "present") if len(rule) == 2 else rule
        found = re.search(pattern, source, flags=re.DOTALL) is not None
        if mode == "present" and not found:
            ok = False
            messages.append(f"Missing required element: {label}")
        elif mode == "absent" and found:
            ok = False
            messages.append(f"Still using the starter placeholder -- please edit: {label}")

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
