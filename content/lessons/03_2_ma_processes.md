**A moving-average process MA($q$) builds today's value from today's shock plus fixed fractions of the last $q$ shocks. It forgets everything older than $q$ steps, so it is always stationary and its ACF stops dead after lag $q$.** This lesson derives its mean, variance and ACF, and explains why the slides always choose the invertible MA ($|\theta| < 1$) when two models fit equally well.

*You need:* [0.4 Sums of Shocks](/00_4_white_noise) (Rules A, B, C) and [3.1 Shock Bookkeeping](/03_1_shock_bookkeeping).

## The Problem: An Echo of Recent News

Suppose a supermarket's daily sales deviate from normal because of "news": a festival, a rainy day, a viral post. A big surprise today also nudges tomorrow's sales, because some customers come back the next day. After that, the effect is gone. As a model:

$$Y_t = c + e_t + \theta e_{t-1}$$

Here $e_t$ is white noise (today's surprise), $c$ is the normal level, and $\theta$ is the fraction of yesterday's surprise that still shows up today. The exam wants you to answer, *and show*:

- What is the mean and variance of $Y_t$?
- Why is $Y_t$ correlated with $Y_{t-1}$ but not with $Y_{t-2}$?
- Why do the slides say $\theta = 0.5$ and $\theta = 2$ "cannot be told apart", and which one do we keep?

:::warn Sign convention
In this chapter (slides, Lectures 7–9) an MA is written with **plus** signs: $Y_t = e_t + \theta_1 e_{t-1} + \dots$. The Box–Jenkins books, R's documentation for some functions, and the forecasting chapter of this course write $Y_t = e_t - \theta_1 e_{t-1} - \dots$. Every formula then has $\theta$ replaced by $-\theta$, for example $\rho_1 = \frac{-\theta}{1+\theta^2}$. Always check which one a question uses before comparing $\theta$'s.
:::

## The Idea: A Finite Shopping List of Shocks

An MA($q$) is the simplest possible "filter" of white noise: a fixed weighted sum of the **last $q+1$ shocks**, and nothing else.

:::formula ma-model | MA(q) model
$$Y_t = c + e_t + \theta_1 e_{t-1} + \theta_2 e_{t-2} + \dots + \theta_q e_{t-q}$$

*Meaning:* today is a fixed weighted sum of the last $q + 1$ shocks and nothing older (plus convention; some books write minus signs).
:::

Two consequences follow straight from that list, and you will prove both below:

1. Nothing in the list depends on the clock time $t$, so the mean and variance are constants. **An MA is always stationary**, whatever the $\theta$'s.
2. Two values more than $q$ apart have **no shock in common**, so they are uncorrelated. **The ACF cuts off after lag $q$.**

:::analogy
Throw a stone in a pond every second. The water level at your feet is the sum of the ripples still reaching you. If ripples die out after exactly two seconds, the level now and the level three seconds from now share no stone at all, so they are unrelated. That is an MA(2). The ripple sizes are the $\theta$'s.
:::

Do not confuse this with the **smoothing** moving average of [Lesson 2.2](/02_2_ratio_to_moving_average). That one averages *data* to estimate a trend. Here the weights multiply *random shocks*. Same name, different object.

## Discover It: An MA(1) Path by Hand

Take $\theta = 0.5$, $c = 0$ and the slide's shocks $e_1, \dots, e_8 = 0.5, -1.2, 0.8, 1.5, -0.7, 0.3, -0.4, 1.1$. Then $Y_t = e_t + 0.5e_{t-1}$:

| $t$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| $e_t$ | −1.2 | 0.8 | 1.5 | −0.7 | 0.3 | −0.4 | 1.1 |
| $0.5e_{t-1}$ | 0.25 | −0.6 | 0.4 | 0.75 | −0.35 | 0.15 | −0.2 |
| $Y_t$ | −0.95 | 0.2 | 1.9 | 0.05 | −0.05 | −0.25 | 0.9 |

Look at $t = 4$ and $t = 5$. $Y_4 = 1.9$ is large because $e_4 = 1.5$ is large. $Y_5$ is almost zero although $e_5 = -0.7$ is negative, because half of $e_4$ is still inside it. **That reused shock is the correlation between neighbours.** $Y_4$ and $Y_6$ share nothing, so they are unrelated.

Here is what longer paths look like, with the ACF each model produces. A positive $\theta$ makes neighbours move together; a negative $\theta$ makes the path zig-zag. In every case the ACF is exactly 0 after lag $q$:

<<SVG:ma_paths_acf>>

## How It Works: Mean, Variance, ACF

All three results use [shock bookkeeping](/03_1_shock_bookkeeping): write the list of shocks, and only shocks appearing in both values contribute to a covariance.

### 1. Mean (take expectations)

Take $E$ of every term (expectation of a sum, constants come out). Every shock has mean zero, so

$$E(Y_t) = c + E(e_t) + \theta_1 E(e_{t-1}) + \dots + \theta_q E(e_{t-q}) = c + 0 + 0 + \dots + 0 = c.$$

Unlike AR models (where the mean is $c/(1-\phi)$), the constant in an MA **is** the mean.

### 2. Variance (sum of squared coefficients)

The shocks are uncorrelated, so their variances simply add:

:::formula ma-var | Variance of MA(q)
$$\gamma_0 = \text{Var}(Y_t) = \sigma^2(1 + \theta_1^2 + \theta_2^2 + \dots + \theta_q^2).$$

*Derive it:* the shocks are uncorrelated, so the variance of the sum is the sum of the variances: $\sigma^2$ times each coefficient squared.
:::

For MA(1), written out with every term (lesson 0.2):

$$\begin{aligned} \text{Var}(e_t + \theta e_{t-1}) &= \text{Var}(e_t) + \theta^2\,\text{Var}(e_{t-1}) + 2\theta\,\text{Cov}(e_t, e_{t-1}) && \text{variance of a sum} \\ &= \sigma^2 + \theta^2\sigma^2 + 2\theta \times 0 && \text{white noise: different times uncorrelated} \\ &= (1 + \theta^2)\sigma^2 \end{aligned}$$

With more terms every cross term vanishes for the same reason, leaving one $\theta_j^2\sigma^2$ per shock.

Example (slide): MA(3) with $\theta = (0.5, 0.4, 0.3)$, $\sigma^2 = 1$ gives $\gamma_0 = 1 + 0.5^2 + 0.4^2 + 0.3^2 = 1 + 0.25 + 0.16 + 0.09 = 1.5$.

:::try MA(2) $Y_t = e_t + 0.6e_{t-1} - 0.3e_{t-2}$ with $\sigma^2 = 2$. Find $\gamma_0$.
:::ans
**Step 1. Coefficients:** $1, 0.6, -0.3$.

**Step 2. Squares:** $1 + 0.36 + 0.09 = 1.45$ (the minus sign disappears when squared).

**Step 3.** $\gamma_0 = 2 \times 1.45 = 2.9$.
:::
:::

### 3. MA(1) autocovariances

Line up the lists:

| | $e_t$ | $e_{t-1}$ | $e_{t-2}$ |
|---|---|---|---|
| $Y_t$ | 1 | $\theta$ | — |
| $Y_{t-1}$ | — | 1 | $\theta$ |
| $Y_{t-2}$ | — | — | 1 |

- $Y_t$ and $Y_{t-1}$ share only $e_{t-1}$, with coefficients $\theta$ and $1$: $\gamma_1 = \theta\sigma^2$. Written out, multiplying every term by every term:

$$\begin{aligned} \gamma_1 &= \text{Cov}(e_t + \theta e_{t-1},\; e_{t-1} + \theta e_{t-2}) \\ &= \text{Cov}(e_t, e_{t-1}) + \theta\,\text{Cov}(e_t, e_{t-2}) + \theta\,\text{Cov}(e_{t-1}, e_{t-1}) + \theta^2\,\text{Cov}(e_{t-1}, e_{t-2}) \\ &= 0 + 0 + \theta\sigma^2 + 0 = \theta\sigma^2 \end{aligned}$$
- $Y_t$ and $Y_{t-2}$ share nothing: $\gamma_2 = 0$, and $\gamma_k = 0$ for every $k \ge 2$.

:::formula ma1-acf | ACF of MA(1)
$$\rho_1 = \frac{\gamma_1}{\gamma_0} = \frac{\theta}{1+\theta^2}, \qquad \rho_k = 0 \text{ for } k \ge 2.$$

*Derive it:* slide and multiply. $Y_t$ and $Y_{t-1}$ share only $e_{t-1}$, which gives $\gamma_1 = \theta\sigma^2$; divide by $\gamma_0$. At lag 2 they share nothing.
:::

With $\theta = 0.5$, $\sigma^2 = 2$ (slide): $\gamma_0 = 2(1.25) = 2.5$, $\gamma_1 = 1$, $\rho_1 = 0.4$. With $\theta = -0.8$: $\rho_1 = -0.8/1.64 = -0.488$. A negative $\theta$ gives a negative lag-1 correlation, so the path zig-zags.

:::try MA(1) with $\theta = -0.6$, $\sigma^2 = 1$. Find $\gamma_0$, $\gamma_1$, $\rho_1$ and $\rho_2$.
:::ans
**Step 1.** $\gamma_0 = 1 + 0.36 = 1.36$.

**Step 2.** $\gamma_1 = \theta\sigma^2 = -0.6$ (the shared shock $e_{t-1}$, coefficients $1$ and $-0.6$).

**Step 3.** $\rho_1 = \frac{-0.6}{1.36} = -0.441$; $\rho_2 = 0$: no shock is shared two steps apart.
:::
:::

### 4. MA(2): two shared shocks at lag 1

$Y_t = e_t + \theta_1 e_{t-1} + \theta_2 e_{t-2}$ and $Y_{t-1} = e_{t-1} + \theta_1 e_{t-2} + \theta_2 e_{t-3}$.

- **Lag 1** shares $e_{t-1}$ (coefficients $\theta_1$ and $1$) **and** $e_{t-2}$ (coefficients $\theta_2$ and $\theta_1$): $\gamma_1 = \sigma^2(\theta_1 + \theta_1\theta_2) = \theta_1(1+\theta_2)\sigma^2$.
- **Lag 2** shares only $e_{t-2}$ (coefficients $\theta_2$ and $1$): $\gamma_2 = \theta_2\sigma^2$.
- **Lag 3 and beyond**: nothing shared, $\gamma_k = 0$.

:::work every term of the MA(2) covariances
**Given:** $Y_t = e_t + \theta_1e_{t-1} + \theta_2e_{t-2}$, $e_t \sim WN(0, \sigma^2)$.

**Step 1. Variance.** The three terms are at different times, so every covariance between them is 0 and the variance of the sum is the sum of the variances:

$$\begin{aligned} \gamma_0 &= \text{Var}(e_t) + \theta_1^2\text{Var}(e_{t-1}) + \theta_2^2\text{Var}(e_{t-2}) \\ &= \sigma^2(1 + \theta_1^2 + \theta_2^2) \end{aligned}$$

**Step 2. Lag 1.** $\gamma_1 = \text{Cov}(Y_t, Y_{t-1})$ with $Y_{t-1} = e_{t-1} + \theta_1e_{t-2} + \theta_2e_{t-3}$. Multiply every term by every term: $3 \times 3 = 9$ cells. Each cell is (weight in $Y_t$) × (weight in $Y_{t-1}$) × (covariance of the two shocks):

| $Y_t$ term ↓ / $Y_{t-1}$ term → | $e_{t-1}$ (1) | $e_{t-2}$ ($\theta_1$) | $e_{t-3}$ ($\theta_2$) |
|---|---|---|---|
| $e_t$ (1) | 0 | 0 | 0 |
| $e_{t-1}$ ($\theta_1$) | $\theta_1 \times 1 \times \sigma^2$ | 0 | 0 |
| $e_{t-2}$ ($\theta_2$) | 0 | $\theta_2 \times \theta_1 \times \sigma^2$ | 0 |

The seven zeros pair shocks at different times (white noise). Add the two survivors:

$$\gamma_1 = \theta_1\sigma^2 + \theta_1\theta_2\sigma^2 = \theta_1(1 + \theta_2)\sigma^2.$$

**Step 3. Lag 2.** $Y_{t-2} = e_{t-2} + \theta_1e_{t-3} + \theta_2e_{t-4}$. The only date in both lists is $t-2$: weight $\theta_2$ in $Y_t$, weight 1 in $Y_{t-2}$. The other eight cells pair different times:

$$\gamma_2 = \theta_2 \times 1 \times \sigma^2 = \theta_2\sigma^2.$$

**Step 4. Lag 3.** $Y_{t-3}$ contains $e_{t-3}, e_{t-4}, e_{t-5}$; $Y_t$ contains $e_t, e_{t-1}, e_{t-2}$. No date in common, all nine cells are 0: $\gamma_3 = 0$, and likewise for every larger lag.

**Step 5. ACF.** Divide by $\gamma_0$; the $\sigma^2$ cancels:

$$\rho_1 = \frac{\theta_1(1+\theta_2)}{1+\theta_1^2+\theta_2^2}, \qquad \rho_2 = \frac{\theta_2}{1+\theta_1^2+\theta_2^2}$$

and $\rho_k = 0$ for $k \ge 3$.
:::

$$\rho_1 = \frac{\theta_1(1+\theta_2)}{1+\theta_1^2+\theta_2^2}, \qquad \rho_2 = \frac{\theta_2}{1+\theta_1^2+\theta_2^2}.$$

Slide example, $\theta = (0.8, 0.5)$, $\sigma^2 = 1$:

- $\gamma_0 = 1 + 0.8^2 + 0.5^2 = 1 + 0.64 + 0.25 = 1.89$;
- $\gamma_1 = 0.8(1 + 0.5) = 0.8 \times 1.5 = 1.2$;
- $\gamma_2 = 0.5$;
- $\rho_1 = 1.2/1.89 = 0.635$, $\rho_2 = 0.5/1.89 = 0.265$, then zeros.

### 5. General MA(q): slide and multiply

With $\theta_0 = 1$, sliding the coefficient list $k$ places against itself lines up exactly the shared shocks:

:::formula maq-acov | Autocovariance of MA(q)
$$\gamma_k = \sigma^2\sum_{j=0}^{q-k}\theta_j\theta_{j+k} \quad (0 \le k \le q), \qquad \gamma_k = 0 \quad (k > q).$$

*Derive it:* slide the coefficient list $(1, \theta_1, \dots, \theta_q)$ by $k$ places and multiply the overlapping pairs. Past lag $q$ nothing overlaps.
:::

MA(3) with $\theta = (0.5, 0.4, 0.3)$:

| $k$ | Overlapping products | $\gamma_k$ | $\rho_k$ |
|---|---|---|---|
| 0 | $1 + 0.25 + 0.16 + 0.09$ | 1.5 | 1 |
| 1 | $(1)(0.5) + (0.5)(0.4) + (0.4)(0.3)$ | 0.82 | 0.547 |
| 2 | $(1)(0.4) + (0.5)(0.3)$ | 0.55 | 0.367 |
| 3 | $(1)(0.3)$ | 0.3 | 0.200 |
| 4+ | none | 0 | 0 |

**Reading a real ACF:** the last lag with a significant spike tells you $q$.

:::try MA(2) $Y_t = e_t + 0.6e_{t-1} - 0.3e_{t-2}$, $\sigma^2 = 1$. Slide the list to find $\gamma_1$, $\gamma_2$, $\gamma_3$ and the ACF.
:::ans
**Step 1. List** $(1, 0.6, -0.3)$; $\gamma_0 = 1.45$ from the squares.

**Step 2. Slide by 1:** $1(0.6) + 0.6(-0.3) = 0.6 - 0.18 = 0.42$. **Slide by 2:** $1(-0.3) = -0.3$. **Slide by 3:** no overlap, $0$.

**Step 3.** $\rho_1 = \frac{0.42}{1.45} = 0.290$, $\rho_2 = \frac{-0.3}{1.45} = -0.207$, $\rho_k = 0$ for $k \ge 3$.
:::
:::

## A Hard Ceiling: |ρ1| Can Never Exceed 1/2

For any real $\theta$, $(1-|\theta|)^2 \ge 0$. Expand it:

$$1 - 2|\theta| + \theta^2 \ge 0 \quad\Rightarrow\quad 1+\theta^2 \ge 2|\theta| \quad\Rightarrow\quad |\rho_1| = \frac{|\theta|}{1+\theta^2} \le \frac{1}{2}.$$

:::formula ma1-bound | MA(1) ceiling on the lag-1 correlation
$$|\rho_1| = \frac{|\theta|}{1+\theta^2} \le \frac{1}{2}$$

*Derive it:* a square is never negative: $(1 - |\theta|)^2 \ge 0$, rearranged.
:::

Equality holds only at $\theta = \pm 1$. So if a sample shows $r_1 = 0.7$ with nothing beyond lag 1, it **cannot** be an MA(1); the data are telling you something else (an AR, or an MA of higher order).

:::try Compute $\rho_1$ of an MA(1) for $\theta = -0.25$, $-1$ and $-4$. Could an MA(1) have $\rho_1 = -0.45$? $\rho_1 = -0.55$?
:::ans
**Step 1.** $\theta = -0.25$: $\frac{-0.25}{1.0625} = -0.235$. $\theta = -1$: $\frac{-1}{2} = -0.5$. $\theta = -4$: $\frac{-4}{17} = -0.235$.

**Step 2.** The most negative value is $-0.5$, at $\theta = -1$; $\theta$ and $1/\theta$ give the same value.

**Step 3.** $|-0.45| \le 0.5$: **yes**, some MA(1) has it. $|-0.55| > 0.5$: **no** MA(1) can.
:::
:::

## The Invertibility Puzzle: θ = 0.5 versus θ = 2

Compute $\rho_1$ for two different models:

| Model | $\gamma_0/\sigma^2$ | $\gamma_1/\sigma^2$ | $\rho_1$ | $\rho_k$, $k \ge 2$ |
|---|---|---|---|---|
| $Y_t = e_t + 0.5e_{t-1}$ | 1.25 | 0.5 | 0.4 | 0 |
| $Y_t = e_t + 2e_{t-1}$ | 5 | 2 | 0.4 | 0 |

**Identical ACF.** This is no accident. Replace $\theta$ by $1/\theta$ and multiply the top and bottom by $\theta^2$:

$$\frac{1/\theta}{1 + 1/\theta^2} = \frac{\theta}{\theta^2 + 1}.$$

Step by step: $\dfrac{1/\theta}{1 + 1/\theta^2} \times \dfrac{\theta^2}{\theta^2} = \dfrac{\theta^2/\theta}{\theta^2 + \theta^2/\theta^2} = \dfrac{\theta}{\theta^2 + 1}$. So $\theta$ and $1/\theta$ always give the same $\rho_1$. From the ACF alone (which is all a data analyst sees) you cannot tell them apart. You also see it when you estimate $\theta$ from a sample by solving $\frac{\theta}{1+\theta^2} = r_1$: with $r_1 = 0.45$ the quadratic $0.45\theta^2 - \theta + 0.45 = 0$ gives $\theta = 0.627$ or $1.596$, and the two roots multiply to 1.

**Which one do we keep?** The one that lets us **recover the shocks from the data**. Rearrange $Y_t = e_t + \theta e_{t-1}$ as $e_t = Y_t - \theta e_{t-1}$. The same holds one step earlier, $e_{t-1} = Y_{t-1} - \theta e_{t-2}$, and so on. Substitute repeatedly (the next lesson, [Unrolling](/03_3_unrolling), turns this into a general technique):

$$\begin{aligned} e_t &= Y_t - \theta e_{t-1} \\ &= Y_t - \theta(Y_{t-1} - \theta e_{t-2}) = Y_t - \theta Y_{t-1} + \theta^2 e_{t-2} \\ &= Y_t - \theta Y_{t-1} + \theta^2(Y_{t-2} - \theta e_{t-3}) = Y_t - \theta Y_{t-1} + \theta^2 Y_{t-2} - \theta^3 e_{t-3} \\ &= Y_t - \theta Y_{t-1} + \theta^2 Y_{t-2} - \theta^3 Y_{t-3} + \cdots \end{aligned}$$

The leftover term $\theta^n e_{t-n}$ disappears only if $|\theta| < 1$.

- $\theta = 0.5$: weights $1, -0.5, 0.25, -0.125, 0.0625, \dots$ shrink. Old data matter less and less; the sum converges. Today's shock can be computed from the observed past.
- $\theta = 2$: weights $1, -2, 4, -8, 16, \dots$ explode. The sum makes no sense; the shocks cannot be recovered.

<<SVG:inversion_weights>>

A model whose shocks can be recovered this way is called **invertible**: it can be written as an AR($\infty$) in the observed values. For an MA(1) the condition is $|\theta| < 1$. The general test (roots of $\theta(z)$ outside the unit circle) is in [The Backshift Operator](/04_1_backshift_roots).

:::note Why insist on invertibility?
Three practical reasons: it makes the model **unique** (one $\theta$ per ACF), it makes the residuals $\hat e_t$ computable from data (needed for estimation and forecasting), and it makes "today's shock" mean what we think it means: the new information in $Y_t$ that the past could not predict.
:::

## The Proof Is What You Just Did

"Show that an MA($q$) is weakly stationary and find its ACF." Write it in four lines:

1. **Mean.** $E(Y_t) = c + \sum_j \theta_j E(e_{t-j}) = c$, since every $E(e_s) = 0$. Constant.
2. **Variance.** The $e$'s are uncorrelated, so $\text{Var}(Y_t) = \sigma^2\sum_{j=0}^{q}\theta_j^2$ (with $\theta_0 = 1$). Finite and constant.
3. **Covariance.** $\text{Cov}(Y_t, Y_{t+k}) = \sum_i\sum_j\theta_i\theta_j\text{Cov}(e_{t-i}, e_{t+k-j})$. Each covariance is $\sigma^2$ when the two shocks are the same ($j = i + k$) and $0$ otherwise, **because white-noise shocks at different times are uncorrelated**. So $\gamma_k = \sigma^2\sum_i\theta_i\theta_{i+k}$, which depends only on $k$, and is $0$ for $k > q$ (no index overlaps).
4. **Conclusion.** Mean, variance and covariances do not depend on $t$: weakly stationary **for every choice of $\theta$'s**. The ACF cuts off after lag $q$.

The sentence in bold in step 3 is the part that earns the marks.

**A smoother is an MA too.** The 3-point average $v_t = \frac13(w_{t-1} + w_t + w_{t+1})$ is an MA(2) with all weights $\frac13$ (it looks forward, but the bookkeeping is the same). Count shared shocks: $\gamma(h) = \frac{(3 - |h|)\sigma^2}{9}$ for $|h| \le 2$, so $\rho = 1, \frac23, \frac13, 0$. This was Midsem 2026 Q1(d); see [the solved paper](/p6_predicted_endterm).

:::key
- MA($q$): $Y_t = c + e_t + \theta_1e_{t-1} + \dots + \theta_qe_{t-q}$; mean $c$, variance $\sigma^2\sum\theta_j^2$ with $\theta_0 = 1$.
- Always stationary: a finite sum of shocks, nothing depends on $t$.
- $\gamma_k = \sigma^2\sum_j\theta_j\theta_{j+k}$, zero for $k > q$: the ACF cuts off after lag $q$.
- MA(1): $\rho_1 = \frac{\theta}{1+\theta^2}$, and $|\rho_1| \le \frac12$ always.
- $\theta$ and $1/\theta$ give the same ACF; keep the invertible one ($|\theta| < 1$), whose shocks can be recovered from the data.
:::

:::mistakes
- Writing $\rho_1 = \theta$. The variance includes the $1^2$ from today's shock: $\rho_1 = \frac{\theta}{1+\theta^2}$.
- For MA(2), writing $\gamma_1 = \theta_1\sigma^2$. Lag 1 shares **two** shocks, so $\gamma_1 = \theta_1(1+\theta_2)\sigma^2$.
- Saying "MA is stationary only if $|\theta| < 1$". That is the **invertibility** condition. Stationarity of an MA is automatic.
- Mixing sign conventions: with $Y_t = e_t - \theta e_{t-1}$, $\rho_1 = \frac{-\theta}{1+\theta^2}$.
- Thinking the MA *process* is the same as the moving-average *smoother* used for trends.
:::

:::exam
- "Find the mean, variance and ACF of the MA(2) $Y_t = e_t + 0.4e_{t-1} + 0.2e_{t-2}$" (slide exercise; answer $\gamma_0 = 1.2$, $\rho_1 = 0.4$, $\rho_2 = 0.167$).
- "Show that the ACF of $X_t = Z_t + 0.7Z_{t-1} - 0.2Z_{t-2}$ is $1, 0.37, -0.13, 0$" (midsem Problem Sheet Q4) and the equal-weight MA (Q5): see [Shock Bookkeeping](/03_1_shock_bookkeeping) and [Practice 1](/p1_midsem_problem_sheet).
- "Show that $|\rho_1| \le \frac12$ for any MA(1)" and "Can an MA(1) have $\rho_1 = 0.7$?"
- "For an MA(1) with $\theta = 0.5$, which other $\theta$ gives the same ACF? Which would you choose and why?" (STAT 520 final).
:::

:::def
A **moving-average process of order $q$**, MA($q$), is $Y_t = c + e_t + \theta_1e_{t-1} + \dots + \theta_qe_{t-q}$ with $e_t \sim WN(0, \sigma^2)$. It is weakly stationary for all parameter values, with $E(Y_t) = c$, $\gamma_0 = \sigma^2\sum_{j=0}^{q}\theta_j^2$ and $\gamma_k = \sigma^2\sum_{j=0}^{q-k}\theta_j\theta_{j+k}$ for $k \le q$, $\gamma_k = 0$ for $k > q$ ($\theta_0 = 1$). It is **invertible** when $e_t$ can be written as a convergent sum of current and past $Y$'s; for MA(1) this requires $|\theta| < 1$.
:::

## Quick Check

:::q Q1 · MA(2) with $\theta = (0.6, -0.3)$, $\sigma^2 = 1$. Find $\gamma_0, \gamma_1, \gamma_2, \rho_1, \rho_2$.
:::ans
**Given:** $Y_t = e_t + 0.6e_{t-1} - 0.3e_{t-2}$, coefficient list $(1, 0.6, -0.3)$, $\sigma^2 = 1$.

**Step 1. Variance** (sum of squared weights):
$$\gamma_0 = 1^2 + 0.6^2 + (-0.3)^2 = 1 + 0.36 + 0.09 = 1.45.$$

**Step 2. Lag 1.** $Y_{t+1} = e_{t+1} + 0.6e_t - 0.3e_{t-1}$. Shared shocks with $Y_t$: $e_t$ (weights 1 and 0.6) and $e_{t-1}$ (weights 0.6 and $-0.3$):
$$\gamma_1 = (1)(0.6) + (0.6)(-0.3) = 0.6 - 0.18 = 0.42.$$
Check: $\theta_1(1 + \theta_2) = 0.6 \times 0.7 = 0.42$. ✓

**Step 3. Lag 2.** $Y_{t+2} = e_{t+2} + 0.6e_{t+1} - 0.3e_t$. Shared: only $e_t$ (weights 1 and $-0.3$):
$$\gamma_2 = (1)(-0.3) = -0.3.$$

**Step 4. Lag 3 and beyond:** no shared shock, $\gamma_k = 0$.

**Step 5. Divide by $\gamma_0$:** $\rho_1 = 0.42/1.45 = 0.290$, $\rho_2 = -0.3/1.45 = -0.207$.

**Answer:** $\boxed{\gamma_0 = 1.45,\; \gamma_1 = 0.42,\; \gamma_2 = -0.3,\; \rho_1 = 0.290,\; \rho_2 = -0.207}$, and $\rho_k = 0$ for $k \ge 3$.
:::
:::

:::q Q2 · An MA(1) is written $Y_t = e_t - 0.5e_{t-1}$ (minus convention). What is $\rho_1$, and is the model invertible?
:::ans
**Step 1. The weight on $e_{t-1}$** is $-0.5$. Use $\rho_1 = \dfrac{\text{weight}}{1 + \text{weight}^2}$:
$$\rho_1 = \frac{-0.5}{1 + 0.25} = \frac{-0.5}{1.25} = -0.4.$$

**Step 2. Invertibility.** Rearrange: $e_t = Y_t + 0.5e_{t-1}$, then substitute repeatedly:
$$e_t = Y_t + 0.5Y_{t-1} + 0.25Y_{t-2} + 0.125Y_{t-3} + \cdots$$
The weights $0.5^j$ shrink because $|-0.5| < 1$.

**Answer:** $\boxed{\rho_1 = -0.4}$, and **yes, invertible**.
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
