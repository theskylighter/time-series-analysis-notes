**If a model has captured all the structure in a series, what is left over (the residuals) should be white noise: uncorrelated, mean zero, constant variance, and ideally normal. Diagnostic checking tests each of these, and each failure points to a specific fix.** The workhorse is the Ljung–Box test; Jarque–Bera checks normality; Breusch–Pagan and White check the variance.

*You need:* [5.1 The Sample ACF](/05_1_sample_acf) (band, Box–Pierce, Ljung–Box) and [0.2 Variance](/00_2_variance) ($\text{Var}(X) = E(X^2) - [E(X)]^2$).

## The Problem: The Fit Looks Fine, but Is It?

You have identified an ARMA model ([Choosing p and q](/07_1_information_criteria)) and estimated it ([Estimation](/07_2_estimation)). The coefficients look sensible. Can you forecast with it?

- A model that **missed** some autocorrelation will produce forecasts that ignore predictable structure.
- A model whose errors are **not normal** will give prediction intervals of the wrong width, especially in the tails.
- A model whose error variance **changes over time** will give intervals that are too wide in calm periods and far too narrow in turbulent ones.

You can't see the true errors $e_t$, but you can see their estimates, the residuals $\hat e_t = Y_t - \hat Y_t$ (one-step prediction errors).

## The Idea: The Leftovers Should Be Boring

White noise is the most boring series there is: nothing in its past helps predict it ([White Noise](/03_4_future_news)). If the residuals still have **any** pattern, the model left that pattern unexplained.

:::analogy
Squeezing juice from an orange. If you have squeezed properly, the pulp left in the press is dry. If you can still squeeze juice out of the leftovers, you weren't done. Diagnostic checking is squeezing the residuals: any correlation, skew or changing spread you can still extract means the model missed something.
:::

| Assumption on $e_t$ | How to check | If it fails |
|---|---|---|
| Mean zero | residual plot, $t$-test of the mean | check differencing or the constant |
| Uncorrelated | residual ACF; Box–Pierce / Ljung–Box | add AR or MA terms |
| Normal | histogram, Q–Q plot, skewness/kurtosis, Jarque–Bera, Shapiro–Wilk | transform, handle outliers, robust intervals |
| Constant variance | ACF of $\hat e_t^2$; Breusch–Pagan; White | log transform, ARCH/GARCH, weighted LS |

## Check 1: Are the Residuals Uncorrelated?

**Look first.** Plot the residual ACF. Every bar should lie inside $\pm 1.96/\sqrt{n}$. One bar outside among 20 is expected by chance.

**Then test them all at once.** Looking at bars one by one at 5% each inflates false alarms, so combine the first $h$ lags into one statistic.

### Discover the Box–Pierce statistic

1. For white noise, each sample autocorrelation $\hat\rho_k$ is approximately $N(0, \frac{1}{n})$ ([Sample ACF](/05_1_sample_acf)).
2. So $\sqrt{n}\,\hat\rho_k \approx N(0,1)$, and its square $n\hat\rho_k^2 \approx \chi^2_1$.
3. Sample autocorrelations at different lags are approximately independent, and a sum of $h$ independent $\chi^2_1$ variables is $\chi^2_h$. Hence

$$Q_{BP} = n\sum_{k=1}^{h}\hat\rho_k^2 \approx \chi^2_h \quad \text{for raw white noise}.$$

4. **For residuals of a fitted ARMA($p,q$)** the degrees of freedom drop to $h - p - q$. Why? Estimating $p + q$ parameters forces the residuals to satisfy $p + q$ equations (least squares makes them as uncorrelated with the past as possible). That pushes some $\hat\rho_k$ closer to zero than pure chance would, so $Q$ is systematically smaller, and you subtract one degree of freedom per fitted parameter:

:::formula resid-df | Portmanteau test on residuals
$$Q_{BP} \sim \chi^2_{h-p-q}.$$

*Derive it:* fitting $p + q$ ARMA parameters uses up that many degrees of freedom.
:::

$H_0$: the residuals are uncorrelated (model adequate). **Reject** if $Q > \chi^2_{\alpha,\,h-p-q}$: the model has missed some correlation.

:::try An ARMA(1,1) is fitted and the Ljung–Box statistic on 10 residual autocorrelations is $Q = 14.2$. Is the model adequate at 5%? ($\chi^2_{0.05,8} = 15.51$)
:::ans
**Step 1. Degrees of freedom:** $h - p - q = 10 - 1 - 1 = 8$.

**Step 2. Compare:** $14.2 < 15.51$, so do **not** reject $H_0$.

**Step 3. Conclude:** the residuals look like white noise; the model has captured the correlation. (Using 10 df, critical value 18.31, would make the test too lenient.)
:::
:::

### Ljung–Box: the small-sample fix

The $\chi^2$ approximation is poor in short series: Box–Pierce comes out too small. Ljung and Box reweight each term:

$$Q_{LB} = n(n+2)\sum_{k=1}^{h}\frac{\hat\rho_k^2}{n-k}.$$

Compared with $Q_{BP}$, each term is multiplied by $\frac{n+2}{n-k} > 1$, so **$Q_{LB} > Q_{BP}$ always**. Same null, same $\chi^2_{h-p-q}$. In the slides' simulation (white noise, $n = 30$, $h = 10$, nominal 5%), Box–Pierce rejected only 2.2% of the time and Ljung–Box 7.3%: Ljung–Box is the standard choice. Pick $h$ around 10 (or $\ln n$), and always with $h > p + q$.

(Slide corrections: the Ljung–Box slide shows the factor as $n^2$; it is $n(n+2)$. The rejection rule there should use $Q_{LB}$, with $h - p - q$ degrees of freedom; the Box–Pierce slide's "df 2" is loose for the same reason.)

### Worked by hand

**Slide example.** AR(1) residuals, $n = 50$, $h = 5$: $\hat\rho_k = 0.20, -0.10, 0.15, 0.05, -0.12$.

- $\sum\hat\rho_k^2 = 0.04 + 0.01 + 0.0225 + 0.0025 + 0.0144 = 0.0894$.
- $Q_{BP} = 50(0.0894) = 4.47$.
- $Q_{LB} = 50(52)\left[\frac{0.04}{49} + \frac{0.01}{48} + \frac{0.0225}{47} + \frac{0.0025}{46} + \frac{0.0144}{45}\right]$. The five fractions are $0.000816 + 0.000208 + 0.000479 + 0.000054 + 0.000320 = 0.001877$, and $2600 \times 0.001877 = 4.88$.
- df $= 5 - 1 - 0 = 4$; $\chi^2_{0.05,4} = 9.49$. Both are below it: **do not reject**. The AR(1) is adequate.

**When it catches a missing term.** The slides fitted AR(1) to data from an AR(2) ($n = 200$): the residual ACF had bars outside the band at lags 1 and 2, and Ljung–Box ($h = 10$) gave 22.8, $p = 0.0066$. Fitting AR(2) gave 5.7, $p = 0.68$. The residual ACF told you **where** the missing structure was.

## Check 2: Are the Residuals Normal?

**Skewness and kurtosis.** With central moments $m_k = \frac1n\sum(x_i - \bar x)^k$:

$$\hat\beta_1 = \frac{m_3}{m_2^{3/2}} \ (\text{skewness, 0 for normal}), \qquad \hat\beta_2 = \frac{m_4}{m_2^2} \ (\text{kurtosis, 3 for normal}).$$

By hand for $x = -2, -1, -1, 0, 4$ (slides): the values add to 0, so $\bar x = 0$ and the deviations are the values themselves.

| $x$ | $-2$ | $-1$ | $-1$ | 0 | 4 | sum | $\div 5$ |
|---|---|---|---|---|---|---|---|
| $x^2$ | 4 | 1 | 1 | 0 | 16 | 22 | $m_2 = 4.4$ |
| $x^3$ | $-8$ | $-1$ | $-1$ | 0 | 64 | 54 | $m_3 = 10.8$ |
| $x^4$ | 16 | 1 | 1 | 0 | 256 | 274 | $m_4 = 54.8$ |

So $\hat\beta_1 = \dfrac{10.8}{4.4^{1.5}} = \dfrac{10.8}{9.23} = 1.17$ (right skew, caused by the 4) and $\hat\beta_2 = \dfrac{54.8}{4.4^2} = \dfrac{54.8}{19.36} = 2.83$.

**The Jarque–Bera test** combines both. Under normality, $\hat\beta_1$ is roughly $N(0, \frac6n)$ and $\hat\beta_2 - 3$ roughly $N(0, \frac{24}{n})$, independent. Squaring each standardised value and adding gives a $\chi^2_2$:

$$\frac{\hat\beta_1^2}{6/n} + \frac{(\hat\beta_2-3)^2}{24/n} = \frac{n}{6}\left[\hat\beta_1^2 + \frac{(\hat\beta_2-3)^2}{4}\right] = JB \sim \chi^2_2.$$

:::formula jarque-bera | Jarque–Bera statistic
$$JB = \frac{n}{6}\left[\hat\beta_1^2 + \frac{(\hat\beta_2-3)^2}{4}\right] \sim \chi^2_2$$

*Derive it:* under normality the skewness has variance $6/n$ and the kurtosis $24/n$; add the two squared z-scores to get $\chi^2_2$.
:::

Reject normality if $JB > 5.99$ (5%).

:::warn
The slide prints the factor as $\frac{n}{2}$. That is a typo (the corrected slide says so): the derivation above shows it must be $\frac{n}{6}$. With $\frac{n}{2}$ the statistic is three times too big and rejects truly normal data 12% to 37% of the time instead of 5%.
:::

Examples ($n = 100$): $\hat\beta_1 = 0.3$, $\hat\beta_2 = 3.8$ gives $JB = \frac{100}{6}(0.09 + 0.16) = 4.17 < 5.99$, do not reject (the wrong $\frac n2$ would give 12.5, a false rejection). $\hat\beta_1 = 0.5$, $\hat\beta_2 = 4.2$ gives $16.67(0.25 + 0.36) = 10.17$: reject.

**Q–Q plots.** Plot sorted residuals against normal quantiles; a straight line means normal. For $n = 5$ the plotting positions $(i - 0.5)/5 = 0.1, 0.3, 0.5, 0.7, 0.9$ give normal quantiles $-1.28, -0.52, 0, 0.52, 1.28$. Against the sorted data $-2, -1, -1, 0, 4$, the last point jumps far above the line: a long right tail.

| Shape of the Q–Q plot | Meaning |
|---|---|
| straight line | normal |
| S-shape, ends pulled away from the line (low end below, high end above) | heavy tails |
| reverse S, ends flattening toward the line | light tails |
| curve bending upward | right skew |

Standardise residuals by $\hat\sigma_e$, not $\hat\sigma_e^2$ (another slide slip): $\hat e_t/\hat\sigma_e$ has no units, $\hat e_t/\hat\sigma_e^2$ depends on the measurement scale.

:::try $n = 200$ residuals have skewness $\hat\beta_1 = 0.3$ and kurtosis $\hat\beta_2 = 3.8$. Compute JB. Are they normal at 5%?
:::ans
**Step 1.** $\hat\beta_1^2 = 0.09$ and $\frac{(3.8 - 3)^2}{4} = \frac{0.64}{4} = 0.16$.

**Step 2.** $JB = \frac{200}{6}(0.09 + 0.16) = 33.33 \times 0.25 = 8.33$.

**Step 3.** $8.33 > 5.99$: **reject normality**. Most of it comes from the fat tails (kurtosis term $0.16$).
:::
:::

## Check 3: Is the Variance Constant?

**The key trick.** Since $E(e_t) = 0$,

$$\text{Var}(e_t) = E(e_t^2) - [E(e_t)]^2 = E(e_t^2).$$

The variance **is** the mean of the squared errors. So if the variance changes in a predictable way, the squared residuals $\hat e_t^2$ will be autocorrelated. **Look at the ACF of $\hat e_t^2$**, not only of $\hat e_t$. Stock returns are the classic case: the slides' S&P 500 returns had lag-1 ACF of only $-0.10$, but their squares had ACF 0.2 to 0.4 at every lag. Big moves cluster together: **volatility clustering**. A simulated example:

<<SVG:arch_residuals>>

**Breusch–Pagan.** Regress $\hat e_t^2$ on $Y_{t-1}, \dots, Y_{t-m}$. Under $H_0$ (constant variance), $nR^2 \sim \chi^2_m$.

**White.** Same, but also include the squares and cross-products of the regressors (for an AR(2): $Y_{t-1}, Y_{t-2}, Y_{t-1}^2, Y_{t-2}^2, Y_{t-1}Y_{t-2}$, so $m = 5$). It catches variance that depends on the **size** of past values, which is what ARCH does. In the slides' simulation against ARCH(1) with $\alpha_1 = 0.2$, White rejected 82% of the time, Breusch–Pagan only 15.5%.

Examples (slides): White with $m = 5$, $n = 200$, $R^2 = 0.06$: $nR^2 = 12.0 > 11.07$, reject. Breusch–Pagan with $m = 2$, $n = 200$, $R^2 = 0.02$: $nR^2 = 4.0 < 5.99$, do not reject. A tiny $R^2$ can be significant because it is multiplied by $n$.

**Why it matters.** With changing variance, the estimates stay unbiased but are inefficient, and the standard errors, tests and prediction intervals are wrong. Fixes: logs or Box–Cox if spread grows with level, weighted least squares if the pattern is known, or a volatility model.

## A Short Primer: ARCH(1) and GARCH(1,1)

*Your professor flagged ARCH/GARCH as "covered later". Read this if it was taught; other universities' papers (for example BIT Mesra 2025) ask it.*

**ARCH(1):** $e_t = \sigma_t z_t$ with $z_t \sim N(0,1)$ independent of the past, and

:::formula arch1 | ARCH(1) conditional variance
$$\sigma_t^2 = \alpha_0 + \alpha_1 e_{t-1}^2.$$

*Derive it:* today's variance rises after a big shock yesterday; this is volatility clustering.
:::

- **Can the past predict the value?** $E(e_t \mid \text{past}) = \sigma_t E(z_t) = 0$. No: $e_t$ is uncorrelated with its past, so a residual ACF looks clean.
- **Can the past predict the size?** $E(e_t^2 \mid \text{past}) = \sigma_t^2 E(z_t^2) = \alpha_0 + \alpha_1 e_{t-1}^2$. Yes: a big shock yesterday means a big variance today.
- **Squares follow an AR(1).** Let $v_t = e_t^2 - \sigma_t^2$, a mean-zero surprise. Then $e_t^2 = \alpha_0 + \alpha_1 e_{t-1}^2 + v_t$. That is why the ACF of squared residuals detects ARCH.
- **Unconditional variance** (take expectations, use stationarity): $\sigma^2 = \alpha_0 + \alpha_1\sigma^2$, so $\sigma^2 = \frac{\alpha_0}{1-\alpha_1}$ (needs $\alpha_1 < 1$). With $\alpha_0 = 0.2$, $\alpha_1 = 0.6$: $\sigma^2 = 0.5$.

**GARCH(1,1):** $\sigma_t^2 = \alpha_0 + \alpha_1 e_{t-1}^2 + \beta_1\sigma_{t-1}^2$. The variance also remembers its own past, giving smooth, persistent volatility. Stationary if $\alpha_1 + \beta_1 < 1$, with unconditional variance $\frac{\alpha_0}{1 - \alpha_1 - \beta_1}$.

:::try ARCH(1) with $\alpha_0 = 0.2$, $\alpha_1 = 0.5$. Find $\sigma_t^2$ after yesterday's shock $e_{t-1} = 2$, and after $e_{t-1} = 0$. Then find the long-run variance $E(e_t^2)$.
:::ans
**Step 1.** $e_{t-1} = 2$: $\sigma_t^2 = 0.2 + 0.5 \times 4 = 2.2$. A big shock makes today risky.

**Step 2.** $e_{t-1} = 0$: $\sigma_t^2 = 0.2$. A calm day keeps today calm.

**Step 3. Long run.** Take $E$ of $e_t^2$: $E(e_t^2) = \alpha_0 + \alpha_1E(e_{t-1}^2)$. Stationarity sets both equal to $v$: $v = 0.2 + 0.5v$, so $v = \frac{0.2}{0.5} = 0.4$.
:::
:::

:::key
- Residuals of an adequate model are white noise; each failed check names its own fix.
- $Q_{BP} = n\sum_{k=1}^h\hat\rho_k^2$, $Q_{LB} = n(n+2)\sum_{k=1}^h\frac{\hat\rho_k^2}{n-k}$, both $\sim\chi^2_{h-p-q}$; $Q_{LB} > Q_{BP}$; prefer Ljung–Box.
- $JB = \frac n6\left[\hat\beta_1^2 + \frac{(\hat\beta_2-3)^2}{4}\right] \sim \chi^2_2$, reject above 5.99. The slide's $\frac n2$ is a typo.
- $\text{Var}(e_t) = E(e_t^2)$, so autocorrelated $\hat e_t^2$ means non-constant variance; test with BP or White, $nR^2 \sim \chi^2_m$.
- ARCH: values unpredictable, sizes predictable; $e_t^2$ is an AR(1); $\text{Var} = \frac{\alpha_0}{1-\alpha_1}$.
:::

:::mistakes
- Using $h$ degrees of freedom for the residuals of a fitted ARMA($p,q$). It is $h - p - q$.
- Writing Ljung–Box with $n^2$ in front (the slide's slip). It is $n(n+2)$.
- Using $\frac n2$ in Jarque–Bera. It is $\frac n6$.
- Reading "do not reject normality" as "normality proved". It only means no evidence against it.
- Checking only the ACF of $\hat e_t$. A clean residual ACF can hide strong correlation in $\hat e_t^2$.
- Adding a term because of one marginal spike at an odd lag when the joint test does not reject.
:::

:::exam
- (BIT Mesra 2025, Q1) "Explain ARIMA($p,d,q$). How do you identify $p, q$? What diagnostic checks would you apply?": the identification steps, then the table at the top of this lesson, plus an over-fitting check (add a term and see it is insignificant) and a roots check.
- Numericals: Box–Pierce and Ljung–Box from given $\hat\rho_k$; JB from skewness and kurtosis; $nR^2$ for BP/White.
- "Why are the degrees of freedom $h - p - q$?" and "why is $Q_{LB} > Q_{BP}$?"
- (BIT Mesra 2025, Q4a) "If a series follows ARCH(1), can current values predict future values? Show that past volatility describes current volatility": the ARCH bullets above.
:::

:::def
**Diagnostic checking** examines the residuals $\hat e_t$ of a fitted model for the white-noise properties assumed of $e_t$. The **Ljung–Box test** uses $Q_{LB} = n(n+2)\sum_{k=1}^{h}\frac{\hat\rho_k^2}{n-k}$, which under $H_0$ (no residual autocorrelation) is approximately $\chi^2_{h-p-q}$. The **Jarque–Bera test** uses $JB = \frac n6\left[\hat\beta_1^2 + \frac{(\hat\beta_2-3)^2}{4}\right] \sim \chi^2_2$ under normality. **Heteroscedasticity** (non-constant $\text{Var}(e_t)$) is detected through the ACF of $\hat e_t^2$ or the $nR^2 \sim \chi^2_m$ statistic of the Breusch–Pagan or White regression.
:::

## Quick Check

:::q Q1 · (Slide practice) Residuals of an ARMA(1,1), $n = 100$: $\hat\rho_1, \hat\rho_2, \hat\rho_3 = 0.2, -0.1, 0.1$. Compute $Q_{BP}$ and $Q_{LB}$ with $h = 3$ and decide at 5%.
:::ans
**Step 1. Squares:** $0.2^2 = 0.04$, $(-0.1)^2 = 0.01$, $0.1^2 = 0.01$; sum $0.06$.

**Step 2. Box–Pierce:** $Q_{BP} = n\sum\hat\rho_k^2 = 100 \times 0.06 = 6.00$.

**Step 3. Ljung–Box:** divide each square by $n - k$ first:
$$\frac{0.04}{99} + \frac{0.01}{98} + \frac{0.01}{97} = 0.000404 + 0.000102 + 0.000103 = 0.000609,$$
then $Q_{LB} = 100 \times 102 \times 0.000609 = 6.21$.

**Step 4. Degrees of freedom:** $h - p - q = 3 - 1 - 1 = 1$; $\chi^2_{0.05,1} = 3.84$.

**Step 5. Decide:** $6.00 > 3.84$ and $6.21 > 3.84$ ($p \approx 0.014$ and $0.013$).

**Answer:** **reject** $H_0$. The ARMA(1,1) leaves correlation, mainly at lag 1 (0.2 is outside $\pm 0.196$); try more terms.
:::
:::

:::q Q2 · (Slide practice) $n = 150$, skewness $-0.4$, kurtosis $3.6$. Jarque–Bera at 5%?
:::ans
**Step 1. Pieces:** $\hat\beta_1^2 = (-0.4)^2 = 0.16$; $(\hat\beta_2 - 3)^2/4 = 0.6^2/4 = 0.36/4 = 0.09$.

**Step 2. Statistic:**
$$JB = \frac{150}{6}(0.16 + 0.09) = 25 \times 0.25 = 6.25.$$

**Step 3. Compare** with $\chi^2_{0.05,2} = 5.99$: $6.25 > 5.99$ ($p = 0.044$).

**Answer:** **reject normality**, marginally.
:::
:::

:::q Q3 · The residual ACF is clean, but the ACF of $\hat e_t^2$ is strongly positive at all lags. Is the mean model wrong? What next?
:::ans
**Step 1. What the clean residual ACF says.** The residuals are uncorrelated: the past cannot predict their **value**. So the mean model (and the point forecasts) can be fine.

**Step 2. What the squared-residual ACF says.** $\text{Var}(e_t) = E(e_t^2)$, so correlated squares mean the **size** of the next residual is predictable from recent sizes: volatility clustering.

**Step 3. Consequence.** The constant-variance assumption fails, so the prediction intervals are wrong: too wide in calm periods, too narrow in turbulent ones.

**Answer:** keep the mean model, but model the variance with **ARCH/GARCH** and use it for the intervals.
:::
:::
