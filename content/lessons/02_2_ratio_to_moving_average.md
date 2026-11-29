**To find the seasonal pattern, first estimate the trend with a moving average whose window is exactly one season long (so the season averages out), then compare each value with that trend. The ratios (or differences), averaged by season and rescaled, are the seasonal indices.** This is the classical "ratio-to-moving-average" method, and the professor's quarterly sales example is worked here step by step.

*You need:* [2.1 Trend, Season, Cycle and Noise](/02_1_components) (additive versus multiplicative).

## The Problem: Season and Trend Hide Each Other

Here are three years of quarterly sales (the slides' example):

| | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Year 1 | 30 | 45 | 60 | 35 |
| Year 2 | 34 | 50 | 66 | 40 |
| Year 3 | 38 | 56 | 72 | 44 |

You want to say "Q3 is $x$% above normal". But "normal" is moving: the business grows every year, so Q3 of year 3 (72) is high partly because of the season and partly because of growth. What's wrong with the obvious shortcuts?

- **Average each quarter over the years** (Q3: $(60+66+72)/3$): the growth is mixed into every quarter's average. Q4 always comes later in the year than Q1, so it gets a little extra "trend" credit.
- **Compare each value with the yearly average**: the yearly average is one number for the whole year, but the trend keeps rising *within* the year.

You need a trend value **for every single quarter** that contains no seasonal effect at all. Then the season is what is left over.

## The Idea: A Window One Season Long Erases the Season

Average any 4 consecutive quarters and you get exactly one Q1, one Q2, one Q3 and one Q4. The seasonal ups and downs cancel (in an additive model they sum to zero; in a multiplicative one they average to one), and what remains is the **local level**: the trend. Slide the window along one quarter at a time and you get a smooth trend curve.

- Monthly data: use a 12-month window. Quarterly: 4. Daily with a weekly pattern: 7.
- A window shorter than the season still wiggles with the season; a much longer one oversmooths and flattens real bends in the trend (the slides show windows 3, 12 and 37 on AirPassengers).

:::analogy
Judging whether a student is improving when tests alternate between easy and hard. Looking at one test score tells you little. Average each easy-hard pair and the difficulty pattern cancels, leaving a smooth "ability" curve. Then each score divided by that curve shows how much easier or harder that particular test was.
:::

### Odd versus even windows: why centring is needed

With an **odd** window the average has a natural middle. A 3-point average of $y_{t-1}, y_t, y_{t+1}$ belongs to time $t$:

$$T_t = \frac{y_{t-1} + y_t + y_{t+1}}{3}$$

With an **even** window there is no middle point. The average of quarters 1 to 4 belongs at "quarter 2.5", between Q2 and Q3, which is not a real time point. The fix: take the average of two neighbouring 4-quarter averages. The average of "2.5" and "3.5" sits exactly at 3. This is called a **centred** or **2×4 moving average**.

If you write out the 2×4 average in terms of the data, it is a 5-point weighted average:

:::formula centred-ma4 | Centred 4-term moving average
$$T_t = \frac{1}{8}y_{t-2} + \frac{1}{4}y_{t-1} + \frac{1}{4}y_t + \frac{1}{4}y_{t+1} + \frac{1}{8}y_{t+2}$$

*Derive it:* average two neighbouring 4-term averages. The two end values appear in one of them, the middle three in both.
:::

The two end quarters are the **same** quarter of different years (for example Q1 of year 1 and Q1 of year 2), each with half weight, so every quarter still gets total weight $\frac14$ and the season still cancels. For monthly data the 2×12 average works the same way, with weights $\frac{1}{24}$ at the two ends and $\frac{1}{12}$ in between.

:::try Quarterly $y = 10, 14, 18, 12, 11$. Find the centred 4-term moving average at the third value.
:::ans
**Step 1. Two 4-term averages:** $\frac{10 + 14 + 18 + 12}{4} = 13.5$ and $\frac{14 + 18 + 12 + 11}{4} = 13.75$.

**Step 2. Centre them:** $\frac{13.5 + 13.75}{2} = 13.625$.

**Step 3. With the weights:** $\frac{10}{8} + \frac{14 + 18 + 12}{4} + \frac{11}{8} = 1.25 + 11 + 1.375 = 13.625$ ✓.
:::
:::

## How It Works: The Full Worked Example

### Step 1. Four-quarter moving averages

Number the quarters $t = 1, \dots, 12$ (the data in time order: 30, 45, 60, 35, 34, 50, 66, 40, 38, 56, 72, 44). Slide a 4-quarter window one step at a time:

| Window | Values | Sum | Average | Sits at |
|---|---|---|---|---|
| $t = 1$–$4$ | 30, 45, 60, 35 | 170 | 42.5 | 2.5 |
| $t = 2$–$5$ | 45, 60, 35, 34 | 174 | 43.5 | 3.5 |
| $t = 3$–$6$ | 60, 35, 34, 50 | 179 | 44.75 | 4.5 |
| $t = 4$–$7$ | 35, 34, 50, 66 | 185 | 46.25 | 5.5 |
| $t = 5$–$8$ | 34, 50, 66, 40 | 190 | 47.5 | 6.5 |
| $t = 6$–$9$ | 50, 66, 40, 38 | 194 | 48.5 | 7.5 |
| $t = 7$–$10$ | 66, 40, 38, 56 | 200 | 50 | 8.5 |
| $t = 8$–$11$ | 40, 38, 56, 72 | 206 | 51.5 | 9.5 |
| $t = 9$–$12$ | 38, 56, 72, 44 | 210 | 52.5 | 10.5 |

A shortcut for the sums: each new window drops the oldest value and adds the next one. From 170: $170 - 30 + 34 = 174$, then $174 - 45 + 50 = 179$, and so on.

Each average sits in the **middle** of its window. The middle of quarters 1 to 4 is 2.5, between quarters.

### Step 2. Centre them

Average neighbouring pairs:

Average neighbouring pairs. The average of the values at 2.5 and 3.5 sits at 3:

| $t$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| pair | 42.5, 43.5 | 43.5, 44.75 | 44.75, 46.25 | 46.25, 47.5 | 47.5, 48.5 | 48.5, 50 | 50, 51.5 | 51.5, 52.5 |
| $T_t$ | 43 | 44.125 | 45.5 | 46.875 | 48 | 49.25 | 50.75 | 52 |

You get trend values for $t = 3$ to $t = 10$ only. Two quarters are lost at each end, because the window needs two quarters on each side.

Watch the whole procedure: the window slides, each average lands between two quarters, centring pulls it back onto a quarter, and the ratios become the seasonal indices.

<<ANIM:ratio_to_ma>>

### Step 3. Ratios (multiplicative) or differences (additive)

In the multiplicative model $Y = T \times S \times I$, dividing by the trend leaves $S \times I$: season plus noise.

| $t$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| Quarter | Q3 | Q4 | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 |
| $Y_t$ | 60 | 35 | 34 | 50 | 66 | 40 | 38 | 56 |
| $T_t$ | 43 | 44.125 | 45.5 | 46.875 | 48 | 49.25 | 50.75 | 52 |
| $Y_t/T_t$ | 1.395 | 0.793 | 0.747 | 1.067 | 1.375 | 0.812 | 0.749 | 1.077 |
| $Y_t - T_t$ | 17 | −9.125 | −11.5 | 3.125 | 18 | −9.25 | −12.75 | 4 |

### Step 4. Average by quarter (this averages out the noise)

| | Q1 | Q2 | Q3 | Q4 | Sum |
|---|---|---|---|---|---|
| Ratios | 0.747, 0.749 | 1.067, 1.077 | 1.395, 1.375 | 0.793, 0.812 | |
| Raw index | 0.748 | 1.072 | 1.385 | 0.8025 | 4.0075 |

### Step 5. Normalise so the indices average exactly 1

Four quarterly indices should sum to 4 (average 1), but these sum to $0.748 + 1.072 + 1.385 + 0.8025 = 4.0075$. Multiply each by $\frac{4}{4.0075} = 0.99813$, for example Q3: $1.385 \times 0.99813 = 1.382$:

| | Q1 | Q2 | Q3 | Q4 | Sum |
|---|---|---|---|---|---|
| Seasonal index $S$ | 0.747 | 1.070 | 1.382 | 0.801 | 4.000 |

**Reading:** Q3 sales are about 38% above trend; Q1 sales are about 25% below trend.

Why normalise? If the indices summed to more than 4, the "season" would push the whole year up on average, which is the trend's job. Normalising keeps all of the level in $T$ and only the within-year shape in $S$.

### Step 6. Deseasonalise

Divide each value by its quarter's index, $Y_t/S$:

| | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Year 1 | 40.2 | 42.1 | 43.4 | 43.7 |
| Year 2 | 45.5 | 46.7 | 47.8 | 49.9 |
| Year 3 | 50.9 | 52.3 | 52.1 | 54.9 |

For example Year 1 Q3: $60/1.382 = 43.4$. The zig-zag is gone. What remains is trend plus noise, growing steadily by roughly 1.3 per quarter:

<<SVG:sales_trend_deseason>> This is the "seasonally adjusted" series that newspapers report.

### Step 7. Forecast (trend × season)

Trend slope from the centred MA: it rises from 43 (at $t = 3$) to 52 (at $t = 10$), that is by 9 over 7 quarters, so $\frac{52 - 43}{10 - 3} = \frac{9}{7} = 1.286$ per quarter. For Q1 of year 4 ($t = 13$, three quarters after $t = 10$):

$$\hat T_{13} = 52 + 3(1.286) = 55.86, \qquad \hat Y_{13} = \hat T_{13} \times S_1 = 55.86 \times 0.747 = 41.7.$$

### The additive version

Use the differences $Y_t - T_t$ instead of ratios (row 5 of the Step 3 table). Average by quarter:

| | Q1 | Q2 | Q3 | Q4 | Sum |
|---|---|---|---|---|---|
| Raw effect | −12.125 | 3.5625 | 17.5 | −9.1875 | −0.25 |
| After subtracting the mean $-0.0625$ | −12.06 | 3.63 | 17.56 | −9.13 | 0 |

Additive effects must **sum to 0**, so you subtract their average ($-0.25/4 = -0.0625$) from each, rather than rescaling. Deseasonalise by **subtracting**: $Y_t - S$. Forecast by adding: $\hat Y_{13} = 55.86 - 12.06 = 43.8$.

:::note Which version is right here?
The swings grow a little with the level (Q3 minus Q1 is 30, 32, 34 across the three years), so the multiplicative version is the more natural fit. In an exam, do whichever is asked; if not specified, say which you chose and why ([Lesson 2.1](/02_1_components)).
:::

## The Procedure in One List (for "explain the method" questions)

1. Compute moving averages with a window equal to the seasonal period $s$.
2. If $s$ is even, centre them (2×$s$ MA). This is the trend $T_t$.
3. Divide $Y_t$ by $T_t$ (multiplicative) or subtract (additive): this leaves season + irregular.
4. Average these by season (all Q1's together, and so on): the irregular averages out.
5. Normalise: indices must average 1 (multiplicative) or sum to 0 (additive).
6. Deseasonalise: $Y_t/S$ or $Y_t - S$. Optionally fit a trend and forecast $\hat T \times S$ or $\hat T + S$.

:::key
- A moving average with window = seasonal period cancels the season and leaves the trend.
- Even window → centre it with a 2×$s$ MA (weights $\frac18, \frac14, \frac14, \frac14, \frac18$ for quarterly data).
- Ratios $Y/T$ (or differences $Y - T$), averaged by season and normalised, give the seasonal indices.
- Normalise: multiplicative indices average 1; additive effects sum to 0.
- Deseasonalise by dividing (multiplicative) or subtracting (additive).
:::

:::mistakes
- Forgetting to centre an even-length moving average, so the trend is half a period out of step with the data.
- Putting the first 4-quarter average (42.5) against $t = 2$ or $t = 3$. It belongs at $t = 2.5$; the centred value at $t = 3$ is 43.
- Skipping the normalisation step, or normalising additive effects by multiplying instead of subtracting their mean.
- Deseasonalising by multiplying by $S$ instead of dividing.
- Expecting trend values at the very start and end. A 2×4 MA loses two quarters at each end.
:::

:::exam
- "Explain the ratio-to-moving-average method of computing seasonal indices" (5 to 8 marks): the six-step list above, plus a short worked table.
- "Why must an even-length moving average be centred?" Answer: the average of an even number of points belongs between two time points; averaging two neighbouring averages puts it on a real time point.
- "Raw quarterly ratio averages are 0.90, 1.05, 1.20, 0.95. Normalise them." (slide exercise; Quick Check Q1).
- Numericals: given a short quarterly series, compute the centred MA, ratios and indices.
:::

:::def
The **ratio-to-moving-average method** estimates the trend by a centred moving average of length equal to the seasonal period, computes the ratios $Y_t/T_t$ (multiplicative model) or differences $Y_t - T_t$ (additive model), averages them for each season, and normalises the results so that the seasonal indices average one (or the additive effects sum to zero). Dividing (or subtracting) these indices from the data gives the **deseasonalised** series.
:::

## Quick Check

:::q Q1 · Raw quarterly ratio-to-MA averages are 0.90, 1.05, 1.20, 0.95. Normalise them.
:::ans
**Step 1. Sum:** $0.90 + 1.05 + 1.20 + 0.95 = 4.10$. Four quarterly indices should sum to 4.

**Step 2. Scaling factor:** $\dfrac{4}{4.10} = 0.9756$.

**Step 3. Multiply each:**

| | Q1 | Q2 | Q3 | Q4 | Sum |
|---|---|---|---|---|---|
| raw | 0.90 | 1.05 | 1.20 | 0.95 | 4.10 |
| × 0.9756 | 0.878 | 1.024 | 1.171 | 0.927 | 4.000 |

**Answer:** $\boxed{0.878,\; 1.024,\; 1.171,\; 0.927}$.
:::
:::

:::q Q2 · Quarterly data starts 20, 30, 40, 10, 24, 34. Find the first centred trend value and the first seasonal ratio.
:::ans
**Step 1. First two 4-quarter averages:**
$$\frac{20 + 30 + 40 + 10}{4} = \frac{100}{4} = 25 \;(\text{at } t = 2.5), \qquad \frac{30 + 40 + 10 + 24}{4} = \frac{104}{4} = 26 \;(\text{at } t = 3.5).$$

**Step 2. Centre:** $T_3 = \dfrac{25 + 26}{2} = 25.5$, at $t = 3$.

**Step 3. Ratio at $t = 3$** (the value there is 40):
$$\frac{Y_3}{T_3} = \frac{40}{25.5} = 1.569.$$

**Answer:** $\boxed{T_3 = 25.5,\; Y_3/T_3 = 1.569}$: this Q3 is about 57% above trend. It is one observation; you would average it with the other Q3 ratios before normalising.
:::
:::

:::q Q3 · Why does a 2×4 moving average not distort the seasonal pattern, even though its weights are unequal?
:::ans
**Step 1. Write it out.** Averaging the 4-term averages at $t - 0.5$ and $t + 0.5$:
$$\frac12\Big[\frac{y_{t-2} + y_{t-1} + y_t + y_{t+1}}{4} + \frac{y_{t-1} + y_t + y_{t+1} + y_{t+2}}{4}\Big] = \frac18y_{t-2} + \frac14y_{t-1} + \frac14y_t + \frac14y_{t+1} + \frac18y_{t+2}.$$

**Step 2. Which quarters are these?** Five consecutive quarters, so $y_{t-2}$ and $y_{t+2}$ are the **same** quarter, one year apart.

**Step 3. Total weight per quarter:** that quarter gets $\frac18 + \frac18 = \frac14$; each of the other three gets $\frac14$.

**Answer:** every season gets total weight exactly $\frac14$, so the seasonal effects still cancel completely and only the trend survives.
:::
:::
