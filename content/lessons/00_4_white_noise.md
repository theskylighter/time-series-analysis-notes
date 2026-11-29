**White noise $e_t$ is a sequence of shocks with mean 0, constant variance $\sigma^2$, and no correlation between different times.** Almost every series in this course is built by adding up white-noise shocks with weights. Three rules then give you its mean, its variance and its covariances: the mean ignores the shocks, the variance is $\sigma^2$ times the sum of squared weights, and the covariance comes only from the shocks two values share.

*You need:* [0.1 Expectation](/00_1_expectation), [0.2 Variance](/00_2_variance), [0.3 Covariance](/00_3_covariance).

## The Problem: What Exactly Are the Shocks?

Every model in this course is written in terms of $e_t$: $Y_t = e_t + 0.8e_{t-1}$, $Y_t = 0.7Y_{t-1} + e_t$, and so on. Before you can compute anything about $Y_t$, you need to know exactly what is assumed about $e_t$, and what that lets you cancel.

## The Idea: Pure, Unpredictable Surprises

Think of $e_t$ as the **news** that arrives at time $t$: the part of today that nobody could have predicted yesterday. News has three properties:

1. It is not biased up or down: on average it is 0.
2. Its typical size does not change over time.
3. Today's news tells you nothing about tomorrow's.

:::formula wn-def | White noise
$$E(e_t) = 0, \qquad \text{Var}(e_t) = \sigma^2, \qquad \text{Cov}(e_t, e_s) = 0 \;\; (t \neq s)$$

*Meaning:* mean zero, the same variance at every time, and uncorrelated at different times. Written $e_t \sim WN(0, \sigma^2)$. If the $e_t$ are also independent and normal, it is **Gaussian white noise**.
:::

Two consequences you will use constantly:

- $E(e_t^2) = \text{Var}(e_t) + [E(e_t)]^2 = \sigma^2 + 0 = \sigma^2$ (shortcut formula, lesson 0.2).
- $E(e_t e_s) = \text{Cov}(e_t, e_s) + E(e_t)E(e_s) = 0$ for $t \neq s$.

:::note Same thing, other letters
Books and exam papers name these differently. The series may be $Y_t$, $X_t$ or $x_t$; the white noise may be $e_t$, $Z_t$, $a_t$, $\varepsilon_t$ or $w_t$ (with variance $\sigma_w^2$). Shumway and Stoffer's textbook, whose notation this course's papers use, writes $x_t$ and $w_t$. Read them all as the same objects.
:::

**A familiar example.** Roll a die every day and let $e_t = (\text{roll}_t) - 3.5$. Then $E(e_t) = 3.5 - 3.5 = 0$, $\text{Var}(e_t) = \frac{35}{12}$ (lesson 0.2), and different days' rolls are independent, so uncorrelated. That is white noise with $\sigma^2 = \frac{35}{12}$.

## What White Noise Looks Like

<<SVG:white_noise_path>>

No trend, no cycles, no memory. About 95% of the values (for Gaussian white noise) stay within $\pm 2\sigma$. Plot each value against the previous one and you get a round cloud with no tilt:

<<SVG:lag_scatter_pair>>

The right-hand cloud is a series **built from** white noise, $Y_t = e_t + 0.8e_{t-1}$. It tilts upwards: neighbouring values are correlated. Where does that correlation come from, if the shocks themselves are uncorrelated? The rest of this lesson answers that.

## Building a Series from Shocks

<<SVG:shocks_to_ma1>>

$Y_t = e_t + 0.8e_{t-1}$ means: today's value is today's shock plus 80% of yesterday's shock. Each shock is used **twice**: once on its own day, once (scaled by 0.8) the next day. So $Y_t$ and $Y_{t+1}$ both contain $e_t$. That shared ingredient is why they move together.

Every model in this course has this form: a **constant plus a weighted sum of shocks**,

$$Y_t = c + a_0 e_t + a_1 e_{t-1} + a_2 e_{t-2} + \cdots$$

Three rules handle all of them.

## Rule A: The Mean Ignores the Shocks

$$E(Y_t) = c + a_0 E(e_t) + a_1 E(e_{t-1}) + \cdots = c + 0 + 0 + \cdots = c.$$

(Split the sum and pull out constants, lesson 0.1; every $E(e) = 0$.)

## Rule B: Variance Is σ² Times the Sum of Squared Weights

Take three shocks first: $Y_t = e_t + 0.5e_{t-1} + 0.2e_{t-2}$. Since $\text{Var}(Y) = \text{Cov}(Y, Y)$, multiply out $Y_t$ with itself, every term with every term:

| | $e_t$ | $0.5e_{t-1}$ | $0.2e_{t-2}$ |
|---|---|---|---|
| $e_t$ | $1 \cdot 1 \cdot \sigma^2 = \sigma^2$ | 0 | 0 |
| $0.5e_{t-1}$ | 0 | $0.5 \cdot 0.5 \cdot \sigma^2 = 0.25\sigma^2$ | 0 |
| $0.2e_{t-2}$ | 0 | 0 | $0.2 \cdot 0.2 \cdot \sigma^2 = 0.04\sigma^2$ |

Each off-diagonal cell pairs shocks at **different** times, so it is 0. Only the diagonal survives:

$$\text{Var}(Y_t) = (1 + 0.25 + 0.04)\sigma^2 = 1.29\sigma^2.$$

The same happens for any number of shocks:

:::formula shock-var | Variance of a weighted sum of shocks
$$\text{Var}\Big(c + \sum_i a_i e_{t-i}\Big) = \sigma^2\sum_i a_i^2$$

*Derive it:* write the variance as $\text{Cov}(Y, Y)$ and multiply out. Pairs of different shocks have covariance 0; each shock with itself gives $a_i^2\sigma^2$. The constant $c$ drops out.
:::

:::try $Y_t = 4 + e_t - 0.5e_{t-1} + 0.25e_{t-2}$ with $\sigma^2 = 4$. Find $\text{Var}(Y_t)$.
:::ans
**Step 1.** The constant 4 adds no variance.

**Step 2. Squared weights:** $1 + 0.25 + 0.0625 = 1.3125$.

**Step 3.** $\text{Var}(Y_t) = 4 \times 1.3125 = 5.25$.
:::
:::

## Rule C: Covariance Comes Only from Shared Shocks

Same series, $Y_t = e_t + 0.5e_{t-1} + 0.2e_{t-2}$. Find $\text{Cov}(Y_t, Y_{t+1})$.

*Step 1. Write $Y_{t+1}$ by replacing every $t$ with $t + 1$:*

$$Y_{t+1} = e_{t+1} + 0.5e_t + 0.2e_{t-1}.$$

*Step 2. Line up the shocks by date:*

| shock | $e_{t+1}$ | $e_t$ | $e_{t-1}$ | $e_{t-2}$ |
|---|---|---|---|---|
| weight in $Y_t$ | — | 1 | 0.5 | 0.2 |
| weight in $Y_{t+1}$ | 1 | 0.5 | 0.2 | — |
| product (shared only) | — | $1 \times 0.5 = 0.5$ | $0.5 \times 0.2 = 0.1$ | — |

*Step 3. Why only shared shocks count.* Multiplying out gives $3 \times 3 = 9$ pairs. A pair of different dates has covariance 0. A pair with the same date $e_s$, weight $a$ in one and $b$ in the other, gives $ab\,\text{Var}(e_s) = ab\,\sigma^2$.

*Step 4. Add the shared products:*

$$\text{Cov}(Y_t, Y_{t+1}) = (0.5 + 0.1)\sigma^2 = 0.6\sigma^2.$$

**Lag 2.** $Y_{t+2} = e_{t+2} + 0.5e_{t+1} + 0.2e_t$. The only shared shock is $e_t$: weight 1 in $Y_t$ and 0.2 in $Y_{t+2}$, so $\text{Cov}(Y_t, Y_{t+2}) = 0.2\sigma^2$.

**Lag 3.** $Y_{t+3} = e_{t+3} + 0.5e_{t+2} + 0.2e_{t+1}$. Nothing in common with $Y_t$: covariance 0. The same for every lag beyond 3.

:::formula shock-cov | Covariance of two shock sums
$$\text{Cov}(Y_t, Y_s) = \sigma^2 \times \sum_{\text{shared shocks}} (\text{weight in } Y_t)(\text{weight in } Y_s)$$

*Derive it:* multiply out the two sums. Pairs of different dates have covariance 0 (white noise); a same-date pair with weights $a$ and $b$ gives $ab\,\sigma^2$.
:::

**Correlations:** divide by the variance $1.29\sigma^2$: $\rho_1 = \frac{0.6}{1.29} = 0.465$, $\rho_2 = \frac{0.2}{1.29} = 0.155$, $\rho_3 = 0$.

:::try Same $Y_t$. Find $\text{Cov}(Y_t, Y_{t+1})$, $\text{Cov}(Y_t, Y_{t+2})$ and $\text{Cov}(Y_t, Y_{t+3})$.
:::ans
**Step 1. Lag 1:** $Y_{t+1} = 4 + e_{t+1} - 0.5e_t + 0.25e_{t-1}$. Shared: $e_t$ (weights $1$, $-0.5$) and $e_{t-1}$ ($-0.5$, $0.25$): $4(-0.5 - 0.125) = -2.5$.

**Step 2. Lag 2:** $Y_{t+2} = 4 + e_{t+2} - 0.5e_{t+1} + 0.25e_t$. Shared: $e_t$ ($1$, $0.25$): $4(0.25) = 1$.

**Step 3. Lag 3:** $Y_{t+3}$ contains $e_{t+1}$ to $e_{t+3}$ only, nothing shared: $0$.
:::
:::

## The Whole Method in One Worked Example

This is the form an exam answer should take.

**Question.** $e_t \sim WN(0, 2)$ and $Y_t = 4 + e_t - 0.6e_{t-1}$. Find $E(Y_t)$, $\text{Var}(Y_t)$, $\text{Cov}(Y_t, Y_{t+k})$ for all $k \ge 1$, and the autocorrelations.

**Given.** $E(e_t) = 0$, $\text{Var}(e_t) = \sigma^2 = 2$, $\text{Cov}(e_t, e_s) = 0$ for $t \ne s$.

**Step 1. Mean** (Rule A):
$$E(Y_t) = 4 + E(e_t) - 0.6E(e_{t-1}) = 4 + 0 - 0 = 4.$$

**Step 2. Variance** (Rule B), weights $1$ and $-0.6$:
$$\text{Var}(Y_t) = \sigma^2\big(1^2 + (-0.6)^2\big) = 2(1 + 0.36) = 2.72.$$

**Step 3. Lag 1** (Rule C). $Y_{t+1} = 4 + e_{t+1} - 0.6e_t$. Shared shock: $e_t$, weight $1$ in $Y_t$ and $-0.6$ in $Y_{t+1}$:
$$\text{Cov}(Y_t, Y_{t+1}) = \sigma^2 (1)(-0.6) = 2(-0.6) = -1.2.$$

**Step 4. Lag $k \ge 2$.** $Y_{t+k}$ contains $e_{t+k}$ and $e_{t+k-1}$, both later than $t$. $Y_t$ contains $e_t$ and $e_{t-1}$. No shared shock, so $\text{Cov}(Y_t, Y_{t+k}) = 0$.

**Step 5. Autocorrelations:**
$$\rho_1 = \frac{-1.2}{2.72} = -0.441, \qquad \rho_k = 0 \;\; (k \ge 2).$$

**Conclusion.** The mean (4), variance (2.72) and covariances depend only on the gap $k$, never on $t$.

:::key
- White noise: $E(e_t) = 0$, $\text{Var}(e_t) = \sigma^2$, $\text{Cov}(e_t, e_s) = 0$ for $t \neq s$. So $E(e_t^2) = \sigma^2$ and $E(e_te_s) = 0$.
- For $Y_t = c + \sum a_i e_{t-i}$: mean $c$; variance $\sigma^2\sum a_i^2$.
- Covariance $= \sigma^2 \times$ (sum of weight products over **shared** shocks). No shared shocks, no covariance.
- Shared shocks are the reason a series built from uncorrelated news is itself correlated.
:::

:::mistakes
- Squaring the weights in a **covariance**. In $\text{Cov}$ you multiply the weight in $Y_t$ by the weight in $Y_s$; you square only when it is the same variable (variance).
- Forgetting that the constant $c$ drops out of variance and covariance.
- Writing $Y_{t+1}$ incorrectly: every subscript shifts, so $e_{t-1}$ becomes $e_t$.
- Thinking "uncorrelated shocks" means the series is uncorrelated.
:::

:::exam
Write the white-noise assumptions at the top of every answer. Then for each zero, give the reason: "$\text{Cov}(e_t, e_{t+1}) = 0$ since white noise is uncorrelated at different times".
:::

## Quick Check

:::q Q1 · $e_t \sim WN(0, 1)$. Find $\text{Var}(Y_t)$ for $Y_t = 3 + 2e_t - e_{t-1} + 0.5e_{t-2}$.
:::ans
**Step 1. Drop the constant 3.** It does not affect variance.

**Step 2. Rule B, weights $2, -1, 0.5$:**
$$\text{Var}(Y_t) = \sigma^2\big(2^2 + (-1)^2 + 0.5^2\big) = 1 \times (4 + 1 + 0.25) = 5.25$$

**Why the cross terms vanish:** each cross term pairs shocks at different times, and white noise is uncorrelated at different times.

**Answer:** $\boxed{5.25}$.
:::
:::

:::q Q2 · Same series. Find $\text{Cov}(Y_t, Y_{t+1})$ and $\text{Cov}(Y_t, Y_{t+2})$.
:::ans
**Step 1. Write the shifted values:**
$$Y_{t+1} = 3 + 2e_{t+1} - e_t + 0.5e_{t-1}, \qquad Y_{t+2} = 3 + 2e_{t+2} - e_{t+1} + 0.5e_t.$$

**Step 2. Line up the shocks:**

| shock | $e_{t+2}$ | $e_{t+1}$ | $e_t$ | $e_{t-1}$ | $e_{t-2}$ |
|---|---|---|---|---|---|
| $Y_t$ | — | — | 2 | $-1$ | 0.5 |
| $Y_{t+1}$ | — | 2 | $-1$ | 0.5 | — |
| $Y_{t+2}$ | 2 | $-1$ | 0.5 | — | — |

**Step 3. Lag 1, shared shocks $e_t$ and $e_{t-1}$:**
$$\text{Cov}(Y_t, Y_{t+1}) = \sigma^2\big[(2)(-1) + (-1)(0.5)\big] = -2 - 0.5 = -2.5$$

**Step 4. Lag 2, shared shock $e_t$ only:**
$$\text{Cov}(Y_t, Y_{t+2}) = \sigma^2\big[(2)(0.5)\big] = 1$$

**Answer:** $\boxed{\gamma_1 = -2.5, \; \gamma_2 = 1}$, and $\gamma_k = 0$ for $k \ge 3$.
:::
:::

:::q Q3 · Is $e_t e_{t-1}$ white noise, when $e_t$ is i.i.d. with mean 0 and variance $\sigma^2$?
:::ans
Let $X_t = e_te_{t-1}$. Check the three conditions.

**Mean.** $e_t$ and $e_{t-1}$ are independent, so $E(X_t) = E(e_t)E(e_{t-1}) = 0 \times 0 = 0$. ✓

**Variance.** $E(X_t^2) = E(e_t^2e_{t-1}^2) = E(e_t^2)E(e_{t-1}^2) = \sigma^2 \cdot \sigma^2 = \sigma^4$ (independence again). So $\text{Var}(X_t) = \sigma^4 - 0^2 = \sigma^4$, constant. ✓

**Covariance at lag 1.** $E(X_tX_{t+1}) = E(e_te_{t-1}\cdot e_{t+1}e_t) = E(e_t^2)\,E(e_{t-1})\,E(e_{t+1}) = \sigma^2 \cdot 0 \cdot 0 = 0$. At larger lags, all four shocks are different and the expectation is also 0. ✓

**Answer:** yes, it is white noise (mean 0, variance $\sigma^4$, uncorrelated). But $X_t$ and $X_{t+1}$ share $e_t$, so they are **not independent**. White noise only requires zero correlation.
:::
:::
