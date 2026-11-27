**The professor's Problem Sheet 01 (all ten questions), fully and correctly solved, mixed with extra short answers, MCQs and procedure questions on Chapters 3 to 5. Several of these questions were answered wrongly in older notes (Q7, Q9, Q10); every number here has been recomputed.** Try each question on paper before opening the answer. Every answer names the lesson to revisit.

Throughout, $\{Z_t\}$ (or $e_t$) is a purely random process: $E(Z_t) = 0$, $\text{Var}(Z_t) = \sigma^2$, and $\text{Cov}(Z_t, Z_{t+k}) = 0$ for $k \ne 0$. MA terms use the sign written in each question; the chapter's general formulas use the plus convention $e_t + \theta e_{t-1}$.

## A. Short answers

:::q A1 · Sheet Q6. Write $X_t = Z_t - 1.3Z_{t-1} + 0.4Z_{t-2}$ in $B$ notation. Is it stationary? Invertible?
:::ans
$X_t = (1 - 1.3B + 0.4B^2)Z_t$, an MA(2).
- **Stationary: yes, automatically.** It is a finite sum of white-noise terms, so its mean (0), variance and autocovariances do not depend on $t$, whatever the coefficients.
- **Invertible:** factor the MA polynomial: $1 - 1.3z + 0.4z^2 = (1 - 0.5z)(1 - 0.8z)$. Roots $z = 2$ and $z = 1.25$, both outside the unit circle, so **invertible**.

The roots of the MA polynomial test invertibility, not stationarity. See [The Backshift Operator](/04_3_backshift_roots).
:::
:::

:::q A2 · Sheet Q8. For (a) $X_t = 0.3X_{t-1} + Z_t$, (b) $X_t = Z_t - 1.3Z_{t-1} + 0.4Z_{t-2}$, (c) $X_t = 0.5X_{t-1} + Z_t - 1.3Z_{t-1} + 0.4Z_{t-2}$: write each in $B$ notation and decide stationarity and invertibility. Give the MA form of (a).
:::ans
**(a)** $(1 - 0.3B)X_t = Z_t$. AR root $z = 1/0.3 = 3.33 > 1$: **stationary**. A pure AR is always **invertible**. MA form ([unrolling](/02_4_unrolling)): $X_t = \sum_{j\ge0}0.3^jZ_{t-j} = Z_t + 0.3Z_{t-1} + 0.09Z_{t-2} + 0.027Z_{t-3} + \cdots$.

**(b)** Same as A1: stationary (MA), invertible (roots 2 and 1.25).

**(c)** $(1 - 0.5B)X_t = (1 - 1.3B + 0.4B^2)Z_t$, an ARMA(1,2). AR root $z = 2 > 1$: **stationary**. MA roots $2$ and $1.25$: **invertible**.

See [The Backshift Operator](/04_3_backshift_roots).
:::
:::

:::q A3 · Classify each as trend, seasonal, cyclical or irregular: (a) a 7-day pattern in daily web traffic, (b) a bank strike last March, (c) 11-year sunspot swings, (d) population growth.
:::ans
(a) **Seasonal** (fixed period 7). (b) **Irregular** (a one-off event). (c) **Cyclical**: the length is roughly 11 years but not fixed (8 to 13 in practice), and not tied to the calendar. (d) **Trend**. See [Trend, Season, Cycle and Noise](/03_1_components).
:::
:::

:::q A4 · Is $Y_t = 3 + e_t - 0.5e_{t-1}$ weakly stationary? Give its mean, variance and $\rho_1$.
:::ans
Mean $3$. Variance $(1 + 0.25)\sigma^2 = 1.25\sigma^2$. The shared shock between $Y_t$ and $Y_{t-1}$ is $e_{t-1}$, with coefficients $-0.5$ and $1$, so $\gamma_1 = -0.5\sigma^2$ and $\rho_1 = -0.4$; $\gamma_k = 0$ for $k \ge 2$. Nothing depends on $t$, so it is **weakly stationary**. See [MA processes](/04_1_ma_processes).
:::
:::

:::q A5 · Why do we prefer the MA(1) with $\theta = 0.5$ over the one with $\theta = 2$?
:::ans
They have the same ACF ($\rho_1 = 0.4$), so data cannot tell them apart. Only $\theta = 0.5$ is **invertible**: the shocks can be recovered as $e_t = Y_t - 0.5Y_{t-1} + 0.25Y_{t-2} - \cdots$ (shrinking weights), while for $\theta = 2$ the weights $1, -2, 4, \dots$ explode. Choosing the invertible one makes the model unique and the residuals computable. See [MA processes](/04_1_ma_processes).
:::
:::

## B. MCQ

:::q B1 · A sample ACF has significant spikes at lags 1 and 2 only; the PACF decays with alternating signs. The best first guess is
(a) AR(2) (b) MA(2) (c) ARMA(1,1) (d) white noise
:::ans
**(b) MA(2).** ACF cut-off after lag $q$ identifies MA($q$); a decaying PACF confirms it is not an AR. See [The PACF and Model Identification](/05_2_pacf_identification).
:::
:::

:::q B2 · Which AR(2) $(\phi_1, \phi_2)$ is stationary?
(a) $(0.8, 0.4)$ (b) $(0.3, -1.1)$ (c) $(0.5, 0.3)$ (d) $(-0.9, 0.3)$
:::ans
**(c).** Triangle: $0.5 + 0.3 = 0.8 < 1$, $0.3 - 0.5 = -0.2 < 1$, $|0.3| < 1$. (a) fails $\phi_1 + \phi_2 < 1$; (b) fails $|\phi_2| < 1$; (d) fails $\phi_2 - \phi_1 < 1$. See [The Backshift Operator](/04_3_backshift_roots).
:::
:::

:::q B3 · For $n = 100$ observations of white noise, the approximate 95% band for the sample ACF is
(a) $\pm 0.098$ (b) $\pm 0.196$ (c) $\pm 0.0196$ (d) $\pm 1.96$
:::ans
**(b)** $1.96/\sqrt{100} = 0.196$. See [The Sample ACF](/05_1_sample_acf).
:::
:::

:::q B4 · In a centred 2×4 moving average for quarterly data, the weight on each of the two end observations is
(a) $\frac14$ (b) $\frac15$ (c) $\frac18$ (d) $\frac12$
:::ans
**(c) 1/8.** The weights are $\frac18, \frac14, \frac14, \frac14, \frac18$; the two ends are the same quarter one year apart, so together they get $\frac14$ like every other quarter. See [Moving-Average Trend and Seasonal Indices](/03_2_ratio_to_moving_average).
:::
:::

:::q B5 · For the ARMA(1,1) $Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$, $E(e_{t-1}Y_t)$ equals
(a) $\sigma^2$ (b) $\theta\sigma^2$ (c) $(\phi + \theta)\sigma^2$ (d) $0$
:::ans
**(c).** $e_{t-1}$ enters $Y_t$ directly (weight $\theta$) and through $\phi Y_{t-1}$ (weight $\phi$). See [ARMA(1,1), ψ-Weights and π-Weights](/04_5_arma_weights).
:::
:::

## C. Derivations

:::q C1 · Sheet Q3. $S_t = S_{t-12}$ and $\varepsilon_t$ is stationary. (a) $X_t = a + bt + S_t + \varepsilon_t$: show that $\nabla_{12}X_t = X_t - X_{t-12}$ is stationary. (b) $X_t = (a + bt)S_t + \varepsilon_t$: does $\nabla_{12}$ give stationarity? If not, find an operator that does.
:::ans
**(a)** Subtract last year's equation and use $S_t = S_{t-12}$:

$$\nabla_{12}X_t = [a + bt + S_t + \varepsilon_t] - [a + b(t - 12) + S_{t-12} + \varepsilon_{t-12}] = 12b + \varepsilon_t - \varepsilon_{t-12}.$$

Mean $12b$, constant. The noise part $\varepsilon_t - \varepsilon_{t-12}$ is a fixed linear combination of a stationary series, so its covariances depend only on the lag. Hence **stationary**.

**(b)** Now the season multiplies the trend:

$$\nabla_{12}X_t = (a + bt)S_t - (a + b(t - 12))S_{t-12} + \varepsilon_t - \varepsilon_{t-12} = 12b\,S_t + \varepsilon_t - \varepsilon_{t-12}.$$

The trend has gone, but the mean $12bS_t$ still changes from month to month: **not stationary**. Apply the operator again:

$$\nabla_{12}^2X_t = 12b(S_t - S_{t-12}) + \varepsilon_t - 2\varepsilon_{t-12} + \varepsilon_{t-24} = \varepsilon_t - 2\varepsilon_{t-12} + \varepsilon_{t-24},$$

which is stationary. So use $(1 - B^{12})^2$. (In practice one would take logs first, which turns the multiplicative season into an additive one; see [Trend, Season, Cycle and Noise](/03_1_components) and [Cycles and Seasonality](/06_4_cycles_seasonality).)
:::
:::

:::q C2 · Sheet Q4. Show that $X_t = Z_t + 0.7Z_{t-1} - 0.2Z_{t-2}$ has $\rho(0) = 1$, $\rho(\pm1) = 0.37$, $\rho(\pm2) = -0.13$, and $0$ otherwise.
:::ans
Coefficient list $(1, 0.7, -0.2)$. Only shocks shared by both values contribute, because white-noise shocks at different times are uncorrelated:

- $\gamma(0) = \sigma^2(1 + 0.49 + 0.04) = 1.53\sigma^2$.
- $\gamma(1)$: slide by one, $(1)(0.7) + (0.7)(-0.2) = 0.56$, so $\gamma(1) = 0.56\sigma^2$.
- $\gamma(2)$: slide by two, $(1)(-0.2)$, so $\gamma(2) = -0.2\sigma^2$.
- $\gamma(h) = 0$ for $|h| \ge 3$: no shared shocks.

Dividing: $\rho(1) = 0.56/1.53 = 0.366 \approx 0.37$, $\rho(2) = -0.2/1.53 = -0.131 \approx -0.13$. Symmetry $\rho(-h) = \rho(h)$ gives the negative lags. See [Shock Bookkeeping](/02_2_shock_bookkeeping).
:::
:::

:::q C3 · Sheet Q5. For $X_t = \frac{1}{m+1}\sum_{j=0}^{m}Z_{t-j}$, show $\rho(h) = \frac{m+1-h}{m+1}$ for $0 \le h \le m$, $0$ for $h > m$, and $\rho(-h) = \rho(h)$.
:::ans
Every coefficient is $c = \frac{1}{m+1}$. $X_t$ and $X_{t+h}$ share the shocks $Z_{t+h-m}, \dots, Z_t$: that is $m + 1 - h$ shocks when $0 \le h \le m$, and none when $h > m$. Each shared shock contributes $c \cdot c \cdot \sigma^2$. So

$$\gamma(h) = (m + 1 - h)c^2\sigma^2, \qquad \gamma(0) = (m + 1)c^2\sigma^2, \qquad \rho(h) = \frac{m + 1 - h}{m + 1}.$$

For $h > m$, $\gamma(h) = 0$. Since $\text{Cov}(X_t, X_{t-h}) = \text{Cov}(X_{t-h}, X_t)$, $\rho(-h) = \rho(h)$. The ACF falls in a straight line from 1 to $\frac{1}{m+1}$ at lag $m$, then is zero. See [Shock Bookkeeping](/02_2_shock_bookkeeping).
:::
:::

:::q C4 · Sheet Q9. $X_t - \alpha X_{t-2} = Z_t - \beta Z_{t-2}$ with $\alpha \ne \beta$, both non-zero. (a) When is it stationary and invertible? (b) Compute $\gamma(0), \gamma(1), \gamma(2), \rho(1), \rho(2)$.
:::ans
*Think first:* everything happens in steps of 2, so odd lags never meet. It is an ARMA(1,1) "on even lags" with $\phi = \alpha$ and $\theta = -\beta$.

**(a)** AR polynomial $1 - \alpha z^2 = 0$ gives $z = \pm 1/\sqrt\alpha$; both outside the unit circle iff $|\alpha| < 1$. MA polynomial $1 - \beta z^2$: invertible iff $|\beta| < 1$.

**(b)** Write $X_t = \alpha X_{t-2} + Z_t - \beta Z_{t-2}$. Helper covariances (coefficient of each shock inside $X_t$):
- $E(Z_tX_t) = \sigma^2$.
- $E(Z_{t-2}X_t) = \alpha E(Z_{t-2}X_{t-2}) - \beta\sigma^2 = (\alpha - \beta)\sigma^2$: $Z_{t-2}$ enters directly and through $\alpha X_{t-2}$.
- $E(Z_{t-1}X_t) = 0$ and $E(Z_{t-2}X_{t-1}) = 0$: $X$ only contains shocks an even number of steps back.

Multiply the model by $X_t$, $X_{t-2}$ and $X_{t-1}$ and take expectations:

1. $\gamma(0) = \alpha\gamma(2) + \sigma^2 - \beta(\alpha - \beta)\sigma^2$.
2. $\gamma(2) = \alpha\gamma(0) + 0 - \beta\sigma^2$ (since $Z_t$ is future news for $X_{t-2}$).
3. $\gamma(1) = \alpha\gamma(-1) + 0 - 0 = \alpha\gamma(1)$, so $(1 - \alpha)\gamma(1) = 0$ and $\gamma(1) = 0$ (as $|\alpha| < 1$).

Substitute 2 into 1: $\gamma(0)(1 - \alpha^2) = \sigma^2(1 - 2\alpha\beta + \beta^2)$. Hence

$$\gamma(0) = \sigma^2\,\frac{1 - 2\alpha\beta + \beta^2}{1 - \alpha^2}, \qquad \gamma(2) = \sigma^2\,\frac{(\alpha - \beta)(1 - \alpha\beta)}{1 - \alpha^2},$$

$$\rho(1) = 0, \qquad \rho(2) = \frac{(\alpha - \beta)(1 - \alpha\beta)}{1 - 2\alpha\beta + \beta^2}.$$

Check: these are the ARMA(1,1) formulas with $\phi = \alpha$, $\theta = -\beta$. Numerically, $\alpha = 0.5$, $\beta = 0.3$, $\sigma^2 = 1$ gives $\gamma(0) = 1.053$, $\gamma(2) = 0.227$, $\rho(2) = 0.215$, and the same values come out of summing the MA($\infty$) weights. See [ARMA(1,1), ψ-Weights and π-Weights](/04_5_arma_weights).
:::
:::

:::q C5 · Show that $|\rho_1| \le \frac12$ for every MA(1), and say what this implies for a sample with $r_1 = 0.6$ and nothing beyond lag 1.
:::ans
$\rho_1 = \frac{\theta}{1+\theta^2}$. From $(1 - |\theta|)^2 \ge 0$: $1 + \theta^2 \ge 2|\theta|$, so $|\rho_1| \le \frac12$, with equality only at $\theta = \pm1$. A sample $r_1 = 0.6$ cannot come from an MA(1): the moment equation $0.6\theta^2 - \theta + 0.6 = 0$ has no real root ($1 - 4(0.36) < 0$). See [MA processes](/04_1_ma_processes).
:::
:::

:::q C6 · Show that the PACF of a stationary AR(1) cuts off after lag 1.
:::ans
$\rho_k = \phi^k$. $\alpha_1 = \rho_1 = \phi$. $\alpha_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2} = \frac{\phi^2 - \phi^2}{1 - \phi^2} = 0$. With $\phi_{22} = 0$ and $\phi_{21} = \phi$, $\alpha_3 = \frac{\phi^3 - \phi\cdot\phi^2 - 0}{1 - \phi^2} = 0$, and so on. Reason: $Y_t$ depends on older values only through $Y_{t-1}$, so once $Y_{t-1}$ is accounted for they add nothing. See [The PACF and Model Identification](/05_2_pacf_identification).
:::
:::

## D. Numericals

:::q D1 · Sheet Q1. Sixteen observations: 1.6, 0.8, 1.2, 0.5, 0.9, 1.1, 1.1, 0.6, 1.5, 0.8, 0.9, 1.2, 0.5, 1.3, 0.8, 1.2. (a) Plot. (b) Guess $r_1$ from the plot. (c) Plot $x_t$ against $x_{t+1}$ and guess again. (d) Compute $r_1$.
:::ans
**(a)–(b)** The plot zig-zags around 1.0: high, low, high, low. A high value tends to be followed by a low one, so expect a clearly **negative** $r_1$ (around $-0.5$).

**(c)** The 15 points $(x_t, x_{t+1})$, such as $(1.6, 0.8)$, $(0.8, 1.2)$, $(1.2, 0.5)$, form a cloud sloping **downward**: again negative.

**(d)** $\bar x = 1.0$. Deviations: $0.6, -0.2, 0.2, -0.5, -0.1, 0.1, 0.1, -0.4, 0.5, -0.2, -0.1, 0.2, -0.5, 0.3, -0.2, 0.2$. $\sum d_t^2 = 1.64$ and $\sum_{t=1}^{15}d_td_{t+1} = -0.90$, so

$$r_1 = \frac{-0.90}{1.64} = -0.549.$$

The band for $n = 16$ is $\pm 1.96/4 = \pm 0.49$, so this is significant. See [The Sample ACF](/05_1_sample_acf).
:::
:::

:::q D2 · Sheet Q2. A computer gives 400 supposedly random numbers with $r_1, \dots, r_{10}$ = 0.02, 0.05, −0.09, 0.08, −0.02, 0.00, 0.12, 0.06, 0.02, −0.08. Is there evidence of non-randomness?
:::ans
1. **Individual bands:** $\pm 1.96/\sqrt{400} = \pm 0.098$. Only $r_7 = 0.12$ lies outside. At 5% per lag, about $10 \times 0.05 = 0.5$ false alarms are expected among 10 lags, so one spike at an unremarkable lag is not convincing.
2. **Joint test:** $\sum r_k^2 = 0.0426$. Box–Pierce $Q = 400 \times 0.0426 = 17.04$; Ljung–Box $Q = 400 \times 402\sum\frac{r_k^2}{400 - k} = 17.39$. Compare with $\chi^2_{10,\,0.05} = 18.31$ (df $= 10$, raw data). Both are below it (p about 0.07).
3. **Conclusion:** no significant evidence of non-randomness at the 5% level, though the result is borderline.

See [The Sample ACF](/05_1_sample_acf).
:::
:::

:::q D3 · Sheet Q7. $(1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t$. (a) ARIMA($p, d, q$)? (b) Stationary? Invertible? (c) First three ψ-weights. (d) First four π-weights. (e) Is their behaviour what you would expect?
:::ans
**(a)** One $(1 - B)$ factor: $d = 1$. Remaining AR factor $(1 - 0.2B)$: $p = 1$. MA $(1 - 0.5B)$: $q = 1$. **ARIMA(1,1,1)** (not ARIMA(2,1,0)).

**(b)** AR roots $5$ and $1$. The unit root means **not stationary**. MA root $2 > 1$: **invertible**.

**(c)** $\phi(B) = 1 - 1.2B + 0.2B^2$. Match powers in $\phi(B)\psi(B) = 1 - 0.5B$:
- $\psi_0 = 1$;
- $B^1$: $\psi_1 - 1.2 = -0.5$, so $\psi_1 = 0.7$;
- $B^2$: $\psi_2 - 1.2(0.7) + 0.2 = 0$, so $\psi_2 = 0.64$;
- $B^3$: $\psi_3 = 1.2(0.64) - 0.2(0.7) = 0.628$.

They continue $0.6256, 0.62512, \dots \to 0.625$.

**(d)** Match powers in $(1 - 0.5B)\pi(B) = 1 - 1.2B + 0.2B^2$ (convention $\pi(B)X_t = Z_t$):
- $\pi_0 = 1$; $\pi_1 = -1.2 + 0.5 = -0.7$; $\pi_2 = 0.2 + 0.5\pi_1 = -0.15$; $\pi_3 = 0.5\pi_2 = -0.075$ (and $\pi_4 = -0.0375$).

In the textbook convention $X_t = \sum\pi_jX_{t-j} + Z_t$ the signs flip: $0.7, 0.15, 0.075, \dots$

**(e)** Yes. The ψ-weights **do not die out**: they settle at $\frac{0.5}{0.8} = 0.625$, because the unit root makes every shock permanent. The π-weights **decay** (halving each step from $\pi_3$), because the MA part is invertible. Decaying ψ's here would signal an algebra mistake. See [ARMA(1,1), ψ-Weights and π-Weights](/04_5_arma_weights).
:::
:::

:::q D4 · Sheet Q10. With $\sigma^2 = 1$, compute $\gamma(h)$ for $h = 0, \dots, 5$ and describe the plot for (a) $X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$, (b) $X_t - 0.4X_{t-1} - 0.45X_{t-2} = Z_t$, (c) $X_t - 1.2X_{t-1} + 0.85X_{t-2} = Z_t$.
:::ans
Recipe ([AR(2) and Yule–Walker](/04_4_ar2_yule_walker)): $\rho_1 = \frac{\phi_1}{1 - \phi_2}$, $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$, $\gamma_0 = \frac{1}{1 - \phi_1\rho_1 - \phi_2\rho_2}$, $\gamma_k = \rho_k\gamma_0$. Watch the signs: (a) has $\phi_1 = -1.6$, $\phi_2 = -0.64$.

| | $\phi_1, \phi_2$ | roots | $\gamma(0)$ | $\gamma(1)$ | $\gamma(2)$ | $\gamma(3)$ | $\gamma(4)$ | $\gamma(5)$ |
|---|---|---|---|---|---|---|---|---|
| (a) | −1.6, −0.64 | double root −1.25 | 35.15 | −34.29 | 32.37 | −29.85 | 27.04 | −24.16 |
| (b) | 0.4, 0.45 | 1.11 and −2 | 2.662 | 1.936 | 1.972 | 1.660 | 1.551 | 1.368 |
| (c) | 1.2, −0.85 | complex, modulus 1.085 | 6.221 | 4.035 | −0.446 | −3.965 | −4.379 | −1.885 |

- **(a)** $1 + 1.6z + 0.64z^2 = (1 + 0.8z)^2$. The ACF ($\rho = -0.976, 0.921, -0.849, 0.769, -0.687$) flips sign every lag and decays slowly, because the root is negative and close to the unit circle.
- **(b)** $1 - 0.4z - 0.45z^2 = (1 - 0.9z)(1 + 0.5z)$. All positive, slow decay (root 1.11 near 1). Note $\gamma(2) > \gamma(1)$.
- **(c)** $\phi_1^2 + 4\phi_2 = -1.96 < 0$: a **damped wave**, negative from lag 2, with period $2\pi/\arccos\frac{1.2}{2\sqrt{0.85}} = 7.3$ steps.

All three satisfy the triangle conditions, so all are stationary.
:::
:::

:::q D5 · Raw quarterly seasonal ratios average 0.90, 1.10, 1.25, 0.85. Normalise them, and interpret Q3.
:::ans
They sum to $4.10$. Multiply by $\frac{4}{4.10}$: $0.878,\ 1.073,\ 1.220,\ 0.829$ (sum 4). Q3 is about 22% above the trend level. See [Moving-Average Trend and Seasonal Indices](/03_2_ratio_to_moving_average).
:::
:::

:::q D6 · Additive raw quarterly effects are −8, 5, 12, −5. Adjust them, and deseasonalise a Q3 value of 140.
:::ans
They sum to $4$, not $0$; subtract the mean $1$ from each: $-9,\ 4,\ 11,\ -6$ (sum 0). Additive, so deseasonalise by subtracting: $140 - 11 = 129$. See [Moving-Average Trend and Seasonal Indices](/03_2_ratio_to_moving_average).
:::
:::

:::q D7 · ARMA(1,1) $Y_t = 0.8Y_{t-1} + e_t - 0.4e_{t-1}$, $\sigma^2 = 1$. Find $\gamma_0, \rho_1, \rho_2$ and the first three ψ-weights.
:::ans
In the plus convention $\theta = -0.4$. $\gamma_0 = \frac{1 + 2(0.8)(-0.4) + 0.16}{1 - 0.64} = \frac{0.52}{0.36} = 1.444$. $\rho_1 = \frac{(0.4)(1 - 0.32)}{0.52} = \frac{0.272}{0.52} = 0.523$; $\rho_2 = 0.8\rho_1 = 0.418$. $\psi_0 = 1$, $\psi_1 = \phi + \theta = 0.4$, $\psi_2 = 0.8(0.4) = 0.32$. See [ARMA(1,1), ψ-Weights and π-Weights](/04_5_arma_weights).
:::
:::

:::q D8 · Given $\rho_1 = 0.7$ and $\rho_2 = 0.4$, compute $\alpha_1$ and $\alpha_2$. AR(1) or AR(2)?
:::ans
$\alpha_1 = 0.7$. $\alpha_2 = \frac{0.4 - 0.49}{1 - 0.49} = \frac{-0.09}{0.51} = -0.176$. An AR(1) would give $\rho_2 = 0.49$ and $\alpha_2 = 0$; the observed $\rho_2$ falls short of the middle-man value, so there is a negative direct lag-2 link, pointing to an AR(2) (in practice, check whether $-0.176$ is outside $\pm 1.96/\sqrt n$). See [The PACF and Model Identification](/05_2_pacf_identification).
:::
:::

## E. Explain the procedure

:::q E1 · Explain the ratio-to-moving-average method for computing seasonal indices. (8 marks)
:::ans
Outline:
1. Compute moving averages of length equal to the seasonal period (4 for quarterly, 12 for monthly): this cancels the seasonal pattern.
2. For an even period, centre them with a 2×$s$ average so each trend value sits on a real time point. This is the trend $T_t$.
3. Compute $Y_t/T_t$ (multiplicative) or $Y_t - T_t$ (additive): this leaves season plus irregular.
4. Average these by season, which averages out the irregular part.
5. Normalise: indices average 1 (multiplicative) or effects sum to 0 (additive).
6. Deseasonalise by dividing (or subtracting); forecast as trend times (or plus) the index.

Illustrate with two or three numbers from the slides' example (first centred value 43, Q3 index 1.382). See [Moving-Average Trend and Seasonal Indices](/03_2_ratio_to_moving_average).
:::
:::

:::q E2 · How do you use the ACF and PACF to choose between AR, MA and ARMA models?
:::ans
1. Make the series stationary first (a very slowly decaying ACF means difference it).
2. Plot the sample ACF and PACF with bands $\pm 1.96/\sqrt n$.
3. ACF cuts off after lag $q$ and PACF tails off: MA($q$). PACF cuts off after lag $p$ and ACF tails off: AR($p$). Both tail off: ARMA; compare candidates with AIC/BIC.
4. Judge the overall pattern, not single bars: about 1 in 20 will cross the band by chance.
5. Estimate the model and check that the residuals look like white noise (Ljung–Box).

Explain the reason for each pattern in one line: MA values more than $q$ apart share no shocks; an AR($p$) has direct links to only $p$ lags. See [The PACF and Model Identification](/05_2_pacf_identification).
:::
:::

:::q E3 · How would you test whether a series is purely random?
:::ans
1. Plot it: no trend, no seasonality, constant spread.
2. Compute the sample ACF $r_k$ (divisor $n$) and compare each with $\pm 1.96/\sqrt n$; expect about 5% outside by chance.
3. Test all lags jointly: $Q_{BP} = n\sum_{k=1}^h r_k^2$ or $Q_{LB} = n(n+2)\sum\frac{r_k^2}{n-k}$, against $\chi^2_h$ ($\chi^2_{h-p-q}$ for residuals of a fitted ARMA). Reject randomness if $Q$ exceeds the critical value.
4. State the conclusion in words, noting borderline results.

Sheet Q2 (D2 above) is a worked example. See [The Sample ACF](/05_1_sample_acf).
:::
:::
