# Module 2 — Text Formatting & Lists

**Goal:** control basic text emphasis and build both bulleted and numbered lists — the two most-used formatting tools in any real document.

## 1. Bold and italic

```latex
\textbf{This text is bold.}
\textit{This text is italic.}
\emph{This text is emphasized.}
```

`\textit{...}` and `\emph{...}` look identical most of the time, but they're not quite the same thing: `\emph` is *semantic* emphasis — if you nest an `\emph` inside another `\emph`, LaTeX is smart enough to flip it back to upright text, because "emphasizing an emphasis" doesn't mean "double italic." `\textit` always just means italic, full stop. For simple one-off italics either works fine; `\emph` is the more correct choice when you're genuinely stressing a word in a sentence.

You can combine them:

```latex
\textbf{\textit{Bold and italic together.}}
```

A common mistake: forgetting the closing `}`. LaTeX will usually still compile but silently apply the formatting to *everything after it* until it finds a `}` — always double check the PDF preview after adding formatting, not just that it compiled.

## 2. Bullet lists — `itemize`

```latex
\begin{itemize}
    \item First point
    \item Second point
    \item Third point
\end{itemize}
```

Each `\item` gets its own bullet automatically. Notice the pattern: `itemize` is an *environment* (opened with `\begin`, closed with `\end`), just like `document` from Module 1 — you'll see this same `\begin{X}...\end{X}` shape constantly for the rest of the course (tables, figures, equations all follow it).

## 3. Numbered lists — `enumerate`

Identical syntax, different environment name:

```latex
\begin{enumerate}
    \item First step
    \item Second step
    \item Third step
\end{enumerate}
```

LaTeX numbers these `1.`, `2.`, `3.` automatically — reorder or add an `\item` and the numbers update on next compile, same automatic-renumbering benefit you saw with `\section` in Module 1.

## 4. Nesting lists

You can put a list inside a list item — useful for sub-points:

```latex
\begin{enumerate}
    \item Preheat the oven
    \item Prepare the batter
    \begin{itemize}
        \item Mix dry ingredients
        \item Mix wet ingredients
        \item Combine
    \end{itemize}
    \item Bake for 25 minutes
\end{enumerate}
```

LaTeX automatically switches to a different bullet/numbering style at each nesting depth, so nested lists stay visually distinguishable without you doing anything.

## 5. A third, less common list type — `description`

Worth knowing exists even though this assignment doesn't require it: `description` lists let you define terms with `\item[Term]`:

```latex
\begin{description}
    \item[LaTeX] A typesetting system based on plain-text source.
    \item[Overleaf] A browser-based LaTeX editor.
\end{description}
```

---

## Assignment

Open [`assignments/02-text-formatting-and-lists/solution.tex`](../../assignments/02-text-formatting-and-lists/solution.tex). Your task:

- Write a real paragraph (replacing the placeholder sentence) that uses **both** `\textbf{...}` and `\textit{...}` (or `\emph{...}`) at least once each, on real content — not just the word "bold" in bold.
- Fill in the `itemize` list with three real bullet points of your choice.
- Fill in the `enumerate` list with three real numbered steps of your choice (e.g. steps in a process you know).
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** at least one `\textbf{...}`, at least one `\textit{...}` or `\emph{...}`, a non-empty `itemize` environment, and a non-empty `enumerate` environment.

---

**Next:** [Module 3 — Tables](../03-tables/README.md)
