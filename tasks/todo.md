# Rewrite: step-by-step lessons + process diagrams

- [x] Diagram helpers (`tools/visuals/procplot.py`) and Chapter 0/1 figures (`build_ch0_1.py`)
- [x] Chapter 0 · Basics from Zero: 0.1 expectation, 0.2 variance, 0.3 covariance & correlation, 0.4 white noise & sums of shocks
- [x] Rewrite Chapter 1 (1.1, 1.2, 1.3) to the step-by-step standard, with diagrams
- [x] Build check (`python3 tools/sitegen.py lint`)
- [x] Chapters 2–11: missing middle steps written out, path diagrams for the processes (`build_ch2.py` … `build_ch10.py`)
- [x] Practice 1–4: every computed answer is a worked solution

## Review (2026-11-28)
- Lint: 218 thin answers before, 0 after (verbal-only answers exempt).
- New figures: about 45 SVGs, each from a seeded generator script; check numbers printed by each script.
- Every new number was recomputed in Python before it went into a lesson.
- Tests: e2e smoke 64/64 and KaTeX render check on every page, local and live.
- Not done: the Chapter 8.2 and 9.x lesson bodies were only spot-checked for skipped steps (their Quick Checks were rewritten in full).

## 2026-11-29 · Reorder chapters 2–4
- [x] Decomposition → Chapter 2 (needs no models)
- [x] Chapter 3 "MA, AR(1) and the Core Moves": 3.1 Shock Bookkeeping, 3.2 MA, 3.3 Unrolling, 3.4 Future-News Rule, 3.5 Shortcuts, 3.6 AR(1)
- [x] Chapter 4 "Roots, AR(2) and ARMA": 4.1 Backshift, 4.2 Multiply and Take Expectations + AR(2) (old 2.3 merged in, duplicate removed; Midsem Q9 kept as Q4), 4.3 ARMA
- [x] Remap every link and "lesson X.Y" mention; old URLs redirect (vercel.json)
- [x] Forward mentions get a definition and a pointer; "Move 5/6/7" renamed "Shortcut 1/2/3"
- [x] Review: lint 0, 0 broken links, smoke 64/64, math check all pages OK

## 2026-11-29 · Full working for read-off results
- [x] `:::work` collapsible box in sitegen (reuses the deep-dive widget, labelled "Full working")
- [x] Audit: finder over all lessons (162 candidates) + a scan of every Discover/Worked section
- [x] Work boxes: 3.1 MA(1) γ/ρ, 3.2 MA(2) every term, 4.2 slide-example recursion and period, 10.3 both VMA examples (matrix entries, correlations)
- [x] Inline steps: 5.1 mean, 6.5 airline ρ11, 8.1 forecast variances, 8.3 S4–S7, 8.4 Holt h-step, 9.2 Γ(0.4)
- [x] Lint guard for new results without working, with a reviewed baseline
- [x] Fixed a broken `\rho` (became a line break) in 3.1
- [x] Review: lint 0/0, smoke 64/64, math check all pages OK, work boxes fit at 390 px

## Endterm-eve: midsem paper analysis + predicted questions (2026-11-29)
- [x] Analyse real Midsem 2026 paper (Shumway & Stoffer style: symbols, x_t/w_t, +θ, operator iteration)
- [x] Verify every new formula numerically (scratchpad verify/check.py: ARMA(2,2) closed form vs ψ-sum, smoother/diff ACF by simulation, sympy for redundancy and ∇_d^r, ARFIMA weights, VAR Γ(0), VMA Γ(1), ECM identity)
- [x] New page p6_predicted_endterm: notation bridge, tonight plan, M1–M4 solved, E1–E8 predicted with full answers
- [x] Pointers from index, 3.2 (smoother is an MA), 4.3 (redundancy, ARMA(2,2)), 6.4 (r = max(m, k+1))
- [x] Phone width: all 22 wide displays split; 0 overflow with every answer open
- [x] Relabel problem-sheet "Midsem Q…" refs to "Problem Sheet Q…" (33 lines; real-paper refs say "Midsem 2026")
- [x] 4.3: Parameter Redundancy section + "Any ARMA(p, q)" recipe; 0.4: notation note (x_t, w_t, Z_t, a_t)

## Order review: implicit forward references (2026-11-29)
- [x] Concept map scan over all lessons (124 raw hits → triaged)
- [x] ARIMA defined in 4.1 (first use); 6.5 recaps it
- [x] 7.1 likelihood one-line definition; 10.3 VAR one-line definition
- [x] ~24 pointers/glosses added (ARMA in 2.1, airline model in 3.1, VAR/long memory in 3.5, PACF in 3.6, AIC in 5.2/6.3/6.5, …)
- [x] Guard: `tools/sitegen/order.py` wired into `lint` (+ `--accept` baseline `order_reviewed.txt`); tested by planting a reference
- [x] lint 0/0/0, build, smoke 64/64, mathcheck OK, no page overflow on changed lessons

## Try-it toy problems (2026-11-29)
- [x] `:::try` box (markdown.py + styles.css) and section-based lint rule
- [x] 123 problems, one per result formula, every number computed first (Ch 6–11 pushed first, then 3–5, then 0–2)
- [x] P4 points to the predicted-questions page (mock not rebuilt: P4 covers breadth, p6 covers the professor's style)

## Slide Companion (2026-11-29)
- [x] Extracted the 8 decks (pdftotext), read every Key takeaways slide and the main formula slides
- [x] `p7_slide_companion`: one card per deck, first in Final Revision; linked from index and the p6 plan
- [x] Lint 0, smoke 64/64, mathcheck all OK, no overflow at 390px
- [ ] After the exam: shorten each lesson to a slide-length main path, with details collapsed
- [x] ROI tiers on the Slide Companion: `{{T1}}`–`{{T4}}` badges (markdown.py + styles.css), a "Where the Easy Marks Are" legend, the seven Tier-1 topics in revision order, and a badge plus slide numbers on every likely question (47 badges)
