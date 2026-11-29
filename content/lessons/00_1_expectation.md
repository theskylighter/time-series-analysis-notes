**The expectation $E(X)$ is the long-run average of a random quantity: add each possible value times its probability.** Four rules let you compute the expectation of anything built from simpler pieces, and they are used in almost every derivation in this course.

*You need:* nothing. This is where the course starts.

## The Problem: The Average of Something That Hasn't Happened Yet

You roll a die. Before it lands, what number do you "expect"? Not any particular face: each of 1 to 6 is equally likely. But if you roll it thousands of times and average the results, the average settles at one number. What number, and how do you find it without rolling?

Time series needs this all the time. Every statement like "$E(Y_t) = 5$" or "$E(e_t) = 0$" is this idea. You need to be able to compute it, step by step, for things like $E(5 + 2e_t + 3e_{t-1})$.

## The Idea: A Number Decided by Chance, and Its Balance Point

A **random variable** is a number whose value is decided by chance. You describe it by listing the values it can take and the probability of each:

| Value $x$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Probability $p(x)$ | $\frac16$ | $\frac16$ | $\frac16$ | $\frac16$ | $\frac16$ | $\frac16$ |

The probabilities always add up to 1.

The **expectation** (or **mean**) is the probability-weighted average of the values:

:::formula expect-def | Expectation of a discrete random variable
$$E(X) = \sum_{x} x \, p(x)$$

*Meaning:* multiply every possible value by its probability and add. It is the long-run average, and the balance point of the probability chart.
:::

:::analogy
Draw the probability chart and imagine each bar is a weight sitting on a ruler at its value. $E(X)$ is the point where you can put your finger and the ruler balances. Heavy weights pull the balance point towards them.
:::

<<SVG:die_balance>>

## Discover It with Small Numbers

**Example 1: a fair die.** Multiply each value by its probability, then add:

$$\begin{aligned} E(X) &= 1\cdot\tfrac16 + 2\cdot\tfrac16 + 3\cdot\tfrac16 + 4\cdot\tfrac16 + 5\cdot\tfrac16 + 6\cdot\tfrac16 \\ &= \frac{1+2+3+4+5+6}{6} = \frac{21}{6} = 3.5 \end{aligned}$$

You can never roll 3.5. The expectation does not have to be a possible value; it is the long-run average.

**Example 2: a game.** You lose 2 with probability 0.8 and win 10 with probability 0.2.

| Value $x$ | $-2$ | $10$ |
|---|---|---|
| $p(x)$ | 0.8 | 0.2 |
| $x \cdot p(x)$ | $-1.6$ | $2.0$ |

$$E(X) = -1.6 + 2.0 = 0.4$$

On average you win 0.4 per game, even though you lose most games. The rare big win pulls the balance point to the right (see the figure).

## The Four Rules of Expectation

You will rarely compute $E$ from a table. Instead you break a complicated expression into pieces and use these rules. Each rule is checked with numbers first.

### Rule 1: Constants come out unchanged

If $c$ is a fixed number (not random), then $E(c) = c$. A "random variable" that always equals 5 has average 5.

### Rule 2: Scaling and shifting

:::formula expect-linear | Expectation of aX + b
$$E(aX + b) = a\,E(X) + b$$

*Meaning:* multiplying by a constant multiplies the average; adding a constant adds to the average.
:::

**Check with the die.** Let $W = 2X + 1$. The die faces 1 to 6 become $W = 3, 5, 7, 9, 11, 13$, each still with probability $\frac16$:

$$E(W) = \frac{3 + 5 + 7 + 9 + 11 + 13}{6} = \frac{48}{6} = 8$$

The rule gives $2 \times 3.5 + 1 = 8$. Same answer.

**Why it works.** Write out the definition and pull the constants out of the sum:

$$\begin{aligned} E(aX+b) &= \sum_x (ax + b)\,p(x) && \text{definition} \\ &= a\sum_x x\,p(x) + b\sum_x p(x) && \text{split the sum} \\ &= a\,E(X) + b \cdot 1 && \text{probabilities add to 1} \end{aligned}$$

### Rule 3: The expectation of a sum is the sum of the expectations

:::formula expect-sum | Expectation of a sum
$$E(X + Y) = E(X) + E(Y)$$

*Meaning:* always true, even when $X$ and $Y$ are related. Together with Rule 2: $E(aX + bY + c) = aE(X) + bE(Y) + c$.
:::

**Check with two dice.** Let $X$ and $Y$ be two dice and $S = X + Y$. The sums 2 to 12 occur in $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ of the 36 equally likely outcomes:

$$E(S) = \frac{2\cdot1 + 3\cdot2 + 4\cdot3 + 5\cdot4 + 6\cdot5 + 7\cdot6 + 8\cdot5 + 9\cdot4 + 10\cdot3 + 11\cdot2 + 12\cdot1}{36} = \frac{252}{36} = 7$$

The rule gives $3.5 + 3.5 = 7$ in one line.

**This rule is the workhorse.** Every time series in this course is a sum of pieces, so its expectation is the sum of the expectations of the pieces.

### Rule 4: A product splits only when the variables are independent

Two random variables are **independent** when knowing one tells you nothing about the other (two separate dice, two separate coins).

:::formula expect-product | Expectation of a product (independent)
$$E(XY) = E(X)\,E(Y) \qquad \text{if } X, Y \text{ are independent}$$

*Meaning:* the product rule needs independence. Without it, $E(XY)$ must be computed directly.
:::

**Check with two dice.** Each of the 36 pairs $(x, y)$ has probability $\frac1{36}$, so

$$\begin{aligned} E(XY) &= \sum_{x=1}^{6}\sum_{y=1}^{6} xy \cdot \tfrac{1}{36} \\ &= \tfrac{1}{36}(1+2+\cdots+6)(1+2+\cdots+6) && \text{each } x \text{ multiplies each } y \\ &= \tfrac{21 \times 21}{36} = \tfrac{441}{36} = 12.25 \end{aligned}$$

And $E(X)E(Y) = 3.5 \times 3.5 = 12.25$. They agree.

**When it fails.** Take $Y = X$ (the same die, so completely dependent). Then $E(XY) = E(X^2)$:

$$E(X^2) = \frac{1^2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2}{6} = \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \approx 15.17$$

But $E(X)E(X) = 3.5^2 = 12.25$. Different. So $E(X^2) \neq [E(X)]^2$ in general. This gap is exactly what variance measures (next lesson).

### Expectation of a function of X

To find $E(g(X))$, apply $g$ to each value and weight by the same probabilities: $E(g(X)) = \sum_x g(x)\,p(x)$. That is what we did for $E(X^2)$ above.

## Continuous Random Variables: Same Idea, an Integral Instead of a Sum

Some random variables can take any value in a range, for example a random angle $U$ anywhere between $0$ and $2\pi$. They are described by a **density** $f(u)$, and the sum becomes an integral:

$$E(X) = \int x\, f(x)\, dx, \qquad E(g(X)) = \int g(x)\, f(x)\, dx$$

All four rules still hold.

**Example: the uniform angle.** $U \sim \text{Uniform}(0, 2\pi)$ means every angle is equally likely. The density is flat, $f(u) = \frac{1}{2\pi}$ on $[0, 2\pi]$ (height times width $= \frac{1}{2\pi} \times 2\pi = 1$).

*Step 1. Mean of $U$:*

$$E(U) = \int_0^{2\pi} u \cdot \frac{1}{2\pi}\, du = \frac{1}{2\pi}\left[\frac{u^2}{2}\right]_0^{2\pi} = \frac{1}{2\pi}\cdot\frac{4\pi^2}{2} = \pi$$

The middle of the range, as you'd expect.

*Step 2. Mean of $\cos(c + U)$, for any fixed number $c$:* (you will need this in [lesson 1.2](/01_2_four_functions))

$$\begin{aligned} E[\cos(c + U)] &= \int_0^{2\pi} \cos(c + u)\cdot\frac{1}{2\pi}\,du && \text{definition} \\ &= \frac{1}{2\pi}\Big[\sin(c + u)\Big]_0^{2\pi} && \text{integral of cos is sin} \\ &= \frac{1}{2\pi}\big[\sin(c + 2\pi) - \sin(c)\big] && \text{plug in the limits} \\ &= \frac{1}{2\pi}\big[\sin(c) - \sin(c)\big] = 0 && \sin \text{ repeats every } 2\pi \end{aligned}$$

A cosine averaged over a full turn is 0, whatever the starting point $c$.

## Using the Rules on a Time Series

In time series, $e_t$ denotes a random **shock** at time $t$, with $E(e_t) = 0$ for every $t$. (Lesson [0.4](/00_4_white_noise) defines these properly.) Time $t$ itself is **not** random: once you fix the time point, $t$ is just a number like 10. So $t$ behaves like a constant inside $E$.

**Example A.** $Y_t = 5 + 2e_t + 3e_{t-1}$. Find $E(Y_t)$.

$$\begin{aligned} E(Y_t) &= E(5 + 2e_t + 3e_{t-1}) \\ &= E(5) + E(2e_t) + E(3e_{t-1}) && \text{Rule 3: split the sum} \\ &= 5 + 2E(e_t) + 3E(e_{t-1}) && \text{Rules 1 and 2} \\ &= 5 + 2(0) + 3(0) = 5 && E(e_t) = 0 \text{ for every } t \end{aligned}$$

**Example B.** $Y_t = 2 + 0.5t + e_t$. Find $E(Y_t)$ and $E(Y_{10})$.

$$\begin{aligned} E(Y_t) &= E(2) + E(0.5t) + E(e_t) && \text{Rule 3} \\ &= 2 + 0.5t + 0 && t \text{ is a fixed number, so } 0.5t \text{ is a constant} \\ &= 2 + 0.5t \end{aligned}$$

At $t = 10$: $E(Y_{10}) = 2 + 0.5 \times 10 = 7$. At $t = 20$: $E(Y_{20}) = 12$. The average **depends on $t$**. That will matter a lot in [lesson 1.3](/01_3_stationarity).

:::key
- $E(X) = \sum x\,p(x)$ (discrete) or $\int x f(x)\,dx$ (continuous): the probability-weighted average, the balance point.
- $E(c) = c$; $E(aX + b) = aE(X) + b$; $E(X + Y) = E(X) + E(Y)$ always.
- $E(XY) = E(X)E(Y)$ **only if independent**. In general $E(X^2) \neq [E(X)]^2$.
- In a time series, $t$ is a constant inside $E$; shocks have $E(e_t) = 0$.
- $E[\cos(c + U)] = 0$ when $U$ is uniform on $[0, 2\pi]$.
:::

:::mistakes
- Writing $E(X^2) = [E(X)]^2$. For the die it is $15.17$ versus $12.25$.
- Using $E(XY) = E(X)E(Y)$ for related variables.
- Treating $t$ as random. In $E(0.5t)$, $t$ is fixed, so $E(0.5t) = 0.5t$.
- Expecting $E(X)$ to be a possible value. A die has $E(X) = 3.5$.
:::

:::exam
You will rarely be asked "find $E(X)$ for a die". You will be asked "find $E(Y_t)$" as the first step of almost every stationarity or ACF question (Chapter 1 onward). Write each step with its rule, as in Examples A and B: split the sum, pull out constants, use $E(e_t) = 0$.
:::

## Quick Check

:::q Q1 · A random variable takes the values 0, 1, 2 with probabilities 0.5, 0.3, 0.2. Find $E(X)$ and $E(X^2)$.
:::ans
**Given:** values $0, 1, 2$; probabilities $0.5, 0.3, 0.2$ (they add to 1).

**Step 1. $E(X)$:** multiply each value by its probability and add.
$$E(X) = 0(0.5) + 1(0.3) + 2(0.2) = 0 + 0.3 + 0.4 = 0.7$$

**Step 2. $E(X^2)$:** square each value first, then weight by the same probabilities.
$$E(X^2) = 0^2(0.5) + 1^2(0.3) + 2^2(0.2) = 0 + 0.3 + 0.8 = 1.1$$

**Answer:** $\boxed{E(X) = 0.7, \; E(X^2) = 1.1}$. Note $[E(X)]^2 = 0.49 \neq 1.1$.
:::
:::

:::q Q2 · $E(X) = 4$ and $E(Y) = -1$. Find $E(3X - 2Y + 5)$.
:::ans
**Step 1. Split the sum (Rule 3):**
$$E(3X - 2Y + 5) = E(3X) + E(-2Y) + E(5)$$

**Step 2. Pull out constants (Rules 1 and 2):**
$$= 3E(X) - 2E(Y) + 5$$

**Step 3. Substitute:**
$$= 3(4) - 2(-1) + 5 = 12 + 2 + 5 = 19$$

**Answer:** $\boxed{19}$. No independence was needed: Rule 3 always holds.
:::
:::

:::q Q3 · $e_t$ are shocks with $E(e_t) = 0$. Find $E(Y_t)$ for $Y_t = 10 - 0.4e_{t-1} + 0.3t$, and evaluate it at $t = 5$.
:::ans
**Step 1. Split the sum (Rule 3):**
$$E(Y_t) = E(10) + E(-0.4e_{t-1}) + E(0.3t)$$

**Step 2. Constants come out (Rules 1 and 2).** $t$ is a fixed number, so $0.3t$ is a constant:
$$= 10 - 0.4E(e_{t-1}) + 0.3t$$

**Step 3. Use $E(e_{t-1}) = 0$:**
$$= 10 - 0 + 0.3t = 10 + 0.3t$$

**Step 4. At $t = 5$:** $10 + 0.3(5) = 11.5$.

**Answer:** $\boxed{E(Y_t) = 10 + 0.3t, \; E(Y_5) = 11.5}$. It depends on $t$.
:::
:::

:::q Q4 · Two independent coins: $A = 1$ for heads, $0$ for tails, and the same for $B$. Find $E(AB)$ two ways.
:::ans
**Way 1. Directly from the four equally likely outcomes:**

| $A$ | $B$ | $AB$ | probability |
|---|---|---|---|
| 1 | 1 | 1 | $\frac14$ |
| 1 | 0 | 0 | $\frac14$ |
| 0 | 1 | 0 | $\frac14$ |
| 0 | 0 | 0 | $\frac14$ |

$$E(AB) = 1\cdot\tfrac14 + 0 + 0 + 0 = \tfrac14$$

**Way 2. Rule 4 (the coins are independent):** $E(A) = 1\cdot\frac12 + 0\cdot\frac12 = \frac12$, same for $B$, so
$$E(AB) = E(A)E(B) = \tfrac12 \times \tfrac12 = \tfrac14$$

**Answer:** $\boxed{\tfrac14}$ both ways.
:::
:::
