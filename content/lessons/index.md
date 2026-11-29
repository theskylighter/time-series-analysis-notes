# Time Series Analysis — Study Guide

**Notes that teach you to derive things yourself, not just recognise them.** They cover the whole course: the midsem syllabus (stationarity, MA/AR/ARMA, ACF/PACF) and the endterm modules (non-stationarity and SARIMA, Box–Jenkins, forecasting, long memory, multivariate models, cointegration and causality).

The exams in this course ask **"show that…" derivations**, not just definitions. Almost every one of those proofs is built from a handful of small, reusable moves. So Chapter 0 teaches the probability basics from zero (expectation, variance, covariance, white noise), and Chapters 3 and 4 teach those moves one at a time, each right before the first model that needs it. After that, each new model is "the same moves again".

Every lesson follows the same rhythm:

1. **The problem**: a question you can't answer yet.
2. **The idea in plain words**, then an **analogy**.
3. **Discover it with small numbers**, then see that the proof is just what you did, written neatly.
4. **Key takeaways**, **common mistakes** and **how it's asked in exams**.
5. **Quick check** questions with hidden answers. Try them before you click.

:::tip
**Endterm tomorrow?** Study from the lecture slides with the [Slide Companion](/p7_slide_companion) open beside them: one short card per deck. Then go to [Endterm Tomorrow: Midsem Solved and Predicted Questions](/p6_predicted_endterm). It solves the real Midsem 2026 paper and gives predicted endterm questions in the professor's style (his notation, general symbols, full exam answers).
:::

## Course Roadmap

<<ROADMAP>>

## How to study

:::tip
Start with **Chapter 0** unless you can already compute $E$, $\text{Var}$ and $\text{Cov}$ of something like $e_t + 0.8e_{t-1}$ step by step. Every later derivation is built from those rules. Then do Chapters 3 and 4 properly, including every Quick Check: they pay back in every later chapter. After that, go in order.
:::

:::note
**How the course is ordered.** The chapters follow teaching order, not lecture order. Decomposition (Chapter 2) needs no models, so it comes first. Chapters 3 and 4 alternate: a derivation move (shock bookkeeping, unrolling, the future-news rule, multiply and take expectations), then the model that uses it. The moves are not lectures of their own; they are the tricks the lectures use without naming. The practice sets mix topics, the way the exam does. Practice 1 is the midsem problem sheet, fully solved.
:::

:::warn
**Notation used throughout.** White noise is written $e_t$ (the slides also use $a_t$, $Z_t$, $\varepsilon_t$: same thing). MA terms use a plus sign, $e_t + \theta e_{t-1}$, except in the forecasting chapter, which follows the slides' minus convention. When a formula looks off by a sign, check which convention it uses.
:::

:::exam
- Expect a mix of: definitions and short answers, "show that the ACF is…" derivations, numericals (ACF values, forecasts, test statistics), and explain-the-procedure questions (Box–Jenkins, ECM, Granger causality).
- In derivations, the marks are for **saying why each term vanishes**, e.g. "$E(e_tY_{t-1})=0$ because $Y_{t-1}$ depends only on past shocks".
:::
