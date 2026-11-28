**A time series is a random variable at every time point, so it is described by four functions of time: the mean $\mu_t$, the variance $\sigma_t^2$, the autocovariance $\gamma_{t,s}$ and the autocorrelation $\rho_{t,s}$.** Computing them for three classic processes shows you exactly how a series can fail to be stable, which is what the next lesson on stationarity is about.

## The Problem: What Does "the Mean at Time t" Even Mean?

You observe one path of a series: one value at each time. Yet the theory talks about $E(Y_{10})$, the "expected value at time 10". With only one number at $t = 10$, what is being averaged?

- If you just average the observed path over time, you mix together values from different times, which may behave differently (a trending series is low early and high late).
- You need a language that can say "the spread grows with time" or "values far apart are still linked".

## The Idea: Many Parallel Universes

Imagine running history many times. Each run (each "universe") produces its own complete path of the series. At a **fixed** time $t$, collect the value $Y_t$ from every universe. That collection has a distribution, and you can ask for its average and spread. Averages are always taken **across universes at a fixed time**, never along one path.

:::analogy
Think of 1000 students all writing the same 3-hour exam, with their running score recorded every 30 minutes. "Mean score at 1 hour" is the average over the 1000 students at the 1-hour mark. It can differ from the mean at 2 hours. "Covariance between the 1-hour and 2-hour scores" asks: do students who are ahead at 1 hour tend to still be ahead at 2 hours?
:::

That gives four functions:

:::formula mean-fn | Mean function
$$\mu_t = E(Y_t)$$

*Meaning:* where the series is on average at time $t$, averaged across universes.
:::

:::formula var-fn | Variance function
$$\sigma_t^2 = \text{Var}(Y_t) = E(Y_t - \mu_t)^2$$

*Meaning:* how spread out the series is at time $t$.
:::

:::formula acov-fn | Autocovariance function
$$\gamma_{t,s} = \text{Cov}(Y_t, Y_s) = E[(Y_t-\mu_t)(Y_s-\mu_s)]$$

*Meaning:* whether the values at times $t$ and $s$ move together. At $s = t$ it is the variance.
:::

:::formula acorr-fn | Autocorrelation function
$$\rho_{t,s} = \frac{\gamma_{t,s}}{\sqrt{\sigma_t^2\,\sigma_s^2}}$$

*Meaning:* the autocovariance scaled to lie in $[-1, 1]$, with $\rho_{t,t} = 1$.
:::

Two facts to keep: $\gamma_{t,t} = \sigma_t^2$ and $\rho_{t,t} = 1$. "Auto" just means the series is compared with itself at another time.

## Discover It with Small Numbers

Take the simplest random walk: a coin is tossed each day, $e_t = +1$ or $-1$ with probability $\frac12$ each, and $Y_t = e_1 + e_2 + \cdots + e_t$ (your running score). There are only $2^3 = 8$ equally likely universes for three days, so you can list them all and compute everything exactly.

| Universe | $e_1, e_2, e_3$ | $Y_1$ | $Y_2$ | $Y_3$ |
|---|---|---|---|---|
| 1 | $-,-,-$ | $-1$ | $-2$ | $-3$ |
| 2 | $-,-,+$ | $-1$ | $-2$ | $-1$ |
| 3 | $-,+,-$ | $-1$ | $0$ | $-1$ |
| 4 | $-,+,+$ | $-1$ | $0$ | $1$ |
| 5 | $+,-,-$ | $1$ | $0$ | $-1$ |
| 6 | $+,-,+$ | $1$ | $0$ | $1$ |
| 7 | $+,+,-$ | $1$ | $2$ | $1$ |
| 8 | $+,+,+$ | $1$ | $2$ | $3$ |

Read down each column (across universes):

1. **Mean function.** Every column averages to 0, so $\mu_t = 0$ for all $t$.
2. **Variance function.** Averages of squares: $\text{Var}(Y_1) = 1$, $\text{Var}(Y_2) = 2$, $\text{Var}(Y_3) = 3$. The spread **grows with time**: $\sigma_t^2 = t$.
3. **Autocovariance.** Averaging the products: $\text{Cov}(Y_1, Y_2) = 1$, $\text{Cov}(Y_1, Y_3) = 1$, $\text{Cov}(Y_2, Y_3) = 2$. The pattern is $\gamma_{t,s} = \min(t, s)$.

Here $\sigma^2 = \text{Var}(e_t) = 1$. In general (any white noise with variance $\sigma^2$) you get $\sigma_t^2 = t\sigma^2$ and $\gamma_{t,s} = \min(t,s)\,\sigma^2$.

Notice: $\text{Cov}(Y_1, Y_2) = 1$ but $\text{Cov}(Y_2, Y_3) = 2$. Both pairs are one step apart, yet their covariances differ. **The link between two values depends on where they sit in time, not only on the gap.** Keep that in mind; it is exactly what stationarity will forbid.

## The Proof Is What You Just Did

Now derive the four functions for the three classic processes on the slides. Throughout, $e_t$ is white noise: mean 0, variance $\sigma^2$, uncorrelated across time (see [White Noise and the Future-News Rule](/02_1_white_noise)).

### 1. Linear trend plus noise

$Y_t = a + bt + e_t$. Slide numbers: $a = 2$, $b = 0.5$.

- **Mean:** $\mu_t = a + bt + E(e_t) = a + bt$. So $\mu_{10} = 7$, $\mu_{20} = 12$, $\mu_{100} = 52$: it moves with $t$.
- **Variance:** the constant $a + bt$ adds no spread, so $\sigma_t^2 = \text{Var}(e_t) = \sigma^2$.
- **Autocovariance:** $\gamma_{t,s} = \text{Cov}(e_t, e_s) = 0$ for $t \ne s$, and $\sigma^2$ for $t = s$. So $\rho_{t,s} = 0$ for $t \ne s$.

Only the mean depends on $t$. Subtract the line $a + bt$ and what is left is white noise.

### 2. Random walk

$Y_t = e_1 + e_2 + \cdots + e_t$, which is the same as $Y_t = Y_{t-1} + e_t$ with $Y_0 = 0$.

- **Mean:** $\mu_t = 0 + 0 + \cdots + 0 = 0$.
- **Variance:** the shocks are uncorrelated, so the variance of the sum is the sum of variances: $\sigma_t^2 = t\sigma^2$.
- **Autocovariance**, for $t \le s$: split the later value as $Y_s = Y_t + (e_{t+1} + \cdots + e_s)$. The shocks after time $t$ are uncorrelated with $Y_t$, which is built from $e_1, \dots, e_t$ only. So

:::formula rw-acov | Random walk autocovariance
$$\gamma_{t,s} = \text{Cov}(Y_t, Y_t) + 0 = t\sigma^2 = \min(t,s)\,\sigma^2.$$

*Derive it:* for $t \le s$ write $Y_s = Y_t + (e_{t+1} + \dots + e_s)$. The later shocks are independent of $Y_t$, so only $\text{Var}(Y_t) = t\sigma^2$ is left.
:::

- **Autocorrelation:**

$$\rho_{t,s} = \frac{t\sigma^2}{\sqrt{t\sigma^2 \cdot s\sigma^2}} = \sqrt{\frac{t}{s}}\qquad (t \le s).$$

| $t$ | $s$ | gap | $\rho_{t,s} = \sqrt{t/s}$ |
|---|---|---|---|
| 9 | 10 | 1 | 0.949 |
| 4 | 9 | 5 | 0.667 |
| 50 | 100 | 50 | 0.707 |
| 10 | 100 | 90 | 0.316 |

Same gap of 50? Compare $(50, 100)$ with $(10, 60)$ yourself: the correlations differ. The mean is constant, but the variance grows and the correlation depends on position. (The same results come out of [shock bookkeeping](/02_2_shock_bookkeeping): the shared shocks of $Y_t$ and $Y_s$ are $e_1, \dots, e_t$, each with coefficients $1 \times 1$.)

### 3. A wave with a random starting point

$Y_t = \cos(\omega t + U)$, with $U \sim \text{Uniform}(0, 2\pi)$ chosen once per universe. Every path is a perfect cosine wave; only its phase is random. The slides use $\omega = 2\pi/12$ (a 12-step wave).

- **Mean:** averaging $\cos(\omega t + u)$ over a full circle of $u$ gives 0, for any $t$. So $\mu_t = 0$.
- **Autocovariance:** use $\cos A\cos B = \frac12[\cos(A - B) + \cos(A + B)]$ with $A = \omega t + U$, $B = \omega(t+h) + U$:

$$Y_tY_{t+h} = \tfrac12\cos(\omega h) + \tfrac12\cos(2\omega t + \omega h + 2U).$$

The second term again averages to 0 over $U$. So

:::formula cosine-acov | Random-phase cosine wave: autocovariance
$$\gamma(h) = \tfrac12\cos(\omega h).$$

*Derive it:* use $\cos A\cos B = \frac12[\cos(A-B) + \cos(A+B)]$; the term containing the random phase $U$ averages to 0.
:::

- **Variance:** $h = 0$ gives $\sigma_t^2 = \frac12$ for every $t$.

With $\omega = 2\pi/12$: $\gamma_0 = 0.5$, $\gamma_3 = 0$, $\gamma_6 = -0.5$. Nothing depends on $t$, only on the gap $h$. A wave that looks seasonal can still have a constant mean, constant variance and gap-only covariance, as long as its starting point is random.

## The Three Classics Side by Side

| Process | $\mu_t$ | $\sigma_t^2$ | $\gamma_{t,s}$ | What depends on $t$? |
|---|---|---|---|---|
| Trend + noise | $a + bt$ | $\sigma^2$ | 0 for $t \ne s$ | the mean |
| Random walk | 0 | $t\sigma^2$ | $\min(t,s)\,\sigma^2$ | variance and covariance |
| Random-phase wave | 0 | $\tfrac12$ | $\tfrac12\cos(\omega(s-t))$ | nothing: only the gap matters |

Only the last one is "stable over time". The next lesson, [Stationarity](/01_3_stationarity), turns that into a definition.

:::key
- The four functions: $\mu_t = E(Y_t)$, $\sigma_t^2 = \text{Var}(Y_t)$, $\gamma_{t,s} = \text{Cov}(Y_t, Y_s)$, $\rho_{t,s} = \gamma_{t,s}/(\sigma_t\sigma_s)$.
- Expectations are taken across many parallel paths at a fixed time, not along one path.
- Trend + noise: only the mean moves.
- Random walk: constant mean, but $\text{Var}(Y_t) = t\sigma^2$ and $\text{Cov}(Y_t, Y_s) = \min(t,s)\sigma^2$.
- Random-phase cosine: $\gamma(h) = \frac12\cos(\omega h)$, depends only on the gap.
:::

:::mistakes
- Saying the random walk is stable "because its mean is constant". Its variance $t\sigma^2$ grows.
- Writing $\gamma_{t,s} = s\sigma^2$ or $\max(t,s)\sigma^2$ for the random walk. Only the **shared** shocks count, and there are $\min(t,s)$ of them.
- Forgetting that $\rho_{t,s}$ divides by **both** standard deviations, $\sigma_t$ and $\sigma_s$, which differ for a random walk.
- Thinking any wave pattern means the mean changes with $t$. A cosine with a random phase has $\mu_t = 0$ for every $t$.
:::

:::exam
- "Define the mean, variance, autocovariance and autocorrelation functions."
- "For $Y_t = 5 + 2t + e_t$ find $\mu_t$, $\sigma_t^2$, $\gamma_{t,s}$." (slide exercise)
- "For a random walk with $\sigma^2 = 4$ find $\gamma_{3,8}$ and $\rho_{3,8}$." Write the split $Y_8 = Y_3 + (e_4 + \cdots + e_8)$ and say the later shocks are uncorrelated with $Y_3$.
- "Show that $Y_t = \cos(\omega t + U)$ has autocovariance depending only on the lag."
:::

:::def
For a process $\{Y_t\}$: the **mean function** is $\mu_t = E(Y_t)$; the **variance function** is $\sigma_t^2 = \text{Var}(Y_t)$; the **autocovariance function** is $\gamma_{t,s} = \text{Cov}(Y_t, Y_s) = E[(Y_t - \mu_t)(Y_s - \mu_s)]$; the **autocorrelation function** is $\rho_{t,s} = \gamma_{t,s}/\sqrt{\sigma_t^2\sigma_s^2}$. Expectations are over the ensemble of possible paths at fixed times.
:::

## Quick Check

:::q Q1 · Random walk with $\sigma^2 = 4$. Find $\gamma_{3,8}$ and $\rho_{3,8}$.
:::ans
$\gamma_{3,8} = \min(3,8)\sigma^2 = 3 \times 4 = 12$. $\rho_{3,8} = \sqrt{3/8} = 0.612$. The two values share the shocks $e_1, e_2, e_3$ only.
:::
:::

:::q Q2 · $Y_t = e_t + 0.8e_{t-1}$. Find $\sigma_t^2$, $\gamma_{t,t+1}$ and $\rho_{t,t+1}$. Do they depend on $t$?
:::ans
$\sigma_t^2 = (1 + 0.64)\sigma^2 = 1.64\sigma^2$. $Y_t$ and $Y_{t+1}$ share only $e_t$ (coefficients $1$ and $0.8$), so $\gamma_{t,t+1} = 0.8\sigma^2$ and $\rho = 0.8/1.64 = 0.488$. None of these depend on $t$.
:::
:::

:::q Q3 · $Y_t = t\,e_t$. Find $\mu_t$ and $\sigma_t^2$.
:::ans
$\mu_t = t \cdot 0 = 0$. $\sigma_t^2 = t^2\sigma^2$, because a constant multiplier comes out of a variance squared. So the spread grows with time even though the mean is constant: $\sigma^2, 4\sigma^2, 9\sigma^2, \dots$
:::
:::
