# Module 5 — Math & Equations

**Goal:** typeset inline and display mathematics cleanly — the single feature that made LaTeX the default choice across essentially all of STEM academia.

## 1. Loading the package

```latex
\usepackage{amsmath}
```

Core LaTeX can do basic math, but `amsmath` (from the American Mathematical Society) adds the environments you actually want — `align`, better spacing, more symbols. Load it every time you expect to write more than a trivial formula. (Already present in the assignment scaffold.)

## 2. Inline math

Wrap any math expression in single dollar signs to typeset it inline, flowing within a sentence:

```latex
The area of a circle is $A = \pi r^2$, and Einstein's famous relation is $E = mc^2$.
```

This is the #1 fix for the `Missing $ inserted` error you saw flagged back in Module 0 — special math characters like `^` (superscript), `_` (subscript), and Greek letters (`\pi`, `\alpha`, `\theta`, ...) only work *inside* `$...$` (or a display environment below). Writing `r^2` outside math mode is an error, not a typo LaTeX silently fixes.

Common inline math building blocks:

| You write | You get |
|---|---|
| `x^2` | superscript |
| `x_i` | subscript |
| `\frac{a}{b}` | a fraction |
| `\sqrt{x}` | a square root |
| `\pi`, `\alpha`, `\theta`, `\sum`, `\infty` | common symbols |

## 3. Display math — the `equation` environment

For a formula important enough to sit on its own line, centered, and **automatically numbered**, use `equation`:

```latex
\begin{equation}
    \label{eq:line}
    y = mx + c
\end{equation}
```

This renders as a centered equation with a number like "(1)" beside it. Exactly like figures and tables in the previous two modules, pair it with `\label{...}` so you can reference it by number elsewhere:

```latex
Equation~\eqref{eq:line} describes a straight line with slope $m$.
```

`\eqref{...}` is the equation-specific version of `\ref{...}` — it automatically wraps the number in parentheses, matching how equations are conventionally cited in text.

## 4. Multi-step derivations — the `align` environment

When you need several related equations lined up (e.g. a step-by-step derivation), `align` (from `amsmath`) lets you control exactly where each line lines up using `&`:

```latex
\begin{align}
    (a+b)^2 &= a^2 + 2ab + b^2 \\
    &= a^2 + b^2 + 2ab
\end{align}
```

The `&` marks the alignment point (here, right before the `=` sign on both lines) — every line's `&` lines up vertically, which is exactly what makes a multi-step derivation readable instead of a wall of loose expressions. Each line gets its own equation number by default; add `\nonumber` at the end of a line (before the `\\`) to suppress the number on that one line if you don't need it.

## 5. Quick reference: common Greek letters and symbols

```latex
\alpha \beta \gamma \delta \theta \lambda \mu \pi \sigma \phi \omega
\leq \geq \neq \approx \infty \sum \int \partial \nabla
```

You don't need to memorize these — just know they exist and only work inside math mode.

---

## Assignment

Open [`assignments/05-math-and-equations/solution.tex`](../../assignments/05-math-and-equations/solution.tex). Your task:

- Write a sentence containing at least one real **inline** math expression (e.g. `$E = mc^2$`, or a formula relevant to your own field).
- Replace the placeholder `equation` environment with a real, numbered display equation, and **reference it by number** in a sentence using `\eqref{...}` (or `\ref{...}`) — same labeling pattern as Module 4.
- Optional but recommended for genuine practice: try an `align` environment for a short 2–3 step derivation.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** at least one inline `$...$` expression, and at least one `equation` or `align` environment.

---

**Next:** [Module 6 — References & Citations](../06-references-and-citations/README.md)
