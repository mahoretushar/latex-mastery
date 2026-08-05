# Module 6 — References & Citations

**Goal:** build a real bibliography using BibTeX and cite sources properly — the mechanism every academic paper, thesis, and serious report relies on.

## 1. Why not just type "[Smith, 2020]" by hand?

You could, but it doesn't scale and it's error-prone: if you add, remove, or reorder citations, you'd have to manually renumber and re-check every one, and manually keep a matching reference list in sync. LaTeX's citation system — like `\label`/`\ref` in Modules 4 and 5 — automates all of that. You maintain a separate database of sources once, and cite from it by a short key anywhere in your document; the numbering, ordering, and formatted reference list are all generated for you.

## 2. The `.bib` file — your source database

Each assignment folder in this module has a `references.bib` file sitting alongside `solution.tex`. This is a plain-text database of sources in **BibTeX format**:

```bibtex
@misc{overleaf2026,
  author = {{Overleaf}},
  title  = {Overleaf, Online LaTeX Editor},
  year   = {2026},
  url    = {https://www.overleaf.com}
}
```

- **`@misc`** is the *entry type* — what kind of source this is. Other common types: `@article` (a journal article), `@book`, `@inproceedings` (a conference paper), `@online`/`@misc` (websites).
- **`overleaf2026`** (right after `{`) is the **citation key** — the short name you'll use to cite this source in your document. Make it memorable; a common convention is `authorYEAR`.
- The fields (`author`, `title`, `year`, `url`, ...) vary a bit by entry type but the format is always `field = {value}`.

**Getting real citation data without typing it by hand:** search your topic on [Google Scholar](https://scholar.google.com), click the quotation-mark "Cite" icon under any result, then choose **BibTeX** — it gives you a ready-to-paste entry in exactly this format. This is the standard, real-world way researchers build `.bib` files; use it for your own added reference in this assignment.

## 3. Citing in your document

Anywhere in your text:

```latex
Overleaf is a widely used online LaTeX editor \cite{overleaf2026}.
```

`\cite{overleaf2026}` is replaced at compile time with the reference's number (or an author/year, depending on citation style), matched by that citation key.

## 4. Generating the reference list

Two lines, always placed at the very end of your document, right before `\end{document}`:

```latex
\bibliographystyle{plain}
\bibliography{references}
```

- `\bibliographystyle{plain}` picks the formatting style for the reference list (numbered, alphabetical by author). Other common styles you'll see referenced elsewhere: `abbrv`, `apalike`, `ieeetr` — `plain` is a perfectly good default and what this course uses throughout.
- `\bibliography{references}` points at your `.bib` file **without** the `.bib` extension — it must match the actual filename sitting in the same folder.

On Overleaf, simply clicking Recompile a couple of times is enough — Overleaf automatically re-runs the bibliography processing step behind the scenes. (If you ever compile LaTeX documents locally outside Overleaf, this step needs an explicit separate `bibtex` run between two `pdflatex` runs — worth knowing exists, not something you need to manage here.)

## 5. Adding your own reference

The `references.bib` scaffold in your assignment folder has one entry already (the `overleaf2026` one used in the example above). Add a **second, real** entry below it in the same format — anything genuinely relevant: a course textbook, an article about LaTeX, a paper related to your field. Then cite it in your document with its own citation key.

---

## Assignment

Open [`assignments/06-references-and-citations/solution.tex`](../../assignments/06-references-and-citations/solution.tex) and [`references.bib`](../../assignments/06-references-and-citations/references.bib) in the same folder. Your task:

- The scaffold already cites the sample `overleaf2026` reference — leave that sentence in place.
- Add **one real additional reference** to `references.bib`, in valid BibTeX format (Google Scholar's "Cite → BibTeX" button is the easiest way to get one).
- Cite your added reference in the document with `\cite{your-key}`, in a real sentence.
- Compile clean in Overleaf (recompile twice if the bibliography doesn't appear the first time), then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** at least one `\cite{...}` command and either a `\bibliography{...}` or `\printbibliography` command present in the document.

---

**Next:** [Module 7 — Capstone: A Professional Report](../07-capstone-report/README.md)
