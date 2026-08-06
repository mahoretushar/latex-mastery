# Module 9 — Resume / CV Templates

**Goal:** produce a genuinely professional, LaTeX-typeset resume — one of the most useful documents you will build in this entire course, since you'll actually use it.

## 1. Five styles, one skill

[`templates/resumes/`](../../templates/resumes/) has five distinct, professional resume styles. They're not five versions of the same design — pick whichever fits the opportunity:

| File | Style | Best for |
|---|---|---|
| `Resume_1_ATS_Friendly.tex` | Single column, plain, no colour/tables/icons | Campus placements, first internships, any ATS-scanned application |
| `Resume_2_Modern_Sidebar.tex` | Coloured sidebar + main content column | Design/tech-forward roles |
| `Resume_3_Classic_ModernCV.tex` | Traditional `moderncv` "classic" style | Corporate, finance, government/PSU applications |
| `Resume_4_TwoColumn_Dense.tex` | Two-column, page-break-safe (`paracol`) | A lot of relevant content, still one page |
| `Resume_5_Academic_CV.tex` | Publications/Research/Teaching sections | MS/PhD applications, research internships |

**Why the ATS-friendly one is usually the safest default:** many companies scan resumes with Applicant Tracking System software before a human ever reads them. Multi-column layouts, text-in-tables, and icons sometimes get scrambled or silently dropped by that software. A single-column, plain-text-heavy resume is the safest choice when you don't know how an application will be processed.

## 2. What's genuinely different about `Resume_3_Classic_ModernCV.tex`

It uses the real `moderncv` document class instead of a hand-built layout — a well-known, widely-used LaTeX CV package. You'll see `\cventry{...}` and `\cvitem{...}` commands instead of plain `\section`/`itemize` — these are `moderncv`'s own commands for structured entries, and they're what gives it that recognisable, authentic "banking style" look.

## Assignment

Open [`assignments/09-resume-cv/solution.tex`](../../assignments/09-resume-cv/solution.tex) — a copy of the ATS-friendly template. Your task:

- Fill in your real name, contact details, education, and at least one real project or experience entry, with genuine content (not placeholder text).
- Feel free to look at the other four styles in `templates/resumes/` for inspiration, or build one of those instead for your own use — but submit the ATS-friendly version here so the automated check has one consistent file to look at.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** the `\FullName` placeholder value must have been changed, an `Education` section must be present, and at least one `itemize` list (for your projects/experience bullets) must be present.

---

**Previous:** [Module 8 — Practical / Lab Record Template](../08-practical-record/README.md) | **Next:** [Module 10 — Seminar Report Template](../10-seminar-report/README.md)
