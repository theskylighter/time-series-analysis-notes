**A time series is a random variable at every time point, so it is described by four functions of time: the mean $\mu_t$, the variance $\sigma_t^2$, the autocovariance $\gamma_{t,s}$ and the autocorrelation $\rho_{t,s}$.** They are exactly the expectation, variance, covariance and correlation of Chapter 0, applied to $Y_t$. Working them out for three classic processes shows how a series can fail to be stable over time, which is what the next lesson on stationarity is about.

*You need:* all of Chapter 0: [expectation](/00_1_expectation), [variance](/00_2_variance), [covariance and correlation](/00_3_covariance), [white noise and sums of shocks](/00_4_white_noise).

## The Problem: What Does "the Mean at Time t" Even Mean?

You observe one path of a series: one value at each time. Yet the theory talks about $E(Y_{10})$, the "expected value at time 10". With only one number at $t = 10$, what is being averaged?

- If you just average the observed path over time, you mix together values from different times, which may behave differently (a trending series is low early and high late).
- You need a language that can say "the spread grows with time" or "values far apart are still linked".

## The Idea: Many Parallel Universes

Imagine running history many times. Each run (each "universe") produces its own complete path of the series. At a **fixed** time $t$, collect the value $Y_t$ from every universe. That collection is a random variable with a distribution, exactly like the die in lesson 0.1, so you can ask for its average and its spread. Averages are always taken **across universes at a fixed time**, never along one path.

<<SVG:ensemble_slices>>

In the figure, each thin line is one universe. At $t = 10$ the orange histogram collects the values of all universes at that moment; its centre is $E(Y_{10})$ and its width shows $\text{Var}(Y_{10})$. At $t = 40$ the histogram is still centred at 0 but much wider. So the mean is the same at both times, but the variance is not.

:::analogy
Think of 1000 students all writing the same 3-hour exam, with their running score recorded every 30 minutes. "Mean score at 1 hour" is the average over the 1000 students at the 1-hour mark. It can differ from the mean at 2 hours. "Covariance between the 1-hour and 2-hour scores" asks: do students who are ahead at 1 hour tend to still be ahead at 2 hours?
:::

That gives four functions. Each is a Chapter 0 quantity with a time label attached:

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

Two facts to keep: $\gamma_{t,t} = \text{Cov}(Y_t, Y_t) = \sigma_t^2$ (covariance with itself is variance, lesson 0.3) and so $\rho_{t,t} = \sigma_t^2/\sigma_t^2 = 1$. "Auto" just means the series is compared with itself at another time.

## Discover It with Small Numbers: A Coin-Toss Random Walk

A coin is tossed each day: $e_t = +1$ (heads) or $-1$ (tails), with probability $\frac12$ each. Your running score is $Y_t = e_1 + e_2 + \cdots + e_t$. This is the simplest **random walk**.

Check that $e_t$ is white noise (lesson 0.4): $E(e_t) = (+1)\frac12 + (-1)\frac12 = 0$; $\text{Var}(e_t) = E(e_t^2) = 1$ (since $e_t^2 = 1$ always); different tosses are independent, so uncorrelated. So $\sigma^2 = 1$.

For three days there are only $2^3 = 8$ equally likely universes (each has probability $\frac18$). The lattice shows them all:

<<SVG:coin_walk_tree>>

Now list them. First the values of the walk in each universe:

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
| **sum** | | **0** | **0** | **0** |
| **÷ 8** | | **0** | **0** | **0** |

Then the squares (for variances) and the products (for covariances), row by row from the table above:

| Universe | $Y_1^2$ | $Y_2^2$ | $Y_3^2$ | $Y_1Y_2$ | $Y_1Y_3$ | $Y_2Y_3$ |
|---|---|---|---|---|---|---|
| 1 | 1 | 4 | 9 | 2 | 3 | 6 |
| 2 | 1 | 4 | 1 | 2 | 1 | 2 |
| 3 | 1 | 0 | 1 | 0 | 1 | 0 |
| 4 | 1 | 0 | 1 | 0 | $-1$ | 0 |
| 5 | 1 | 0 | 1 | 0 | $-1$ | 0 |
| 6 | 1 | 0 | 1 | 0 | 1 | 0 |
| 7 | 1 | 4 | 1 | 2 | 1 | 2 |
| 8 | 1 | 4 | 9 | 2 | 3 | 6 |
| **sum** | **8** | **16** | **24** | **8** | **8** | **16** |
| **÷ 8** | **1** | **2** | **3** | **1** | **1** | **2** |

How each row is built: universe 3 is tails, heads, tails, so $Y_1 = -1$, $Y_2 = -1 + 1 = 0$, $Y_3 = 0 - 1 = -1$. Then $Y_1Y_3 = (-1)(-1) = 1$, and so on.

Read the last rows. Each universe has probability $\frac18$, so "÷ 8" is the expectation (lesson 0.1).

1. **Mean function.** $E(Y_1) = E(Y_2) = E(Y_3) = 0$. So $\mu_t = 0$ for every $t$.
2. **Variance function.** The means are 0, so $\text{Var}(Y_t) = E(Y_t^2) - 0^2 = E(Y_t^2)$ (shortcut, lesson 0.2). That gives $\text{Var}(Y_1) = 1$, $\text{Var}(Y_2) = 2$, $\text{Var}(Y_3) = 3$. The spread **grows with time**: $\sigma_t^2 = t$.
3. **Autocovariance.** The means are 0, so $\text{Cov}(Y_t, Y_s) = E(Y_tY_s) - 0 \cdot 0 = E(Y_tY_s)$ (shortcut, lesson 0.3). That gives $\text{Cov}(Y_1, Y_2) = 1$, $\text{Cov}(Y_1, Y_3) = 1$, $\text{Cov}(Y_2, Y_3) = 2$. The pattern: $\gamma_{t,s} = \min(t, s)$, the smaller of the two times.

Notice: $\text{Cov}(Y_1, Y_2) = 1$ but $\text{Cov}(Y_2, Y_3) = 2$. Both pairs are one step apart, yet their covariances differ. **The link between two values depends on where they sit in time, not only on the gap.** Keep that in mind; it is exactly what stationarity ([next lesson](/01_3_stationarity)) will forbid.

## The Proof Is What You Just Did

Now derive the four functions for the three classic processes on the slides, with general white noise. Throughout, $e_t \sim WN(0, \sigma^2)$:

$$E(e_t) = 0, \qquad \text{Var}(e_t) = \sigma^2, \qquad \text{Cov}(e_t, e_s) = 0 \;\text{ for } t \neq s.$$

At a fixed time, $t$ itself is just a number, so anything built only from $t$ (like $a + bt$) is a constant.

### 1. Linear trend plus noise

$Y_t = a + bt + e_t$. Slide numbers: $a = 2$, $b = 0.5$.

<<SVG:trend_noise_paths>>

**Mean.**

$$\begin{aligned} \mu_t = E(Y_t) &= E(a + bt) + E(e_t) && \text{expectation of a sum} \\ &= a + bt + 0 && a + bt \text{ is a constant at fixed } t\text{; } E(e_t) = 0 \\ &= a + bt \end{aligned}$$

With the slide numbers: $\mu_{10} = 2 + 0.5(10) = 7$, $\mu_{20} = 12$, $\mu_{100} = 52$. It moves with $t$.

**Variance.**

$$\begin{aligned} \sigma_t^2 = \text{Var}(a + bt + e_t) &= \text{Var}(e_t) && \text{adding a constant does not change the variance} \\ &= \sigma^2 \end{aligned}$$

**Autocovariance** ($t \neq s$).

$$\begin{aligned} \gamma_{t,s} = \text{Cov}(a + bt + e_t,\; a + bs + e_s) &= \text{Cov}(e_t, e_s) && \text{constants drop out of a covariance} \\ &= 0 && \text{white noise, different times} \end{aligned}$$

At $t = s$ it is the variance $\sigma^2$.

**Autocorrelation.** $\rho_{t,s} = \dfrac{0}{\sqrt{\sigma^2\cdot\sigma^2}} = 0$ for $t \neq s$.

Only the mean depends on $t$. Subtract the line $a + bt$ and what is left is white noise.

### 2. Random walk

$Y_t = e_1 + e_2 + \cdots + e_t$ (a sum of $t$ shocks, each with weight 1). Equivalently $Y_t = Y_{t-1} + e_t$ with $Y_0 = 0$.

**Mean.**

$$\mu_t = E(e_1) + E(e_2) + \cdots + E(e_t) = 0 + 0 + \cdots + 0 = 0.$$

**Variance.** Use the rule for a weighted sum of shocks (lesson 0.4): variance $= \sigma^2 \times$ (sum of squared weights). There are $t$ weights, all equal to 1:

$$\sigma_t^2 = \sigma^2(\underbrace{1^2 + 1^2 + \cdots + 1^2}_{t \text{ terms}}) = t\sigma^2.$$

Why the rule holds here: multiplying out $\text{Cov}(Y_t, Y_t)$ gives $t \times t$ pairs. The $t$ pairs of a shock with itself give $\sigma^2$ each; the other $t^2 - t$ pairs are different shocks, covariance 0.

**Autocovariance**, for $t \le s$. Write both values as sums of shocks:

$$Y_t = e_1 + e_2 + \cdots + e_t, \qquad Y_s = e_1 + e_2 + \cdots + e_t + e_{t+1} + \cdots + e_s.$$

*Step 1. Find the shared shocks.* Both contain $e_1, \dots, e_t$. Only $Y_s$ contains $e_{t+1}, \dots, e_s$.

*Step 2. Apply the shared-shock rule (lesson 0.4).* Each shared shock has weight 1 in both, so each contributes $1 \times 1 \times \sigma^2$. There are $t$ shared shocks:

:::formula rw-acov | Random walk autocovariance
$$\gamma_{t,s} = t\sigma^2 = \min(t,s)\,\sigma^2.$$

*Derive it:* for $t \le s$ the two values share the shocks $e_1, \dots, e_t$, each with weight 1 in both, so the covariance is $t \times (1 \times 1)\sigma^2$. Equivalently write $Y_s = Y_t + (e_{t+1} + \dots + e_s)$: the later shocks are uncorrelated with $Y_t$, leaving $\text{Var}(Y_t) = t\sigma^2$.
:::

The same thing written the other way: split $Y_s = Y_t + (e_{t+1} + \cdots + e_s)$ and use "sums split" (lesson 0.3):

$$\gamma_{t,s} = \text{Cov}(Y_t, Y_t) + \text{Cov}(Y_t, e_{t+1} + \cdots + e_s) = t\sigma^2 + 0,$$

because $Y_t$ is built from $e_1, \dots, e_t$ only, and those are uncorrelated with the later shocks.

**Autocorrelation**, $t \le s$:

$$\begin{aligned} \rho_{t,s} &= \frac{\gamma_{t,s}}{\sqrt{\sigma_t^2}\sqrt{\sigma_s^2}} = \frac{t\sigma^2}{\sqrt{t\sigma^2}\,\sqrt{s\sigma^2}} && \text{definition} \\ &= \frac{t\sigma^2}{\sigma^2\sqrt{t}\sqrt{s}} && \sqrt{t\sigma^2} = \sigma\sqrt t \\ &= \frac{t}{\sqrt{t}\,\sqrt{s}} = \frac{\sqrt t}{\sqrt s} = \sqrt{\frac{t}{s}} && t = \sqrt t \cdot \sqrt t \end{aligned}$$

| $t$ | $s$ | gap $s - t$ | $\rho_{t,s} = \sqrt{t/s}$ |
|---|---|---|---|
| 9 | 10 | 1 | $\sqrt{0.9} = 0.949$ |
| 4 | 9 | 5 | $\sqrt{4/9} = 0.667$ |
| 10 | 60 | 50 | $\sqrt{1/6} = 0.408$ |
| 50 | 100 | 50 | $\sqrt{0.5} = 0.707$ |
| 10 | 100 | 90 | $\sqrt{0.1} = 0.316$ |

Look at the two rows with gap 50: $0.408$ versus $0.707$. Same gap, different correlation. The mean is constant, but the variance grows and the correlation depends on **where** the pair sits.

:::try Random walk from $Y_0 = 0$ with $\sigma^2 = 2$. Find $\gamma_{3,7}$, $\text{Var}(Y_7)$ and $\text{Corr}(Y_3, Y_7)$.
:::ans
**Step 1.** $\gamma_{3,7} = \min(3, 7) \times 2 = 6$ (they share $e_1, e_2, e_3$).

**Step 2.** $\text{Var}(Y_3) = 6$ and $\text{Var}(Y_7) = 7 \times 2 = 14$.

**Step 3.** $\text{Corr} = \frac{6}{\sqrt{6 \times 14}} = \frac{6}{9.17} = 0.655$.
:::
:::

### 3. A wave with a random starting point

$Y_t = \cos(\omega t + U)$, with $U \sim \text{Uniform}(0, 2\pi)$ chosen once per universe. Every path is a perfect cosine wave; only its starting point (phase) is random. The slides use $\omega = 2\pi/12$ (a wave that repeats every 12 steps).

<<SVG:cosine_phase_paths>>

**Mean.** At a fixed $t$, $\omega t$ is a constant; call it $c$. Lesson 0.1 showed $E[\cos(c + U)] = 0$ for any constant $c$ (a cosine averaged over a full turn). So

$$\mu_t = E[\cos(\omega t + U)] = 0 \quad \text{for every } t.$$

**Autocovariance** at gap $h$, between $Y_t$ and $Y_{t+h}$.

*Step 1. Means are 0, so the covariance is the expected product* (shortcut, lesson 0.3):

$$\gamma = \text{Cov}(Y_t, Y_{t+h}) = E(Y_tY_{t+h}) - 0 \cdot 0 = E\big[\cos(\omega t + U)\cos(\omega(t + h) + U)\big].$$

*Step 2. Turn the product into a sum* with the identity $\cos A\cos B = \frac12[\cos(A - B) + \cos(A + B)]$, where $A = \omega t + U$ and $B = \omega t + \omega h + U$:

- $A - B = -\omega h$, and cosine is symmetric ($\cos(-x) = \cos x$), so $\cos(A - B) = \cos(\omega h)$. The $U$ cancelled.
- $A + B = 2\omega t + \omega h + 2U$.

$$Y_tY_{t+h} = \tfrac12\cos(\omega h) + \tfrac12\cos(2\omega t + \omega h + 2U).$$

*Step 3. Take expectations term by term.* The first term has no randomness, so it stays. For the second, write $c = 2\omega t + \omega h$ (a constant) and integrate against the density $\frac{1}{2\pi}$:

$$\begin{aligned} E[\cos(c + 2U)] &= \frac{1}{2\pi}\int_0^{2\pi}\cos(c + 2u)\,du = \frac{1}{2\pi}\left[\frac{\sin(c + 2u)}{2}\right]_0^{2\pi} \\ &= \frac{1}{4\pi}\big[\sin(c + 4\pi) - \sin c\big] = \frac{1}{4\pi}\big[\sin c - \sin c\big] = 0. \end{aligned}$$

*Step 4. Put together:*

:::formula cosine-acov | Random-phase cosine wave: autocovariance
$$\gamma(h) = \tfrac12\cos(\omega h).$$

*Derive it:* means are 0, so $\gamma = E(Y_tY_{t+h})$. Use $\cos A\cos B = \frac12[\cos(A-B) + \cos(A+B)]$. $A - B = -\omega h$ has no $U$; the $A + B$ term contains $2U$ and averages to 0 over a full turn.
:::

**Variance.** Put $h = 0$: $\sigma_t^2 = \gamma(0) = \frac12\cos 0 = \frac12$ for every $t$.

**Autocorrelation.** $\rho(h) = \dfrac{\frac12\cos(\omega h)}{\sqrt{\frac12 \cdot \frac12}} = \dfrac{\frac12\cos(\omega h)}{\frac12} = \cos(\omega h)$.

With $\omega = 2\pi/12$: $\gamma(0) = \frac12\cos 0 = 0.5$; $\gamma(3) = \frac12\cos\frac{\pi}{2} = 0$; $\gamma(6) = \frac12\cos\pi = -0.5$. Nothing depends on $t$, only on the gap $h$. A wave that looks seasonal can still have a constant mean, constant variance and gap-only covariance, as long as its starting point is random.

:::try Random-phase cosine with $\omega = \pi/2$. Find $\gamma(h)$ for $h = 0, 1, 2, 4$ and $\rho(2)$.
:::ans
**Step 1.** $\gamma(0) = \frac12\cos 0 = 0.5$ and $\gamma(1) = \frac12\cos\frac{\pi}{2} = 0$.

**Step 2.** $\gamma(2) = \frac12\cos\pi = -0.5$ and $\gamma(4) = \frac12\cos 2\pi = 0.5$.

**Step 3.** $\rho(2) = \frac{-0.5}{0.5} = -1$: half a cycle apart the wave is exactly opposite. The period is $\frac{2\pi}{\omega} = 4$.
:::
:::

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
- Random walk: constant mean, but $\text{Var}(Y_t) = t\sigma^2$ and $\text{Cov}(Y_t, Y_s) = \min(t,s)\sigma^2$, because they share $\min(t,s)$ shocks.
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
**Given:** $Y_t = e_1 + \cdots + e_t$, $e_t \sim WN(0, 4)$.

**Step 1. Write both values as sums of shocks:**
$$Y_3 = e_1 + e_2 + e_3, \qquad Y_8 = e_1 + e_2 + \cdots + e_8 = Y_3 + (e_4 + \cdots + e_8).$$

**Step 2. Covariance.** Split the second argument:
$$\gamma_{3,8} = \text{Cov}(Y_3, Y_3) + \text{Cov}(Y_3, e_4 + \cdots + e_8) = \text{Var}(Y_3) + 0,$$
because $Y_3$ uses only $e_1, e_2, e_3$, which are uncorrelated with the later shocks.

**Step 3. Variance of $Y_3$:** three shocks, each weight 1: $\text{Var}(Y_3) = 3\sigma^2 = 3 \times 4 = 12$. So $\gamma_{3,8} = 12$.

**Step 4. Variances for the correlation:** $\sigma_3^2 = 3 \times 4 = 12$, $\sigma_8^2 = 8 \times 4 = 32$.

**Step 5. Correlation:**
$$\rho_{3,8} = \frac{12}{\sqrt{12}\,\sqrt{32}} = \frac{12}{\sqrt{384}} = \frac{12}{19.60} = 0.612 \qquad \Big(= \sqrt{3/8}\;\checkmark\Big)$$

**Answer:** $\boxed{\gamma_{3,8} = 12, \; \rho_{3,8} = 0.612}$.
:::
:::

:::q Q2 · $Y_t = e_t + 0.8e_{t-1}$ with $e_t \sim WN(0, \sigma^2)$. Find $\mu_t$, $\sigma_t^2$, $\gamma_{t,t+1}$, $\gamma_{t,t+2}$ and $\rho_{t,t+1}$. Do they depend on $t$?
:::ans
**Step 1. Mean:** $\mu_t = E(e_t) + 0.8E(e_{t-1}) = 0 + 0 = 0$.

**Step 2. Variance** (weights 1 and 0.8, lesson 0.4):
$$\sigma_t^2 = \sigma^2(1^2 + 0.8^2) = 1.64\sigma^2.$$

**Step 3. Lag 1.** $Y_{t+1} = e_{t+1} + 0.8e_t$. Multiply out:
$$\begin{aligned} \gamma_{t,t+1} &= \text{Cov}(e_t, e_{t+1}) + 0.8\,\text{Cov}(e_t, e_t) + 0.8\,\text{Cov}(e_{t-1}, e_{t+1}) + 0.64\,\text{Cov}(e_{t-1}, e_t) \\ &= 0 + 0.8\sigma^2 + 0 + 0 = 0.8\sigma^2. \end{aligned}$$
Only the pair $e_t$ with $e_t$ is at the same time.

**Step 4. Lag 2.** $Y_{t+2} = e_{t+2} + 0.8e_{t+1}$ shares no shock with $Y_t$ (which has $e_t, e_{t-1}$), so $\gamma_{t,t+2} = 0$.

**Step 5. Correlation:** $\rho_{t,t+1} = \dfrac{0.8\sigma^2}{\sqrt{1.64\sigma^2}\sqrt{1.64\sigma^2}} = \dfrac{0.8}{1.64} = 0.488$.

**Answer:** $\boxed{\mu_t = 0,\; \sigma_t^2 = 1.64\sigma^2,\; \gamma_{t,t+1} = 0.8\sigma^2,\; \gamma_{t,t+2} = 0,\; \rho = 0.488}$. None of them contain $t$.
:::
:::

:::q Q3 · $Y_t = t\,e_t$. Find $\mu_t$, $\sigma_t^2$ and $\gamma_{t,s}$ for $t \neq s$.
:::ans
**Step 1. Mean.** At a fixed time $t$ is a constant multiplier:
$$\mu_t = E(t\,e_t) = t\,E(e_t) = t \times 0 = 0.$$

**Step 2. Variance.** A constant multiplier comes out **squared** (lesson 0.2):
$$\sigma_t^2 = \text{Var}(t\,e_t) = t^2\,\text{Var}(e_t) = t^2\sigma^2.$$

**Step 3. Covariance** ($t \neq s$). Constants come out of a covariance:
$$\gamma_{t,s} = \text{Cov}(t\,e_t, s\,e_s) = ts\,\text{Cov}(e_t, e_s) = ts \times 0 = 0.$$

**Answer:** $\boxed{\mu_t = 0,\; \sigma_t^2 = t^2\sigma^2,\; \gamma_{t,s} = 0}$. The spread grows: $\sigma^2, 4\sigma^2, 9\sigma^2, \dots$ even though the mean is constant.
:::
:::

:::q Q4 · Slide exercise: $Y_t = 5 + 2t + e_t$. Find $\mu_t$, $\sigma_t^2$ and $\gamma_{t,s}$. Which one depends on $t$?
:::ans
**Step 1. Mean.** $5 + 2t$ is a constant at fixed $t$:
$$\mu_t = 5 + 2t + E(e_t) = 5 + 2t.$$

**Step 2. Variance.** Adding a constant does not change the variance:
$$\sigma_t^2 = \text{Var}(e_t) = \sigma^2.$$

**Step 3. Covariance** ($t \neq s$). Constants drop out:
$$\gamma_{t,s} = \text{Cov}(e_t, e_s) = 0 \quad \text{(white noise, different times)}.$$

**Answer:** $\boxed{\mu_t = 5 + 2t,\; \sigma_t^2 = \sigma^2,\; \gamma_{t,s} = 0 \;(t \ne s)}$. Only the mean depends on $t$.
:::
:::
