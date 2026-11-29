**ARFIMA lets the number of differences $d$ be a fraction. $(1-B)^{d}$ is expanded with the ordinary binomial series, which gives weights that fade like a power of the lag, and that power-law fading is exactly the long memory of the [previous lesson](/09_1_persistence).** Every formula in this lesson comes from one trick: take the ratio of two consecutive terms.

*You need:* [9.1 Persistence](/09_1_persistence), [4.1 The Backshift Operator](/04_1_backshift_roots) and [4.3 ψ- and π-weights](/04_3_arma_weights).

## The Problem: Integer Differencing Is Too Blunt

You know two settings for the difference operator ([backshift operator](/04_1_backshift_roots), $BY_t = Y_{t-1}$):

- $(1-B)^0Y_t = Y_t$: do nothing. The result is short-memory ARMA, whose ACF dies exponentially.
- $(1-B)^1Y_t = Y_t - Y_{t-1}$: subtract all of yesterday. That is ARIMA, for a unit root, where shocks last forever.

Long-memory series like the Nile sit in between: shocks fade, but over hundreds of periods. Neither setting fits. What's missing?

- A way to subtract "part" of the past, so memory is long but finite.
- A single parameter that controls how long the memory is.
- Formulas for the weights, the ACF and the variance that you can compute by hand.

## The Idea: Subtract a Little of Every Past Value

Look at what $(1-B)^d$ does for three values of $d$:

- $d = 0$: $Y_t$. Subtract nothing.
- $d = 1$: $Y_t - Y_{t-1}$. Subtract all of yesterday and nothing older.
- $d = 0.4$: $Y_t - 0.4Y_{t-1} - 0.12Y_{t-2} - 0.064Y_{t-3} - 0.0416Y_{t-4} - \cdots$. Subtract a bit of yesterday, a bit less of the day before, and so on **forever**, with slowly fading weights.

A fractional difference uses the **entire past**. That is where the long memory comes from.

:::analogy
Integer differencing is a light switch: off ($d=0$) or on ($d=1$). Fractional differencing is a dimmer. Turn it to 0.4 and you get a partial effect, spread smoothly over the whole past rather than concentrated on yesterday.
:::

## Where the Weights Come From: the Binomial Series

You know $(1+x)^n = 1 + nx + \frac{n(n-1)}{2!}x^2 + \frac{n(n-1)(n-2)}{3!}x^3 + \cdots$. Newton showed it works for **any** real power $n$, not just whole numbers (for whole numbers the series simply stops). Put $x = -B$ and $n = d$:

$$(1-B)^d = 1 - dB + \frac{d(d-1)}{2!}B^2 - \frac{d(d-1)(d-2)}{3!}B^3 + \cdots = \sum_{j=0}^{\infty}\pi_jB^j$$

**Don't memorise the general term; find the ratio.** Going from the $B^{j-1}$ term to the $B^j$ term you multiply by one more factor $(d - j + 1)$, divide by one more $j$ (for the factorial), and flip the sign. So

:::formula frac-diff-weights | Fractional differencing weights
$$\pi_0 = 1, \qquad \pi_j = \pi_{j-1}\cdot\frac{j-1-d}{j}$$

*Derive it:* the binomial series of $(1-B)^d$: each coefficient is the previous one times $(j-1-d)/j$.
:::

**Check with $d = 1$:** $\pi_1 = 1\cdot\frac{0-1}{1} = -1$, $\pi_2 = -1\cdot\frac{1-1}{2} = 0$, and every later weight is 0. That gives $1 - B$, the ordinary difference.

**The inverse.** The model $(1-B)^d y_t = e_t$ can be turned round to $y_t = (1-B)^{-d}e_t$, the MA(∞) form. Expanding $(1-B)^{-d}$ is the same series with $d$ replaced by $-d$:

:::try Find $\pi_1, \pi_2, \pi_3$ for $(1 - B)^{0.5}$.
:::ans
**Step 1.** $\pi_1 = 1 \cdot \frac{0 - 0.5}{1} = -0.5$.

**Step 2.** $\pi_2 = -0.5 \cdot \frac{1 - 0.5}{2} = -0.5 \times 0.25 = -0.125$.

**Step 3.** $\pi_3 = -0.125 \cdot \frac{2 - 0.5}{3} = -0.125 \times 0.5 = -0.0625$. Every weight is negative and they shrink slowly: a little of every past value is subtracted.
:::
:::

:::formula arfima-psi | ARFIMA ψ-weights
$$\psi_0 = 1, \qquad \psi_j = \psi_{j-1}\cdot\frac{j-1+d}{j}$$

*Derive it:* the same series for $(1-B)^{-d}$: replace $d$ by $-d$.
:::

**For $d = 0.4$:**

| $j$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $\psi_j$ (MA weights) | $0.4$ | $0.4 \times \frac{1.4}{2} = 0.28$ | $0.28\times\frac{2.4}{3} = 0.224$ | $0.224\times\frac{3.4}{4} = 0.1904$ |
| $\pi_j$ (AR weights) | $-0.4$ | $-0.4\times\frac{0.6}{2} = -0.12$ | $-0.12\times\frac{1.6}{3} = -0.064$ | $-0.064\times\frac{2.6}{4} = -0.0416$ |

The AR weights next to the ordinary difference $1 - B$:

<<SVG:frac_diff_weights>>

:::try Find $\psi_1, \psi_2, \psi_3$ for ARFIMA(0, 0.25, 0).
:::ans
**Step 1.** $\psi_1 = 1 \cdot \frac{0 + 0.25}{1} = 0.25$.

**Step 2.** $\psi_2 = 0.25 \cdot \frac{1.25}{2} = 0.156$.

**Step 3.** $\psi_3 = 0.156 \cdot \frac{2.25}{3} = 0.117$. They fall slowly, like $j^{d-1} = j^{-0.75}$, not geometrically.
:::
:::

### The gamma-function form, and why it gives the same recursion

The slides write the weights with the **gamma function**, which extends the factorial to non-integers: $\Gamma(n) = (n-1)!$ for whole numbers ($\Gamma(4) = 3! = 6$), and in general

$$\Gamma(x+1) = x\,\Gamma(x)$$

The slide formulas are

$$\pi_j = \frac{\Gamma(j-d)}{\Gamma(j+1)\Gamma(-d)}, \qquad \psi_j = \frac{\Gamma(j+d)}{\Gamma(j+1)\Gamma(d)}$$

If asked to show they give the recursion, divide consecutive terms and use $\Gamma(x+1) = x\Gamma(x)$ twice:

$$\frac{\pi_j}{\pi_{j-1}} = \frac{\Gamma(j-d)}{\Gamma(j-1-d)}\cdot\frac{\Gamma(j)}{\Gamma(j+1)} = \frac{(j-1-d)}{j}$$

The $\Gamma(-d)$ cancels. Quick check for $\psi_1$ with $d = 0.4$: $\frac{\Gamma(1.4)}{\Gamma(2)\Gamma(0.4)} = \frac{0.4\,\Gamma(0.4)}{1\cdot\Gamma(0.4)} = 0.4$.

### Why the weights fade like a power

Write the ratio as $\frac{j-1+d}{j} = 1 - \frac{1-d}{j}$. Then

$$\psi_j = \prod_{i=1}^{j}\left(1 - \frac{1-d}{i}\right)$$

Each factor is close to 1, so take logs and use $\ln(1-x) \approx -x$: $\ln\psi_j \approx -(1-d)\sum_{i\le j}\frac1i \approx -(1-d)\ln j$, since the harmonic sum grows like $\ln j$. So $\psi_j$ behaves like $j^{d-1}$. The precise version (from Stirling's formula, on the slides) is

$$\psi_j \sim \frac{j^{d-1}}{\Gamma(d)}, \qquad \pi_j \sim \frac{j^{-d-1}}{\Gamma(-d)}$$

For $d = 0.4$: $\psi_{50} \approx \frac{50^{-0.6}}{\Gamma(0.4)} = \frac{0.0956}{2.2182} = 0.0431$ (with $\Gamma(0.4) = 2.2182$ from a calculator), against the exact 0.0430. A power, not an exponential.

(The lecture slide writes $\psi_j \sim j^{-d-1}/\Gamma(-d)$. That is the rate of the AR weights $\pi_j$; the corrected slide gives $\psi_j \sim j^{d-1}/\Gamma(d)$.)

## Fractional Differencing by Hand

Data, oldest to newest: $y_1, \dots, y_5 = 10, 12, 11, 13, 14$. Compute $x_5 = (1-B)^{0.4}y_5$, truncating the infinite sum at the start of the sample:

$$x_5 = y_5 + \pi_1y_4 + \pi_2y_3 + \pi_3y_2 + \pi_4y_1$$

$$x_5 = 14 - 0.4(13) - 0.12(11) - 0.064(12) - 0.0416(10) = 14 - 5.2 - 1.32 - 0.768 - 0.416 = 6.296$$

Compare: $d = 0$ leaves 14; $d = 1$ gives $14 - 13 = 1$. The fractional difference lands in between, removing part of the level using a fading average of the whole past.

## ARFIMA(0, d, 0) and ARFIMA(p, d, q)

**Fractionally integrated noise**, ARFIMA(0, d, 0), is the stationary solution of

$$(1-B)^d y_t = e_t, \qquad e_t \sim WN(0, \sigma_e^2), \qquad -0.5 < d < 0.5$$

with MA(∞) form $y_t = \sum_{j\ge0}\psi_je_{t-j}$.

**Stationary if and only if $d < 0.5$.** The variance is $\sigma_e^2\sum\psi_j^2$ ([variance of a shock list](/03_1_shock_bookkeeping)), which must be finite. Since $\psi_j \sim j^{d-1}$, $\psi_j^2 \sim j^{2d-2} = j^{-(2-2d)}$. By the p-series test this is summable iff $2 - 2d > 1$, that is $d < 0.5$.

**Invertible if and only if $d > -0.5$.** The same argument on the AR weights: $\pi_j^2 \sim j^{-2d-2}$ is summable iff $2d + 2 > 1$, that is $d > -0.5$.

**The general model** fractionally differences first, then fits an ARMA:

$$\phi(B)(1-B)^dY_t = \theta(B)e_t$$

equivalently, $x_t = (1-B)^dY_t$ follows an ARMA($p$, $q$). There is a clean **division of labour**: $d$ controls the long run (the tail of the ACF), while $\phi$ and $\theta$ shape the first few lags. (The lecture's summary slide writes $(1-B)^dY_t = \phi(B)Y_t + \theta(B)e_t$; the standard form, used on the earlier slides, is the one above.)

| $d$ | Behaviour |
|---|---|
| $d = 0$ | ARMA: short memory |
| $-0.5 < d < 0$ | stationary, anti-persistent |
| $0 < d < 0.5$ | stationary, long memory |
| $0.5 \le d < 1$ | non-stationary (infinite variance), but still mean-reverting: shocks eventually die out |
| $d = 1$ | ARIMA: unit root, shocks are permanent |

Here is what different values of $d$ look like, all built from the same shocks:

<<SVG:arfima_paths>>

## The ACF of ARFIMA(0, d, 0)

The slides give (you are not asked to derive these):

:::formula arfima-acf | ACF and variance of ARFIMA(0, d, 0)
$$\rho_k = \frac{\Gamma(1-d)\,\Gamma(k+d)}{\Gamma(d)\,\Gamma(k-d+1)}, \qquad \gamma_0 = \frac{\Gamma(1-2d)}{[\Gamma(1-d)]^2}\,\sigma_e^2$$

*Derive it:* quoted result; $\Gamma(x+1) = x\Gamma(x)$ turns it into $\rho_1 = d/(1-d)$ and $\rho_k = \rho_{k-1}\frac{k-1+d}{k-d}$.
:::

What you **should** derive from them:

**1. $\rho_1$.** Put $k = 1$, then use $\Gamma(1+d) = d\,\Gamma(d)$ and $\Gamma(2-d) = (1-d)\,\Gamma(1-d)$:

$$\rho_1 = \frac{\Gamma(1-d)\cdot d\,\Gamma(d)}{\Gamma(d)\cdot(1-d)\,\Gamma(1-d)} = \frac{d}{1-d}$$

**2. The recursion.** Divide $\rho_k$ by $\rho_{k-1}$; the constants cancel and $\Gamma(x+1) = x\Gamma(x)$ does the rest:

$$\rho_k = \rho_{k-1}\cdot\frac{k-1+d}{k-d}$$

For $d = 0.4$: $\rho_1 = \frac{0.4}{0.6} = 0.667$, $\rho_2 = 0.667\times\frac{1.4}{1.6} = 0.583$, $\rho_3 = 0.583\times\frac{2.4}{2.6} = 0.538$.

**3. The tail.** The ratio is $1 - \frac{1-2d}{k-d}$, so by the same log argument as for $\psi_j$, $\rho_k$ behaves like $k^{-(1-2d)}$:

$$\rho_k \sim \frac{\Gamma(1-d)}{\Gamma(d)}\,k^{2d-1}$$

For $d = 0.4$: $0.671 \times 100^{-0.2} = 0.267$ at lag 100, matching the exact value.

**4. The variance blows up at the boundary.** As $d \to 0.5$, $\Gamma(1-2d) \to \Gamma(0) = \infty$:

| $d$ | 0.1 | 0.2 | 0.3 | 0.4 | 0.45 |
|---|---|---|---|---|---|
| $\rho_1$ | 0.111 | 0.250 | 0.429 | 0.667 | 0.818 |
| $\gamma_0/\sigma_e^2$ | 1.019 | 1.099 | 1.316 | 2.070 | 3.642 |

For $d = 0.4$: $\gamma_0 = \frac{\Gamma(0.2)}{\Gamma(0.6)^2} = \frac{4.5908}{1.4892^2} = 2.070$. The explosion marks the edge of stationarity.

:::try For ARFIMA(0, 0.25, 0), find $\rho_1$, $\rho_2$ and $\rho_3$.
:::ans
**Step 1.** $\rho_1 = \frac{d}{1 - d} = \frac{0.25}{0.75} = 0.333$.

**Step 2.** $\rho_2 = 0.333 \cdot \frac{1 + 0.25}{2 - 0.25} = 0.333 \times \frac{1.25}{1.75} = 0.238$.

**Step 3.** $\rho_3 = 0.238 \cdot \frac{2.25}{2.75} = 0.195$. Compare an AR(1) with the same $\rho_1$: $0.333^3 = 0.037$ at lag 3. The ARFIMA ACF is five times larger.
:::
:::

### A moment estimator of d

Invert $\rho_1 = \frac{d}{1-d}$: $\rho_1 - \rho_1 d = d$, so

:::formula d-moment | Moment estimate of d
$$\hat d = \frac{\hat\rho_1}{1 + \hat\rho_1}$$

*Derive it:* solve $\rho_1 = d/(1-d)$ for $d$.
:::

**ARFIMA or AR(1)?** A series has $\hat\rho_1 = 0.50$, $\hat\rho_2 = 0.41$, $\hat\rho_3 = 0.36$.

- ARFIMA: $\hat d = \frac{0.5}{1.5} = \frac13$. Implied $\rho_2 = 0.5\times\frac{4/3}{5/3} = 0.40$ and $\rho_3 = 0.40\times\frac{7/3}{8/3} = 0.35$.
- AR(1) with $\phi = 0.5$: implied $\rho_2 = 0.25$, $\rho_3 = 0.125$.

The sample decays slowly (each lag keeps about 80%), which ARFIMA matches and AR(1) cannot. The estimator is simple but uses only $\hat\rho_1$, which mixes short- and long-run effects; [GPH and local Whittle](/09_4_periodogram_gph) are better.

:::try A series has $\hat\rho_1 = 0.4$. Estimate $d$ and $H$. Is it long memory?
:::ans
**Step 1.** $\hat d = \frac{0.4}{1 + 0.4} = \frac{0.4}{1.4} = 0.286$.

**Step 2.** $H = d + 0.5 = 0.786$.

**Step 3.** $0 < \hat d < 0.5$: stationary **long memory** (persistent). Check: $\frac{0.286}{1 - 0.286} = 0.4$ ✓.
:::
:::

### Long memory keeps forecasts useful

For FI(0.4), the [forecast error variance](/08_1_mmse_forecasts) $\sigma_e^2\sum_{j<h}\psi_j^2$ as a fraction of $\gamma_0 = 2.070$ is 0.48, 0.56, 0.64, 0.69 and 0.78 at $h = 1, 2, 5, 10, 50$. Even 50 steps ahead the forecast removes 22% of the variance. An AR(1) with the same $\rho_1$ is already at 0.98 by $h = 5$.

:::key
- $(1-B)^d = \sum\pi_jB^j$ with $\pi_j = \pi_{j-1}\frac{j-1-d}{j}$; $(1-B)^{-d} = \sum\psi_jB^j$ with $\psi_j = \psi_{j-1}\frac{j-1+d}{j}$; $\pi_0 = \psi_0 = 1$.
- The gamma forms give these recursions via $\Gamma(x+1) = x\Gamma(x)$.
- $\psi_j \sim j^{d-1}/\Gamma(d)$: power decay. Stationary iff $d < 0.5$; invertible iff $d > -0.5$.
- $\rho_1 = \frac{d}{1-d}$, $\rho_k = \rho_{k-1}\frac{k-1+d}{k-d}$, $\rho_k \sim Ck^{2d-1}$.
- $\gamma_0 = \frac{\Gamma(1-2d)}{\Gamma(1-d)^2}\sigma_e^2$ explodes as $d \to 0.5$.
- Moment estimator $\hat d = \frac{\hat\rho_1}{1+\hat\rho_1}$.
- ARFIMA$(p,d,q)$: $\phi(B)(1-B)^dY_t = \theta(B)e_t$; $d$ is the long run, $\phi, \theta$ the short run.
:::

:::mistakes
- Mixing up the two recursions. AR weights $\pi$ use $j - 1 - d$ (and are negative for $0 < d < 1$); MA weights $\psi$ use $j - 1 + d$.
- Forgetting that $\pi_0 = 1$ multiplies the newest value in a fractional difference.
- Saying ARFIMA is stationary for $d < 1$. It needs $d < 0.5$; between 0.5 and 1 it is non-stationary but mean-reverting.
- Copying the slide's $\psi_j \sim j^{-d-1}/\Gamma(-d)$ for the MA weights; that is the AR-weight rate.
- Writing $\rho_k \sim Ck^{\alpha}$ with $\alpha = 2d - 1 > 0$ (another slide slip, corrected in the Hurst lecture, [lesson 9.3](/09_3_hurst)). The exponent $2d - 1$ is negative for $d < 0.5$: the ACF decays.
:::

:::exam
- "For $d = 0.2$, compute $\psi_1, \psi_2, \psi_3$ and $\pi_1, \pi_2, \pi_3$" (slide exercise; also mock Q17 with $d = 0.3$).
- "Using $\Gamma(x+1) = x\Gamma(x)$, show that $\rho_1 = d/(1-d)$" and "derive the recursion for $\rho_k$".
- "Show that ARFIMA(0, d, 0) is stationary iff $d < 0.5$" (square-summability of $\psi_j$).
- "Compute the truncated fractional difference" of a short series.
- "Tabulate the behaviour for different ranges of $d$"; "which parameters control short-run and long-run behaviour?"
:::

:::def
An **ARFIMA($p$, $d$, $q$)** process satisfies $\phi(B)(1-B)^dY_t = \theta(B)e_t$ with fractional $d$, where $(1-B)^d = \sum_{j\ge0}\pi_jB^j$, $\pi_j = \frac{\Gamma(j-d)}{\Gamma(j+1)\Gamma(-d)}$. **Fractionally integrated noise** ARFIMA(0, $d$, 0) is stationary for $d < 0.5$ and invertible for $d > -0.5$, with $\psi_j = \frac{\Gamma(j+d)}{\Gamma(j+1)\Gamma(d)}$, $\rho_1 = \frac{d}{1-d}$, $\rho_k = \rho_{k-1}\frac{k-1+d}{k-d}$ and $\rho_k \sim Ck^{2d-1}$; for $0 < d < 0.5$ it has long memory.
:::

## Quick Check

:::q Q1 · For $d = 0.2$, compute $\psi_1, \psi_2, \psi_3$ and $\pi_1, \pi_2, \pi_3$.
:::ans
**Step 1. Ratio rules:** $\psi_j = \psi_{j-1}\dfrac{j - 1 + d}{j}$ and $\pi_j = \pi_{j-1}\dfrac{j - 1 - d}{j}$, starting from $\psi_0 = \pi_0 = 1$.

**Step 2. ψ-weights** ($d = 0.2$):
- $\psi_1 = 1 \times \dfrac{0 + 0.2}{1} = 0.2$
- $\psi_2 = 0.2 \times \dfrac{1.2}{2} = 0.12$
- $\psi_3 = 0.12 \times \dfrac{2.2}{3} = 0.088$

**Step 3. π-weights:**
- $\pi_1 = 1 \times \dfrac{0 - 0.2}{1} = -0.2$
- $\pi_2 = -0.2 \times \dfrac{0.8}{2} = -0.08$
- $\pi_3 = -0.08 \times \dfrac{1.8}{3} = -0.048$

**Answer:** $\boxed{\psi = 0.2,\; 0.12,\; 0.088;\quad \pi = -0.2,\; -0.08,\; -0.048}$.
:::
:::

:::q Q2 · With $d = 0.5$ and $y_1, \dots, y_4 = 4, 6, 5, 8$, compute the truncated $x_4 = (1-B)^{0.5}y_4$.
:::ans
**Step 1. π-weights for $d = 0.5$:**
- $\pi_1 = -0.5$
- $\pi_2 = -0.5 \times \dfrac{1 - 0.5}{2} = -0.5 \times 0.25 = -0.125$
- $\pi_3 = -0.125 \times \dfrac{2 - 0.5}{3} = -0.125 \times 0.5 = -0.0625$

**Step 2. Apply** $x_4 = y_4 + \pi_1y_3 + \pi_2y_2 + \pi_3y_1$ (stop at the first observation):
$$x_4 = 8 - 0.5(5) - 0.125(6) - 0.0625(4) = 8 - 2.5 - 0.75 - 0.25 = 4.5.$$

**Answer:** $\boxed{x_4 = 4.5}$.
:::
:::

:::q Q3 · ARFIMA(0, −0.2, 0): find $\rho_1$, $\rho_2$. Persistent or anti-persistent? And for $d = 0.25$, find $\gamma_0/\sigma_e^2$ given $\Gamma(0.5) = 1.7725$ and $\Gamma(0.75) = 1.2254$.
:::ans
**Step 1. $\rho_1$:** $\rho_1 = \dfrac{d}{1 - d} = \dfrac{-0.2}{1.2} = -0.167$.

**Step 2. $\rho_2$** (ratio rule $\rho_k = \rho_{k-1}\frac{k - 1 + d}{k - d}$):
$$\rho_2 = -0.167 \times \frac{1 - 0.2}{2 + 0.2} = -0.167 \times \frac{0.8}{2.2} = -0.061.$$

**Step 3. Classify:** negative correlations, so **anti-persistent**: an above-average value tends to be followed by below-average ones.

**Step 4. Variance for $d = 0.25$:** $\dfrac{\gamma_0}{\sigma_e^2} = \dfrac{\Gamma(1 - 2d)}{\Gamma(1 - d)^2} = \dfrac{\Gamma(0.5)}{\Gamma(0.75)^2} = \dfrac{1.7725}{1.2254^2} = \dfrac{1.7725}{1.5016} = 1.180$.

**Answer:** $\boxed{\rho_1 = -0.167,\; \rho_2 = -0.061}$ (anti-persistent); $\boxed{\gamma_0/\sigma_e^2 = 1.180}$, much smaller than 2.070 at $d = 0.4$: the variance explodes only near $d = 0.5$.
:::
:::
