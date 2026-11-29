**The Hurst exponent $H$ measures memory directly from data: add up the deviations from the mean, see how far the running total wanders, and ask how fast that range grows with the length of the record. Independent data give growth like $n^{0.5}$; persistent data wander further, like $n^H$ with $H > 0.5$.** It connects to ARFIMA through one simple formula, $H = d + \frac12$.

*You need:* [9.2 ARFIMA](/09_2_arfima) and fitting a straight line by least squares.

## The Problem: How Big Should the Dam Be?

In the early 1900s the engineer H. E. Hurst was asked to size reservoirs on the Nile. A reservoir has to release the same average amount of water every year. In wet years the surplus is stored; in dry years the deficit is drawn from storage. So the reservoir must hold the **largest cumulative surplus minus the largest cumulative deficit** over its lifetime.

If the years were independent, standard theory said how that range should grow with the length of the record. Hurst found the Nile's range grew much faster. Questions this raises:

- Why would the range grow faster than the theory for independent years?
- How do you turn "grows faster" into a single number?
- How does that number relate to the $d$ of [ARFIMA](/09_2_arfima)?

## The Idea: Wet Years Follow Wet Years

Track the running total of (inflow − average inflow). It wanders up and down; its **range** (highest minus lowest) is the storage needed.

- **Independent years:** the running total is a [random walk](/03_6_ar1_random_walk). A random walk's spread after $n$ steps is proportional to $\sqrt n = n^{0.5}$, because its variance is $n\sigma^2$.
- **Persistent years** (wet follow wet, dry follow dry): surpluses pile up in long runs before turning round, so the running total makes bigger excursions. The range grows **faster**, like $n^H$ with $H > 0.5$.
- **Anti-persistent years** (wet tends to follow dry): surpluses and deficits keep cancelling, so the range grows **slower**, $H < 0.5$.

:::analogy
A walker taking steps left or right. If each step is an independent coin flip, after 100 steps they are typically about 10 steps from the start ($\sqrt{100}$). If they tend to repeat their last direction, they drift much further in the same time. If they tend to reverse, they stay close to the start. How fast the distance grows with time tells you which kind of walker you have, and that rate is $H$.
:::

## The Recipe: Rescaled Range (R/S)

For a block of data $y_1, \dots, y_n$ with mean $\bar y$:

1. **Deviations** from the block mean: $y_t - \bar y$.
2. **Running sums** of the deviations:

$$Z_t = \sum_{j=1}^{t}(y_j - \bar y), \qquad t = 1, \dots, n$$

Since the deviations add to zero, $Z_n = 0$ always. That is a free arithmetic check.

3. **Adjusted range:** $R_n = \max(Z_1, \dots, Z_n) - \min(Z_1, \dots, Z_n)$.
4. **Rescale** by the standard deviation of the block (divisor $n$): $S_n = \sqrt{\frac1n\sum(y_t - \bar y)^2}$. Dividing makes the statistic free of units, so the Nile in centimetres and a share price in rupees are comparable.
5. Hurst's law: $E\!\left(\frac{R_n}{S_n}\right) \approx C\,n^H$. Take logs:

:::formula rs-hurst | Rescaled range and the Hurst exponent
$$\log\frac{R_n}{S_n} = \log C + H\log n$$

*Derive it:* $R/S$ grows like $Cn^H$; regress $\log(R/S)$ on $\log n$ and the slope is $H$.
:::

So $H$ is the **slope** of $\log(R/S)$ against $\log n$.

(The lecture's annotation writes $Z_2 = \sum_{j\le2}y_j - 2\bar y_2$ with a *running* mean $\bar y_t$. That would make every $Z_t = 0$. The mean subtracted is the overall mean $\bar y_n$ of the block, as the corrected slide says.)

:::try An R/S analysis gives $\log_{10}(R/S) = 0.25$ at $n = 10$ and $1.65$ at $n = 1000$. Estimate $H$ and $d$.
:::ans
**Step 1.** $\log_{10} n$ goes from 1 to 3, a change of 2.

**Step 2.** Slope $H = \frac{1.65 - 0.25}{3 - 1} = \frac{1.4}{2} = 0.7$.

**Step 3.** $d = H - 0.5 = 0.2$: persistent, long memory. (A random walk's increments would give $H = 0.5$.)
:::
:::

### By hand: one block

$y = (2, 4, 3, 5, 6, 4, 7, 5)$, $n = 8$, $\bar y = \frac{36}{8} = 4.5$.

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $y_t$ | 2 | 4 | 3 | 5 | 6 | 4 | 7 | 5 |
| $y_t - \bar y$ | −2.5 | −0.5 | −1.5 | 0.5 | 1.5 | −0.5 | 2.5 | 0.5 |
| $Z_t$ | −2.5 | −3.0 | −4.5 | −4.0 | −2.5 | −3.0 | −0.5 | 0.0 |

- $Z_8 = 0$, as it must be.
- $R_8 = 0 - (-4.5) = 4.5$.
- $S_8^2 = \frac{18}{8} = 2.25$, so $S_8 = 1.5$.
- $R_8/S_8 = 3.0$.

The running sum and its range, drawn:

<<SVG:rs_range>>

If $C \approx 1$, then $\hat H \approx \frac{\log 3}{\log 8} = 0.53$, close to 0.5. But one block only illustrates the arithmetic; a real estimate needs many block lengths and a regression.

### In practice: many block lengths, then a regression

1. Choose block lengths $n_1 < n_2 < \cdots$ (for example from about 8 up to $N/2$).
2. For each $n$, split the series into $\lfloor N/n\rfloor$ non-overlapping blocks and compute R/S in each.
3. Average them to get R/S($n$).
4. Regress $\log R/S(n)$ on $\log n$; the slope is $\hat H$.

**The Nile** ($N = 663$), from the slides:

| $n$ | blocks | R/S | $\ln n$ | $\ln R/S$ | i.i.d. benchmark $\sqrt{\pi n/2}$ |
|---|---|---|---|---|---|
| 10 | 66 | 3.41 | 2.303 | 1.227 | 3.96 |
| 20 | 33 | 5.92 | 2.996 | 1.778 | 5.60 |
| 40 | 16 | 10.66 | 3.689 | 2.366 | 7.93 |
| 80 | 8 | 17.22 | 4.382 | 2.846 | 11.21 |
| 160 | 4 | 37.58 | 5.075 | 3.626 | 15.85 |
| 320 | 2 | 75.77 | 5.768 | 4.328 | 22.42 |

The OLS slope is $\hat H = \frac{S_{xy}}{S_{xx}} = \frac{7.462}{8.408} = 0.89$, so $\hat d = 0.39$. By $n = 320$ the Nile's R/S is 3.4 times the independent benchmark. (The large-$n$ points rest on only 2–4 blocks, so they are noisy; a log-spaced grid gives 0.85.)

## Reading H, and the Link to d

:::formula hurst-d | Hurst exponent and d
$$H = d + \frac12, \qquad \rho_k \sim Ck^{2d-1} = Ck^{2H-2}$$

*Derive it:* both describe the same power decay: $k^{2d-1} = k^{2H-2}$.
:::

| $H$ | $d$ | ACF tail | Meaning |
|---|---|---|---|
| $0 < H < 0.5$ | $-0.5 < d < 0$ | small, negative | anti-persistent, mean-reverting |
| $H = 0.5$ | $d = 0$ | none | no memory (white noise; random-walk increments) |
| $0.5 < H < 1$ | $0 < d < 0.5$ | $\sim Ck^{2H-2}$, not summable | long memory, persistent, trending |
| $H \ge 1$ | $d \ge 0.5$ | – | outside the stationary range |

Some translations:

| $H$ | $d$ | $\rho_k \sim$ | $\rho_1 = \frac{d}{1-d}$ |
|---|---|---|---|
| 0.3 | −0.2 | $k^{-1.4}$ | −0.167 |
| 0.7 | 0.2 | $k^{-0.6}$ | 0.250 |
| 0.9 | 0.4 | $k^{-0.2}$ | 0.667 |

As $H \to 1$ the exponent $2H - 2 \to 0$ and the ACF becomes almost flat. For $H = 0.9$, doubling the lag multiplies $\rho_k$ by $2^{-0.2} = 0.87$.

(The slide writes $\rho_k \sim Ck^{\alpha}$ with $\alpha = 2d - 1 > 0$, which would be a *growing* ACF. The exponent is negative: $\rho_k \sim Ck^{-\alpha}$ with $\alpha = 1 - 2d = 2 - 2H$.)

:::try A series has $H = 0.85$. Find $d$, the decay exponent of $\rho_k$, and $\rho_1$ if it is ARFIMA(0, d, 0).
:::ans
**Step 1.** $d = H - 0.5 = 0.35$.

**Step 2.** $\rho_k \sim Ck^{2d - 1} = Ck^{-0.3}$: very slow decay.

**Step 3.** $\rho_1 = \frac{0.35}{0.65} = 0.538$.
:::
:::

## Applications and Cautions

**Finance: use returns, not prices.** A stock price is integrated (a random walk is the sum of its returns). R/S on the price level is dominated by that wandering and gives $H$ near 1 for almost any stock, even a pure random walk. Compute $H$ on **returns**:

- DAX returns: $\hat H = 0.56$, close to 0.5. No exploitable trend; prices behave like a random walk.
- DAX absolute returns $|r_t|$: $\hat H = 0.79$. The **size** of moves is persistent: volatility clustering.

How a trader would read $H$ for returns: $H > 0.5$ suggests momentum (trend-following); $H \approx 0.5$ a random walk; $H < 0.5$ mean reversion (overbought/oversold levels revert).

**Small-sample bias.** Classical R/S is biased **upward** in finite samples: simulated i.i.d. data with $N = 2000$ gave $\hat H = 0.58$, not 0.50. For small blocks, $E(R/S)$ sits below the large-$n$ benchmark $\sqrt{\pi n/2}$, which steepens the log–log slope. Guard against it by using larger minimum blocks, the Anis–Lloyd correction, comparing with simulated i.i.d. benchmarks, or using a spectral estimator ([GPH, local Whittle](/09_4_periodogram_gph)). Treat differences of about $\pm0.08$ in $\hat H$ with caution.

:::key
- R/S recipe: deviations from the block mean, running sums $Z_t$ (ending at 0), range $R = \max Z - \min Z$, divide by $S$ (divisor $n$).
- $E(R_n/S_n) \approx Cn^H$; $\hat H$ is the slope of $\log(R/S)$ on $\log n$ over many block lengths.
- Independent data: $H = 0.5$ (the running sum is a random walk, spread $\propto\sqrt n$).
- $H = d + \frac12$; $\rho_k \sim Ck^{2H-2}$. $H > 0.5$ persistent, $H < 0.5$ anti-persistent.
- Compute $H$ on returns, not prices. Classical R/S is biased upward in small samples.
:::

:::mistakes
- Using running means in $Z_t$ (the slide annotation). Subtract the overall block mean; $Z_n$ must be 0.
- Dividing by $n - 1$ in $S_n$. The R/S statistic uses divisor $n$ (it hardly matters for large $n$, but by-hand answers will differ).
- Reading $R/S = 3$ from one block as "$H = 3$". $H$ is a slope across block lengths.
- Concluding "strong momentum" from $H \approx 1$ on price levels.
- Treating $\hat H = 0.58$ on a short series as proof of long memory; i.i.d. data can give that.
:::

:::exam
- "Explain the Hurst exponent and the rescaled range. How is $H$ estimated?" (Write the four steps and the log–log regression.)
- "Compute $R_n/S_n$ for $y = (1, 3, 2, 6)$" (slide exercise).
- "R/S points $(\ln n, \ln R/S)$ are given: estimate $H$ and $d$, and classify the series."
- "An analyst reports $H = 0.98$ for the price level of a stock and concludes very strong momentum. What is wrong?"
- "Relate $H$ to $d$ and to the decay of the ACF."
:::

:::def
The **Hurst exponent** $H$ is defined by $E(R_n/S_n) \approx Cn^H$, where $R_n = \max_t Z_t - \min_t Z_t$ is the range of the mean-adjusted partial sums $Z_t = \sum_{j\le t}(y_j - \bar y_n)$ and $S_n$ is the sample standard deviation. It is estimated as the slope of $\log(R_n/S_n)$ on $\log n$. $H = 0.5$ indicates no memory, $0.5 < H < 1$ long memory (persistence) and $0 < H < 0.5$ anti-persistence; for ARFIMA, $H = d + \frac12$ and $\rho_k \sim Ck^{2H-2}$.
:::

## Quick Check

:::q Q1 · Compute $R_n/S_n$ for $y = (1, 3, 2, 6)$.
:::ans
**Step 1. Mean:** $\bar y = (1 + 3 + 2 + 6)/4 = 3$.

**Step 2. Deviations and running sums:**

| $t$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $y_t - 3$ | $-2$ | 0 | $-1$ | 3 |
| running sum $Z_t$ | $-2$ | $-2$ | $-3$ | 0 |

(The running sum always ends at 0.)

**Step 3. Range:** $R = \max Z - \min Z = 0 - (-3) = 3$.

**Step 4. Standard deviation** (divisor $n$): $S = \sqrt{\dfrac{4 + 0 + 1 + 9}{4}} = \sqrt{3.5} = 1.871$.

**Answer:** $\boxed{R/S = 3/1.871 = 1.604}$.
:::
:::

:::q Q2 · An R/S analysis gives $(\ln n, \ln R/S) = (2, 1.2), (3, 1.9), (4, 2.6), (5, 3.3)$. Estimate $H$ and $d$, and classify.
:::ans
**Step 1. Slope.** Each step of 1 in $\ln n$ raises $\ln R/S$ by $1.9 - 1.2 = 0.7$, $2.6 - 1.9 = 0.7$, $3.3 - 2.6 = 0.7$. The points lie on a straight line of slope 0.7, so $\hat H = 0.7$.

**Step 2. Link to $d$:** $d = H - 0.5 = 0.7 - 0.5 = 0.2$.

**Step 3. Classify:** $H > 0.5$, so **persistent** (long memory), with $\rho_k \sim Ck^{2d - 1} = Ck^{-0.6}$.

**Answer:** $\boxed{\hat H = 0.7,\; \hat d = 0.2}$: persistent long memory.
:::
:::

:::q Q3 · Find $H$, the ACF decay exponent and $\rho_1$ for ARFIMA(0, 0.15, 0).
:::ans
**Step 1.** $H = d + 0.5 = 0.15 + 0.5 = 0.65$.

**Step 2. Decay exponent:** $\rho_k \sim Ck^{2d - 1} = Ck^{0.3 - 1} = Ck^{-0.7}$.

**Step 3.** $\rho_1 = \dfrac{d}{1 - d} = \dfrac{0.15}{0.85} = 0.176$.

**Answer:** $\boxed{H = 0.65,\; \rho_k \sim Ck^{-0.7},\; \rho_1 = 0.176}$.
:::
:::
