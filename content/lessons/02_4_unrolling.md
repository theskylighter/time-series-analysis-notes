**A recursion like "today = a fraction of yesterday + something new" can be unrolled: substitute it into itself again and again until it becomes a sum in which older inputs carry higher powers of the fraction.** Add the geometric series and you have the AR(1) as an MA(∞), the stationarity condition $|\phi| < 1$, the random walk as a sum of shocks, and (later) exponential smoothing weights and half-lives.

## The Problem: The Model Refers to Itself

The AR(1) $Y_t = \phi Y_{t-1} + e_t$ defines today in terms of yesterday. That is a fine description, but it blocks two things you want to do:

- [Shock bookkeeping](/02_2_shock_bookkeeping) needs $Y_t$ written as a list of shocks, and here the shocks are hidden inside $Y_{t-1}$.
- You can't see *why* $|\phi| < 1$ is the stationarity condition, or what goes wrong at $\phi = 1$, from the one-line recursion.

The same shape appears again and again in the course: exponential smoothing $S_t = \alpha y_t + (1 - \alpha)S_{t-1}$, error correction, forecast errors. One move handles all of them.

## The Idea: Substitute, Substitute, Substitute

Replace $Y_{t-1}$ by its own formula, then $Y_{t-2}$, and so on. Each substitution pushes the old value one step further back and multiplies it by one more $\phi$. What you collect is a sum of shocks with **geometric weights** $1, \phi, \phi^2, \dots$, plus a leftover term $\phi^n Y_{t-n}$ that either fades away or does not.

:::analogy
A photocopy of a photocopy. Each copy keeps 60% of the contrast of the one before and adds a little new smudge. Today's copy contains today's smudge at full strength, yesterday's smudge at 60%, the day before's at 36%, and the original page at $0.6^n$, which after a few dozen copies is invisible. If the copier kept 100% of the contrast, nothing would ever fade: every smudge ever added would still be there.
:::

## Discover It with Small Numbers

Take $Y_t = 0.6Y_{t-1} + e_t$ and substitute three times:

$$Y_t = e_t + 0.6Y_{t-1}$$

$$= e_t + 0.6(e_{t-1} + 0.6Y_{t-2}) = e_t + 0.6e_{t-1} + 0.36Y_{t-2}$$

$$= e_t + 0.6e_{t-1} + 0.36e_{t-2} + 0.216Y_{t-3}.$$

After $n$ steps the leftover is $0.6^n Y_{t-n}$. With $n = 10$ its weight is $0.6^{10} = 0.006$; with $n = 20$ it is $0.00004$. It fades to nothing, so

$$Y_t = e_t + 0.6e_{t-1} + 0.36e_{t-2} + 0.216e_{t-3} + 0.1296e_{t-4} + \cdots$$

The AR(1) is secretly an **MA(∞)** with weights $\psi_j = 0.6^j$. Now shock bookkeeping applies: the variance is $\sigma^2$ times the sum of squared weights,

$$\gamma_0 = \sigma^2(1 + 0.36 + 0.36^2 + 0.36^3 + \cdots).$$

Add the terms one at a time (with $\sigma^2 = 1$):

| Terms added | 1 | 2 | 3 | 4 | 5 | 6 | all |
|---|---|---|---|---|---|---|---|
| Running sum | 1 | 1.36 | 1.4896 | 1.5363 | 1.5531 | 1.5591 | 1.5625 |

The sum settles at $1.5625 = 1/(1 - 0.36)$. That limit is the geometric series.

## The Geometric Series: The Only Sum You Need

Let $S = 1 + r + r^2 + \cdots + r^{n-1}$. Multiply by $r$ and subtract: almost everything cancels.

$$S - rS = 1 - r^n \quad\Rightarrow\quad S = \frac{1 - r^n}{1 - r}.$$

If $|r| < 1$, then $r^n \to 0$ and the infinite sum is

:::formula geom-series | Geometric series
$$1 + r + r^2 + \cdots = \frac{1}{1 - r}.$$

*Derive it:* write $S = 1 + r + \dots + r^{n-1}$; subtracting $rS$ cancels everything except $1 - r^n$. Let $n \to \infty$ with $|r| < 1$.
:::

Apply it with $r = \phi^2$:

$$\gamma_0 = \sigma^2\sum_{j=0}^{\infty}\phi^{2j} = \frac{\sigma^2}{1 - \phi^2}.$$

And with the finite version you also get the variance of an AR(1) that **started** at a fixed $Y_0$. Unrolling $t$ steps back to the start,

$$Y_t = \phi^tY_0 + e_t + \phi e_{t-1} + \cdots + \phi^{t-1}e_1,$$

so

:::formula ar1-var-finite | AR(1) variance t steps after a fixed start
$$\text{Var}(Y_t \mid Y_0) = \sigma^2\,\frac{1 - \phi^{2t}}{1 - \phi^2}.$$

*Derive it:* unroll to $t$ shocks with weights $1, \phi, \dots, \phi^{t-1}$ and add the squared weights with the finite geometric sum.
:::

For $\phi = 0.6$, $\sigma^2 = 1$ this is $1, 1.36, 1.4896, 1.5363, 1.5531$ for $t = 1, \dots, 5$: the same running sums as the table, climbing to the stationary value 1.5625. (The forecasting chapter reuses exactly this formula for the $l$-step forecast-error variance.)

## Where the Stationarity Condition Comes From

The leftover term is $\phi^nY_{t-n}$. Look at what $\phi^n$ does:

| $\phi$ | $\phi^{10}$ | What happens |
|---|---|---|
| 0.6 | 0.006 | leftover fades: a valid MA(∞), stationary |
| 1 | 1 | nothing fades: random walk |
| 1.03 | 1.34 (and 19.2 at $n = 100$) | old values **grow**: explosive |

The unrolled sum makes sense **only if $|\phi| < 1$**. That is the stationarity condition, and it is also the condition $|r| < 1$ for the geometric series to converge. In backshift notation ($BY_t = Y_{t-1}$, treated like a number), the same calculation reads

$$Y_t = \frac{1}{1 - \phi B}\,e_t = (1 + \phi B + \phi^2B^2 + \cdots)\,e_t,$$

which is the geometric series in $B$. The root of $1 - \phi z = 0$ is $z = 1/\phi$, so $|\phi| < 1$ is the same as "the root lies outside the unit circle". The full roots test is in [The Backshift Operator](/04_3_backshift_roots).

## The Random Walk, Unrolled

With $\phi = 1$, $Y_t = Y_{t-1} + e_t$ and $Y_0 = 0$. Unroll all the way to the start:

$$Y_t = e_1 + e_2 + \cdots + e_t.$$

Every weight is 1; nothing shrinks. Then by bookkeeping:

- $\text{Var}(Y_t) = t\sigma^2$, which grows: **not stationary**.
- $Y_{t+k}$ contains $e_1, \dots, e_t$ too, so $\text{Cov}(Y_t, Y_{t+k}) = t\sigma^2$ and $\text{Corr}(Y_t, Y_{t+k}) = \sqrt{t/(t+k)}$.

With a drift, $Y_t = \delta + Y_{t-1} + e_t$, unrolling gives $Y_t = Y_0 + \delta t + (e_1 + \cdots + e_t)$: a straight-line trend plus a random walk. Details are in [AR(1) and the Random Walk](/04_2_ar1_random_walk).

## The Same Move, Later in the Course

**Half-life of a shock.** In an AR(1), a shock's effect after $k$ periods is $\phi^k$ (its $\psi_k$ weight). The half-life is the $k$ with $\phi^k = 0.5$:

:::formula ar1-half-life | Half-life of a shock in AR(1)
$$k = \frac{\ln 0.5}{\ln\phi}.$$

*Derive it:* a shock's effect after $k$ steps is $\phi^k$; set $\phi^k = 0.5$ and take logs.
:::

$\phi = 0.8$ gives 3.1 periods; $\phi = 0.9$ gives 6.6. After 10 periods with $\phi = 0.8$, $0.8^{10} = 0.107$ of the shock remains.

**Exponential smoothing.** $S_t = \alpha y_t + (1 - \alpha)S_{t-1}$ unrolls to

$$S_t = \alpha y_t + \alpha(1 - \alpha)y_{t-1} + \alpha(1 - \alpha)^2y_{t-2} + \cdots,$$

so the weight on $y_{t-j}$ is $\alpha(1 - \alpha)^j$, and the weights add to $\alpha \cdot \frac{1}{1 - (1-\alpha)} = 1$. With $\alpha = 0.3$: $0.3, 0.21, 0.147, 0.103, \dots$

:::note
Slide correction (forecasting lecture). The final line of the unrolled smoothing formula on the slides starts the sum at $j = 1$ and writes the last term as $\alpha(1 - \alpha)^{t-1}y_t$. The correct version starts at $j = 0$ (weight $\alpha$ on $y_t$), its last data term is $\alpha(1 - \alpha)^{t-1}y_1$, and the starting value keeps weight $(1 - \alpha)^t$. The corrected slides say the same.
:::

**Error correction.** If a fraction $\alpha$ of a gap closes each period, the gap after $k$ periods is $(1 - \alpha)^k$ of the original, and the half-life is $\ln 0.5/\ln(1 - \alpha)$. With $\alpha = 0.2$ a gap of 10 shrinks $10, 8, 6.4, 5.12, \dots$, half-life 3.1 periods.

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
$Y_t = 2(1 + 0.5 + 0.25 + \cdots) + e_t + 0.5e_{t-1} + 0.25e_{t-2} + \cdots$. The ψ-weights are $0.5^j$. The constants form a geometric series: $2 \cdot \frac{1}{1 - 0.5} = 4$, which is the mean $\mu = c/(1-\phi)$. Variance: $\sigma^2/(1 - 0.25) = \frac43\sigma^2$.
:::
:::

:::q Q2 · Exponential smoothing with $\alpha = 0.2$. What weight does $y_{t-3}$ get?
:::ans
$\alpha(1-\alpha)^3 = 0.2 \times 0.8^3 = 0.1024$. (Counting from $j = 0$ for $y_t$, which gets $0.2$.)
:::
:::

:::q Q3 · An error-correction model closes 25% of the gap each period. Find the half-life and the fraction left after 4 periods.
:::ans
The gap shrinks by a factor $0.75$ per period. Half-life $= \ln 0.5/\ln 0.75 = 2.41$ periods. After 4 periods $0.75^4 = 0.316$, about 32% of the gap remains.
:::
:::
