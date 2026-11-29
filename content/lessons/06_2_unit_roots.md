**A unit root is a random walk hiding inside a bigger model: a factor $(1-B)$ in the AR polynomial. You find it by plugging $B = 1$ into the polynomial, you count how many there are to get $d$, and you remove each one with a difference.** This lesson also explains why a unit root is a problem, and why a deterministic trend needs a different cure.

*You need:* [4.1 The Backshift Operator and Roots](/04_1_backshift_roots) and [6.1 Differencing](/06_1_differencing_trends).

## The Problem: Non-Stationarity You Can't See in the Equation

The random walk $Y_t = Y_{t-1} + e_t$ is obviously non-stationary: you met it in [AR(1) and the Random Walk](/03_6_ar1_random_walk). But the slides give this model:

$$Y_t - 1.9Y_{t-1} + 0.9Y_{t-2} = e_t - 0.5e_{t-1}.$$

It looks like an ordinary ARMA(2,1). Is it stationary? Should you difference it? How many times? Nothing in the equation shouts "random walk". You need a test you can do in two seconds, and an argument for **why** it matters.

## The Idea: Look for the Factor (1 − B)

A random walk in operator form is

$$(1 - B)Y_t = e_t.$$

If a bigger AR polynomial contains $(1-B)$ as a **factor**, the model has a random walk built into it. The factor $(1-B)$ has its root at $z = 1$, which is why it is called a **unit root**. Stationarity needs every AR root strictly outside the unit circle ([Backshift and Roots](/04_1_backshift_roots)); a root exactly on it breaks stationarity.

**The two-second test.** By the factor theorem, $(1 - B)$ divides the polynomial $\phi(B)$ exactly when $\phi(1) = 0$. So: **plug in $B = 1$. If you get zero, there is a unit root.**

:::analogy
Think of $\phi(B)$ as a machine built from parts, each part an AR(1) "spring" $(1 - aB)$ pulling the series back to its mean with strength set by $a$. A part with $a = 1$ is a broken spring: it pulls with zero force. One broken spring is enough to let the whole machine drift away. Plugging in $B = 1$ is how you check whether one of the springs is broken.
:::

## Discover It with the Slide Example

$\phi(B) = 1 - 1.9B + 0.9B^2$.

1. **Plug in $B = 1$:** $1 - 1.9 + 0.9 = 0$. A unit root.
2. **Factor it out.** Since $(1 - B)$ is a factor, write $\phi(B) = (1-B)(1 - cB)$ for some number $c$. Multiply out the right side: $(1-B)(1 - cB) = 1 - cB - B + cB^2 = 1 - (1 + c)B + cB^2$. Match it with $1 - 1.9B + 0.9B^2$:
   - $B^2$ coefficient: $c = 0.9$;
   - $B$ coefficient: $-(1 + c) = -1.9$, and indeed $1 + 0.9 = 1.9$. ✓

   So

$$(1 - 0.9B)(1 - B)Y_t = (1 - 0.5B)e_t.$$

3. **Name the difference.** Let $W_t = (1-B)Y_t = \nabla Y_t$. Then

$$(1 - 0.9B)W_t = (1 - 0.5B)e_t,$$

a stationary ARMA(1,1): its AR root is $1/0.9 = 1.11$, outside the unit circle.
4. **Conclude.** $Y_t$ becomes a stationary ARMA(1,1) after one difference, so $Y_t \sim$ **ARIMA(1,1,1)**.

**Counting rule: the number of unit roots is $d$, the number of differences needed.**

| AR polynomial | Factored | Roots | Conclusion |
|---|---|---|---|
| $1 - 1.9B + 0.9B^2$ | $(1-B)(1-0.9B)$ | 1, 1.11 | one unit root, $d = 1$, ARIMA(1,1,q) |
| $1 - 1.5B + 0.5B^2$ | $(1-B)(1-0.5B)$ | 1, 2 | one unit root, ARIMA(1,1,q) |
| $1 - 2B + B^2$ | $(1-B)^2$ | 1, 1 | double unit root, ARIMA(0,2,q) |
| $1 - 1.5B + 0.56B^2$ | $(1-0.7B)(1-0.8B)$ | 1.43, 1.25 | no unit root, stationary AR(2) |

In the last row, $1 - 1.5 + 0.56 = 0.06 \ne 0$, so there is no unit root, and both roots are outside the unit circle.

## Why Is a Unit Root Bad?

This is a standard "explain" question. Unroll the random walk part ([Unrolling](/03_3_unrolling)): $Y_t = Y_0 + e_1 + e_2 + \cdots + e_t$. Every point follows from that sum.

1. **Shocks are permanent.** Every shock enters with weight 1 forever. Compare an AR(1) with $\phi = 0.5$: after 20 steps a shock has weight $0.5^{20} \approx 10^{-6}$. In a random walk, it still has weight 1.
2. **Variance grows with time.** $\text{Var}(Y_t) = t\sigma^2$, so the series never settles around a mean. The slides' 2000 simulated walks had variances 9.6, 50.0, 100.4, 201.1 at $t = 10, 50, 100, 200$: almost exactly $t$.
3. **Forecast intervals widen without limit.** The Nile ARIMA(0,1,1) forecast standard errors are 143.5, 148.5, 153.4, 158.1, 162.6 for 1 to 5 steps ahead, and they keep growing. A stationary model's intervals level off.
4. **Spurious regression.** Regress one random walk on another, independent one, and you routinely get "significant" slopes and high $R^2$ for a relationship that does not exist ([Spurious Regression and Cointegration](/11_1_spurious_cointegration)).
5. **The sample ACF decays extremely slowly**, because $\text{Corr}(Y_t, Y_{t+k}) = \sqrt{t/(t+k)}$ stays near 1. For $t = 100$, $k = 10$ it is $0.95$.

Points 2 and 3 in one picture (the same figure as in [AR(1) and the Random Walk](/03_6_ar1_random_walk)): the stationary band levels off, while the random walk's keeps widening.

<<SVG:ar1_vs_random_walk_fan:compact>>

## Close to 1 Is Not Equal to 1

An AR(1) with $\phi = 0.99$ has no unit root. Its variance does settle, at

$$\gamma_0 = \frac{\sigma^2}{1-\phi^2} = \frac{1}{1 - 0.9801} = 50.25 \quad (\sigma^2 = 1).$$

But it gets there slowly. Starting from $Y_0 = 0$, the variance at time $t$ is $\gamma_0(1 - \phi^{2t})$, and $1 - 0.99^{200} = 0.87$, $1 - 0.99^{300} = 0.95$: it takes about 150 steps to get close. The slides' simulation (1500 paths) shows exactly this:

| $\phi$ | $t = 10$ | $t = 50$ | $t = 100$ | $t = 199$ | limit $\frac{1}{1-\phi^2}$ |
|---|---|---|---|---|---|
| 0.5 | 1.3 | 1.2 | 1.3 | 1.4 | 1.33 |
| 0.9 | 4.7 | 5.4 | 5.2 | 5.3 | 5.26 |
| 0.99 | 9.4 | 31.9 | 44.0 | 50.4 | 50.25 |
| 1.0 | 10.1 | 54.4 | 107.5 | 203.1 | none |

In a sample of 100 points, $\phi = 0.99$ and $\phi = 1$ look almost the same. That is why [unit-root tests](/06_3_unit_root_tests) have **low power**: they struggle to tell "very persistent" from "permanent".

## Two Kinds of Trend, Two Different Cures

A series can trend upward for two different reasons, and the cure must match the cause.

| | Trend-stationary | Difference-stationary |
|---|---|---|
| Example | $Y_t = 2 + 0.3t + S_t$, $S_t$ stationary | random walk with drift, $Y_t = \delta + Y_{t-1} + e_t$ |
| Trend is | deterministic: a fixed line | stochastic: the sum of all past shocks |
| After a shock | the series returns to the line | the series never returns; the shock shifts the whole future path |
| Right cure | **de-trend** (regress on $t$, keep residuals) | **difference** |

What happens with the **wrong** cure? The slides simulated both (n = 200, 1000 runs) and report the mean lag-1 autocorrelation of what is left:

| | de-trend by regression | difference once |
|---|---|---|
| Trend-stationary series | 0.48 (just $S_t$, an AR(1) with $\phi = 0.5$): correct | $-0.25$: over-differenced |
| Random walk with drift | 0.94: still wanders, a spurious "cycle" | $-0.005$: white noise, correct |

- Differencing a trend-stationary series does remove the trend, but it over-differences the noise and plants a non-invertible MA root (the $-0.5$-type pattern from [Differencing Away Trends](/06_1_differencing_trends)).
- De-trending a random walk does **not** make it stationary: the leftover still has variance growing with $t$.

Here are both kinds, and what each cure leaves behind:

<<SVG:ts_vs_ds>>

Since the two kinds of series can look alike on a plot, you need a formal test to choose. That is the [ADF test](/06_3_unit_root_tests).

:::key
- Unit root = a factor $(1-B)$ in the AR polynomial = an AR root at $z = 1$.
- Detect it: $\phi(1) = 0$. Factor it out; what remains tells you $p$.
- Number of unit roots $= d$; each one is removed by one difference.
- Unit roots mean permanent shocks, variance $\propto t$, ever-widening forecast intervals and spurious regressions ([lesson 11.1](/11_1_spurious_cointegration)).
- $\phi = 0.99$ is stationary but looks like a unit root in short samples.
- Trend-stationary: de-trend. Difference-stationary: difference. The wrong cure leaves damage.
:::

:::mistakes
- Saying a root of $1.11$ is "close to 1, so non-stationary". Stationarity needs $|z| > 1$; $1.11$ passes. Only $|z| = 1$ (or inside) fails.
- Counting the $(1-B)$ factor as part of $p$. In $(1-0.9B)(1-B)Y_t = \dots$, $p = 1$ and $d = 1$, not $p = 2$.
- Thinking "constant mean, so stationary" for a random walk. Its mean is constant; its variance $t\sigma^2$ is not.
- Differencing every trending series. A deterministic trend should be regressed out.
:::

:::exam
- "Identify $p, d, q$ for [model]": plug in $B = 1$, factor, count. (Madras School of Economics 2026: $Y_t = 1.5Y_{t-1} - 0.5Y_{t-2} + e_t$ is ARIMA(1,1,0).)
- "Classify, and check stationarity and invertibility" (STAT 520 final): see Q1 below.
- "Why is a unit root a problem?": the five bullet points above.
- "Distinguish trend-stationary from difference-stationary series and give the remedy for each."
:::

:::def
A process $\phi(B)Y_t = \theta(B)e_t$ has a **unit root** if $\phi(z) = 0$ at $z = 1$, i.e. $\phi(B) = (1-B)\phi^*(B)$. If $\phi(B) = (1-B)^d\phi^*(B)$ with all roots of $\phi^*$ outside the unit circle, then $\nabla^d Y_t$ is a stationary ARMA and $Y_t$ is **integrated of order $d$**, written $I(d)$. A **trend-stationary** series is stationary around a deterministic trend; a **difference-stationary** series becomes stationary only after differencing.
:::

## Quick Check

:::q Q1 · Compare A: $Y_t = 2 + 0.5t + e_t$ and B: $Y_t = 0.5 + Y_{t-1} + e_t$ with $Y_0 = 2$, $\sigma^2 = 1$. Find the mean and variance of each, and the right cure for each.
:::ans
**Step 1. Means.** A: $2 + 0.5t$. B: unroll, $Y_t = 2 + 0.5t + (e_1 + \cdots + e_t)$, so also $2 + 0.5t$. On a plot they trend alike.

**Step 2. Variances.** A: $\text{Var} = 1$ at every $t$ (trend-stationary). B: $t$ shocks add up, $\text{Var} = t$ (unit root).

**Step 3. Cures.** A: **detrend** (subtract $2 + 0.5t$), leaving white noise. Differencing A gives $0.5 + e_t - e_{t-1}$, an over-differenced MA(1) with $\rho_1 = -0.5$. B: **difference**, $\nabla Y_t = 0.5 + e_t$, white noise.

**Step 4. Why it matters:** A's forecast intervals stay the same width; B's widen like $\sqrt{l}$.
:::
:::

:::q Q2 · (UPES 2021) $Y_t$ is $I(1)$ and $X_t$ is $I(0)$. What is the order of integration of $Y_t + X_t$?
:::ans
**Step 1. Is $Y_t + X_t$ stationary as it stands?** No. $Y_t$ contains a random-walk part whose variance grows with $t$; adding a stationary $X_t$ (finite variance) cannot cancel that growth.

**Step 2. Difference once:** $\nabla(Y_t + X_t) = \nabla Y_t + \nabla X_t$.
- $\nabla Y_t$ is stationary, because $Y$ is $I(1)$.
- $\nabla X_t$ is stationary, because differencing a stationary series keeps it stationary.
- The sum of these two is stationary.

**Answer:** **$I(1)$**: exactly one difference is needed.
:::
:::

:::q Q3 · Is $Y_t = 1.2Y_{t-1} - 0.2Y_{t-2} + e_t$ stationary? If not, write it as an ARIMA model.
:::ans
**Step 1. AR polynomial:** $\phi(B) = 1 - 1.2B + 0.2B^2$.

**Step 2. Plug in $B = 1$:** $1 - 1.2 + 0.2 = 0$. A unit root: **not stationary**.

**Step 3. Factor:** $(1 - B)(1 - cB) = 1 - (1 + c)B + cB^2$, so $c = 0.2$. Check: $1 + 0.2 = 1.2$ ✓. So $\phi(B) = (1 - B)(1 - 0.2B)$.

**Step 4. Rewrite:** $(1 - 0.2B)(1 - B)Y_t = e_t$, that is $(1 - 0.2B)\nabla Y_t = e_t$. The remaining root $1/0.2 = 5$ is outside the unit circle, so $\nabla Y_t$ is a stationary AR(1).

**Answer:** **ARIMA(1,1,0)**.
:::
:::
