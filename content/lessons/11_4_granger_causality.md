**$X$ Granger-causes $Y$ if the past of $X$ helps forecast $Y$ beyond what $Y$'s own past already tells you. You test it by comparing a regression with lagged $X$ to one without, using an $F$ or Wald test.** It is a statement about prediction, not about real cause and effect.

*You need:* [10.2 Cross-Covariance](/10_2_cross_covariance) (who leads whom), [10.4 VAR](/10_4_var) and the regression $F$-test.

## The Problem: Correlation Has No Arrow

Money supply and GDP move together. Does money drive output, does output drive money, or does something else drive both? A correlation coefficient cannot say: $\text{Corr}(X, Y) = \text{Corr}(Y, X)$.

Time series give you one extra clue: **order in time**. A cause should come before its effect. So ask a sharper question:

- If you already know the whole past of GDP, does also knowing past money supply make your GDP forecasts better?
- And the other way round?

That question has a clean statistical test.

## The Idea: Does X's Past Shrink Y's Forecast Error?

**Definition (Granger, 1969).** $X$ Granger-causes $Y$ if

:::formula granger-def | Granger causality
$$\text{MSE}\big(\hat Y_t \mid Y_{t-1}, Y_{t-2}, \dots, X_{t-1}, X_{t-2}, \dots\big) < \text{MSE}\big(\hat Y_t \mid Y_{t-1}, Y_{t-2}, \dots\big).$$

*Derive it:* $X$ Granger-causes $Y$ if adding $X$'s past makes the forecast of $Y$ strictly better.
:::

This is the same idea as the "related series" example in [the matrix toolkit](/10_1_matrix_toolkit), where knowing $X$ cut the forecast error of $Y$ from 1.64 to 1. In a [VAR](/10_4_var), "$X$ does not Granger-cause $Y$" means every coefficient on lagged $X$ in $Y$'s equation is zero (in a VAR(1), $\phi_{12} = 0$).

:::analogy
A weather forecaster's announcement "Granger-causes" rain: hearing it improves your rain prediction, and it comes before the rain. But the forecaster does not make it rain. Both are driven by the atmosphere. Granger causality detects useful *lead*, not physical cause.
:::

:::warn
**Not real causation.** Granger causality can appear without any causal mechanism:
- **A third variable** drives both, with $X$ reacting faster (the atmosphere drives both the forecast and the rain).
- **Anticipation**: stock prices Granger-cause reported earnings, because markets price in expected earnings before they are announced.

So "money Granger-causes GDP" means "money helps predict GDP", nothing more.
:::

The picture behind the idea: when $x$ moves first, its past helps forecast $y$.

<<SVG:lead_lag:compact>>

:::try Forecasting $Y$ from its own past gives MSE 2.0; adding $X$'s past gives 1.6. Forecasting $X$ from its own past gives 1.0; adding $Y$'s past also gives 1.0. Who Granger-causes whom?
:::ans
**Step 1.** For $Y$: $1.6 < 2.0$, a 20% cut. **$X$ Granger-causes $Y$.**

**Step 2.** For $X$: $1.0 = 1.0$, no improvement. $Y$ does **not** Granger-cause $X$.

**Step 3.** One-way causality from $X$ to $Y$. (It means "helps predict", not "physically causes".)
:::
:::

## The Test: Two Regressions

**Unrestricted** (own lags and $X$'s lags):

$$Y_t = \alpha + \sum_{i=1}^p\beta_iY_{t-i} + \sum_{j=1}^p\gamma_jX_{t-j} + \epsilon_t.$$

**Restricted** (own lags only):

$$Y_t = \alpha + \sum_{i=1}^p\beta_iY_{t-i} + \epsilon_t.$$

$H_0$: $\gamma_1 = \cdots = \gamma_p = 0$ ($X$ does not Granger-cause $Y$). $H_1$: at least one $\gamma_j \ne 0$.

Adding regressors can only lower the residual sum of squares, so $RSS_R \ge RSS_U$. The question is whether the drop is **bigger than chance**:

:::formula granger-f | Granger causality F-test
$$F = \frac{(RSS_R - RSS_U)/p}{RSS_U/(T - 2p - 1)} \sim F_{p,\ T-2p-1}$$

*Derive it:* compare the regression without $X$'s lags (restricted) with the one that has them: $p$ restrictions and $T - 2p - 1$ residual degrees of freedom.
:::

$$W = T\,\frac{RSS_R - RSS_U}{RSS_U} \sim \chi^2_p \text{ (large samples)}$$

**Reading the formula.** The numerator is the drop in error per added lag of $X$. The denominator is the noise level per remaining degree of freedom. $T$ is the number of usable observations, and $T - 2p - 1$ is what is left after the unrestricted model spends $1 + p + p$ coefficients. Big $F$: $X$'s past explains much more than noise would, so reject $H_0$.

:::try $T = 100$, $p = 2$ lags, $RSS_R = 120$, $RSS_U = 110$. Does $X$ Granger-cause $Y$ at 5%? ($F_{2,95} = 3.09$)
:::ans
**Step 1. Numerator:** $\frac{120 - 110}{2} = 5$.

**Step 2. Denominator:** $\frac{110}{100 - 4 - 1} = \frac{110}{95} = 1.158$.

**Step 3.** $F = \frac{5}{1.158} = 4.32 > 3.09$: reject "no causality". $X$ Granger-causes $Y$.
:::
:::

### Worked example

$T = 100$, $p = 2$, $RSS_R = 150$, $RSS_U = 135$; 5% critical value $F_{2,95} = 3.09$.

1. Drop per restriction: $(150 - 135)/2 = 7.5$.
2. Noise level: $135/(100 - 5) = 135/95 = 1.421$.
3. $F = 7.5/1.421 = 5.28 > 3.09$, so **reject $H_0$** ($p \approx 0.007$): $X$ Granger-causes $Y$.
4. Wald version: $W = 100 \times 15/135 = 11.11 > \chi^2_{2,0.95} = 5.99$. Same conclusion.

**Always test both directions.** Rejecting in both is **feedback**. In the lecture's simulation ($X_t = 0.5X_{t-1} + u_t$, $Y_t = 0.5Y_{t-1} + 0.4X_{t-1} + e_t$, $T = 200$), $X \to Y$ gives $F = 34.6$ while $Y \to X$ gives $F = 1.88$ ($p = 0.17$): the test recovers the true one-way structure.

**Real example (MSE 2026 Q11).** US quarterly consumption growth and income growth, 1950–2000: consumption $\to$ income has $F = 18.15$ ($p < 0.001$) at one lag, and stays significant at 2 and 4 lags; income $\to$ consumption ($F = 8.03$ at one lag) weakens with more lags. Feedback, dominated by consumption leading income, consistent with forward-looking consumers. Note that conclusions can depend on $p$.

## Assumptions and What to Do When They Fail

- **Stationarity.** With I(1) levels the $F$-test has a non-standard distribution (a cousin of [spurious regression](/11_1_spurious_cointegration)). Difference first.
- **Lag length.** Choose $p$ by AIC or BIC and check that the answer survives other choices.
- **No omitted driver.** A third variable $Z$ can create spurious Granger causality; include it in a bigger VAR.
- **Data frequency.** A link that takes a month can look instantaneous in quarterly data.
- **Cointegration.** If $X$ and $Y$ are cointegrated, a VAR in differences **omits the error correction term**. Use a VECM instead.

### Short-run and long-run causality in a VECM (UPES 2021 Q18)

$$\nabla Y_t = \mu + \alpha_y\hat u_{t-1} + \sum_i\phi_i\nabla Y_{t-i} + \sum_j\gamma_j\nabla X_{t-j} + \epsilon_t$$

- **Short-run causality** $X \to Y$: $F$-test of $\gamma_j = 0$ for all $j$.
- **Long-run causality**: $t$-test of $\alpha_y = 0$. If $Y$ responds to last period's gap from equilibrium (which involves $X$), then $X$ affects $Y$ in the long run through the [error correction](/11_2_ecm) channel.
- **Joint**: test both together.

Pepper prices: black $\to$ white in the short run ($F = 25.3$ at lag 1, $p < 0.001$; reverse not significant), while the long-run correction runs mainly through black prices (ECT significant in the $\nabla B$ equation, $t = 2.05$). Ignoring the ECT would miss that channel.

**Toda–Yamamoto** is the alternative for non-stationary levels: fit a VAR in levels with $p + d_{\max}$ lags ($d_{\max}$ = highest order of integration) and Wald-test only the first $p$ lags of $X$. The extra lags restore a standard $\chi^2$ distribution.

## Haugh–Pierce: Causality from Cross-Correlations

A test that never fits the joint model:

1. **Prewhiten** each series: fit a univariate ARIMA to $X$ and to $Y$ separately, keep the residuals $\hat u_t$ (from $X$) and $\hat v_t$ (from $Y$).
2. Compute their cross-correlations $\hat\rho_{uv}(k)$ for lags $k = 1, \dots, K$ in the direction you are testing.
3. Form

:::formula haugh-pierce | Haugh–Pierce statistic
$$Q = T\sum_{k=1}^K\hat\rho_{uv}^2(k) \sim \chi^2_K \text{ under } H_0 \text{ (no causality)}.$$

*Derive it:* prewhiten both series to residuals $u$ and $v$. With no causality each cross-correlation is roughly $N(0, 1/T)$, so the sum of $K$ squares times $T$ is $\chi^2_K$.
:::

**Why prewhiten?** Two independent but strongly autocorrelated series have sample cross-correlations with variance far above $1/T$ ([cross-covariance lesson](/10_2_cross_covariance)), so spurious spikes appear. After prewhitening, each $\hat\rho_{uv}(k)$ is approximately $N(0, 1/T)$, so $T\hat\rho^2(k) \approx \chi^2_1$, independent across $k$, and their sum is $\chi^2_K$: the same logic as the Box–Pierce test.

**Example.** $T = 150$, residual cross-correlations $0.20, 0.10, -0.05$ at lags 1–3:

$$Q = 150(0.04 + 0.01 + 0.0025) = 7.875 > \chi^2_{3,0.95} = 7.81.$$

Reject at 5%, but only just ($p \approx 0.049$): borderline evidence of causality.

:::try $T = 100$; prewhitened cross-correlations at lags 1–3 are $0.25$, $-0.10$, $0.15$. Test for causality at 5% ($\chi^2_{3} = 7.81$).
:::ans
**Step 1. Squares:** $0.0625 + 0.01 + 0.0225 = 0.095$.

**Step 2.** $Q = 100 \times 0.095 = 9.5$.

**Step 3.** $9.5 > 7.81$: reject $H_0$; there is a lead–lag link. (Each $\hat\rho$ alone is compared with $\pm 2/\sqrt{100} = \pm 0.2$: only lag 1 sticks out.)
:::
:::

## Hsiao's FPE Procedure: Let the Data Pick the Lags

The plain $F$-test needs you to choose $p$ arbitrarily. Hsiao (1981) chooses the lags with Akaike's **final prediction error**, an estimate of out-of-sample one-step MSE that penalises the number of coefficients $k$:

:::formula fpe | Final prediction error (Hsiao)
$$\text{FPE} = \frac{T + k}{T - k}\cdot\frac{RSS}{T}.$$

*Derive it:* the residual variance $RSS/T$, inflated by $(T + k)/(T - k)$ to pay for estimating $k$ parameters.
:::

1. Fit AR($m$) models for $Y$, $m = 0, \dots, M$; pick $m^*$ minimising FPE.
2. Keep $m^*$ own lags, add $n = 1, \dots, N$ lags of $X$; pick $n^*$ minimising $\text{FPE}(m^*, n)$.
3. If $\text{FPE}(m^*, n^*) < \text{FPE}(m^*)$, $X$ Granger-causes $Y$ (it improves predictions); otherwise not.

Consumption and income (lecture): income $\to$ consumption cuts FPE from $0.5153$ to $0.5095$ (about 1%); consumption $\to$ income cuts it from $0.7623$ to $0.7004$ (about 8%). Feedback, dominated by consumption leading income, matching the $F$-tests and Haugh–Pierce.

:::try $T = 50$. Model A: $k = 2$, $RSS = 100$. Model B: $k = 4$, $RSS = 95$. Which has the lower FPE?
:::ans
**Step 1. A:** $\frac{52}{48} \times \frac{100}{50} = 1.0833 \times 2 = 2.167$.

**Step 2. B:** $\frac{54}{46} \times \frac{95}{50} = 1.1739 \times 1.9 = 2.230$.

**Step 3.** **A wins**: B's lower RSS does not pay for its two extra parameters.
:::
:::

:::key
- $X$ Granger-causes $Y$ if lagged $X$ lowers the forecast MSE of $Y$ given $Y$'s own past. Predictive, not structural.
- Test: $F = \frac{(RSS_R - RSS_U)/p}{RSS_U/(T-2p-1)}$ or $W = T\frac{RSS_R - RSS_U}{RSS_U} \sim \chi^2_p$; $H_0$: all lagged-$X$ coefficients zero. Test both directions.
- Needs stationary data, a sensible $p$, no omitted driver. Cointegrated: use a VECM; short-run = lagged $\nabla X$ ($F$), long-run = ECT ($t$).
- Haugh–Pierce: prewhiten, then $Q = T\sum\hat\rho_{uv}^2(k) \sim \chi^2_K$.
- Hsiao: choose own lags, then $X$ lags, by FPE; causality if FPE falls.
:::

:::mistakes
- Saying "Granger causality proves $X$ causes $Y$". It proves predictive content only.
- Running the test on I(1) levels with ordinary $F$ tables.
- Testing only one direction and missing feedback.
- Using a VAR in differences for cointegrated series, which drops the long-run (ECT) channel.
- Computing Haugh–Pierce on raw, autocorrelated series without prewhitening.
- Getting the denominator degrees of freedom wrong: it is $T - 2p - 1$ for the unrestricted model with a constant, $p$ own lags and $p$ lags of $X$.
:::

:::exam
- "What is Granger causality? How are VARs used to detect it? Give a real example." (MSE 2026 Q11.) Definition, zero restrictions on lagged $X$ in $Y$'s VAR equation, Wald/$F$-test, consumption–income example, the not-real-causation caveat.
- "Test whether money Granger-causes GDP. If both are I(1) and cointegrated, how do you test long-run causality?" (UPES 2021 Q18.) Differenced regressions and $F$-test; then the VECM with $t$-test on the ECT and $F$-test on lagged $\nabla M$.
- Numericals: compute $F$ from two RSS values; compute Haugh–Pierce $Q$; read a Hsiao FPE table.
:::

:::def
$X$ **Granger-causes** $Y$ if past values of $X$ improve the minimum-MSE prediction of $Y_t$ beyond the information in past $Y$. It is tested by comparing the unrestricted regression of $Y_t$ on $p$ lags of $Y$ and $X$ with the restricted one without $X$, using $F = \frac{(RSS_R - RSS_U)/p}{RSS_U/(T-2p-1)} \sim F_{p,T-2p-1}$ under $H_0$: all coefficients on lagged $X$ are zero. It indicates predictive precedence, not true causation.
:::

## Quick Check

:::q Q1 · $T = 120$ usable observations, $p = 3$, $RSS_R = 200$, $RSS_U = 190$. Does $X$ Granger-cause $Y$ at 5%? ($F_{3,113,0.95} = 2.68$)
:::ans
**Step 1. Hypotheses.** $H_0$: the $p = 3$ coefficients on lagged $X$ are all zero ($X$ does not Granger-cause $Y$).

**Step 2. Degrees of freedom.** The unrestricted model has $2p + 1 = 7$ coefficients (3 lags of $Y$, 3 of $X$, a constant), so the denominator df is $120 - 7 = 113$.

**Step 3. $F$-statistic:**
$$F = \frac{(RSS_R - RSS_U)/p}{RSS_U/(T - 2p - 1)} = \frac{(200 - 190)/3}{190/113} = \frac{3.333}{1.681} = 1.98.$$

**Step 4. Compare:** $1.98 < 2.68$.

**Answer:** **do not reject** $H_0$: no evidence that $X$ Granger-causes $Y$ at 5%. (Wald version: $W = T(RSS_R - RSS_U)/RSS_U = 120 \times 10/190 = 6.32 < \chi^2_{3,0.95} = 7.81$, same answer.)
:::
:::

:::q Q2 · In a Hsiao procedure, $\text{FPE}(m^*) = 1.20$ and the best model adding lags of $X$ has FPE $1.25$. Conclusion?
:::ans
**Step 1. What FPE measures:** the expected one-step forecast error variance, including a penalty for estimated coefficients. Smaller is better.

**Step 2. Compare:** with $X$: 1.25; without: 1.20. Adding $X$ **raises** it.

**Step 3. Meaning:** the better in-sample fit does not pay for the extra coefficients, so $X$ does not improve out-of-sample prediction.

**Answer:** $X$ does **not** Granger-cause $Y$.
:::
:::

:::q Q3 · $X$ and $Y$ are I(1) and cointegrated. Why is a Granger test on a VAR in first differences inadequate, and what are the two channels of causality?
:::ans
**Step 1. What the differenced VAR leaves out.** With cointegration, the correct model contains the error-correction term $\hat u_{t-1}$ ([lesson 11.2](/11_2_ecm)). A VAR in differences omits it: it is misspecified and ignores the long-run relationship.

**Step 2. Use a VECM instead:**
$$\nabla Y_t = \mu + \alpha_y\hat u_{t-1} + \sum\phi_i\nabla Y_{t-i} + \sum\gamma_j\nabla X_{t-j} + \epsilon_t.$$

**Step 3. Two channels:**
- **Short-run** causality: $F$-test that all $\gamma_j = 0$ (lagged changes of $X$ help).
- **Long-run** causality: $t$-test that $\alpha_y = 0$ ($Y$ adjusts to the gap with $X$).

**Answer:** test both channels in a VECM; a differenced VAR misses the long-run channel.
:::
:::
