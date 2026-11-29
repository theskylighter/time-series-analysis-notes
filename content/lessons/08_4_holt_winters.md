**Holt's method gives exponential smoothing a second memory, for the slope, so its forecasts can climb. Holt–Winters adds a third, for the seasonal pattern. Each equation has the same shape: new estimate = a share of what the latest data say + the rest from what you expected.** Once you can read that shape, the equations write themselves.

*You need:* [8.3 Exponential Smoothing](/08_3_exponential_smoothing) and [2.1 Additive vs Multiplicative](/02_1_components).

## The Problem: SES Can't Climb and Can't Repeat

[Simple exponential smoothing](/08_3_exponential_smoothing) forecasts a flat line: $\hat Y_{t+h} = S_t$ for every $h$. That fails on two very common kinds of data:

- **Trending data** (sales growing every month): SES lags behind by about $\frac{1-\alpha}{\alpha}$ periods times the slope, and the optimiser pushes $\alpha$ toward 1 trying to keep up.
- **Seasonal data** (airline passengers peaking every July): SES smears the peaks and troughs into an average, then forecasts the average.

<<SVG:holt_vs_ses>>

What's wrong with SES here is that it tracks only **one** thing, the level. The fix is to track the slope and the season as well, each with its own smoothing.

## The Idea: Track Level, Slope and Season Separately

Each period you hold a few running estimates:

- the **level** $s_t$: where the series is "now", with noise and season removed;
- the **slope** $b_t$: how much the level rises per period;
- the **seasonal factors** $c_t$: how far each month or quarter usually sits above or below the level.

When a new observation arrives, you compare it with what you expected and nudge each estimate part of the way toward the new evidence. Three dials control how far: $\alpha$ for the level, $\beta$ for the slope, $\gamma$ for the season.

:::analogy
A ship's navigator doing dead reckoning. From the last fix of position (level) and the ship's speed (slope), they predict where the ship is now. When a new landmark sighting comes in, they don't trust it completely (sightings are noisy) and they don't ignore it: they move the position estimate part of the way toward it. If the sightings keep showing they are ahead of plan, they slowly revise the speed too. Holt's method is that, with $\alpha$ for position and $\beta$ for speed.
:::

## Holt's Method (Double Exponential Smoothing)

For data with a trend and no seasonality. Start with $s_0 = y_0$ and a starting slope such as $b_0 = y_1 - y_0$. Then for $t \ge 1$:

:::formula holt | Holt's linear method
$$s_t = \alpha y_t + (1-\alpha)(s_{t-1} + b_{t-1})$$

$$b_t = \beta(s_t - s_{t-1}) + (1-\beta)\,b_{t-1}$$

$$\hat y_{t+h} = s_t + h\,b_t$$

*Derive it:* level: blend the new value with last level plus slope. Slope: blend the latest level change with the old slope. Forecast: extend the line.
:::

**Read them.**

- $s_{t-1} + b_{t-1}$ is what you **expected** today: yesterday's level plus one step of slope. It is last period's one-step forecast. The new level is a compromise between that expectation and the new observation $y_t$.
- $s_t - s_{t-1}$ is the **latest observed change** in level. The new slope is a compromise between it and the old slope.
- $\beta$ small: a steady slope that changes slowly. $\beta$ large: the slope reacts quickly to recent changes.
- The forecast is a straight line from the current level with the current slope, so it keeps rising, unlike SES.

:::try Holt with $\alpha = 0.5$, $\beta = 0.4$; $s_{t-1} = 20$, $b_{t-1} = 2$, new value $y_t = 25$. Find $s_t$, $b_t$ and the forecast 3 steps ahead.
:::ans
**Step 1. Expected today:** $s_{t-1} + b_{t-1} = 22$.

**Step 2. Level:** $s_t = 0.5(25) + 0.5(22) = 23.5$.

**Step 3. Slope:** $b_t = 0.4(23.5 - 20) + 0.6(2) = 1.4 + 1.2 = 2.6$.

**Step 4. Forecast:** $\hat y_{t+3} = 23.5 + 3(2.6) = 31.3$.
:::
:::

### Worked example

$y_0, \dots, y_5 = 10, 12, 15, 16, 19, 22$, $\alpha = 0.5$, $\beta = 0.3$, $s_0 = 10$, $b_0 = y_1 - y_0 = 2$.

| $t$ | $y_t$ | expected $s_{t-1}+b_{t-1}$ | level $s_t$ | slope $b_t$ |
|---|---|---|---|---|
| 0 | 10 | – | 10.000 | 2.000 |
| 1 | 12 | 12.000 | 12.000 | 2.000 |
| 2 | 15 | 14.000 | 14.500 | 2.150 |
| 3 | 16 | 16.650 | 16.325 | 2.053 |
| 4 | 19 | 18.378 | 18.689 | 2.146 |
| 5 | 22 | 20.835 | 21.417 | 2.321 |

Two steps in detail:

- $t = 2$: expected $12 + 2 = 14$ but saw 15. Level $s_2 = 0.5(15) + 0.5(14) = 14.5$. Observed change $14.5 - 12 = 2.5$, so slope $b_2 = 0.3(2.5) + 0.7(2) = 2.15$: revised up.
- $t = 3$: expected $14.5 + 2.15 = 16.65$ but saw only 16. Level $s_3 = 0.5(16) + 0.5(16.65) = 16.325$. Change $1.825$, so $b_3 = 0.3(1.825) + 0.7(2.15) = 2.0525$: revised down.

Forecasts from $t = 5$: $\hat y_6 = 21.417 + 2.321 = 23.74$, $\hat y_7 = 21.417 + 2(2.321) = 26.06$, $\hat y_8 = 21.417 + 3(2.321) = 28.38$ (level plus $h$ times the slope).

## Holt–Winters (Triple Exponential Smoothing)

For data with a trend **and** a seasonal pattern of period $L$ ($L = 12$ for monthly data with a yearly pattern, $L = 4$ for quarterly). Each season has its own factor, updated once per cycle.

First decide what kind of seasonality you have:

| Additive | Multiplicative |
|---|---|
| $Y_t = T_t + S_t + e_t$ | $Y_t = T_t \times S_t \times e_t$ |
| seasonal swings stay the same size | swings grow with the level |
| "December sales are 100 units higher" | "December sales are 30% higher" |
| factors are added, average about 0 | factors are ratios, average about 1 |

Taking logs turns multiplicative into additive: $\log Y_t = \log T_t + \log S_t + \log e_t$.

### Additive updates

:::formula hw-additive | Holt–Winters additive
$$s_t = \alpha(y_t - c_{t-L}) + (1-\alpha)(s_{t-1} + b_{t-1})$$

$$b_t = \beta(s_t - s_{t-1}) + (1-\beta)b_{t-1}$$

$$c_t = \gamma(y_t - s_{t-1} - b_{t-1}) + (1-\gamma)c_{t-L}$$

$$\hat y_{t+h} = s_t + h\,b_t + c_{\text{same season, last cycle}}$$

*Derive it:* Holt's two updates on the deseasonalised value $y_t - c_{t-L}$, plus a third smoothing update for each season's index.
:::

**Read them.** First **deseasonalise** the new observation: $y_t - c_{t-L}$ removes this season's usual effect (the factor from the same quarter a year ago). Then update level and slope exactly as in Holt. Finally update this season's factor: $y_t - s_{t-1} - b_{t-1}$ is how far the observation sits above the expected level, which is a fresh reading of the seasonal effect; blend it with last year's factor.

Two notes from the corrected slides:

- The lecture slide writes the level equation as "$s_t = \alpha + (y_t - c_{t-L}) + \dots$". The first "$+$" is a typo for multiplication: $\alpha(y_t - c_{t-L})$.
- The seasonal update above uses the old expected level $s_{t-1} + b_{t-1}$, as on the lecture slide. R's `HoltWinters` uses the **new** level: $c_t = \gamma(y_t - s_t) + (1-\gamma)c_{t-L}$. Both are in use and give slightly different numbers. In the exam, use the lecture form and mention the other.

:::try Additive Holt–Winters, quarterly ($L = 4$), $\alpha = 0.5$, $\beta = 0.2$, $\gamma = 0.3$. $s_{t-1} = 100$, $b_{t-1} = 2$, $c_{t-4} = 10$, $y_t = 115$. Update all three and forecast this quarter next year ($h = 4$).
:::ans
**Step 1. Level:** $s_t = 0.5(115 - 10) + 0.5(100 + 2) = 52.5 + 51 = 103.5$.

**Step 2. Slope:** $b_t = 0.2(103.5 - 100) + 0.8(2) = 0.7 + 1.6 = 2.3$.

**Step 3. Season:** $c_t = 0.3(115 - 100 - 2) + 0.7(10) = 3.9 + 7 = 10.9$.

**Step 4. Forecast:** $\hat y_{t+4} = 103.5 + 4(2.3) + 10.9 = 123.6$.
:::
:::

### Worked additive update

Quarterly ($L = 4$). Current state $s_{t-1} = 100$, $b_{t-1} = 2$; last year's factors $(c_{Q1}, c_{Q2}, c_{Q3}, c_{Q4}) = (-10, 5, 15, -10)$. Dials $\alpha = 0.4$, $\beta = 0.2$, $\gamma = 0.3$. A new Q1 value arrives: $y_t = 95$.

1. Forecast that had been made: $100 + 2 - 10 = 92$. The error is $+3$.
2. Level: $s_t = 0.4(95 - (-10)) + 0.6(100 + 2) = 42 + 61.2 = 103.2$. Without its usual Q1 dip, 95 "would have been" 105.
3. Slope: $b_t = 0.2(103.2 - 100) + 0.8(2) = 0.64 + 1.6 = 2.24$.
4. Season, lecture form: $c_t = 0.3(95 - 102) + 0.7(-10) = -2.1 - 7 = -9.1$. R form: $c_t = 0.3(95 - 103.2) + 0.7(-10) = -9.46$.
5. Next forecast (Q2): $103.2 + 2.24 + 5 = 110.44$.

### Multiplicative updates

Replace "subtract the factor" by "divide by the factor", and "add it back" by "multiply":

:::formula hw-mult | Holt–Winters multiplicative
$$s_t = \alpha\frac{y_t}{c_{t-L}} + (1-\alpha)(s_{t-1} + b_{t-1})$$

$$b_t = \beta(s_t - s_{t-1}) + (1-\beta)b_{t-1}$$

$$c_t = \gamma\frac{y_t}{s_t} + (1-\gamma)c_{t-L}$$

$$\hat y_{t+h} = (s_t + h\,b_t)\times c_{\text{same season, last cycle}}$$

*Derive it:* the same three updates, with the season divided out instead of subtracted.
:::

A factor $c = 1.15$ means 15% above the trend. (This is the slide's form, with the new level $s_t$ in the seasonal update.)

:::try Multiplicative Holt–Winters, same smoothing constants ($0.5, 0.2, 0.3$). $s_{t-1} = 100$, $b_{t-1} = 2$, $c_{t-4} = 1.2$, $y_t = 126$. Update all three and forecast $h = 4$.
:::ans
**Step 1. Level:** deseasonalise $\frac{126}{1.2} = 105$; $s_t = 0.5(105) + 0.5(102) = 103.5$.

**Step 2. Slope:** $b_t = 0.2(3.5) + 0.8(2) = 2.3$.

**Step 3. Season:** $c_t = 0.3\cdot\frac{126}{103.5} + 0.7(1.2) = 0.365 + 0.84 = 1.205$.

**Step 4. Forecast:** $\hat y_{t+4} = (103.5 + 4 \times 2.3) \times 1.205 = 112.7 \times 1.205 = 135.8$.
:::
:::

### Worked multiplicative update

Same state, but factors are ratios $(0.90, 1.05, 1.15, 0.90)$; new Q1 value $y_t = 95$.

1. Forecast that had been made: $(100 + 2)(0.90) = 91.8$.
2. Level: $s_t = 0.4\left(\frac{95}{0.90}\right) + 0.6(102) = 42.222 + 61.2 = 103.42$. Deseasonalised, 95 is $\frac{95}{0.90} = 105.6$.
3. Slope: $b_t = 0.2(103.42 - 100) + 0.8(2) = 2.28$.
4. Season: $c_t = 0.3\left(\frac{95}{103.42}\right) + 0.7(0.90) = 0.2756 + 0.63 = 0.906$.
5. Next forecast (Q2): $(103.42 + 2.28)(1.05) = 110.99$.

The family tree:

```text
SMA --(exponential weights, α)--> SES (level) --(+ slope, β)--> Holt --(+ season, γ)--> Holt–Winters
```

Start values usually come from the first one or two cycles (a quick decomposition), and $\alpha, \beta, \gamma$ are chosen by minimising the one-step sum of squared errors.

## AirPassengers: What the Fitted Dials Tell You

Monthly international airline passengers, 1949–1960 ($n = 144$, $L = 12$): a clear upward trend and summer peaks whose size grows with the level, so multiplicative (or additive on logs).

- **Holt without a season** chooses $\alpha = 1$, $\beta = 0.003$. With $\alpha = 1$ the level simply equals the last observation. Having no seasonal term, the best Holt can do is chase each new value; any averaging would mix the summer highs with the winter lows and lag behind them.
- **Holt–Winters on log passengers** chooses $\alpha = 0.33$, $\beta = 0.006$, $\gamma = 0.82$. The tiny $\beta$ means a very stable slope (about 0.009 per month on the log scale, roughly 0.9% growth a month). The large $\gamma$ means the seasonal factors adapt quickly. The July factor ends near $+0.29$ on the log scale: $e^{0.29} = 1.34$, so July runs 34% above trend.
- Forecast for January 1961 on the log scale: $s + b + c_{\text{Jan}} = 6.1722 + 0.0090 - 0.0731 = 6.1081$, so $\hat y = e^{6.1081} = 449.5$ thousand passengers.

Fitting on 1949–1958 and forecasting the 24 months of 1959–60 (slide results):

| Method | RMSE | MAPE (%) | Theil $U_2$ |
|---|---|---|---|
| SES | 137.3 | 23.6 | 2.49 |
| Holt | 97.3 | 14.5 | 1.74 |
| Seasonal naive | 77.0 | 15.5 | 1.51 |
| HW additive | 35.8 | 6.7 | 0.69 |
| HW multiplicative | 36.5 | 7.2 | 0.73 |
| HW additive on log | 17.0 | 3.5 | 0.36 |

Ignoring the season (SES, Holt) is worse than the naive benchmark ($U_2 > 1$, see [scoring forecasts](/08_2_accuracy_measures)). Every Holt–Winters version follows the summer peaks, and the log version gets their size right, halving the error again. On the raw scale the optimiser pushed $\gamma$ to its upper bound of 1, a warning sign that the seasonal form doesn't fit well.

:::key
- Holt: level $s_t = \alpha y_t + (1-\alpha)(s_{t-1} + b_{t-1})$, slope $b_t = \beta(s_t - s_{t-1}) + (1-\beta)b_{t-1}$, forecast $s_t + hb_t$.
- Every update: new estimate = share × new evidence + (1 − share) × what you expected.
- Holt–Winters: deseasonalise $y_t$ ($y_t - c_{t-L}$ or $y_t/c_{t-L}$), update level and slope as in Holt, then update the season's factor with $\gamma$.
- Additive for constant-size swings; multiplicative (or additive on logs) when swings grow with the level.
- Lecture seasonal update uses $y_t - s_{t-1} - b_{t-1}$; R uses $y_t - s_t$.
- AirPassengers: Holt picks $\alpha = 1$ because it has no season; HW on logs forecasts with MAPE 3.5%.
:::

:::mistakes
- Using $y_t$ instead of the deseasonalised $y_t - c_{t-L}$ (or $y_t/c_{t-L}$) in the Holt–Winters level equation.
- Using this period's new factor $c_t$ in the forecast for next quarter. Each forecast uses the factor of **its own** season, from the last cycle.
- Copying the slide typo $\alpha + (y_t - c_{t-L})$. It is $\alpha \times (y_t - c_{t-L})$.
- In the slope update, using $y_t - y_{t-1}$ instead of the change in **level** $s_t - s_{t-1}$.
- Choosing additive seasonality for a series whose swings grow with its level (AirPassengers). Take logs or use multiplicative.
:::

:::exam
- "Holt's method with $\alpha = 0.4$, $\beta = 0.5$, $s_{t-1} = 50$, $b_{t-1} = 3$, new $y_t = 55$: find $s_t$, $b_t$ and forecasts for $h = 1, 2$" (slide exercise).
- One additive and one multiplicative Holt–Winters update from a given state (lecture form).
- "Distinguish additive and multiplicative seasonality; which would you use for monthly sales with December peaks of about +30%?"
- "Why did Holt's method choose $\alpha = 1$ for AirPassengers?" and "explain the roles of $\alpha$, $\beta$, $\gamma$".
:::

:::def
**Holt's method** smooths a level $s_t = \alpha y_t + (1-\alpha)(s_{t-1} + b_{t-1})$ and a slope $b_t = \beta(s_t - s_{t-1}) + (1-\beta)b_{t-1}$, forecasting $\hat y_{t+h} = s_t + hb_t$. **Holt–Winters** adds seasonal factors of period $L$: in the additive form $s_t = \alpha(y_t - c_{t-L}) + (1-\alpha)(s_{t-1} + b_{t-1})$, $c_t = \gamma(y_t - s_{t-1} - b_{t-1}) + (1-\gamma)c_{t-L}$ and $\hat y_{t+h} = s_t + hb_t + c$ (the factor of the forecast season); the multiplicative form divides by and multiplies by the factors instead.
:::

## Quick Check

:::q Q1 · Holt: $\alpha = 0.4$, $\beta = 0.5$, $s_{t-1} = 50$, $b_{t-1} = 3$, new $y_t = 55$. Find $s_t$, $b_t$ and the forecasts for $h = 1, 2$.
:::ans
**Step 1. What was expected:** $s_{t-1} + b_{t-1} = 50 + 3 = 53$.

**Step 2. Level:** $s_t = \alpha y_t + (1 - \alpha)(s_{t-1} + b_{t-1}) = 0.4(55) + 0.6(53) = 22 + 31.8 = 53.8$.

**Step 3. Slope:** the level moved by $s_t - s_{t-1} = 53.8 - 50 = 3.8$, so
$$b_t = \beta(3.8) + (1 - \beta)b_{t-1} = 0.5(3.8) + 0.5(3) = 1.9 + 1.5 = 3.4.$$

**Step 4. Forecasts** $\hat y_{t+h} = s_t + hb_t$: $h = 1$: $53.8 + 3.4 = 57.2$; $h = 2$: $53.8 + 2(3.4) = 60.6$.

**Answer:** $\boxed{s_t = 53.8,\; b_t = 3.4,\; \hat y_{t+1} = 57.2,\; \hat y_{t+2} = 60.6}$.
:::
:::

:::q Q2 · Additive HW, lecture form: $s_{t-1} = 200$, $b_{t-1} = 5$, $c_{t-L} = -20$, $y_t = 190$, $\alpha = 0.5$, $\beta = 0.1$, $\gamma = 0.2$. Update $s_t$, $b_t$, $c_t$. Then redo the level, slope and factor for the multiplicative form with $c_{t-L} = 0.9$.
:::ans
**Additive.**

*Step 1. Deseasonalise the new value:* $y_t - c_{t-L} = 190 - (-20) = 210$. Expected level: $s_{t-1} + b_{t-1} = 205$.

*Step 2. Level:* $s_t = 0.5(210) + 0.5(205) = 105 + 102.5 = 207.5$.

*Step 3. Slope:* $b_t = 0.1(207.5 - 200) + 0.9(5) = 0.75 + 4.5 = 5.25$.

*Step 4. Season:* fresh reading $y_t - s_{t-1} - b_{t-1} = 190 - 205 = -15$, so $c_t = 0.2(-15) + 0.8(-20) = -3 - 16 = -19$.

**Multiplicative** (divide instead of subtract):

*Step 5. Level:* $s_t = 0.5\left(\dfrac{190}{0.9}\right) + 0.5(205) = 0.5(211.11) + 102.5 = 105.56 + 102.5 = 208.06$.

*Step 6. Slope:* $b_t = 0.1(208.06 - 200) + 0.9(5) = 0.806 + 4.5 = 5.31$.

*Step 7. Factor:* $c_t = 0.2\left(\dfrac{190}{208.06}\right) + 0.8(0.9) = 0.2(0.913) + 0.72 = 0.1826 + 0.72 = 0.903$.

**Answer:** additive $\boxed{207.5,\; 5.25,\; -19}$; multiplicative $\boxed{208.06,\; 5.31,\; 0.903}$.
:::
:::

:::q Q3 · Monthly sales show December peaks of about +30% whatever the level. Additive or multiplicative? What would $c_{\text{Dec}}$ be?
:::ans
**Step 1. Size of the effect.** "+30% whatever the level" is a fixed **percentage**, so in units it grows as the level grows: 30 at a level of 100, 300 at a level of 1000.

**Step 2. Which form.** A fixed percentage is a multiplicative effect.

**Step 3. The factor:** multiplying by $1.30$ adds 30%, so $c_{\text{Dec}} \approx 1.30$. (If you log the data and use additive HW instead: $\ln 1.3 = 0.26$.)

**Answer:** **multiplicative**, with $\boxed{c_{\text{Dec}} \approx 1.30}$.
:::
:::
