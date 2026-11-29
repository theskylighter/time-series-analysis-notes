**Two values of a series are related only through the shocks they both contain. List the shocks, find the shared ones, multiply their coefficients, and you have the covariance.** This one move computes the ACF of every MA model, the seasonal airline model, and vector MA models later in the course.

*You need:* [0.3 Covariance](/00_3_covariance) (covariance of sums: multiply out every term with every term) and [0.4 White Noise](/00_4_white_noise) (Rule C, shared shocks).

*Names used here:* a value built from today's shock plus $q$ older shocks, like $Y_t = e_t + 0.5e_{t-1}$, is called a **moving-average process of order $q$**, MA($q$). So $e_t + 0.5e_{t-1}$ is an MA(1) and $e_t + 0.7e_{t-1} - 0.2e_{t-2}$ is an MA(2). This lesson only needs the name; [the next lesson](/03_2_ma_processes) studies MA models properly.

## The Problem: "Show that the ACF is…"

A typical problem-sheet question:

> Show that the ACF of $X_t = Z_t + 0.7Z_{t-1} - 0.2Z_{t-2}$ is $\rho(1) = 0.37$, $\rho(2) = -0.13$, and $0$ for higher lags.

Most students start expanding $\text{Cov}(Z_t + 0.7Z_{t-1} - 0.2Z_{t-2},\; Z_{t-1} + 0.7Z_{t-2} - 0.2Z_{t-3})$ into nine terms, lose a sign, and run out of time. What's wrong with that approach?

- It hides the structure: eight of the nine terms are zero, and you only find that out after writing them.
- It doesn't scale: an MA(3) gives sixteen terms, the airline model (a seasonal model, [lesson 6.5](/06_5_arima_sarima)) even more.
- It gives no intuition for *why* MA models have an ACF that cuts off.

## The Idea: Only Shared Shocks Matter

Write each value of the series as a **shopping list of shocks**, each with a coefficient. Shocks from different times are uncorrelated (that is what white noise means), so when you compute a covariance, every pair of *different* shocks contributes zero. Only a shock that appears in **both** lists survives, and it contributes $\sigma^2$ times the product of its two coefficients.

:::formula shared-shocks | Covariance of two shock lists
$$\text{Cov}(\text{list A},\ \text{list B}) = \sigma^2 \sum_{\text{shared shocks}} (\text{coef in A})\times(\text{coef in B})$$

*Derive it:* multiply the lists out. Every cross term with two different shocks has expectation 0; each shared shock gives $\sigma^2$ times its two coefficients.
:::

The variance is the special case where both lists are the same: $\text{Var} = \sigma^2 \times \sum (\text{coef})^2$.

:::analogy
Two friends' moods today. Friend A's mood depends on today's news and yesterday's news; friend B's mood depends on yesterday's news and the day before's. The only reason their moods move together is **yesterday's news**, which both of them heard. News only one of them heard can't make them agree. Covariance counts exactly that shared news.
:::

:::try $A = e_t + 2e_{t-1}$ and $B = e_{t-1} - e_{t-2}$ with $\sigma^2 = 3$. Find $\text{Cov}(A, B)$ and $\text{Var}(A)$.
:::ans
**Step 1. Shared shocks:** only $e_{t-1}$, with coefficient $2$ in $A$ and $1$ in $B$.

**Step 2.** $\text{Cov}(A, B) = 3 \times (2 \times 1) = 6$. The pairs $(e_t, e_{t-1})$, $(e_t, e_{t-2})$, $(e_{t-1}, e_{t-2})$ are at different times, so they give 0.

**Step 3.** $\text{Var}(A)$: $A$ with itself shares both shocks: $3(1^2 + 2^2) = 15$.
:::
:::

## Discover It with Small Numbers

Take the MA(1) $Y_t = e_t + 0.5e_{t-1}$ and write the lists side by side:

| Value | $e_{t+1}$ | $e_t$ | $e_{t-1}$ |
|---|---|---|---|
| $Y_t$ | — | 1 | 0.5 |
| $Y_{t+1}$ | 1 | 0.5 | — |
| $Y_{t+2}$ | (only $e_{t+2}$, $e_{t+1}$) | — | — |

Read off the answers:

1. **Variance.** $Y_t$ with itself: $\gamma(0) = \sigma^2(1^2 + 0.5^2) = 1.25\sigma^2$.
2. **Lag 1.** $Y_t$ and $Y_{t+1}$ share only $e_t$, with coefficients $1$ and $0.5$: $\gamma(1) = 0.5\sigma^2$.
3. **Lag 2.** $Y_t$ and $Y_{t+2}$ share **nothing**: $\gamma(2) = 0$.
4. **ACF.** $\rho(1) = 0.5/1.25 = 0.4$, and $\rho(k) = 0$ for $k \ge 2$.

:::work the four results above, written as an exam answer
**Given:** $Y_t = e_t + 0.5e_{t-1}$ with $e_t \sim WN(0, \sigma^2)$, so $\text{Var}(e_t) = \sigma^2$ and $\text{Cov}(e_s, e_u) = 0$ whenever $s \neq u$.

**Step 1. Variance.** Use the variance of a sum (lesson 0.2):

$$\begin{aligned} \gamma(0) &= \text{Var}(e_t + 0.5e_{t-1}) \\ &= \text{Var}(e_t) + 0.5^2\,\text{Var}(e_{t-1}) \\ &\quad + 2(0.5)\,\text{Cov}(e_t, e_{t-1}) \\ &= \sigma^2 + 0.25\sigma^2 + 0 \\ &= 1.25\sigma^2 \end{aligned}$$

The covariance is 0 because $e_t$ and $e_{t-1}$ are white noise at different times.

**Step 2. Lag 1.** Write both values as shock lists: $Y_t = e_t + 0.5e_{t-1}$ and $Y_{t+1} = e_{t+1} + 0.5e_t$. Multiply every term of one by every term of the other (lesson 0.3):

$$\begin{aligned} \gamma(1) &= \text{Cov}(e_t + 0.5e_{t-1},\; e_{t+1} + 0.5e_t) \\ &= \text{Cov}(e_t, e_{t+1}) \\ &\quad + 0.5\,\text{Cov}(e_t, e_t) \\ &\quad + 0.5\,\text{Cov}(e_{t-1}, e_{t+1}) \\ &\quad + 0.25\,\text{Cov}(e_{t-1}, e_t) \\ &= 0 + 0.5\sigma^2 + 0 + 0 \\ &= 0.5\sigma^2 \end{aligned}$$

Three of the four pairs are at different times, so they are 0. The survivor is $\text{Cov}(e_t, e_t) = \text{Var}(e_t) = \sigma^2$: the shared shock.

**Step 3. Lag 2.** $Y_{t+2} = e_{t+2} + 0.5e_{t+1}$:

$$\begin{aligned} \gamma(2) &= \text{Cov}(e_t + 0.5e_{t-1},\; e_{t+2} + 0.5e_{t+1}) \\ &= \text{Cov}(e_t, e_{t+2}) \\ &\quad + 0.5\,\text{Cov}(e_t, e_{t+1}) \\ &\quad + 0.5\,\text{Cov}(e_{t-1}, e_{t+2}) \\ &\quad + 0.25\,\text{Cov}(e_{t-1}, e_{t+1}) \\ &= 0 + 0 + 0 + 0 = 0 \end{aligned}$$

Every pair is at different times. For any lag $k \ge 2$ the same happens: $Y_{t+k}$ contains only shocks dated $t+k-1$ or later, all after $t$.

**Step 4. ACF.** Divide each autocovariance by the variance:

$$\rho(1) = \frac{\gamma(1)}{\gamma(0)} = \frac{0.5\sigma^2}{1.25\sigma^2} = 0.4$$

$$\rho(k) = \frac{0}{1.25\sigma^2} = 0 \quad (k \ge 2)$$

**Answer:** $\gamma(0) = 1.25\sigma^2$, $\gamma(1) = 0.5\sigma^2$, $\rho(1) = 0.4$, and $\rho(k) = 0$ for $k \ge 2$. In Step 2 only one of the four products survived, the shared shock $e_t$. That is what "read off the shared shocks" means.
:::

Here are the same lists for the problem-sheet MA(2), drawn as a grid. Each row is one value of the series; a coloured cell is a shock it contains, with its weight:

<<SVG:ma2_shock_lists>>

Notice what just happened: the ACF **cut off** as soon as the lists stopped overlapping. For the MA(1), $\gamma(2)$ is the first zero, so it cuts off after lag 1. For the MA(2) in the grid, lags 1 and 2 still share shocks but $\gamma(3) = 0$, so it cuts off after lag 2. "Cuts off after lag $q$" means lag $q$ is the last nonzero one and lag $q+1$ is the first zero. An MA($q$) is a list of $q+1$ consecutive shocks, so two values more than $q$ apart share nothing. That is the whole reason **the ACF of an MA($q$) cuts off after lag $q$**. You did not have to memorise it.

## The Shortcut: Slide and Multiply

For any MA with coefficient list $(\theta_0 = 1, \theta_1, \dots, \theta_q)$, sliding the list $k$ places against itself lines up exactly the shared shocks:

$$\gamma(k) = \sigma^2 \sum_{j} \theta_j \theta_{j+k}, \qquad \gamma(k) = 0 \text{ for } k > q$$

Now the problem-sheet question takes three lines. The list is $(1,\ 0.7,\ -0.2)$:

| Lag | Overlapping pairs | $\gamma(k)/\sigma^2$ | $\rho(k)$ |
|---|---|---|---|
| 0 | $1^2 + 0.7^2 + 0.2^2$ | $1.53$ | $1$ |
| 1 | $(1)(0.7) + (0.7)(-0.2)$ | $0.56$ | $0.56/1.53 = 0.366$ |
| 2 | $(1)(-0.2)$ | $-0.2$ | $-0.2/1.53 = -0.131$ |
| 3 | none | $0$ | $0$ |

That matches $0.37$ and $-0.13$.

Step through the same calculation: the second row slides one place per lag, the shared shocks light up, and the ACF bars build on the right.

<<ANIM:ma_slide_multiply>>

## The Proof Is What You Just Did

**First, the long way once, so you see where the shortcut comes from.** Lag 1 of the problem-sheet MA(2), $X_t = Z_t + 0.7Z_{t-1} - 0.2Z_{t-2}$:

$$X_t = Z_t + 0.7Z_{t-1} - 0.2Z_{t-2}, \qquad X_{t+1} = Z_{t+1} + 0.7Z_t - 0.2Z_{t-1}.$$

Multiply out $\text{Cov}(X_t, X_{t+1})$: every term of $X_t$ (rows) with every term of $X_{t+1}$ (columns). A cell is $(\text{weight}) \times (\text{weight}) \times \text{Cov}(\text{shock}, \text{shock})$:

| | $Z_{t+1}$ (1) | $Z_t$ (0.7) | $Z_{t-1}$ ($-0.2$) |
|---|---|---|---|
| $Z_t$ (1) | different times: 0 | $1 \times 0.7 \times \sigma^2 = 0.7\sigma^2$ | 0 |
| $Z_{t-1}$ (0.7) | 0 | 0 | $0.7 \times (-0.2) \times \sigma^2 = -0.14\sigma^2$ |
| $Z_{t-2}$ ($-0.2$) | 0 | 0 | 0 |

Seven of the nine cells pair shocks at different times, so they are 0 by white noise. The two survivors are the shared shocks $Z_t$ and $Z_{t-1}$:

$$\gamma(1) = 0.7\sigma^2 - 0.14\sigma^2 = 0.56\sigma^2.$$

That is exactly the "slide and multiply" row for lag 1. With $\gamma(0) = 1.53\sigma^2$: $\rho(1) = 0.56/1.53 = 0.366$.

**Now the general proof.** When an exam says "show that", write the same steps with the reason for each:

1. $X_t = \sum_j \theta_j Z_{t-j}$ and $X_{t+k} = \sum_i \theta_i Z_{t+k-i}$.
2. By bilinearity, $\text{Cov}(X_t, X_{t+k}) = \sum_j \sum_i \theta_j\theta_i\,\text{Cov}(Z_{t-j}, Z_{t+k-i})$.
3. Since $Z$ is white noise, $\text{Cov}(Z_s, Z_u) = \sigma^2$ if $s = u$ and $0$ otherwise. So only the terms with $t - j = t + k - i$, that is $i = j + k$, survive.
4. Hence $\gamma(k) = \sigma^2 \sum_j \theta_j\theta_{j+k}$, which is zero once $k > q$ (no index overlaps).

Step 3 is where the marks are. Say *why* the cross terms vanish.

:::key
- Covariance comes only from shocks that appear in both values.
- Variance = $\sigma^2 \times$ (sum of squared coefficients).
- MA($q$) ACF cuts off after lag $q$ because the shock lists stop overlapping.
- "Slide and multiply" gives $\gamma(k) = \sigma^2\sum_j\theta_j\theta_{j+k}$.
:::

:::mistakes
- Writing $\rho(1) = \theta$ for an MA(1). It is $\theta/(1+\theta^2)$: you must divide by the variance, which includes the $1^2$ from today's shock.
- Forgetting the leading coefficient $\theta_0 = 1$ when sliding the list.
- Dropping a sign: with $-0.2$ in the list, the lag-2 term is negative.
- Using this move directly on a model where today depends on yesterday's *value* (an AR model, from [lesson 3.3](/03_3_unrolling)). Such a model hides infinitely many shocks; [unroll](/03_3_unrolling) it first, or use the multiply-and-take-expectations move of [lesson 3.6](/03_6_ar1_random_walk).
:::

:::exam
- "Show that the ACF of [an MA model] is …" (midsem Problem Sheet Q4, Q5): exactly this move.
- "Why does the ACF of an MA($q$) cut off after lag $q$?": no shared shocks beyond lag $q$.
- Later: the airline model, seasonal MA and vector MA questions use the same move.
:::

:::def
For an MA($q$) process $X_t = \sum_{j=0}^{q}\theta_j e_{t-j}$ with $\theta_0 = 1$ and $e_t \sim WN(0,\sigma^2)$, the autocovariance is $\gamma(k) = \sigma^2\sum_{j=0}^{q-k}\theta_j\theta_{j+k}$ for $0 \le k \le q$ and $\gamma(k) = 0$ for $k > q$, because values more than $q$ apart share no shocks.
:::

## Quick Check

:::q Q1 · Equal-weight MA (Problem Sheet Q5). Find $\rho(h)$ for $X_t = \frac{1}{m+1}\sum_{j=0}^{m} Z_{t-j}$.
:::ans
**Step 1. Write out the list.** Let $c = \frac{1}{m+1}$. Then
$$X_t = cZ_t + cZ_{t-1} + \cdots + cZ_{t-m}:$$
$m + 1$ consecutive shocks, every weight equal to $c$.

**Step 2. Variance** (sum of squared weights):
$$\gamma(0) = \sigma^2\underbrace{(c^2 + c^2 + \cdots + c^2)}_{m+1 \text{ terms}} = (m+1)c^2\sigma^2.$$

**Step 3. Lag $h$.** $X_{t+h}$ contains $Z_{t+h}, \dots, Z_{t+h-m}$. $X_t$ contains $Z_t, \dots, Z_{t-m}$. The shared shocks are $Z_t, Z_{t-1}, \dots, Z_{t+h-m}$. Count them: from $t+h-m$ up to $t$ is $m + 1 - h$ shocks (when $h \le m$). Each shared shock gives $c \times c$:
$$\gamma(h) = (m + 1 - h)c^2\sigma^2.$$

**Step 4. Small check with $m = 2$, $h = 1$:** $X_t = c(Z_t + Z_{t-1} + Z_{t-2})$, $X_{t+1} = c(Z_{t+1} + Z_t + Z_{t-1})$. Shared: $Z_t, Z_{t-1}$, that is $2 = m + 1 - h$. ✓

**Step 5. Divide:**
$$\rho(h) = \frac{(m+1-h)c^2\sigma^2}{(m+1)c^2\sigma^2} = \frac{m + 1 - h}{m + 1}, \qquad 0 \le h \le m.$$
For $h > m$ there is no shared shock, so $\rho(h) = 0$.

**Answer:** $\boxed{\rho(h) = 1 - \dfrac{h}{m+1} \text{ for } h \le m, \; 0 \text{ beyond}}$: a straight line down to zero.
:::
:::

:::q Q2 · Over-differencing. Find $\rho(1)$ for $W_t = e_t - e_{t-1}$, the step-to-step change of white noise.
:::ans
**Step 1. Lists:** $W_t$ has weights $1$ on $e_t$ and $-1$ on $e_{t-1}$. $W_{t+1} = e_{t+1} - e_t$ has $1$ on $e_{t+1}$ and $-1$ on $e_t$.

**Step 2. Variance:** $\gamma(0) = \sigma^2(1^2 + (-1)^2) = 2\sigma^2$.

**Step 3. Lag 1.** The only shared shock is $e_t$: weight $1$ in $W_t$ and $-1$ in $W_{t+1}$, so $\gamma(1) = (1)(-1)\sigma^2 = -\sigma^2$.

**Step 4. Divide:** $\rho(1) = \dfrac{-\sigma^2}{2\sigma^2} = -\dfrac12$.

**Answer:** $\boxed{\rho(1) = -0.5}$. This $-0.5$ is the fingerprint of differencing (taking $Y_t - Y_{t-1}$, [lesson 6.1](/06_1_differencing_trends)) a series that was already stationary.
:::
:::

:::q Q3 · Can $\rho(1)$ of an MA(1) ever be 0.6?
:::ans
**Step 1. The formula.** For $Y_t = e_t + \theta e_{t-1}$: $\gamma(0) = (1 + \theta^2)\sigma^2$ and $\gamma(1) = \theta\sigma^2$ (shared shock $e_t$), so
$$\rho(1) = \frac{\theta}{1 + \theta^2}.$$

**Step 2. A bound.** A square is never negative: $(1 - |\theta|)^2 \ge 0$. Expanding, $1 - 2|\theta| + \theta^2 \ge 0$, so $1 + \theta^2 \ge 2|\theta|$.

**Step 3. Divide** both sides by $2(1 + \theta^2)$ (positive):
$$|\rho(1)| = \frac{|\theta|}{1 + \theta^2} \le \frac{1}{2}.$$

**Step 4. Check with numbers:** $\theta = 0.5 \Rightarrow 0.5/1.25 = 0.4$; $\theta = 1 \Rightarrow 1/2 = 0.5$ (the maximum); $\theta = 2 \Rightarrow 2/5 = 0.4$.

**Answer:** **no**. An MA(1) always has $|\rho(1)| \le 0.5$, so a lag-1 autocorrelation of 0.6 with nothing beyond it cannot come from an MA(1).
:::
:::
