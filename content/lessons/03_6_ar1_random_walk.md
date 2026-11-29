**An AR(1) remembers a fixed fraction $\phi$ of yesterday's deviation from its mean. If $|\phi| < 1$ that memory fades and the series is stationary; if $\phi = 1$ nothing is ever forgotten, and you get a random walk.** This lesson derives the mean, variance and ACF of AR(1), and shows exactly where the random walk breaks.

*You need:* [3.3 Unrolling](/03_3_unrolling), [3.4 The Future-News Rule](/03_4_future_news) and [3.5 Three Shortcuts](/03_5_mean_variance_tricks). This lesson puts them together and adds one new move, *multiply and take expectations* (section 4).

## The Problem: Memory That Never Ends

An MA(1) only remembers one old shock, so [shock bookkeeping](/03_1_shock_bookkeeping) handles it in two lines. Now take

:::formula ar1-model | AR(1) model
$$Y_t = c + \phi Y_{t-1} + e_t.$$

*Meaning:* a fraction $\phi$ of yesterday's value carries over and a new shock is added. Stationary when $|\phi| < 1$; $\phi = 1$ (with $c = 0$) is the random walk.
:::

Today depends on yesterday, which depended on the day before, and so on forever. So $Y_t$ secretly contains **every** past shock. Questions you can't answer yet:

- What is its long-run average? (It isn't $c$.)
- How big is its variance, when it contains infinitely many shocks?
- Why does the ACF decay instead of cutting off?
- What changes when $\phi = 1$?

## The Idea: A Fraction of Yesterday's Deviation Survives

Write the mean as $\mu$ and look at **deviations** from it: $Y_t - \mu = \phi\,(Y_{t-1} - \mu) + e_t$. Each day, a fraction $\phi$ of yesterday's deviation carries over, and a new shock is added.

- $\phi = 0.5$: half of any deviation is forgotten every day. The series is pulled back home quickly.
- $\phi = 0.9$: deviations fade slowly, so the series makes long excursions before coming back.
- $\phi = 1$: nothing is forgotten. There is no home to return to.

:::analogy
A cup of tea cooling in a room. Every minute it loses a fixed fraction of its *excess* temperature over the room. Random draughts (shocks) nudge it up and down, but it always drifts back toward room temperature. That's a stationary AR(1). A random walk is like a thermos with perfect insulation: every nudge stays forever, and after an hour you have no idea where the temperature has wandered.
:::

:::warn
A common but misleading reading is "$\phi = 0.9$ means today is 90% of yesterday". It is 90% of yesterday's **deviation from the mean**. With a mean of 10 and yesterday at 12, the best guess for today is $10 + 0.9 \times 2 = 11.8$, not $0.9 \times 12$.
:::

## Discover It: An AR(1) Path by Hand

Take $\phi = 0.5$, $c = 0$, $Y_0 = 0$ and the same shocks as the MA(1) example in [lesson 3.2](/03_2_ma_processes). Each day: half of yesterday's value, plus today's shock.

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $e_t$ | 0.5 | −1.2 | 0.8 | 1.5 | −0.7 | 0.3 | −0.4 | 1.1 |
| $0.5Y_{t-1}$ | 0 | 0.25 | −0.475 | 0.163 | 0.831 | 0.066 | 0.183 | −0.109 |
| $Y_t$ | 0.5 | −0.95 | 0.325 | 1.663 | 0.131 | 0.366 | −0.217 | 0.991 |

For example $Y_4 = 0.5 \times 0.325 + 1.5 = 0.1625 + 1.5 = 1.663$, and then $Y_5 = 0.5 \times 1.663 - 0.7 = 0.831 - 0.7 = 0.131$.

Compare with the MA(1) table: there $e_4 = 1.5$ affected $Y_4$ and $Y_5$ and then vanished. Here it keeps echoing: $1.5$ in $Y_4$, $0.75$ of it in $Y_5$, $0.375$ in $Y_6$, $0.1875$ in $Y_7$, halving each day but never exactly zero. That is why the AR(1) ACF never cuts off.

Here is what longer paths look like for three values of $\phi$, with the exact ACF of each:

<<SVG:ar1_paths_acf>>

## How It Works: Four Results, Four Moves

### 1. The mean (take expectations)

If the series is stationary, $E(Y_t) = E(Y_{t-1}) = \mu$. Take expectations of the whole equation:

$$\begin{aligned} E(Y_t) &= c + \phi\,E(Y_{t-1}) + E(e_t) && \text{expectation of each term} \\ \mu &= c + \phi\mu + 0 && \text{stationarity; } E(e_t) = 0 \\ \mu - \phi\mu &= c \;\Rightarrow\; \mu(1 - \phi) = c && \text{collect } \mu \end{aligned}$$

:::formula ar1-mean | Mean of AR(1)
$$\mu = c + \phi\mu + 0 \quad\Rightarrow\quad \mu = \frac{c}{1-\phi}.$$

*Derive it:* take $E$ of both sides; stationarity makes $E(Y_t) = E(Y_{t-1}) = \mu$.
:::

With $Y_t = 3 + 0.7Y_{t-1} + e_t$: $\mu = 3/(1 - 0.7) = 3/0.3 = 10$. The constant 3 is not the mean; the feedback multiplies it up.

:::try Find the mean of $Y_t = 5 + 0.75Y_{t-1} + e_t$ and check it.
:::ans
**Step 1.** $\mu = \frac{5}{1 - 0.75} = \frac{5}{0.25} = 20$.

**Step 2. Check:** $5 + 0.75(20) = 5 + 15 = 20$ ✓.

**Step 3.** The constant 5 is not the mean: the feedback multiplies it by $\frac{1}{1 - \phi} = 4$.
:::
:::

### 2. Unroll it: AR(1) is secretly MA(∞)

Substitute the equation into itself (take $c = 0$ to keep it clean):

$$\begin{aligned} Y_t &= e_t + \phi Y_{t-1} \\ &= e_t + \phi(e_{t-1} + \phi Y_{t-2}) = e_t + \phi e_{t-1} + \phi^2 Y_{t-2} && \text{replace } Y_{t-1} \\ &= e_t + \phi e_{t-1} + \phi^2(e_{t-2} + \phi Y_{t-3}) = e_t + \phi e_{t-1} + \phi^2 e_{t-2} + \phi^3 Y_{t-3} && \text{replace } Y_{t-2} \end{aligned}$$

Keep going and the pattern continues:

$$Y_t = e_t + \phi e_{t-1} + \phi^2 e_{t-2} + \phi^3 e_{t-3} + \cdots$$

The leftover term $\phi^n Y_{t-n}$ dies away **only if $|\phi| < 1$**. That is where the stationarity condition comes from: it's the condition for this sum to make sense.

### 3. The variance (two ways that agree)

**From the list of shocks** (variance = $\sigma^2$ × sum of squared coefficients):

:::formula ar1-var | Variance of AR(1)
$$\gamma_0 = \sigma^2(1 + \phi^2 + \phi^4 + \cdots) = \frac{\sigma^2}{1-\phi^2}.$$

*Derive it:* take Var of both sides, $\gamma_0 = \phi^2\gamma_0 + \sigma^2$, and solve (or sum the squared weights of the unrolled form).
:::

**Using stationarity directly.** $Y_{t-1}$ only contains past shocks, so it is uncorrelated with today's shock $e_t$. Then

$$\begin{aligned} \text{Var}(Y_t) &= \text{Var}(\phi Y_{t-1}) + \text{Var}(e_t) + 2\,\text{Cov}(\phi Y_{t-1}, e_t) && \text{variance of a sum} \\ &= \phi^2\,\text{Var}(Y_{t-1}) + \sigma^2 + 2\phi \times 0 && \text{future-news rule} \end{aligned}$$

and stationarity says $\text{Var}(Y_t) = \text{Var}(Y_{t-1}) = \gamma_0$, so $\gamma_0 = \phi^2\gamma_0 + \sigma^2$, which gives the same answer.

Solving: $\gamma_0 - \phi^2\gamma_0 = \sigma^2$, so $\gamma_0(1 - \phi^2) = \sigma^2$ and $\gamma_0 = \sigma^2/(1 - \phi^2)$.

With $\phi = 0.6$, $\sigma^2 = 1$: $\gamma_0 = 1/(1 - 0.36) = 1/0.64 = 1.5625$. As $\phi \to 1$ the variance blows up: the series wanders further and further.

:::try AR(1) with $\phi = 0.6$, $\sigma^2 = 3.2$. Find $\gamma_0$.
:::ans
**Step 1.** $1 - \phi^2 = 1 - 0.36 = 0.64$.

**Step 2.** $\gamma_0 = \frac{3.2}{0.64} = 5$.

**Step 3. Check with the closed equation:** $\gamma_0 = \phi^2\gamma_0 + \sigma^2$: $0.36(5) + 3.2 = 1.8 + 3.2 = 5$ ✓.
:::
:::

### 4. The ACF (multiply and take expectations)

Multiply $Y_t = \phi Y_{t-1} + e_t$ by $Y_{t-k}$ (with $k \ge 1$) and take expectations:

$$\begin{aligned} E(Y_tY_{t-k}) &= \phi\,E(Y_{t-1}Y_{t-k}) + E(e_t Y_{t-k}) \\ \gamma_k &= \phi\,\gamma_{k-1} + 0 \end{aligned}$$

$E(Y_{t-1}Y_{t-k})$ is $\gamma_{k-1}$ because the two times are $k - 1$ apart. The last term is zero because $Y_{t-k}$ is built from shocks before time $t$ (future-news rule). Now apply the recursion repeatedly:

$$\gamma_1 = \phi\gamma_0, \qquad \gamma_2 = \phi\gamma_1 = \phi^2\gamma_0, \qquad \gamma_3 = \phi\gamma_2 = \phi^3\gamma_0, \qquad \dots, \qquad \gamma_k = \phi^k\gamma_0.$$

Divide by $\gamma_0$:

:::formula ar1-acf | ACF of AR(1)
$$\rho_k = \phi^k.$$

*Derive it:* multiply by $Y_{t-k}$ and take $E$. Today's shock is independent of the past, so $\gamma_k = \phi\gamma_{k-1}$; repeat.
:::

| Lag $k$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $\rho_k$ for $\phi = 0.7$ | 0.70 | 0.49 | 0.343 | 0.240 | 0.168 |
| $\rho_k$ for $\phi = -0.5$ | −0.5 | 0.25 | −0.125 | 0.0625 | −0.031 |

The ACF **decays geometrically but never cuts off**, because every past shock is still in there, just with a smaller weight. A negative $\phi$ makes it alternate in sign.

:::try AR(1) with $\phi = -0.5$. Find $\rho_1$, $\rho_2$, $\rho_3$ and describe the shape.
:::ans
**Step 1.** $\rho_1 = -0.5$.

**Step 2.** $\rho_2 = (-0.5)^2 = 0.25$, $\rho_3 = (-0.5)^3 = -0.125$.

**Step 3. Shape:** the signs alternate and the size halves each lag: a zig-zag that dies out.
:::
:::

## The Random Walk: What Breaks When φ Reaches 1

Before the algebra, look at the difference. Both panels below use the **same shocks**; the only change is $\phi = 0.7$ versus $\phi = 1$. The AR(1) paths stay inside a band that settles at about $\pm 2.8$ (it starts narrow because every path starts at 0). The random-walk paths fan out, and the band keeps widening like $\pm 2\sqrt{t}$.

<<SVG:ar1_vs_random_walk_fan>>

$Y_t = Y_{t-1} + e_t$ with $Y_0 = 0$. Unroll it, and nothing shrinks:

$$Y_t = e_1 + e_2 + \cdots + e_t.$$

- **Mean:** $E(Y_t) = 0$, constant.
- **Variance:** $\text{Var}(Y_t) = t\sigma^2$, which **grows with time**. So the random walk is **not stationary, even though its mean is constant**.
- **Covariance:** $Y_t$ and $Y_{t+k}$ share the shocks $e_1, \dots, e_t$, so $\text{Cov}(Y_t, Y_{t+k}) = t\sigma^2$ and

:::formula rw-corr | Random walk: variance and correlation
$$\text{Corr}(Y_t, Y_{t+k}) = \frac{t\sigma^2}{\sqrt{t\sigma^2\,(t+k)\sigma^2}} = \sqrt{\frac{t}{t+k}}.$$

*Derive it:* $Y_t$ is a sum of $t$ shocks, so $\text{Var}(Y_t) = t\sigma^2$, and $Y_t$, $Y_{t+k}$ share exactly $t$ of them.
:::

(The derivation, step by step, is in [lesson 1.2](/01_2_four_functions).) For $t = 100$, $k = 10$: $\sqrt{100/110} = \sqrt{0.909} = 0.95$. Values far apart are still almost perfectly correlated. **A sample ACF that dies extremely slowly is the fingerprint of a random walk.**

- **The fix:** difference it. $\nabla Y_t = Y_t - Y_{t-1} = (Y_{t-1} + e_t) - Y_{t-1} = e_t$, which is white noise.
- **Best forecast:** today's value. Future steps average zero, so there is no pull back toward anything.

:::try Random walk from $Y_0 = 0$. Find $\text{Var}(Y_{25})$ and $\text{Corr}(Y_{25}, Y_{36})$.
:::ans
**Step 1.** $Y_{25}$ is a sum of 25 shocks: $\text{Var} = 25\sigma^2$.

**Step 2.** $Y_{25}$ and $Y_{36}$ share 25 shocks: $\text{Cov} = 25\sigma^2$, and $\text{Var}(Y_{36}) = 36\sigma^2$.

**Step 3.** $\text{Corr} = \sqrt{\frac{25}{36}} = \frac56 = 0.833$.
:::
:::

:::key
- Mean of a stationary AR(1): $\mu = c/(1-\phi)$.
- AR(1) is an MA(∞) with weights $\phi^j$; it converges only if $|\phi| < 1$.
- $\gamma_0 = \sigma^2/(1-\phi^2)$ and $\rho_k = \phi^k$: geometric decay, no cut-off.
- Random walk ($\phi = 1$): constant mean, but variance $t\sigma^2$ grows, so it is not stationary; differencing gives white noise.
:::

:::mistakes
- Taking the intercept $c$ as the mean. The mean is $c/(1-\phi)$.
- Saying "constant mean, so stationary" about a random walk. The variance also has to be constant.
- Forgetting to justify $\text{Cov}(Y_{t-1}, e_t) = 0$ in the variance derivation. That sentence is the proof.
- Thinking the AR(1) ACF cuts off after lag 1. It is the **PACF** (partial autocorrelation, [lesson 5.2](/05_2_pacf_identification)) that cuts off; the ACF decays.
:::

:::exam
- "Find the mean and variance of $Y_t = c + \phi Y_{t-1} + e_t$" and "show that $\rho_k = \phi^k$": the four steps above.
- "Show that $\text{Var}(Y_t) = t\sigma^2$ for a random walk; is it stationary?"
- "Show that $\text{Corr}(Y_t, Y_{t+k}) = \sqrt{t/(t+k)}$ and explain what this implies for the sample ACF."
:::

:::def
An **AR(1) process** is $Y_t = c + \phi Y_{t-1} + e_t$ with $e_t \sim WN(0,\sigma^2)$. It is stationary if and only if $|\phi| < 1$, in which case $\mu = \frac{c}{1-\phi}$, $\gamma_0 = \frac{\sigma^2}{1-\phi^2}$ and $\rho_k = \phi^k$. With $\phi = 1$ it is a **random walk**, whose variance $t\sigma^2$ grows with time.
:::

## Quick Check

:::q Q1 · $Y_t = 4 + 0.6Y_{t-1} + e_t$, $e_t \sim WN(0, 9)$. Find the mean, variance and $\rho_2$.
:::ans
**Given:** $c = 4$, $\phi = 0.6$ ($|\phi| < 1$, so stationary), $\sigma^2 = 9$.

**Step 1. Mean.** Take $E$ of both sides, with $E(Y_t) = E(Y_{t-1}) = \mu$:
$$\mu = 4 + 0.6\mu \;\Rightarrow\; 0.4\mu = 4 \;\Rightarrow\; \mu = 10.$$

**Step 2. Variance.** The constant drops out and $\text{Cov}(Y_{t-1}, e_t) = 0$ (future news):
$$\gamma_0 = 0.6^2\gamma_0 + 9 \;\Rightarrow\; (1 - 0.36)\gamma_0 = 9 \;\Rightarrow\; \gamma_0 = \frac{9}{0.64} = 14.0625.$$

**Step 3. ACF.** Multiply-and-expect gives $\rho_k = \phi\rho_{k-1}$, so $\rho_1 = 0.6$ and $\rho_2 = 0.6 \times 0.6 = 0.36$.

**Answer:** $\boxed{\mu = 10,\; \gamma_0 = 14.0625,\; \rho_2 = 0.36}$.
:::
:::

:::q Q2 · An AR(1) has $\rho_1 = -0.8$. Describe its ACF.
:::ans
**Step 1. Find $\phi$.** For AR(1), $\rho_1 = \phi^1 = \phi$, so $\phi = -0.8$.

**Step 2. Compute a few values** with $\rho_k = \phi^k$:

| $k$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $(-0.8)^k$ | $-0.8$ | $0.64$ | $-0.512$ | $0.410$ |

**Step 3. Describe.** The sign flips every lag (odd powers of a negative number are negative), and the size shrinks by a factor 0.8 each lag.

**Answer:** an ACF that **alternates in sign and decays slowly**. The series tends to flip between above and below its mean.
:::
:::

:::q Q3 · Why does the derivation $\gamma_0 = \phi^2\gamma_0 + \sigma^2$ fail for the random walk?
:::ans
**Step 1. What the derivation assumes.** It replaces both $\text{Var}(Y_t)$ and $\text{Var}(Y_{t-1})$ by the same $\gamma_0$. That is only allowed if the series is stationary.

**Step 2. What actually happens for a random walk.** With $\phi = 1$: $\text{Var}(Y_t) = \text{Var}(Y_{t-1}) + \sigma^2$. The variance grows by $\sigma^2$ every step: $\sigma^2, 2\sigma^2, 3\sigma^2, \dots$

**Step 3. Try to force it anyway.** Setting both equal to $\gamma_0$ gives $\gamma_0 = \gamma_0 + \sigma^2$, that is $0 = \sigma^2$. Impossible.

**Answer:** the equation has no solution because there **is** no constant variance. The algebra is telling you the random walk is not stationary.
:::
:::
