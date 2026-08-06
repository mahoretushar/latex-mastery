# LaTeX Mastery — Academic Document Preparation

A free, self-paced course that takes you from "never used LaTeX" to being able to typeset a professional academic report, resume, or research paper — with every assignment automatically verified by GitHub Actions, and a certificate + shareable badge issued the moment you finish.

Modules 1–7 build core LaTeX skills from first principles. Modules 8–12 apply those skills to real ICEM document templates — a practical/lab record, a resume, a seminar report, an IEEE conference paper, and a full project report — so you finish with a complete, reusable document toolkit, not just exercises.

<!-- BADGE:START -->

![LaTeX Mastery progress](badge/status.svg)

**Progress: 0 / 12 modules verified.** Keep going — your certificate and shareable badge are generated automatically the moment every assignment passes.

<!-- BADGE:END -->

Created by **Prof. Tushar Mahore**, Department of Artificial Intelligence & Data Science, Indira College of Engineering and Management.

---

## How this course works

1. **You write LaTeX in [Overleaf](https://www.overleaf.com)** — a free, browser-based LaTeX editor. No software to install.
2. **You submit by copying your finished `.tex` file into this repository** (in your own copy of it — see setup below) and pushing to GitHub.
3. **GitHub Actions automatically compiles and checks your work** the moment you push — the exact same way real software teams verify code before it ships. You'll see a ✅ or ❌ on your commit within about a minute.
4. **Once all 12 assignments pass, a Certificate of Completion and a shareable badge are generated for you automatically** and committed straight into your repository. Nobody has to grade anything by hand, and there's no waiting.

This isn't just "learn LaTeX" — by finishing this course you will also have a real, public GitHub repository showing a working CI/CD pipeline, which is a genuinely useful thing to be able to point to on a resume or in an interview, on top of the LaTeX skill itself.

## One-time setup (10 minutes)

1. **Get this repository into your own GitHub account.** Click **Use this template** at the top of this repo's GitHub page → **Create a new repository** → owned by your own account. (If you don't see "Use this template," click **Fork** instead — either way, you end up with your own copy.)
2. **Enable GitHub Actions on your copy.** Go to the **Actions** tab of your new repository and click the button to enable workflows (GitHub disables them by default on new copies, as a safety measure).
3. **Edit `student.json`** in your repository and replace `"Your Full Name"` with your actual full name, exactly as you want it to appear on your certificate. Commit this change.
4. **Create a free account at [overleaf.com](https://www.overleaf.com)** if you don't already have one.
5. You're ready. Start with [Module 0 — Getting Started with Overleaf](modules/00-overleaf-setup/README.md).

## Course outline

| # | Module | You will learn | Assignment |
|---|---|---|---|
| 0 | [Getting Started with Overleaf](modules/00-overleaf-setup/README.md) | Creating a project, compiling, the Overleaf interface | — (orientation only) |
| 1 | [Document Basics & Structure](modules/01-document-basics/README.md) | `\documentclass`, preamble, title/author, sections | ✅ Required |
| 2 | [Text Formatting & Lists](modules/02-text-formatting-and-lists/README.md) | Bold/italic, `itemize`, `enumerate`, `description` | ✅ Required |
| 3 | [Tables](modules/03-tables/README.md) | `tabular`, alignment, professional table style | ✅ Required |
| 4 | [Figures & Graphics](modules/04-figures-and-graphics/README.md) | `\includegraphics`, captions, positioning, referencing | ✅ Required |
| 5 | [Math & Equations](modules/05-math-and-equations/README.md) | Inline/display math, `align`, symbols, numbering | ✅ Required |
| 6 | [References & Citations](modules/06-references-and-citations/README.md) | BibTeX, `\cite`, building a bibliography | ✅ Required |
| 7 | [Capstone: A Professional Report](modules/07-capstone-report/README.md) | Combining everything into one real document (report or resume) | ✅ Required |
| 8 | [Practical / Lab Record Template](modules/08-practical-record/README.md) | Using a real, subject-agnostic ICEM practical/lab record template | ✅ Required |
| 9 | [Resume / CV Templates](modules/09-resume-cv/README.md) | 5 professional resume styles, incl. the real `moderncv` class | ✅ Required |
| 10 | [Seminar Report Template](modules/10-seminar-report/README.md) | Multi-chapter reports, roman-then-arabic page numbering | ✅ Required |
| 11 | [IEEE Conference Paper Template](modules/11-ieee-paper/README.md) | The real two-column `IEEEtran` format used by IEEE conferences | ✅ Required |
| 12 | [Project Report Template](modules/12-project-report/README.md) | Full BE/mini-project report: design, implementation, testing | ✅ Required |

Work through the modules in order — each one briefly builds on the last. Each module folder has a full tutorial with explained examples; each assignment folder has a starter `.tex` file with `TODO` markers (Modules 1–7) or a ready-to-fill template with an "EDIT THESE" block (Modules 8–12) showing exactly what to fill in.

## Templates

[`templates/`](templates/) has the 9 ICEM document templates used in Modules 8–12, ready to copy into your own Overleaf project any time — a practical/lab record, a seminar report, a project report, an IEEE conference paper, and 5 resume/CV styles in [`templates/resumes/`](templates/resumes/). You don't need to wait until you reach those modules to use them.

## Submitting an assignment

1. Open the relevant file in Overleaf (or write it there from scratch) and get it compiling with no errors.
2. Copy the **entire contents** of your `.tex` file.
3. In your GitHub repository, open `assignments/<module-name>/solution.tex`, replace its contents with yours, and commit + push directly on GitHub (or via Git on your own machine, if you're comfortable with that).
4. Go to the **Actions** tab of your repository and watch the workflow run. It will:
   - Compile every assignment you've submitted so far
   - Check that each one actually uses the commands/environments that module was about
   - Update your progress badge at the top of this README
   - If everything passes, generate `certificate/certificate.pdf` and `badge/completion_badge.png` right there in your repo

If a check fails, click into the failed workflow run → the **"Run structural checks"** step tells you exactly which required element is missing from which assignment.

> [!NOTE]
> The automated check confirms you *used the right LaTeX tools correctly enough to compile* — it does not grade writing quality, content accuracy, or design taste. That part is on you, and it's worth doing well: this repository, once complete, is something you can genuinely show off.

## What "automated" actually means here (read this if you're curious)

This repo ships with a working [GitHub Actions](https://docs.github.com/actions) workflow at [`.github/workflows/verify-and-certify.yml`](.github/workflows/verify-and-certify.yml). On every push it:

1. Compiles all 12 `assignments/*/solution.tex` files using [`xu-cheng/latex-action`](https://github.com/xu-cheng/latex-action) (a real TeXLive environment running inside GitHub's own servers — the same engine Overleaf itself uses under the hood).
2. Runs [`scripts/check_assignments.py`](scripts/check_assignments.py), which inspects the LaTeX source of each assignment against a small set of required elements for that module.
3. Runs [`scripts/generate_badge.py`](scripts/generate_badge.py) to update your progress badge, and — once everything passes — [`scripts/generate_certificate.py`](scripts/generate_certificate.py) to render your certificate (built with [Pillow](https://python-pillow.org/), no LaTeX needed for the certificate itself).
4. Commits the generated files straight back into your repository using [`stefanzweifel/git-auto-commit-action`](https://github.com/stefanzweifel/git-auto-commit-action).

Nothing here is hidden or "magic" — every one of these files is readable, and reading them is itself a small, genuine lesson in how real CI/CD pipelines are put together.

## Verifying a certificate

Every certificate has a **Verification ID** printed at the bottom — this is the short Git commit hash that was checked out when the certificate was generated. Anyone can confirm a certificate is genuine by visiting `github.com/<username>/latex-mastery/commit/<verification-id>` and confirming the workflow run attached to that commit shows a passing "Verify Assignments and Issue Certificate" check.

## License

Course content is provided under the MIT License (see [`LICENSE`](LICENSE)) — you're free to use, adapt, and share it.
