# Module 1 — Document Basics & Structure

**Goal:** understand the anatomy of a LaTeX document — document classes, the preamble, title metadata, and sections — well enough to structure any document from scratch.

## 1. `\documentclass` — telling LaTeX what kind of document this is

Every LaTeX document starts with exactly one `\documentclass` command, and it must come before anything else:

```latex
\documentclass{article}
```

The document class controls the overall look and available structure — font size defaults, whether you get chapters, margins, and so on. `article` is the workhorse class for reports, assignments, and short papers, and it's what you'll use for every assignment in this course. Other common classes you'll encounter later in academia: `report` (adds chapters, for longer documents like theses) and `beamer` (for presentation slides).

You can pass options in square brackets, e.g. `\documentclass[11pt]{article}` sets the base font size to 11pt (default is 10pt). You'll see this used in some of the starter files in this course — you don't need to change it.

## 2. The preamble — settings before content

Everything between `\documentclass{...}` and `\begin{document}` is the **preamble**. This is where you load extra functionality with `\usepackage{...}`:

```latex
\documentclass{article}
\usepackage{graphicx}   % enables \includegraphics (Module 4)
\usepackage{amsmath}    % enables advanced math environments (Module 5)
```

Think of packages like plugins — the base `article` class only knows a small core set of commands; packages add specific capabilities. You'll load a new one almost every module. If you use a command and get an `Undefined control sequence` error, the most common cause is forgetting the `\usepackage` line for it.

## 3. Title metadata and `\maketitle`

Three commands go in the preamble to declare your document's title block, and one command in the body actually renders it:

```latex
\title{My First LaTeX Document}
\author{Your Name}
\date{\today}          % or a fixed date like \date{August 2026}, or \date{} for no date

\begin{document}
\maketitle
...
```

Note the order: `\title`, `\author`, and `\date` only *declare* the values — nothing appears until `\maketitle` is called inside `\begin{document}`. Forgetting `\maketitle` is a common beginner mistake: you set the title and nothing shows up.

## 4. Sections — structuring your content

`\section{...}` creates a numbered heading and automatically handles the numbering, spacing, and font styling for you — this is the single biggest reason LaTeX documents look consistent without manual effort.

```latex
\section{Introduction}
Some content here.

\section{Background}
More content here.
```

This renders as **"1 Introduction"** and **"2 Background"** — LaTeX numbers them for you, and if you reorder, add, or delete a section, every number updates automatically on the next compile. (Compare this to manually renumbering headings in a word processor after inserting a new section in the middle — this is one of LaTeX's biggest quality-of-life wins.)

You'll meet finer-grained heading levels later — `\subsection{...}` and `\subsubsection{...}` nest one and two levels deeper respectively — but plain `\section` is enough for this assignment.

## 5. Putting it together

A minimal but complete structured document looks like this:

```latex
\documentclass{article}

\title{Why I'm Learning LaTeX}
\author{Jane Student}
\date{\today}

\begin{document}
\maketitle

\section{Introduction}
LaTeX produces consistently professional-looking documents with far less
manual formatting effort than a word processor.

\section{My Goals}
By the end of this course I want to be able to typeset a full academic
report without fighting with formatting.

\end{document}
```

---

## Assignment

Open [`assignments/01-document-basics/solution.tex`](../../assignments/01-document-basics/solution.tex) in Overleaf (or copy its contents into a new Overleaf project). It's a scaffold with `TODO` markers. Your task:

- Set a real `\title{...}` and put your actual name in `\author{...}` (already mostly done — just replace the `TODO: Your Name`).
- Replace both placeholder `\section{...}` headings with real titles of your choice, each followed by a short paragraph of genuine content (topic is entirely up to you — your course, a hobby, anything).
- Make sure you end up with **at least two `\section{...}` headings**, each with `\maketitle` still present.
- Get it compiling cleanly in Overleaf with no errors before you submit.

Then follow the [submission steps](../../README.md#submitting-an-assignment) in the main README to copy your finished source into your GitHub repository and push.

**What the automated checker looks for in this module:** a `\documentclass{...}`, a `\title{...}`, an `\author{...}`, a `\maketitle`, and at least two `\section{...}` commands each followed by real content. It cannot judge whether your writing is *good* — that part is on you.

---

**Next:** [Module 2 — Text Formatting & Lists](../02-text-formatting-and-lists/README.md)
