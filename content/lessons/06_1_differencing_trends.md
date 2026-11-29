**Subtracting yesterday from today turns a straight-line trend into a constant, and a polynomial trend of degree $k$ into a constant after $k$ such subtractions.** That one fact is why ARIMA models difference the data before fitting ARMA, and the proof is nothing more than "subtract and watch things cancel".

*You need:* [1.3 Stationarity](/01_3_stationarity), [0.3 Covariance](/00_3_covariance) (multiply out every term with every term) and the backshift operator from [4.1](/04_1_backshift_roots).

## The Problem: ARMA Needs a Series That Stays Put

Everything in Chapters 3 to 5 assumed a **stationary** series: a fixed mean, a fixed variance, and covariances that depend only on the gap (see [Stationarity](/01_3_stationarity)). Real data rarely cooperate. Sales grow, prices drift, GDP climbs.

Take $Y_t = 2 + 0.5t + S_t$, where $S_t$ is some stationary noise. Then

$$E(Y_t) = 2 + 0.5t + \mu_S,$$

which has a $t$ in it. So $Y_t$ is **not** stationary, and none of the ARMA machinery applies. What can you do?

- You could estimate the line $2 + 0.5t$ and subtract it (regression). That needs you to know the trend is a straight line.
- Or you could find a **transformation** that removes any straight line automatically, without estimating it.

This lesson is about the second option: **differencing**.

## The Idea: Look at Changes, Not Levels

A trend is a level that keeps rising by the same amount. If you stop looking at the level and look at the **change** from one period to the next, a steady rise becomes a steady number.

The difference operator is

:::formula diff-op | First difference
$$\nabla Y_t = Y_t - Y_{t-1} = (1 - B)Y_t,$$

*Derive it:* a linear trend $a + bt$ becomes the constant $b$; differencing $d$ times removes a degree-$d$ polynomial trend.
:::

where $B$ is the backshift operator, $BY_t = Y_{t-1}$ (see [Backshift and Roots](/04_1_backshift_roots)). Differencing twice is $\nabla^2 Y_t = \nabla(\nabla Y_t) = Y_t - 2Y_{t-1} + Y_{t-2} = (1-B)^2 Y_t$.

:::analogy
A car's odometer reading keeps climbing, so its average over a month depends on which month you pick. The **distance driven each day** (today's reading minus yesterday's) hovers around the same number every day. Differencing is reading the trip meter instead of the odometer.
:::

:::try $Y = 3, 7, 13, 21, 31$. Compute $\nabla Y$ and $\nabla^2 Y$. What kind of trend is it?
:::ans
**Step 1. First differences** (each value minus the one before): $7 - 3 = 4$, $13 - 7 = 6$, $21 - 13 = 8$, $31 - 21 = 10$. So $\nabla Y = 4, 6, 8, 10$.

**Step 2. Second differences:** $6 - 4 = 2$, $8 - 6 = 2$, $10 - 8 = 2$. So $\nabla^2 Y = 2, 2, 2$.

**Step 3. Read it.** One difference still trends, two give a constant, so the trend is **quadratic** (degree 2). Indeed $Y_t = t^2 + t + 1$, and $\nabla^2$ of $ct^2$ is $2c = 2$.
:::
:::

## Discover It with Small Numbers

**A straight line.** $Y_t = 3t$ for $t = 1, \dots, 5$ gives $3, 6, 9, 12, 15$. The differences are $3, 3, 3, 3$. The trend has become the constant $3$, which is the slope.

**A parabola needs two differences.** $Y_t = t^2$:

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $t^2$ | 1 | 4 | 9 | 16 | 25 | 36 |
| $\nabla$ | – | 3 | 5 | 7 | 9 | 11 |
| $\nabla^2$ | – | – | 2 | 2 | 2 | 2 |

After one difference the series still climbs. After two it is the constant $2$. Here is the same thing with noise added, on 100 points:

<<SVG:differencing_demo>>

**A cubic needs three.** $Y_t = t^3$:

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $t^3$ | 1 | 8 | 27 | 64 | 125 | 216 |
| $\nabla$ | – | 7 | 19 | 37 | 61 | 91 |
| $\nabla^2$ | – | – | 12 | 18 | 24 | 30 |
| $\nabla^3$ | – | – | – | 6 | 6 | 6 |

Look at the constants you end with: $2 = 2!$ and $6 = 3!$. So the pattern is: **each difference lowers the degree by one, and $k$ differences of $t^k$ leave $k!$.** For $bt^k$ you are left with $k!\,b$.

**Why does the degree drop?** Expand $(t-1)^k = t^k - kt^{k-1} + (\text{lower powers})$. Then

$$t^k - (t-1)^k = kt^{k-1} - (\text{lower powers}).$$

The $t^k$ cancels and the leading term is $kt^{k-1}$. So one difference turns "degree $k$, leading coefficient $b$" into "degree $k-1$, leading coefficient $kb$". Repeat $k$ times and the leading coefficient becomes $k(k-1)\cdots 1 \cdot b = k!\,b$, with degree $0$: a constant.

## Now Add Noise: the Exam Version

Real series are trend plus noise. A small example from the slides: $Y_t = 3t + S_t$ with noise $S_t = 1, -1, 2, 0, 1, -2$:

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $Y_t$ | 4 | 5 | 11 | 12 | 16 | 16 |
| $\nabla Y_t$ | – | 1 | 6 | 1 | 4 | 0 |
| $3 + S_t - S_{t-1}$ | – | $3-2$ | $3+3$ | $3-2$ | $3+1$ | $3-3$ |

The two bottom rows agree. Each difference is **the slope $3$ plus a difference of noise**. The average of the five differences is $12/5 = 2.4$, not exactly $3$, because the noise terms telescope: the average is $3 + \frac{S_6 - S_1}{5} = 3 + \frac{-3}{5} = 2.4$. With more data the noise part shrinks and the average settles on the slope.

## The Proof Is What You Just Did

**Claim.** If $Y_t = a + bt + S_t$ with $S_t$ stationary (mean $\mu_S$, autocovariance $\gamma_S$), then $W_t = \nabla Y_t$ is stationary.

1. Subtract:

$$W_t = [a + bt + S_t] - [a + b(t-1) + S_{t-1}] = b + S_t - S_{t-1}.$$

The $a$ cancels, and $bt - b(t-1) = b$: the trend has become a constant.

2. **Mean.** $E(W_t) = b + \mu_S - \mu_S = b$. No $t$ survives, because the stationary noise has the same mean at every time.

3. **Covariance.** By bilinearity,

$$\text{Cov}(W_t, W_{t+h}) = \text{Cov}(S_t - S_{t-1},\ S_{t+h} - S_{t+h-1}).$$

Multiply out every term with every term:

$$\begin{aligned} &\text{Cov}(S_t, S_{t+h}) - \text{Cov}(S_t, S_{t+h-1}) - \text{Cov}(S_{t-1}, S_{t+h}) + \text{Cov}(S_{t-1}, S_{t+h-1}) \\ &= \gamma_S(h) - \gamma_S(h-1) - \gamma_S(h+1) + \gamma_S(h). \end{aligned}$$

Each covariance depends only on the gap between its two times: $t$ to $t + h$ is $h$; $t$ to $t + h - 1$ is $h - 1$; $t - 1$ to $t + h$ is $h + 1$; $t - 1$ to $t + h - 1$ is $h$. Collecting the two $\gamma_S(h)$ terms:

:::formula diff-acov | Autocovariance of a differenced series
$$\gamma_W(h) = 2\gamma_S(h) - \gamma_S(h-1) - \gamma_S(h+1).$$

*Derive it:* expand $\text{Cov}(S_t - S_{t-1},\ S_{t+h} - S_{t+h-1})$ into four covariances; each depends only on the gap between its two times.
:::

This depends only on $h$, never on $t$, because $S_t$ is stationary.

4. Constant mean and covariances depending only on the gap: $W_t$ is stationary. $\blacksquare$

The same argument with $\nabla^2$ handles $a + bt + ct^2 + S_t$: the polynomial part becomes $2c$ (that is $2! \times c$), and the noise part $S_t - 2S_{t-1} + S_{t-2}$ has mean $\mu_S(1 - 2 + 1) = 0$. So $\nabla^2 Y_t$ is stationary with mean $2c$. **Rule: a polynomial trend of degree $k$ needs $k$ differences.**

:::try $Y_t = a + bt + S_t$ with $S_t$ an AR(1), $\phi = 0.5$, $\sigma^2 = 1$, so $\gamma_S(h) = \frac{0.5^{|h|}}{0.75}$. Find $\gamma_W(0)$, $\gamma_W(1)$ and $\rho_W(1)$ for $W_t = \nabla Y_t$.
:::ans
**Step 1. The values you need:** $\gamma_S(0) = \frac{1}{0.75} = 1.333$, $\gamma_S(1) = \frac{0.5}{0.75} = 0.667$, $\gamma_S(2) = \frac{0.25}{0.75} = 0.333$.

**Step 2. Lag 0** (use $\gamma_S(-1) = \gamma_S(1)$): $\gamma_W(0) = 2(1.333) - 0.667 - 0.667 = 1.333$.

**Step 3. Lag 1:** $\gamma_W(1) = 2(0.667) - 1.333 - 0.333 = -0.333$.

**Step 4.** $\rho_W(1) = \frac{-0.333}{1.333} = -0.25$. Differencing turned a positive lag-1 correlation ($0.5$) into a negative one.
:::
:::

## Notation Trap: ∇ with a Subscript vs a Superscript

These look almost the same and mean completely different things:

| Symbol | Operator | Meaning | Example |
|---|---|---|---|
| $\nabla^2 Y_t$ | $(1-B)^2$ | difference **twice** | $Y_t - 2Y_{t-1} + Y_{t-2}$ |
| $\nabla_2 Y_t$ | $1 - B^2$ | **one** difference at lag 2 | $Y_t - Y_{t-2}$ |
| $\nabla^{12} Y_t$ | $(1-B)^{12}$ | difference 12 times (almost never wanted) | 13 terms |
| $\nabla_{12} Y_t$ | $1 - B^{12}$ | seasonal difference for monthly data | $Y_t - Y_{t-12}$ |

A superscript counts **how many times**; a subscript gives **how far back**. The lag-$s$ difference $\nabla_s$ removes seasonality of period $s$ ([Cycles, Seasonality and Seasonal Differencing](/06_4_cycles_seasonality)). The slides write the period as $d$ in Lecture 11 and as $s$ from Lecture 14 on; this site uses $s$ for the period and keeps $d$ for the number of ordinary differences.

To expand a power, use the binomial theorem: $(1-B)^3 = 1 - 3B + 3B^2 - B^3$, so $\nabla^3 Y_t = Y_t - 3Y_{t-1} + 3Y_{t-2} - Y_{t-3}$.

## Too Much of a Good Thing: Over-Differencing

If one difference makes the series stationary, a second one does not break stationarity. It does damage something else. Difference white noise once more:

$$\nabla e_t = e_t - e_{t-1}.$$

With [shock bookkeeping](/03_1_shock_bookkeeping), the list is $(1, -1)$: $\gamma_0 = 2\sigma^2$, $\gamma_1 = (1)(-1)\sigma^2 = -\sigma^2$, so

:::formula overdiff | Over-differenced white noise
$$\rho_1 = -\tfrac{1}{2}.$$

*Derive it:* $\nabla e_t = e_t - e_{t-1}$ is an MA(1) with $\theta = -1$, so $\rho_1 = \frac{-1}{1 + 1}$.
:::

That $-0.5$ is the **fingerprint of over-differencing**. You have also created an MA(1) with $\theta = -1$, whose root sits exactly on the unit circle: the new series is **not invertible**, and its variance has doubled. In practice: if the lag-1 sample ACF of your differenced series is near or below $-0.5$, you differenced once too many.

The same thing happens, more mildly, when you difference a trend-stationary series whose noise is an AR(1): the slides' simulation with $\phi = 0.5$ gives a lag-1 ACF of $-0.25$ after differencing (Quick Check Q3 derives this).

:::try $Y_t = 5 + e_t$ with $\sigma^2 = 4$ is already stationary, but you difference it anyway. Find the mean, $\gamma_0$, $\gamma_1$ and $\rho_1$ of $\nabla Y_t$.
:::ans
**Step 1.** $\nabla Y_t = (5 + e_t) - (5 + e_{t-1}) = e_t - e_{t-1}$. The mean is $0$.

**Step 2. Variance** (different-time shocks are uncorrelated): $\gamma_0 = 4 + 4 = 8$.

**Step 3. Lag 1:** $\nabla Y_t$ and $\nabla Y_{t+1} = e_{t+1} - e_t$ share only $e_t$, with coefficients $1$ and $-1$: $\gamma_1 = -4$.

**Step 4.** $\rho_1 = \frac{-4}{8} = -0.5$: the over-differencing fingerprint.
:::
:::

:::key
- $\nabla Y_t = Y_t - Y_{t-1} = (1-B)Y_t$; $\nabla^d = (1-B)^d$.
- One difference turns a linear trend $a + bt$ into the constant $b$; $k$ differences turn $bt^k$ into $k!\,b$.
- For $Y_t = a + bt + S_t$: $\nabla Y_t = b + S_t - S_{t-1}$, mean $b$, autocovariance $2\gamma_S(h) - \gamma_S(h-1) - \gamma_S(h+1)$: stationary.
- $\nabla^k$ (superscript) differences $k$ times; $\nabla_s$ (subscript) is one lag-$s$ difference.
- Over-differencing shows up as a lag-1 ACF near $-0.5$, and creates a non-invertible MA root.
:::

:::mistakes
- Reading $\nabla^2 Y_t$ as $Y_t - Y_{t-2}$. That is $\nabla_2 Y_t$. Twice-differenced is $Y_t - 2Y_{t-1} + Y_{t-2}$.
- Saying "$\nabla Y_t$ is stationary because the trend is gone" without checking the **noise** part. Marks are for showing that $S_t - S_{t-1}$ has constant mean and $t$-free covariances.
- Forgetting the $k!$: two differences of $ct^2$ leave $2c$, not $c$.
- Differencing "just to be safe". An extra difference costs an observation, inflates the variance and creates a non-invertible MA.
:::

:::exam
- "Show that $\nabla Y_t$ is stationary for $Y_t = a + bt + S_t$" (and the quadratic version with $\nabla^2$): the four-step proof above.
- "Show that $\nabla^k$ reduces $t^k$ to the constant $k!$" or a table of differences for given data (slide practice: $Y = 2, 5, 6, 10, 15, 21$).
- "Expand $(1-B)^2(1-B^4)Y_t$" or "is $(1-B)(1-B^{12})$ the same as $(1-B)^{13}$?" (no).
- "What is over-differencing and how do you detect it?": $\rho_1 = -\frac12$ for $\nabla e_t$.
:::

:::def
The **difference operator** is $\nabla Y_t = Y_t - Y_{t-1} = (1-B)Y_t$, and $\nabla^d = (1-B)^d$ applies it $d$ times. If $Y_t = \sum_{j=0}^{k} b_j t^j + S_t$ with $S_t$ stationary, then $\nabla^k Y_t = k!\,b_k + (1-B)^k S_t$ is stationary with mean $k!\,b_k$. The **lag-$s$ difference** $\nabla_s Y_t = (1-B^s)Y_t = Y_t - Y_{t-s}$ is a different operator.
:::

## Quick Check

:::q Q1 · (Slide practice) $Y = 2, 5, 6, 10, 15, 21$. Compute $\nabla Y$ and $\nabla^2 Y$. What trend do they suggest?
:::ans
**Step 1. First differences** (each value minus the one before):

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $Y_t$ | 2 | 5 | 6 | 10 | 15 | 21 |
| $\nabla Y_t$ | – | $5 - 2 = 3$ | $6 - 5 = 1$ | $10 - 6 = 4$ | $15 - 10 = 5$ | $21 - 15 = 6$ |
| $\nabla^2 Y_t$ | – | – | $1 - 3 = -2$ | $4 - 1 = 3$ | $5 - 4 = 1$ | $6 - 5 = 1$ |

**Step 2. Read them.** The first differences $3, 1, 4, 5, 6$ still rise, so one difference is not enough. The second differences $-2, 3, 1, 1$ settle to roughly constant (about 1) after the noisy start.

**Answer:** a **quadratic** trend, so $d = 2$.
:::
:::

:::q Q2 · Without computing a table, what is $\nabla^2$ of $5t^2 + 2t + 1$?
:::ans
**Step 1. Rule:** $k$ differences of $bt^k$ leave $k!\,b$, and kill every lower power.

**Step 2. Apply with $k = 2$, $b = 5$:** $2! \times 5 = 2 \times 5 = 10$. The $2t$ and the $1$ are gone after two differences.

**Step 3. Check with numbers.** $t = 1, 2, 3, 4$ give $8, 25, 52, 89$. First differences: $17, 27, 37$. Second differences: $10, 10$. ✓

**Answer:** $\boxed{10}$.
:::
:::

:::q Q3 · $Y_t = a + bt + S_t$ with $S_t$ an AR(1), $\rho_S(h) = \phi^h$. Find the lag-1 autocorrelation of $\nabla Y_t$.
:::ans
**Step 1. The formula:** $\gamma_W(h) = 2\gamma_S(h) - \gamma_S(h-1) - \gamma_S(h+1)$, with $\gamma_S(h) = \gamma_0\phi^{|h|}$ (so $\gamma_S(-1) = \gamma_0\phi$).

**Step 2. Lag 0:**
$$\gamma_W(0) = 2\gamma_0 - \gamma_0\phi - \gamma_0\phi = 2\gamma_0(1 - \phi).$$

**Step 3. Lag 1:**
$$\gamma_W(1) = 2\gamma_0\phi - \gamma_0 - \gamma_0\phi^2 = -\gamma_0(1 - 2\phi + \phi^2) = -\gamma_0(1 - \phi)^2.$$

**Step 4. Divide:**
$$\rho_W(1) = \frac{-\gamma_0(1-\phi)^2}{2\gamma_0(1-\phi)} = -\frac{1 - \phi}{2}.$$

**Answer:** $\boxed{\rho_W(1) = -\tfrac{1-\phi}{2}}$. For $\phi = 0.5$ this is $-0.25$, matching the slides' simulation; for white noise ($\phi = 0$) it is the over-differencing value $-0.5$.
:::
:::
