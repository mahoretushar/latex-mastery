# Module 11 — IEEE Conference Paper Template

**Goal:** use the actual format almost every engineering conference expects submissions in — useful for SIH-style submissions, student paper competitions, or writing up a capstone project as a paper.

## 1. A real IEEE class, not a lookalike

[`templates/04_IEEE_Conference_Paper_Template.tex`](../../templates/04_IEEE_Conference_Paper_Template.tex) uses `\documentclass[conference]{IEEEtran}` — the official class maintained by IEEE itself, bundled with every standard TeX installation including Overleaf. The two-column layout you see is entirely automatic; you never manually split text into columns.

## 2. Why the structure is fixed

Unlike a seminar report (where chapter choice is somewhat flexible), a conference paper's section structure is close to a convention every reviewer expects: Abstract, Keywords, Introduction, Related Work, Proposed Methodology, Experimental Setup, Results and Discussion, Conclusion, References. Deviating from this shape (for example, skipping Related Work entirely) reads as a red flag to reviewers, not a stylistic choice.

## 3. What reviewers actually check for, section by section

- **Introduction:** must explicitly state the paper's contribution — reviewers reject papers where this isn't clear by the end of the section.
- **Related Work:** must cite real, specific prior work with `\cite{}` — an empty or missing citation list here is one of the most common rejection reasons.
- **Results:** a results table plus a discussion paragraph are both expected; numbers with no interpretation read as incomplete. Being honest about where your method does NOT outperform a baseline strengthens a paper, it doesn't weaken it.

## Assignment

Open [`assignments/11-ieee-paper/solution.tex`](../../assignments/11-ieee-paper/solution.tex). Your task:

- Pick a real (or realistic mini-project) topic and set a real, specific paper title.
- Write a genuine Abstract (150-250 words) and Introduction that states your specific contribution.
- Add at least one real citation with `\cite{}` in the Related Work section, with a matching `\bibitem`.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** the paper-title placeholder must have been changed, the `abstract` and `IEEEkeywords` environments must be present, and at least one `\cite{...}` must be present.

---

**Previous:** [Module 10 — Seminar Report Template](../10-seminar-report/README.md) | **Next:** [Module 12 — Project Report Template](../12-project-report/README.md)
