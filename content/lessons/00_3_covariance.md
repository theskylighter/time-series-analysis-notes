**Covariance measures whether two quantities move together: $\text{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$.** It expands like multiplying out brackets, every term with every term. Correlation divides it by both standard deviations, giving a unit-free number between $-1$ and $1$. Autocovariance, the central object of this course, is just the covariance of a series with itself at another time.

*You need:* [0.1 Expectation](/00_1_expectation) and [0.2 Variance](/00_2_variance), in particular $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\,\text{Cov}(X, Y)$.

## The Problem: Do Two Things Move Together?

Five students report hours studied and marks:

| Student | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Hours $x$ | 1 | 2 | 3 | 4 | 5 |
| Marks $y$ | 52 | 55 | 61 | 60 | 72 |

It looks like more hours go with more marks. How do you turn "they tend to go up together" into a number? And later: how do you say "today's value tends to be high when yesterday's was high"?

## The Idea: Multiply the Deviations

For each student, find how far each variable is from its own mean. Then multiply the two deviations:

- both above their means: $(+) \times (+) = +$
- both below: $(-) \times (-) = +$
- one above, one below: $(+) \times (-) = -$

If the variables move together, most products are positive. If they move in opposite directions, most are negative. If there is no relation, they cancel out. Average the products and you have the **covariance**.

<<SVG:cov_quadrants>>

## Discover It with Small Numbers

Means: $\bar x = \frac{1+2+3+4+5}{5} = 3$, $\quad\bar y = \frac{52+55+61+60+72}{5} = \frac{300}{5} = 60$.

| $x$ | $y$ | $x - 3$ | $y - 60$ | product | $(x-3)^2$ | $(y-60)^2$ |
|---|---|---|---|---|---|---|
| 1 | 52 | $-2$ | $-8$ | 16 | 4 | 64 |
| 2 | 55 | $-1$ | $-5$ | 5 | 1 | 25 |
| 3 | 61 | 0 | 1 | 0 | 0 | 1 |
| 4 | 60 | 1 | 0 | 0 | 1 | 0 |
| 5 | 72 | 2 | 12 | 24 | 4 | 144 |
| **sum** | | | | **45** | **10** | **234** |

Treat each student as one equally likely outcome (probability $\frac15$), so each "average" divides by 5:

- $\text{Cov}(x, y) = \frac{45}{5} = 9$. Positive: they move together.
- $\text{Var}(x) = \frac{10}{5} = 2$ and $\text{Var}(y) = \frac{234}{5} = 46.8$.

Is 9 big or small? You can't tell: if marks were out of 1000 instead of 100, the covariance would be 10 times larger with the same relationship. That is why we need correlation (below).

## The Definition and the Shortcut

:::formula cov-def | Covariance
$$\text{Cov}(X, Y) = E\big[(X - \mu_X)(Y - \mu_Y)\big] = E(XY) - \mu_X\mu_Y$$

*Derive it:* expand the product, $XY - \mu_Y X - \mu_X Y + \mu_X\mu_Y$, and take $E$ term by term: $E(XY) - \mu_Y\mu_X - \mu_X\mu_Y + \mu_X\mu_Y = E(XY) - \mu_X\mu_Y$.
:::

**The shortcut, step by step.**

$$\begin{aligned} \text{Cov}(X, Y) &= E\big[(X - \mu_X)(Y - \mu_Y)\big] && \text{definition} \\ &= E\big[XY - \mu_Y X - \mu_X Y + \mu_X\mu_Y\big] && \text{multiply out} \\ &= E(XY) - \mu_Y E(X) - \mu_X E(Y) + \mu_X\mu_Y && \text{rules of } E \\ &= E(XY) - \mu_Y\mu_X - \mu_X\mu_Y + \mu_X\mu_Y && E(X) = \mu_X,\; E(Y) = \mu_Y \\ &= E(XY) - \mu_X\mu_Y \end{aligned}$$

**Two facts that follow immediately:**

1. **Covariance with itself is the variance:** $\text{Cov}(X, X) = E[(X - \mu)^2] = \text{Var}(X)$.
2. **Independent means zero covariance:** if $X, Y$ are independent, $E(XY) = E(X)E(Y)$ (lesson 0.1, Rule 4), so $\text{Cov}(X, Y) = \mu_X\mu_Y - \mu_X\mu_Y = 0$.

:::try $(X, Y)$ is $(0, 0)$ with probability $0.5$, $(1, 1)$ with $0.3$ and $(1, 0)$ with $0.2$. Find $\text{Cov}(X, Y)$ with the shortcut.
:::ans
**Step 1.** $E(X) = 0.3 + 0.2 = 0.5$ and $E(Y) = 0.3$.

**Step 2.** $XY = 1$ only at $(1, 1)$, so $E(XY) = 0.3$.

**Step 3.** $\text{Cov}(X, Y) = 0.3 - 0.5 \times 0.3 = 0.15$: positive, they tend to be 1 together.
:::
:::

## A Random-Variable Example: Sharing a Coin

Toss two fair coins, $Z_1, Z_2 = +1$ or $-1$ each with probability $\frac12$, independently. Let

$$X = Z_1, \qquad Y = Z_1 + Z_2.$$

$X$ and $Y$ share the first coin. Do they move together? List the four equally likely outcomes:

| $Z_1$ | $Z_2$ | $X = Z_1$ | $Y = Z_1 + Z_2$ | $XY$ | $Y^2$ |
|---|---|---|---|---|---|
| $+1$ | $+1$ | 1 | 2 | 2 | 4 |
| $+1$ | $-1$ | 1 | 0 | 0 | 0 |
| $-1$ | $+1$ | $-1$ | 0 | 0 | 0 |
| $-1$ | $-1$ | $-1$ | $-2$ | 2 | 4 |

- $E(X) = 0$, $E(Y) = 0$ (each column averages to 0).
- $E(XY) = \frac{2 + 0 + 0 + 2}{4} = 1$, so $\text{Cov}(X, Y) = 1 - 0 \cdot 0 = 1$.
- $\text{Var}(X) = E(X^2) = 1$ and $\text{Var}(Y) = E(Y^2) = \frac{4 + 0 + 0 + 4}{4} = 2$.

Notice: $\text{Cov}(X, Y) = 1 = \text{Var}(Z_1)$. **The covariance came entirely from the shared coin.** The coin $Z_2$, which only $Y$ has, contributed nothing. Hold on to this; it is the whole secret of time series covariances.

## The Rules of Covariance

Let $a, b, c, d$ be constants.

1. **Symmetric:** $\text{Cov}(X, Y) = \text{Cov}(Y, X)$.
2. **Constants have no covariance:** $\text{Cov}(X, c) = 0$, since $c - \mu_c = 0$.
3. **Shifts vanish, scales come out:** $\text{Cov}(aX + b, cY + d) = ac\,\text{Cov}(X, Y)$.
4. **Sums split** (the important one): $\text{Cov}(X + Y, W) = \text{Cov}(X, W) + \text{Cov}(Y, W)$.

**Proof of Rule 3.** The deviations are $(aX + b) - (a\mu_X + b) = a(X - \mu_X)$ and $(cY + d) - (c\mu_Y + d) = c(Y - \mu_Y)$. So

$$\text{Cov}(aX+b, cY+d) = E\big[a(X - \mu_X)\cdot c(Y - \mu_Y)\big] = ac\,E\big[(X - \mu_X)(Y - \mu_Y)\big] = ac\,\text{Cov}(X, Y).$$

**Proof of Rule 4.** The deviation of $X + Y$ is $(X - \mu_X) + (Y - \mu_Y)$. So

$$\begin{aligned} \text{Cov}(X + Y, W) &= E\big[\big((X - \mu_X) + (Y - \mu_Y)\big)(W - \mu_W)\big] \\ &= E\big[(X - \mu_X)(W - \mu_W)\big] + E\big[(Y - \mu_Y)(W - \mu_W)\big] && \text{multiply out, split } E \\ &= \text{Cov}(X, W) + \text{Cov}(Y, W) \end{aligned}$$

Rules 3 and 4 together say: **covariance expands exactly like multiplying out brackets.** Every term on the left pairs with every term on the right:

:::formula cov-rules | Covariance of two sums
$$\text{Cov}\Big(\sum_i a_i X_i,\; \sum_j b_j Y_j\Big) = \sum_i\sum_j a_i b_j\,\text{Cov}(X_i, Y_j)$$

*Derive it:* use Rule 4 (sums split) on each side, then Rule 3 (constants come out). It is $(a_1X_1 + a_2X_2)(b_1Y_1 + b_2Y_2)$ multiplied out, with "Cov" around each pair.
:::

**Redo the coin example with the rules.** No table needed:

$$\begin{aligned} \text{Cov}(Z_1, Z_1 + Z_2) &= \text{Cov}(Z_1, Z_1) + \text{Cov}(Z_1, Z_2) && \text{Rule 4} \\ &= \text{Var}(Z_1) + 0 && Z_1, Z_2 \text{ independent} \\ &= 1 \end{aligned}$$

Same answer as the table, in two lines.

:::try $X_1$, $X_2$ are uncorrelated with variance 2 each. Find $\text{Cov}(X_1 + X_2,\ X_1 - 3X_2)$.
:::ans
**Step 1. Multiply out:** $\text{Cov}(X_1, X_1) - 3\,\text{Cov}(X_1, X_2) + \text{Cov}(X_2, X_1) - 3\,\text{Cov}(X_2, X_2)$.

**Step 2.** The middle two are 0 (uncorrelated); $\text{Cov}(X_i, X_i) = \text{Var}(X_i) = 2$.

**Step 3.** $2 - 0 + 0 - 3(2) = -4$.
:::
:::

## Uncorrelated Is Not the Same as Independent

Independent ⇒ covariance 0. The reverse is **false**. Let $X = -1, 0, 1$ with probability $\frac13$ each, and $Y = X^2$. $Y$ is completely determined by $X$, so they are clearly not independent. But:

- $E(X) = \frac{-1 + 0 + 1}{3} = 0$.
- $XY = X^3$ takes the values $-1, 0, 1$, so $E(XY) = 0$.
- $\text{Cov}(X, Y) = E(XY) - E(X)E(Y) = 0 - 0 = 0$.

Covariance only detects **straight-line** relationships. $Y = X^2$ is a U-shape, and the two halves cancel.

## Correlation: Covariance Without Units

Divide the covariance by both standard deviations:

:::formula corr-def | Correlation
$$\rho(X, Y) = \frac{\text{Cov}(X, Y)}{\sqrt{\text{Var}(X)}\,\sqrt{\text{Var}(Y)}}, \qquad -1 \le \rho \le 1$$

*Meaning:* the strength of the straight-line relationship. $\pm1$: perfectly on a line; 0: no straight-line relation. Changing units (scaling by a positive number) does not change it.
:::

**Students:** $\rho = \dfrac{9}{\sqrt{2}\,\sqrt{46.8}} = \dfrac{9}{\sqrt{93.6}} = \dfrac{9}{9.675} = 0.930$. A strong positive relationship.

**Coins:** $\rho(X, Y) = \dfrac{1}{\sqrt{1}\,\sqrt{2}} = \dfrac{1}{1.414} = 0.707$.

**Why units don't matter.** If you measure marks out of 1000 ($10y$), the covariance becomes $10 \times 9 = 90$ (Rule 3), but the standard deviation also becomes $10\sqrt{46.8}$. The 10 cancels:

$$\rho(x, 10y) = \frac{10 \times 9}{\sqrt{2} \times 10\sqrt{46.8}} = 0.930.$$

<<SVG:corr_gallery>>

## The Bridge to Time Series: Autocovariance

A time series $Y_1, Y_2, Y_3, \dots$ is a sequence of random variables. "Auto" means "with itself": the **autocovariance** is the covariance between the series at two times, $\text{Cov}(Y_t, Y_s)$. The **autocorrelation** is the correlation between them. They are computed with exactly the rules above.

**Example.** Shocks $e_t$ have variance $\sigma^2$ and are uncorrelated at different times. $Y_t = e_t + 0.8e_{t-1}$. Find $\text{Cov}(Y_t, Y_{t+1})$ and the correlation.

*Step 1. Write both values as sums of shocks.* Replace $t$ by $t+1$ to get the second one:

$$Y_t = e_t + 0.8e_{t-1}, \qquad Y_{t+1} = e_{t+1} + 0.8e_t.$$

*Step 2. Multiply out every term with every term* (the rules for sums):

| | $e_{t+1}$ (coef 1) | $0.8e_t$ |
|---|---|---|
| $e_t$ | $\text{Cov}(e_t, e_{t+1}) = 0$ | $0.8\,\text{Cov}(e_t, e_t) = 0.8\sigma^2$ |
| $0.8e_{t-1}$ | $0.8\,\text{Cov}(e_{t-1}, e_{t+1}) = 0$ | $0.64\,\text{Cov}(e_{t-1}, e_t) = 0$ |

*Step 3. Keep only the same-time pairs.* Three of the four cells involve shocks at different times, so they are 0. Only the $e_t$ with $e_t$ cell survives:

$$\text{Cov}(Y_t, Y_{t+1}) = 0.8\sigma^2.$$

*Step 4. Correlation.* From lesson 0.2, $\text{Var}(Y_t) = \text{Var}(Y_{t+1}) = 1.64\sigma^2$:

$$\rho = \frac{0.8\sigma^2}{\sqrt{1.64\sigma^2}\sqrt{1.64\sigma^2}} = \frac{0.8\sigma^2}{1.64\sigma^2} = 0.488.$$

Just like the coins: $Y_t$ and $Y_{t+1}$ **share one shock** ($e_t$), and that shared shock is the only source of their covariance.

:::key
- $\text{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)] = E(XY) - \mu_X\mu_Y$. Positive: move together.
- $\text{Cov}(X, X) = \text{Var}(X)$; $\text{Cov}(X, c) = 0$; $\text{Cov}(aX + b, cY + d) = ac\,\text{Cov}(X, Y)$.
- Covariance of sums: multiply out every term with every term.
- Independent ⇒ uncorrelated, but not the other way round.
- $\rho = \text{Cov}/(\text{sd}_X\,\text{sd}_Y)$ is unit-free and lies in $[-1, 1]$.
- Two values that share a shock are correlated; the shared shock is the only source of covariance.
:::

:::mistakes
- Dividing by only one standard deviation in $\rho$. You need **both**.
- Thinking $\text{Cov} = 0$ means independent ($Y = X^2$ is a counterexample).
- Forgetting the constant multipliers when expanding: $\text{Cov}(0.8e_{t-1}, 0.8e_t)$ has the factor $0.64$.
- Reading the size of a covariance as strength. Only the correlation tells you strength.
:::

:::exam
Every "find the ACF" question is the four steps of the last example: write $Y_t$ and $Y_{t+k}$ as sums of shocks, multiply out, keep the same-time pairs, divide by the variance. Say in words why each cross term is zero.
:::

## Quick Check

:::q Q1 · $X$ and $Y$ take the pairs $(1, 2), (2, 1), (3, 6)$, each with probability $\frac13$. Find $\text{Cov}(X, Y)$ and $\rho$.
:::ans
**Step 1. Means:** $\mu_X = \frac{1+2+3}{3} = 2$, $\mu_Y = \frac{2+1+6}{3} = 3$.

**Step 2. Deviations and products:**

| $x$ | $y$ | $x - 2$ | $y - 3$ | product | $(x-2)^2$ | $(y-3)^2$ |
|---|---|---|---|---|---|---|
| 1 | 2 | $-1$ | $-1$ | 1 | 1 | 1 |
| 2 | 1 | 0 | $-2$ | 0 | 0 | 4 |
| 3 | 6 | 1 | 3 | 3 | 1 | 9 |
| **sum** | | | | **4** | **2** | **14** |

**Step 3. Average (divide by 3):** $\text{Cov} = \frac43$, $\text{Var}(X) = \frac23$, $\text{Var}(Y) = \frac{14}{3}$.

**Step 4. Correlation:**
$$\rho = \frac{4/3}{\sqrt{2/3}\,\sqrt{14/3}} = \frac{4/3}{\sqrt{28}/3} = \frac{4}{\sqrt{28}} = \frac{4}{5.292} = 0.756$$

**Answer:** $\boxed{\text{Cov} = \tfrac43 \approx 1.333, \; \rho = 0.756}$.
:::
:::

:::q Q2 · $\text{Var}(X) = 4$, $\text{Var}(Y) = 1$, $\text{Cov}(X, Y) = 1.5$. Find $\text{Cov}(2X + 1, X - 3Y)$.
:::ans
**Step 1. Drop the constant 1 (shifts vanish):** $\text{Cov}(2X + 1, X - 3Y) = \text{Cov}(2X, X - 3Y)$.

**Step 2. Multiply out (every term with every term):**
$$= 2\cdot1\,\text{Cov}(X, X) + 2\cdot(-3)\,\text{Cov}(X, Y)$$

**Step 3. Use $\text{Cov}(X, X) = \text{Var}(X)$ and substitute:**
$$= 2(4) - 6(1.5) = 8 - 9 = -1$$

**Answer:** $\boxed{-1}$.
:::
:::

:::q Q3 · Shocks have variance $\sigma^2$, uncorrelated across time. $Y_t = e_t - 0.5e_{t-1}$. Find $\text{Cov}(Y_t, Y_{t+1})$, $\text{Cov}(Y_t, Y_{t+2})$ and the lag-1 correlation.
:::ans
**Step 1. Write the values as sums of shocks:**
$$Y_t = e_t - 0.5e_{t-1}, \quad Y_{t+1} = e_{t+1} - 0.5e_t, \quad Y_{t+2} = e_{t+2} - 0.5e_{t+1}.$$

**Step 2. Lag 1, multiply out:**
$$\begin{aligned} \text{Cov}(Y_t, Y_{t+1}) &= \text{Cov}(e_t, e_{t+1}) - 0.5\,\text{Cov}(e_t, e_t) - 0.5\,\text{Cov}(e_{t-1}, e_{t+1}) + 0.25\,\text{Cov}(e_{t-1}, e_t) \\ &= 0 - 0.5\sigma^2 - 0 + 0 = -0.5\sigma^2 \end{aligned}$$
Only $e_t$ appears in both, so only that pair survives.

**Step 3. Lag 2:** $Y_t$ contains $e_t, e_{t-1}$; $Y_{t+2}$ contains $e_{t+2}, e_{t+1}$. No shared shock, so every pair is at different times: $\text{Cov}(Y_t, Y_{t+2}) = 0$.

**Step 4. Variance:** $\text{Var}(Y_t) = \sigma^2 + 0.25\sigma^2 = 1.25\sigma^2$ (lesson 0.2).

**Step 5. Correlation:** $\rho_1 = \dfrac{-0.5\sigma^2}{1.25\sigma^2} = -0.4$.

**Answer:** $\boxed{\gamma_1 = -0.5\sigma^2, \; \gamma_2 = 0, \; \rho_1 = -0.4}$.
:::
:::
