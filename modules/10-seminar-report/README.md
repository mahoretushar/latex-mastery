# Module 10 — Seminar Report Template

**Goal:** structure a multi-chapter academic report correctly, and understand *why* each section exists, not just how to fill it in.

## 1. Seminar report vs. project report

A seminar report is for a topic you **studied and presented** — as distinct from Module 12's project report, which is for something you **designed and built**. If you're not sure which applies, ask: did you write code/build a system, or did you research and explain an existing topic? The former is a project report; the latter is this one.

## 2. Why this template uses the `report` class, not `article`

[`templates/02_Seminar_Report_Template.tex`](../../templates/02_Seminar_Report_Template.tex) uses `\documentclass{report}` instead of `article`, because it needs `\chapter{...}` — a heading level above `\section` that `article` doesn't have. Notice also the page numbering: front matter (Certificate, Acknowledgement, Abstract, Table of Contents) uses roman numerals (i, ii, iii...), and it switches to arabic numerals (1, 2, 3...) starting from Chapter 1 — the standard convention for formal academic reports.

## 3. Read the WHY comments

Every chapter in the template has a comment block explaining what belongs there and why examiners specifically look for it — for example, the Literature Review chapter's comment explains that it needs to end with a "gap" paragraph that motivates your own topic choice, not just summarise sources. Read these before deleting them; they're the actual answer to "what makes a good report."

## Assignment

Open [`assignments/10-seminar-report/solution.tex`](../../assignments/10-seminar-report/solution.tex). Your task:

- Pick a real topic (anything technical you're genuinely interested in) and set `\SeminarTitle` to it.
- Write real content for at least the Introduction chapter (Background, Motivation, Objectives) — 1-2 pages is enough for this assignment; you don't need to complete every chapter.
- Add at least one real reference in the bibliography at the end.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** the `\SeminarTitle` placeholder value must have been changed, `\tableofcontents` and the Introduction chapter must be present, and the bibliography environment must be present.

---

**Previous:** [Module 9 — Resume / CV Templates](../09-resume-cv/README.md) | **Next:** [Module 11 — IEEE Conference Paper Template](../11-ieee-paper/README.md)
