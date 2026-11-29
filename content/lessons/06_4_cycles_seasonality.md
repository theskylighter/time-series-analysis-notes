**A season repeats with a fixed, calendar-tied period; a cycle rises and falls with no fixed period. An AR(2) with complex roots produces cycles, and its pseudo-period comes straight from the roots. Seasonality, whatever its type, is removed by one seasonal difference $Y_t - Y_{t-s}$.** This lesson also settles the problem-sheet question on additive versus multiplicative seasonality.

*You need:* [2.1 Components](/02_1_components), [4.2 AR(2)](/04_2_ar2_yule_walker) (complex roots) and [6.1 Differencing](/06_1_differencing_trends).

## The Problem: Two Kinds of Repetition

Monthly airline passengers peak every July. Sunspot numbers peak roughly every 11 years, but the gaps between peaks run from 8 to 13 years. Both series "repeat", yet:

- The airline pattern is tied to the calendar. You can say in advance that next July will be high.
- The sunspot pattern drifts. You can't name the year of the next peak exactly.

Treating both the same way goes wrong. A lag-12 difference fixes the airline data; it does nothing sensible for sunspots. So you need to tell them apart, understand where each comes from, and know the cure for each.

## The Idea: Fixed Period vs Wandering Period

| | Seasonal | Cyclical |
|---|---|---|
| Period | fixed, tied to the calendar ($s = 12, 4, 7, 24$) | not fixed |
| Length | less than a year | usually longer than a year |
| Magnitude | a stable pattern | more variable |
| Examples | AirPassengers, Nottingham temperature | sunspots, lynx trappings, business cycles |
| Model | seasonal differencing, SARIMA (next lesson) | AR(2) with complex roots |

Here are three series that "repeat", side by side. Only the first two are tied to the calendar:

<<SVG:season_vs_cycle>>

The slides' six phases of a business cycle (expansion, peak, recession, depression, trough, recovery) have no fixed timing, which is exactly what "cyclical" means.

:::analogy
A season is a train timetable: the 8:15 leaves at 8:15 every day. A cycle is a child on a swing that you push at random moments: it swings back and forth with a typical rhythm, but each random push changes the timing and size of the next swing.
:::

## Where Cycles Come From: AR(2) with Complex Roots

Take $Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + e_t$. From [AR(2) and Yule–Walker](/04_2_ar2_yule_walker), its ACF obeys the recursion

$$\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}, \qquad k \ge 2.$$

**Discover it with numbers.** For $Y_t = 1.2Y_{t-1} - 0.7Y_{t-2} + e_t$, start with $\rho_0 = 1$, $\rho_1 = \frac{\phi_1}{1 - \phi_2} = \frac{1.2}{1.7} = 0.706$ and run the recursion:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\rho_k$ | 1 | 0.706 | 0.147 | $-0.318$ | $-0.484$ | $-0.359$ | $-0.091$ | 0.141 | 0.234 | 0.181 | 0.054 |

The ACF goes down, turns negative, and comes back up to a smaller peak near lag 8: a **damped wave**. Where does a wave come from, and why about 8?

### The derivation

1. **Guess a geometric solution.** Try $\rho_k = m^k$ in the recursion: $m^k = \phi_1 m^{k-1} + \phi_2 m^{k-2}$. Divide by $m^{k-2}$:

$$m^2 - \phi_1 m - \phi_2 = 0.$$

2. **When are the solutions complex?** The discriminant is $\phi_1^2 + 4\phi_2$. If $\phi_1^2 + 4\phi_2 < 0$ the two values of $m$ are complex conjugates. (This needs $\phi_2 < 0$.)

3. **Write them in polar form**, $m = re^{\pm i\omega}$. For a quadratic $m^2 - \phi_1 m - \phi_2$:
   - the **product** of the roots is $-\phi_2$, and $re^{i\omega} \cdot re^{-i\omega} = r^2$, so $r = \sqrt{-\phi_2}$;
   - the **sum** of the roots is $\phi_1$, and $re^{i\omega} + re^{-i\omega} = 2r\cos\omega$, so

$$\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}.$$

4. **Combine the two conjugate solutions** into a real one: $\rho_k = A\,r^k\cos(\omega k + c)$. That is a cosine wave of angular frequency $\omega$, shrinking by a factor $r$ each step. One full wave takes

$$P = \frac{2\pi}{\omega}$$

time steps: the **pseudo-period**.

For the example: $\phi_1^2 + 4\phi_2 = 1.44 - 2.8 = -1.36 < 0$, so cyclical. $\sqrt{0.7} = 0.837$, so $\cos\omega = \frac{1.2}{2 \times 0.837} = \frac{1.2}{1.673} = 0.717$; $\omega = \cos^{-1}(0.717) = 0.771$ rad (calculator in radian mode); $P = 2\pi/0.771 = 6.283/0.771 = 8.15$. Damping $r = \sqrt{0.7} = 0.84$ per step. That matches the peak near lag 8 in the table. (The values $m$ are the reciprocals of the roots of $1 - \phi_1 z - \phi_2 z^2$; here $|z| = 1/0.84 = 1.195 > 1$, so the model is stationary.)

**Why only "pseudo"?** The ACF wave is regular, but the series itself keeps receiving new shocks $e_t$ that restart the swing with a random phase and size. The period is $P$ only on average, which is precisely "cyclical, not seasonal". For sunspots the slides fit $\hat\phi = (1.39, -0.69)$: $\cos\omega = 0.838$, $\omega = 0.577$, $P = 10.9$ years, close to the famous 11-year cycle.

## Seasonality: Measuring It and Choosing Its Form

**Seasonal indices** (recap of [Components of a Time Series](/02_1_components)). Quarterly sales over three years:

| | Q1 | Q2 | Q3 | Q4 | year mean |
|---|---|---|---|---|---|
| Year 1 | 10 | 14 | 8 | 12 | 11 |
| Year 2 | 12 | 16 | 10 | 14 | 13 |
| Year 3 | 14 | 18 | 12 | 16 | 15 |
| quarter mean | 12 | 16 | 10 | 14 | grand 13 |
| index | $-1$ | $+3$ | $-3$ | $+1$ | sum 0 |

Additive indices sum to zero because they are deviations **around** the level; if they did not, part of the level would be wrongly labelled seasonal. Multiplicative indices average to 1 instead ([Ratio to Moving Average](/02_2_ratio_to_moving_average)).

**Additive or multiplicative?** If the seasonal swing stays the same size as the level rises, use additive $Y = T + S + e$. If the swing grows with the level, use multiplicative $Y = T \times S \times e$, and **take logs** to make it additive. AirPassengers is the textbook multiplicative case: July minus January was $148 - 112 = 36$ in 1949 but $622 - 417 = 205$ in 1960.

**Five graphical tools** from the slides: run-sequence plot, seasonal plot (one line per year), seasonal sub-series plot (one mini-series per month), box plots by month, and the ACF (spikes at $s, 2s, 3s$) or periodogram (spike at frequency $1/s$; [lesson 9.4](/09_4_periodogram_gph)).

## One Seasonal Difference Fixes All Three Types

The **seasonal difference** is $\nabla_s Y_t = (1 - B^s)Y_t = Y_t - Y_{t-s}$: compare each month with the same month last year. (Subscript, not superscript: see the notation trap in [Differencing Away Trends](/06_1_differencing_trends).)

The slides list three ways a seasonal component $S_t$ can behave:

1. **Deterministic:** $S_t = S_{t-s}$ exactly (a fixed calendar pattern, like climate).
2. **Stationary around a fixed pattern:** $S_t = \mu^{(s)} + v_t$, where $\mu^{(s)}$ depends only on the season and $v_t$ is stationary.
3. **Seasonal random walk:** $S_t = S_{t-s} + v_t$. Each month does its own random walk across the years.

Apply $1 - B^s$ to each:

| Type | $S_t - S_{t-s}$ | Result |
|---|---|---|
| 1. deterministic | $0$ | only the noise difference is left: stationary |
| 2. stationary evolving | $\mu^{(s)} - \mu^{(s)} + v_t - v_{t-s} = v_t - v_{t-s}$ | stationary |
| 3. seasonal random walk | $v_t$ | stationary, and exactly the right cure |

**The fingerprint at lag $s$.** In type 1 with white-noise errors, what is left is $W_t = e_t - e_{t-s}$. By [shock bookkeeping](/03_1_shock_bookkeeping): the list has coefficient $1$ at lag 0 and $-1$ at lag $s$. So $\gamma_0 = 2\sigma^2$; at gap $s$ the only shared shock is $e_{t-s}$, giving $\gamma_s = (1)(-1)\sigma^2$; every other gap shares nothing. Hence

:::formula seasonal-overdiff | Seasonal difference of seasonal white noise
$$\rho_s = -\tfrac{1}{2}, \qquad \rho_k = 0 \text{ otherwise}.$$

*Derive it:* $W_t = e_t - e_{t-s}$ shares one shock at gap $s$, with coefficients $1$ and $-1$, and $\gamma_0 = 2\sigma^2$.
:::

That is the seasonal version of over-differencing. The slides' simulation ($s = 12$, $n = 144$) shows it: after $\nabla_{12}$, the ACF at lag 12 was $-0.49$ for type 1, $-0.30$ for type 2, and $0.04$ for type 3 (white noise, the perfect fix). This negative spike at lag $s$ is why SARIMA models so often include a **seasonal MA term** $\Theta B^s$ ([ARIMA, SARIMA and the Airline Model](/06_5_arima_sarima)). For Nottingham temperature, $\nabla_{12}$ cut the variance from 73.2 to 11.8 and turned the lag-12 ACF from $0.88$ to $-0.63$.

**Seasonal and regular difference together.** Quarterly data $10, 14, 8, 12, 12, 16, 10, 14, 14, 18, 12, 16$ (a trend of 0.5 per quarter plus the pattern above):

- $\nabla_4 Y_t = 2, 2, 2, 2, 2, 2, 2, 2$: the seasonal pattern cancels, leaving the yearly rise $4 \times 0.5 = 2$.
- $\nabla\nabla_4 Y_t = 0, 0, \dots$: one more regular difference removes the constant.

Watch each quarter being compared with the same quarter a year earlier.

<<ANIM:seasonal_difference>>

:::try Quarterly data $Y_t = \mu + e_t$ (no seasonality, $\sigma^2 = 1$) is seasonally differenced anyway: $W_t = \nabla_4 Y_t$. Find $\gamma_0$, $\gamma_4$ and the ACF.
:::ans
**Step 1.** $W_t = e_t - e_{t-4}$; $\mu$ cancels.

**Step 2.** $\gamma_0 = 1 + 1 = 2$. At gap 4, $W_t$ and $W_{t+4} = e_{t+4} - e_t$ share $e_t$ with coefficients $1$ and $-1$: $\gamma_4 = -1$. Every other gap shares nothing.

**Step 3.** $\rho_4 = \frac{-1}{2} = -0.5$, and $\rho_k = 0$ otherwise: a lone negative spike at the seasonal lag.
:::
:::

## The Problem Sheet Question: Additive vs Multiplicative Seasonality

> (Problem Sheet Q3) Monthly $X_t$ with $S_t = S_{t-12}$ and stationary deviations $\varepsilon_t$. (a) $X_t = a + bt + S_t + \varepsilon_t$: show $\nabla_{12}X_t$ is stationary. (b) $X_t = (a + bt)S_t + \varepsilon_t$: does $\nabla_{12}$ give stationarity? If not, which differencing operator does?

**(a)** Subtract last year's value:

:::formula seas-diff-add | Seasonal difference: trend plus additive season
$$\nabla_{12}X_t = [a + bt + S_t + \varepsilon_t] - [a + b(t-12) + S_{t-12} + \varepsilon_{t-12}] = 12b + \varepsilon_t - \varepsilon_{t-12}.$$

*Derive it:* subtract the value 12 months back: $S_t = S_{t-12}$ cancels and the trend leaves $12b$.
:::

$a$ cancels, $bt - b(t-12) = 12b$, and $S_t - S_{t-12} = 0$. The mean is the constant $12b$, and $\varepsilon_t - \varepsilon_{t-12}$ is a fixed combination of a stationary series, so its covariances depend only on the gap. **Stationary.**

**(b)** Use $S_{t-12} = S_t$:

:::try Quarterly $X_t = 10 + 2t + S_t + \varepsilon_t$ with $S_t = S_{t-4}$. Find $\nabla_4 X_t$ and its mean.
:::ans
**Step 1. Subtract the value 4 quarters back:** $\nabla_4X_t = [10 + 2t + S_t + \varepsilon_t] - [10 + 2(t-4) + S_{t-4} + \varepsilon_{t-4}]$.

**Step 2. Cancel:** $10$ goes, $2t - 2(t-4) = 8$, and $S_t - S_{t-4} = 0$.

**Answer:** $\nabla_4X_t = 8 + \varepsilon_t - \varepsilon_{t-4}$, mean $8 = 4 \times 2$ (period times slope). Stationary.
:::
:::

:::formula seas-diff-mult | Seasonal difference: multiplicative season
$$\nabla_{12}X_t = (a + bt)S_t - (a + b(t-12))S_t + \varepsilon_t - \varepsilon_{t-12} = 12b\,S_t + \varepsilon_t - \varepsilon_{t-12}.$$

*Derive it:* the same subtraction, but the season multiplies the trend, so $12b\,S_t$ is left. A second seasonal difference removes it.
:::

The mean is $12b\,S_t$, which **still changes with the month**. Not stationary: the trend has gone, but the seasonal pattern is left, scaled by $12b$. Apply $\nabla_{12}$ once more:

$$\nabla_{12}^2 X_t = 12b(S_t - S_{t-12}) + \varepsilon_t - 2\varepsilon_{t-12} + \varepsilon_{t-24} = \varepsilon_t - 2\varepsilon_{t-12} + \varepsilon_{t-24}.$$

Stationary. So the operator $\nabla_{12}^2 = (1 - B^{12})^2$ works. In practice you would rather take logs (if $\varepsilon$ is also multiplicative), which turns the model additive, and then a single $\nabla_{12}$ works.

**The general rule.** $\nabla_d$ leaves $S_t$ alone and differences its coefficient, so each $\nabla_d$ lowers the degree of every polynomial by one. For (degree $m$ trend) + (degree $k$ polynomial)$\cdot S_t$ you need $r = \max(m, k+1)$ seasonal differences: $k$ to make the coefficient constant, and one more to remove $cS_t$. Above, $m = 1$, $k = 1$, so $r = 2$. Midsem 2026 Q4 had $t^3 + (1 + t + t^2)S_t$, so $r = 3$; see [Midsem 2026 Q4, solved](/p6_predicted_endterm).

:::try Quarterly $X_t = (10 + 2t)S_t + \varepsilon_t$ with seasonal factors $S = 1.2, 0.8, 1.1, 0.9$ repeating. Find the mean of $\nabla_4X_t$ in quarter 1 and in quarter 2. Stationary?
:::ans
**Step 1.** $\nabla_4X_t = (10 + 2t)S_t - (10 + 2(t-4))S_t + \varepsilon_t - \varepsilon_{t-4} = 8S_t + \varepsilon_t - \varepsilon_{t-4}$.

**Step 2. Means:** quarter 1: $8 \times 1.2 = 9.6$; quarter 2: $8 \times 0.8 = 6.4$.

**Step 3.** The mean depends on the quarter, so it is **not stationary**. One more $\nabla_4$ gives $8(S_t - S_{t-4}) = 0$, leaving $\varepsilon_t - 2\varepsilon_{t-4} + \varepsilon_{t-8}$: stationary.
:::
:::

:::key
- Seasonal = fixed calendar period; cyclical = varying period, usually longer than a year.
- AR(2) with $\phi_1^2 + 4\phi_2 < 0$ has a damped-wave ACF with $\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}$, $P = 2\pi/\omega$, damping $\sqrt{-\phi_2}$ per step.
- Additive indices sum to 0; multiplicative average 1; growing swings mean multiplicative, so take logs.
- $\nabla_s = 1 - B^s$ makes deterministic, stationary-evolving and seasonal-random-walk seasonality all stationary.
- On deterministic seasonality it leaves $e_t - e_{t-s}$ with $\rho_s = -\frac12$: the reason for a seasonal MA term.
- Problem Sheet Q3: additive needs $\nabla_{12}$; multiplicative with trend needs $\nabla_{12}^2$ (or logs).
:::

:::mistakes
- Calling a business cycle "seasonal" because it repeats. No fixed period means cyclical.
- Using $\cos\omega = \phi_1/(2\sqrt{\phi_2})$ with $\phi_2 < 0$ under the root. It is $\sqrt{-\phi_2}$.
- Giving $\omega$ in degrees and then dividing $2\pi$ by it. Keep $\omega$ in radians.
- In Problem Sheet Q3(b), concluding "stationary" because the trend cancelled. Check the mean: $12bS_t$ still depends on the month.
- Writing $\nabla^{12}$ for the seasonal difference. It is $\nabla_{12}$.
:::

:::exam
- "Distinguish seasonal and cyclical variation" (table above).
- "Find the pseudo-period of $Y_t = 0.6Y_{t-1} - 0.5Y_{t-2} + e_t$" (slide practice; Q1 below), or derive $\cos\omega = \phi_1/(2\sqrt{-\phi_2})$.
- "Show that a seasonal difference removes all three types of seasonality."
- "Why is a seasonal difference safe but wasteful for deterministic seasonality?": it leaves a non-invertible seasonal MA with $\rho_s = -0.5$ and throws away $s$ observations; seasonal means/dummies would be more efficient.
- Midsem Problem Sheet Q3 (above), exactly as set.
:::

:::def
**Seasonality** is regular periodic variation with a fixed, calendar-related period $s$ (less than a year); **cyclical variation** is up-and-down movement with no fixed period, usually longer than a year. An AR(2) with $\phi_1^2 + 4\phi_2 < 0$ has ACF $\rho_k = A r^k\cos(\omega k + c)$ with $r = \sqrt{-\phi_2}$, $\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}$, and pseudo-period $P = 2\pi/\omega$. The **seasonal difference** is $\nabla_s Y_t = (1-B^s)Y_t = Y_t - Y_{t-s}$.
:::

## Quick Check

:::q Q1 · (Slide practice) Find the pseudo-period of $Y_t = 0.6Y_{t-1} - 0.5Y_{t-2} + e_t$.
:::ans
**Step 1. Complex roots?** $\phi_1^2 + 4\phi_2 = 0.36 + 4(-0.5) = 0.36 - 2 = -1.64 < 0$: yes, so the model is cyclical.

**Step 2. $\cos\omega$:** $\sqrt{-\phi_2} = \sqrt{0.5} = 0.707$, so
$$\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}} = \frac{0.6}{2 \times 0.707} = \frac{0.6}{1.414} = 0.424.$$

**Step 3. $\omega$** (radians): $\omega = \cos^{-1}(0.424) = 1.133$.

**Step 4. Period:** $P = \dfrac{2\pi}{\omega} = \dfrac{6.283}{1.133} = 5.55$.

**Step 5. Damping:** $r = \sqrt{0.5} = 0.71$ per step.

**Answer:** $\boxed{P \approx 5.55 \text{ time units}}$, with the wave shrinking by 0.71 per step.
:::
:::

:::q Q2 · For deterministic quarterly seasonality with white-noise errors, what does the ACF of $\nabla_4 Y_t$ look like?
:::ans
**Step 1. Difference.** With $Y_t = S_t + e_t$ and $S_t = S_{t-4}$: $\nabla_4Y_t = (S_t - S_{t-4}) + e_t - e_{t-4} = e_t - e_{t-4}$ (plus a constant if there is a trend).

**Step 2. Shock list:** weight 1 on $e_t$ and $-1$ on $e_{t-4}$. So $\gamma_0 = \sigma^2(1 + 1) = 2\sigma^2$.

**Step 3. Shared shocks.** $W_t$ and $W_{t+4}$ share $e_t$ (weights 1 and $-1$): $\gamma_4 = -\sigma^2$. At any other gap there is no shared shock: $\gamma_k = 0$.

**Step 4.** $\rho_4 = -\sigma^2/2\sigma^2 = -\frac12$.

**Answer:** a **single negative spike of $-0.5$ at lag 4**, zero elsewhere.
:::
:::

:::q Q3 · Hourly electricity demand has ACF spikes at lags 24, 48, 72. What is $s$, and what other period might appear?
:::ans
**Step 1. Read the spikes.** Spikes at 24, 48, 72 are multiples of 24, so the pattern repeats every 24 observations.

**Step 2. Interpret.** The data are hourly, so 24 observations is one day: a daily pattern, $s = 24$.

**Step 3. Other calendar cycles.** Demand also differs between weekdays and weekends: a weekly pattern of $7 \times 24 = 168$ hours.

**Answer:** $\boxed{s = 24}$; a weekly period of **168** may also appear as a spike at lag 168.
:::
:::
