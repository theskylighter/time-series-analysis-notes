**Smoothing averages away noise without fitting any model. A simple moving average gives the last $k$ values equal weight; exponential smoothing gives every past value a weight that fades by a factor $(1-\alpha)$ per period, and it turns out to be the optimal forecast for one particular ARIMA model.** This lesson unrolls the exponential smoother to see its weights, finds its "memory length", and proves the ARIMA link.

*You need:* [3.3 Unrolling and the Geometric Series](/03_3_unrolling) and [8.1 The Best Forecast](/08_1_mmse_forecasts).

## The Problem: Noisy Data, No Time to Build a Model

A shop has thousands of products and wants next week's demand for each one. Identifying, estimating and checking an ARIMA model per product (the [Box–Jenkins loop](/07_3_diagnostics)) is far too slow. What it needs is a rule that:

- removes the week-to-week noise so the underlying level shows,
- updates in one line when a new week arrives,
- gives a forecast straight away.

The obvious idea is "average the recent values". But how many values, and should they all count the same?

## The Simple Moving Average (SMA)

Average the last $k$ observations:

:::formula sma | Simple moving average
$$S_t = \frac{Y_t + Y_{t-1} + \dots + Y_{t-k+1}}{k}$$

*Meaning:* the last $k$ values each get weight $\frac1k$; older values get none.
:::

Each of the last $k$ values gets weight $\frac1k$; older values get weight 0. When a new value arrives you add it and drop the oldest:

$$S_t = S_{t-1} + \frac{Y_t - Y_{t-k}}{k}$$

(The lecture slide writes the numerator as $Y_t + \dots + Y_{t-k}$, which has $k+1$ terms. With $k$ in the denominator the last index must be $t-k+1$; the corrected slide says so.)

**By hand.** $Y_1, \dots, Y_8 = 10, 12, 13, 12, 15, 16, 18, 17$.

| $t$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $Y_t$ | 10 | 12 | 13 | 12 | 15 | 16 | 18 | 17 |
| SMA, $k=3$ | – | – | 11.667 | 12.333 | 13.333 | 14.333 | 16.333 | 17.000 |
| SMA, $k=5$ | – | – | – | – | 12.4 | 13.6 | 14.8 | 15.6 |

The update at $t = 4$: $11.667 + \frac{12 - 10}{3} = 12.333$. At $t = 8$ the series is at 17, but SMA(5) is only 15.6: **on a rising series the average lags behind**.

**How much lag?** Take a pure trend $Y_t = t$. The average of $t, t-1, \dots, t-k+1$ is the middle value:

$$\text{SMA}_k = t - \frac{k-1}{2}$$

So an SMA lags a trend by $\frac{k-1}{2}$ periods. With $k = 5$ at $t = 20$ it gives 18. A 200-day moving average of a share price is about 100 days behind. Bigger $k$ means smoother but slower.

## The Idea: Fade the Old Data Instead of Dropping It

The SMA has two awkward features: a value counts fully for $k$ periods and then suddenly counts for nothing, and you have to store the last $k$ values. **Exponential smoothing** (SES, or EMA, exponential moving average) fixes both:

:::formula ses | Simple exponential smoothing
$$S_t = \alpha Y_t + (1-\alpha)S_{t-1}, \qquad 0 < \alpha < 1, \qquad S_0 = Y_0$$

*Derive it:* unroll it: the weights $\alpha(1-\alpha)^j$ fade geometrically and add up to 1.
:::

"New smooth = a bit ($\alpha$) of the new observation + the rest ($1-\alpha$) of the old smooth." You store only one number.

:::analogy
Your opinion of a restaurant. After each visit you shift your opinion part of the way toward how good tonight's meal was. A visit two years ago still counts a little, because it shaped the opinion you then updated, but each later visit has diluted it. If you are easily swayed ($\alpha$ large) your opinion follows the last meal; if you are stubborn ($\alpha$ small) it barely moves and reflects a long history.
:::

**By hand**, same data, now indexed $Y_0, \dots, Y_7$, with $\alpha = 0.3$ and $S_0 = 10$:

- $S_1 = 0.3(12) + 0.7(10) = 3.6 + 7 = 10.6$
- $S_2 = 0.3(13) + 0.7(10.6) = 3.9 + 7.42 = 11.32$
- $S_3 = 0.3(12) + 0.7(11.32) = 3.6 + 7.924 = 11.524$

- $S_4 = 0.3(15) + 0.7(11.524) = 4.5 + 8.067 = 12.567$
- $S_5 = 0.3(16) + 0.7(12.567) = 4.8 + 8.797 = 13.597$
- $S_6 = 0.3(18) + 0.7(13.597) = 5.4 + 9.518 = 14.918$
- $S_7 = 0.3(17) + 0.7(14.918) = 5.1 + 10.442 = 15.542$

(Full precision is carried between rows; values are shown to 3 decimals.) So $S_7 = 15.542$ while $Y_7 = 17$. It lags too.

:::try SES with $\alpha = 0.5$, $S_0 = Y_0 = 10$, then $Y_1 = 14$, $Y_2 = 8$. Find $S_1$, $S_2$ and the weights on $Y_2$, $Y_1$ and $S_0$.
:::ans
**Step 1.** $S_1 = 0.5(14) + 0.5(10) = 12$.

**Step 2.** $S_2 = 0.5(8) + 0.5(12) = 10$. This is also the forecast of $Y_3$.

**Step 3. Unrolled:** $S_2 = 0.5Y_2 + 0.25Y_1 + 0.25S_0 = 4 + 3.5 + 2.5 = 10$ ✓. The weights $0.5, 0.25, 0.25$ add up to 1.
:::
:::

## Unroll It to See the Weights

Substitute the rule into itself ([unrolling](/03_3_unrolling)):

$$S_t = \alpha Y_t + (1-\alpha)\big[\alpha Y_{t-1} + (1-\alpha)S_{t-2}\big] = \alpha Y_t + \alpha(1-\alpha)Y_{t-1} + (1-\alpha)^2 S_{t-2}$$

Keep going until you reach $S_0$:

$$S_t = \alpha\sum_{j=0}^{t-1}(1-\alpha)^j\,Y_{t-j} + (1-\alpha)^t S_0$$

So the weight on data $j$ periods old is $\alpha(1-\alpha)^j$: **exponentially fading**, which gives the method its name. (The lecture's last line writes this with the sum starting at $j = 1$ and a stray $\alpha(1-\alpha)^{t-1}y_t$; the corrected slide starts the sum at $j = 0$, so $Y_t$ gets weight $\alpha$, and the starting value keeps weight $(1-\alpha)^t$.)

| $j$ (age) | 0 | 1 | 2 | 3 | 4 | 5 | total of these 6 |
|---|---|---|---|---|---|---|---|
| $\alpha = 0.3$ | 0.300 | 0.210 | 0.147 | 0.103 | 0.072 | 0.050 | 0.882 |
| $\alpha = 0.1$ | 0.100 | 0.090 | 0.081 | 0.073 | 0.066 | 0.059 | 0.469 |

With $\alpha = 0.3$ the last six values carry 88% of the weight; with $\alpha = 0.1$ only 47%. Small $\alpha$ means a long memory.

The same weights as bars, out to ten periods:

<<SVG:es_weights>>

**The weights add to 1.** It is a geometric series with ratio $1-\alpha$:

$$\sum_{j=0}^{\infty}\alpha(1-\alpha)^j = \alpha\cdot\frac{1}{1-(1-\alpha)} = \frac{\alpha}{\alpha} = 1$$

So $S_t$ is a genuine weighted average, never drifting above or below the data's level.

### How old is the information? The average age

Treat the weights as probabilities and ask for the average age $\sum_j j\,\alpha(1-\alpha)^j$. Write $r = 1-\alpha$ and $A = \sum_{j\ge1} j\,r^j = r + 2r^2 + 3r^3 + \cdots$. Shift and subtract:

$$A - rA = r + r^2 + r^3 + \cdots = \frac{r}{1-r}$$

so $A = \frac{r}{(1-r)^2}$, and the average age is $\alpha A = \frac{r}{1-r}$:

:::formula ses-age | Average age of the data in SES
$$\text{average age} = \frac{1-\alpha}{\alpha}$$

*Derive it:* the weights $\alpha(1-\alpha)^j$ form a geometric distribution on ages $j = 0, 1, \dots$; its mean is $(1-\alpha)/\alpha$.
:::

For $\alpha = 0.3$ that is 2.33 periods; for $\alpha = 0.1$ it is 9. The same number is the lag of SES behind a straight-line trend, just as $\frac{k-1}{2}$ was for the SMA.

**Matching an SMA.** Set the two average ages equal, $\frac{k-1}{2} = \frac{1-\alpha}{\alpha}$, and solve:

:::try With $\alpha = 0.2$, what is the average age of the data in the smooth? If the series rises by 3 per period, how far behind is SES?
:::ans
**Step 1.** Average age $= \frac{1 - 0.2}{0.2} = 4$ periods.

**Step 2.** On a straight-line trend, SES lags by that average age: 4 periods.

**Step 3.** At 3 units per period, SES sits about $4 \times 3 = 12$ units below the current level.
:::
:::

:::formula ses-sma | SMA length that matches an SES
$$k = \frac{2}{\alpha} - 1$$

*Derive it:* set the SMA's average age $(k-1)/2$ equal to SES's $(1-\alpha)/\alpha$.
:::

$\alpha = 0.1$ behaves like a 19-period SMA; $\alpha = 0.25$ like $k = 7$.

:::warn
**Small $\alpha$ = smoother.** The lecture slide says "$\alpha = 0.99$ shows a much smoother curve than $\alpha = 0.01$". With $S_t = \alpha Y_t + (1-\alpha)S_{t-1}$ it is the other way round: $\alpha = 0.99$ almost copies the data, and $\alpha = 0.01$ barely moves. The corrected slide says so; write the correct version in the exam.
:::

Both cases on the same data:

<<SVG:ses_smoothing>>

:::try Which SMA length matches SES with $\alpha = 0.2$? Check that their average ages agree.
:::ans
**Step 1.** $k = \frac{2}{0.2} - 1 = 10 - 1 = 9$.

**Step 2. SMA age:** the 9 values have ages $0, 1, \dots, 8$, average $\frac{9 - 1}{2} = 4$.

**Step 3. SES age:** $\frac{0.8}{0.2} = 4$ ✓.
:::
:::

## Exponential Smoothing as a Forecast

Use today's smooth as the forecast for tomorrow: $\hat Y_{t+1} = S_t$. Then the smoothing rule becomes

$$\hat Y_{t+1} = \alpha Y_t + (1-\alpha)\hat Y_t = \hat Y_t + \alpha\,(Y_t - \hat Y_t)$$

Read the second form: **new forecast = old forecast + $\alpha$ × the error you just made.** This is error correction. If you under-forecast, you move up by a fraction $\alpha$ of the miss.

Note that SES forecasts are **flat**: $\hat Y_{t+h} = S_t$ for every $h$. It has no idea of a trend.

### Choosing α

Try a grid of $\alpha$ and keep the one with the smallest one-step MSE (or let an optimiser do it). On the hand data, with errors $e_t = Y_t - \hat Y_t$:

| $\alpha$ | one-step errors $t = 1..7$ | MSE |
|---|---|---|
| 0.2 | 2.00, 2.60, 1.08, 3.86, 4.09, 5.27, 3.22 | 11.68 |
| 0.5 | 2.00, 2.00, 0.00, 3.00, 2.50, 3.25, 0.625 | 4.89 |
| 0.8 | 2.00, 1.40, −0.72, 2.86, 1.57, 2.31, −0.54 | 3.25 |

The best value on a fine grid is $\alpha = 0.99$ (MSE 3.00). Almost all the errors are positive: SES keeps lagging a rising series, and the only way to lag less is to follow the data as closely as possible. **When the optimal $\alpha$ is pushed to 1 on trending data, that is a sign you need a trend term** ([Holt's method](/08_4_holt_winters)).

Real examples from the slides:

- **Nile annual flow:** optimum $\alpha = 0.25$ (one-step RMSE 143.5, against 167.3 for naive). There is noise to average away.
- **S&P 500 daily prices:** optimum $\alpha = 0.99$. Prices behave like a random walk, whose best forecast is the last value.
- Google share price (lecture): $\alpha = 0.67$.

## The Proof: SES Is Secretly ARIMA(0,1,1)

Why does a model-free rule work so well? Because it is the MMSE forecast for a model. Take the ARIMA(0,1,1) in the slides' minus convention:

:::formula ses-arima | SES is optimal for ARIMA(0,1,1)
$$Y_t = Y_{t-1} + a_t - (1-\alpha)a_{t-1}$$

*Derive it:* this model's best one-step forecast is $Y_t - (1-\alpha)a_t$; substitute $a_t = Y_t - \hat Y_{t-1}(1)$ and the SES update appears.
:::

1. **Forecast with the recipe** from [the best forecast](/08_1_mmse_forecasts). Write the model at $t+1$: $Y_{t+1} = Y_t + a_{t+1} - (1-\alpha)a_t$. The future shock $a_{t+1}$ becomes 0; $Y_t$ and $a_t$ are known:

$$\hat Y_t(1) = Y_t - (1-\alpha)a_t$$

2. **Identify the shock.** The one-step error of an MMSE forecast is exactly the new shock: $a_t = Y_t - \hat Y_{t-1}(1)$.
3. **Substitute** step 2 into step 1:

$$\hat Y_t(1) = Y_t - (1-\alpha)\big(Y_t - \hat Y_{t-1}(1)\big) = \alpha Y_t + (1-\alpha)\hat Y_{t-1}(1)$$

That is exactly the SES rule. So SES gives the optimal forecast whenever the data follow an ARIMA(0,1,1): a **random walk observed with noise**. The level wanders (the unit root), and each observation adds noise around it (the MA term). Averaging recent values to estimate the current level is then the right thing to do. If the MA coefficient is 0 ($\alpha = 1$), it is a pure random walk, and the best forecast is the last value, matching the S&P 500 result.

:::try The model is $Y_t = Y_{t-1} + a_t - 0.7a_{t-1}$. Which $\alpha$ is optimal? Last forecast $\hat Y_{t-1}(1) = 20$, new value $Y_t = 25$: find the next forecast both ways.
:::ans
**Step 1.** Match $1 - \alpha = 0.7$: $\alpha = 0.3$.

**Step 2. Model route:** $a_t = 25 - 20 = 5$, so $\hat Y_t(1) = Y_t - 0.7a_t = 25 - 3.5 = 21.5$.

**Step 3. SES route:** $0.3(25) + 0.7(20) = 7.5 + 14 = 21.5$ ✓. Same number.
:::
:::

:::key
- SMA: equal weights $\frac1k$ on the last $k$ values; lags a trend by $\frac{k-1}{2}$.
- SES: $S_t = \alpha Y_t + (1-\alpha)S_{t-1}$; unrolled weights $\alpha(1-\alpha)^j$, which sum to 1.
- Average age $\frac{1-\alpha}{\alpha}$; equivalent SMA window $k = \frac{2}{\alpha} - 1$.
- Small $\alpha$ = smoother, longer memory; large $\alpha$ = follows the data.
- As a forecast: $\hat Y_{t+1} = \hat Y_t + \alpha(Y_t - \hat Y_t)$ (error correction); forecasts are flat.
- Choose $\alpha$ by minimum one-step MSE; $\alpha \to 1$ on trending data means use Holt (next lesson).
- SES is the MMSE forecast for ARIMA(0,1,1) $Y_t - Y_{t-1} = a_t - (1-\alpha)a_{t-1}$.
:::

:::mistakes
- Saying a large $\alpha$ gives a smoother curve (the lecture slide's error). Large $\alpha$ copies the data.
- Starting the unrolled sum at $j = 1$, which gives $Y_t$ no weight. The newest value has weight $\alpha$.
- Forgetting the starting value's weight $(1-\alpha)^t$. It matters early on: with $\alpha = 0.3$, after 10 steps $S_0$ still has weight $0.7^{10} = 0.028$.
- Using SES to forecast a trending series and expecting the forecast to rise. SES forecasts are flat.
- Writing the SMA with $k+1$ terms over $k$ (the slide typo).
:::

:::exam
- "Show that exponential smoothing puts weights $\alpha(1-\alpha)^j$ on past observations and that they sum to one."
- "Show that SES is the MMSE forecast for an ARIMA(0,1,1) model": the three-step proof.
- Numericals: smooth a short series with given $\alpha$ and forecast the next value; SMA($k$) at a given $t$; weights on $y_t, y_{t-1}, y_{t-5}$.
- "Which SMA window has the same average age as EMA with $\alpha = 0.25$?" ($k = 7$.)
- "Explain why minimising the one-step MSE on a strongly trending series drives $\alpha$ towards 1."
:::

:::def
**Simple exponential smoothing** is $S_t = \alpha Y_t + (1-\alpha)S_{t-1}$, $0 < \alpha < 1$. Unrolled, $S_t = \alpha\sum_{j=0}^{t-1}(1-\alpha)^jY_{t-j} + (1-\alpha)^tS_0$: a weighted average with exponentially declining weights that sum to one and an average age of $(1-\alpha)/\alpha$. Used as a forecast, $\hat Y_{t+1} = \hat Y_t + \alpha(Y_t - \hat Y_t)$, which is the minimum MSE forecast for the ARIMA(0,1,1) model $Y_t - Y_{t-1} = a_t - (1-\alpha)a_{t-1}$.
:::

## Quick Check

:::q Q1 · With $\alpha = 0.4$ and $S_0 = Y_0 = 20$, smooth $Y_1, \dots, Y_5 = 22, 21, 25, 24, 27$. What is the forecast of $Y_6$?
:::ans
**Rule:** $S_t = 0.4Y_t + 0.6S_{t-1}$.

| $t$ | $Y_t$ | $0.4Y_t$ | $0.6S_{t-1}$ | $S_t$ |
|---|---|---|---|---|
| 1 | 22 | 8.8 | $0.6(20) = 12$ | 20.8 |
| 2 | 21 | 8.4 | $0.6(20.8) = 12.48$ | 20.88 |
| 3 | 25 | 10.0 | $0.6(20.88) = 12.528$ | 22.528 |
| 4 | 24 | 9.6 | $0.6(22.528) = 13.517$ | 23.117 |
| 5 | 27 | 10.8 | $0.6(23.117) = 13.870$ | 24.670 |

**Forecast:** SES forecasts every future value by the last smoothed value, so $\hat Y_6 = S_5$.

**Answer:** $\boxed{\hat Y_6 = 24.67}$.
:::
:::

:::q Q2 · EMA with $\alpha = 0.2$: what weights go on $y_t$, $y_{t-1}$, $y_{t-5}$? How many recent values carry at least half of the total weight?
:::ans
**Step 1. Weight formula:** $y_{t-j}$ gets $\alpha(1 - \alpha)^j = 0.2(0.8)^j$.
- $y_t$ ($j = 0$): $0.2$
- $y_{t-1}$ ($j = 1$): $0.2 \times 0.8 = 0.16$
- $y_{t-5}$ ($j = 5$): $0.2 \times 0.8^5 = 0.2 \times 0.32768 = 0.0655$

**Step 2. Weight carried by the last $m$ values** (finite geometric sum):
$$0.2(1 + 0.8 + \cdots + 0.8^{m-1}) = 0.2 \times \frac{1 - 0.8^m}{1 - 0.8} = 1 - 0.8^m.$$

**Step 3. Find the first $m$ with $1 - 0.8^m \ge 0.5$:** $m = 3$: $1 - 0.512 = 0.488$ (not yet); $m = 4$: $1 - 0.4096 = 0.590$ ✓.

**Answer:** weights $\boxed{0.2,\; 0.16,\; 0.0655}$; the last **4** values carry at least half.
:::
:::

:::q Q3 · Why does SES on strongly trending data choose $\alpha$ close to 1?
:::ans
**Step 1. What SES can do.** Its forecast is the current smoothed level, a flat line. It has no slope term, so it cannot extrapolate a trend.

**Step 2. The lag.** On a trend with slope $b$, the smoother runs behind the data by about $\frac{1-\alpha}{\alpha}$ periods, so its one-step errors are about $b \times \frac{1-\alpha}{\alpha}$.

**Step 3. What the optimiser does.** Fitting $\alpha$ minimises those errors, and $\frac{1-\alpha}{\alpha}$ shrinks as $\alpha \to 1$: the smoother then simply copies the last value.

**Answer:** $\alpha \to 1$ is the only way SES can reduce its lag on a trend. The proper fix is **Holt's method**, which adds a slope term ([lesson 8.4](/08_4_holt_winters)).
:::
:::
