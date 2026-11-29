**Three short moves finish most numericals: take expectations of the whole equation to get the mean; use "stationary means shifting time changes nothing" to close the variance equation; and find the variance of any sum by adding up its whole covariance table.** The last one explains why the sample mean of a dependent series is far less precise than $\sigma^2/n$ suggests.

*You need:* [0.2 Variance](/00_2_variance) (variance of a sum), [0.3 Covariance](/00_3_covariance) and [3.4 The Future-News Rule](/03_4_future_news).

## The Problem: Three Questions That Look Hard

- "Find the mean of $Y_t = 2 + 0.6Y_{t-1} + e_t$." It is not 2, and it contains every past shock.
- "Find the variance of the same process." An infinite sum of shocks?
- "How precise is $\bar y$ from 100 observations of an AR(1)?" The textbook $\sigma/\sqrt n$ assumes independence, which is exactly what a time series lacks.

Each has a one-line answer once you see the trick. None needs the infinite list of shocks.

## Shortcut 1: Take Expectations of the Whole Equation

If the process is stationary, its mean is the same at every time: $E(Y_t) = E(Y_{t-1}) = \mu$. So take $E$ of both sides and solve for $\mu$.

$$\begin{aligned} E(Y_t) &= E(2) + 0.6\,E(Y_{t-1}) + E(e_t) && \text{expectation of each term} \\ \mu &= 2 + 0.6\mu + 0 && E(Y_t) = E(Y_{t-1}) = \mu \text{ (stationary)}; E(e_t) = 0 \\ \mu - 0.6\mu &= 2 && \text{collect the } \mu \text{ terms} \\ 0.4\mu &= 2 \;\Rightarrow\; \mu = \frac{2}{0.4} = 5 \end{aligned}$$

The constant 2 is **not** the mean; the feedback multiplies it up. In general:

| Model | Mean |
|---|---|
| AR(1), $Y_t = c + \phi Y_{t-1} + e_t$ | $\mu = \dfrac{c}{1 - \phi}$ |
| AR($p$) | $\mu = \dfrac{c}{1 - \phi_1 - \cdots - \phi_p}$ |
| MA($q$), $Y_t = c + e_t + \theta_1e_{t-1} + \cdots$ | $\mu = c$ (every shock has mean 0) |
| ARMA($p,q$) (AR and MA parts together, [lesson 4.3](/04_3_arma_weights)) | same as the AR($p$): MA terms add nothing to the mean |

:::formula arp-mean | Mean of AR(p) and ARMA(p, q)
$$\mu = \frac{c}{1 - \phi_1 - \cdots - \phi_p}$$

*Derive it:* take $E$ of both sides. Every lagged $Y$ has mean $\mu$ and every shock has mean 0, so the MA terms add nothing and $\mu(1 - \phi_1 - \cdots - \phi_p) = c$.
:::

Slide example: AR(3) with $c = 1$, $\phi = (0.4, 0.3, -0.2)$. The denominator is $1 - 0.4 - 0.3 - (-0.2) = 1 - 0.4 - 0.3 + 0.2 = 0.5$, so $\mu = 1/0.5 = 2$.

:::warn
The move assumes stationarity. For a random walk with drift, $Y_t = \delta + Y_{t-1} + e_t$, it would give $\mu = \delta + \mu$, which has no solution when $\delta \ne 0$. That is the algebra telling you there is no constant mean: unrolled, $E(Y_t) = Y_0 + \delta t$.
:::

:::try Find the mean of (a) $Y_t = 6 + 0.5Y_{t-1} + 0.3Y_{t-2} + e_t$ and (b) $Y_t = 2 + 0.6Y_{t-1} + e_t + 0.4e_{t-1}$.
:::ans
**Step 1. (a)** Denominator $1 - 0.5 - 0.3 = 0.2$, so $\mu = \frac{6}{0.2} = 30$.

**Step 2. (b)** The MA term has mean 0 and adds nothing: $\mu = \frac{2}{1 - 0.6} = 5$.

**Step 3. Check (a):** $30 = 6 + 0.5(30) + 0.3(30) = 6 + 15 + 9$ ✓.
:::
:::

## Shortcut 2: Stationarity Closes the Equation

Take the variance of both sides of $Y_t = c + \phi Y_{t-1} + e_t$. The constant adds nothing, and $Y_{t-1}$ is uncorrelated with $e_t$ ([future-news rule](/03_4_future_news)), so there is no cross term:

$$\begin{aligned} \text{Var}(Y_t) &= \text{Var}(\phi Y_{t-1} + e_t) && \text{the constant } c \text{ drops out} \\ &= \phi^2\,\text{Var}(Y_{t-1}) + \text{Var}(e_t) + 2\phi\,\text{Cov}(Y_{t-1}, e_t) && \text{variance of a sum} \\ &= \phi^2\,\text{Var}(Y_{t-1}) + \sigma^2 + 0 && \text{future-news rule} \end{aligned}$$

On its own this relates two unknowns. Stationarity says they are the same number, $\text{Var}(Y_t) = \text{Var}(Y_{t-1}) = \gamma_0$. Substitute and the equation closes:

$$\gamma_0 = \phi^2\gamma_0 + \sigma^2 \;\Rightarrow\; \gamma_0 - \phi^2\gamma_0 = \sigma^2 \;\Rightarrow\; \gamma_0(1 - \phi^2) = \sigma^2 \;\Rightarrow\; \gamma_0 = \frac{\sigma^2}{1 - \phi^2}.$$

Slide example: $\phi = 0.6$, $\sigma^2 = 4$ gives $\gamma_0 = 4/0.64 = 6.25$ (sd 2.5). It agrees with the unrolled geometric sum in [Unrolling Recursions](/03_3_unrolling), with far less work.

**It works for ARMA(1,1) too** (an AR(1) plus an MA(1) term; full lesson in [4.3](/04_3_arma_weights)). Write $Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$: three pieces. The variance of a sum of three pieces is the total of their $3 \times 3$ covariance table (Shortcut 3 below): three variances plus each cross term twice.

| Piece | Variance | Cross term with the others (×2) |
|---|---|---|
| $\phi Y_{t-1}$ | $\phi^2\gamma_0$ | with $e_t$: $2\phi\,\text{Cov}(Y_{t-1}, e_t) = 0$ (future news) |
| $e_t$ | $\sigma^2$ | with $\theta e_{t-1}$: $2\theta\,\text{Cov}(e_t, e_{t-1}) = 0$ (different times) |
| $\theta e_{t-1}$ | $\theta^2\sigma^2$ | with $\phi Y_{t-1}$: $2\phi\theta\,\text{Cov}(Y_{t-1}, e_{t-1}) = 2\phi\theta\sigma^2$ |

The last cross term does **not** vanish: $Y_{t-1}$ contains $e_{t-1}$ with weight 1, so $\text{Cov}(Y_{t-1}, e_{t-1}) = \sigma^2$. Add up the table and use stationarity:

$$\begin{aligned} \gamma_0 &= \phi^2\gamma_0 + \sigma^2 + \theta^2\sigma^2 + 2\phi\theta\sigma^2 \\ \gamma_0(1 - \phi^2) &= \sigma^2(1 + 2\phi\theta + \theta^2) \\ \gamma_0 &= \sigma^2\,\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2} \end{aligned}$$

[Lesson 4.3](/04_3_arma_weights) reaches the same answer the long way, with three equations. With $\phi = 0.7$, $\theta = 0.5$, $\sigma^2 = 1$: $1.95/0.51 = 3.82$.

**When it fails.** For a random walk ($\phi = 1$) the closed equation reads $\gamma_0 = \gamma_0 + \sigma^2$: no solution, because there is no stationary variance. The matrix version, $\Gamma(0) = \Phi\Gamma(0)\Phi' + \Sigma$ for a VAR(1) (the vector AR(1), [Chapter 10](/10_4_var)), is this same line with matrices.

## Shortcut 3: Variance of a Sum = Add Up the Covariance Table

$$\text{Var}\Big(\sum_{i=1}^n X_i\Big) = \sum_{i=1}^n\sum_{j=1}^n \text{Cov}(X_i, X_j).$$

Picture an $n \times n$ table. The diagonal holds the variances; every off-diagonal cell holds a covariance. The variance of the sum is the total of **all** cells. With two variables this is the familiar

:::formula var-ab | Variance of aX + bY
$$\text{Var}(aX + bY) = a^2\,\text{Var}(X) + b^2\,\text{Var}(Y) + 2ab\,\text{Cov}(X, Y).$$

*Derive it:* the 2×2 covariance table: $a^2\,\text{Var}(X)$ and $b^2\,\text{Var}(Y)$ on the diagonal, $ab\,\text{Cov}(X, Y)$ twice off it.
:::

:::try $\text{Var}(X) = 4$, $\text{Var}(Y) = 9$, $\text{Cov}(X, Y) = 2$. Find $\text{Var}(2X - Y)$.
:::ans
**Step 1.** $a = 2$, $b = -1$: diagonal terms $4 \times 4 = 16$ and $1 \times 9 = 9$.

**Step 2. Cross term:** $2ab\,\text{Cov} = 2(2)(-1)(2) = -8$.

**Step 3.** $\text{Var}(2X - Y) = 16 + 9 - 8 = 17$.
:::
:::

### Discover it with small numbers

Take the MA(1) $Y_t = e_t + 0.5e_{t-1}$ with $\sigma^2 = 1$, so $\gamma_0 = 1.25$, $\gamma_1 = 0.5$, $\gamma_k = 0$ for $k \ge 2$. For three consecutive values the table is

| | $Y_1$ | $Y_2$ | $Y_3$ |
|---|---|---|---|
| $Y_1$ | 1.25 | 0.5 | 0 |
| $Y_2$ | 0.5 | 1.25 | 0.5 |
| $Y_3$ | 0 | 0.5 | 1.25 |

Total: three diagonal cells of 1.25 plus four cells of 0.5 (the two zeros are $Y_1$ with $Y_3$, two apart): $3(1.25) + 4(0.5) = 3.75 + 2 = 5.75$. That is $\text{Var}(Y_1 + Y_2 + Y_3)$. The mean is the sum divided by 3, and a constant factor comes out of a variance squared:

$$\text{Var}(\bar y) = \text{Var}\Big(\tfrac13(Y_1 + Y_2 + Y_3)\Big) = \frac{1}{3^2} \times 5.75 = 0.639.$$

If you had (wrongly) used the i.i.d. formula $\gamma_0/n = 1.25/3 = 0.417$, you would have understated the variance by about a third. The positive neighbours' covariances make the average wobble more.

### The general formula

For a stationary series, cell $(i, j)$ is $\gamma_{|i-j|}$: constant along each diagonal. Count the cells, using the $3 \times 3$ table as the check:

- the main diagonal ($k = 0$) has $n$ cells, each $\gamma_0$ (for $n = 3$: three cells of 1.25);
- the diagonal $k$ steps off has $n - k$ cells, and there is one above and one below, so $2(n - k)$ cells of $\gamma_k$ (for $n = 3$, $k = 1$: four cells of 0.5).

So

$$\text{Var}(\bar y) = \frac{1}{n^2}\Big[n\gamma_0 + 2\sum_{k=1}^{n-1}(n-k)\gamma_k\Big].$$

Take $\frac{n}{n^2} = \frac1n$ and $\gamma_0$ outside the bracket, using $\gamma_k = \rho_k\gamma_0$ and $\frac{n-k}{n} = 1 - \frac kn$:

:::formula var-mean | Variance of the sample mean
$$\text{Var}(\bar y) = \frac{\gamma_0}{n}\Big[1 + 2\sum_{k=1}^{n-1}\Big(1 - \frac{k}{n}\Big)\rho_k\Big].$$

*Derive it:* add up the $n \times n$ covariance table of $y_1, \dots, y_n$: $n$ cells hold $\gamma_0$ and $2(n-k)$ cells hold $\gamma_k$. Divide by $n^2$.
:::

For white noise every $\rho_k = 0$, the bracket is 1, and you recover $\sigma^2/n$. Positive autocorrelation makes the bracket bigger than 1.

:::try MA(1) $Y_t = e_t - 0.5e_{t-1}$, $\sigma^2 = 1$ ($\gamma_0 = 1.25$, $\rho_1 = -0.4$). Find $\text{Var}(\bar y)$ for $n = 2$ with the formula, then directly.
:::ans
**Step 1. Formula:** $\frac{1.25}{2}\left[1 + 2\left(1 - \frac12\right)(-0.4)\right] = 0.625 \times 0.6 = 0.375$.

**Step 2. Directly:** $\text{Var}\left(\frac{y_1 + y_2}{2}\right) = \frac14(1.25 + 1.25 + 2 \times (-0.5)) = \frac{1.5}{4} = 0.375$ ✓ ($\gamma_1 = -0.5$).

**Step 3.** Independent data would give $\frac{1.25}{2} = 0.625$: negative correlation makes the mean **less** variable, because neighbouring errors partly cancel.
:::
:::

### Effective sample size

The **effective sample size** is the number of independent observations that would give the same precision:

:::formula n-eff | Effective sample size
$$n_{\text{eff}} = \frac{\gamma_0}{\text{Var}(\bar y)}.$$

*Derive it:* the number of independent observations that would give the same $\text{Var}(\bar y)$: solve $\gamma_0/n_{\text{eff}} = \text{Var}(\bar y)$.
:::

For the three MA(1) values above, $n_{\text{eff}} = 1.25/0.639 = 1.96$: three dependent observations are worth about two independent ones. For an AR(1), $n_{\text{eff}} \approx n\,\frac{1 - \phi}{1 + \phi}$ when $n$ is large. Slide example with $\phi = \frac23$:

| $n$ | exact $n_{\text{eff}}$ | approximation $n/5$ |
|---|---|---|
| 10 | 2.6 | 2 |
| 100 | 20.5 | 20 |
| 1000 | 200.5 | 200 |

A thousand observations carry the information of about 200 independent ones. A simulation shows the effect directly:

<<SVG:mean_wobble>> Under long memory it is far worse (about 4 for 1000 observations when $d = 0.4$); see [Short Memory vs Long Memory](/09_1_persistence).

:::try For the same case ($n = 2$, $\text{Var}(\bar y) = 0.375$), find $n_{\text{eff}}$.
:::ans
**Step 1.** $n_{\text{eff}} = \frac{\gamma_0}{\text{Var}(\bar y)} = \frac{1.25}{0.375}$.

**Step 2.** $n_{\text{eff}} = 3.33$.

**Step 3.** Two negatively correlated observations are worth more than two independent ones. (Positive correlation, as in Quick Check Q3, does the opposite.)
:::
:::

### Two more uses

- **Random walk variance.** $Y_t = e_1 + \cdots + e_t$: the table is diagonal (shocks uncorrelated), so the total is $t\sigma^2$.
- **Variance of a difference.** By the variance of a difference, $\text{Var}(Y_t - Y_{t-1}) = \text{Var}(Y_t) + \text{Var}(Y_{t-1}) - 2\,\text{Cov}(Y_t, Y_{t-1}) = \gamma_0 + \gamma_0 - 2\gamma_1 = 2\gamma_0(1 - \rho_1)$. For a stationary AR(1) with $\phi = 0.6$, $\sigma^2 = 1$: $\gamma_0 = 1.5625$ and $\rho_1 = 0.6$, so $2(1.5625)(1 - 0.6) = 1.25$. For a random walk, $\text{Var}(Y_t - Y_{t-k}) = k\sigma^2$ grows linearly in $k$: that is the idea behind the variance-ratio test in [Unit Root Tests](/06_3_unit_root_tests).

## How to Write It in the Exam

1. **Mean**: "Assuming stationarity, $E(Y_t) = E(Y_{t-1}) = \mu$. Taking expectations, $\mu = c + \phi\mu$, so $\mu = c/(1-\phi)$."
2. **Variance**: "Since $Y_{t-1}$ depends only on past shocks, $\text{Cov}(Y_{t-1}, e_t) = 0$, so $\text{Var}(Y_t) = \phi^2\text{Var}(Y_{t-1}) + \sigma^2$. By stationarity both variances equal $\gamma_0$." Then solve.
3. **Sum**: write the covariance table (or the double sum), say "the entry $(i,j)$ is $\gamma_{|i-j|}$ by stationarity", count the cells on each diagonal, and simplify.
4. Always name the assumption you used: stationarity for Shortcuts 1 and 2, uncorrelated shocks for the vanishing cross terms.

:::key
- Shortcut 1: under stationarity take $E$ of the whole equation; $\mu = c/(1 - \sum\phi_i)$, MA terms do not affect the mean.
- Shortcut 2: write $\text{Var}(Y_t)$ in terms of $\text{Var}(Y_{t-1})$, then set them equal: $\gamma_0 = \sigma^2/(1-\phi^2)$.
- Both moves fail for a random walk, which is the algebra saying "not stationary".
- Shortcut 3: $\text{Var}(\sum X_i)$ = sum of the whole covariance table.
- $\text{Var}(\bar y) = \frac{\gamma_0}{n}[1 + 2\sum_{k=1}^{n-1}(1 - \frac kn)\rho_k]$; $n_{\text{eff}} = \gamma_0/\text{Var}(\bar y)$.
:::

:::mistakes
- Taking the intercept $c$ as the mean of an AR model. The mean is $c/(1 - \phi)$.
- Using Shortcut 1 or 6 on a non-stationary model and reporting the "answer".
- Dropping the cross term when the two parts share a shock (ARMA(1,1): $2\phi\theta\sigma^2$).
- Writing $\text{Var}(aU + bV)$ with cross term $2\,\text{Cov}(U,V)$ instead of $2ab\,\text{Cov}(U,V)$. The old midsem notes dropped a coefficient here.
- Counting each off-diagonal covariance once. The table is symmetric: the lag-$k$ diagonal appears **twice**, hence the factor 2.
:::

:::exam
- "Find the mean and variance of $Y_t = c + \phi Y_{t-1} + e_t$." (Shortcuts 1 and 2; several marks each.)
- "Derive $\text{Var}(\bar y)$ for a stationary series. Why is it larger than $\sigma^2/n$ under positive autocorrelation?" (Ladder L19.)
- "Why are averages unreliable for long-memory series?" ([Chapter 9](/09_1_persistence)) Use the same formula with slowly decaying $\rho_k$.
- "Find the mean vector and $\Gamma(0)$ of a VAR(1)" later uses the matrix versions of Shortcuts 1 and 2.
:::

:::def
For a weakly stationary process with mean $\mu$, autocovariance $\gamma_k$ and autocorrelation $\rho_k$, the variance of the sample mean of $n$ consecutive values is $\text{Var}(\bar y) = \frac{1}{n^2}\sum_{i=1}^n\sum_{j=1}^n\gamma_{|i-j|} = \frac{\gamma_0}{n}\big[1 + 2\sum_{k=1}^{n-1}(1 - \frac kn)\rho_k\big]$, and the effective sample size is $n_{\text{eff}} = \gamma_0/\text{Var}(\bar y)$.
:::

## Quick Check

:::q Q1 · $Y_t = 4 + 0.5Y_{t-1} - 0.2Y_{t-2} + e_t$ is stationary. Find its mean.
:::ans
**Step 1. Take expectations of every term:**
$$E(Y_t) = 4 + 0.5E(Y_{t-1}) - 0.2E(Y_{t-2}) + E(e_t).$$

**Step 2. Stationarity:** $E(Y_t) = E(Y_{t-1}) = E(Y_{t-2}) = \mu$, and $E(e_t) = 0$:
$$\mu = 4 + 0.5\mu - 0.2\mu.$$

**Step 3. Collect the $\mu$ terms:**
$$\mu - 0.5\mu + 0.2\mu = 4 \;\Rightarrow\; 0.7\mu = 4.$$

**Step 4.** $\mu = 4/0.7 = 5.714$.

**Answer:** $\boxed{\mu = 5.714}$. (Check with the formula: $c/(1 - \phi_1 - \phi_2) = 4/(1 - 0.5 + 0.2) = 4/0.7$.)
:::
:::

:::q Q2 · AR(1) with $\phi = -0.8$, $\sigma^2 = 1$. Find $\gamma_0$. Is it bigger or smaller than for $\phi = 0.5$?
:::ans
**Step 1. Variance equation:** $\text{Var}(Y_t) = (-0.8)^2\,\text{Var}(Y_{t-1}) + \sigma^2$, with no cross term because $\text{Cov}(Y_{t-1}, e_t) = 0$ (future news).

**Step 2. Stationarity:** both variances are $\gamma_0$:
$$\gamma_0 = 0.64\gamma_0 + 1 \;\Rightarrow\; 0.36\gamma_0 = 1 \;\Rightarrow\; \gamma_0 = 2.78.$$

**Step 3. Compare with $\phi = 0.5$:** $\gamma_0 = 0.25\gamma_0 + 1 \Rightarrow 0.75\gamma_0 = 1 \Rightarrow \gamma_0 = 1.33$.

**Answer:** $\boxed{\gamma_0 = 2.78}$, **bigger**. The variance depends on $\phi^2$, so the sign does not matter, only how close $|\phi|$ is to 1.
:::
:::

:::q Q3 · An MA(1) with $\theta = 0.5$ has $\rho_1 = 0.4$. For $n = 10$, find $\text{Var}(\bar y)$ in terms of $\gamma_0 = 1.25\sigma^2$, and $n_{\text{eff}}$.
:::ans
**Step 1. Which $\rho_k$ are non-zero?** An MA(1) has $\rho_1 = 0.4$ and $\rho_k = 0$ for $k \ge 2$, so the sum in the formula has one term ($k = 1$).

**Step 2. The bracket:**
$$1 + 2\Big(1 - \frac{1}{10}\Big)(0.4) = 1 + 2(0.9)(0.4) = 1 + 0.72 = 1.72.$$

**Step 3. Variance of the mean:**
$$\text{Var}(\bar y) = \frac{\gamma_0}{n} \times 1.72 = \frac{1.25\sigma^2}{10} \times 1.72 = 0.125\sigma^2 \times 1.72 = 0.215\sigma^2.$$

**Step 4. Effective sample size:**
$$n_{\text{eff}} = \frac{\gamma_0}{\text{Var}(\bar y)} = \frac{1.25\sigma^2}{0.215\sigma^2} = 5.81.$$

**Answer:** $\boxed{\text{Var}(\bar y) = 0.215\sigma^2,\; n_{\text{eff}} = 5.81}$. Ten observations are worth fewer than six independent ones.
:::
:::
