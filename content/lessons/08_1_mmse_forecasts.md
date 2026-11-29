**The best forecast of a future value is the average of all the futures that could still happen, given what you know today. Its error is made only of the shocks that have not arrived yet, so you can write down its variance and a prediction interval.** This lesson proves both facts and turns them into a three-line recipe for AR, MA and ARMA models.

*You need:* [3.4 The Future-News Rule](/03_4_future_news), [4.3 ψ-weights](/04_3_arma_weights) and [0.4 Sums of Shocks](/00_4_white_noise) (variance $= \sigma^2 \times$ sum of squared weights).

## The Problem: "Forecast the Next Three Values"

You have fitted $Y_t = 2 + 0.6Y_{t-1} + a_t$ and the last observation is $y_n = 8$. The exam asks for $\hat Y_n(1)$, $\hat Y_n(2)$, $\hat Y_n(3)$ and a 95% interval for $Y_{n+2}$.

Some questions you have to settle first:

- "Best" in what sense? There are many ways to guess a number.
- What do you do with $a_{n+1}$, a shock that hasn't happened yet?
- Why not just say "the next value will be 8 again"?
- How wide should the interval be, and why should it grow with the horizon?

A note on notation before we start. The forecasting slides call the shocks $a_t$ (the same thing as $e_t$ in earlier chapters), and they write MA terms with a **minus sign**: $Y_t = \dots + a_t - \theta_1 a_{t-1} - \dots - \theta_q a_{t-q}$. This lesson follows the slides. So $\theta_1 = 0.4$ means the model contains $-0.4a_{t-1}$.

Two more symbols:

- The **forecast origin** $n$ is the last time you have data for.
- The **lead time** $l$ is how many steps ahead you look. $\hat Y_n(l)$ means "the forecast of $Y_{n+l}$ made at time $n$".

## The Idea: Average Over the Futures You Can't Rule Out

Standing at time $n$, the future value $Y_{n+l}$ is still random. Some of what will make it up is already known (past values and past shocks). The rest is news that hasn't arrived. The fairest single number is the **centre** of all the futures that are still possible: the conditional mean $E(Y_{n+l} \mid Y_n, Y_{n-1}, \dots)$.

"Best" here means **minimum mean squared error (MMSE)**: the guess $g$ that makes $E(Y - g)^2$ as small as possible. The conditional mean wins that contest, and you can prove it in three lines.

:::analogy
You must name one arrival time for a train that is usually 4, 6, 8 or 10 minutes late (all equally likely), and you are fined the **square** of your miss. Say "7 minutes", the average. Saying 8 makes you closer when the train is very late but further off the rest of the time, and because misses are squared, being far off costs more than being close saves. The average balances the misses on both sides.
:::

Check the analogy with numbers. The average of the four delays is 7, and the expected squared miss for a few guesses is:

| Guess $g$ | 5 | 6 | 7 | 8 | 10 |
|---|---|---|---|---|---|
| $E(\text{delay} - g)^2$ | 9 | 6 | **5** | 6 | 14 |

The smallest value is at the mean, and each guess costs exactly $5 + (7 - g)^2$. The 5 is the unavoidable spread of the delays; the second part is the penalty for missing the centre. That is the whole proof in miniature.

## The Proof: Why the Conditional Mean Is Best

Let $m = E(Y \mid \text{data})$ and let $g$ be any guess you can compute from the data.

1. Add and subtract $m$: $Y - g = (Y - m) + (m - g)$.
2. Square and take the conditional expectation:

$$E[(Y-g)^2 \mid \text{data}] = E[(Y-m)^2 \mid \text{data}] + 2(m-g)\,E[Y - m \mid \text{data}] + (m-g)^2$$

3. The middle term vanishes. Given the data, $m - g$ is a fixed number, so it comes out of the expectation, and $E[Y - m \mid \text{data}] = m - m = 0$ by the definition of $m$.
4. What is left:

$$E[(Y-g)^2 \mid \text{data}] = \text{Var}(Y \mid \text{data}) + (m - g)^2$$

The first term does not depend on your guess at all. The second is a square, so it is never negative, and it is zero only when $g = m$. Hence

:::formula mmse | Best forecast is the conditional mean
$$\hat Y_n(l) = E(Y_{n+l} \mid Y_n, Y_{n-1}, \dots)$$

*Derive it:* the MSE of any guess $g$ splits into $\text{Var}(Y \mid \text{data}) + (m - g)^2$, which is smallest at $g = m$.
:::

Step 3 is where the marks are: say *why* the cross term is zero.

:::try Given the data, $Y_{n+1}$ is equally likely to be 4 or 10. Find the MSE of the guesses $g = 7$ and $g = 8$ two ways: directly, and with $\text{Var} + (m - g)^2$.
:::ans
**Step 1. Conditional mean and variance:** $m = \frac{4 + 10}{2} = 7$; deviations are $\pm 3$, so $\text{Var} = 9$.

**Step 2. Directly:** $g = 7$: $\frac{(4-7)^2 + (10-7)^2}{2} = 9$. $g = 8$: $\frac{16 + 4}{2} = 10$.

**Step 3. With the formula:** $9 + (7 - 7)^2 = 9$ and $9 + (7 - 8)^2 = 10$ ✓. Any guess other than the mean adds its squared distance from the mean.
:::
:::

## The Recipe: What Happens to Each Piece

Write the model at time $n + l$. Then take conditional expectations piece by piece, using the [future-news rule](/03_4_future_news):

| Piece in the equation | Replace it by | Why |
|---|---|---|
| future shock $a_{n+j}$, $j > 0$ | $0$ | news not yet arrived; white noise has mean 0 and is unrelated to the past |
| past shock $a_{n}, a_{n-1}, \dots$ | the residual $\hat a_n, \hat a_{n-1}, \dots$ | already happened, so it is known |
| future value $Y_{n+j}$, $j > 0$ | its own forecast $\hat Y_n(j)$ | best guess of an unknown value |
| past value $Y_n, Y_{n-1}, \dots$ | the observed $y_n, y_{n-1}, \dots$ | known |

That's all you do in a numerical. Three models show the three patterns you need to recognise.

### AR(1): forecasts decay to the mean

$Y_t = 2 + 0.6Y_{t-1} + a_t$, $\sigma_a^2 = 1$, $y_n = 8$. The mean is $\mu = \frac{2}{1 - 0.6} = 5$ (see [the AR(1) lesson](/03_6_ar1_random_walk)).

- $\hat Y_n(1) = 2 + 0.6(8) + E(a_{n+1}) = 2 + 4.8 + 0 = 6.8$.
- $\hat Y_n(2) = 2 + 0.6\,\hat Y_n(1) = 2 + 0.6(6.8) = 6.08$. Here $Y_{n+1}$ is unknown, so it is replaced by its forecast.
- $\hat Y_n(3) = 2 + 0.6(6.08) = 5.648$.

Spot the pattern by subtracting the mean: $8 - 5 = 3$, then $6.8 - 5 = 1.8 = 0.6 \times 3$, then $6.08 - 5 = 1.08 = 0.6^2 \times 3$. Each step keeps a fraction $\phi$ of the gap:

$$\hat Y_n(l) = \mu + \phi^l\,(y_n - \mu) = 5 + 3(0.6)^l$$

The forecast slides back to the mean geometrically.

:::formula ar1-forecast | AR(1) forecast
$$\hat Y_n(l) = \mu + \phi^l\,(y_n - \mu)$$

*Derive it:* replace each future shock by its mean 0. Every step keeps a fraction $\phi$ of the gap from the mean, so after $l$ steps $\phi^l$ of it is left.
:::

:::try AR(1) with $\mu = 20$, $\phi = 0.8$ and last value $y_n = 25$. Find $\hat Y_n(1)$, $\hat Y_n(2)$, $\hat Y_n(3)$ and the long-run forecast.
:::ans
**Step 1. The gap from the mean** is $25 - 20 = 5$; each step keeps $80\%$ of it.

**Step 2.** $\hat Y_n(1) = 20 + 0.8(5) = 24$, $\hat Y_n(2) = 20 + 0.64(5) = 23.2$, $\hat Y_n(3) = 20 + 0.512(5) = 22.56$.

**Step 3.** As $l \to \infty$, $0.8^l \to 0$, so the forecast settles at the mean, $20$.
:::
:::

### MA(q): forecasts hit the mean after q steps

$Y_t = 10 + a_t - 0.5a_{t-1} + 0.3a_{t-2}$ (so $\theta_1 = 0.5$, $\theta_2 = -0.3$ in the minus convention). The last residuals are $\hat a_n = 1.2$ and $\hat a_{n-1} = -0.8$.

- $\hat Y_n(1) = 10 + 0 - 0.5(1.2) + 0.3(-0.8) = 10 - 0.6 - 0.24 = 9.16$. Both old shocks are known.
- $\hat Y_n(2) = 10 + 0 - 0.5(0) + 0.3(1.2) = 10.36$. Now $a_{n+1}$ is in the future, so it becomes 0.
- $\hat Y_n(l) = 10$ for $l \ge 3$. Every shock in $Y_{n+3}$ is in the future.

An MA($q$) remembers only $q$ old shocks, so after $q$ steps there is nothing known left to use, and the forecast **jumps** to the mean. For an MA(1), the forecasts for $l = 2, 3, \dots$ are all identical (a STAT 520 multiple-choice question).

### ARMA(1,1): MA part first, then pure AR decay

$Y_t = 0.7Y_{t-1} + a_t - 0.4a_{t-1}$. Write it at $n+1$ and at $n+2$:

- $\hat Y_n(1) = 0.7y_n - 0.4\hat a_n$. With $y_n = 5$ and $\hat a_n = 1$: $3.5 - 0.4 = 3.1$.
- $\hat Y_n(2) = 0.7\hat Y_n(1) - 0.4 \times 0 = 2.17$, because the shock $a_{n+1}$ is now in the future.
- $\hat Y_n(l) = 0.7\,\hat Y_n(l-1)$ from then on: $1.519, \dots$ toward the mean 0.

The MA part only matters for the first $q$ steps; after that the forecast behaves like the AR part.

## How Wrong Will It Be? The Shock Form

To measure the error, write the model as a list of shocks (its MA(∞) or **ψ-weight** form, from [unrolling](/03_3_unrolling) and [ψ-weights](/04_3_arma_weights)):

$$Y_{n+l} = \mu + a_{n+l} + \psi_1 a_{n+l-1} + \dots + \psi_{l-1}a_{n+1} + \psi_l a_n + \psi_{l+1}a_{n-1} + \cdots$$

Split the list at time $n$:

- $a_{n+l}, \dots, a_{n+1}$ have **not happened yet**. The forecast replaces them by 0.
- $a_n, a_{n-1}, \dots$ are **known**. The forecast keeps them exactly.

So the forecast is $\hat Y_n(l) = \mu + \psi_l a_n + \psi_{l+1}a_{n-1} + \cdots$, and the error is exactly the part that was thrown away:

:::formula forecast-error | l-step forecast error
$$e_n(l) = Y_{n+l} - \hat Y_n(l) = \sum_{i=0}^{l-1}\psi_i\, a_{n+l-i}, \qquad \psi_0 = 1$$

*Derive it:* write $Y_{n+l}$ in shock form. The forecast keeps the shocks known at time $n$, so the error is made of the future shocks $a_{n+1}, \dots, a_{n+l}$.
:::

Now [shock bookkeeping](/03_1_shock_bookkeeping) gives the mean and variance at once:

- $E[e_n(l)] = 0$, because every shock has mean 0. The forecast is **unbiased**.
- $\text{Var}[e_n(l)] = \sigma_a^2\sum_{i=0}^{l-1}\psi_i^2$: variance = $\sigma^2$ times the sum of squared coefficients, since different shocks are uncorrelated.

Three consequences you should be able to state:

1. **One step ahead**, the error is just the next shock: $e_n(1) = a_{n+1}$, variance $\sigma_a^2$.
2. **Each extra step adds one more term** $\sigma_a^2\psi_{l-1}^2$, so intervals widen with $l$.
3. **Far ahead**, the sum becomes the whole list: $\sigma_a^2\sum_{i=0}^{\infty}\psi_i^2 = \gamma_0$, the variance of the series itself. At the same time $\hat Y_n(l) \to \mu$. Far ahead you know nothing beyond the mean, so ARMA forecasting is a **short-term** tool.

:::try MA(1) $Y_t = a_t - 0.6a_{t-1}$ (minus convention). Write $e_n(1)$ and $e_n(2)$ in shocks and find their variances.
:::ans
**Step 1. ψ-weights:** $\psi_0 = 1$, $\psi_1 = -0.6$, and $\psi_i = 0$ after that.

**Step 2.** $e_n(1) = a_{n+1}$, variance $\sigma_a^2$.

**Step 3.** $e_n(2) = a_{n+2} - 0.6a_{n+1}$, variance $\sigma_a^2(1 + 0.36) = 1.36\sigma_a^2$. It stays $1.36\sigma_a^2$ for every $l \ge 2$.
:::
:::

### The AR(1) numbers

For AR(1), $\psi_i = \phi^i$, so with $\phi = 0.6$ and $\sigma_a^2 = 1$ the variance adds $1, 0.36, 0.1296, \dots$. A 95% **prediction interval** (PI) for Gaussian shocks is

:::formula forecast-interval | 95% forecast interval
$$\hat Y_n(l) \pm 1.96\,\sigma_a\sqrt{\textstyle\sum_{i=0}^{l-1}\psi_i^2}$$

*Derive it:* the error variance is $\sigma_a^2\sum_{i<l}\psi_i^2$; go 1.96 standard deviations either side.
:::

| $l$ | $\hat Y_n(l)$ | $\text{Var}[e_n(l)]$ | 95% PI |
|---|---|---|---|
| 1 | 6.800 | 1.000 | (4.84, 8.76) |
| 2 | 6.080 | 1.360 | (3.79, 8.37) |
| 3 | 5.648 | 1.490 | (3.26, 8.04) |
| 4 | 5.389 | 1.536 | (2.96, 7.82) |
| 5 | 5.233 | 1.553 | (2.79, 7.68) |
| ∞ | 5.000 | 1.5625 | (2.55, 7.45) |

The limit is $\frac{\sigma_a^2}{1 - \phi^2} = \frac{1}{0.64} = 1.5625 = \gamma_0$. In closed form, by the [geometric series](/03_3_unrolling):

$$\text{Var}[e_n(l)] = \sigma_a^2\,\frac{1 - \phi^{2l}}{1 - \phi^2} \;\to\; \frac{\sigma_a^2}{1-\phi^2} = \gamma_0$$

Watch the fan open: each step adds one more shock's worth of variance, and the band stops growing at the series' own spread.

<<ANIM:forecast_fan>>

:::try AR(1) with $\phi = 0.5$, $\sigma_a = 2$ and $\hat Y_n(2) = 12$. Find the 95% interval for $Y_{n+2}$.
:::ans
**Step 1.** $\psi_0 = 1$, $\psi_1 = 0.5$, so $\sum_{i<2}\psi_i^2 = 1.25$.

**Step 2.** Error variance $= 4 \times 1.25 = 5$; standard deviation $\sqrt5 = 2.236$.

**Step 3.** $12 \pm 1.96 \times 2.236 = 12 \pm 4.38$, that is $(7.62,\ 16.38)$.
:::
:::

### ψ-weights you will need

- **ARMA(1,1)** $Y_t = \phi Y_{t-1} + a_t - \theta a_{t-1}$: match powers of $B$ in $(1 - \phi B)\psi(B) = 1 - \theta B$. The $B^1$ terms give $\psi_1 - \phi = -\theta$, so $\psi_1 = \phi - \theta$; the higher powers give $\psi_j = \phi\psi_{j-1}$, so $\psi_j = \phi^{j-1}(\phi - \theta)$. For $\phi = 0.7$, $\theta = 0.4$: $\psi = 0.3, 0.21, 0.147, \dots$, and $\text{Var}[e_n(2)] = \sigma_a^2(1 + 0.3^2) = 1.09\sigma_a^2$. The limit is $1 + \frac{0.09}{0.51} = 1.176$ times $\sigma_a^2$.
- **AR(2)**: $\psi_1 = \phi_1$, $\psi_j = \phi_1\psi_{j-1} + \phi_2\psi_{j-2}$.
- **MA(q)**: the ψ's are just the MA coefficients with their signs, $\psi_j = -\theta_j$, and zero after $q$. For the MA(2) above, $\psi_1 = -0.5$, $\psi_2 = 0.3$, so the variances $\sum_{j=0}^{l-1}\psi_j^2$ (in units of $\sigma_a^2$) are $1$ for $l = 1$, $1 + 0.25 = 1.25$ for $l = 2$, $1 + 0.25 + 0.09 = 1.34$ for $l = 3$, and $1.34$ from then on, since $\psi_3 = \psi_4 = \cdots = 0$. They stop growing after $q$ steps, just like the forecasts stop changing.

## The Random Walk: When "Same as Today" Is Optimal

For $Y_t = Y_{t-1} + a_t$, the recipe gives $\hat Y_n(1) = y_n$, and then $\hat Y_n(l) = \hat Y_n(l-1) = y_n$ for every $l$. All $\psi_i = 1$, so

:::formula rw-forecast-var | Random walk forecast-error variance
$$\text{Var}[e_n(l)] = l\,\sigma_a^2$$

*Derive it:* every $\psi_i = 1$, so the sum of $l$ squared weights is $l$.
:::

which grows **without bound**: there is no mean to settle at. So the **naive forecast** "tomorrow = today" is exactly the MMSE forecast for a random walk.

For a *stationary* AR(1) it is not. The naive forecast ignores the pull back to $\mu$. In the example above, guessing 8 at $l = 2$ costs its error variance plus the squared bias: $1.36 + (8 - 6.08)^2 = 5.05$, compared with 1.36 for the MMSE forecast. (The slides confirmed this by simulating 20,000 futures: 5.03 vs 1.34.)

:::try A random walk with $\sigma_a^2 = 4$ ends at $y_n = 50$. Give the forecast and 95% interval 9 steps ahead.
:::ans
**Step 1. Forecast:** every future shock has mean 0, so $\hat Y_n(9) = 50$.

**Step 2. Variance:** $9 \times 4 = 36$, standard deviation $6$.

**Step 3. Interval:** $50 \pm 1.96 \times 6 = 50 \pm 11.76$, that is $(38.24,\ 61.76)$. One step ahead it would be only $50 \pm 3.92$.
:::
:::

:::key
- The MMSE forecast is the conditional mean, because $E(Y-g)^2 = \text{Var}(Y \mid \text{data}) + (m-g)^2$.
- Recipe: future shocks → 0, past shocks → residuals, future $Y$'s → their forecasts.
- AR forecasts decay geometrically to $\mu$: $\hat Y_n(l) = \mu + \phi^l(y_n - \mu)$. MA($q$) forecasts equal $\mu$ after $q$ steps. ARMA behaves like its AR part after $q$ steps.
- Error $e_n(l) = \sum_{i<l}\psi_i a_{n+l-i}$: unbiased, variance $\sigma_a^2\sum_{i<l}\psi_i^2$, rising to $\gamma_0$.
- 95% PI: $\hat Y_n(l) \pm 1.96\,\sigma_a\sqrt{\sum_{i<l}\psi_i^2}$; one step: $\pm 1.96\sigma_a$.
- Random walk: naive forecast is optimal and the error variance $l\sigma_a^2$ grows forever.
:::

:::mistakes
- Forecasting $\phi^l y_n$ when the model has a constant. The forecast decays toward $\mu$, not toward 0: use $\mu + \phi^l(y_n - \mu)$.
- Replacing **past** shocks by 0. Only future shocks become 0; past ones are the residuals $\hat a_n$.
- Getting the MA signs wrong. In the slides' convention $Y_t = a_t - \theta a_{t-1}$, so $\theta = 0.4$ contributes $-0.4\hat a_n$. R's `arima` uses $+\theta$, so the same model has `ma = -0.4` there.
- Writing the interval with $\sigma_a^2$ instead of $\sigma_a$, or forgetting the square root of the sum.
- Saying the error variance grows forever for a stationary model. It levels off at $\gamma_0$; only non-stationary models (random walk, ARIMA) have ever-widening intervals.
- The slides write the long-run limit as "$n \to \infty$"; it is the lead time $l$ that grows, with the origin $n$ fixed.
:::

:::exam
- "Show that the minimum MSE forecast is the conditional expectation" (mock Q13a): the add-and-subtract proof, stating why the cross term is zero.
- "$Y_t = 3 + 0.5Y_{t-1} + a_t$, $\sigma_a^2 = 4$, $y_n = 10$: find $\hat Y_n(1), \hat Y_n(2), \hat Y_n(3)$ and a 95% PI for $Y_{n+2}$" (slide exercise).
- "Derive $\psi_j$ and $\text{Var}[e_n(2)]$ for ARMA(1,1)" and "show the AR(1) forecast error variance tends to $\sigma_a^2/(1-\phi^2)$."
- "Why is the naive forecast not MMSE for a stationary AR(1)? When is it?"
- Short answers (MSE 2026, STAT 520): "$E[Y_{t+1} \mid \mathcal F_t]$ for $Y_t = 0.5Y_{t-1} + \epsilon_t$" and "what do the forecast standard errors approach?"
:::

:::def
The **minimum mean squared error forecast** of $Y_{n+l}$ made at origin $n$ is $\hat Y_n(l) = E(Y_{n+l} \mid Y_n, Y_{n-1}, \dots)$. Writing the model as $Y_t = \mu + \sum_{i\ge0}\psi_i a_{t-i}$, the forecast error is $e_n(l) = \sum_{i=0}^{l-1}\psi_i a_{n+l-i}$, with mean 0 and variance $\sigma_a^2\sum_{i=0}^{l-1}\psi_i^2$; a 95% prediction interval is $\hat Y_n(l) \pm 1.96\,\sigma_a\big(\sum_{i=0}^{l-1}\psi_i^2\big)^{1/2}$. For a stationary model, $\hat Y_n(l) \to \mu$ and $\text{Var}[e_n(l)] \to \gamma_0$ as $l \to \infty$.
:::

## Quick Check

:::q Q1 · $Y_t = 3 + 0.5Y_{t-1} + a_t$, $\sigma_a^2 = 4$, $y_n = 10$. Find $\hat Y_n(1), \hat Y_n(2), \hat Y_n(3)$ and a 95% PI for $Y_{n+2}$.
:::ans
**Step 1. Mean:** $\mu = \dfrac{3}{1 - 0.5} = 6$.

**Step 2. Forecasts** (future shocks → 0, future $Y$ → its forecast):
- $\hat Y_n(1) = 3 + 0.5(10) + 0 = 8$
- $\hat Y_n(2) = 3 + 0.5\,\hat Y_n(1) = 3 + 0.5(8) = 7$
- $\hat Y_n(3) = 3 + 0.5(7) = 6.5$

Check with $\mu + \phi^l(y_n - \mu) = 6 + 4(0.5)^l$: $8, 7, 6.5$. ✓ The gap to 6 halves each step.

**Step 3. Error variance at $l = 2$.** $\psi_0 = 1$, $\psi_1 = \phi = 0.5$:
$$\text{Var}[e_n(2)] = \sigma_a^2(\psi_0^2 + \psi_1^2) = 4(1 + 0.25) = 5.$$

**Step 4. Interval:** $7 \pm 1.96\sqrt5 = 7 \pm 1.96(2.236) = 7 \pm 4.38$.

**Answer:** $\boxed{8,\; 7,\; 6.5}$; 95% PI for $Y_{n+2}$: $\boxed{(2.62,\; 11.38)}$.
:::
:::

:::q Q2 · Find $\psi_1, \psi_2, \psi_3$ for $Y_t = 0.5Y_{t-1} + 0.3Y_{t-2} + a_t$ and $\text{Var}[e_n(3)]$ with $\sigma_a^2 = 1$.
:::ans
**Step 1. Recursion for AR(2):** $\psi_0 = 1$, $\psi_1 = \phi_1$, $\psi_j = \phi_1\psi_{j-1} + \phi_2\psi_{j-2}$.

**Step 2. Compute:**
- $\psi_1 = 0.5$
- $\psi_2 = 0.5(0.5) + 0.3(1) = 0.25 + 0.3 = 0.55$
- $\psi_3 = 0.5(0.55) + 0.3(0.5) = 0.275 + 0.15 = 0.425$

**Step 3. Three-step error** uses $\psi_0, \psi_1, \psi_2$ (the shocks $a_{n+3}, a_{n+2}, a_{n+1}$):
$$\text{Var}[e_n(3)] = 1 + 0.5^2 + 0.55^2 = 1 + 0.25 + 0.3025 = 1.5525.$$

**Answer:** $\boxed{\psi = 0.5,\; 0.55,\; 0.425;\; \text{Var}[e_n(3)] = 1.5525}$. ($\psi_3$ is not needed until $l = 4$.)
:::
:::

:::q Q3 · STAT 520. An AR(1) fit reports forecast standard errors 0.704, 0.927, 1.063, …, 1.371 for increasing lead times. What number are they approaching, and why?
:::ans
**Step 1. The error variance at lead $l$:** $\sigma_a^2\sum_{i=0}^{l-1}\psi_i^2$. Each extra step adds one more positive term, so the standard errors rise.

**Step 2. The limit.** As $l \to \infty$ the sum becomes the whole list: $\sigma_a^2\sum_{i\ge0}\psi_i^2 = \gamma_0$, the variance of the series.

**Step 3. Meaning.** Far ahead, the forecast is just the mean $\mu$, and its uncertainty is the full spread of the series.

**Answer:** they approach $\sqrt{\gamma_0}$, the **standard deviation of the series itself** (about 1.37 here).
:::
:::

:::q Q4 · An MA(1) $Y_t = 20 + a_t - 0.5a_{t-1}$ has $\sigma_a = 2$. Give the 95% PI half-widths for $l = 1$ and for all $l \ge 2$.
:::ans
**Step 1. ψ-weights** (minus convention): $\psi_0 = 1$, $\psi_1 = -0.5$, $\psi_j = 0$ for $j \ge 2$.

**Step 2. $l = 1$:** the error is $a_{n+1}$ alone, standard deviation $\sigma_a = 2$; half-width $1.96 \times 2 = 3.92$.

**Step 3. $l \ge 2$:** the error is $a_{n+l} - 0.5a_{n+l-1}$, variance $\sigma_a^2(1 + 0.25) = 4 \times 1.25 = 5$; half-width $1.96\sqrt5 = 1.96 \times 2.236 = 4.38$. Later $\psi$'s are 0, so it stays there.

**Answer:** $\boxed{3.92 \text{ for } l = 1,\; 4.38 \text{ for all } l \ge 2}$. An MA(1) forgets after one step, so for $l \ge 2$ the forecast is just $\mu = 20$.
:::
:::
