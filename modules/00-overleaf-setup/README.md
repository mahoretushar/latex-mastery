# Module 0 — Getting Started with Overleaf

**Goal:** get comfortable creating, editing, and compiling a LaTeX document in Overleaf before you touch anything that's graded.

There is no assignment for this module — it's pure orientation. Take 15 minutes here and Module 1 will go much faster.

---

## 1. What LaTeX actually is

LaTeX is not a word processor like Word or Google Docs. You don't click buttons to make text bold or insert a table — you **write plain-text source code** that describes the structure and content of your document, and a *compiler* turns that source into a finished PDF.

```latex
\documentclass{article}
\begin{document}
Hello, world!
\end{document}
```

That's a complete, valid LaTeX document. Three things to notice immediately, because they apply to every file you'll ever write in this course:

- Commands start with a backslash: `\documentclass`, `\begin`, `\end`.
- Commands that wrap content use `\begin{...}` ... `\end{...}` pairs — these are called **environments**. `document` is an environment; you'll meet several more (`itemize`, `table`, `figure`, `equation`...) over the next few modules.
- Everything between `\begin{document}` and `\end{document}` is what actually gets typeset. Everything *before* `\begin{document}` is called the **preamble** — it's where you declare settings and load extra features (via `\usepackage{...}`), not content.

Why bother with this instead of a normal word processor? Two reasons that matter in the real world: LaTeX documents look **consistently professional** with zero manual fiddling (correct spacing, hyphenation, numbering, cross-references — it's all automatic), and because it's plain text, it works beautifully with **version control** (Git/GitHub) — which is exactly what this course uses to check your work. Academic papers, theses, and most computer science conference proceedings are typeset in LaTeX for these reasons.

## 2. Create your first Overleaf project

1. Go to [overleaf.com](https://www.overleaf.com) and sign in (create a free account if you haven't already).
2. Click **New Project → Blank Project**. Give it a name, e.g. `latex-mastery-practice`.
3. You'll see a two-pane editor: your `.tex` source on the left, a live PDF preview on the right.
4. Delete the placeholder content and paste in the "Hello, world!" example above.
5. Click **Recompile** (top of the preview pane). Within a few seconds you should see a one-line PDF appear on the right.

That green **Recompile** button (and the little spinner next to it) is your entire feedback loop for this whole course: **edit source → recompile → look at the PDF → repeat.** Get used to hitting it constantly — every few lines, not just at the end.

## 3. Deliberately break it (this is the most useful five minutes in this module)

Delete the final `\end{document}` line and click Recompile.

You'll get a red error indicator and a log message, something like:

```
! LaTeX Error: \begin{document} ... \end{document} — file ended while scanning use of ...
```

LaTeX error messages are notoriously unfriendly, but they follow a pattern worth learning now: they tell you **what kind of thing is missing or mismatched**, and usually **roughly which line**. Reading the first line of an error (not the whole wall of red text) is enough 90% of the time. Common beginner errors you will absolutely hit in the next few modules:

| Error mentions... | Usually means... |
|---|---|
| `Undefined control sequence` | You misspelled a command name, or forgot `\usepackage{...}` for a command that needs a package |
| `Missing $ inserted` | You used a math symbol (like `_`, `^`, or `\alpha`) outside math mode — wrap it in `$...$` |
| `Runaway argument` | You forgot a closing `}` somewhere above |
| `\begin{...} ended by \end{...}` | Your `\begin{X}` and `\end{Y}` names don't match, or are nested wrong |
| `File not found` | You referenced an image/file whose name doesn't exactly match what you uploaded (check spelling and case) |

Put your `\end{document}` back and confirm it compiles clean again.

## 4. Uploading files (you'll need this from Module 4 onward)

In the Overleaf file panel (left sidebar), click the **upload** icon to add images or other files into your project. The filename you upload with is exactly what you reference in `\includegraphics{filename.png}` — get the name and extension exactly right, including case (`Figure.PNG` and `figure.png` are different files as far as LaTeX is concerned).

## 5. How this connects to GitHub (read this before Module 1)

Overleaf is where you'll **write and test** every assignment — you get instant visual feedback there, which GitHub Actions doesn't give you. Once an assignment compiles cleanly and looks right in Overleaf, you **copy the finished `.tex` source** into the matching `assignments/<module>/solution.tex` file in your GitHub repository and push. That's when the automated checker and certificate pipeline actually run. Full details are in the main [README](../../README.md#submitting-an-assignment).

---

**Next:** [Module 1 — Document Basics & Structure](../01-document-basics/README.md)
