**An ARMA process forgets a shock exponentially fast: each extra lag multiplies its correlation by the same factor less than 1. A long-memory process forgets like a power of the lag, so correlations linger for hundreds of lags and, added up, are infinite.** Two processes can agree at lag 1 and still have completely different memories; you only see the difference in the tail of the ACF.

*You need:* [3.6 AR(1)](/03_6_ar1_random_walk) and [3.5 Variance of the Sample Mean](/03_5_mean_variance_tricks).

## The Problem: Same Start, Very Different Memory

Here are two stationary processes. Both have lag-1 autocorrelation $\rho_1 = \frac23$.

- An AR(1) with $\phi = \frac23$, so $\rho_k = \phi^k$ ([AR(1)](/03_6_ar1_random_walk)).
- **Fractionally integrated noise** with $d = 0.4$, written FI(0.4) or ARFIMA(0, 0.4, 0). You will build it in [the next lesson](/09_2_arfima); for now just look at its ACF.

| lag $k$ | AR(1), $\phi = 2/3$ | FI, $d = 0.4$ |
|---|---|---|
| 1 | 0.667 | 0.667 |
| 2 | 0.444 | 0.583 |
| 3 | 0.296 | 0.538 |
| 10 | 0.017 | 0.424 |
| 20 | 0.0003 | 0.369 |
| 50 | $1.6\times10^{-9}$ | 0.307 |
| 100 | $2.5\times10^{-18}$ | 0.267 |

When does each correlation fall to 0.25?

- AR(1): $(2/3)^k = 0.25$ gives $k = \frac{\ln 0.25}{\ln(2/3)} \approx 3.4$ lags.
- FI(0.4): about **140** lags.

What's wrong with treating them the same?

- If you look only at $\rho_1$ (or the first two or three lags), they look alike.
- But one forgets in about 3 periods and the other in about 140. Forecasts, confidence intervals and risk all depend on which one you have.
- ARMA can't produce the second pattern at all, no matter how you pick $p$ and $q$.

Both ACFs out to lag 100:

<<SVG:short_vs_long_memory>>

## The Idea: Exponential Decay vs Power Decay

Compare what happens to each ACF when you move further out:

- **Exponential (geometric) decay** $\rho_k \approx C r^k$ with $0 < r < 1$. Every extra lag multiplies by the same $r$. Ten more lags multiply by $r^{10}$: with $r = \frac23$ that is 0.017. It collapses.
- **Power (hyperbolic) decay** $\rho_k \approx C k^{2d-1}$. For $d = 0.4$ this is $C k^{-0.2}$. Here it is *doubling* the lag that multiplies by a fixed factor: $2^{-0.2} = 0.87$. Going from lag 50 to lag 100 loses only 13%.

**Persistence** is the tendency of past values (and past shocks) to keep influencing future values for a long time. It is the degree of memory a series has.

:::analogy
Two ways a rumour can fade. In a small office, each day half the people who knew it forget it: after a week it's gone (exponential). On the internet, the story keeps getting rediscovered: a year later fewer people talk about it than in the first week, but it never quite disappears, and the total number of mentions keeps growing (power law). Same buzz on day one, completely different memory.
:::

### A shock's lifetime

Follow a single unit shock. Its effect on the value $j$ periods later is the MA weight $\psi_j$ ([ψ-weights](/04_3_arma_weights)).

| $j$ | AR(1), $\phi = 0.5$: $\psi_j = 0.5^j$ | FI, $d = 0.4$ |
|---|---|---|
| 1 | 0.500 | 0.400 |
| 5 | 0.031 | 0.168 |
| 10 | 0.001 | 0.112 |
| 50 | ≈ 0 | 0.043 |

The AR shock starts bigger but is gone within about 10 periods; its total effect $\sum_j 0.5^j = 2$ is finite. The long-memory shock starts smaller but is still felt 50 periods later; its total effect has reached 5.42 by $j = 50$ and keeps growing.

## The Definition: Do the Correlations Add Up?

The clean mathematical line between the two is whether the autocorrelations are **summable**:

- **Short memory:** $\sum_k |\rho_k| < \infty$. The correlations add up to a finite total. For the AR(1) above, $\sum_{k\ge1}\phi^k = \frac{\phi}{1-\phi} = 2$.
- **Long memory:** $\sum_k \rho_k = \infty$. The correlations decay so slowly that their total is infinite.

**When does $\rho_k \sim C k^{2d-1}$ add up?** Use the p-series test you know from calculus: $\sum_k k^{-p}$ converges if and only if $p > 1$. Here $p = 1 - 2d$, so

:::formula long-memory | Long memory: correlations that never add up
$$\sum_k k^{2d-1} < \infty \iff 1 - 2d > 1 \iff d < 0$$

*Derive it:* with $\rho_k \sim Ck^{2d-1}$, $\sum\rho_k$ is a $p$-series. It converges only when $1 - 2d > 1$, so for $d > 0$ the sum is infinite.
:::

So the sum **diverges** exactly when $d \ge 0$. Together with stationarity, which needs $d < 0.5$ (next lesson), **long memory means $0 < d < 0.5$**. You can watch the divergence for $d = 0.4$: the partial sums $\sum_{k=1}^{K}\rho_k$ are 5.0, 33, 210 and 1330 for $K = 10, 100, 1000, 10000$.

:::try With $\rho_k \sim Ck^{2d-1}$, decide whether $\sum_k \rho_k$ is finite for $d = 0.3$ and for $d = -0.2$. Which is long memory?
:::ans
**Step 1. $d = 0.3$:** $\rho_k \sim Ck^{-0.4}$, a $p$-series with $p = 0.4 \le 1$. The sum **diverges**: long memory.

**Step 2. $d = -0.2$:** $\rho_k \sim Ck^{-1.4}$, with $p = 1.4 > 1$. The sum **converges**: short memory (anti-persistent, since $\rho_1 < 0$).

**Step 3. Rule:** the sum diverges exactly when $1 - 2d \le 1$, that is $d \ge 0$; with stationarity ($d < 0.5$), long memory means $0 < d < 0.5$.
:::
:::

## Where It Shows Up

- **The Nile.** Annual minimum water levels at Roda, AD 622–1284 ($n = 663$), studied by H. E. Hurst when designing dams. Sample ACF $\hat\rho_1 = 0.57$, $\hat\rho_{10} = 0.28$, $\hat\rho_{50} = 0.13$: still well above the $\pm 2/\sqrt{663} = \pm0.078$ band at lag 50. Long runs of wet and dry years: the "Joseph effect" (seven fat years, seven lean years).
- **Volatility of stock returns.** For daily DAX returns $r_t$, the ACF is essentially zero (no memory in the *direction*). For $|r_t|$, the size of the move, 87 of the first 100 lags are significant. Big moves follow big moves: **volatility clustering**.
- **Interest rates** (long-term yields), **temperature** and **rainfall/drought**: above-average years tend to follow above-average years.

## Why It Matters: Averages Become Untrustworthy

From the [variance of a sum](/03_5_mean_variance_tricks), for a stationary series with variance $\sigma^2$:

$$\text{Var}(\bar y_n) = \frac{\sigma^2}{n}\left[1 + 2\sum_{k=1}^{n-1}\left(1 - \frac kn\right)\rho_k\right]$$

Define the **effective sample size** $n_{\text{eff}} = \frac{\sigma^2}{\text{Var}(\bar y_n)}$: the number of independent observations that would give the same precision.

- **White noise:** the bracket is 1, so $n_{\text{eff}} = n$.
- **Short memory:** the bracket settles to a constant. For AR(1) it tends to $\frac{1+\phi}{1-\phi} = 5$ when $\phi = \frac23$, so $n_{\text{eff}} \approx n/5$. Worse, but it still grows with $n$.
- **Long memory:** $\sum_{k<n}\rho_k$ grows like $n^{2d}$, so $\text{Var}(\bar y_n) \propto n^{2d-1}$, much slower than $1/n$.

| $n$ | white noise | AR(1), $\phi = 2/3$ | FI, $d = 0.4$ |
|---|---|---|---|
| 10 | 10 | 2.6 | 1.7 |
| 100 | 100 | 20.5 | 2.7 |
| 1000 | 1000 | 200.5 | 4.3 |

With $d = 0.4$, a thousand observations carry the information of about four independent ones. The usual $\bar y \pm 1.96\sigma/\sqrt n$ interval is far too narrow, and "trends" found in persistent series (temperatures, river flows) need long-memory-aware tests.

## Anti-Persistence

When $-0.5 < d < 0$ the process is **anti-persistent** (also called intermediate memory). All correlations are small and **negative**: a high value tends to be followed by low ones. For $d = -0.3$:

| $k$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $\rho_k$ | −0.231 | −0.070 | −0.036 | −0.023 |

These are summable ($\sum|\rho_k| < \infty$), and in fact the negative values add up to cancel $\rho_0 = 1$ exactly: $\sum_{k=-\infty}^{\infty}\rho_k = 0$. The path looks rough and keeps reverting to its mean.

:::key
- Persistence = how long past shocks keep influencing the future.
- Short memory (ARMA): $\rho_k \approx Cr^k$, exponential decay, $\sum|\rho_k| < \infty$.
- Long memory: $\rho_k \approx Ck^{2d-1}$, power decay, $\sum\rho_k = \infty$ for $0 < d < 0.5$ (p-series with $p = 1 - 2d$).
- Matching the first few lags says nothing about memory; look at the tail of the ACF.
- Long memory makes $\text{Var}(\bar y) \propto n^{2d-1}$: the effective sample size is tiny.
- Anti-persistence ($-0.5 < d < 0$): small negative correlations, mean reversion, $\sum_{-\infty}^{\infty}\rho_k = 0$.
:::

:::mistakes
- Calling any slowly decaying sample ACF "long memory". A random walk also decays slowly, but it is non-stationary; long memory is a property of a **stationary** process ($d < 0.5$).
- Calling an AR(1) with $\phi = 0.95$ long memory. Its decay is slow but still exponential, and $\sum\phi^k = 19$ is finite.
- Saying returns have long memory because volatility does. The DAX shows no memory in $r_t$ and strong memory in $|r_t|$.
- Getting the p-series condition backwards: $\sum k^{-p}$ converges for $p > 1$, so $k^{2d-1}$ is summable for $d < 0$.
:::

:::exam
- "Distinguish short and long memory. Show that $\sum\rho_k$ diverges for $0 < d < 0.5$."
- "Give examples of persistent series and explain why persistence matters for forecasting and risk."
- "An MA(1) has $\rho_1 = 0.4$. For $n = 50$, compute $\text{Var}(\bar y_n)/\sigma^2$ and $n_{\text{eff}}$" (slide exercise).
- "Classify these sample ACF patterns" (short memory, long memory, anti-persistent, white noise).
:::

:::def
A stationary process has **short memory** if $\sum_k|\rho_k| < \infty$, typically with $\rho_k \approx Cr^k$, $0 < r < 1$ (ARMA). It has **long memory** if $\rho_k \sim Ck^{2d-1}$ with $0 < d < 0.5$, so that the autocorrelations decay hyperbolically and $\sum_k\rho_k = \infty$. With $-0.5 < d < 0$ the process is **anti-persistent**: its autocorrelations are negative and summable, with $\sum_{k=-\infty}^{\infty}\rho_k = 0$.
:::

## Quick Check

:::q Q1 · An MA(1) has $\rho_1 = 0.4$ and $\rho_k = 0$ for $k \ge 2$. For $n = 50$, find $\text{Var}(\bar y_n)/\sigma^2$ and $n_{\text{eff}}$.
:::ans
**Step 1. Formula:** $\text{Var}(\bar y) = \dfrac{\sigma^2}{n}\Big[1 + 2\sum_{k=1}^{n-1}\Big(1 - \dfrac kn\Big)\rho_k\Big]$, with $\sigma^2 = \gamma_0$.

**Step 2. Only $k = 1$ contributes:**
$$1 + 2\Big(1 - \frac{1}{50}\Big)(0.4) = 1 + 2(0.98)(0.4) = 1 + 0.784 = 1.784.$$

**Step 3. Variance of the mean:** $\text{Var}(\bar y)/\sigma^2 = 1.784/50 = 0.0357$.

**Step 4. Effective sample size:** $n_{\text{eff}} = \dfrac{\sigma^2}{\text{Var}(\bar y)} = \dfrac{50}{1.784} = 28.0$.

**Answer:** $\boxed{0.0357,\; n_{\text{eff}} = 28.0}$. Positive correlation means each new point repeats some old information.
:::
:::

:::q Q2 · An AR(1) has $\phi = 0.8$. Find the half-life of a shock and its effect after 10 periods. Compare with $\psi_{10} = 0.066$ and $\psi_{20} = 0.041$ for FI(0.3).
:::ans
**Step 1. Half-life:** solve $0.8^k = 0.5$. Take logs: $k\ln 0.8 = \ln 0.5$, so
$$k = \frac{\ln 0.5}{\ln 0.8} = \frac{-0.693}{-0.223} = 3.1 \text{ periods}.$$

**Step 2. Effect after 10 periods:** $0.8^{10} = 0.107$, larger than FI(0.3)'s $0.066$.

**Step 3. Effect after 20 periods:** $0.8^{20} = 0.107^2 = 0.012$, now smaller than FI(0.3)'s $0.041$.

**Answer:** half-life 3.1 periods; the AR weight leads at lag 10 but falls behind by lag 20. The power-law weight $\psi_j \sim j^{-0.7}$ overtakes the exponential $0.8^j$ and stays ahead forever.
:::
:::

:::q Q3 · Classify: (a) 0.62, 0.38, 0.24, 0.15, 0.09, … ≈ 0 by lag 10; (b) 0.45, 0.38, 0.35, 0.33, … still 0.20 at lag 80; (c) −0.25, −0.07, −0.04, −0.02, …; (d) all inside $\pm 2/\sqrt n$.
:::ans
**(a)** Ratios of neighbours: $0.38/0.62 = 0.61$, $0.24/0.38 = 0.63$, $0.15/0.24 = 0.63$: a constant factor, so geometric decay. **Short memory** (AR(1)-like, $\phi \approx 0.62$).

**(b)** Ratios $0.84, 0.92, 0.94, \dots$ creep towards 1, and $\rho_{80} = 0.20$ is still large: hyperbolic decay. **Long memory**.

**(c)** Small negative values shrinking slowly. **Anti-persistent** ($d < 0$).

**(d)** Nothing outside the band. **No memory**: white noise ($d = 0$, $H = 0.5$).
:::
:::
