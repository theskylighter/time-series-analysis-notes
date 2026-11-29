**To choose the orders $p$ and $q$, first read the ACF and PACF for cut-offs; when they give no clear answer, fit several candidates and pick the one with the smallest information criterion: fit ($n\ln\hat\sigma^2$) plus a fee per parameter (2 for AIC, $\ln n$ for BIC).** This is step 1 of the Box–Jenkins loop: identify, estimate, check, repeat.

*You need:* [5.2 The PACF and Identification](/05_2_pacf_identification) and natural logs ($\ln$, the button marked "ln" on a calculator).

The whole loop at a glance. This lesson is the Identify box; [Estimation](/07_2_estimation) and [Diagnostic Checking](/07_3_diagnostics) are the next two.

<<SVG:box_jenkins_loop>>

## The Problem: Many Models Fit, and Bigger Always Fits Better

You have a stationary series (after any differencing from Chapter 6). Which ARMA($p, q$) should you fit? Two things get in the way:

- **The ACF and PACF don't always cut off.** For an ARMA(1,1) both decay, so neither plot tells you $p$ or $q$. The slides' simulated ARMA(1,1) had ACF $0.84, 0.60, 0.42, \dots$ and PACF $0.84, -0.37, 0.16, \dots$: no clean cut-off anywhere.
- **Adding parameters always lowers the residual variance $\hat\sigma^2$**, even when the extra parameter is useless. If you just pick the smallest $\hat\sigma^2$, you always pick the biggest model, and it will fit noise and forecast badly.

You need a rule that rewards fit but charges for complexity.

## First Tool: ACF and PACF Patterns

From [PACF and Identification](/05_2_pacf_identification):

| | ACF | PACF |
|---|---|---|
| AR($p$) | tails off | **cuts off after lag $p$** |
| MA($q$) | **cuts off after lag $q$** | tails off |
| ARMA($p,q$) | tails off | tails off |

"Cuts off" means every later sample value lies inside the band $\pm 1.96/\sqrt{n}$. Two handy values: $\phi_{11} = \rho_1$ and

$$\phi_{22} = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2}.$$

The numerator is the **excess** of $\rho_2$ over $\rho_1^2$, the lag-2 correlation an AR(1) would produce through the middle value alone.

**Example (slide practice).** $n = 100$, sample PACF $0.62, -0.31, 0.05, 0.08, -0.04$, and a slowly decaying ACF. The band is $\pm 1.96/\sqrt{100} = \pm 0.196$. Only lags 1 and 2 are outside it, so propose **AR(2)**.

Remember that with 20 lags at the 5% level, about one bar pokes out by chance. A single marginal spike at a strange lag is not evidence of a bigger model.

## The Idea: Fit Plus a Fee per Parameter

All three classical criteria have the same shape:

:::formula info-criteria | AIC and BIC
$$\text{IC} = \underbrace{n\ln\hat\sigma^2}_{\text{badness of fit}} + \underbrace{(\text{penalty}) \times M}_{\text{complexity fee}},$$

*Derive it:* $-2\ln L_{\max}$ is $n\ln\hat\sigma^2$ plus a constant. AIC charges 2 per parameter, BIC charges $\ln n$.
:::

where $M$ is the number of ARMA parameters and $\hat\sigma^2$ is the estimated residual variance. **Choose the model with the smallest value.**

| Criterion | Penalty per parameter | Formula |
|---|---|---|
| AIC (Akaike 1974) | $2$ | $n\ln\hat\sigma^2 + 2M$ |
| SBC/BIC (Schwarz 1978) | $\ln n$ | $n\ln\hat\sigma^2 + M\ln n$ |
| HQIC (Hannan–Quinn 1979) | $2\ln\ln n$ | $n\ln\hat\sigma^2 + 2M\ln\ln n$ |

:::analogy
Hiring for a team. Each new hire (parameter) improves output a little (lower $\hat\sigma^2$), but each costs a salary (the penalty). You hire only if the improvement is bigger than the salary. AIC pays a modest fixed salary; BIC pays a salary that rises with the size of the company ($\ln n$), so it hires fewer people.
:::

:::try $n = 100$. An AR(1) fit gives $\hat\sigma^2 = 1.50$ ($M = 1$); an AR(2) fit gives $\hat\sigma^2 = 1.45$ ($M = 2$). Compute AIC and BIC for both. Which model does each pick?
:::ans
**Step 1. Fit term** $n\ln\hat\sigma^2$: AR(1): $100\ln 1.50 = 40.547$; AR(2): $100\ln 1.45 = 37.156$.

**Step 2. AIC** (add $2M$): AR(1): $40.547 + 2 = 42.547$; AR(2): $37.156 + 4 = 41.156$. AIC picks **AR(2)**.

**Step 3. BIC** (add $M\ln n$, with $\ln 100 = 4.605$): AR(1): $40.547 + 4.605 = 45.152$; AR(2): $37.156 + 9.210 = 46.367$. BIC picks **AR(1)**.

**Step 4. Why they disagree.** The second parameter cuts the fit term by $3.39$. That beats AIC's fee of 2 but not BIC's fee of $4.6$.
:::
:::

## Where n ln σ̂² Comes From (a Short Derivation)

AIC is defined as $-2\ln(\text{maximum likelihood}) + 2M$. The **likelihood** $L$ is the probability density of the observed data, read as a function of the parameters; the maximum-likelihood estimates are the parameter values that make it largest ([Estimation](/07_2_estimation), next lesson, treats this in full). For an ARMA with $n$ observations and normal errors, the log-likelihood is

$$\ln L = -\frac{n}{2}\ln(2\pi\sigma^2) - \frac{S}{2\sigma^2},$$

where $S$ is the residual sum of squares.

1. **Best $\sigma^2$.** Differentiate with respect to $\sigma^2$ and set to zero:

$$-\frac{n}{2\sigma^2} + \frac{S}{2\sigma^4} = 0 \quad\Rightarrow\quad \hat\sigma^2 = \frac{S}{n}.$$

2. **Plug it back.** With $S = n\hat\sigma^2$, the second term becomes $\frac{n\hat\sigma^2}{2\hat\sigma^2} = \frac{n}{2}$, so

$$-2\ln L_{\max} = n\ln(2\pi\hat\sigma^2) + n = n\ln\hat\sigma^2 + n\ln(2\pi) + n.$$

3. **Drop the constants.** $n\ln(2\pi) + n$ is the same for every model fitted to the same data, so it cannot change which model wins. Hence

$$\text{AIC} \equiv n\ln\hat\sigma^2 + 2M.$$

Software that keeps the constants prints different numbers but the **same ranking**. The derivation also explains a rule: **only compare criteria for models fitted to the same series** (same $n$, same differencing $d$). Change the data and $n\ln\hat\sigma^2$ is measuring something else.

Here is the trade-off on real numbers: AR($p$) fits to 192 values from an AR(2). The fit term keeps falling, but past $p = 2$ it falls by less than each parameter's fee:

<<SVG:ic_tradeoff>>

## AIC vs BIC: Which Penalty Is Bigger?

BIC's fee, $\ln n$, exceeds AIC's fee, $2$, exactly when

$$\ln n > 2 \iff n > e^2 \approx 7.39.$$

So for any real data set ($n \ge 8$) BIC punishes extra parameters harder and picks smaller models. HQIC's fee, $2\ln\ln n$, exceeds 2 once $n > e^e \approx 15.2$ but stays below $\ln n$:

| $n$ | AIC | HQIC | BIC |
|---|---|---|---|
| 100 | 2 | 3.05 | 4.61 |
| 1000 | 2 | 3.87 | 6.91 |

**Consistency.** BIC and HQIC are **consistent**: if the true model is among the candidates, the probability that they pick it tends to 1 as $n \to \infty$. AIC is not: its fee stays at 2 while the evidence grows, so it keeps a fixed chance of over-fitting. In the slides' simulation (true AR(2)), AIC over-fitted about 26% of the time even at $n = 1000$. On the other hand BIC was too cautious in small samples, under-fitting in 47% of samples at $n = 100$. Rule of thumb: **AIC tends to forecast well; BIC tends to find the true, simpler structure.**

## Worked Example: Four Candidates, n = 100

Use $\ln 100 = 4.605$ and $\ln\ln 100 = 1.527$ (slide example). Each fit term is $n$ times the log of $\hat\sigma^2$; for example AR(1): $\ln 1.80 = 0.5878$, so $100 \times 0.5878 = 58.78$.

| Model | $M$ | $\hat\sigma^2$ | $n\ln\hat\sigma^2$ | AIC | BIC | HQIC |
|---|---|---|---|---|---|---|
| AR(1) | 1 | 1.80 | 58.78 | 60.78 | 63.38 | 61.83 |
| AR(2) | 2 | 1.52 | 41.87 | 45.87 | 51.08 | 47.98 |
| ARMA(1,1) | 2 | 1.50 | 40.55 | **44.55** | **49.76** | **46.66** |
| ARMA(2,1) | 3 | 1.49 | 39.88 | 45.88 | 53.69 | 49.04 |

For ARMA(1,1): AIC $= 40.55 + 2(2) = 44.55$; BIC $= 40.55 + 2(4.605) = 49.76$; HQIC $= 40.55 + 2(2)(1.527) = 46.66$. All three pick **ARMA(1,1)**. The third parameter in ARMA(2,1) improves the fit by only $40.55 - 39.88 = 0.67$, but costs 2 (AIC) or 4.6 (BIC). Not worth it.

**When they disagree** (slide example, $n = 100$): model A has $M = 2$, $\hat\sigma^2 = 1.52$; model B has $M = 4$, $\hat\sigma^2 = 1.40$. The two extra parameters improve $n\ln\hat\sigma^2$ by $41.87 - 33.65 = 8.22$. AIC charges $2 \times 2 = 4$: B wins (AIC 41.65 vs 45.87). BIC charges $2 \times 4.605 = 9.21$: A wins (BIC 51.08 vs 52.07). Report both and let the diagnostics and forecast accuracy decide.

**A criterion minimum is a candidate, not a verdict.** For the lynx data all three criteria chose ARMA(3,3), but its AR roots had modulus 1.008, almost on the unit circle, with MA roots nearly cancelling them. Always check the roots and the [residual diagnostics](/07_3_diagnostics) before adopting the winner.

## Did You Over-Difference? Check Lag 1

Before choosing $p$ and $q$, make sure $d$ is right. Differencing white noise gives $e_t - e_{t-1}$, whose lag-1 autocorrelation is $-\frac12$ ([Differencing Away Trends](/06_1_differencing_trends)). So a **lag-1 sample ACF near or below $-0.5$ after differencing means you differenced once too often.** The slides' examples:

| Series | $\hat\rho_1$ at $d = 0$ | $d = 1$ | $d = 2$ |
|---|---|---|---|
| random walk | 0.98 | 0.06 | $-0.44$ |
| Nile flow | 0.50 | $-0.40$ | $-0.63$ |

For the random walk, $d = 1$ is right and $d = 2$ shows the $-0.5$ signature. For the Nile, $-0.63$ at $d = 2$ is the warning.

Other tools you should know by name: SIACF (inverse ACF, good for seasonal models and over-differencing), ESACF (identifies mixed ARMA orders), MINIC (BIC over a grid of $(p, q)$), and `auto.arima` in R.

:::key
- ACF cut-off gives $q$ for an MA; PACF cut-off gives $p$ for an AR; ARMA needs criteria.
- AIC $= n\ln\hat\sigma^2 + 2M$, BIC $= n\ln\hat\sigma^2 + M\ln n$, HQIC $= n\ln\hat\sigma^2 + 2M\ln\ln n$. Smallest wins.
- $n\ln\hat\sigma^2$ is $-2\ln L_{\max}$ with the model-independent constants dropped.
- BIC penalises more than AIC when $n > e^2 \approx 7.39$; BIC and HQIC are consistent, AIC over-fits.
- Compare criteria only on the same data, same $d$.
- Lag-1 ACF near $-0.5$ after differencing means over-differencing.
:::

:::mistakes
- Picking the **largest** AIC. Smaller is better (it is "badness").
- Comparing the AIC of a model for $Y_t$ with the AIC of a model for $\nabla Y_t$.
- Forgetting that $M$ counts parameters: ARMA(2,1) has $M = 3$ (some texts add 1 for $\sigma^2$ or the mean; as long as you are consistent, the ranking is the same).
- Calling AIC "consistent". It is BIC (and HQIC) that is consistent.
- Treating one bar just outside the band at lag 13 as proof of a bigger model.
:::

:::exam
- "Derive AIC $= n\ln\hat\sigma^2 + 2M$ from the normal likelihood": the three steps above.
- "Show that the BIC penalty exceeds the AIC penalty exactly when $n > e^2$."
- Numericals: compute AIC and BIC for given $\hat\sigma^2$ and $n$, choose a model (Q1 below).
- (BIT Mesra 2025, Q1) "Explain ARIMA($p,d,q$). How do you identify $p$ and $q$?": ACF/PACF patterns, criteria for mixed models, over-differencing check, then diagnostics.
:::

:::def
An **information criterion** scores a fitted model as $n\ln\hat\sigma^2 + cM$, the fit term being $-2\ln L_{\max}$ up to constants and $M$ the number of parameters; $c = 2$ gives **AIC**, $c = \ln n$ gives **BIC (SBC)** and $c = 2\ln\ln n$ gives **HQIC**. The model with the smallest value is chosen. BIC and HQIC are consistent; AIC is not, but tends to forecast well.
:::

## Quick Check

:::q Q1 · (Slide practice) $n = 60$. AR(1) has $\hat\sigma^2 = 4.0$; AR(2) has $\hat\sigma^2 = 3.6$. Compute AIC and BIC. Which model?
:::ans
**Step 1. Fit terms:** $\ln 4.0 = 1.3863$, so $60 \times 1.3863 = 83.18$. $\ln 3.6 = 1.2809$, so $60 \times 1.2809 = 76.86$.

**Step 2. AIC** (fee 2 per parameter):
- AR(1): $83.18 + 2(1) = 85.18$
- AR(2): $76.86 + 2(2) = 80.86$

**Step 3. BIC** (fee $\ln 60 = 4.094$ per parameter):
- AR(1): $83.18 + 1(4.094) = 87.27$
- AR(2): $76.86 + 2(4.094) = 76.86 + 8.19 = 85.04$

**Step 4. Compare.** Smaller wins on both: AR(2). The second parameter improves the fit by $83.18 - 76.86 = 6.32$, more than either fee (2 or 4.09).

**Answer:** both criteria choose **AR(2)**.
:::
:::

:::q Q2 · Why can't you compare the AIC of an ARMA(1,1) fitted to $Y_t$ with that of an ARMA(1,1) fitted to $\nabla Y_t$?
:::ans
**Step 1. What AIC measures.** Its fit term $n\ln\hat\sigma^2$ is $-2\ln L$ for **the data being fitted**, up to constants that are the same only when the data are the same.

**Step 2. What differencing changes.**
- The series itself: $\nabla Y_t$ has a different scale, so its $\hat\sigma^2$ measures something else.
- The sample size: differencing drops the first observation, so $n$ changes.

**Step 3. Consequence.** The two likelihoods describe fits to different data sets, so their difference says nothing about which model is better.

**Answer:** choose $d$ first (plots, unit-root tests, the over-differencing check), then compare criteria only among models for the **same** differenced series.
:::
:::

:::q Q3 · Sample ACF of an MA series: $0.45, 0.30, 0.05, -0.08, 0.03$ with $n = 150$. Propose $q$.
:::ans
**Step 1. Band:** $\pm 1.96/\sqrt{150} = \pm 1.96/12.25 = \pm 0.160$.

**Step 2. Compare each lag:**

| lag | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $r_k$ | 0.45 | 0.30 | 0.05 | $-0.08$ | 0.03 |
| outside $\pm 0.160$? | yes | yes | no | no | no |

**Step 3.** Lags 1 and 2 are significant, and everything from lag 3 on is inside: the ACF **cuts off after lag 2**.

**Answer:** **MA(2)**, provided the PACF tails off (if it also cut off, consider an AR instead).
:::
:::
