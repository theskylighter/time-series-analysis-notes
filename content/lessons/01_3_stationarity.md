**A series is stationary when its behaviour does not depend on when you look at it: cut out any stretch, hide the time axis, and you cannot tell which era it came from.** In practice "stationary" means *weakly* stationary: constant mean, constant finite variance, and covariances that depend only on the gap between two times.

*You need:* [the four functions](/01_2_four_functions) and the rules for sums of shocks from [lesson 0.4](/00_4_white_noise).

## The Problem: One Observation per Time Point

In [the four functions](/01_2_four_functions) every time point had its own mean $\mu_t$, its own variance $\sigma_t^2$, and every pair of times its own covariance $\gamma_{t,s}$. But you observe **one** path, so you have exactly one number at each $t$.

- With $n = 100$ observations and a separate mean and variance at every $t$, there are 200 unknowns and one data point to learn each from. Estimation is hopeless.
- You cannot average $Y_3$ with $Y_{50}$ to estimate "the mean", unless you know they have the same mean.

You need an assumption that lets you **pool** values from different times. That assumption is stationarity.

## The Idea: Statistical Equilibrium

If the laws that generate the series do not change with time, then all the $Y_t$ have the same mean, so the sample mean $\bar y$ estimates it; all pairs one step apart have the same covariance, so you can average over all such pairs to estimate it; and so on. One mean, one variance, one covariance per lag. That is what makes the rest of the course possible.

:::analogy
A river viewed from a bridge. On a normal day the water level, the size of the ripples and how long a ripple lasts look the same at 9 am and at 4 pm: that is equilibrium, and a 10-minute video from either time would look alike. During a flood the level climbs all afternoon; a clip from 4 pm is obviously different from one at 9 am. The flood is non-stationary.
:::

## Two Definitions

**Strict (strong) stationarity.** For any set of times $t_1, \dots, t_n$ and any shift $k$, the joint distribution is unchanged by the shift:

:::formula strict-stat | Strict stationarity
$$F_{Y_{t_1}, \dots, Y_{t_n}}(y_1, \dots, y_n) = F_{Y_{t_1+k}, \dots, Y_{t_n+k}}(y_1, \dots, y_n).$$

*Derive it:* shift every time point by the same $k$ and the joint distribution must not change. Weak stationarity only asks for a constant mean and variance and a covariance that depends on the lag alone.
:::

With $n = 1$ this says every $Y_t$ has the same distribution (first-order stationary); with $n = 2$, every pair at the same gap has the same joint distribution (second-order); and so on. It is a statement about **whole distributions**, so it is almost impossible to check from one path.

**Weak (covariance, second-order, wide-sense) stationarity.** Only the first two moments must be stable:

1. $E(Y_t) = \mu$ for all $t$ (constant mean).
2. $\text{Var}(Y_t) = \sigma^2 < \infty$ for all $t$ (constant, **finite** variance).
3. $\text{Cov}(Y_t, Y_{t+k}) = \gamma_k$ for all $t$ (depends only on the gap $k$).

:::formula weak-stat | Weak stationarity
$$E(Y_t) = \mu, \qquad \text{Var}(Y_t) = \sigma^2 < \infty, \qquad \text{Cov}(Y_t, Y_{t+k}) = \gamma_k, \qquad \rho_k = \frac{\gamma_k}{\gamma_0}$$

*Meaning:* constant mean, constant finite variance, and a covariance that depends only on the gap $k$, never on $t$. Then the ACF is $\gamma_k/\gamma_0$.
:::

From now on in this course, "stationary" means weakly stationary.

:::try $Y_t \sim N(0, 1)$ independently at even $t$, and $Y_t = \pm1$ with probability $\frac12$ each at odd $t$, all independent. Weakly stationary? Strictly stationary?
:::ans
**Step 1. Weak:** every $Y_t$ has $E(Y_t) = 0$ and $\text{Var}(Y_t) = 1$ (for the coin flip, $E(Y^2) = 1$), and different times are independent, so $\gamma(h) = 0$ for $h \neq 0$. **Weakly stationary.**

**Step 2. Strict ($n = 1$):** the distribution of $Y_1$ (two points) differs from that of $Y_2$ (a normal curve).

**Step 3.** Shifting time by $k = 1$ changes the distribution: **not strictly stationary**.
:::
:::

## Discover It with Small Numbers: The Checklist

The slides give a checklist. One failure is enough to reject; all three must pass to accept.

1. Compute $E(Y_t)$. Does it depend on $t$?
2. Compute $\text{Var}(Y_t)$. Is it finite and free of $t$?
3. Compute $\text{Cov}(Y_t, Y_{t+k})$. Does it depend only on $k$?

Run it on the slide exercise $Y_t = 3 + e_t - 0.5e_{t-1}$, with $e_t \sim WN(0, \sigma^2)$.

**Check 1. Mean.**

$$\begin{aligned} E(Y_t) &= E(3) + E(e_t) - 0.5\,E(e_{t-1}) && \text{expectation of a sum} \\ &= 3 + 0 - 0.5 \times 0 = 3 && E(e) = 0 \end{aligned}$$

No $t$ in the answer: constant. ✓

**Check 2. Variance.** The constant 3 drops out; the weights on the shocks are $1$ and $-0.5$:

$$\begin{aligned} \text{Var}(Y_t) &= \text{Var}(e_t) + (-0.5)^2\,\text{Var}(e_{t-1}) + 2(1)(-0.5)\,\text{Cov}(e_t, e_{t-1}) \\ &= \sigma^2 + 0.25\sigma^2 + 0 = 1.25\sigma^2 && \text{different times: Cov} = 0 \end{aligned}$$

Finite and free of $t$. ✓

**Check 3. Covariance.** Write the shifted values and line up the shocks:

$$Y_t = 3 + e_t - 0.5e_{t-1}, \quad Y_{t+1} = 3 + e_{t+1} - 0.5e_t, \quad Y_{t+2} = 3 + e_{t+2} - 0.5e_{t+1}.$$

- Lag 1: the only shared shock is $e_t$, with weight $1$ in $Y_t$ and $-0.5$ in $Y_{t+1}$. So $\gamma_1 = (1)(-0.5)\sigma^2 = -0.5\sigma^2$.
- Lag $k \ge 2$: $Y_{t+k}$ only contains shocks dated $t+1$ or later, $Y_t$ only $t$ or earlier. Nothing shared, so $\gamma_k = 0$.

Only $k$ appears, never $t$. ✓

All three pass: **weakly stationary**, with $\rho_1 = \dfrac{-0.5\sigma^2}{1.25\sigma^2} = -0.4$. Notice the constant 3 changed the mean and nothing else.

Now the same checklist on more processes. First look at them; each panel is built from the same shocks:

<<SVG:process_gallery>>

| Process | Mean | Variance | Covariance | Verdict |
|---|---|---|---|---|
| $e_t$ (white noise) | 0 | $\sigma^2$ | $\gamma_k = 0$, $k \ne 0$ | stationary |
| $3 + e_t - 0.5e_{t-1}$ | 3 | $1.25\sigma^2$ | $\gamma_1 = -0.5\sigma^2$ | stationary |
| $a + bt + e_t$ | $a + bt$ | $\sigma^2$ | 0 | **fails 1** |
| $e_1 + \cdots + e_t$ (random walk) | 0 | $t\sigma^2$ | $\min(t,s)\sigma^2$ | **fails 2** |
| $t\,e_t$ | 0 | $t^2\sigma^2$ | 0 | **fails 2** |
| $(-1)^t e_t$ | 0 | $\sigma^2$ | 0 for $k \ne 0$ | stationary |
| $\cos(\omega t + U)$ | 0 | $\tfrac12$ | $\tfrac12\cos(\omega k)$ | stationary |

Rows 3, 4, 5 and 7 were derived in [lesson 1.2](/01_2_four_functions). Here is row 6, because it surprises people.

**Worked: $Y_t = (-1)^t e_t$.** At a fixed time, $(-1)^t$ is just the number $+1$ or $-1$.

1. Mean: $E(Y_t) = (-1)^t E(e_t) = (-1)^t \times 0 = 0$. ✓
2. Variance: $\text{Var}(Y_t) = [(-1)^t]^2\,\text{Var}(e_t) = 1 \times \sigma^2 = \sigma^2$, because $(\pm1)^2 = 1$. ✓
3. Covariance, $k \ge 1$: $\text{Cov}(Y_t, Y_{t+k}) = (-1)^t(-1)^{t+k}\,\text{Cov}(e_t, e_{t+k}) = (\pm 1) \times 0 = 0$. ✓

Two surprises worth remembering. The random walk passes the mean test and still fails. And $(-1)^t e_t$, which has $t$ in its formula, is stationary: flipping the sign of white noise leaves its mean (0), variance ($\sigma^2$) and covariances (0) unchanged.

## How Strict and Weak Relate

**Strict + finite variance ⇒ weak.** If every distribution is shift-invariant, so are its mean, variance and covariances, provided they exist.

**Strict ⇏ weak: the Cauchy example.** The **Cauchy** distribution looks like a bell curve but with tails so heavy that the integral for its mean does not converge: it has **no mean and no variance**. Take $Y_t$ i.i.d. Cauchy. Identical, independent draws are strictly stationary (the joint law is a product of identical pieces, unchanged by any shift). But a Cauchy variable has **no finite variance** (not even a mean), so condition 2 fails. On the slides, the running sample variance of Cauchy draws never settles while that of normal draws settles near 1.

**Weak ⇏ strict: the odd/even example.** Let the $Y_t$ be independent with

- $t$ odd: $Y_t \sim N(0, 1)$;
- $t$ even: $Y_t \sim \text{Exp}(1) - 1$.

*Step 1. Means.* $N(0, 1)$ has mean 0. $\text{Exp}(1)$ has mean 1, so $\text{Exp}(1) - 1$ has mean $1 - 1 = 0$. Constant. ✓

*Step 2. Variances.* $N(0, 1)$ has variance 1. $\text{Exp}(1)$ has variance 1, and subtracting 1 does not change it. Constant and finite. ✓

*Step 3. Covariances.* The $Y_t$ are independent, so $\text{Cov}(Y_t, Y_s) = 0$ for $t \ne s$. Depends on nothing. ✓

So the series is **weakly stationary**. But the **shape** changes with $t$:

<<SVG:odd_even_densities>>

The normal is symmetric (skewness 0); the shifted exponential is skewed (skewness 2). Even a simple probability differs:

- odd $t$: $P(Y_t > 1) = P(Z > 1) = 0.159$ (normal table);
- even $t$: $P(Y_t > 1) = P(\text{Exp}(1) > 2) = e^{-2} = 0.135$.

The distribution of $Y_1$ is not the distribution of $Y_2$, so a shift by one step changes it: **not strictly stationary**. (The midsem recap uses $\pm1$ coin flips at odd times instead; the logic is identical.)

**The Gaussian case: weak ⇔ strict.** If every joint distribution is multivariate normal, then it is completely fixed by its mean vector and covariance matrix. Under weak stationarity these are $\mu\mathbf{1}$ and $[\gamma_{|t_i - t_j|}]$, which do not change when all times shift by $k$. So the whole distribution does not change. Example (you will meet this model in [lesson 3.6](/03_6_ar1_random_walk)): an AR(1) with $\phi = 0.6$ and normal shocks has $\mu = 0$, $\gamma_0 = \sigma^2/(1 - 0.36) = 1.5625\sigma^2$, $\rho_k = 0.6^k$; weak stationarity already gives strict.

| | Strict | Weak |
|---|---|---|
| Needs finite variance? | no | yes |
| Strict ⇒ weak? | only if the variance is finite | |
| Weak ⇒ strict? | | no, except for Gaussian series |
| Checkable from one path? | no | yes, via $\bar y$, $s^2$, $r_k$ |

:::note
Weak stationarity sees only first and second moments. $Y_t = e_t e_{t-1}$ (with $e_t$ i.i.d.) has mean 0, variance $\sigma^4$ and zero covariances, so it is weakly stationary and even uncorrelated. Yet $Y_t$ and $Y_{t+1}$ share $e_t$, so they are **not independent**: uncorrelated is weaker than independent.
:::

## Where Non-Stationarity Comes From

Almost every real series is non-stationary in some way. The slides name three sources, one for each condition:

| Source | Which condition fails | Example | Usual remedy |
|---|---|---|---|
| **Trend** | mean moves | population, prices | detrend or difference |
| **Seasonality / cycles** | mean repeats a pattern | monthly temperature | seasonal differencing or seasonal indices |
| **Changing variance** (heteroscedasticity) | variance moves | S&P 500 returns: daily sd 0.62% in 2006, 2.58% in 2008 | log transform, volatility models |

A random walk is a fourth kind, hidden inside "trend": its mean is constant but its variance grows. Its remedy is differencing: $Y_t - Y_{t-1} = e_t$ is white noise. Chapter 6 develops each remedy ([Differencing](/06_1_differencing_trends), [Seasonal Differencing](/06_4_cycles_seasonality)).

## The Proof Is What You Just Did

For a "check stationarity" question, write the checklist as a proof, giving the reason for each step:

1. State the assumption: $e_t \sim WN(0, \sigma^2)$, so $E(e_t) = 0$, $\text{Var}(e_t) = \sigma^2$, $\text{Cov}(e_t, e_s) = 0$ for $t \ne s$.
2. Mean: take $E$ term by term; constants stay, shocks vanish.
3. Variance: the shocks are uncorrelated, so the variance of a sum of shocks is the sum of squared coefficients times $\sigma^2$.
4. Covariance: only shocks shared by $Y_t$ and $Y_{t+k}$ contribute. Show the result involves $k$ but not $t$.
5. Conclude in one sentence: "Mean, variance and autocovariance are free of $t$, so the process is weakly stationary", or name the condition that fails.

:::key
- Weak stationarity: constant mean, constant finite variance, covariance depending only on the lag.
- Strict stationarity: all joint distributions are unchanged by a time shift.
- Strict + finite variance ⇒ weak. Weak ⇏ strict (odd/even example). Strict ⇏ weak (i.i.d. Cauchy).
- For Gaussian series, weak ⇔ strict.
- A constant mean is not enough: the random walk fails on variance.
- Non-stationarity comes from trend, seasonality/cycles and changing variance.
:::

:::mistakes
- Checking only the mean. All three conditions must hold.
- Forgetting "finite" in the variance condition. That word is exactly why Cauchy is strictly but not weakly stationary.
- Saying "weak implies strict". Only for Gaussian processes.
- Saying "strict always implies weak". Only when the variance is finite.
- Thinking a process with $t$ in it is automatically non-stationary. $(-1)^t e_t$ contains $t$ and is stationary; check the moments, not the look of the formula.
:::

:::exam
- "Define strict and weak stationarity. How are they related?" Give both definitions, both counterexamples (Cauchy; odd/even), and the Gaussian result.
- "Check whether $Y_t = 3 + e_t - 0.5e_{t-1}$ is weakly stationary; find $\gamma_0$, $\gamma_1$, $\rho_1$." (slide exercise)
- "Is $Y_t = t\,e_t$ stationary? Is $Y_t = e_t + 0.1t$? How would you transform it?"
- "What are the main sources of non-stationarity?"
:::

:::def
A process $\{Y_t\}$ is **strictly stationary** if for all $n$, all times $t_1, \dots, t_n$ and all shifts $k$, the joint distribution of $(Y_{t_1}, \dots, Y_{t_n})$ equals that of $(Y_{t_1+k}, \dots, Y_{t_n+k})$. It is **weakly (covariance) stationary** if $E(Y_t) = \mu$, $\text{Var}(Y_t) = \sigma^2 < \infty$ and $\text{Cov}(Y_t, Y_{t+k}) = \gamma_k$ for all $t$, that is, the first two moments do not depend on the time origin.
:::

## Quick Check

:::q Q1 · Is $Y_t = e_t + 0.1t$ stationary? If not, transform it.
:::ans
**Step 1. Check the mean.** $0.1t$ is a constant at fixed $t$:
$$E(Y_t) = E(e_t) + 0.1t = 0.1t.$$
It depends on $t$, so condition 1 fails: **not stationary** (a linear trend).

**Step 2. Fix 1, detrend.** Subtract the known line: $Y_t - 0.1t = e_t$, which is white noise, so stationary.

**Step 3. Fix 2, difference.** Let $D_t = Y_t - Y_{t-1}$:
$$D_t = (e_t + 0.1t) - (e_{t-1} + 0.1(t-1)) = 0.1 + e_t - e_{t-1}.$$
Run the checklist on $D_t$:

- Mean: $0.1 + 0 - 0 = 0.1$, constant. ✓
- Variance: weights $1, -1$: $\sigma^2(1 + 1) = 2\sigma^2$, constant. ✓
- Lag 1: $D_{t+1} = 0.1 + e_{t+1} - e_t$. Shared shock $e_t$: weight $1$ in $D_t$, $-1$ in $D_{t+1}$, so $\gamma_1 = -\sigma^2$. Lag $k \ge 2$: no shared shock, $\gamma_k = 0$. ✓

**Answer:** not stationary; either $Y_t - 0.1t$ or the difference $Y_t - Y_{t-1}$ (mean 0.1, variance $2\sigma^2$, $\gamma_1 = -\sigma^2$) is stationary.
:::
:::

:::q Q2 · $Y_t = A\cos(\omega t) + B\sin(\omega t)$, with $A, B$ uncorrelated, mean 0, variance 1. Is it stationary?
:::ans
At a fixed $t$, $\cos(\omega t)$ and $\sin(\omega t)$ are just numbers. The randomness is in $A$ and $B$.

**Step 1. Mean:**
$$E(Y_t) = \cos(\omega t)E(A) + \sin(\omega t)E(B) = 0 + 0 = 0. \;✓$$

**Step 2. Variance.** Weights $\cos(\omega t)$ and $\sin(\omega t)$, and $\text{Cov}(A, B) = 0$:
$$\text{Var}(Y_t) = \cos^2(\omega t)\,\text{Var}(A) + \sin^2(\omega t)\,\text{Var}(B) = \cos^2(\omega t) + \sin^2(\omega t) = 1. \;✓$$

**Step 3. Covariance.** Multiply out $\text{Cov}\big(A\cos(\omega t) + B\sin(\omega t),\; A\cos(\omega(t+k)) + B\sin(\omega(t+k))\big)$. The $A$-with-$B$ pairs vanish because $\text{Cov}(A, B) = 0$; $\text{Cov}(A, A) = \text{Cov}(B, B) = 1$:
$$\gamma = \cos(\omega t)\cos(\omega(t+k)) + \sin(\omega t)\sin(\omega(t+k)).$$

**Step 4. Simplify** with $\cos X\cos Y + \sin X\sin Y = \cos(X - Y)$, where $X - Y = -\omega k$:
$$\gamma = \cos(-\omega k) = \cos(\omega k).$$
Only $k$ appears. ✓

**Answer:** **yes**, weakly stationary with $\mu = 0$, $\gamma_0 = 1$ and $\gamma_k = \cos(\omega k)$.
:::
:::

:::q Q3 · $Y_t$ is a Gaussian, weakly stationary series. What more can you conclude?
:::ans
**Step 1.** Gaussian means every joint distribution of $(Y_{t_1}, \dots, Y_{t_n})$ is multivariate normal.

**Step 2.** A multivariate normal distribution is completely fixed by its mean vector and covariance matrix.

**Step 3.** Under weak stationarity the means are all $\mu$ and the covariances are $\gamma_{|t_i - t_j|}$, which depend only on the gaps. Shifting every time by $k$ keeps the gaps, so it keeps the means and covariances.

**Step 4.** Same means and covariances means the same normal distribution.

**Answer:** it is **strictly** stationary too.
:::
:::
