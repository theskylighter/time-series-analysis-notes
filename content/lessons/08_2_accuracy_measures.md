**A forecast is scored by its errors $e_t = a_t - f_t$ (actual minus forecast). Averaging the signed errors measures bias; averaging their size measures accuracy; and Theil's $U_2$ asks the question that matters most: did you beat the lazy "same as last time" forecast?** This lesson builds each measure from one small data set, so you know what each one is for.

## The Problem: Which Forecaster Is Better?

Two analysts forecast the same five months:

| Month | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Actual $a_t$ | 100 | 110 | 105 | 120 | 115 |
| Forecast $f_t$ | 98 | 112 | 108 | 115 | 118 |

Is this forecast good? Compared with what? Questions that come up straight away:

- Errors of $+5$ and $-5$ cancel when you add them. Does that mean the forecast is perfect?
- Is one error of 10 worse than two errors of 5?
- An error of 3 is tiny for sales of 10,000 but huge for sales of 5. How do you compare across scales?
- Would a forecast with no model at all have done just as well?

Each question gives one family of measures.

## The Idea: Two Questions, Then One Benchmark

Every measure answers one of three questions:

1. **Bias:** on average, do you over- or under-forecast? Keep the signs: ME, MPE.
2. **Size:** how far off are you, ignoring direction? Remove the signs by squaring (MSE, RMSE) or by absolute value (MAE, MAPE).
3. **Value:** are you better than a forecast that needs no skill? Theil's $U$.

:::analogy
An archer's arrows. **Bias** is whether the cluster is centred on the bullseye or shifted to the left: arrows scattered evenly all round still average to the centre. **Size** is how spread out the arrows are from the bullseye, whatever the direction. A good archer needs both small. And the **benchmark** question is whether they beat someone throwing darts blindfolded at the same board.
:::

## Discover Them with the Five Months

Errors $e_t = a_t - f_t$ are $2, -2, -3, 5, -3$. A positive error means you **under**-forecast.

| $t$ | $a_t$ | $f_t$ | $e_t$ | $e_t^2$ | $\lvert e_t\rvert$ | $100e_t/a_t$ |
|---|---|---|---|---|---|---|
| 1 | 100 | 98 | 2 | 4 | 2 | 2.000 |
| 2 | 110 | 112 | −2 | 4 | 2 | −1.818 |
| 3 | 105 | 108 | −3 | 9 | 3 | −2.857 |
| 4 | 120 | 115 | 5 | 25 | 5 | 4.167 |
| 5 | 115 | 118 | −3 | 9 | 3 | −2.609 |
| Sum | | | −1 | 51 | 15 | −1.117 |

Read off the measures ($n = 5$):

| Measure | Formula | Value | Answers |
|---|---|---|---|
| ME | $\frac1n\sum e_t$ | $-1/5 = -0.2$ | bias, in data units |
| MPE | $\frac{100}{n}\sum \frac{e_t}{a_t}$ | $-0.22\%$ | bias, in percent |
| MSE | $\frac1n\sum e_t^2$ | $51/5 = 10.2$ | size, squared units |
| RMSE | $\sqrt{\text{MSE}}$ | $3.19$ | size, data units |
| MAE | $\frac1n\sum \lvert e_t\rvert$ | $15/5 = 3.0$ | size, data units |
| MAPE | $\frac{100}{n}\sum \frac{\lvert e_t\rvert}{\lvert a_t\rvert}$ | $2.69\%$ | size, percent |

:::formula error-measures | Forecast error measures
$$\text{ME} = \frac1n\sum e_t, \qquad \text{MSE} = \frac1n\sum e_t^2, \qquad \text{RMSE} = \sqrt{\text{MSE}}$$
$$\text{MAE} = \frac1n\sum \lvert e_t\rvert, \qquad \text{MAPE} = \frac{100}{n}\sum \frac{\lvert e_t\rvert}{\lvert a_t\rvert}, \qquad \text{MPE} = \frac{100}{n}\sum \frac{e_t}{a_t}$$

*Meaning:* with $e_t = a_t - f_t$ (actual minus forecast). ME and MPE measure bias, because signs cancel; MSE, RMSE, MAE and MAPE measure size.
:::

What the numbers say:

- **ME is almost 0**, but the errors are clearly not 0. Positive and negative errors cancelled. ME can only tell you about bias, never about accuracy.
- **RMSE (3.19) is bigger than MAE (3.0).** Squaring makes the one error of 5 count more. RMSE is always at least MAE; the gap grows when a few errors are large.
- **MAPE (2.69%)** has no units, so you can compare it across series of different sizes. It divides by $a_t$, so it **breaks** when an actual value is 0 or near 0 (daily sales with zero-sale days, temperatures near 0 °C).

:::tip
Choose by the loss that matters. If one big miss is a disaster (stock-outs, flood levels), use RMSE. If every unit of error costs the same, use MAE. If you need to compare across products of different sizes, use MAPE (when no $a_t$ is near 0).
:::

## The Benchmark: The Naive Forecast

The **naive forecast** uses last period's actual value as this period's forecast, with no model at all:

$$f_{t+1} = a_t$$

It is not meant to be used. It is the baseline any real method must beat. For a random walk it is actually the best possible forecast (see [the best forecast](/08_1_mmse_forecasts)), which is why stock prices are so hard to beat.

Other common benchmarks:

- **Seasonal naive:** $f_{n+l} = a_{n+l-s}$, "same month last year".
- **Mean forecast:** $f_{n+l} = \bar a$.

A model that cannot beat these is not worth its complexity.

## Theil's U Statistics

### U₂: you versus naive

Compare your **relative** one-step errors with the naive forecast's relative errors:

:::formula theil-u2 | Theil's U2
$$U_2 = \sqrt{\frac{\sum_{t=1}^{n-1}\left(\frac{f_{t+1} - a_{t+1}}{a_t}\right)^2}{\sum_{t=1}^{n-1}\left(\frac{a_{t+1} - a_t}{a_t}\right)^2}}$$

*Derive it:* your squared relative errors divided by the naive forecast's. $U_2 < 1$ means you beat \"same as last time\".
:::

Why is the denominator "the naive forecast's error"? Put $f_{t+1} = a_t$ into the numerator: $f_{t+1} - a_{t+1} = a_t - a_{t+1}$, which squared is the denominator term. So the **naive forecast scores exactly** $U_2 = 1$, and

- $U_2 < 1$: better than naive;
- $U_2 = 1$: no better than naive;
- $U_2 > 1$: worse than naive; you would have done better by doing nothing.

**Worked, on the five months** (four terms, $t = 1$ to $4$):

| $t$ | numerator term $\left(\frac{f_{t+1}-a_{t+1}}{a_t}\right)^2$ | denominator term $\left(\frac{a_{t+1}-a_t}{a_t}\right)^2$ |
|---|---|---|
| 1 | $(2/100)^2 = 0.000400$ | $(10/100)^2 = 0.010000$ |
| 2 | $(3/110)^2 = 0.000744$ | $(5/110)^2 = 0.002066$ |
| 3 | $(5/105)^2 = 0.002268$ | $(15/105)^2 = 0.020408$ |
| 4 | $(3/120)^2 = 0.000625$ | $(5/120)^2 = 0.001736$ |
| Sum | $0.004036$ | $0.034210$ |

$$U_2 = \sqrt{\frac{0.004036}{0.034210}} = \sqrt{0.1180} = 0.344$$

The forecaster's errors are about a third of the naive forecast's. Only the sizes matter, so the signs inside the squares don't.

### U₁: a 0-to-1 score

:::formula theil-u1 | Theil's U1
$$U_1 = \frac{\sqrt{\sum (a_t - f_t)^2}}{\sqrt{\sum a_t^2} + \sqrt{\sum f_t^2}}$$

*Derive it:* RMSE scaled by the sizes of the actuals and the forecasts, so it lies between 0 (perfect) and 1.
:::

Here $\sqrt{51} = 7.141$, $\sqrt{\sum a_t^2} = 246.48$, $\sqrt{\sum f_t^2} = 246.90$, so $U_1 = \frac{7.141}{493.38} = 0.0145$. Closer to 0 is better.

**Why $0 \le U_1 \le 1$?** Think of the actuals and forecasts as vectors $\mathbf a$ and $\mathbf f$. The numerator is the length of $\mathbf a - \mathbf f$, and the triangle inequality says the length of a difference is at most the sum of the lengths: $\lVert\mathbf a - \mathbf f\rVert \le \lVert\mathbf a\rVert + \lVert\mathbf f\rVert$. So the ratio is at most 1, and it is 0 only for a perfect forecast.

## Real Comparisons from the Slides

**Nottingham temperatures**, forecasts for 24 months (1938–39) made at the end of 1937 (°F):

| Method | ME | RMSE | MAE | MAPE | $U_2$ |
|---|---|---|---|---|---|
| Mean | 0.88 | 7.79 | 6.76 | 13.68 | 1.54 |
| Naive (last value) | 12.73 | 14.90 | 12.73 | 23.71 | 2.71 |
| Seasonal naive | 0.73 | 2.93 | 1.95 | 4.10 | 0.64 |
| Seasonal means | 0.88 | 2.32 | 1.69 | 3.54 | 0.49 |
| Fourier regression | 0.88 | 2.13 | 1.62 | 3.39 | 0.46 |
| SARIMA$(1,0,0)(1,1,1)_{12}$ | 0.61 | 2.35 | 1.80 | 3.80 | 0.51 |

The naive forecast repeats December's temperature for two years: hopeless for a seasonal series ($U_2 = 2.71$). Every method that knows about the season beats it. The positive ME (about $+0.9$) says 1938–39 were slightly warmer than forecast.

**Parsimony wins out of sample.** The log lynx series, fitted on 1821–1920 and tested on 1921–34:

| Model | AIC | BIC | in-sample $\hat\sigma_a$ | RMSE, 1–14 steps |
|---|---|---|---|---|
| AR(2) | 5.73 | 16.16 | 0.236 | **0.282** |
| AR(4) | 3.01 | 18.64 | 0.228 | 0.286 |
| AR(8) | 0.77 | 26.82 | 0.216 | 0.320 |
| AR(12) | −10.80 | 25.67 | 0.193 | 0.358 |

More lags always shrink the in-sample error, and AIC keeps falling. But the simplest model forecasts best. Each extra parameter is estimated with noise, and that noise goes straight into the forecasts. BIC, which charges $\ln n$ per parameter instead of 2 (see [information criteria](/07_1_information_criteria)), picks the AR(2). The lecture's rule: if AR(2) and AR(8) have nearly the same AIC, prefer the AR(2).

:::key
- Error $e_t = a_t - f_t$. ME and MPE measure **bias** (signs cancel); MSE, RMSE, MAE and MAPE measure **size**.
- RMSE $\ge$ MAE; RMSE punishes large errors more. MAPE and MPE are scale-free but fail when $a_t \approx 0$.
- Naive forecast $f_{t+1} = a_t$ is the benchmark; seasonal naive is the benchmark for seasonal data.
- $U_2$ = your relative errors over the naive forecast's: $< 1$ better than naive, $> 1$ worse. $U_1 \in [0, 1]$, closer to 0 better.
- Judge models on held-out data: a parsimonious model often forecasts better than one with the best in-sample fit.
:::

:::mistakes
- Concluding "ME ≈ 0, so the forecast is accurate". It only says the errors cancel.
- Swapping the sign convention. Here $e_t = a_t - f_t$, so a positive ME means forecasts were too **low**.
- Putting $a_{t+1}$ in the denominator of $U_2$. Both sums divide by the **earlier** actual $a_t$.
- Using MAPE or $U_2$ on data containing zeros. Use MAE, RMSE or a scaled measure such as MASE (MAE divided by the in-sample MAE of the naive forecast).
- Believing the lecture table's descriptions of ME as "percentage points" and MAE as "absolute percentage points". The corrected slide says ME and MAE are in the **units of the data**; only MPE and MAPE are in percent.
:::

:::exam
- "Actual (50, 52, 48, 55), forecast (51, 50, 49, 53): compute ME, MSE, MAE, MPE, MAPE and Theil's $U_2$. Is the method better than naive?" (slide exercise; a stock numerical).
- "Model A has RMSE 10 and MAE 6; model B has RMSE 8 and MAE 7. What does this tell you?"
- "Which measures cannot be used when some actual values are 0?"
- "Explain the advantages of parsimonious models" and "why a long realisation helps" (lecture lists).
:::

:::def
For actual values $a_t$ and forecasts $f_t$ with errors $e_t = a_t - f_t$: $\text{ME} = \frac1n\sum e_t$ and $\text{MPE} = \frac{100}{n}\sum e_t/a_t$ measure bias; $\text{MSE} = \frac1n\sum e_t^2$, $\text{MAE} = \frac1n\sum|e_t|$ and $\text{MAPE} = \frac{100}{n}\sum |e_t|/|a_t|$ measure accuracy. **Theil's $U_2$** is the square root of the ratio of the sum of squared relative one-step errors of the forecast to that of the naive forecast $f_{t+1} = a_t$; $U_2 < 1$ means the method beats the naive forecast.
:::

## Quick Check

:::q Q1 · Actual (50, 52, 48, 55), forecast (51, 50, 49, 53). Compute ME, MSE, MAE, MAPE and $U_2$.
:::ans
Errors $(-1, 2, -1, 2)$. ME $= 2/4 = 0.5$ (slight under-forecasting). MSE $= (1+4+1+4)/4 = 2.5$. MAE $= 6/4 = 1.5$. Percentage errors $-2.000, 3.846, -2.083, 3.636$, so MPE $= 0.85\%$ and MAPE $= 2.89\%$.

$U_2$: numerator $(2/50)^2 + (1/52)^2 + (2/48)^2 = 0.00371$; denominator $(2/50)^2 + (4/52)^2 + (7/48)^2 = 0.02878$. $U_2 = \sqrt{0.1287} = 0.36 < 1$: better than naive.
:::
:::

:::q Q2 · Model A: RMSE 10, MAE 6. Model B: RMSE 8, MAE 7. Interpret.
:::ans
A is usually closer (smaller MAE) but makes a few large errors, which squaring inflates (big RMSE − MAE gap). B's errors are more uniform. If large misses are costly, choose B; if every unit of error costs the same, choose A.
:::
:::

:::q Q3 · An MA(1) $Y_t = 20 + a_t - 0.5a_{t-1}$ has $\sigma_a = 2$. Give the 95% PI half-widths for $l = 1$ and for all $l \ge 2$.
:::ans
$l = 1$: $1.96 \times 2 = 3.92$. For $l \ge 2$ the error contains two shocks with $\psi_1 = -0.5$, so the half-width is $1.96 \times 2\sqrt{1 + 0.25} = 4.38$, and it stays there because an MA(1) forgets after one step (the forecast is just $\mu = 20$).
:::
:::
