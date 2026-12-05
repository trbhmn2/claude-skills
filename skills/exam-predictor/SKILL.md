---
name: exam-predictor
description: Predict and write realistic mock exam papers for a course from its past papers, past-paper solutions, homework sheets, tutorial/problem sheets and lecture notes. Produces two PDFs — a questions-only paper and the same paper with fully worked, carefully written solutions directly under each part. Every question is original, never copied from the evidence. Use this whenever the user wants mock exams, practice papers, predicted papers, "papers like the real one", revision questions in exam format, or asks what is likely to come up in an exam, especially when they point at folders of past papers or homeworks, even if they don't say "predict".
---

# Exam predictor

Turn a course's evidence (past papers, homework, tutorials, notes) into a mock paper that looks and feels like the real exam, plus a solutions version a student can learn from.

Two outputs, always, from one LaTeX source so they can never drift apart:

- `<Course>_Mock_<N>_Questions.pdf` — the paper only, as a student would sit it.
- `<Course>_Mock_<N>_Solutions.pdf` — the identical paper with a worked solution directly under each part.

## The originality rule (the most important part of this skill)

Never reproduce a question from the evidence word for word, or with only cosmetic edits (renamed variables, swapped letters, the same function with a different symbol). The student has already seen those questions; a copied question tests memory of an answer, not the skill, and gives false confidence. The point of the mock is to test the *same skill* on *unseen material*.

A question counts as original when at least one substantive thing has changed **and** the answer cannot be read off an evidence solution:

- **New data**: a different function, matrix, interval, ODE or dataset, chosen so the arithmetic comes out clean (check it with code before using it).
- **New direction**: ask for the converse, the general case, the special case, or a step the evidence skipped (e.g. evidence proves where T_n has its extrema → ask where its zeros are).
- **New combination**: join two skills the evidence tested separately (e.g. a convergence criterion + a concrete matrix to apply it to).
- **New consequence**: ask what a known result implies for a new situation (e.g. multiplicity-2 root for Newton when evidence only did simple roots).

Standard definitions and bookwork ("define the condition number", "state the equioscillation property") are fine to ask, because the real exam asks them too — but word the prompt freshly and pair it with something new. The same applies to the solutions: write them yourself; don't paste or lightly reword the evidence solutions.

Run `scripts/novelty_check.py` on the finished paper (step 6). It flags any sentence that is too close to a sentence in the evidence; rewrite anything it flags.

## Workflow

### 1. Gather and extract the evidence

Ask for (or find in the folders the user names) every kind of evidence available, and label each item by type:

| Type | What it tells you | Weight |
|---|---|---|
| `past_paper` (+ solutions) | structure, marks, question styles, the setter's habits | highest |
| `homework` / `tutorial` | what the lecturer thinks matters; source of "due" topics | medium |
| `notes` / syllabus / handbook | full topic list, exam format, anything examinable but never examined | low, but defines scope |

Convert everything to text first: `python3 scripts/extract_text.py <file-or-folder>... --out evidence_txt/` handles HTML (including Jupyter-Book exports), PDF (via `pdftotext`), .ipynb, .md, .tex and .txt. For scanned PDFs or photos of handwritten sheets, view the pages as images instead and transcribe the questions.

Read all of it. Skimming is how copied or off-syllabus questions slip in.

### 2. Build the evidence map

For every question part in the evidence, record one row (keep it in `evidence_map.json` so the counting is done in code, not estimated):

```json
{"source": "2024 paper", "type": "past_paper", "q": "2c", "marks": 5,
 "topic": "iterative linear solvers", "skill": "derive Jacobi/GS iteration matrices",
 "kind": "bookwork|derivation|proof|computation|explain"}
```

From the map compute: number of questions and marks per question; the topic that sits in each question slot every year (setters are creatures of habit — e.g. "Q3 is always Chebyshev/minimax"); the bookwork/derivation/computation mix; how marks are spread within a question; and, separately, the homework/tutorial skills that have **never** appeared in a past paper.

### 3. Predict

Decide each slot of the mock paper:

1. **Fixed slots** — a topic that has held the same position in every past paper keeps it.
2. **Rotating skills within a slot** — prefer the skills not examined last year, and the homework/tutorial skills that are on-topic for that slot but never yet examined (lecturers mine their own problem sheets).
3. **Format** — match the number of questions, total marks, typical part count, mark granularity and the bookwork:application ratio.

Confidence: with fewer than ~3 past papers from the same setter, say the prediction is low-confidence. If there are 3 or more, do a quick backtest: hide the latest paper, predict its slots from the rest, and report how many slots/skills you got right. This tells the user how much to trust the mock.

### 4. Write the questions

For each part, pick the skill from step 3, then apply the originality rule. Keep the house style of the real papers: same notation, the same phrasing conventions ("Show that…", "Hence…", "State, with justification…"), marks in square brackets at the end of each part, a stem that sets up notation before the parts.

Before committing any numerical example, compute it (sympy/numpy) and make sure the answer is clean enough to do by hand under exam conditions, and that the question has exactly the answer you intend. Choose data whose answer you've verified, not data whose answer you've guessed.

### 5. Write the solutions

The solutions are a teaching document, so write them the way a very good tutor would write a model answer:

- **Start from what is given**, say which result or definition is being used and why it applies ("Since A is strictly diagonally dominant, …").
- **Show every non-trivial step.** No "it can be shown that". Algebra that a student would do on paper appears on the page.
- **Explain the idea, briefly**, before a long derivation — one sentence on the strategy ("Expand about α and use f(α)=0 to kill the constant term").
- **Box the final answer** (`\boxed{}`) for each part that has one.
- **Mark guidance**: where the marks go, in brief ("[1] correct G_J, [1] norm, …").
- **Examiner's note** when there is a classic trap (dividing by a quantity that can vanish, forgetting to swap entries of **b** when swapping rows, iterating when told not to).
- **Check** answers that can be checked (substitute back, verify a norm bound, plot-free sanity check), and say so.

Verify every number and every algebraic claim in code before writing it in. Correctness of the solutions matters more than anything else in the output.

### 6. Build the two PDFs and check them

Use `assets/exam_template.tex`. Put the paper content in one body file using the macros in the template (`\question[total]`, `\qpart{marks}{text}`, `\solution{...}`, `\markscheme{...}`, `\examnote{...}`), then run:

```bash
python3 scripts/build_pdfs.py paper_body.tex --course "MT4112" --title "Computational Numerical Analysis" \
  --mock 1 --duration "1 hour" --out <output_dir>
```

This compiles the same source twice (solutions hidden / shown) and writes `<Course>_Mock_<N>_Questions.pdf` and `<Course>_Mock_<N>_Solutions.pdf`.

Then:

1. `python3 scripts/novelty_check.py paper_body.tex evidence_txt/` — rewrite anything flagged and rebuild.
2. Render a few pages to PNG (`pdftoppm -r 60 -png`) and look at them: overfull lines, equations running off the page, solution boxes split badly, marks not summing to the stated total.

### 7. Report

In the chat, keep it short: the predicted slot → topic map, which homework/tutorial skills were promoted into the paper, the confidence level (and backtest score if run), and the two PDFs. The cover page says it is a predicted mock, not an official paper.
