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
