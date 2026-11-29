**The variance $\text{Var}(X) = E[(X - \mu)^2]$ measures how far a random quantity typically lands from its mean.** Constants do not change it, scaling by $a$ multiplies it by $a^2$, and the variance of a sum has an extra cross term, the covariance, which is zero for unrelated variables.

*You need:* [0.1 Expectation](/00_1_expectation): $E(X) = \sum x\,p(x)$ and the four rules.

## The Problem: Same Average, Very Different Risk

Two games, each played once:

- **Game A** pays 4, 5 or 6, each with probability $\frac13$.
- **Game B** pays 1, 5 or 9, each with probability $\frac13$.

Both have the same mean: $E(A) = \frac{4+5+6}{3} = 5$ and $E(B) = \frac{1+5+9}{3} = 5$. Yet B is clearly riskier: you might get 1. The mean cannot see this. You need a second number that measures **spread**.

<<SVG:spread_two_games>>

## The Idea: The Average Squared Distance from the Mean

Measure how far each outcome is from the mean, $X - \mu$ (its **deviation**), then average.

**Why not just average the deviations?** Try it for game B: the deviations are $-4, 0, +4$, and their average is $0$. That is always the case:

$$E(X - \mu) = E(X) - \mu = \mu - \mu = 0 \qquad \text{(Rule 2 from lesson 0.1)}$$

Positive and negative deviations cancel. To stop the cancelling, **square** them first (squares are never negative), then average:

:::formula var-def | Variance
$$\text{Var}(X) = E\big[(X - \mu)^2\big], \qquad \mu = E(X)$$

*Meaning:* the average squared distance from the mean. Its square root, $\text{sd}(X) = \sqrt{\text{Var}(X)}$, is back in the original units.
:::

## Discover It with Small Numbers

**Game A** ($\mu = 5$):

| $x$ | $p(x)$ | deviation $x - 5$ | squared $(x-5)^2$ | $(x-5)^2 \, p(x)$ |
|---|---|---|---|---|
| 4 | $\frac13$ | $-1$ | 1 | $\frac13$ |
| 5 | $\frac13$ | 0 | 0 | 0 |
| 6 | $\frac13$ | $+1$ | 1 | $\frac13$ |

$$\text{Var}(A) = \tfrac13 + 0 + \tfrac13 = \tfrac23 \approx 0.667, \qquad \text{sd}(A) = \sqrt{0.667} = 0.816$$

**Game B** ($\mu = 5$):

| $x$ | $p(x)$ | deviation $x - 5$ | squared $(x-5)^2$ | $(x-5)^2 \, p(x)$ |
|---|---|---|---|---|
| 1 | $\frac13$ | $-4$ | 16 | $\frac{16}{3}$ |
| 5 | $\frac13$ | 0 | 0 | 0 |
| 9 | $\frac13$ | $+4$ | 16 | $\frac{16}{3}$ |

$$\text{Var}(B) = \tfrac{16}{3} + 0 + \tfrac{16}{3} = \tfrac{32}{3} \approx 10.67, \qquad \text{sd}(B) = \sqrt{10.67} = 3.27$$

B's deviations are 4 times larger, so its variance is $4^2 = 16$ times larger: $\frac{32}{3} = 16 \times \frac23$. Remember this; it is Rule 3 below.

**A fair die** ($\mu = 3.5$):

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $x - 3.5$ | $-2.5$ | $-1.5$ | $-0.5$ | $0.5$ | $1.5$ | $2.5$ |
| $(x - 3.5)^2$ | 6.25 | 2.25 | 0.25 | 0.25 | 2.25 | 6.25 |

$$\text{Var}(X) = \frac{6.25 + 2.25 + 0.25 + 0.25 + 2.25 + 6.25}{6} = \frac{17.5}{6} = \frac{35}{12} \approx 2.917$$

## The Shortcut Formula

Computing every deviation is slow. There is a faster route:

:::formula var-shortcut | Variance shortcut
$$\text{Var}(X) = E(X^2) - [E(X)]^2$$

*Derive it:* expand $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$, then take $E$ term by term: $E(X^2) - 2\mu\cdot\mu + \mu^2 = E(X^2) - \mu^2$.
:::

**Derivation, step by step.** $\mu = E(X)$ is a fixed number.

$$\begin{aligned} \text{Var}(X) &= E\big[(X - \mu)^2\big] && \text{definition} \\ &= E\big[X^2 - 2\mu X + \mu^2\big] && (a - b)^2 = a^2 - 2ab + b^2 \\ &= E(X^2) - 2\mu E(X) + \mu^2 && \text{rules of } E\text{; } \mu \text{ is a constant} \\ &= E(X^2) - 2\mu\cdot\mu + \mu^2 && E(X) = \mu \\ &= E(X^2) - \mu^2 \end{aligned}$$

**Check with the die.** From lesson 0.1, $E(X^2) = \frac{91}{6}$ and $E(X) = 3.5$:

$$\text{Var}(X) = \frac{91}{6} - 3.5^2 = 15.167 - 12.25 = 2.917$$

The same $\frac{35}{12}$ as the table. So $\text{Var}(X)$ is exactly the gap between $E(X^2)$ and $[E(X)]^2$ that we saw in lesson 0.1. Since a variance is never negative, $E(X^2) \geq [E(X)]^2$ always.

:::try $X$ is 0, 1 or 2 with probabilities $0.25$, $0.5$, $0.25$. Find $\text{Var}(X)$ with the shortcut.
:::ans
**Step 1.** $E(X) = 0(0.25) + 1(0.5) + 2(0.25) = 1$.

**Step 2.** $E(X^2) = 0(0.25) + 1(0.5) + 4(0.25) = 1.5$.

**Step 3.** $\text{Var}(X) = 1.5 - 1^2 = 0.5$.
:::
:::

## The Rules of Variance

### Rule 1: A constant has no spread

$\text{Var}(c) = 0$. It never moves from its mean.

### Rule 2: Shifting does not change the spread

$\text{Var}(X + b) = \text{Var}(X)$. Adding 10 to every outcome moves the mean by 10 too, so every deviation stays the same.

**Step by step:** $E(X + b) = \mu + b$, so the deviation is $(X + b) - (\mu + b) = X - \mu$. Same deviations, same variance.

### Rule 3: Scaling multiplies the variance by the square

:::formula var-scale | Variance of aX + b
$$\text{Var}(aX + b) = a^2\,\text{Var}(X)$$

*Derive it:* the deviation of $aX + b$ is $a(X - \mu)$; squaring gives $a^2(X - \mu)^2$; take $E$ and pull out $a^2$. The $b$ drops out (Rule 2).
:::

**Derivation.**

$$\begin{aligned} \text{Var}(aX + b) &= E\big[\big((aX + b) - (a\mu + b)\big)^2\big] && E(aX+b) = a\mu + b \\ &= E\big[(a(X - \mu))^2\big] && \text{the } b\text{'s cancel} \\ &= E\big[a^2 (X - \mu)^2\big] = a^2\,E\big[(X-\mu)^2\big] && a^2 \text{ is a constant} \\ &= a^2\,\text{Var}(X) \end{aligned}$$

**Check with the die.** $W = 2X + 1$ takes values $3, 5, 7, 9, 11, 13$ with mean 8. Deviations: $-5, -3, -1, 1, 3, 5$. Squares: $25, 9, 1, 1, 9, 25$, which add to 70.

$$\text{Var}(W) = \frac{70}{6} = 11.67, \qquad a^2\,\text{Var}(X) = 4 \times \frac{35}{12} = \frac{35}{3} = 11.67 \;\checkmark$$

Note $\text{Var}(-X) = (-1)^2\,\text{Var}(X) = \text{Var}(X)$. Flipping the sign does not change the spread.

:::try With $\text{Var}(X) = 0.5$, find $\text{Var}(3X + 7)$ and $\text{Var}(-X)$.
:::ans
**Step 1.** $\text{Var}(3X + 7) = 3^2 \times 0.5 = 4.5$. The $+7$ shifts every value equally, so it adds no spread.

**Step 2.** $\text{Var}(-X) = (-1)^2 \times 0.5 = 0.5$.

**Step 3.** Flipping the sign mirrors the values but keeps the spread: variances are never negative.
:::
:::

### Rule 4: The variance of a sum has a cross term

$$\begin{aligned} \text{Var}(X + Y) &= E\big[\big((X + Y) - (\mu_X + \mu_Y)\big)^2\big] && \text{definition} \\ &= E\big[\big((X - \mu_X) + (Y - \mu_Y)\big)^2\big] && \text{regroup} \\ &= E\big[(X - \mu_X)^2 + (Y - \mu_Y)^2 + 2(X - \mu_X)(Y - \mu_Y)\big] && (a+b)^2 = a^2 + b^2 + 2ab \\ &= \text{Var}(X) + \text{Var}(Y) + 2\,E\big[(X - \mu_X)(Y - \mu_Y)\big] && \text{split } E \end{aligned}$$

The last expectation is called the **covariance** of $X$ and $Y$, written $\text{Cov}(X, Y)$. It measures whether $X$ and $Y$ tend to be above their means together. [Lesson 0.3](/00_3_covariance) is all about it. For now one fact: **if $X$ and $Y$ are independent, $\text{Cov}(X, Y) = 0$.**

:::formula var-sum | Variance of a sum
$$\text{Var}(X \pm Y) = \text{Var}(X) + \text{Var}(Y) \pm 2\,\text{Cov}(X, Y)$$

*Derive it:* expand $\big((X-\mu_X) \pm (Y-\mu_Y)\big)^2$ and take $E$. If $X$ and $Y$ are uncorrelated, $\text{Cov} = 0$ and the variances simply add, for a sum **and** for a difference.
:::

**Check with two independent dice.** $S = X + Y$. The rule says $\text{Var}(S) = \frac{35}{12} + \frac{35}{12} + 0 = \frac{35}{6} \approx 5.83$. Check with the shortcut, using the counts of each sum out of 36:

| $s$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 |
| $s^2 \times$ count | 4 | 18 | 48 | 100 | 180 | 294 | 320 | 324 | 300 | 242 | 144 |

$$E(S^2) = \frac{1974}{36} = 54.83, \qquad \text{Var}(S) = 54.83 - 7^2 = 5.83 \;\checkmark$$

**A difference adds variance too.** $\text{Var}(X - Y) = \frac{35}{12} + \frac{35}{12} - 0 = \frac{35}{6}$, not $0$. Subtracting an independent noisy quantity makes the result **more** uncertain, not less.

Putting Rules 3 and 4 together for constants $a, b$:

$$\text{Var}(aX + bY) = a^2\,\text{Var}(X) + b^2\,\text{Var}(Y) + 2ab\,\text{Cov}(X, Y)$$

:::try $\text{Var}(X) = 4$, $\text{Var}(Y) = 1$, $\text{Cov}(X, Y) = -1$. Find $\text{Var}(X + Y)$ and $\text{Var}(X - Y)$.
:::ans
**Step 1.** $\text{Var}(X + Y) = 4 + 1 + 2(-1) = 3$.

**Step 2.** $\text{Var}(X - Y) = 4 + 1 - 2(-1) = 7$.

**Step 3.** Negative covariance: the two partly cancel in a sum and reinforce in a difference.
:::
:::

## Using the Rules on a Time Series

Shocks $e_t$ have $\text{Var}(e_t) = \sigma^2$, and two shocks at different times are uncorrelated: $\text{Cov}(e_t, e_s) = 0$ for $t \neq s$. (Lesson [0.4](/00_4_white_noise) makes this precise.)

**Example A.** $Y_t = e_t + 0.8e_{t-1}$. Find $\text{Var}(Y_t)$.

$$\begin{aligned} \text{Var}(Y_t) &= \text{Var}(e_t) + \text{Var}(0.8e_{t-1}) + 2\,\text{Cov}(e_t, 0.8e_{t-1}) && \text{Rule 4} \\ &= \sigma^2 + 0.8^2\,\sigma^2 + 2(0.8)\,\text{Cov}(e_t, e_{t-1}) && \text{Rule 3; constants out of Cov} \\ &= \sigma^2 + 0.64\sigma^2 + 2(0.8)(0) && \text{different times: Cov} = 0 \\ &= 1.64\,\sigma^2 \end{aligned}$$

**Example B.** $Y_t = 2 + 0.5t + e_t$. At a fixed time, $2 + 0.5t$ is a constant, so by Rule 2

$$\text{Var}(Y_t) = \text{Var}(e_t) = \sigma^2.$$

The trend moves the mean, not the spread.

**Example C.** $Y_t = t\,e_t$. At a fixed time, $t$ is a constant multiplier, so by Rule 3

$$\text{Var}(Y_t) = t^2\,\text{Var}(e_t) = t^2\sigma^2.$$

At $t = 1, 2, 3$ that is $\sigma^2, 4\sigma^2, 9\sigma^2$: the spread grows with time.

:::key
- $\text{Var}(X) = E[(X - \mu)^2] = E(X^2) - \mu^2$. The standard deviation is its square root.
- $\text{Var}(c) = 0$; $\text{Var}(aX + b) = a^2\,\text{Var}(X)$: shifts vanish, scales get **squared**.
- $\text{Var}(X \pm Y) = \text{Var}(X) + \text{Var}(Y) \pm 2\,\text{Cov}(X, Y)$.
- Uncorrelated: variances add, for sums **and** differences.
- In a time series, anything that depends only on $t$ is a constant at a fixed time.
:::

:::mistakes
- $\text{Var}(3X) = 3\,\text{Var}(X)$. Wrong: it is $9\,\text{Var}(X)$.
- $\text{Var}(X - Y) = \text{Var}(X) - \text{Var}(Y)$. Wrong: for uncorrelated variables it is $\text{Var}(X) + \text{Var}(Y)$.
- Forgetting the $2\,\text{Cov}$ term when the variables are related.
- $\text{Var}(X + 5) = \text{Var}(X) + 5$. Wrong: adding a constant changes nothing.
:::

:::exam
"Find $\text{Var}(Y_t)$" is step 2 of every stationarity check ([lesson 1.3](/01_3_stationarity)). Write the expansion with the cross terms visible, then say **why** each cross term is zero ("$e_t$ and $e_{t-1}$ are at different times, so uncorrelated"). That sentence earns the marks.
:::

## Quick Check

:::q Q1 · $X$ takes values 0, 1, 2 with probabilities 0.5, 0.3, 0.2. Find $\text{Var}(X)$ two ways.
:::ans
**Given:** from lesson 0.1, $E(X) = 0.7$ and $E(X^2) = 1.1$.

**Way 1. Shortcut:**
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = 1.1 - 0.7^2 = 1.1 - 0.49 = 0.61$$

**Way 2. Definition** (deviations from $0.7$):

| $x$ | $p$ | $x - 0.7$ | $(x - 0.7)^2$ | $\times p$ |
|---|---|---|---|---|
| 0 | 0.5 | $-0.7$ | 0.49 | 0.245 |
| 1 | 0.3 | 0.3 | 0.09 | 0.027 |
| 2 | 0.2 | 1.3 | 1.69 | 0.338 |

$$\text{Var}(X) = 0.245 + 0.027 + 0.338 = 0.61$$

**Answer:** $\boxed{0.61}$ both ways.
:::
:::

:::q Q2 · $\text{Var}(X) = 4$, $\text{Var}(Y) = 9$, and $X, Y$ are independent. Find $\text{Var}(2X - 3Y + 7)$.
:::ans
**Step 1. Drop the constant (Rule 2):** $\text{Var}(2X - 3Y + 7) = \text{Var}(2X - 3Y)$.

**Step 2. Expand (Rules 3 and 4) with $a = 2$, $b = -3$:**
$$\text{Var}(2X - 3Y) = 2^2\,\text{Var}(X) + (-3)^2\,\text{Var}(Y) + 2(2)(-3)\,\text{Cov}(X, Y)$$

**Step 3. Independent, so $\text{Cov}(X, Y) = 0$:**
$$= 4(4) + 9(9) + 0 = 16 + 81 = 97$$

**Answer:** $\boxed{97}$. The minus sign does not reduce the variance; $(-3)^2 = 9$.
:::
:::

:::q Q3 · Shocks have $\text{Var}(e_t) = 2$ and are uncorrelated across time. Find $\text{Var}(Y_t)$ for $Y_t = 4 + e_t - 0.6e_{t-1}$.
:::ans
**Step 1. Drop the constant 4 (Rule 2):** $\text{Var}(Y_t) = \text{Var}(e_t - 0.6e_{t-1})$.

**Step 2. Variance of a sum (Rule 4), constants squared (Rule 3):**
$$= \text{Var}(e_t) + (-0.6)^2\,\text{Var}(e_{t-1}) + 2(1)(-0.6)\,\text{Cov}(e_t, e_{t-1})$$

**Step 3. Different times, so $\text{Cov}(e_t, e_{t-1}) = 0$; and $\text{Var}(e_t) = \text{Var}(e_{t-1}) = 2$:**
$$= 2 + 0.36(2) + 0 = 2 + 0.72 = 2.72$$

**Answer:** $\boxed{\text{Var}(Y_t) = 2.72}$, the same for every $t$.
:::
:::

:::q Q4 · Why is $\text{Var}(Y_t)$ for $Y_t = 0.1t + e_t$ constant, while for $Y_t = 0.1t\,e_t$ it is not?
:::ans
**First process.** At a fixed $t$, $0.1t$ is an added constant. By Rule 2 it vanishes: $\text{Var}(0.1t + e_t) = \text{Var}(e_t) = \sigma^2$, constant.

**Second process.** At a fixed $t$, $0.1t$ is a multiplier. By Rule 3 it comes out squared: $\text{Var}(0.1t\,e_t) = (0.1t)^2\sigma^2 = 0.01t^2\sigma^2$, which grows with $t$.

**Answer:** an added term that depends on $t$ moves the **mean**; a multiplied term that depends on $t$ changes the **variance**.
:::
:::
