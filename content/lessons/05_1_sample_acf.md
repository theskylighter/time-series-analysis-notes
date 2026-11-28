**The sample autocorrelation $r_k$ measures how much the series, shifted by $k$ steps, still moves with itself: multiply deviations from the mean that are $k$ apart, add them up, and divide by the total sum of squares. Plotted against $k$ with bands at $\pm 1.96/\sqrt n$, it becomes the correlogram, the main picture for spotting trends, seasonality, and which ARMA model to try.** For pure noise about 95% of the bars fall inside the bands, so a lone bar outside is not, by itself, evidence of anything.

## The Problem: From Theory to Data

So far every ACF in this course was **theoretical**: you knew the model ($\theta = 0.5$, $\phi = 0.7$, ...) and derived $\rho_k$. In real life you have the opposite situation: a column of numbers and no model. You need to:

- **estimate** $\rho_k$ from the data,
- decide whether an estimated value like $0.3$ is real or just noise,
- and decide whether a whole series is "random" at all.

Midsem Problem Sheet Q1 and Q2 are exactly these tasks: compute $r_1$ from 16 numbers, and judge whether 400 "random" numbers really are random.

## The Idea: Does the Series Move With a Shifted Copy of Itself?

Write the series once, then write it again shifted by $k$ places. Pair each value with the one $k$ steps later. If high values tend to be followed by high values (and low by low), the pairs agree and $r_k$ is positive. If highs are followed by lows, $r_k$ is negative. If there is no pattern, $r_k$ is near zero.

It is the ordinary correlation coefficient you know from statistics, applied to a series and its own shifted copy, with two small twists explained below.

:::analogy
Checking whether a cricketer's form carries over. List his scores match by match. Pair each score with his next match's score. If big scores tend to follow big scores, his form carries over ($r_1 > 0$). Pair each score with the score three matches later to see if form lasts that long ($r_3$). The correlogram is that whole list of "does it carry over $k$ matches later?" answers.
:::

## How It Works: The Formula

Given $y_1, \dots, y_n$ with mean $\bar y$:

:::formula sample-acf | Sample ACF
$$r_k = \frac{\sum_{t=1}^{n-k}(y_t - \bar y)(y_{t+k} - \bar y)}{\sum_{t=1}^{n}(y_t - \bar y)^2}$$

*Derive it:* the sample version of $\gamma_k/\gamma_0$: products of deviations $k$ apart, divided by the sum of squared deviations.
:::

The two twists compared with an ordinary correlation:

1. **One mean for everything.** Both $y_t$ and $y_{t+k}$ use the overall mean $\bar y$, because the series is assumed stationary (one mean, one variance).
2. **Different number of terms.** The numerator has only $n - k$ products (the last $k$ values have no partner); the denominator has all $n$ squares. Equivalently, $c_k = \frac1n\sum_{t=1}^{n-k}(\dots)$ is the sample autocovariance with divisor $n$ (not $n - k$), and $r_k = c_k/c_0$.

The divisor-$n$ convention looks odd but is deliberate: it keeps the estimated autocovariance matrix positive definite and makes $r_k$ shrink a little towards 0 at large lags, where few pairs exist. Do not "correct" it to $n - 1$ or $n - k$.

### Discover it: the slides' 10-point example

$y = 5, 7, 6, 9, 8, 10, 12, 9, 11, 13$, so $\bar y = 9$ and the deviations are

$$d = -4,\ -2,\ -3,\ 0,\ -1,\ 1,\ 3,\ 0,\ 2,\ 4.$$

**Denominator:** $\sum d_t^2 = 16 + 4 + 9 + 0 + 1 + 1 + 9 + 0 + 4 + 16 = 60$.

**Lag 1** (9 products): $(-4)(-2) + (-2)(-3) + (-3)(0) + (0)(-1) + (-1)(1) + (1)(3) + (3)(0) + (0)(2) + (2)(4)$

$$= 8 + 6 + 0 + 0 - 1 + 3 + 0 + 0 + 8 = 24, \qquad r_1 = \frac{24}{60} = 0.40.$$

**Lag 2** (8 products): $12 + 0 + 3 + 0 - 3 + 0 + 6 + 0 = 18$, so $r_2 = 0.30$.

**Lag 3** (7 products): $0 + 2 - 3 + 0 + 0 + 2 + 12 = 13$, so $r_3 = 0.217$. **Lag 4:** $r_4 = -5/60 = -0.083$.

A tidy layout for exams: write the deviations in one row, the deviations shifted by $k$ underneath, multiply column by column, add.

### Properties to quote

- $r_0 = 1$ and $|r_k| \le 1$ (same for $\rho_k$).
- Symmetry: $\rho_k = \rho_{-k}$, so only $k \ge 0$ is plotted.
- Non-uniqueness: different processes can share the same ACF (the MA(1) with $\theta = 0.5$ and $\theta = 2$; see [MA processes](/04_1_ma_processes)). The ACF is a summary, not a complete description, unless the process is Gaussian.

## Is It Significant? The ±1.96/√n Band

If the series is really white noise, then for large $n$ each $r_k$ is approximately normal with mean 0 and variance $1/n$. So about 95% of the $r_k$ should fall within

:::formula acf-band | Significance band for the sample ACF
$$\pm\frac{1.96}{\sqrt n}.$$

*Derive it:* for white noise each $r_k$ is roughly $N(0, 1/n)$, so a 95% band is $\pm 1.96$ standard errors.
:::

| $n$ | 10 | 16 | 100 | 200 | 400 |
|---|---|---|---|---|---|
| band | ±0.620 | ±0.490 | ±0.196 | ±0.139 | ±0.098 |

For the 10-point example the band is $\pm 0.62$, so **none** of $0.40, 0.30, 0.217, -0.083$ is significant. Even though the series visibly drifts upward, ten points are too few to prove it from the ACF.

**Multiple testing.** The band is a 5% test **per lag**. Look at 20 lags of pure noise and you expect $20 \times 0.05 = 1$ bar outside by chance; the probability that at least one pokes out is $1 - 0.95^{20} = 0.64$. So a single spike at a random lag (say lag 7 of 10) is usually nothing. Judge patterns, not single bars.

## Testing All Lags at Once: Box–Pierce and Ljung–Box

Instead of eyeballing each bar, combine them into one statistic. If each $\sqrt n\, r_k$ is roughly standard normal and they are roughly independent, the sum of their squares is chi-squared:

:::formula box-pierce | Box–Pierce statistic
$$Q_{BP} = n\sum_{k=1}^{h} r_k^2 \;\sim\; \chi^2_h \quad\text{(Box–Pierce)}.$$

*Derive it:* each $\sqrt n\,r_k$ is roughly an independent $N(0, 1)$, so the sum of $h$ squares is $\chi^2_h$.
:::

Ljung and Box improved the small-sample approximation by weighting each lag:

:::formula ljung-box | Ljung–Box statistic
$$Q_{LB} = n(n+2)\sum_{k=1}^{h}\frac{r_k^2}{n-k} \;\sim\; \chi^2_h.$$

*Derive it:* Box–Pierce with each $r_k^2$ scaled by its exact small-sample variance $\frac{n-k}{n(n+2)}$.
:::

$H_0$: the series is white noise (no autocorrelation up to lag $h$). Reject if $Q$ exceeds the upper 5% point of $\chi^2_h$. Since $\frac{n+2}{n-k} > 1$, always $Q_{LB} > Q_{BP}$.

- **Raw data:** degrees of freedom $= h$.
- **Residuals of a fitted ARMA($p, q$):** degrees of freedom $= h - p - q$, because fitting uses up $p + q$ of them. This is the diagnostic check in [Diagnostic Checking](/07_3_diagnostics).

:::note Slide typos (corrected)
The diagnostics slides write the Ljung–Box factor as $n^2$; it is $n(n+2)$. They also state the Ljung–Box rejection rule with $Q_{BP}$ in place of $Q_{LB}$, and quote the Box–Pierce degrees of freedom loosely. The correct versions are the ones above: $n(n+2)$, reject when $Q_{LB}$ is too large, df $= h$ (raw data) or $h - p - q$ (residuals).
:::

**5% critical values** you will need: $\chi^2_1 = 3.84$, $\chi^2_2 = 5.99$, $\chi^2_3 = 7.81$, $\chi^2_4 = 9.49$, $\chi^2_5 = 11.07$, $\chi^2_{10} = 18.31$.

### Worked: midsem Q2 (400 "random" numbers)

$r_1, \dots, r_{10} = 0.02, 0.05, -0.09, 0.08, -0.02, 0.00, 0.12, 0.06, 0.02, -0.08$, $n = 400$.

1. **Bands:** $\pm 1.96/\sqrt{400} = \pm 0.098$. Only $r_7 = 0.12$ is outside. With 10 lags you expect $0.5$ false alarms, so one is unremarkable, and lag 7 has no special meaning.
2. **Joint test:** $\sum r_k^2 = 0.0426$, so $Q_{BP} = 400 \times 0.0426 = 17.04$ and $Q_{LB} = 17.39$. Both are below $\chi^2_{10,\,0.05} = 18.31$ (p-values about 0.07).
3. **Conclusion:** no significant evidence of non-randomness at 5%, though it is borderline; worth a second look with more data.

## Reading a Correlogram

| What you see | What it suggests |
|---|---|
| all bars inside the band | white noise; nothing to model |
| very slow, almost linear decay from near 1 | trend or unit root (non-stationary); difference first |
| geometric decay | AR-type persistence (AR(1): $\rho_k = \phi^k$) |
| sign flips every lag | negative $\phi$, or a zig-zag series |
| sharp cut-off after lag $q$ | MA($q$) |
| damped wave | AR(2) with complex roots, a cycle |
| spikes at $s, 2s, 3s$ | seasonality of period $s$ |

The ACF alone can't separate AR orders; that is the job of the [PACF](/05_2_pacf_identification).

Five of these shapes, drawn on the same scale:

<<SVG:acf_shapes>>

## The Proof Is What You Just Did

There is no long derivation here, but "compute $r_k$ and test it" questions are marked on method. Write:

1. $\bar y$ and the deviations $d_t$.
2. $\sum d_t^2$ (all $n$ terms).
3. $\sum d_td_{t+k}$ ($n - k$ terms), then $r_k$.
4. The band $\pm 1.96/\sqrt n$ and a comparison, or $Q$ with its degrees of freedom and critical value.
5. A one-line conclusion in words.

:::key
- $r_k = \frac{\sum_{t=1}^{n-k}(y_t - \bar y)(y_{t+k} - \bar y)}{\sum_{t=1}^n(y_t - \bar y)^2}$: $n - k$ terms on top, $n$ below, one overall mean.
- White noise: $r_k \approx N(0, 1/n)$; 95% band $\pm 1.96/\sqrt n$; about 1 in 20 bars outside by chance.
- Box–Pierce $Q = n\sum r_k^2$; Ljung–Box $Q = n(n+2)\sum\frac{r_k^2}{n-k}$; both $\chi^2_h$ for raw data, $\chi^2_{h-p-q}$ for ARMA residuals.
- Correlogram shapes: slow decay (trend), cut-off (MA), damped wave (cycle), spikes at $s$ (season).
:::

:::mistakes
- Dividing the numerator by $n - k$ and the denominator by $n$ (or using $n - 1$). Use the same divisor $n$ for both, which cancels.
- Using separate means for $y_t$ and $y_{t+k}$. One overall mean.
- Declaring "non-random" because one bar out of 10 or 20 crosses the band.
- Writing the Ljung–Box factor as $n^2$ (a slide typo). It is $n(n+2)$.
- Using $h$ degrees of freedom for residuals of a fitted model. Subtract $p + q$.
:::

:::exam
- "Compute $r_1$ (and $r_2$) for the following observations" (midsem Q1; slides: $y = 4, 6, 5, 8, 7, 9$).
- "Is there evidence of non-randomness?" given a list of $r_k$ (midsem Q2): band, then Box–Pierce or Ljung–Box.
- "What is a correlogram? How is it used?" Short answer with the reading table.
- "State the null hypothesis of the Ljung–Box test. Why is df $= h - p - q$?"
:::

:::def
The **sample autocorrelation at lag $k$** is $r_k = c_k/c_0$ with $c_k = \frac1n\sum_{t=1}^{n-k}(y_t - \bar y)(y_{t+k} - \bar y)$. The **correlogram** is the plot of $r_k$ against $k$; for white noise, $r_k$ is approximately $N(0, 1/n)$, so values outside $\pm 1.96/\sqrt n$ are significant at about 5%. The **Box–Pierce** statistic $n\sum_{k=1}^h r_k^2$ and the **Ljung–Box** statistic $n(n+2)\sum_{k=1}^h\frac{r_k^2}{n-k}$ test jointly that the first $h$ autocorrelations are zero, using $\chi^2_h$ (or $\chi^2_{h-p-q}$ for ARMA residuals).
:::

## Quick Check

:::q Q1 · Midsem Q1. For 1.6, 0.8, 1.2, 0.5, 0.9, 1.1, 1.1, 0.6, 1.5, 0.8, 0.9, 1.2, 0.5, 1.3, 0.8, 1.2, guess the sign of $r_1$ from the data, then compute it.
:::ans
The values zig-zag (high, low, high, low...), so a high value tends to be followed by a low one: expect **negative** $r_1$, and the scatter of $(x_t, x_{t+1})$ slopes downward. $\bar x = 1.0$; $\sum(x_t - \bar x)^2 = 1.64$; the 15 lag-1 products sum to $-0.90$. So $r_1 = -0.90/1.64 = -0.549$. The band for $n = 16$ is $\pm 0.49$, so it is significant.
:::
:::

:::q Q2 · Slide exercise. For $y = 4, 6, 5, 8, 7, 9$, compute $r_1$ and $r_2$.
:::ans
$\bar y = 6.5$, deviations $-2.5, -0.5, -1.5, 1.5, 0.5, 2.5$, $\sum d^2 = 17.5$. Lag 1: $\sum d_td_{t+1} = 1.75$, $r_1 = 0.10$. Lag 2: $\sum d_td_{t+2} = 6.0$, $r_2 = 0.343$. (The series alternates up-down while rising, so the lag-2 link is stronger than lag 1.)
:::
:::

:::q Q3 · The perfectly straight series 2, 4, 6, 8, 10 has $r_1 = 0.4$, not 1. Why?
:::ans
Deviations $-4, -2, 0, 2, 4$: $\sum d^2 = 40$, lag-1 products $8 + 0 + 0 + 8 = 16$, so $r_1 = 0.4$. The numerator has only $n - 1 = 4$ products while the denominator has all 5 squares, and the extreme value at each end loses its partner. With $n$ this small the divisor-$n$ convention pulls $r_k$ well below 1. For a long trending series $r_1$ gets close to 1 and the ACF decays very slowly, which is the real fingerprint of a trend.
:::
:::
