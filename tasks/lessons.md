# Lessons (corrections from the user)

## 2026-11-28 · Lessons assumed basics and skipped steps
**What went wrong:** Chapter 1 used white noise, E/Var/Cov rules before teaching them; derivations jumped ("variance of a sum is the sum of variances"); tables gave results without the arithmetic; Quick Check answers were one-line shortcuts. The user lost an hour on lesson 1.2.
**Rules:**
- Teach every prerequisite before first use (Chapter 0 covers E, Var, Cov, correlation, white noise). Start each lesson with a "You need" line.
- Every derivation is numbered steps; each step names the rule it uses. No algebra skipped, even "obvious" expansions.
- Show the arithmetic of every number in a worked table (squares, products, sums), not just results.
- Quick Check answers are exam-style full solutions (Given → Write → Expand → Substitute → Simplify → boxed answer). Shortcuts only as a note after the long method.
- Every process gets a sample-path diagram (tools/visuals/procplot.py).
- Benchmark: the user's midsem primer (`TSA/2. TSA_PRIMER_NOOB_GUIDE_v2 1.md`) — match its step granularity.

## 2026-11-28 · Authoring pitfalls found during the rewrite
- Python edit scripts must use raw strings (`r'''...'''`) for lesson text: `\t`, `\f`, `\r`, `\b` in `\text`, `\frac`, `\rho`, `\beta` otherwise become control characters. Check with `grep -cP "[\t\r\f\x07\x08\x0b]" content/lessons/*.md`.
- A display block `$$...$$` must end its line; text after the closing `$$` on the same line is swallowed into the formula.
- No math in `##` headings: the table of contents does not render KaTeX.

## 2026-11-29 · Lesson order (user correction)
- Mistake: "The Derivation Toolkit" was Chapter 2, copying the order of the user's revision notes, but its lessons taught the moves on AR(1), AR(2), ARMA and ψ-weights before Chapter 4 defined them.
- Rule: a lesson may use a model or name only after the lesson that introduces it. A derivation move goes right before the first model that needs it (just-in-time), not in a separate "toolkit" chapter. Revision-note order is not learning order.
- Unavoidable forward mentions get a one-line definition plus "full lesson in X.Y".
- Check: list links that point to a later lesson and read each one (a script that walks `course.json` order); every one must be an explicit "later/see" pointer.
- Implicit references count too (user correction, 2026-11-29): naming a later concept without a link (ARIMA in 4.1, likelihood in 7.1, VAR in 10.3) is the same mistake. `lint` now runs `tools/sitegen/order.py`: a concept map (pattern → introducing lesson) that flags the first unpointed mention per lesson. When adding a new concept or lesson, add it to `CONCEPTS`. Define a model where it is first *used* (ARIMA moved from 6.5 to 4.1), not where its big lesson is.

## 2026-11-29 · Read-off results need their formal working (user correction)
- Mistake: lesson 3.1 "read off" γ(0), γ(1), γ(2) from a shock table with no formal calculation. The user could follow the idea but not write the exam answer.
- Rule: a result read off a table, a shock list or a recursion gets its full working in a collapsed `:::work` box right after it (keeps the lesson's flow). Short inline arithmetic (2–3 steps) stays inline instead.
- Guard: `lint` also lists results whose value is new and has no working or `:::work` box nearby (`tools/sitegen/unworked.py`). Review each; fix it or `lint --accept`. Reviewed spots live in `tools/sitegen/unworked_reviewed.txt`.
- Pitfall: inside a work box, long aligned lines overflow on phones. One Cov term per line, reasons in a sentence below rather than an annotation column.
- Found while auditing: a `\rho` in 3.1 had become a line break (`$` + newline + `ho(1)`), invisible to the math check because the broken text is not math. Search for lines starting with `ho(`, `ext{`, `imes`, `heta` after any non-raw edit.

## 2026-11-29 · Every formula needs a toy problem (user correction)
- Mistake: 123 result formulas and zero practice next to them; the only practice was the Quick Check at the end of each lesson, far from the formula.
- Rule: right after each result formula (same section), a `:::try` toy problem with small numbers and a stepwise hidden answer. Compute every number in Python before writing it; use only concepts taught so far (the order lint checks this too).
- Placement: group a section's problems at its end, so a lead-in like "At k = 2:" is never split from its formula. `lint` counts problems per section.
- Pitfall: inserting boxes can push an existing `:::work` box out of `unworked.WORK_WINDOW`; re-run lint and review, don't blindly accept.

## 2026-11-29 · Quick Checks must test their own lesson (user correction)
- Found: questions testing a later lesson's skill (3.2 needed 5.1's band and 7.2's estimation; 8.2 asked an 8.1 interval question), a question duplicated word for word in 4.1 and 6.2, a question repeating another lesson's worked example (6.5), main sections with no question (redundancy 4.3, Ljung–Box 5.1, identification 5.2, KPSS 6.3, Engle–Granger 11.3), and new Try-its reusing a Quick Check's numbers.
- Rule: each Quick Check question tests a skill taught in that lesson; every main section is tested by a Try-it or a Quick Check; no question repeats a worked example or another lesson's question; a Try-it never reuses its lesson's Quick Check numbers.
- Check: dump each lesson's sections next to its Quick Check titles and read them together; run the shared-numbers detector between Try-its and Quick Checks.

## 2026-11-29 · The site grew longer than the slides (user correction)
- Found: after 118k words of lessons (about 10 hours of reading), the user found the professor's 8 slide decks easier, because they have "just enough content". Each fix round (depth rule, work boxes, Try-its, pointers) added length, and nobody measured the total.
- Rule: the slides set the scope and the length budget. A lesson's main path should be about as long as its slides; extra steps go in collapsed boxes. Measure total word count after every content round.
- Done the night before the exam: `p7_slide_companion`, one short card per deck (must-know results, likely questions, site links), built from each deck's Key takeaways slides. A full rewrite of the lessons is deferred until after the exam.

## 2026-11-29 · A lost backslash broke math (user report)
- Found: an edit script wrote `$\nabla_{12}$` inside a normal Python string, so `\n` became a newline and the page showed "$ abla_{12}$" as raw text. The math check missed it because no TeX command was left to detect.
- Rule: scripts that insert TeX use raw strings (`r"..."`) or are written with the Write tool. The lint now flags any line with an unpaired `$`.
