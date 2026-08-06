# Module 8 — Practical / Lab Record Template

**Goal:** use a real, ready-made ICEM document — a subject-agnostic practical/lab record — well enough to submit an actual practical file for any subject.

Modules 0–7 taught you LaTeX from first principles. Starting here, you apply that knowledge to genuine ICEM templates instead of building documents from scratch — the template does the structural work, you provide the content.

## 1. What this template is

[`templates/01_Practical_Record_Template.tex`](../../templates/01_Practical_Record_Template.tex) is a complete, subject-agnostic practical record: a title page, a subject-specific certificate page, an Index/List-of-Practicals table (with CO mapping, useful as NBA evidence), and a repeatable block per practical (Aim, Objective, Task/Problem Statement, syntax-highlighted Program, and an Output screenshot box).

It already compiles as-is — open it and build it once before changing anything, just to see the shape of the finished document.

## 2. The customization pattern

Every ICEM template in this course (Modules 8–12) follows the same pattern: an **"EDIT THESE"** block near the top of the file defines a handful of `\newcommand{...}{...}` macros — your name, subject, college details — that are reused throughout the document. Change the value once, and it updates everywhere it's used.

```latex
\newcommand{\SubjectName}{Subject Name}     % <- change this
\newcommand{\StudentName}{Student Full Name} % <- and this
```

For this template specifically, `\PracticalNo` is special: it's re-defined with `\renewcommand{\PracticalNo}{2}` right before each new practical's block, because it drives the header text (subject name on the left, practical number on the right) and needs to change per practical, not just once at the top.

## 3. Adding more than one practical

To add a second practical, copy everything between the `%=== COPY FROM HERE ===` and `%=== COPY UNTIL HERE ===` comments near the end of the file, paste it just above `\end{document}`, and update `\renewcommand{\PracticalNo}{...}` in the new copy.

## Assignment

Open [`assignments/08-practical-record/solution.tex`](../../assignments/08-practical-record/solution.tex) (a copy of the template above). Your task:

- Replace the placeholder values in the "EDIT THESE" block with real details (subject, your name, roll number, class).
- Write **one complete practical**: a real Aim, Objective, Task, a genuine short program in the `lstlisting` block, and a real screenshot (or a clearly-labelled placeholder if you don't have one yet) in the Output box.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** the `\SubjectName` and `\StudentName` placeholder values must have been changed away from their defaults, and the template's structural elements (a `Practical No.` section, the `lstlisting` environment, the `outputbox` environment) must still be present.

---

**Previous:** [Module 7 — Capstone: A Professional Report](../07-capstone-report/README.md) | **Next:** [Module 9 — Resume / CV Templates](../09-resume-cv/README.md)
