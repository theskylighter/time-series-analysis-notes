**Regress one random walk on another, independent one, and you will usually get a "highly significant" slope that means nothing: a spurious regression. But if two wandering series share the same random-walk trend, some combination of them is stationary, and then the relationship is real: they are cointegrated.** This lesson shows why the first happens and how to build and recognise the second.

*You need:* [6.2 Unit Roots](/06_2_unit_roots) and [6.3 the ADF Test](/06_3_unit_root_tests).

## The Problem: Significant Nonsense

The lecture simulates two **independent** random walks, $x_t = x_{t-1} + v_t$ and $y_t = y_{t-1} + u_t$ with $u, v \sim WN(0,1)$, each of length 10,000, and regresses $y$ on $x$. Result: $\hat\beta = -1.21$, $t = -114$, $R^2 = 0.57$.

By construction the two series have nothing to do with each other. Yet the textbook regression output screams "relationship". And it is not a fluke. In a Monte Carlo with 2000 pairs of independent random walks, testing $H_0: \beta = 0$ at the nominal 5% level rejects:

| Data | Rejection rate | Median $R^2$ |
|---|---|---|
| two i.i.d. series, $T = 100$ | 5.9% | – |
| random walks, $T = 50$ | 67% | 0.17 |
| random walks, $T = 100$ | 77% | 0.17 |
| random walks, $T = 500$ | 88% | 0.17 |

(Our own replication with a different seed gave 68%, 76% and 89%, median $R^2$ 0.17.) More data makes things **worse**. What's wrong?

## Orders of Integration First

- **I(0):** stationary.
- **I(1):** stationary after one difference. A random walk is I(1): $\nabla x_t = v_t$.
- **I($d$):** needs $d$ differences.

Two useful rules: **I(1) + I(0) = I(1)** (a stationary wiggle cannot cancel a random walk), and **I(1) + I(1) is usually I(1)**, unless the random-walk parts cancel exactly. That exception is cointegration.

Standard regression theory ($t$, $F$, $R^2$) assumes all variables, and the error, are I(0). Spurious regression is what happens when that assumption fails.

## Why Spurious Regression Happens

1. **Two wanderers drift.** Over any finite stretch, two random walks make long excursions. They happen to drift in the same or opposite directions for a while, and a straight line fits those drifts "well".
2. **The error is a random walk for every slope.** For any fixed $\beta$,

:::formula spurious-resid | Why spurious regressions happen
$$y_t - \beta x_t = \sum_{s=1}^t (u_s - \beta v_s),$$

*Derive it:* $y_t - \beta x_t$ is a running sum of shocks, a random walk for every $\beta$, so the residuals never settle down.
:::

a running sum of independent shocks: a random walk. No choice of $\beta$ makes the residual stationary. OLS assumes stationary errors, so its standard errors are wrong, typically far too small.

3. **The $t$-statistic diverges.** It grows like $\sqrt T$, so with enough data you reject $\beta = 0$ almost surely.
4. **$R^2$ does not go to zero.** It converges to a random variable, not to 0. It shows "fit" where there is none (MSE 2026 Q17c).

:::analogy
Two drunks leave the same bar and wander off independently. If you film both for an hour, there will be long stretches where both happen to drift north. A regression of one's position on the other's will find a "strong" link. Film them for a week and the coincidences pile up even more convincingly.
:::

:::try $x_t$ and $y_t$ are independent random walks from 0 with unit-variance shocks. Find the variance of $y_t - 0.5x_t$ at $t = 100$. Then compare $y_t = 2x_t + w_t$ with $w_t \sim WN(0, 1)$.
:::ans
**Step 1.** $y_t - 0.5x_t = \sum_{s \le t}(u_s - 0.5v_s)$, a sum of $t$ independent terms, each with variance $1 + 0.25 = 1.25$.

**Step 2.** At $t = 100$: variance $100 \times 1.25 = 125$, and it keeps growing. The same happens for every $\beta$: spurious.

**Step 3. Cointegrated case:** $y_t - 2x_t = w_t$ has variance 1 at every $t$. The right combination settles down.
:::
:::

### The Granger–Newbold rule of thumb

The Durbin–Watson statistic is roughly $DW \approx 2(1 - \hat\rho_1)$, where $\hat\rho_1$ is the residuals' lag-1 autocorrelation. Residuals that behave like a random walk have $\hat\rho_1 \approx 1$, so $DW \approx 0$.

> **If $R^2 > DW$, suspect a spurious regression.**

In the lecture's simulation, $R^2 = 0.57$ against $DW \approx 0$. Remedy: test for cointegration; if there is none, model the differences.

## Cointegration: Wanderers on a Leash

Now let both series share a common random-walk trend $I_t = I_{t-1} + w_t$:

$$x_t = 0.6I_t + v_t, \qquad y_t = I_t + u_t, \qquad u, v, w \sim WN(0,1).$$

Both are I(1), because each contains $I_t$. But eliminate the trend: from the first equation $I_t = (x_t - v_t)/0.6$, so

$$y_t - \frac{x_t}{0.6} = u_t - \frac{v_t}{0.6}.$$

The right side is white noise, with variance $1 + \frac{1}{0.36} = 3.78$. A combination of two I(1) series is I(0). The vector $\beta = (1,\ -1/0.6)'$ is the **cointegrating vector**.

:::note
**Slide correction.** The lecture slide writes $y_t = 0.6I_t + u_t$. Every number it then reports (levels slope 1.65, differenced slope 0.257, $R^2 = 0.053$, $\text{Var}(u^*) = 1 + 0.6^{-2}$) matches $y_t = I_t + u_t$, which is what we use.
:::

:::analogy
A drunk walking her dog on a leash. Each of them wanders unpredictably, so each path is a random walk. But the **distance between them** can never get large: the leash pulls them back together. That bounded distance is the stationary combination.
:::

Both situations side by side, simulated: two independent walks that look related, and a cointegrated pair whose distance stays bounded.

<<SVG:spurious_vs_cointegration>>

## Levels Versus Differences: Two Slopes to Understand

### In levels: slope → 1/0.6

For large $t$ the trend dominates, because $\text{Var}(I_t) = t$ grows while $u$ and $v$ stay small. So $\text{Var}(x_t) \approx 0.36t$ and $\text{Cov}(x_t, y_t) \approx 0.6t$, and the OLS slope tends to

$$\hat\beta \to \frac{0.6t}{0.36t} = \frac{1}{0.6} = 1.667.$$

The lecture got $1.65$ (replication: $1.666$). This regression is **not** spurious: the residuals are the stationary combination.

### In differences: slope 0.254, R² only 0.051

Difference both: $\nabla x_t = 0.6w_t + \nabla v_t$ and $\nabla y_t = w_t + \nabla u_t$, where $\text{Var}(\nabla v_t) = \text{Var}(v_t - v_{t-1}) = 2$. By [shock bookkeeping](/03_1_shock_bookkeeping), the only shared shock is $w_t$:

$$\text{Var}(\nabla x) = 0.36 + 2 = 2.36, \quad \text{Cov}(\nabla x, \nabla y) = 0.6, \quad \text{Var}(\nabla y) = 1 + 2 = 3.$$

$$\beta_\nabla = \frac{0.6}{2.36} = 0.254, \qquad R^2 = \frac{0.6^2}{2.36\times 3} = 0.051.$$

These match the lecture's $0.2571$ and $0.053$. Differencing removed the trend, and with it most of the link: the short-run noise ($\nabla u$, $\nabla v$) swamps the shared $w_t$.

(The slides call the differenced relationship "not significant". With $t = 23.7$ it is highly significant; the point is that it is **weak**, $R^2 \approx 5\%$.)

So neither "always regress in levels" (spurious risk) nor "always difference" (throws away the long-run link) is right. **Cointegration tells you which situation you are in.**

## The General Definition

The $k$ series in $Y_t$ are **cointegrated of order $(d, c)$**, written CI($d, c$), if all are I($d$) and some non-trivial combination $\beta'Y_t$ is I($d - c$), with $d \ge c > 0$. The usual case is CI(1,1): I(1) series with an I(0) combination.

- **Cointegration rank $r$:** the number of linearly independent cointegrating vectors, $0 \le r < k$.
- **Common trends:** $k - r$. Each independent stationary combination removes one trend's worth of freedom.
- **Non-uniqueness:** any non-zero multiple of a cointegrating vector is also one; with $r > 1$, any combination of them works. Only the space they span is unique, so we normalise (e.g. first coefficient $= 1$).

**Example: three yields, one trend.** $y_{it} = \mu_i + I_t + u_{it}$ for $i = 1, 2, 3$. One common trend, so $r = k - 1 = 2$. A basis: $\beta_1 = (1, -1, 0)'$ and $\beta_2 = (0, 1, -1)'$, the spreads, since $y_1 - y_2 = \mu_1 - \mu_2 + u_1 - u_2$ is I(0). Also $(1, 0, -1)' = \beta_1 + \beta_2$ works, and so does $(-3, 3, 0)'$.

**Why care?** Cointegration means a long-run equilibrium exists and the series share a common stochastic trend. It lets you separate short-run and long-run behaviour (the [error correction model](/11_2_ecm)) and improves long-run forecasts. Classic cases: pairs trading (two bank stocks whose price spread mean-reverts), energy spreads, the term structure of interest rates, purchasing power parity, consumption and income.

:::key
- Independent I(1) series regressed on each other give spurious significance: rejection rates of 67–88% at a nominal 5%, worse as $T$ grows.
- Reason: $y_t - \beta x_t$ is a random walk for every $\beta$, so OLS inference is invalid; $t$ grows like $\sqrt T$; $R^2$ stays random.
- Warning sign: $R^2 > DW$, with $DW$ near 0.
- Cointegration: I(1) series with an I(0) combination $\beta'Y_t$; they share a common stochastic trend.
- Rank $r$ = number of independent cointegrating vectors; $k - r$ common trends; $\beta$ unique only up to scale (and combinations).
- Levels regression of cointegrated series recovers the long-run slope; differencing keeps only the weak short-run link.
:::

:::mistakes
- Trusting a large $t$ and high $R^2$ from a levels regression of trending series without checking the residuals.
- Thinking more data cures a spurious regression. It makes the false significance stronger.
- Believing I(1) + I(1) is always I(1). It is I(0) exactly when the series are cointegrated.
- Claiming the cointegrating vector is unique. $(1, -2)'$ and $(-3, 6)'$ describe the same relation.
- Concluding that a weak differenced regression means "no relationship". The long-run link lives in the levels.
:::

:::exam
- "Two uncorrelated I(1) series give $t = 7.6$, $R^2 = 0.21$, $DW = 0.012$. Interpret." (UPES 2021 Q14.)
- "Explain why $R^2$ is invalid for regressions of independent random walks; state a remedy." (MSE 2026 Q17c.)
- "If $a_t + b_t = c_t$, all I(1), give a cointegrating vector." (MSE 2026.)
- "Construct a pair of cointegrated series from a common trend and find the cointegrating vector and the variance of the stationary combination."
- "Four rates share one common trend; what is the cointegration rank?"
:::

:::def
A regression is **spurious** when non-stationary (e.g. independent I(1)) variables appear related only because they trend; its $t$, $F$ and $R^2$ are invalid. Series in $Y_t$ are **cointegrated of order $(d, c)$** if each is I($d$) and there is a vector $\beta \ne 0$ with $\beta'Y_t \sim$ I($d - c$). The **cointegration rank** $r$ is the number of linearly independent such vectors, and $k - r$ is the number of common stochastic trends.
:::

## Quick Check

:::q Q1 · Two uncorrelated I(1) series are regressed on each other: $t = 7.6$, $R^2 = 0.21$, $DW = 0.012$. Interpret. (UPES 2021)
:::ans
**Step 1. Rule of thumb:** $R^2 > DW$ signals a spurious regression. Here $0.21 > 0.012$.

**Step 2. What $DW \approx 0$ means:** $DW \approx 2(1 - \hat\rho_1)$, so $\hat\rho_1 \approx 1 - 0.012/2 = 0.994$: the residuals behave like a random walk (unit root).

**Step 3. Consequence:** with I(1) residuals the $t$-statistic has no valid $t$-distribution, so "7.6" carries no evidence.

**Answer:** **spurious**. Test for cointegration (Engle–Granger on the residuals); if there is none, regress the **differences** instead.
:::
:::

:::q Q2 · $a_t + b_t = c_t$, all I(1). Give a cointegrating vector for $(a_t, b_t, c_t)'$. (MSE 2026)
:::ans
**Step 1. Find a combination that is stationary.** Rearranging the identity: $a_t + b_t - c_t = 0$ for every $t$.

**Step 2. Check:** a constant (here 0) is trivially I(0).

**Answer:** $\boxed{\beta = (1, 1, -1)'}$; any non-zero multiple, such as $(-1, -1, 1)'$, also works.
:::
:::

:::q Q3 · $x_t = I_t + v_t$ and $y_t = 2I_t + u_t$ with $I_t$ a random walk and $u, v \sim WN(0,1)$ independent. Find a cointegrating vector and the variance of the stationary combination. Is $(1, -3)'$ cointegrating?
:::ans
**Step 1. Cancel the random walk.** $y_t$ contains $2I_t$ and $x_t$ contains $I_t$, so subtract twice $x$:
$$y_t - 2x_t = 2I_t + u_t - 2I_t - 2v_t = u_t - 2v_t.$$

**Step 2. Variance** ($u$, $v$ independent): $\text{Var}(u_t - 2v_t) = 1 + 4(1) = 5$. White noise, so stationary: $\beta = (1, -2)'$.

**Step 3. Try $(1, -3)'$:** $y_t - 3x_t = (y_t - 2x_t) - x_t = u_t - 2v_t - I_t - v_t$. It still contains $-I_t$, a random walk: I(1).

**Answer:** $\boxed{\beta = (1, -2)'}$ with variance 5; $(1, -3)'$ is **not** cointegrating. With $r = 1$ every cointegrating vector is a multiple of $(1, -2)'$.
:::
:::
