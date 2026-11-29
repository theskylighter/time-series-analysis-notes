**The ADF test rewrites an AR model so that "is there a unit root?" becomes "is the coefficient on yesterday's level zero?", then tests that coefficient against special Dickey–Fuller critical values. KPSS asks the same question with the hypotheses swapped, and the variance-ratio test checks whether $q$-step changes are $q$ times as variable as one-step changes.** Each test is a short derivation plus one number to compare.

*You need:* [6.2 Unit Roots](/06_2_unit_roots) and simple regression (slope $= S_{xy}/S_{xx}$, standard error $= \sqrt{s^2/S_{xx}}$).

## The Problem: Plugging In B = 1 Needs the True φ

In [Random Walks and Unit Roots](/06_2_unit_roots) you detected a unit root by checking $\phi(1) = 0$. That works when the coefficients are given. With data, you only have **estimates**: you never get $\hat\phi = 1.000$ exactly. Is $\hat\phi = 0.96$ a unit root plus sampling noise, or a stationary but persistent series?

- You need a hypothesis test, with a null, a statistic and a critical value.
- The obvious statistic, $(\hat\phi - 1)/\text{se}(\hat\phi)$, turns out **not** to follow the $t$-distribution, so the usual table gives wrong answers.
- And because $\phi = 0.99$ looks so much like $\phi = 1$, any test will struggle.

## The Idea: Rewrite the Model in Changes

Start with an AR(1), $Y_t = \phi Y_{t-1} + e_t$, and **subtract $Y_{t-1}$ from both sides**:

$$Y_t - Y_{t-1} = \phi Y_{t-1} - Y_{t-1} + e_t$$

$$\nabla Y_t = (\phi - 1)Y_{t-1} + e_t = \gamma Y_{t-1} + e_t, \qquad \gamma = \phi - 1.$$

Now the question has a single number in it:

- Unit root, $\phi = 1$, is the same as $\gamma = 0$.
- Stationary, $\phi < 1$, is the same as $\gamma < 0$.

**Read it in words.** $\gamma < 0$ says: "if the level was high yesterday ($Y_{t-1}$ large), today's change tends to be negative". That is **mean reversion**, a pull back home. $\gamma = 0$ says yesterday's level has no pull at all: the change is pure noise, which is a random walk.

:::analogy
A ball in a bowl versus a ball on a flat table. In the bowl, the further the ball is from the centre, the harder it is pushed back ($\gamma < 0$). On the table nothing pushes it anywhere: every nudge moves it to a new resting place ($\gamma = 0$). The ADF test regresses "how far the ball moved" on "where it was" and asks whether there is any slope.
:::

Here is that regression on simulated data:

<<SVG:adf_idea>>

## Deriving the ADF Regression from an AR(2)

Real series need more lags, so do the same trick on $Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + e_t$. This is a classic "show that".

1. Subtract $Y_{t-1}$ from both sides:

$$\nabla Y_t = (\phi_1 - 1)Y_{t-1} + \phi_2 Y_{t-2} + e_t.$$

2. Add and subtract $\phi_2 Y_{t-1}$ on the right:

$$\nabla Y_t = (\phi_1 + \phi_2 - 1)Y_{t-1} - \phi_2 Y_{t-1} + \phi_2 Y_{t-2} + e_t.$$

3. Group the last two terms: $-\phi_2(Y_{t-1} - Y_{t-2}) = -\phi_2 \nabla Y_{t-1}$. So

$$\nabla Y_t = \gamma Y_{t-1} + \delta_1 \nabla Y_{t-1} + e_t, \qquad \gamma = \phi_1 + \phi_2 - 1, \quad \delta_1 = -\phi_2.$$

4. **Check** by expanding back: $(\phi_1+\phi_2-1)Y_{t-1} - \phi_2 Y_{t-1} + \phi_2 Y_{t-2} = (\phi_1 - 1)Y_{t-1} + \phi_2 Y_{t-2}$. Correct.

5. **Why $\gamma$ is the right thing to test.** The AR polynomial is $\phi(B) = 1 - \phi_1 B - \phi_2 B^2$, so $\phi(1) = 1 - \phi_1 - \phi_2 = -\gamma$. Hence

$$\gamma = 0 \iff \phi(1) = 0 \iff \text{unit root}.$$

The extra term $\delta_1 \nabla Y_{t-1}$ is the **augmentation** (the "A" in ADF). An AR($p$) gives $p - 1$ lagged differences. They soak up the short-run autocorrelation, so the error $e_t$ is white noise and the test is valid.

For example, $Y_t = 1.5Y_{t-1} - 0.5Y_{t-2} + e_t$ has $\gamma = 1.5 - 0.5 - 1 = 0$: a unit root, agreeing with the factorisation $(1-B)(1-0.5B)$.

## The Test

**Regression** (with $k$ lagged differences, $k$ usually chosen by AIC, [lesson 7.1](/07_1_information_criteria)):

:::formula adf | ADF regression
$$\nabla Y_t = \alpha + \beta t + \gamma Y_{t-1} + \sum_{i=1}^{k}\delta_i \nabla Y_{t-i} + e_t.$$

*Derive it:* subtract $Y_{t-1}$ from both sides of the AR($p$) and regroup. The coefficient on $Y_{t-1}$ is $\gamma = -\phi(1)$, so $\gamma = 0$ exactly when there is a unit root.
:::

Include $\alpha$ (a constant) if the series has a non-zero mean, and $\beta t$ if it trends.

- $H_0: \gamma = 0$ (unit root, non-stationary) against $H_1: \gamma < 0$ (stationary). The test is **one-sided**.
- **Statistic:** $\text{DF} = \hat\gamma / \text{se}(\hat\gamma)$.
- **Compare with Dickey–Fuller critical values**, not the $t$-table. At 5%: about $-2.86$ with a constant (large $n$; $-2.89$ at $n = 100$), about $-3.41$ with a constant and trend.
- **Reject $H_0$** when the statistic is **more negative** than the critical value. Then the series is stationary.

:::try Rewrite the AR(2) $Y_t = 1.2Y_{t-1} - 0.2Y_{t-2} + e_t$ in ADF form. Find $\gamma$ and $\delta_1$. Is there a unit root?
:::ans
**Step 1. Subtract $Y_{t-1}$:** $\nabla Y_t = 0.2Y_{t-1} - 0.2Y_{t-2} + e_t$.

**Step 2. Write $Y_{t-2} = Y_{t-1} - \nabla Y_{t-1}$:** $\nabla Y_t = 0.2Y_{t-1} - 0.2Y_{t-1} + 0.2\nabla Y_{t-1} + e_t = 0\cdot Y_{t-1} + 0.2\nabla Y_{t-1} + e_t$.

**Step 3. Read off:** $\gamma = \phi_1 + \phi_2 - 1 = 1.2 - 0.2 - 1 = 0$ and $\delta_1 = -\phi_2 = 0.2$.

**Answer:** $\gamma = 0$, so there **is** a unit root: $\nabla Y_t = 0.2\nabla Y_{t-1} + e_t$, an AR(1) in the changes (ARIMA(1,1,0)).
:::
:::

### Why not the t-table?

Under $H_0$ the regressor $Y_{t-1}$ is itself a random walk: its variance grows with $t$. The usual argument that a $t$-ratio is approximately normal relies on stationary regressors, so it breaks down. The statistic follows the **Dickey–Fuller distribution**, which is skewed to the left. Its 5% point is about $-2.86$, far below the normal's $-1.645$. Using the $t$-table would reject a true unit root much too often.

### A Dickey–Fuller test by hand (slide example)

$y = 10, 12, 11, 13, 12, 14, 13, 15, 14, 16$ ($n = 10$). Regress $\nabla y_t$ on a constant and $y_{t-1}$ (9 pairs, $k = 0$):

*Step 1. The pairs and their means.* $x = y_{t-1}$ and the response is the change $\nabla y_t$. $\bar x = 114/9 = 12.667$; the changes add to 6, so their mean is $6/9 = 0.667$.

*Step 2. Deviations, squares and cross-products:*

| $x = y_{t-1}$ | $\nabla y_t$ | $x - 12.667$ | $\nabla y - 0.667$ | $(x - \bar x)^2$ | product |
|---|---|---|---|---|---|
| 10 | 2 | $-2.667$ | 1.333 | 7.111 | $-3.556$ |
| 12 | $-1$ | $-0.667$ | $-1.667$ | 0.444 | 1.111 |
| 11 | 2 | $-1.667$ | 1.333 | 2.778 | $-2.222$ |
| 13 | $-1$ | 0.333 | $-1.667$ | 0.111 | $-0.556$ |
| 12 | 2 | $-0.667$ | 1.333 | 0.444 | $-0.889$ |
| 14 | $-1$ | 1.333 | $-1.667$ | 1.778 | $-2.222$ |
| 13 | 2 | 0.333 | 1.333 | 0.111 | 0.444 |
| 15 | $-1$ | 2.333 | $-1.667$ | 5.444 | $-3.889$ |
| 14 | 2 | 1.333 | 1.333 | 1.778 | 1.778 |
| **sum** | | | | $S_{xx} = 20$ | $S_{xy} = -10$ |

*Step 3. Slope and intercept:* $\hat\gamma = S_{xy}/S_{xx} = -10/20 = -0.5$; intercept $= 0.667 - (-0.5)(12.667) = 0.667 + 6.333 = 7.0$.

*Step 4. Residuals* $\nabla y_t - (7 - 0.5x)$: $0, -2, 0.5, -1.5, 1, -1, 1.5, -0.5, 2$. Their squares add to $0 + 4 + 0.25 + 2.25 + 1 + 1 + 2.25 + 0.25 + 4 = 15$.

*Step 5. Standard error.* Two coefficients were estimated from 9 points, so $s^2 = 15/(9 - 2) = 2.14$ and $\text{se}(\hat\gamma) = \sqrt{s^2/S_{xx}} = \sqrt{2.14/20} = \sqrt{0.107} = 0.327$.

*Step 6. Statistic:* $\text{DF} = \hat\gamma/\text{se} = -0.5/0.327 = -1.53$.

For $n = 10$ the 5% critical value is about $-3.0$ or lower. $-1.53$ is far above it: **do not reject** the unit root ($p = 0.52$). The saw-tooth data look mean-reverting, but ten points carry almost no evidence. (The slide prints the standard error as "2.14/20 = 0.327": the square root is missing in the formula, the number is right.)

### Low power: "fail to reject" is not "proved"

The slides simulated $Y_t = \phi Y_{t-1} + e_t$ with $n = 100$, 1000 samples, 5% critical value $-2.89$:

| $\phi$ | 1 (unit root) | 0.95 | 0.90 | 0.80 | 0.50 |
|---|---|---|---|---|---|
| rejection rate | 0.049 | 0.125 | 0.324 | 0.88 | 1.00 |
| mean DF statistic | $-1.49$ | $-2.12$ | $-2.65$ | $-3.57$ | $-5.85$ |

- **Size is right:** with a true unit root it rejects 4.9% of the time.
- **Power is poor near 1:** a stationary series with $\phi = 0.95$ is correctly called stationary only 12.5% of the time. So a non-rejection may just mean "persistent but stationary". This is the $\phi = 0.99$ problem from [the previous lesson](/06_2_unit_roots).

## KPSS: the Same Question, Hypotheses Reversed

The **KPSS** test takes $H_0$: **stationary** and $H_1$: unit root. Because a test only "proves" things by rejecting, the two tests complement each other:

| ADF ($H_0$ unit root) | KPSS ($H_0$ stationary) | Verdict |
|---|---|---|
| rejects | does not reject | stationary |
| does not reject | rejects | unit root |
| does not reject | does not reject | data not informative enough |
| rejects | rejects | something else: e.g. a structural break |

The slides' Nile flow is the last case: ADF $p = 0.001$ (rejects unit root) and KPSS $p = 0.01$ (rejects stationarity). The river's level shifted around 1899 (a dam), and a break confuses both tests. **When tests conflict, plot the data and think.** Another lesson from the same table: log S&P 500 prices have a unit root (ADF $p = 0.79$) while returns, $\nabla \log P$, are clearly stationary (ADF $-22.1$). That is why finance works with returns.

## The Variance-Ratio Test

**Idea.** For a random walk, the change over $q$ steps is the sum of $q$ independent one-step changes:

$$Y_t - Y_{t-q} = e_t + e_{t-1} + \cdots + e_{t-q+1}.$$

Independent pieces add their variances, so $\text{Var}(Y_t - Y_{t-q}) = q\sigma^2 = q\,\text{Var}(Y_t - Y_{t-1})$. Define

:::formula variance-ratio | Variance ratio
$$VR(q) = \frac{\text{Var}(Y_t - Y_{t-q})}{q\,\text{Var}(Y_t - Y_{t-1})}.$$

*Derive it:* for a random walk $Y_t - Y_{t-q}$ is a sum of $q$ shocks, so its variance is $q$ times the one-step variance and $VR(q) = 1$.
:::

Then $VR(q) = 1$ for a random walk. The slide's hypotheses are $H_0$: random walk against $H_1$: not a random walk.

**What if the changes are correlated?** Let the one-step changes $\nabla Y_t$ be stationary with variance $\gamma_0$ and autocorrelations $\rho_k$. Using the variance of a sum ([Means, Variances and Sums](/03_5_mean_variance_tricks)), for $q = 2$:

$$\text{Var}(\nabla Y_t + \nabla Y_{t-1}) = \gamma_0 + \gamma_0 + 2\gamma_1 = 2\gamma_0(1 + \rho_1).$$

Divide by $2\gamma_0$:

:::try $Y_t$ is a random walk with $\sigma^2 = 2$. Find $\text{Var}(Y_t - Y_{t-4})$ and $VR(4)$.
:::ans
**Step 1.** $Y_t - Y_{t-4} = e_t + e_{t-1} + e_{t-2} + e_{t-3}$, four uncorrelated shocks: variance $4 \times 2 = 8$.

**Step 2.** One-step change $Y_t - Y_{t-1} = e_t$: variance $2$.

**Step 3.** $VR(4) = \frac{8}{4 \times 2} = 1$, exactly what a random walk gives.
:::
:::

:::formula vr2 | Variance ratio at q = 2
$$VR(2) = 1 + \rho_1.$$

*Derive it:* the variance of two consecutive differences is $2\gamma_0(1 + \rho_1)$; divide by $2\gamma_0$.
:::

In general, summing the whole $q \times q$ covariance table gives $VR(q) = 1 + 2\sum_{k=1}^{q-1}\left(1 - \frac{k}{q}\right)\rho_k$. So:

- $VR < 1$: changes are negatively correlated; moves tend to reverse (**mean reversion**).
- $VR > 1$: changes are positively correlated; moves tend to continue (**momentum**).

**Worked by hand (slide practice).** $y = 1, 3, 2, 4, 3, 5, 4$:

- One-step changes: $2, -1, 2, -1, 2, -1$. Mean $0.5$, deviations $\pm 1.5$, variance (divisor $n - 1 = 5$) $= 6(2.25)/5 = 2.7$.
- Two-step changes: $1, 1, 1, 1, 1$. Variance $0$.
- $VR(2) = 0/(2 \times 2.7) = 0$: perfect mean reversion, a saw-tooth around a rising trend. (Consistent with $VR(2) = 1 + \rho_1$: the changes alternate, so $\rho_1 \approx -1$.)

A second slide example, $y = 0, 1, 3, 2, 5, 4, 6, 9$: one-step variance $2.905$, two-step variance $2.267$, so $VR(2) = 2.267/(2 \times 2.905) = 0.39$.

Strictly, rejecting $VR = 1$ only says "not a random walk", which covers stationary series but also trending or momentum series.

:::try The one-step changes of a price have lag-1 autocorrelation $\rho_1 = -0.4$. Find $VR(2)$ and interpret it.
:::ans
**Step 1.** Two-step change $= \nabla Y_t + \nabla Y_{t-1}$: variance $\gamma_0 + \gamma_0 + 2\gamma_1 = 2\gamma_0(1 + \rho_1)$.

**Step 2.** Divide by $2\gamma_0$: $VR(2) = 1 + \rho_1 = 1 - 0.4 = 0.6$.

**Step 3. Interpret.** $VR < 1$: moves partly reverse (**mean reversion**). Two-step changes are smaller than two independent steps would be.
:::
:::

:::key
- ADF: subtract $Y_{t-1}$ to get $\nabla Y_t = \gamma Y_{t-1} + \sum \delta_i \nabla Y_{t-i} + e_t$, with $\gamma = \phi_1 + \cdots + \phi_p - 1 = -\phi(1)$.
- $H_0: \gamma = 0$ (unit root) vs $H_1: \gamma < 0$; reject if $\hat\gamma/\text{se}$ is below the DF critical value ($\approx -2.86$ constant, $-3.41$ trend).
- DF critical values, not $t$: under $H_0$ the regressor is a random walk.
- Low power near $\phi = 1$: failing to reject is not proof of a unit root.
- KPSS has $H_0$: stationary. Use both; if both reject, suspect a break.
- $VR(q) = 1$ for a random walk; $VR(2) = 1 + \rho_1$ of the changes.
:::

:::mistakes
- Swapping the hypotheses. ADF's null is the **unit root**. A small $p$-value means stationary.
- Comparing the DF statistic with $\pm 1.96$ or the $t$-table.
- Treating the test as two-sided. Only a **negative** $\hat\gamma$ far from zero rejects.
- Writing $\gamma = \phi_1 - 1$ for an AR(2). It is $\phi_1 + \phi_2 - 1$: all the AR coefficients, minus 1.
- Concluding "unit root" from a non-rejection with a short sample.
- In the variance ratio, forgetting the factor $q$ in the denominator.
:::

:::exam
- "Derive the ADF regression from an AR(1) / AR(2) and state the hypotheses."
- "Why can't the ordinary $t$-table be used?": regressor is non-stationary under $H_0$; DF distribution is left-skewed.
- Numerical: "$\hat\gamma = -0.08$, $\text{se} = 0.04$, $n = 250$, constant, 5% critical value $-2.88$: conclusion?" (Q1 below).
- (UPES 2021) "Specify the ADF regression for a trending GDP series with optimal lag 2" (Q2 below), and "if $\beta < 0$ and significant by DF critical values, what is the order of integration?" (rejecting the unit root means $I(0)$).
- "Compute $VR(2)$ for the data …" and "why is $VR(q) = 1$ for a random walk?"
:::

:::def
The **augmented Dickey–Fuller test** fits $\nabla Y_t = \alpha + \beta t + \gamma Y_{t-1} + \sum_{i=1}^{k}\delta_i\nabla Y_{t-i} + e_t$ and tests $H_0: \gamma = 0$ (unit root) against $H_1: \gamma < 0$ (stationary) using $\hat\gamma/\text{se}(\hat\gamma)$, which under $H_0$ follows the Dickey–Fuller distribution rather than the $t$-distribution. The **variance ratio** is $VR(q) = \frac{\text{Var}(Y_t - Y_{t-q})}{q\,\text{Var}(Y_t - Y_{t-1})}$, equal to 1 for a random walk.
:::

## Quick Check

:::q Q1 · (Slide practice) An ADF regression with a constant gives $\hat\gamma = -0.08$, $\text{se} = 0.04$, $n = 250$. The 5% DF critical value is $-2.88$. Conclude.
:::ans
**Step 1. Hypotheses:** $H_0: \gamma = 0$ (unit root) against $H_1: \gamma < 0$ (stationary). One-sided.

**Step 2. Statistic:** $\text{DF} = \hat\gamma/\text{se}(\hat\gamma) = -0.08/0.04 = -2.0$.

**Step 3. Compare:** reject only if DF is **below** $-2.88$. Here $-2.0 > -2.88$: not negative enough.

**Answer:** **do not reject** $H_0$: no evidence against a unit root. Note that $-2.0$ would have "rejected" with the normal table ($-1.645$): exactly the mistake the DF table prevents.
:::
:::

:::q Q2 · (UPES 2021) Write the ADF regression for a trending GDP series with optimal lag length 2, and state what you test.
:::ans
**Step 1. Deterministic terms.** GDP trends, so include a constant $\alpha$ and a trend $\beta t$.

**Step 2. Augmentation.** Lag length 2 means two lagged differences.

**Step 3. The regression:**
$$\nabla Y_t = \alpha + \beta t + \gamma Y_{t-1} + \delta_1\nabla Y_{t-1} + \delta_2\nabla Y_{t-2} + e_t.$$

**Step 4. The test.** $H_0: \gamma = 0$ (unit root) against $H_1: \gamma < 0$ (trend-stationary). Compare $\hat\gamma/\text{se}(\hat\gamma)$ with the DF critical value **with trend**, about $-3.41$ at 5%.

**Answer:** the regression in Step 3, testing whether $\gamma = 0$.
:::
:::

:::q Q3 · The one-step changes of a series have lag-1 autocorrelation $0.3$ and no other correlation. Find $VR(2)$ and interpret.
:::ans
**Step 1. Formula:** $VR(2) = 1 + \rho_1$, where $\rho_1$ is the lag-1 autocorrelation of the one-step changes.

**Step 2. Substitute:** $VR(2) = 1 + 0.3 = 1.3$.

**Step 3. Interpret.** $1.3 > 1$: two-step changes are 30% more variable than twice a one-step change. That happens when a rise tends to be followed by another rise (positive correlation in the changes).

**Answer:** $\boxed{VR(2) = 1.3}$: **momentum**, not a random walk.
:::
:::

:::q Q4 · You run both ADF ($H_0$: unit root) and KPSS ($H_0$: stationary). What do you conclude when (a) ADF does not reject and KPSS rejects; (b) ADF rejects and KPSS does not; (c) both reject?
:::ans
**(a)** Both point the same way: **unit root**. Difference the series.

**(b)** Both point the same way: **stationary**. Model it in levels.

**(c)** The tests conflict: each says the other's null is wrong. This often happens with **long memory** (between I(0) and I(1); see Chapter 9) or a structural break. Do not force a choice; look at the plot and consider fractional differencing.

Using the two tests together guards against the ADF's low power: "ADF did not reject" alone is weak evidence of a unit root.
:::
:::
