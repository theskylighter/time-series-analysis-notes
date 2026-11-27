# Time Series Analysis — Study Guide

**Notes that teach you to derive things yourself, not just recognise them.** They cover the whole course: the midsem syllabus (stationarity, MA/AR/ARMA, ACF/PACF) and the endterm modules (non-stationarity and SARIMA, Box–Jenkins, forecasting, long memory, multivariate models, cointegration and causality).

The exams in this course ask **"show that…" derivations**, not just definitions. Almost every one of those proofs is built from a handful of small, reusable moves. So Chapter 2 teaches those moves first. After that, each new model is "the same moves again".

Every lesson follows the same rhythm:

1. **The problem**: a question you can't answer yet.
2. **The idea in plain words**, then an **analogy**.
3. **Discover it with small numbers**, then see that the proof is just what you did, written neatly.
4. **Key takeaways**, **common mistakes** and **how it's asked in exams**.
5. **Quick check** questions with hidden answers. Try them before you click.

## Course Roadmap

<<ROADMAP>>

## How to study

:::tip
Do Chapter 2 properly, including every Quick Check, before anything else. It is the shortest chapter and it pays back in every later one. Then go in order: each chapter uses the moves from the earlier ones.
:::

:::note
**How the course is ordered.** The chapters follow teaching order, not lecture order. The derivation toolkit (Chapter 2) is not a lecture of its own; it collects the tricks the lectures use without naming. The practice sets mix topics, the way the exam does. Practice 1 is the midsem problem sheet, fully solved.
:::

:::warn
**Notation used throughout.** White noise is written $e_t$ (the slides also use $a_t$, $Z_t$, $\varepsilon_t$: same thing). MA terms use a plus sign, $e_t + \theta e_{t-1}$, except in the forecasting chapter, which follows the slides' minus convention. When a formula looks off by a sign, check which convention it uses.
:::

:::exam
- Expect a mix of: definitions and short answers, "show that the ACF is…" derivations, numericals (ACF values, forecasts, test statistics), and explain-the-procedure questions (Box–Jenkins, ECM, Granger causality).
- In derivations, the marks are for **saying why each term vanishes**, e.g. "$E(e_tY_{t-1})=0$ because $Y_{t-1}$ depends only on past shocks".
:::
