# Module 3 — Tables

**Goal:** build clean, properly aligned tables — one of the areas where LaTeX's structured syntax pays off most obviously compared to fighting a word processor's table tool.

## 1. The `tabular` environment

Tables live inside a `tabular` environment, which itself is usually wrapped in a `table` environment (more on why below):

```latex
\begin{table}[h]
    \centering
    \begin{tabular}{|l|l|l|}
        \hline
        \textbf{Day} & \textbf{Subject} & \textbf{Room} \\
        \hline
        Monday & Data Engineering & 405 \\
        Tuesday & AT\&CD & 302 \\
        \hline
    \end{tabular}
    \caption{Weekly timetable}
\end{table}
```

Break this down piece by piece:

- **`{|l|l|l|}`** — the *column specification*. Each `l` means one left-aligned column; you also have `c` (centered) and `r` (right-aligned) — mix and match, e.g. `{l|c|r}`. The `|` characters between letters draw vertical rules at those positions. Three letters = three columns, no more, no less — the number of letters here must match the number of columns you actually fill in below, or you'll get a misaligned or broken table.
- **`&`** — separates columns *within* a row.
- **`\\`** — ends a row.
- **`\hline`** — draws a horizontal rule at that point. Used above/below the header and often at the very top and bottom.

## 2. Why wrap `tabular` in `table`?

`tabular` alone just draws the grid, right where you put it in the source — it has no ability to add a caption, get a number, or float to a sensible position on the page if a page break would otherwise land awkwardly. `table` (the outer environment) adds all three: `\caption{...}` for a labeled caption below the table, automatic numbering ("Table 1", "Table 2", ...), and floating behavior. The `[h]` after `\begin{table}` is a *placement hint* meaning "prefer to put this table roughly **h**ere" (LaTeX may still nudge it if there isn't room). `\centering` centers the table horizontally on the page — without it, a narrow table sits flush-left, which looks unpolished.

**Rule of thumb:** always use `table` + `tabular` together, not `tabular` alone, for any table that deserves a caption — which in academic writing is essentially all of them.

## 3. A more professional look — `booktabs`

The `\hline`-and-vertical-bars style above works, but it's visually busy — heavy grid lines are a hallmark of spreadsheets, not published documents. Academic papers and professional reports typically use the `booktabs` package instead, which gives you three specific horizontal rules and no vertical ones at all:

```latex
\usepackage{booktabs}   % add this to your preamble
...
\begin{table}[h]
    \centering
    \begin{tabular}{lll}
        \toprule
        \textbf{Day} & \textbf{Subject} & \textbf{Room} \\
        \midrule
        Monday & Data Engineering & 405 \\
        Tuesday & AT\&CD & 302 \\
        \bottomrule
    \end{tabular}
    \caption{Weekly timetable}
\end{table}
```

`\toprule`, `\midrule`, `\bottomrule` replace `\hline` — one rule at the very top, one under the header row, one at the very bottom, and no vertical bars (`{lll}` instead of `{|l|l|l|}`). This is a stylistic upgrade, not a requirement — both approaches are accepted by the automated checker for this module. If you're building anything you'd want to show off (like your Module 7 capstone), `booktabs` is worth the small extra effort.

## 4. A gotcha: special characters

`&`, `%`, `_`, and `#` all mean something special to LaTeX outside of a table context too, but it's especially easy to trip over the `&` one inside a table by accident. If your actual data contains one of these characters literally (e.g. "AT&CD" as a subject name), escape it with a backslash: `AT\&CD`. Otherwise LaTeX will either error out or silently misparse your row.

---

## Assignment

Open [`assignments/03-tables/solution.tex`](../../assignments/03-tables/solution.tex). Your task:

- Build a table with **at least 3 columns and 3 data rows** (plus a header row) on a real topic — a weekly timetable, a comparison of three things you like, exam marks, anything genuine.
- Give it a real, descriptive `\caption{...}`.
- Either the `\hline` style already in the scaffold or the `booktabs` style above is fine — the checker accepts both.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** a `tabular` environment, at least one `&` (proving you have multiple columns), and either `\hline` or `\toprule`/`\midrule`/`\bottomrule` present.

---

**Next:** [Module 4 — Figures & Graphics](../04-figures-and-graphics/README.md)
