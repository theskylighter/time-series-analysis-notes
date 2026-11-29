**A recursion like "today = a fraction of yesterday + something new" can be unrolled: substitute it into itself again and again until it becomes a sum in which older inputs carry higher powers of the fraction.** Add the geometric series and you have the AR(1) as an MA(∞), the stationarity condition $|\phi| < 1$, the random walk as a sum of shocks, and (later) exponential smoothing weights and half-lives.

*You need:* [0.4 Sums of Shocks](/00_4_white_noise) (variance $= \sigma^2 \times$ sum of squared weights) and [3.1 Shock Bookkeeping](/03_1_shock_bookkeeping).

## The Problem: The Model Refers to Itself

Meet the **AR(1)**, the autoregressive process of order 1: $Y_t = \phi Y_{t-1} + e_t$, "today = a fraction $\phi$ of yesterday + a new shock". [Lesson 3.6](/03_6_ar1_random_walk) studies it in full; here it is the example recursion. It defines today in terms of yesterday. That is a fine description, but it blocks two things you want to do:

- [Shock bookkeeping](/03_1_shock_bookkeeping) needs $Y_t$ written as a list of shocks, and here the shocks are hidden inside $Y_{t-1}$.
- You can't see *why* $|\phi| < 1$ is the stationarity condition, or what goes wrong at $\phi = 1$, from the one-line recursion.

The same shape appears again and again in the course: exponential smoothing $S_t = \alpha y_t + (1 - \alpha)S_{t-1}$, error correction, forecast errors (all met later: [8.3](/08_3_exponential_smoothing), [11.2](/11_2_ecm), [8.1](/08_1_mmse_forecasts)). One move handles all of them.

## The Idea: Substitute, Substitute, Substitute

Replace $Y_{t-1}$ by its own formula, then $Y_{t-2}$, and so on. Each substitution pushes the old value one step further back and multiplies it by one more $\phi$. What you collect is a sum of shocks with **geometric weights** $1, \phi, \phi^2, \dots$, plus a leftover term $\phi^n Y_{t-n}$ that either fades away or does not.

:::analogy
A photocopy of a photocopy. Each copy keeps 60% of the contrast of the one before and adds a little new smudge. Today's copy contains today's smudge at full strength, yesterday's smudge at 60%, the day before's at 36%, and the original page at $0.6^n$, which after a few dozen copies is invisible. If the copier kept 100% of the contrast, nothing would ever fade: every smudge ever added would still be there.
:::

## Discover It with Small Numbers

Take $Y_t = 0.6Y_{t-1} + e_t$. The model holds at **every** time, so one step earlier it says $Y_{t-1} = 0.6Y_{t-2} + e_{t-1}$, and two steps earlier $Y_{t-2} = 0.6Y_{t-3} + e_{t-2}$. Substitute these in, one at a time:

$$\begin{aligned} Y_t &= e_t + 0.6\,Y_{t-1} \\ &= e_t + 0.6\,(e_{t-1} + 0.6Y_{t-2}) && \text{replace } Y_{t-1} \\ &= e_t + 0.6e_{t-1} + 0.36\,Y_{t-2} && 0.6 \times 0.6 = 0.36 \\ &= e_t + 0.6e_{t-1} + 0.36\,(e_{t-2} + 0.6Y_{t-3}) && \text{replace } Y_{t-2} \\ &= e_t + 0.6e_{t-1} + 0.36e_{t-2} + 0.216\,Y_{t-3} && 0.36 \times 0.6 = 0.216 \end{aligned}$$

Each substitution pushes the leftover $Y$ one step further back and multiplies it by one more 0.6.

After $n$ steps the leftover is $0.6^n Y_{t-n}$. With $n = 10$ its weight is $0.6^{10} = 0.006$; with $n = 20$ it is $0.00004$. It fades to nothing, so

$$Y_t = e_t + 0.6e_{t-1} + 0.36e_{t-2} + 0.216e_{t-3} + 0.1296e_{t-4} + \cdots$$

The AR(1) is secretly an **MA(∞)** with weights $\psi_j = 0.6^j$. Now shock bookkeeping applies: the variance is $\sigma^2$ times the sum of squared weights,

$$\gamma_0 = \sigma^2(1 + 0.36 + 0.36^2 + 0.36^3 + \cdots).$$

Add the terms one at a time (with $\sigma^2 = 1$):

| Terms added | 1 | 2 | 3 | 4 | 5 | 6 | all |
|---|---|---|---|---|---|---|---|
| Running sum | 1 | 1.36 | 1.4896 | 1.5363 | 1.5531 | 1.5591 | 1.5625 |

The sum settles at $1.5625 = 1/(1 - 0.36)$. That limit is the geometric series.

Here is what the weights look like for three values of $\phi$. The leftover term behaves the same way as the bars:

<<SVG:unroll_weights>>

## The Geometric Series: The Only Sum You Need

Let $S = 1 + r + r^2 + \cdots + r^{n-1}$ ($n$ terms). Multiply every term by $r$ and line the two up:

$$\begin{aligned} S &= 1 + r + r^2 + \cdots + r^{n-1} \\ rS &= \phantom{1 + {}} r + r^2 + \cdots + r^{n-1} + r^n \end{aligned}$$

Subtract the second line from the first. Every term from $r$ to $r^{n-1}$ appears in both and cancels; only the $1$ at the start and the $r^n$ at the end are left:

$$S - rS = 1 - r^n \quad\Rightarrow\quad S(1 - r) = 1 - r^n \quad\Rightarrow\quad S = \frac{1 - r^n}{1 - r}.$$

Check with $r = 0.5$, $n = 3$: $1 + 0.5 + 0.25 = 1.75$, and $\frac{1 - 0.125}{0.5} = 1.75$. ✓

If $|r| < 1$, then $r^n \to 0$ and the infinite sum is

:::formula geom-series | Geometric series
$$1 + r + r^2 + \cdots = \frac{1}{1 - r}.$$

*Derive it:* write $S = 1 + r + \dots + r^{n-1}$; subtracting $rS$ cancels everything except $1 - r^n$. Let $n \to \infty$ with $|r| < 1$.
:::

Apply it with $r = \phi^2$:

$$\gamma_0 = \sigma^2(1 + \phi^2 + \phi^4 + \cdots) = \sigma^2\sum_{j=0}^{\infty}(\phi^2)^j = \frac{\sigma^2}{1 - \phi^2}.$$

The squared weights are $(\phi^j)^2 = (\phi^2)^j$: a geometric series with ratio $\phi^2$, which is below 1 when $|\phi| < 1$.

And with the finite version you also get the variance of an AR(1) that **started** at a fixed $Y_0$. Unrolling $t$ steps back to the start,

$$Y_t = \phi^tY_0 + e_t + \phi e_{t-1} + \cdots + \phi^{t-1}e_1,$$

so

:::try Find $1 + 0.6 + 0.36 + \cdots$, the first three terms' sum, and $\sum_{j \ge 0}(0.6^2)^j$.
:::ans
**Step 1. Infinite sum:** $\frac{1}{1 - 0.6} = 2.5$.

**Step 2. First three terms:** $\frac{1 - 0.6^3}{1 - 0.6} = \frac{0.784}{0.4} = 1.96$ (check: $1 + 0.6 + 0.36 = 1.96$ ✓).

**Step 3. Squared ratio:** $\frac{1}{1 - 0.36} = 1.5625$. This is the AR(1) variance factor for $\phi = 0.6$.
:::
:::

:::formula ar1-var-finite | AR(1) variance t steps after a fixed start
$$\text{Var}(Y_t \mid Y_0) = \sigma^2\,\frac{1 - \phi^{2t}}{1 - \phi^2}.$$

*Derive it:* unroll to $t$ shocks with weights $1, \phi, \dots, \phi^{t-1}$ and add the squared weights with the finite geometric sum.
:::

The steps: the shocks $e_t, e_{t-1}, \dots, e_1$ have weights $1, \phi, \dots, \phi^{t-1}$; $Y_0$ is fixed, so it adds no variance. The squared weights $1, \phi^2, \dots, \phi^{2(t-1)}$ are $t$ terms of a geometric series with $r = \phi^2$, which sum to $\frac{1 - (\phi^2)^t}{1 - \phi^2}$.

For $\phi = 0.6$, $\sigma^2 = 1$ this is $1, 1.36, 1.4896, 1.5363, 1.5531$ for $t = 1, \dots, 5$: the same running sums as the table, climbing to the stationary value 1.5625. (The forecasting chapter reuses exactly this formula for the $l$-step forecast-error variance.)

:::try AR(1) with $\phi = 0.5$, $\sigma^2 = 1$, started at a fixed $Y_0$. Find $\text{Var}(Y_t \mid Y_0)$ for $t = 1, 2, 3$ and the limit.
:::ans
**Step 1.** $t = 1$: $\frac{1 - 0.25}{0.75} = 1$ (one shock).

**Step 2.** $t = 2$: $\frac{1 - 0.0625}{0.75} = 1.25$; $t = 3$: $\frac{1 - 0.015625}{0.75} = 1.3125$.

**Step 3. Limit:** $\frac{1}{0.75} = 1.333$. The variance climbs to the stationary value as old start-up effects fade.
:::
:::

## Where the Stationarity Condition Comes From

The leftover term is $\phi^nY_{t-n}$. Look at what $\phi^n$ does:

| $\phi$ | $\phi^{10}$ | What happens |
|---|---|---|
| 0.6 | 0.006 | leftover fades: a valid MA(∞), stationary |
| 1 | 1 | nothing fades: random walk |
| 1.03 | 1.34 (and 19.2 at $n = 100$) | old values **grow**: explosive |

The unrolled sum makes sense **only if $|\phi| < 1$**. That is the stationarity condition, and it is also the condition $|r| < 1$ for the geometric series to converge. In backshift notation ($BY_t = Y_{t-1}$, treated like a number), the same calculation reads

$$Y_t = \frac{1}{1 - \phi B}\,e_t = (1 + \phi B + \phi^2B^2 + \cdots)\,e_t,$$

which is the geometric series in $B$. The root of $1 - \phi z = 0$ is $z = 1/\phi$, so $|\phi| < 1$ is the same as "the root lies outside the unit circle". The full roots test is in [The Backshift Operator](/04_1_backshift_roots).

## The Random Walk, Unrolled

With $\phi = 1$, $Y_t = Y_{t-1} + e_t$ and $Y_0 = 0$. Unroll all the way to the start:

$$Y_t = e_1 + e_2 + \cdots + e_t.$$

Every weight is 1; nothing shrinks. Then by bookkeeping:

- $\text{Var}(Y_t) = t\sigma^2$, which grows: **not stationary**.
- $Y_{t+k}$ contains $e_1, \dots, e_t$ too, so $\text{Cov}(Y_t, Y_{t+k}) = t\sigma^2$ and $\text{Corr}(Y_t, Y_{t+k}) = \sqrt{t/(t+k)}$.

With a drift, $Y_t = \delta + Y_{t-1} + e_t$, unrolling gives $Y_t = Y_0 + \delta t + (e_1 + \cdots + e_t)$: a straight-line trend plus a random walk. Details are in [AR(1) and the Random Walk](/03_6_ar1_random_walk).

## The Same Move, Later in the Course

**Half-life of a shock.** In an AR(1), a shock's effect after $k$ periods is $\phi^k$ (its $\psi_k$ weight). The half-life is the $k$ with $\phi^k = 0.5$:

:::formula ar1-half-life | Half-life of a shock in AR(1)
$$k = \frac{\ln 0.5}{\ln\phi}.$$

*Derive it:* a shock's effect after $k$ steps is $\phi^k$; set $\phi^k = 0.5$ and take logs.
:::

The steps: start from $\phi^k = 0.5$, take natural logs of both sides, $k\ln\phi = \ln 0.5$ (since $\ln(a^k) = k\ln a$), and divide by $\ln\phi$.

With $\phi = 0.8$: $k = \dfrac{\ln 0.5}{\ln 0.8} = \dfrac{-0.693}{-0.223} = 3.1$ periods. With $\phi = 0.9$: $\dfrac{-0.693}{-0.105} = 6.6$. After 10 periods with $\phi = 0.8$, $0.8^{10} = 0.107$ of the shock remains.

**Exponential smoothing.** $S_t = \alpha y_t + (1 - \alpha)S_{t-1}$ unrolls to

$$S_t = \alpha y_t + \alpha(1 - \alpha)y_{t-1} + \alpha(1 - \alpha)^2y_{t-2} + \cdots,$$

so the weight on $y_{t-j}$ is $\alpha(1 - \alpha)^j$. They add to 1: factor out $\alpha$ and use the geometric series with $r = 1 - \alpha$,

$$\alpha\big(1 + (1-\alpha) + (1-\alpha)^2 + \cdots\big) = \alpha \cdot \frac{1}{1 - (1-\alpha)} = \alpha \cdot \frac{1}{\alpha} = 1.$$

With $\alpha = 0.3$: $0.3, 0.21, 0.147, 0.103, \dots$

:::note
Slide correction (forecasting lecture). The final line of the unrolled smoothing formula on the slides starts the sum at $j = 1$ and writes the last term as $\alpha(1 - \alpha)^{t-1}y_t$. The correct version starts at $j = 0$ (weight $\alpha$ on $y_t$), its last data term is $\alpha(1 - \alpha)^{t-1}y_1$, and the starting value keeps weight $(1 - \alpha)^t$. The corrected slides say the same.
:::

**Error correction.** If a fraction $\alpha$ of a gap closes each period, the gap after $k$ periods is $(1 - \alpha)^k$ of the original, and the half-life is $\ln 0.5/\ln(1 - \alpha)$. With $\alpha = 0.2$ a gap of 10 shrinks $10, 8, 6.4, 5.12, \dots$, half-life 3.1 periods.

:::try Find the half-life of a shock for $\phi = 0.9$ and for $\phi = 0.5$.
:::ans
**Step 1.** $\phi = 0.9$: $k = \frac{\ln 0.5}{\ln 0.9} = \frac{-0.693}{-0.105} = 6.58$ steps.

**Step 2.** $\phi = 0.5$: $k = \frac{\ln 0.5}{\ln 0.5} = 1$ step.

**Step 3. Check** $\phi = 0.9$: $0.9^6 = 0.53$ and $0.9^7 = 0.48$, so half the effect is gone between steps 6 and 7 ✓.
:::
:::

## How to Write It in the Exam

1. **Write** the recursion and substitute it into itself two or three times, showing the pattern.
2. **Generalise**: $Y_t = \sum_{j=0}^{n-1}\phi^je_{t-j} + \phi^nY_{t-n}$.
3. **Justify** the limit: "since $|\phi| < 1$, $\phi^nY_{t-n} \to 0$" (for a stationary $Y$ with finite variance).
4. **Sum** with the geometric series, naming it: "$\sum_{j \ge 0}\phi^{2j} = \frac{1}{1-\phi^2}$ since $|\phi| < 1$."
5. **Interpret** in one sentence: "shocks fade geometrically" or, for $\phi = 1$, "every shock is permanent".

:::key
- Unrolling turns "today = fraction × yesterday + new" into a sum with geometric weights.
- AR(1) $= \sum_j\phi^je_{t-j}$, an MA(∞), valid only if $|\phi| < 1$: that is the stationarity condition.
- Geometric series: $\sum_{j=0}^{n-1}r^j = \frac{1-r^n}{1-r}$; $\sum_{j \ge 0}r^j = \frac{1}{1-r}$ for $|r| < 1$.
- Random walk unrolls to $e_1 + \cdots + e_t$: no fading, variance $t\sigma^2$.
- Same move: half-life $\ln 0.5/\ln\phi$, smoothing weights $\alpha(1-\alpha)^j$, error-correction decay.
:::

:::mistakes
- Using $\frac{1}{1-\phi}$ instead of $\frac{1}{1-\phi^2}$ for the variance. The variance sums **squared** weights, so $r = \phi^2$.
- Dropping the leftover term $\phi^nY_{t-n}$ without saying why. The reason ($|\phi| < 1$) is the stationarity condition itself.
- Writing the infinite geometric sum for $|r| \ge 1$. At $\phi = 1$ there is no finite sum: use the finite version from a starting point.
- Starting the smoothing weights at $j = 1$ (the slide typo). The newest observation gets weight $\alpha$.
:::

:::exam
- "Express the AR(1) as an MA(∞) and hence find its variance."
- "Explain why $|\phi| < 1$ is needed for stationarity."
- "For the random walk, show $\text{Var}(Y_t) = t\sigma^2$" (unroll, then bookkeeping).
- "Show that the weights of exponential smoothing decline geometrically and sum to 1."
- "Find the half-life of a shock when $\phi = 0.8$."
:::

:::def
**Unrolling** a first-order recursion $Y_t = \phi Y_{t-1} + e_t$ means substituting it repeatedly to obtain $Y_t = \sum_{j=0}^{n-1}\phi^je_{t-j} + \phi^nY_{t-n}$. If $|\phi| < 1$ the remainder vanishes and $Y_t = \sum_{j=0}^{\infty}\phi^je_{t-j}$, with $\text{Var}(Y_t) = \sigma^2/(1-\phi^2)$ by the geometric series $\sum_{j\ge0}r^j = 1/(1-r)$, $|r| < 1$.
:::

## Quick Check

:::q Q1 · Unroll $Y_t = 2 + 0.5Y_{t-1} + e_t$. What are the ψ-weights, and what does the constant add up to?
:::ans
**Step 1. Substitute twice:**
$$\begin{aligned} Y_t &= 2 + e_t + 0.5Y_{t-1} \\ &= 2 + e_t + 0.5(2 + e_{t-1} + 0.5Y_{t-2}) = 2 + 0.5(2) + e_t + 0.5e_{t-1} + 0.25Y_{t-2} \\ &= 2 + 0.5(2) + 0.25(2) + e_t + 0.5e_{t-1} + 0.25e_{t-2} + 0.125Y_{t-3} \end{aligned}$$

**Step 2. The pattern:** each step adds another $2 \times 0.5^j$ to the constant and another $0.5^je_{t-j}$; the leftover $0.5^nY_{t-n} \to 0$ because $|0.5| < 1$.

**Step 3. ψ-weights:** $\psi_j = 0.5^j$, that is $1, 0.5, 0.25, 0.125, \dots$

**Step 4. The constant** is a geometric series with $r = 0.5$:
$$2(1 + 0.5 + 0.25 + \cdots) = 2 \times \frac{1}{1 - 0.5} = 4.$$
Taking $E$ of the unrolled form, every shock has mean 0, so $E(Y_t) = 4$: the mean $\mu = c/(1 - \phi)$.

**Step 5. Variance** (squared weights, $r = 0.25$): $\sigma^2(1 + 0.25 + 0.0625 + \cdots) = \dfrac{\sigma^2}{1 - 0.25} = \dfrac43\sigma^2$.

**Answer:** $\boxed{\psi_j = 0.5^j,\; \mu = 4,\; \gamma_0 = \tfrac43\sigma^2}$.
:::
:::

:::q Q2 · Exponential smoothing with $\alpha = 0.2$. What weight does $y_{t-3}$ get?
:::ans
**Step 1. The weight formula:** after unrolling, $y_{t-j}$ gets $\alpha(1 - \alpha)^j$, counting $j = 0$ for $y_t$.

**Step 2. List the first four:**

| $j$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $0.2 \times 0.8^j$ | 0.2 | 0.16 | 0.128 | 0.1024 |

**Answer:** $\boxed{0.1024}$ for $y_{t-3}$ ($j = 3$).
:::
:::

:::q Q3 · $Y_t = 0.9Y_{t-1} + e_t$ with $\sigma^2 = 1$ starts from the fixed value $Y_0 = 5$. Unroll it to find $E(Y_3)$ and $\text{Var}(Y_3)$. What is the half-life of a shock?
:::ans
**Step 1. Unroll three times:** $Y_3 = e_3 + 0.9e_2 + 0.81e_1 + 0.729Y_0$.

**Step 2. Mean:** shocks have mean 0 and $Y_0 = 5$ is fixed, so $E(Y_3) = 0.729 \times 5 = 3.645$. The start fades by $0.9$ each step.

**Step 3. Variance:** the fixed $Y_0$ adds none; the shocks are uncorrelated, so $\text{Var}(Y_3) = 1 + 0.81 + 0.6561 = 2.466$. (Finite geometric sum: $\frac{1 - 0.9^6}{1 - 0.81} = 2.466$ ✓.)

**Step 4. Half-life:** $k = \frac{\ln 0.5}{\ln 0.9} = 6.58$ steps.
:::
:::
