# Module 4 — Figures & Graphics

**Goal:** insert, size, caption, and cross-reference images — plus understand LaTeX's automatic numbering-and-referencing system, which is one of its most genuinely powerful features.

## 1. Loading the package

Image support isn't built into core LaTeX — it comes from the `graphicx` package, which you load once in the preamble:

```latex
\usepackage{graphicx}
```

(This is already present in the assignment scaffold.)

## 2. The `figure` environment

Just like tables (Module 3), images are wrapped in a floating environment — `figure` — that adds captioning, numbering, and sensible positioning:

```latex
\begin{figure}[h]
    \centering
    \includegraphics[width=0.5\textwidth]{sample-figure.png}
    \caption{A sample figure}
    \label{fig:my-figure}
\end{figure}
```

- **`\includegraphics[width=0.5\textwidth]{sample-figure.png}`** — inserts the image. `width=0.5\textwidth` sizes it to half the text width, which scales correctly regardless of paper size or margins — always prefer this relative sizing over a fixed measurement like `width=8cm`, since a fixed size can end up too large or small depending on the document.
- **The filename must match exactly** what you uploaded to your Overleaf project (or committed to your assignment folder), including case and extension. This is the single most common error in this module — `Figure.PNG` uploaded but `figure.png` referenced will fail with `File not found`.
- **`\caption{...}`** and **`\label{...}`** — covered next.

## 3. Captions and cross-referencing — the real payoff

`\caption{...}` gives your figure a numbered caption ("Figure 1: ..."). `\label{fig:my-figure}` attaches an internal name to that number so you can refer to it *by number, automatically*, elsewhere in your text:

```latex
As shown in Figure~\ref{fig:my-figure}, the results follow a clear trend.
```

`\ref{fig:my-figure}` is replaced at compile time with whatever number that figure actually ended up as. This is the payoff: if you later add another figure earlier in the document and Figure 1 becomes Figure 2, **every `\ref` to it updates automatically** on your next compile — you never manually renumber a cross-reference again. This exact same `\label`/`\ref` pattern works for tables, sections, and (in Module 5) equations too.

Two small conventions worth adopting now, used throughout this course's own source: prefix labels by type (`fig:...` for figures, `tab:...` for tables, `eq:...` for equations, `sec:...` for sections) so labels stay unambiguous in a longer document, and use `~` (a non-breaking space) between "Figure" and `\ref{...}` — it stops LaTeX from ever splitting "Figure" and its number across a line break.

## 4. A note on placement hints

The `[h]` after `\begin{figure}` means "prefer **h**ere." LaTeX treats figures/tables as floating content and may still shift one to the top or bottom of a page, or the next page, if fitting it exactly where you wrote it would leave awkward whitespace. This is normal and expected — don't fight it for a short assignment; it matters more in longer, multi-page documents like your Module 7 capstone.

---

## Assignment

Open [`assignments/04-figures-and-graphics/solution.tex`](../../assignments/04-figures-and-graphics/solution.tex). A placeholder image (`sample-figure.png`) is already sitting in that folder so the scaffold compiles immediately — read this module fully, then:

- Replace `sample-figure.png` with an image of your own — upload it into the same assignment folder (in Overleaf, and again in your GitHub repo folder when you submit) — and update the `\includegraphics{...}` filename to match.
- Write a real, descriptive `\caption{...}` (not "TODO: caption").
- Keep the `\label{fig:my-figure}` (or rename it, your choice) and **reference your figure by number** somewhere in a sentence using `\ref{...}`, e.g. `"As shown in Figure~\ref{fig:my-figure}, ..."`.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** a `figure` environment containing `\includegraphics{...}` and a `\caption{...}`.

---

**Next:** [Module 5 — Math & Equations](../05-math-and-equations/README.md)
