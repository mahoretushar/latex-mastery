# Module 12 — Project Report Template

**Goal:** write up something you actually designed and built, in the full multi-chapter format expected for a mini-project, BE/final-year project, or capstone. This is the last required module — complete it and your certificate and badge are generated automatically.

## 1. Project report vs. seminar report

This template extends Module 10's seminar report structure with everything a **built** system needs that a **studied** topic doesn't: a Declaration page (an academic-integrity statement, since originality matters more when you're claiming to have built something), a multi-author title page (for group projects), and three chapters with no seminar-report equivalent: System Design, Implementation, and Testing.

## 2. The three project-specific chapters

- **System Design** — architecture and data-flow/ER diagrams. Every design decision here should trace back to a requirement from the System Analysis chapter before it.
- **Implementation** — not a full source-code dump. Pick 2-3 genuinely non-trivial pieces (a core algorithm, a tricky integration) and explain *why* they're built that way, using the `lstlisting` environment for the snippet itself.
- **Testing** — a simple test-case table with real inputs, expected outputs, and pass/fail results is worth more here than a paragraph claiming "the system was tested thoroughly." [`templates/03_Project_Report_Template.tex`](../../templates/03_Project_Report_Template.tex) includes a ready-made `longtable` for exactly this.

## Assignment

Open [`assignments/12-project-report/solution.tex`](../../assignments/12-project-report/solution.tex). Your task:

- Pick a real project (a mini-project, lab assignment, or personal build you've actually done — reuse content from earlier modules if it fits) and set `\ProjectTitle` to it.
- Complete the Declaration page and write real content for the Introduction chapter (Problem Statement, Motivation, Objectives).
- Include at least one real code snippet in the Implementation chapter's `lstlisting` block.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** the `\ProjectTitle` placeholder value must have been changed, the Declaration and Introduction chapters must be present, and the Implementation chapter's `lstlisting` environment must be present.

---

## You're done — what happens next

Once this assignment passes (along with Modules 0–11), the GitHub Actions workflow will, on that same run:

1. Generate your **Certificate of Completion** as both `certificate/certificate.png` and `certificate/certificate.pdf`, with your name (from `student.json`), completion date, and a verification ID.
2. Generate a shareable **completion badge** at `badge/completion_badge.png` — sized and designed to be uploaded directly as a LinkedIn "Licenses & Certifications" image.
3. Update your README's progress badge to show the course as complete.

All three are committed straight into your repository automatically — refresh your GitHub repo page after the workflow finishes and they'll be there. See [Verifying a certificate](../../README.md#verifying-a-certificate) in the main README for how anyone can confirm it's genuine.

Congratulations — you now have a working, ICEM-branded document toolkit (practicals, reports, resumes, and a conference paper) and a public repository to show for it.

---

**Previous:** [Module 11 — IEEE Conference Paper Template](../11-ieee-paper/README.md)
