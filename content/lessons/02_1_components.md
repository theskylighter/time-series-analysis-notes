**Almost every series you meet is a mixture of four things: a slow trend, a seasonal pattern with a fixed calendar period, longer irregular cycles, and leftover noise. Decomposition pulls them apart so you can study, remove or forecast each one, and the first decision is whether the pieces add or multiply.** That choice is made by looking at one thing: do the seasonal swings grow with the level of the series?

*You need:* [1.1 Why Time Series Is Different](/01_1_why_time_series) and [1.3 Stationarity](/01_3_stationarity) (why a trend or a fixed calendar pattern breaks it).

## The Problem: One Line, Four Stories

A shop's quarterly sales jump from 400 to 520 between Q2 and Q3. Was Q3 a good quarter? You cannot tell from the raw number, because four different effects are mixed into it:

- the business is **growing** every year (trend),
- Q3 is **always** the festival quarter (season),
- the economy may be in a **boom** (cycle),
- and something **random** happened this year (noise).

What's wrong with reading the raw series directly?

- A seasonal jump looks like growth, and a seasonal dip looks like a crisis.
- Forecasting "next quarter = this quarter" fails every time the season changes.
- The models of the next chapters (MA, AR, ARMA) need a **stationary** series. A trend or a fixed calendar pattern breaks stationarity, so those parts must be removed first.

## The Idea: Name Each Ingredient

$$Y_t = \text{Trend} \;\oplus\; \text{Season} \;\oplus\; \text{Cycle} \;\oplus\; \text{Irregular}$$

where $\oplus$ is either "plus" or "times" (decided below).

| Component | Symbol | What it is | Example |
|---|---|---|---|
| Trend | $T_t$ | long-run, smooth rise or fall of the level | population growth, inflation |
| Seasonal | $S_t$ | pattern that repeats with a **fixed, known** period | December retail spike ($s = 12$), weekend traffic ($s = 7$) |
| Cyclical | $C_t$ | up-and-down swings of **irregular** length, usually longer than a year | business cycles, the roughly 11-year sunspot cycle, lynx numbers |
| Irregular | $I_t$ | what is left: unpredictable noise | a strike, a freak storm |

The slides' mnemonic is **TSCI**: Trend, Season, Cycle, Irregular. Here is a made-up monthly series pulled apart into its pieces (no cycle, to keep it simple):

<<SVG:components_stack>>

### Seasonal versus cyclical: the one comparison examiners love

| | Seasonal | Cyclical |
|---|---|---|
| Period | fixed, tied to the calendar | varies from cycle to cycle |
| Length | under a year (month, quarter, week) | usually more than a year |
| Predictable timing? | yes | no |
| Cause | calendar, weather, festivals, institutions | the economy, ecology, the Sun |

Test: **if you can name the date of the next peak in advance, it is seasonal.** Sunspot peaks arrive every 8 to 13 years, mostly 10 to 12, so they are cyclical even though they repeat.

:::analogy
Your weight over ten years. The **trend** is the slow drift as you age. The **season** is the two kilos you gain every Diwali and lose by February, on schedule. The **cycle** is the stretch of a few years when work was stressful and you ate badly; it ended when it ended, not on a date. The **irregular** part is the day-to-day wobble from what you ate yesterday.
:::

### What the irregular part should look like

After removing trend, season and cycle, what remains should ideally be **white noise**: mean zero, constant variance, no autocorrelation. If it is not (for example its lag-1 autocorrelation is clearly positive), there is structure left, and that structure is exactly what MA, AR and ARMA models in [Chapters 3 and 4](/03_2_ma_processes) are built to capture. This is why decomposition comes first in the course: it hands the noise over to the models.

## Additive or Multiplicative?

There are two ways to combine the pieces.

**Additive:**

:::formula additive-model | Additive decomposition
$$Y_t = T_t + S_t + C_t + I_t$$

*Derive it:* use it when the seasonal swing stays the same size while the level changes.
:::

Each seasonal effect is a fixed number of **units** ("Q3 sells 30 units more than the trend"). The seasonal effects add up to $0$ over one period, because they are deviations around the level.

**Multiplicative:**

:::formula mult-model | Multiplicative decomposition
$$Y_t = T_t \times S_t \times C_t \times I_t$$

*Derive it:* use it when the seasonal swing grows with the level. Taking logs turns it into the additive form.
:::

Each seasonal effect is a **percentage** of the level ("Q3 sells 30% more than the trend", $S = 1.3$). The seasonal indices average $1$ over one period.

:::try Additive model: trend $T = 200$, Q3 seasonal effect $S = +30$, $C = 0$, irregular $I = -5$. Find $Y$ and the deseasonalised value.
:::ans
**Step 1.** $Y = 200 + 30 + 0 - 5 = 225$.

**Step 2. Deseasonalise** by subtracting the season: $225 - 30 = 195$.

**Step 3.** $195 = T + I$: the trend plus the irregular part, with the Q3 effect removed.
:::
:::

:::try Multiplicative model: $T = 200$, $S = 1.3$, $C = 1$, $I = 0.98$. Find $Y$ and the deseasonalised value.
:::ans
**Step 1.** $Y = 200 \times 1.3 \times 1 \times 0.98 = 254.8$.

**Step 2. Deseasonalise** by dividing: $\frac{254.8}{1.3} = 196$.

**Step 3.** In logs it is additive: $\ln Y = \ln 200 + \ln 1.3 + \ln 0.98$.
:::
:::

### Discover the difference with numbers

Take the same seasonal shape at two trend levels, 100 (early years) and 400 (later years).

Multiplicative indices $0.8, 1.0, 1.3, 0.9$ (they average 1):

| Level | Q1 | Q2 | Q3 | Q4 | Swing (max − min) |
|---|---|---|---|---|---|
| 100 | 80 | 100 | 130 | 90 | 50 |
| 400 | 320 | 400 | 520 | 360 | 200 |

Additive effects $-20, 0, +30, -10$ (they sum to 0):

| Level | Q1 | Q2 | Q3 | Q4 | Swing (max − min) |
|---|---|---|---|---|---|
| 100 | 80 | 100 | 130 | 90 | 50 |
| 400 | 380 | 400 | 430 | 390 | 50 |

Here are the two versions over twelve years, with the trend rising from 100 to 400:

<<SVG:additive_vs_mult>>

In the first year the two series are identical. Later, the multiplicative swing has grown four-fold with the level, while the additive swing stays at 50. **That is the whole diagnostic:**

- swings stay the same size as the level changes → **additive**;
- swings grow (or shrink) in proportion to the level → **multiplicative**.

The slides' real examples: Nottingham monthly temperature (swing the same every year, trend nearly flat) is additive; AirPassengers (yearly swing several times larger in 1960 than in 1949) is multiplicative.

### Logs turn multiplication into addition

Take logs of the multiplicative model:

$$\ln Y_t = \ln T_t + \ln S_t + \ln C_t + \ln I_t$$

Now it is an **additive** model for $\ln Y_t$. Check it on the numbers above: the log-swing of the multiplicative series is $\ln 1.3 - \ln 0.8 = 0.486$ at **both** levels (since $\ln(400 \times 1.3) - \ln(400 \times 0.8) = \ln 1.3 - \ln 0.8$; the level cancels). For the additive series the log-swing falls from $0.486$ to $0.124$, which tells you logging an already-additive series is the wrong move.

So the practical rule is:

1. Plot the series.
2. If the seasonal swings grow with the level, **take logs** (or use a multiplicative decomposition).
3. Then treat the result as additive.

:::tip When to log
Log when the variation is a percentage of the level: sales, prices, passengers, GDP. Do not log a series that can be zero or negative (temperatures in °C, profits, changes), or one whose swings are already constant.
:::

## Reading One Value: Back Out a Component

Once you have the components, any one of them can be recovered by dividing (multiplicative) or subtracting (additive).

**Slide exercise.** In a multiplicative model $Y_t = 180$, $T_t = 140$, $S_t = 1.25$. Find $I_t$.

*Step 1. Write the model and solve it for $I_t$.* With no cycle, $Y_t = T_t \times S_t \times I_t$. Divide both sides by $T_t \times S_t$:

$$I_t = \frac{Y_t}{T_t \times S_t}.$$

*Step 2. Substitute:*

$$I_t = \frac{180}{140 \times 1.25} = \frac{180}{175} = 1.029.$$

So this value is about 2.9% above what trend and season predict. Note what $T_t \times S_t = 175$ means: the "expected" value for this period.

**Deseasonalised values.** "Deseasonalised" (seasonally adjusted) means the season has been divided out: $Y_t / S_t$. If December's index is $1.30$ and the deseasonalised December value is $200$, the actual value was $200 \times 1.30 = 260$.

## Did You Pick the Right Model? Check the Leftovers

A wrong choice leaves a footprint in the irregular component. If you force an additive model onto a multiplicative series, the seasonal effect is a fixed number of units in every year, too big when the level is low and too small when it is high. The error lands in $I_t$, and its spread **fans out** as the level rises. (On AirPassengers the slides show the additive residual spread growing from the first third to the last third of the data, while the multiplicative residual stays at a stable few percent.)

So always plot the remainder. A remainder that fans out, or that is still autocorrelated, says the decomposition is incomplete.

:::key
- $Y$ = trend + season + cycle + irregular (TSCI), combined by $+$ or $\times$.
- Seasonal = fixed, calendar-tied period. Cyclical = irregular length, usually longer than a year.
- Constant swings → additive (effects sum to 0). Swings growing with the level → multiplicative (indices average 1).
- $\ln$ turns a multiplicative model into an additive one.
- The irregular part should look like white noise; if not, model it with ARMA ([Chapter 4](/04_3_arma_weights)), or revisit the decomposition.
:::

:::mistakes
- Calling the business cycle "seasonal" because it repeats. Repetition is not enough; the period must be fixed and known.
- Deciding additive vs multiplicative from the trend. It is decided by the **seasonal swings**: do they grow with the level?
- Additive effects that do not sum to zero (or multiplicative indices that do not average one). Part of the level has been wrongly labelled "seasonal"; normalise them (see [Lesson 2.2](/02_2_ratio_to_moving_average)).
- Deseasonalising a multiplicative series by subtracting $S_t$. Divide.
- Taking logs of a series that has zeros or negative values.
:::

:::exam
- "Explain the components of a time series with examples" and "distinguish seasonal from cyclical variation" (short answers, 2 to 5 marks).
- "When is a multiplicative model appropriate? How can it be made additive?" Answer: swings proportional to the level; take logs.
- Classify: (a) a 7-day pattern in web traffic, (b) a bank strike, (c) 11-year sunspot swings, (d) population growth. Answers: seasonal (period 7), irregular, cyclical, trend.
- Midsem Problem Sheet Q3 uses exactly these two models ($a + bt + S_t + \varepsilon_t$ versus $(a+bt)S_t + \varepsilon_t$) and asks which seasonal difference makes each stationary: solved in [Practice 1](/p1_midsem_problem_sheet).
:::

:::def
**Classical decomposition** writes a series as trend $T_t$ (long-run movement), seasonal $S_t$ (pattern of fixed, known period), cyclical $C_t$ (swings of varying length, usually over a year) and irregular $I_t$ (random remainder). In the **additive** model $Y_t = T_t + S_t + C_t + I_t$ the seasonal effects have constant size and sum to zero over a period; in the **multiplicative** model $Y_t = T_t S_t C_t I_t$ they are proportional to the level and average one. Taking logarithms converts the multiplicative model into an additive one.
:::

## Quick Check

:::q Q1 · Quarterly ice-cream sales: Q3 is 40 units above trend in 2015 (level about 200) and 160 units above trend in 2025 (level about 800). Additive or multiplicative?
:::ans
**Step 1. Compare the size of the Q3 effect in units:** 40 in 2015, 160 in 2025. Not constant, so not additive.

**Step 2. Compare it as a percentage of the level:**
$$\frac{40}{200} = 0.20, \qquad \frac{160}{800} = 0.20.$$
Constant: Q3 is 20% above trend both times.

**Step 3. Conclude.** A seasonal effect that is a fixed percentage of the level is multiplicative, with $S_{Q3} \approx 1.2$.

**Answer:** **multiplicative**. Take logs, or use a multiplicative decomposition.
:::
:::

:::q Q2 · In a multiplicative model, the trend is 250, the seasonal index for this month is 0.8 and the actual value is 210. Is this month better or worse than expected, and by how much?
:::ans
**Step 1. Expected value from trend and season:** $T \times S = 250 \times 0.8 = 200$.

**Step 2. Irregular part:** solve $Y = T \times S \times I$ for $I$:
$$I = \frac{Y}{T \times S} = \frac{210}{200} = 1.05.$$

**Step 3. Read it:** $I = 1.05$ means 5% above what trend and season predict.

**Answer:** **5% better than expected.** The raw value 210 is below the trend (250), but that is only this month's seasonal dip (index 0.8); after adjusting for it, the month did well.
:::
:::

:::q Q3 · Why must additive seasonal effects sum to zero over a year?
:::ans
**Step 1. What a seasonal effect means.** In $Y_t = T_t + S_t + I_t$, $S_t$ is how far this part of the year sits above or below the level.

**Step 2. Suppose they did not sum to zero**, say quarterly effects summing to $+12$. Then over every year the "season" adds $12/4 = 3$ per quarter on average.

**Step 3. That is not a seasonal pattern.** A constant $+3$ in every quarter of every year is a shift in the level, so it belongs in the trend $T_t$, not in $S_t$.

**Answer:** forcing the sum to zero (or the multiplicative indices to average one) keeps the **level** in $T_t$ and only the **within-year shape** in $S_t$.
:::
:::
