**In a time series the order of the numbers carries information, because neighbouring values depend on each other.** Ordinary statistics assumes independent data; time series analysis is the study of that dependence, and the rest of this course is about describing it, modelling it and using it to forecast.

*You need:* [Chapter 0](/00_1_expectation), especially [correlation](/00_3_covariance).

## The Problem: Two Lists of 100 Numbers

Your professor opens the course with two lists, each of 100 numbers:

- $X_1, \dots, X_{100}$ are the results of rolling a die 100 times.
- $X_1, \dots, X_{100}$ are the closing prices of one stock on 100 consecutive days.

Shuffle the dice list and nothing is lost: roll 37 tells you nothing about roll 38. Shuffle the stock list and the story is destroyed, because today's price is close to yesterday's.

Classical statistics (the kind you did in earlier semesters) assumes the data are **i.i.d.**: independent and identically distributed, for example $X_1, \dots, X_n \sim N(\mu, \sigma^2)$. Under that assumption the order does not matter. What's wrong with using it on the stock prices?

- The sample mean and variance ignore the order, so they give the same answer for the real series and a shuffled one. They miss trend, seasonality and the link between neighbours.
- Standard errors computed under independence are wrong (usually too small) when the values are dependent.
- Forecasting is impossible: if tomorrow were independent of today, the past would be useless.

## The Idea: Order Is Information

A **time series** is a set of observations of one quantity recorded in time order. Because each value is related to its neighbours, the order itself is data.

:::analogy
Think of the pages of a novel versus a bag of Scrabble tiles. Shake the bag and you still have the same tiles; nothing was lost. Shuffle the pages of a novel and you have the same words, but the story is gone. A time series is the novel.
:::

## Discover It with Small Numbers

How do you *measure* "neighbours depend on each other"? You already know the tool: the **correlation** from [lesson 0.3](/00_3_covariance). Pair each value with the **next** one, $(y_1, y_2), (y_2, y_3), \dots$, and ask whether the pairs move together. That correlation of a series with its own next value is the **lag-1 sample autocorrelation**:

$$r_1 = \frac{\sum_{t=1}^{n-1}(y_t - \bar y)(y_{t+1} - \bar y)}{\sum_{t=1}^{n}(y_t - \bar y)^2}$$

- The **numerator** is the covariance idea: multiply each deviation by the **next** deviation and add.
- The **denominator** is the variance idea: the sum of squared deviations. It scales $r_1$ to lie between $-1$ and $1$.

The picture first. The die rolls jump with no memory; the price stays close to where it was the day before:

<<SVG:die_vs_stock>>

**Worked example.** Take the slides' six closing prices $100, 102, 101, 105, 107, 106$.

*Step 1. Mean:* $\bar y = \dfrac{100 + 102 + 101 + 105 + 107 + 106}{6} = \dfrac{621}{6} = 103.5$.

*Step 2. Deviations, squares and neighbour products:*

| $t$ | $y_t$ | $y_t - 103.5$ | $(y_t - 103.5)^2$ | $(y_t - \bar y)(y_{t+1} - \bar y)$ |
|---|---|---|---|---|
| 1 | 100 | $-3.5$ | 12.25 | $(-3.5)(-1.5) = 5.25$ |
| 2 | 102 | $-1.5$ | 2.25 | $(-1.5)(-2.5) = 3.75$ |
| 3 | 101 | $-2.5$ | 6.25 | $(-2.5)(1.5) = -3.75$ |
| 4 | 105 | $1.5$ | 2.25 | $(1.5)(3.5) = 5.25$ |
| 5 | 107 | $3.5$ | 12.25 | $(3.5)(2.5) = 8.75$ |
| 6 | 106 | $2.5$ | 6.25 | (no next value) |
| **sum** | | | **41.5** | **19.25** |

There are $n - 1 = 5$ neighbour products, because the last value has no next value.

*Step 3. Divide:* $r_1 = \dfrac{19.25}{41.5} = 0.46$.

Positive: four of the five neighbour products are positive, so above-average days tend to follow above-average days.

**Now shuffle** the same six numbers into $100, 105, 101, 107, 102, 106$:

| $t$ | $y_t$ | $y_t - 103.5$ | neighbour product |
|---|---|---|---|
| 1 | 100 | $-3.5$ | $(-3.5)(1.5) = -5.25$ |
| 2 | 105 | $1.5$ | $(1.5)(-2.5) = -3.75$ |
| 3 | 101 | $-2.5$ | $(-2.5)(3.5) = -8.75$ |
| 4 | 107 | $3.5$ | $(3.5)(-1.5) = -5.25$ |
| 5 | 102 | $-1.5$ | $(-1.5)(2.5) = -3.75$ |
| 6 | 106 | $2.5$ | — |
| **sum** | | | **$-26.75$** |

The denominator is unchanged (same numbers, so the same squares: 41.5), but now $r_1 = \dfrac{-26.75}{41.5} = -0.64$. Every product is negative: the shuffled series zig-zags.

| Version | Mean | $\sum (y-\bar y)^2$ | $r_1$ |
|---|---|---|---|
| Original order | 103.5 | 41.5 | $+0.46$ |
| Shuffled | 103.5 | 41.5 | $-0.64$ |

Same numbers, same mean, same spread, completely different dependence. **The mean and variance are blind to order; $r_1$ is not.** On the slides, the same experiment on 100 real S&P 500 closes takes $r_1$ from 0.88 (real order) to about $-0.11$ (fully shuffled), while 100 dice rolls give $r_1 = 0.04$ in any order.

## Three Kinds of Data

| Type | What varies | Example |
|---|---|---|
| **Cross-sectional** | many individuals, **one** time | marks of 40 students in one test; closing prices of 20 stocks on one day |
| **Time series** | **one** individual, many times | one stock's closing price for 6 months; monthly rainfall at Mumbai |
| **Panel** (longitudinal) | many individuals, many times | marks of 40 students across 6 tests; yearly sales of 10 companies over 10 years |

A quick test: ask "how many units?" and "how many time points?". One unit and many times is a time series.

## Notation and Sampling Frequency

Observations are taken at equally spaced times:

$$X_t,\ X_{t+h},\ X_{t+2h},\ X_{t+3h},\ \dots$$

Here $h$ is the **gap between observations** and $1/h$ is the **sampling frequency** (observations per unit time). Put both in the same unit, then invert.

| Series | $h$ | $1/h$ |
|---|---|---|
| Daily temperature | 1 day | 1 per day |
| Temperature every second day | 2 days | $\tfrac12$ per day |
| Sensor every 3 hours | $\tfrac18$ day | 8 per day |
| Hourly electricity demand | $\tfrac1{24}$ day | 24 per day |
| Monthly rainfall | $\tfrac1{12}$ year | 12 per year |
| Quarterly enrolment | $\tfrac14$ year | 4 per year |

The **seasonal period** you will meet later is $1/h$ measured per year: 12 for monthly data, 4 for quarterly. The choice of $h$ changes what you can see: the slides' Nottingham temperatures show a clear 12-month wave when sampled monthly, but the wave vanishes completely in annual averages.

## What Time Series Usually Look Like

Plot almost any real series and you will see some mix of these features:

- **Trend:** a long-run rise or fall in the level (India's population, the airline passenger count).
- **Seasonality:** a pattern that repeats with a **fixed, known** period (temperature every 12 months, sales every 4 quarters).
- **Cycles:** rises and falls with **no fixed** period, usually longer than a year (business cycles, the roughly 10-year lynx cycle with uneven lengths).
- **Changing spread:** the size of the wiggles changes over time (the airline series swings more as it grows; stock returns are calm, then wild in a crisis).
- **Level shifts:** a sudden permanent change in the level (Nile flow dropped around 1899).

Cycles are **not** seasonality. If you know the period in advance from the calendar, it is seasonal; if the period wanders, it is a cycle.

## The Steps of an Analysis

The slides list four steps:

1. **Plot** the data and look at it.
2. **Study the past** behaviour.
3. **Identify patterns**: trend, seasons, changing spread, dependence between neighbours.
4. **Forecast**, using a model of those patterns.

The goals are of two kinds: **explanatory** (understand the random mechanism that produced the series) and **predictive** (forecast future values). A model also lets you build confidence intervals and test hypotheses about its parameters, which is impossible if you treat the data as i.i.d. and ignore the dependence.

:::key
- Time series data are **ordered** and **dependent**; i.i.d. methods do not apply directly.
- The mean and variance ignore order; autocorrelation ($r_1$ and friends) measures it.
- Cross-sectional: many units, one time. Time series: one unit, many times. Panel: both.
- $h$ is the gap between observations, $1/h$ the sampling frequency.
- Typical features: trend, seasonality (fixed period), cycles (irregular period), changing spread.
- Steps: plot, study the past, find patterns, forecast.
:::

:::mistakes
- Calling a cycle "seasonality". Seasonal periods are fixed and known (12 months); cycles are not.
- Confusing $h$ with $1/h$. "Every 3 hours" is $h = \frac18$ day and a frequency of 8 per day, not the other way round.
- Classifying "daily sales of 50 stores for a year" as a time series. Many units over time is **panel** data.
- Thinking a shuffled series has "the same statistics". It has the same mean and variance, but its autocorrelation is destroyed.
:::

:::exam
- "What is the main difference between time series data and ordinary statistical samples?" Answer: dependence and order; give the dice versus stock prices example.
- "Classify the following data as cross-sectional, time series or panel" (2 marks each).
- "A sensor records every $k$ minutes; find $h$ and $1/h$."
- "Compute $r_1$ for $y = \dots$" (5 numbers by hand; show mean, deviations, both sums).
- "State the steps of time series analysis" and "name the typical components of a series".
:::

:::def
A **time series** is a sequence of observations $X_t, X_{t+h}, X_{t+2h}, \dots$ of one variable recorded at equally spaced time points, where $h$ is the sampling interval and $1/h$ the sampling frequency. Unlike an i.i.d. sample, the observations are ordered and dependent, so the order carries information.
:::

## Quick Check

:::q Q1 · Compute $r_1$ for $y = 10, 12, 11, 14, 15$ (slide exercise).
:::ans
**Step 1. Mean:** $\bar y = \dfrac{10 + 12 + 11 + 14 + 15}{5} = \dfrac{62}{5} = 12.4$.

**Step 2. Table:**

| $t$ | $y_t$ | $y_t - 12.4$ | square | product with next deviation |
|---|---|---|---|---|
| 1 | 10 | $-2.4$ | 5.76 | $(-2.4)(-0.4) = 0.96$ |
| 2 | 12 | $-0.4$ | 0.16 | $(-0.4)(-1.4) = 0.56$ |
| 3 | 11 | $-1.4$ | 1.96 | $(-1.4)(1.6) = -2.24$ |
| 4 | 14 | $1.6$ | 2.56 | $(1.6)(2.6) = 4.16$ |
| 5 | 15 | $2.6$ | 6.76 | — |
| **sum** | | | **17.2** | **3.44** |

**Step 3. Divide:** $r_1 = \dfrac{3.44}{17.2} = 0.20$.

**Answer:** $\boxed{r_1 = 0.20}$, weakly positive.
:::
:::

:::q Q2 · A meter records every 15 minutes. Find $h$ and $1/h$ in days.
:::ans
**Step 1. Convert to the same unit.** One day has $24 \times 60 = 1440$ minutes.

**Step 2. The gap:** $h = 15 \text{ minutes} = \dfrac{15}{1440} \text{ day} = \dfrac{1}{96} \text{ day}$.

**Step 3. Invert:** $1/h = 96$ observations per day. (Check: 4 per hour × 24 hours = 96.)

**Answer:** $\boxed{h = \tfrac{1}{96} \text{ day}, \; 1/h = 96 \text{ per day}}$.
:::
:::

:::q Q3 · Classify: (a) monthly unemployment in 10 states over 5 years; (b) GDP growth of the G20 in 2023; (c) hourly electricity demand of one city.
:::ans
Ask two questions for each: how many units, how many time points?

| | Units | Time points | Type |
|---|---|---|---|
| (a) | 10 states | 60 months | **Panel** |
| (b) | 20 countries | 1 year | **Cross-sectional** |
| (c) | 1 city | many hours | **Time series** |
:::
:::
