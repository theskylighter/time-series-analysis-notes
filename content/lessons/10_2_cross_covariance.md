**The cross-covariance $\gamma_{ij}(l)$ measures how series $i$ today moves with series $j$ some $l$ steps later. Unlike an ordinary autocovariance it is not symmetric in $l$, and that asymmetry is exactly what tells you which series leads.** This lesson defines it, proves the one symmetry it does have, and builds vector white noise from it.

*You need:* [10.1 The Matrix Toolkit](/10_1_matrix_toolkit) and [3.1 Shock Bookkeeping](/03_1_shock_bookkeeping).

## The Problem: The Covariance Matrix Is Blind to Time

The covariance matrix $\Sigma$ from [the matrix toolkit](/10_1_matrix_toolkit) only compares the series **at the same moment**. Suppose sales of umbrellas today respond to rainfall *two days ago*. Then:

- $\text{Cov}(\text{rain}_t, \text{umbrellas}_t)$ may be zero, so $\Sigma$ shows nothing.
- The relationship lives between $\text{rain}_t$ and $\text{umbrellas}_{t+2}$, which $\Sigma$ never looks at.
- And even if you spot a link, you need to know its **direction**: does rain lead umbrellas, or the other way round?

We need a covariance across *both* series and *time*.

## The Idea: Series i Now, Series j Later

For a stationary vector $Y_t = (y_{1t}, \dots, y_{kt})'$ with mean $\mu$, the slides define

$$\gamma_{ij}(l) = \text{Cov}(y_{it},\ y_{j,t+l}).$$

Read it as **"series $i$ today with series $j$, $l$ steps later"**. Collect all pairs into the **lag-$l$ cross-covariance matrix**

$$\Gamma(l) = E\big[(Y_t - \mu)(Y_{t+l} - \mu)'\big],$$

whose entry $(i,j)$ is $\gamma_{ij}(l)$.

- The **diagonal** entries $\gamma_{ii}(l)$ are the ordinary autocovariances you already know.
- $\Gamma(0) = \Sigma$, which is symmetric.
- For $l \ne 0$, $\Gamma(l)$ is usually **not** symmetric: "rain today with umbrellas in two days" is a different number from "umbrellas today with rain in two days".

The **cross-correlation** scales each entry: $\rho_{ij}(l) = \frac{\gamma_{ij}(l)}{\sqrt{\gamma_{ii}(0)\gamma_{jj}(0)}}$, or in matrix form $\rho(l) = V^{-1/2}\Gamma(l)V^{-1/2}$ with $V = \text{diag}(\gamma_{11}(0), \dots, \gamma_{kk}(0))$.

:::analogy
A drummer and a dancer. If the dancer always moves one beat after the drum, then "drum now, dancer one beat later" is strongly correlated, while "dancer now, drum one beat later" is not. The cross-correlation at $+1$ and at $-1$ differ, and the side where the spike appears tells you who is following whom.
:::

## The One Symmetry: Γ(−l) = Γ(l)′

Although $\Gamma(l)$ is not symmetric, flipping the sign of the lag and swapping the series gives the same number:

:::formula ccov-symmetry | Cross-covariance symmetry
$$\gamma_{ij}(l) = \gamma_{ji}(-l), \qquad\text{that is}\qquad \Gamma(-l) = \Gamma(l)'.$$

*Derive it:* rename the time index: with $s = t + l$, $\text{Cov}(y_{it}, y_{j,t+l}) = \text{Cov}(y_{js}, y_{i,s-l})$.
:::

:::try $\Gamma(1) = \begin{pmatrix} 0.3 & 0.5 \\ 0.1 & 0.2 \end{pmatrix}$. Find $\Gamma(-1)$ and $\gamma_{12}(-1)$.
:::ans
**Step 1.** $\Gamma(-1) = \Gamma(1)' = \begin{pmatrix} 0.3 & 0.1 \\ 0.5 & 0.2 \end{pmatrix}$.

**Step 2.** $\gamma_{12}(-1)$ is entry $(1,2)$ of $\Gamma(-1)$: $0.1$.

**Step 3. Check by renaming:** $\gamma_{12}(-1) = \gamma_{21}(1)$, entry $(2,1)$ of $\Gamma(1)$, which is $0.1$ ✓.
:::
:::

### The proof is a renaming

1. Start from the definition: $\gamma_{ij}(l) = \text{Cov}(y_{it},\ y_{j,t+l})$.
2. Covariance does not care about order: $= \text{Cov}(y_{j,t+l},\ y_{it})$.
3. Rename the time $s = t + l$, so $t = s - l$: $= \text{Cov}(y_{js},\ y_{i,s-l})$.
4. This is "series $j$ at time $s$ with series $i$ at time $s + (-l)$", which is $\gamma_{ji}(-l)$ **by stationarity** (only the gap between the times matters, not where they sit).

Entry $(i,j)$ of $\Gamma(l)$ equals entry $(j,i)$ of $\Gamma(-l)$: that is what a transpose does. Step 4 is where the marks are: say that stationarity lets you shift the time origin.

**Why it is useful:** you only ever need $\Gamma(l)$ for $l \ge 0$. Negative lags are transposes.

## Reading Who Leads Whom

With the convention $\gamma_{ij}(l) = \text{Cov}(y_{it}, y_{j,t+l})$:

| Pattern | Meaning |
|---|---|
| $\rho_{ij}(l) \ne 0$ for some $l > 0$ | series $i$ today relates to series $j$ in the future: **$y_i$ leads $y_j$** |
| $\rho_{ij}(l) \ne 0$ for some $l < 0$ | equivalently $\rho_{ji}(\lvert l\rvert) \ne 0$: $y_j$ leads $y_i$ |
| non-zero at both signs | **feedback** |
| only $\rho_{ij}(0) \ne 0$ | purely contemporaneous link |
| zero everywhere | no linear dependence |

### Discover it: X leads Y by 2

Let $X_t, e_t \sim WN(0,1)$ be independent and $Y_t = X_{t-2} + e_t$. Find $\text{Corr}(Y_{t+k}, X_t)$ for every $k$.

1. **Variances.** $\text{Var}(X_t) = 1$, $\text{Var}(Y_t) = 1 + 1 = 2$.
2. **Shock lists** ([shock bookkeeping](/03_1_shock_bookkeeping)). $Y_{t+k} = X_{t+k-2} + e_{t+k}$. It shares a shock with $X_t$ only when $t + k - 2 = t$, i.e. $k = 2$, with coefficients $1$ and $1$. The $e$ terms are independent of $X$, so they contribute nothing.
3. **Answer.** $\text{Cov}(Y_{t+2}, X_t) = 1$ and zero at every other $k$, so

$$\text{Corr}(Y_{t+2}, X_t) = \frac{1}{\sqrt{2\times 1}} = 0.707.$$

A single spike at $+2$: **$X$ leads $Y$ by 2 periods**. In the $\gamma_{ij}$ notation with $y_1 = X$, $y_2 = Y$, this is $\rho_{12}(2) = 0.707$, while $\rho_{21}(2) = 0$. The plot is lopsided, unlike an ACF, which is always symmetric in $k$.

Here is what "x leads y" looks like on paths, and in the cross-correlations:

<<SVG:lead_lag>>

## Stationarity Must Hold Jointly

A vector process is weakly stationary when $E(Y_t) = \mu$ is constant and $\Gamma(l)$ depends only on $l$, **including the cross terms**. Each component being stationary on its own is not enough.

**Counterexample.** $y_{1t} = e_t$ and $y_{2t} = (-1)^te_t$ with $e_t \sim WN(0,1)$. Each component is white noise. But

$$\text{Cov}(y_{1t}, y_{2t}) = (-1)^t\,\text{Var}(e_t) = (-1)^t,$$

which flips between $+1$ and $-1$ with $t$. The cross-covariance depends on $t$, so the **vector** is not stationary.

## Vector White Noise

A vector process $e_t$ is **vector white noise**, $e_t \sim WN(0, \Sigma)$, if it has mean $0$ and

:::formula vwn | Vector white noise
$$\Gamma(0) = \Sigma, \qquad \Gamma(l) = 0 \text{ for all } l \ne 0.$$

*Derive it:* each component is white noise and uncorrelated across time, but the series may be correlated with each other at the same time.
:::

Two points to notice:

- $\Sigma$ **need not be diagonal**. The components may be correlated at the same moment.
- At every non-zero lag, **all** entries vanish: no autocorrelation *and* no lead–lag between components.

**Correlated components are fine.** With $u_t, v_t$ independent $WN(0,1)$, let $e_t = (u_t,\ 0.6u_t + 0.8v_t)'$. Then $\Gamma(0) = \begin{pmatrix} 1 & 0.6 \\ 0.6 & 1 \end{pmatrix}$ (since $0.36 + 0.64 = 1$), and at any other lag every product involves $u$ or $v$ at two different times, so $\Gamma(l) = 0$. This is vector white noise.

**Componentwise white noise is not vector white noise.** Let $Y_t = (u_t,\ u_{t-1})'$. Each component alone is $WN(0,1)$, and $\Gamma(0) = I$. But

$$\gamma_{12}(1) = \text{Cov}(y_{1t},\ y_{2,t+1}) = \text{Cov}(u_t,\ u_t) = 1 \ne 0.$$

Component 1 today *is* component 2 tomorrow: $y_1$ predicts $y_2$ perfectly one step ahead. Not vector white noise. Always check the cross-correlations at non-zero lags, not just each ACF.

:::try $e_t$, $u_t$ are independent WN(0, 1). Is $(y_{1t}, y_{2t}) = (e_t,\ 0.5e_t + u_t)$ vector white noise? What about $(e_t,\ e_{t-1})$?
:::ans
**Step 1. First pair:** $\Gamma(0) = \begin{pmatrix} 1 & 0.5 \\ 0.5 & 1.25 \end{pmatrix}$, and every lag $l \ne 0$ pairs different dates, so $\Gamma(l) = 0$. **Yes**: $\Sigma$ need not be diagonal.

**Step 2. Second pair:** each component alone is white noise, but $\gamma_{12}(1) = \text{Cov}(y_{1t}, y_{2,t+1}) = \text{Cov}(e_t, e_t) = 1 \ne 0$.

**Step 3.** **Not** vector white noise: $y_1$ leads $y_2$ by one period.
:::
:::

## Reading a Sample CCF Safely

The sample version uses divisor $T$: $\hat\Gamma(l) = \frac1T\sum_{t=1}^{T-l}(Y_t - \bar Y)(Y_{t+l} - \bar Y)'$. If the series are vector white noise, each $\hat\rho_{ij}(l)$ is roughly $N(0, 1/T)$, so $\pm 2/\sqrt T$ is an approximate 95% band.

That band is **too narrow when either series is autocorrelated**. For two *independent* AR(1) series with $\phi = 0.9$ each, Bartlett's formula inflates the variance of $\hat\rho_{xy}(k)$ by the factor $\frac{1 + 0.81}{1 - 0.81} \approx 9.5$. With $T = 100$ the honest band is about $\pm 0.62$, not $\pm 0.2$, so you would "find" many spurious lead–lag spikes.

**The fix is prewhitening:** fit an AR model to one series (say $X$), filter **both** series with that same AR filter, then compute the CCF of the filtered series. The filter removes $X$'s own memory so that the cross-correlations reflect only the genuine link. The same idea powers the [Haugh–Pierce test](/11_4_granger_causality).

:::warn
**R's convention is the other way round.** `ccf(x, y)` at lag $k$ estimates $\text{Corr}(x_{t+k},\ y_t)$. So the lecture's $\rho_{ij}(l) = \text{Corr}(y_{it}, y_{j,t+l})$ equals `ccf(y_j, y_i)` at lag $l$. Always check which series is shifted before saying who leads.
:::

:::key
- $\gamma_{ij}(l) = \text{Cov}(y_{it}, y_{j,t+l})$: series $i$ now, series $j$ later. $\Gamma(0) = \Sigma$.
- $\Gamma(l)$ is not symmetric, but $\Gamma(-l) = \Gamma(l)'$ (rename $s = t + l$, use stationarity).
- A spike in $\rho_{ij}(l)$ at $l > 0$ means $y_i$ leads $y_j$; spikes on both sides mean feedback.
- Stationarity must hold jointly; time-varying cross-covariances break it.
- Vector WN: $\Gamma(0) = \Sigma$ (any, can be non-diagonal), $\Gamma(l) = 0$ otherwise. Componentwise WN does not imply vector WN.
- Prewhiten before reading a sample CCF, and check R's lag convention.
:::

:::mistakes
- Assuming the CCF is symmetric like the ACF. $\rho_{ij}(l) \ne \rho_{ij}(-l)$ in general; only $\rho_{ij}(l) = \rho_{ji}(-l)$ holds.
- Mixing conventions. $\text{Corr}(Y_{t+k}, X_t)$ and $\text{Corr}(y_{it}, y_{j,t+l})$ shift different series. Write the definition down before interpreting a spike.
- Calling a vector white noise only if $\Sigma$ is diagonal. Contemporaneous correlation is allowed.
- Declaring "each component is stationary, so the vector is stationary".
- Reading raw sample cross-correlations of autocorrelated series against $\pm 2/\sqrt T$.
:::

:::exam
- "Show that $\Gamma(-l) = \Gamma(l)'$." Four lines with the renaming $s = t + l$ and the word *stationarity*.
- "$Y_t = X_t + 0.5X_{t-1}$, find $\rho_{YX}(k)$; which series leads?" Shock bookkeeping, then the lead–lag table.
- "Given $\Gamma(0)$ and $\Gamma(1)$, find $\Gamma(-1)$ and $\rho(1)$; who leads?"
- "Is $(u_t, u_{t-1})'$ vector white noise?" The classic trap.
- "Why prewhiten before a cross-correlation analysis?"
:::

:::def
For a jointly stationary vector process $Y_t$ with mean $\mu$, the **cross-covariance matrix** at lag $l$ is $\Gamma(l) = E[(Y_t - \mu)(Y_{t+l} - \mu)']$, with entries $\gamma_{ij}(l) = \text{Cov}(y_{it}, y_{j,t+l})$; it satisfies $\Gamma(-l) = \Gamma(l)'$. A process $e_t$ is **vector white noise**, $WN(0,\Sigma)$, if $E(e_t) = 0$, $\Gamma(0) = \Sigma$ and $\Gamma(l) = 0$ for all $l \ne 0$.
:::

## Quick Check

:::q Q1 · $X_t \sim WN(0,1)$ and $Y_t = X_t + 0.5X_{t-1}$. Find $\text{Corr}(Y_{t+k}, X_t)$ for all $k$. Who leads?
:::ans
**Step 1. Variances:** $\text{Var}(X) = 1$; $\text{Var}(Y) = 1 + 0.5^2 = 1.25$ (two uncorrelated shocks).

**Step 2. Which $Y_{t+k}$ contain $X_t$?** $Y_{t+k} = X_{t+k} + 0.5X_{t+k-1}$:
- $k = 0$: $Y_t = X_t + 0.5X_{t-1}$ contains $X_t$ with weight 1, so $\text{Cov} = 1$;
- $k = 1$: $Y_{t+1} = X_{t+1} + 0.5X_t$ contains $X_t$ with weight 0.5, so $\text{Cov} = 0.5$;
- any other $k$: $X_t$ is not in $Y_{t+k}$, so $\text{Cov} = 0$ (white noise).

**Step 3. Correlations** (divide by $\sqrt{1 \times 1.25} = 1.118$):
- $k = 0$: $1/1.118 = 0.894$
- $k = 1$: $0.5/1.118 = 0.447$
- otherwise 0.

**Answer:** non-zero at $k = 0$ and at the positive lag $k = 1$: **$X$ leads $Y$** (plus a same-time link).
:::
:::

:::q Q2 · A stationary bivariate process has $\Gamma(0) = \text{diag}(1, 4)$ and $\Gamma(1) = \begin{pmatrix} 0.3 & 0.5 \\ 0.1 & 0.2 \end{pmatrix}$. Find $\Gamma(-1)$ and $\rho(1)$. Who leads?
:::ans
**Step 1. Symmetry rule:** $\Gamma(-1) = \Gamma(1)'$ (swap rows and columns):
$$\Gamma(-1) = \begin{pmatrix} 0.3 & 0.1 \\ 0.5 & 0.2 \end{pmatrix}.$$

**Step 2. Scale to correlations.** Divide entry $(i, j)$ by $\sqrt{\gamma_{ii}(0)\gamma_{jj}(0)}$ with $\gamma_{11}(0) = 1$, $\gamma_{22}(0) = 4$:
- $(1,1)$: $0.3/\sqrt{1 \cdot 1} = 0.30$
- $(1,2)$: $0.5/\sqrt{1 \cdot 4} = 0.25$
- $(2,1)$: $0.1/\sqrt{4 \cdot 1} = 0.05$
- $(2,2)$: $0.2/\sqrt{4 \cdot 4} = 0.05$

$$\rho(1) = \begin{pmatrix} 0.30 & 0.25 \\ 0.05 & 0.05 \end{pmatrix}.$$

**Step 3. Read it:** $\rho_{12}(1) = 0.25$ is much larger than $\rho_{21}(1) = 0.05$.

**Answer:** $y_1$ mainly **leads** $y_2$, with weak feedback.
:::
:::

:::q Q3 · Each of $y_{1t}$ and $y_{2t}$ passes a white-noise test on its own. Can you conclude the pair is vector white noise?
:::ans
**Step 1. What vector white noise needs:** $\Gamma(l) = 0$ for every $l \ne 0$: the own autocovariances **and** the cross-covariances at non-zero lags.

**Step 2. What the separate tests check:** only the diagonal entries $\gamma_{11}(l)$, $\gamma_{22}(l)$.

**Step 3. Counterexample.** Let $u_t$ be white noise and take $y_{1t} = u_t$, $y_{2t} = u_{t-1}$. Each is white noise on its own, but $\text{Cov}(y_{2,t+1}, y_{1t}) = \text{Cov}(u_t, u_t) = 1$: the first component predicts the second perfectly one step later.

**Answer:** **no**. You must also check the cross-correlations at non-zero lags.
:::
:::
