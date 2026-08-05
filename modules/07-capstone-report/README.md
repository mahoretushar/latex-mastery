# Module 7 — Capstone: A Professional Report

**Goal:** combine everything from Modules 1–6 into one real, complete document — this is the assignment that turns "I did some LaTeX exercises" into "I have a genuine document I can point to."

This is the last required module. Complete it and your certificate and badge are generated automatically.

## 1. What you're building

Pick **one** of these two formats — both are genuinely useful things to have in LaTeX going forward:

- **(a) A short technical/project report** — summarize a mini-project, lab, or piece of coursework you've actually done. Introduction, method/approach, results, conclusion is a perfectly good structure.
- **(b) A one-page academic resume/CV** — sections for education, skills, projects, achievements. LaTeX-typeset resumes are a real, common choice in academic and technical fields precisely because of the polish/consistency argument from Module 0 — this is not a toy exercise, plenty of people use exactly this kind of document for real.

Either way, the requirements below are identical — it's the same skills, applied to content you choose.

## 2. New pieces you haven't used yet

Two commands tie a multi-section document together and haven't come up until now:

```latex
\tableofcontents
```

Placed right after `\maketitle`, this automatically generates a clickable table of contents from your `\section{...}` headings — no manual maintenance, same automation theme as everything else in this course. You'll typically want a `\newpage` right after it to push your actual content onto its own page:

```latex
\maketitle
\tableofcontents
\newpage

\section{Introduction}
...
```

## 3. Bringing Modules 1–6 together

Your capstone must include, all in one document:

| From Module | Requirement |
|---|---|
| 1 | `\title`, `\author`, `\maketitle`, at least **three** `\section{...}` headings |
| — (new) | `\tableofcontents` |
| 3 | At least one real **table** (`tabular`) |
| 4 | At least one real **figure** (`figure` + `\includegraphics`) |
| 6 | At least one real **citation** (`\cite{...}` matched to `references.bib`) |

Modules 2 (bold/italic/lists) and 5 (math) aren't separately re-checked here, but a genuinely good report will naturally use text formatting and lists anyway — use them if they fit your content. The point of a capstone isn't to mechanically hit a checklist; it's to produce one coherent document that happens to demonstrate everything you've learned, because that's what real reports look like.

## 4. A worked skeleton

```latex
\documentclass[11pt]{article}
\usepackage{graphicx}
\usepackage{booktabs}

\title{Your Real Title}
\author{Your Name}
\date{\today}

\begin{document}
\maketitle
\tableofcontents
\newpage

\section{Introduction}
Set up what this report/resume is about and why.

\section{Details}
% Your table goes here, or in whichever section makes sense
\begin{table}[h]
    \centering
    \begin{tabular}{ll}
        \toprule
        \textbf{Item} & \textbf{Value} \\
        \midrule
        ... & ... \\
        \bottomrule
    \end{tabular}
    \caption{A real caption}
\end{table}

\section{Results}
% Your figure goes here, or in whichever section makes sense
\begin{figure}[h]
    \centering
    \includegraphics[width=0.4\textwidth]{sample-figure.png}
    \caption{A real caption}
\end{figure}

As discussed in \cite{overleaf2026}, ...

\bibliographystyle{plain}
\bibliography{references}

\end{document}
```

This is a skeleton, not something to submit as-is — every `TODO` in the actual scaffold, and every placeholder above, needs to become real content of your own.

## 5. A note on quality, since this one matters more

Every previous module's automated check only confirms you *used the right tool* — it can't tell if your writing is good, and neither can this one. But this is the document most worth actually caring about: it's the one piece of this whole course you might genuinely attach to a resume, a portfolio, or a job/internship application. Spend real time on the content, not just getting the checks to pass.

---

## Assignment

Open [`assignments/07-capstone-report/solution.tex`](../../assignments/07-capstone-report/solution.tex) and [`references.bib`](../../assignments/07-capstone-report/references.bib) in the same folder. Your task:

- Choose format (a) short report or (b) resume/CV, and write real content throughout — every `TODO` replaced.
- Include `\tableofcontents`, at least **three** `\section{...}` headings, one real table, one real figure (a placeholder `sample-figure.png` is already in the folder — replace it with your own if it fits your content), and at least one real `\cite{...}`.
- Compile clean in Overleaf, then submit following the [submission steps](../../README.md#submitting-an-assignment).

**What the automated checker looks for:** `\tableofcontents`, at least three `\section{...}` headings, a `tabular` environment, a `figure` environment with `\includegraphics`, and at least one `\cite{...}`.

---

## You're done — what happens next

Once this assignment passes, the GitHub Actions workflow will, on that same run:

1. Generate your **Certificate of Completion** as both `certificate/certificate.png` and `certificate/certificate.pdf`, with your name (from `student.json`), completion date, and a verification ID.
2. Generate a shareable **completion badge** at `badge/completion_badge.png` — sized and designed to be uploaded directly as a LinkedIn "Licenses & Certifications" image.
3. Update your README's progress badge to show the course as complete.

All three are committed straight into your repository automatically — refresh your GitHub repo page after the workflow finishes and they'll be there. See [Verifying a certificate](../../README.md#verifying-a-certificate) in the main README for how anyone can confirm it's genuine.

Congratulations — you've built a working academic document pipeline from scratch, and you have a public repository to show for it.
