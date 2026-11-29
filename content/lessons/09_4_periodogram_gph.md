**The periodogram splits a series' total variation into pieces, one per frequency, by measuring how well the data match a wave of each frequency. Long memory shows up as a spike at frequency zero shaped like $\lambda^{-2d}$, so on a log–log plot the lowest frequencies fall on a straight line of slope $-2d$. Regressing on them is the GPH estimator of $d$.** This lesson builds the periodogram from four data points, proves the key identity, and runs GPH.

*You need:* [9.2 ARFIMA](/09_2_arfima), [6.4 Cycles](/06_4_cycles_seasonality) and the idea that a wave of frequency $f$ completes $f$ cycles per time step (period $1/f$).

## The Problem: Is There a Rhythm in Here?

You have monthly data and suspect a cycle, but the ACF is messy. Questions the time-domain tools answer badly:

- Which cycle lengths are present, and how strong is each one?
- Is the "60-month cycle" a colleague claims really the dominant one?
- For long memory: [R/S](/09_3_hurst) is biased and the [moment estimator](/09_2_arfima) uses only $\hat\rho_1$. Is there a cleaner way to estimate $d$?

The **frequency domain** answers all three by asking a different question: instead of "how is today related to yesterday?", ask "how much of the variation comes from slow waves, and how much from fast ones?"

## The Idea: Match the Data Against Waves

A **frequency** $f$ is the number of cycles per time step; its period is $1/f$ steps. $f = 1/12$ on monthly data is a yearly cycle; $f = 1/2$ is the fastest possible, up–down–up–down.

For each frequency, line the data up against a cosine wave and a sine wave of that frequency, multiply point by point and add. If the data rise and fall in step with the wave, the products are mostly positive and the sum is large. If the data ignore that rhythm, the products cancel and the sum is near 0. You need both cosine and sine so that a cycle whose peaks are shifted (a different **phase**) is still caught.

:::formula periodogram | Periodogram
$$I(f) = \frac{1}{T}\left[\left(\sum_t y_t\cos 2\pi ft\right)^2 + \left(\sum_t y_t\sin 2\pi ft\right)^2\right]$$

*Derive it:* how strongly the data match a cosine and a sine of frequency $f$; squaring and adding combines the two.
:::

This is the **periodogram**. A big $I(f)$ means a strong cycle of period $1/f$.

:::analogy
A music equaliser display. The song is one wiggly sound wave, but the display shows a bar for each frequency band: how much bass, how much mid-range, how much treble. The periodogram is that display for a time series. Long memory is a series with a huge bass bar: slow, drawn-out swings dominate.
:::

:::try $y = 1, -1, 1, -1$ ($T = 4$). Compute $I(0.5)$ and $I(0.25)$. Where is the cycle?
:::ans
**Step 1. $f = 0.5$:** $\cos(\pi t) = -1, 1, -1, 1$ for $t = 1, \dots, 4$, so $\sum y_t\cos = -1 - 1 - 1 - 1 = -4$; $\sin(\pi t) = 0$. $I(0.5) = \frac{16}{4} = 4$.

**Step 2. $f = 0.25$:** $\cos(\pi t/2) = 0, -1, 0, 1$ gives $\sum y_t\cos = 0 + 1 + 0 - 1 = 0$; $\sin(\pi t/2) = 1, 0, -1, 0$ gives $1 + 0 - 1 + 0 = 0$. $I(0.25) = 0$.

**Step 3.** All the power is at $f = 0.5$: a cycle of period $1/0.5 = 2$, exactly the up–down pattern.
:::
:::

### The same thing with a complex exponential

The slides write the periodogram in a more compact way:

$$I(f) = \frac1T\left|\sum_{t=0}^{T-1}y_te^{-i2\pi ft}\right|^2$$

Two facts make this exactly the cos-and-sin formula above. You don't need more complex analysis than this.

- **Euler's formula:** $e^{-i\theta} = \cos\theta - i\sin\theta$. It is just a cosine and a sine carried together in one number, with $i = \sqrt{-1}$ keeping them apart. As $\theta$ grows, $e^{-i\theta}$ walks round a circle of radius 1.
- **Modulus:** for a complex number $a + ib$, $|a + ib|^2 = a^2 + b^2$.

So $\sum y_te^{-i2\pi ft} = \sum y_t\cos(2\pi ft) - i\sum y_t\sin(2\pi ft)$, and its squared modulus is (cos-match)² + (sin-match)².

The periodogram is computed at the **Fourier frequencies** $f_j = j/T$, $j = 1, \dots, T-1$, or in angular units $\lambda_j = 2\pi f_j$.

## Discover It with Four Numbers

Mean-zero data $y_0, \dots, y_3 = 2, -1, 0, -1$, so $T = 4$ and the Fourier frequencies are $\frac14, \frac12, \frac34$.

**$f = \frac12$ (period 2).** The wave $e^{-i\pi t}$ for $t = 0, 1, 2, 3$ is $1, -1, 1, -1$: pure up–down.

$$\sum y_te^{-i\pi t} = 2(1) + (-1)(-1) + 0(1) + (-1)(-1) = 2 + 1 + 0 + 1 = 4, \qquad I = \frac{4^2}{4} = 4$$

**$f = \frac14$ (period 4).** The wave $e^{-i\pi t/2}$ is $1, -i, -1, i$ (cos part $1, 0, -1, 0$; sin part $0, 1, 0, -1$).

$$\sum y_te^{-i\pi t/2} = 2(1) + (-1)(-i) + 0(-1) + (-1)(i) = 2 + i - i = 2, \qquad I = \frac{2^2}{4} = 1$$

**$f = \frac34$.** For real data $I(1 - f) = I(f)$, because the wave at $1 - f$ is the mirror image (complex conjugate) of the wave at $f$. So $I = 1$.

**Parseval check.** $I(\tfrac14) + I(\tfrac12) + I(\tfrac34) = 1 + 4 + 1 = 6$, and $\sum y_t^2 = 4 + 1 + 0 + 1 = 6$. They match.

This is **Parseval's theorem**: for mean-zero data, the periodogram values at the Fourier frequencies add up to the total sum of squares. The periodogram is a decomposition of the total variation by frequency. Here $\frac46 = 67\%$ of the variation is at period 2: the data mostly alternate up and down, which you can see in $2, -1, 0, -1$.

The same calculation in pictures:

<<SVG:periodogram_four_points>>

Reading real periodograms:

- Monthly data with a spike at $f = \frac1{12}$: annual seasonality. Extra spikes at $\frac{2}{12}, \frac{3}{12}$ (harmonics) mean the seasonal shape isn't a pure sine wave.
- A long-memory series puts most of its mass near $f = 0$.

## Long Memory in the Spectrum

The periodogram estimates the **spectral density** $f(\lambda)$, the theoretical "variance per frequency". For ARFIMA, $\phi(B)(1-B)^dy_t = \theta(B)e_t$, the slides give

$$f(\lambda) = \frac{\sigma_e^2}{2\pi}\,\big|1 - e^{-i\lambda}\big|^{-2d}\,\frac{|\theta(e^{-i\lambda})|^2}{|\phi(e^{-i\lambda})|^2}$$

You just substitute $B = e^{-i\lambda}$ into each polynomial and take squared moduli. The fractional-difference factor is the part that matters near zero.

**Mini-proof: $|1 - e^{-i\lambda}|^2 = 4\sin^2(\lambda/2)$.**

1. Euler: $1 - e^{-i\lambda} = (1 - \cos\lambda) + i\sin\lambda$.
2. Modulus squared: $(1 - \cos\lambda)^2 + \sin^2\lambda = 1 - 2\cos\lambda + \cos^2\lambda + \sin^2\lambda = 2 - 2\cos\lambda$, using $\cos^2 + \sin^2 = 1$.
3. Half-angle identity $1 - \cos\lambda = 2\sin^2(\lambda/2)$: so $2 - 2\cos\lambda = 4\sin^2(\lambda/2)$.

Hence $|1 - e^{-i\lambda}| = 2\sin(\lambda/2)$ for $0 < \lambda \le \pi$.

**Near zero.** For small angles $\sin x \approx x$, so $2\sin(\lambda/2) \approx \lambda$ (at $\lambda = 0.1$: $0.09996$). The ARMA part is a smooth, finite, nonzero number near $\lambda = 0$; call everything that isn't the $\lambda$ power $c$. Then

$$f(\lambda) \approx c\,\lambda^{-2d} \quad\text{as } \lambda \to 0$$

:::formula gph | GPH log-periodogram regression
$$\log f(\lambda) \approx \log c - 2d\log\lambda$$

*Derive it:* near frequency 0 the spectrum behaves like $c\lambda^{-2d}$. Take logs and regress $\log I(\lambda_k)$ on $\log\lambda_k$; the slope is $-2d$.
:::

A straight line in log–log coordinates with slope $-2d$.

- $d > 0$: the spectrum shoots to infinity at frequency 0 (a **pole**). Slow swings dominate: long memory.
- $d = 0$: finite at 0 (flat for white noise).
- $d < 0$: the spectrum goes to 0 at frequency 0: anti-persistence suppresses slow swings.

:::try A GPH regression of $\log I(\lambda_k)$ on $\log\lambda_k$ passes through $(-3, 1.8)$ and $(-1, 0.6)$. Estimate $d$ and $H$.
:::ans
**Step 1. Slope** $= \frac{0.6 - 1.8}{-1 - (-3)} = \frac{-1.2}{2} = -0.6$.

**Step 2.** Slope $= -2d$, so $\hat d = 0.3$.

**Step 3.** $H = 0.8$: long memory. The periodogram rises as $\lambda \to 0$, the pole at frequency zero.
:::
:::

## The GPH Estimator (Geweke and Porter-Hudak)

Replace the unknown $f(\lambda)$ by the periodogram and fit the line:

1. Compute the periodogram $I(\lambda_k)$ at the lowest $m$ Fourier frequencies $\lambda_k = \frac{2\pi k}{T}$, $k = 1, \dots, m$. A common choice is $m = \lfloor\sqrt T\rfloor$.
2. Regress $\log I(\lambda_k) = a + b\log\lambda_k + \varepsilon_k$ by least squares.
3. Since $b = -2d$: $\hat d = -\hat b/2$, with standard error approximately $\frac{\pi}{\sqrt{24m}}$.
4. Fractionally difference the series by $\hat d$, $\hat x_t = (1-B)^{\hat d}y_t$, and fit the AR and MA parts to $\hat x_t$ as usual.

**Worked.** $m = 36$ and $\hat b = -0.6$. Then $\hat d = 0.3$, $\hat H = \hat d + 0.5 = 0.8$, s.e. $= \frac{\pi}{\sqrt{864}} = 0.107$, and a 95% interval $0.3 \pm 1.96(0.107) = (0.09, 0.51)$. Zero is outside, so long memory is significant.

**The Nile** ($T = 663$, $m = \lfloor\sqrt{663}\rfloor = 25$): fitted line $\log I = 5.60 - 1.007\log\lambda$, so $\hat d = 0.503$, s.e. $= \frac{\pi}{\sqrt{600}} = 0.128$, 95% interval $(0.25, 0.75)$. $d = 0$ is firmly rejected.

### The bandwidth trade-off

Single periodogram values are very noisy: each is roughly $f(\lambda)\cdot\chi^2_2/2$, an exponential scatter around the truth that does **not** shrink as $T$ grows. (That is why the raw periodogram is asymptotically unbiased but not consistent.) So:

- **Small $m$**: few points, a very noisy slope. On the Nile, $m = 5$ gives $\hat b = -1.864$ and $\hat d = 0.93$, which is absurd.
- **Large $m$**: less variance, but frequencies far from 0 are where the AR/MA factor bends the line, which **biases** the slope (upward for a positive AR coefficient).

| $m$ | 5 | 15 | 25 | 40 | 80 | 160 |
|---|---|---|---|---|---|---|
| Nile $\hat d_{\text{GPH}}$ | 0.93 | 0.44 | 0.50 | 0.51 | 0.44 | 0.35 |
| s.e. $\pi/\sqrt{24m}$ | 0.287 | 0.166 | 0.128 | 0.101 | 0.072 | 0.051 |

Report the estimate over a range of $m$, typically $m$ between $T^{0.5}$ and $T^{0.65}$.

**GPH in one line:** semi-parametric (no need to choose $p$, $q$), simple (it's just OLS), robust; but bandwidth-sensitive, noisy (variance $\propto 1/m$), and it assumes stationarity.

### Other estimators of d

- **Maximum likelihood** (exact or approximate, R's `fracdiff`): efficient, but needs the correct $p$ and $q$.
- **Moments / Yule–Walker:** $\hat d = \hat\rho_1/(1 + \hat\rho_1)$ for ARFIMA(0, $d$, 0). Nile: $0.575/1.575 = 0.365$.
- **Whittle:** a likelihood built from the periodogram, minimising $\sum_j\left[\log f_\theta(\lambda_j) + \frac{I(\lambda_j)}{f_\theta(\lambda_j)}\right]$.
- **Local Whittle:** Whittle restricted to the lowest $m$ frequencies with $f(\lambda) \approx G\lambda^{-2d}$. Standard error $\approx \frac{1}{2\sqrt m}$: the most precise semi-parametric method. Nile: 0.41 (s.e. 0.06).

On the Nile all methods agree on clear long memory, $d \approx 0.35$–$0.5$. On DAX returns $d \approx 0$; on $|r_t|$, $d \approx 0.3$.

:::key
- Periodogram $I(f) = \frac1T\left|\sum y_te^{-i2\pi ft}\right|^2$ = (cos-match² + sin-match²)/$T$: variation at frequency $f$.
- $e^{-i\theta} = \cos\theta - i\sin\theta$ and $|a+ib|^2 = a^2 + b^2$ are all the complex numbers you need.
- Parseval: $\sum_j I(f_j) = \sum y_t^2$ for mean-zero data. Peak at $f$ means a cycle of period $1/f$.
- $|1 - e^{-i\lambda}|^2 = 2 - 2\cos\lambda = 4\sin^2(\lambda/2)$, so ARFIMA has $f(\lambda) \approx c\lambda^{-2d}$ near 0.
- GPH: regress $\log I(\lambda_k)$ on $\log\lambda_k$ for $k \le m$; $\hat d = -\hat b/2$; s.e. $\approx \pi/\sqrt{24m}$.
- Small $m$: noisy; large $m$: biased by short-run dynamics. Local Whittle (s.e. $\frac{1}{2\sqrt m}$) is more precise.
:::

:::mistakes
- Reading a periodogram peak at frequency $f$ as "a cycle of length $f$". The period is $1/f$.
- Forgetting the $\frac1T$ or the square in $I(f)$.
- Taking $\hat d = \hat b/2$ (wrong sign) or $\hat d = -\hat b$ (forgetting the 2). The slope is $-2d$.
- Using all frequencies up to $\pi$ in GPH. The $\lambda^{-2d}$ law holds only near zero.
- Thinking a longer series makes each periodogram ordinate more accurate. It doesn't: smooth or regress across ordinates.
- The lecture defines the spectral density without the expectation $E$; the corrected slide puts the $E$ inside the limit.
:::

:::exam
- "What is a periodogram? Where is it used? A series is believed to have a cycle of length 60, but the periodogram peaks at frequency 0.04. What do you conclude?" (BIT Mesra 2025, Q5a).
- "How is the spectral density estimated from a discrete periodogram?" (BIT Mesra 2025, Q5b).
- "Compute the periodogram of a short series at the Fourier frequencies and verify Parseval."
- "Show that $|1 - e^{-i\lambda}| = 2\sin(\lambda/2)$ and hence that $\log f(\lambda) \approx \log c - 2d\log\lambda$ near zero."
- "Explain the GPH procedure; a regression with $m = 36$ gives $\hat b = -0.6$: find $\hat d$, $\hat H$, the s.e. and a 95% CI."
:::

:::def
The **periodogram** of $y_0, \dots, y_{T-1}$ is $I(f) = \frac1T\left|\sum_{t}y_te^{-i2\pi ft}\right|^2$, evaluated at the Fourier frequencies $f_j = j/T$; it estimates the spectral density, and its ordinates sum to $\sum y_t^2$ (Parseval). For ARFIMA, $f(\lambda) \approx c\lambda^{-2d}$ as $\lambda \to 0$. The **GPH estimator** regresses $\log I(\lambda_k)$ on $\log\lambda_k$ for the lowest $m$ frequencies $\lambda_k = 2\pi k/T$ and sets $\hat d = -\hat b/2$, with standard error approximately $\pi/\sqrt{24m}$.
:::

## Quick Check

:::q Q1 · BIT Mesra 2025. A series is believed to have a cycle of length 60, but its periodogram peaks at frequency 0.04. Conclusion?
:::ans
**Step 1. Frequency and period are reciprocals:** period $= 1/f$.

**Step 2. The observed peak:** $1/0.04 = 25$ time units.

**Step 3. Where a 60-period cycle would show:** $f = 1/60 = 0.0167$.

**Answer:** the dominant cycle has period **25**, not 60. A 60-period cycle, if it exists, is weaker than the 25-period one.
:::
:::

:::q Q2 · Compute the periodogram of $y = (1, -1, 1, -1)$ at $f = \frac14, \frac12, \frac34$ and verify Parseval.
:::ans
**Step 1. Formula:** $I(f) = \dfrac{1}{T}\Big|\sum_{t=0}^{T-1} y_t e^{-i2\pi f t}\Big|^2$ with $T = 4$.

**Step 2. $f = \frac12$:** the wave $e^{-i\pi t}$ for $t = 0, 1, 2, 3$ is $1, -1, 1, -1$. Multiply by $y$ term by term: $1, 1, 1, 1$; sum $4$. $I = 4^2/4 = 4$.

**Step 3. $f = \frac14$:** the wave $e^{-i\pi t/2}$ is $1, -i, -1, i$. Multiply by $y$: $1, i, -1, -i$; sum $0$. $I = 0$. By the mirror rule $I(1 - f) = I(f)$, $I(\frac34) = 0$ too.

**Step 4. Parseval:** $\sum y_t^2 = 1 + 1 + 1 + 1 = 4$, and the ordinates add to $0 + 4 + 0 = 4$. ✓

**Answer:** $\boxed{I(\tfrac14) = 0,\; I(\tfrac12) = 4,\; I(\tfrac34) = 0}$. All the variation is at period 2.
:::
:::

:::q Q3 · BIT Mesra 2025. How is the spectral density estimated from a discrete periodogram?
:::ans
**Step 1. The problem with the raw periodogram.** It is asymptotically unbiased but **not consistent**: each ordinate scatters like $f(\lambda)\chi^2_2/2$, however long the series.

**Step 2. The fix: smooth it.** Three standard ways:
- average neighbouring ordinates (a Daniell or moving-average kernel);
- taper the data and apply a lag window to the sample autocovariances (Bartlett, Parzen);
- split the series into segments and average their periodograms (Welch).

**Step 3. The trade-off.** Wider smoothing lowers variance but raises bias: the same bandwidth trade-off as in GPH.

**Answer:** estimate the spectral density by a **smoothed** periodogram, choosing the bandwidth to balance variance against bias.
:::
:::
