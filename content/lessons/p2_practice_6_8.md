**Mixed practice on Chapters 6–8: unit roots, SARIMA, identification, estimation, diagnostics, forecasting and smoothing. Questions marked with a university and year are past-paper questions (UPES 2021, STAT 520, Madras School of Economics "MSE" 2026, BIT Mesra 2025); the rest follow the lecture exercises.** Try each one on paper before opening the answer. Every answer names the lesson to revisit.

Throughout, $e_t$ (or $a_t$) is white noise with variance $\sigma^2$. Chapter 8 follows the slides' minus convention for MA terms, $a_t - \theta a_{t-1}$, unless a question says otherwise.

## A. Short answers

:::q A1 · STAT 520. Classify $(1+0.6B)(1-B)Y_t = (1-B+0.25B^2)e_t$ as ARIMA($p,d,q$). Is it stationary? Invertible?
:::ans
**Step 1. Count unit roots:** one factor $(1 - B)$, so $d = 1$.

**Step 2. Remaining AR part:** $(1 + 0.6B)$, degree 1, so $p = 1$.

**Step 3. MA part:** $1 - B + 0.25B^2$, degree 2, so $q = 2$. It factors as $(1 - 0.5B)^2$ (check: $1 - 0.5B - 0.5B + 0.25B^2$ ✓), a double root at $z = 1/0.5 = 2$.

**Step 4. Conclusions:** **ARIMA(1,1,2)**; **not stationary** (unit root); **invertible** (MA roots at 2, outside the unit circle). See [ARIMA and SARIMA](/06_5_arima_sarima).
:::
:::

:::q A2 · MSE 2026. $Y_t = 1.5Y_{t-1} - 0.5Y_{t-2} + e_t$ is an ARIMA($p,d,q$). Find $p, d, q$.
:::ans
**Step 1. AR polynomial:** $1 - 1.5B + 0.5B^2$.

**Step 2. Plug in $B = 1$:** $1 - 1.5 + 0.5 = 0$, so $(1 - B)$ is a factor.

**Step 3. Factor:** $(1 - B)(1 - cB) = 1 - (1 + c)B + cB^2$ gives $c = 0.5$. The remaining root $1/0.5 = 2$ is outside the unit circle.

**Answer:** $d = 1$, $p = 1$, $q = 0$: **ARIMA(1,1,0)**. See [unit roots](/06_2_unit_roots).
:::
:::

:::q A3 · UPES 2021. In $\Delta Y_t = \alpha + \beta Y_{t-1} + \gamma\Delta Y_{t-1} + \varepsilon_t$, $\hat\beta < 0$ and is significant by the Dickey–Fuller critical values. What is the order of integration of $Y_t$?
:::ans
**Step 1. The hypotheses:** $H_0: \beta = 0$ (unit root) against $H_1: \beta < 0$ (mean reversion).

**Step 2. The result:** $\hat\beta < 0$ and significant by the DF critical values, so $H_0$ is rejected.

**Answer:** $Y_t$ is **I(0)**: stationary. See [ADF, KPSS and variance-ratio tests](/06_3_unit_root_tests).
:::
:::

:::q A4 · UPES 2021. $Y_t$ is I(1) and $X_t$ is I(0). What is the order of integration of $Y_t + X_t$?
:::ans
**I(1).** A stationary series cannot cancel a stochastic trend. Differencing once gives $\nabla Y_t + \nabla X_t$, a stationary series plus a stationary series, so one difference is needed and enough.
:::
:::

:::q A5 · Why can't the usual $t$-table be used for the Dickey–Fuller statistic?
:::ans
Under $H_0$ the regressor $Y_{t-1}$ is itself a random walk, so the usual central-limit argument for the $t$-ratio fails. The statistic follows the non-standard, left-skewed Dickey–Fuller distribution, with critical values of about $-2.86$ (constant) or $-3.41$ (constant and trend) at 5%, instead of $-1.645$.
:::
:::

:::q A6 · MSE 2026. $Y_t = 0.5Y_{t-1} + \epsilon_t$. What is $E[Y_{t+1} \mid \mathcal F_t]$, and what is the variance of the one-step forecast error?
:::ans
**Step 1. Write the next value:** $Y_{t+1} = 0.5Y_t + \epsilon_{t+1}$.

**Step 2. Conditional expectation:** $Y_t$ is known at time $t$; the future shock has mean 0 and is unrelated to the past:
$$E[Y_{t+1} \mid \mathcal F_t] = 0.5Y_t + E(\epsilon_{t+1}) = 0.5Y_t.$$

**Step 3. Error:** $Y_{t+1} - 0.5Y_t = \epsilon_{t+1}$, variance $\sigma^2$.

**Answer:** $\boxed{0.5Y_t}$, with one-step error variance $\boxed{\sigma^2}$. See [the best forecast](/08_1_mmse_forecasts).
:::
:::

:::q A7 · State the null hypothesis of the Ljung–Box test. Why are its degrees of freedom $h - p - q$?
:::ans
**Null hypothesis:** the residuals are uncorrelated up to lag $h$, that is $\rho_1 = \rho_2 = \dots = \rho_h = 0$ (the model is adequate).

**Degrees of freedom:** estimating $p + q$ ARMA parameters forces the residuals to fit the data better than the true shocks would, pushing some $\hat\rho_k$ towards zero. Each fitted parameter uses up one degree of freedom.

**Test:** $Q_{LB} = n(n+2)\sum_{k=1}^{h}\frac{\hat\rho_k^2}{n-k}$ is compared with $\chi^2_{h - p - q}$; reject (model inadequate) if it is larger. See [diagnostic checking](/07_3_diagnostics).
:::
:::

:::q A8 · Daily sales include several days with zero sales. Which accuracy measures can you not use? What would you use instead?
:::ans
MPE, MAPE and Theil's $U_2$ all divide by the actual value, which gives infinity at zero sales. Use MAE or RMSE, or a scaled measure such as MASE (MAE divided by the in-sample MAE of the naive forecast). See [scoring forecasts](/08_2_accuracy_measures).
:::
:::

## B. MCQ

:::q B1 · STAT 520. For an MA(1) model, the forecasts $\hat Y_n(2), \hat Y_n(3), \hat Y_n(4)$ are:
(a) decaying geometrically (b) all equal to the mean (c) equal to $y_n$ (d) growing with $l$
:::ans
**Step 1.** An MA(1) is $Y_t = \mu + a_t - \theta a_{t-1}$, so $Y_{n+2} = \mu + a_{n+2} - \theta a_{n+1}$.

**Step 2.** Both shocks are in the future at time $n$, so both are replaced by 0: $\hat Y_n(2) = \mu$. The same happens at every $l \ge 2$.

**Answer:** **(b)**, all equal to the mean. MA($q$) forecasts reach the mean after $q$ steps.
:::
:::

:::q B2 · After differencing, the lag-1 sample autocorrelation is $-0.52$ and nothing else is significant. This most likely means:
(a) a unit root remains (b) the series was over-differenced (c) strong seasonality (d) long memory
:::ans
**Step 1.** Differencing a series that was already white noise gives $e_t - e_{t-1}$.

**Step 2.** Its lag-1 autocorrelation is $\dfrac{(1)(-1)\sigma^2}{2\sigma^2} = -0.5$, with nothing at other lags.

**Answer:** **(b)**, over-differenced: $-0.52$ is that signature. See [differencing away trends](/06_1_differencing_trends).
:::
:::

:::q B3 · For a sample of $n = 60$, BIC charges each extra parameter:
(a) 2 (b) $\ln 60 \approx 4.09$ (c) $60$ (d) $2\ln 60$
:::ans
**Step 1.** BIC $= n\ln\hat\sigma^2 + M\ln n$: each parameter costs $\ln n$.

**Step 2.** $\ln 60 = 4.09$ (compared with AIC's fixed 2).

**Answer:** **(b)**. BIC is stricter than AIC whenever $\ln n > 2$, that is $n > e^2 \approx 7.4$. See [information criteria](/07_1_information_criteria).
:::
:::

:::q B4 · In simple exponential smoothing $S_t = \alpha Y_t + (1-\alpha)S_{t-1}$, choosing $\alpha = 0.99$ gives:
(a) a very smooth curve (b) a curve that almost copies the data (c) a curve that lags by 99 periods (d) a flat line at the first value
:::ans
**(b)** The newest value gets weight 0.99. The lecture slide states the opposite; the corrected slide and the unrolled weights $\alpha(1-\alpha)^j$ show small $\alpha$ is the smooth one. See [exponential smoothing](/08_3_exponential_smoothing).
:::
:::

:::q B5 · A forecasting method has Theil's $U_2 = 1.4$ on a test set. This means it is:
(a) 40% better than naive (b) as good as naive (c) worse than the naive forecast (d) 40% accurate
:::ans
**Step 1.** $U_2$ is the ratio of the method's relative one-step errors to those of the naive forecast $f_{t+1} = a_t$.

**Step 2.** $U_2 = 1.4 > 1$: the method's errors are 40% larger than naive.

**Answer:** **(c)**, worse than the naive forecast. (SES and Holt on AirPassengers had $U_2 = 2.49$ and $1.74$ because they ignore seasonality.)
:::
:::

:::q B6 · $\nabla_{12}Y_t$ and $\nabla^{12}Y_t$ are:
(a) the same (b) $Y_t - Y_{t-12}$ and $(1-B)^{12}Y_t$ (c) $(1-B)^{12}Y_t$ and $Y_t - Y_{t-12}$ (d) both $Y_t - 12Y_{t-1}$
:::ans
**(b)** A subscript means a lag-12 (seasonal) difference, $1 - B^{12}$. A superscript means differencing twelve times. See [seasonal differencing](/06_4_cycles_seasonality).
:::
:::

## C. Derivations

:::q C1 · $Y_t = a + bt + S_t$ with $S_t$ stationary. Show that $\nabla Y_t$ is stationary and find its mean.
:::ans
**Step 1. Subtract:**
$$\nabla Y_t = [a + bt + S_t] - [a + b(t-1) + S_{t-1}] = b + (S_t - S_{t-1}).$$
The $a$ cancels and $bt - b(t - 1) = b$.

**Step 2. Mean:** $E(\nabla Y_t) = b + \mu_S - \mu_S = b$, free of $t$.

**Step 3. Covariance.** Let $W_t = S_t - S_{t-1}$. Multiplying out,
$$\text{Cov}(W_t, W_{t+h}) = \gamma_S(h) - \gamma_S(h-1) - \gamma_S(h+1) + \gamma_S(h) = 2\gamma_S(h) - \gamma_S(h-1) - \gamma_S(h+1),$$
which depends only on $h$ because $S_t$ is stationary.

**Answer:** $\nabla Y_t$ is stationary with mean $\boxed{b}$. See [differencing away trends](/06_1_differencing_trends).
:::
:::

:::q C2 · Derive the ADF regression from the AR(2) $Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$, and show that the unit-root hypothesis is a test of one coefficient.
:::ans
**Step 1. Subtract $Y_{t-1}$ from both sides:**
$$\nabla Y_t = (\phi_1 - 1)Y_{t-1} + \phi_2Y_{t-2} + e_t.$$

**Step 2. Add and subtract $\phi_2Y_{t-1}$:**
$$\nabla Y_t = (\phi_1 + \phi_2 - 1)Y_{t-1} - \phi_2Y_{t-1} + \phi_2Y_{t-2} + e_t.$$

**Step 3. Group the last two terms:** $-\phi_2(Y_{t-1} - Y_{t-2}) = -\phi_2\nabla Y_{t-1}$, so
$$\nabla Y_t = \gamma Y_{t-1} - \phi_2\nabla Y_{t-1} + e_t, \qquad \gamma = \phi_1 + \phi_2 - 1.$$

**Step 4. Check** by expanding back: $(\phi_1 + \phi_2 - 1)Y_{t-1} - \phi_2Y_{t-1} + \phi_2Y_{t-2} = (\phi_1 - 1)Y_{t-1} + \phi_2Y_{t-2}$. ✓

**Step 5. Why one coefficient.** $\phi(1) = 1 - \phi_1 - \phi_2 = -\gamma$, so $\gamma = 0$ exactly when $B = 1$ is a root.

**Answer:** test $H_0: \gamma = 0$ against $H_1: \gamma < 0$ with Dickey–Fuller critical values; $\nabla Y_{t-1}$ is the augmentation. See [unit-root tests](/06_3_unit_root_tests).
:::
:::

:::q C3 · Mock Q13. (a) Show that the minimum MSE forecast is the conditional mean. (b) For ARMA(1,1) $Y_t = \phi Y_{t-1} + a_t - \theta a_{t-1}$, derive $\psi_j$ and $\text{Var}[e_n(2)]$. (c) Show that the AR(1) forecast-error variance tends to $\gamma_0$.
:::ans
**(a)** Let $m = E(Y \mid \text{data})$. $Y - g = (Y - m) + (m - g)$; squaring and taking conditional expectations, the cross term $2(m-g)E(Y - m \mid \text{data}) = 0$ because $m - g$ is fixed given the data and $E(Y - m \mid \text{data}) = 0$. So $E[(Y-g)^2 \mid \text{data}] = \text{Var}(Y \mid \text{data}) + (m-g)^2$, minimised only at $g = m$.

**(b)** Match powers in $(1 - \phi B)\psi(B) = 1 - \theta B$: $\psi_1 - \phi = -\theta$, so $\psi_1 = \phi - \theta$; for $j \ge 2$, $\psi_j = \phi\psi_{j-1} = \phi^{j-1}(\phi - \theta)$. The 2-step error is $a_{n+2} + \psi_1a_{n+1}$, so $\text{Var}[e_n(2)] = \sigma_a^2[1 + (\phi - \theta)^2]$.

**(c)** $\psi_i = \phi^i$: $\text{Var}[e_n(l)] = \sigma_a^2\sum_{i=0}^{l-1}\phi^{2i} = \sigma_a^2\frac{1 - \phi^{2l}}{1 - \phi^2} \to \frac{\sigma_a^2}{1 - \phi^2} = \gamma_0$ as $l \to \infty$, for $|\phi| < 1$. See [the best forecast](/08_1_mmse_forecasts).
:::
:::

:::q C4 · Show that simple exponential smoothing gives the MMSE forecast for $Y_t = Y_{t-1} + a_t - (1-\alpha)a_{t-1}$.
:::ans
**Step 1. The model at $t + 1$:** $Y_{t+1} = Y_t + a_{t+1} - (1 - \alpha)a_t$.

**Step 2. MMSE forecast** (future shock → 0): $\hat Y_t(1) = Y_t - (1 - \alpha)a_t$.

**Step 3. The known shock.** The one-step error of the MMSE forecast is the shock itself: $a_t = Y_t - \hat Y_{t-1}(1)$.

**Step 4. Substitute:**
$$\hat Y_t(1) = Y_t - (1 - \alpha)\big(Y_t - \hat Y_{t-1}(1)\big) = \alpha Y_t + (1 - \alpha)\hat Y_{t-1}(1).$$

**Answer:** this is exactly the SES recursion $S_t = \alpha Y_t + (1 - \alpha)S_{t-1}$, with $S_t = \hat Y_t(1)$. See [exponential smoothing](/08_3_exponential_smoothing).
:::
:::

:::q C5 · STAT 520. For the seasonal MA $Y_t = (1 - \theta B)(1 - \Theta B^{12})e_t$, derive $\gamma_0$ and every non-zero $\rho_k$.
:::ans
**Step 1. Multiply out:** $(1 - \theta B)(1 - \Theta B^{12}) = 1 - \theta B - \Theta B^{12} + \theta\Theta B^{13}$, so
$$Y_t = e_t - \theta e_{t-1} - \Theta e_{t-12} + \theta\Theta e_{t-13}:$$
coefficients $(1, -\theta, -\Theta, \theta\Theta)$ on lags $0, 1, 12, 13$.

**Step 2. Variance** (sum of squared coefficients):
$$\gamma_0 = \sigma^2(1 + \theta^2 + \Theta^2 + \theta^2\Theta^2) = \sigma^2(1 + \theta^2)(1 + \Theta^2).$$

**Step 3. Shared shocks** (gaps between the lags $0, 1, 12, 13$ are 1, 11, 12, 13 only):

| lag | shared pairs | $\gamma_k/\sigma^2$ |
|---|---|---|
| 1 | $(1)(-\theta) + (-\Theta)(\theta\Theta)$ | $-\theta(1 + \Theta^2)$ |
| 11 | $(-\theta)(-\Theta)$ | $\theta\Theta$ |
| 12 | $(1)(-\Theta) + (-\theta)(\theta\Theta)$ | $-\Theta(1 + \theta^2)$ |
| 13 | $(1)(\theta\Theta)$ | $\theta\Theta$ |

All other lags share no shocks, so their $\gamma_k = 0$.

**Step 4. Divide by $\gamma_0$:**

$$\rho_1 = \frac{-\theta}{1+\theta^2}, \quad \rho_{12} = \frac{-\Theta}{1+\Theta^2}, \quad \rho_{11} = \rho_{13} = \frac{\theta\Theta}{(1+\theta^2)(1+\Theta^2)} = \rho_1\rho_{12}$$

See [the airline model](/06_5_arima_sarima) and [shock bookkeeping](/03_1_shock_bookkeeping).
:::
:::

## D. Numericals

:::q D1 · MSE 2026, Q13. $\hat\rho_1 = 0.6$, $\hat\rho_2 = 0.2$, $\hat\gamma_0 = 4$. (a) Write the Yule–Walker equations for an AR(2) in matrix form. (b) Find $\hat\phi_1, \hat\phi_2, \hat\sigma^2$. (c) Check stationarity.
:::ans
**(a)**

$$\begin{pmatrix}1 & \rho_1\\ \rho_1 & 1\end{pmatrix}\begin{pmatrix}\phi_1\\ \phi_2\end{pmatrix} = \begin{pmatrix}\rho_1\\ \rho_2\end{pmatrix}$$

**(b)** $\hat\phi_1 = \frac{\rho_1(1-\rho_2)}{1-\rho_1^2} = \frac{0.6(0.8)}{0.64} = 0.75$; $\hat\phi_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2} = \frac{0.2 - 0.36}{0.64} = -0.25$. $\hat\sigma^2 = \gamma_0(1 - \phi_1\rho_1 - \phi_2\rho_2) = 4(1 - 0.45 + 0.05) = 2.4$.

**(c)** Triangle: $\phi_1 + \phi_2 = 0.5 < 1$, $\phi_2 - \phi_1 = -1 < 1$, $|\phi_2| = 0.25 < 1$. Stationary (the roots of $1 - 0.75z + 0.25z^2$ have modulus 2). See [estimation](/07_2_estimation).
:::
:::

:::q D2 · MSE 2026, Q14. A zero-mean stationary series has $\gamma_0 = 4$, $\gamma_1 = 2$, $\gamma_2 = 1$. Find the best linear predictor $\hat Y_{t+1} = \alpha_1Y_t + \alpha_2Y_{t-1}$, its MSE and $R^2$.
:::ans
**Step 1. Error uncorrelated with $Y_t$:** $\gamma_1 = \alpha_1\gamma_0 + \alpha_2\gamma_1$, i.e. $2 = 4\alpha_1 + 2\alpha_2$.

**Step 2. Error uncorrelated with $Y_{t-1}$:** $\gamma_2 = \alpha_1\gamma_1 + \alpha_2\gamma_0$, i.e. $1 = 2\alpha_1 + 4\alpha_2$.

**Step 3. Solve.** Double the second: $2 = 4\alpha_1 + 8\alpha_2$. Subtract the first: $0 = 6\alpha_2$, so $\alpha_2 = 0$, then $\alpha_1 = 0.5$.

**Step 4. MSE and $R^2$:** MSE $= \gamma_0 - \alpha_1\gamma_1 - \alpha_2\gamma_2 = 4 - 1 - 0 = 3$; $R^2 = 1 - 3/4 = 0.25$.

**Answer:** $\boxed{\hat Y_{t+1} = 0.5Y_t,\; \text{MSE} = 3,\; R^2 = 0.25}$. (These are the Yule–Walker equations; the series behaves like an AR(1) with $\phi = 0.5$.)
:::
:::

:::q D3 · MSE 2026, Q15. Data $\{2, 2, 3, 1, 2\}$, AR(1) without mean, conditioning on $X_1$. Find $\hat\phi$ and $\hat\sigma^2$ and show that AIC $= 4\log(11\pi/4) + 8$.
:::ans
**Step 1. Sums** (pairs $(X_t, X_{t-1})$ = (2,2), (3,2), (1,3), (2,1)):
- $\sum X_tX_{t-1} = 4 + 6 + 3 + 2 = 15$
- $\sum X_{t-1}^2 = 4 + 4 + 9 + 1 = 18$

**Step 2.** $\hat\phi = 15/18 = 5/6$.

**Step 3. Residuals** $X_t - \frac56X_{t-1}$: $2 - \frac53 = \frac13$; $3 - \frac53 = \frac43$; $1 - \frac52 = -\frac32$; $2 - \frac56 = \frac76$.

**Step 4. Sum of squares:** $\frac19 + \frac{16}{9} + \frac94 + \frac{49}{36} = \frac{4 + 64 + 81 + 49}{36} = \frac{198}{36} = 5.5$, so $\hat\sigma^2 = 5.5/4 = 11/8$.

**Step 5. Likelihood:** with 4 conditional observations, $-2\ln L_{\max} = 4[\ln(2\pi\hat\sigma^2) + 1] = 4\ln\frac{11\pi}{4} + 4$.

**Step 6. AIC** adds $2k = 4$ for $k = 2$ parameters ($\phi$, $\sigma^2$):

**Answer:** $\boxed{\text{AIC} = 4\ln(11\pi/4) + 8 \approx 16.63}$.
:::
:::

:::q D4 · Residuals from an ARMA(1,1) fitted to $n = 100$ points have $\hat\rho_1 = 0.2$, $\hat\rho_2 = -0.1$, $\hat\rho_3 = 0.1$. Compute the Box–Pierce and Ljung–Box statistics for $h = 3$ and conclude at 5%.
:::ans
**Step 1. Squares:** $0.04 + 0.01 + 0.01 = 0.06$.

**Step 2. Box–Pierce:** $Q_{BP} = 100 \times 0.06 = 6.00$.

**Step 3. Ljung–Box:** $100 \times 102 \times \left(\frac{0.04}{99} + \frac{0.01}{98} + \frac{0.01}{97}\right) = 10200 \times 0.000609 = 6.21$.

**Step 4. df:** $h - p - q = 3 - 1 - 1 = 1$; 5% critical value 3.84.

**Answer:** both exceed 3.84: **reject**. Correlation is left at lag 1, so the model needs another term. See [diagnostic checking](/07_3_diagnostics).
:::
:::

:::q D5 · An ADF regression with a constant on $n = 250$ points gives $\hat\gamma = -0.08$ with standard error 0.04. The 5% Dickey–Fuller critical value is $-2.88$. Conclusion?
:::ans
**Step 1. Statistic:** $\tau = \hat\gamma/\text{se} = -0.08/0.04 = -2.0$.

**Step 2. Compare** with the DF critical value: reject only if $\tau < -2.88$. Here $-2.0 > -2.88$.

**Answer:** do **not** reject the unit root. (With the ordinary $t$-table you would wrongly reject, since $-2.0 < -1.645$.) "Fail to reject" is not proof of a unit root: ADF has low power near $\phi = 1$.
:::
:::

:::q D6 · Slide example. The log lynx AR(2) is $Y_t - 2.904 = 1.378(Y_{t-1} - 2.904) - 0.740(Y_{t-2} - 2.904) + a_t$, $\hat\sigma_a = 0.226$. With $y_n = 3.531$ and $y_{n-1} = 3.424$, find $\hat Y_n(1)$, $\hat Y_n(2)$ and the standard deviation of $e_n(2)$.
:::ans
**Step 1. Deviations from the mean 2.904:** $y_n - \mu = 3.531 - 2.904 = 0.627$; $y_{n-1} - \mu = 3.424 - 2.904 = 0.520$.

**Step 2. One step:**
$$\hat Y_n(1) = 2.904 + 1.378(0.627) - 0.740(0.520) = 2.904 + 0.864 - 0.385 = 3.383.$$

**Step 3. Two steps** (the unknown $Y_{n+1}$ is replaced by its forecast, deviation $3.383 - 2.904 = 0.479$):
$$\hat Y_n(2) = 2.904 + 1.378(0.479) - 0.740(0.627) = 2.904 + 0.660 - 0.464 = 3.100.$$

**Step 4. Error sd.** $\psi_1 = \phi_1 = 1.378$, so $\text{sd}[e_n(2)] = 0.226\sqrt{1 + 1.378^2} = 0.226\sqrt{2.899} = 0.226 \times 1.703 = 0.385$.

**Answer:** $\boxed{3.383,\; 3.100,\; 0.385}$.
:::
:::

:::q D7 · $Y_t = 4 + 0.8Y_{t-1} + a_t - 0.5a_{t-1}$ (minus convention), $\sigma_a^2 = 1$, $y_n = 25$, $\hat a_n = 2$. Find $\mu$, $\hat Y_n(1)$, $\hat Y_n(2)$, $\text{Var}[e_n(2)]$ and the long-run error variance.
:::ans
**Step 1. Mean:** $\mu = \dfrac{4}{1 - 0.8} = 20$.

**Step 2. One step** (future shock → 0, past shock → residual):
$$\hat Y_n(1) = 4 + 0.8(25) - 0.5(2) = 4 + 20 - 1 = 23.$$

**Step 3. Two steps** (now the MA term involves the future $a_{n+1} \to 0$):
$$\hat Y_n(2) = 4 + 0.8(23) = 22.4.$$

**Step 4. ψ-weights** (minus convention): $\psi_1 = \phi - \theta = 0.8 - 0.5 = 0.3$, so $\text{Var}[e_n(2)] = 1 + 0.3^2 = 1.09$.

**Step 5. Long run:** $1 + \sum_{j\ge1}\psi_j^2 = 1 + \dfrac{0.09}{1 - 0.64} = 1 + 0.25 = 1.25$.

**Answer:** $\mu = 20$, $\hat Y_n(1) = 23$, $\hat Y_n(2) = 22.4$, $\text{Var}[e_n(2)] = 1.09$, long run $1.25 = \gamma_0/\sigma_a^2$.
:::
:::

:::q D8 · Actual $(20, 22, 25, 24)$, forecast $(21, 21, 24, 26)$. Compute ME, MSE, MAE, MAPE and Theil's $U_2$.
:::ans
**Step 1. Error table** ($e = a - f$):

| $t$ | 1 | 2 | 3 | 4 | sum |
|---|---|---|---|---|---|
| actual | 20 | 22 | 25 | 24 | |
| forecast | 21 | 21 | 24 | 26 | |
| $e$ | $-1$ | 1 | 1 | $-2$ | $-1$ |
| $e^2$ | 1 | 1 | 1 | 4 | 7 |
| $\lvert e\rvert / a$ | 0.050 | 0.0455 | 0.040 | 0.0833 | 0.2188 |

**Step 2. Measures:** ME $= -1/4 = -0.25$ (slight over-forecasting); MSE $= 7/4 = 1.75$; MAE $= (1 + 1 + 1 + 2)/4 = 1.25$; MAPE $= 100 \times 0.2188/4 = 5.47\%$.

**Step 3. $U_2$:**
- numerator: $\left(\frac{21 - 22}{20}\right)^2 + \left(\frac{24 - 25}{22}\right)^2 + \left(\frac{26 - 24}{25}\right)^2 = 0.0025 + 0.0021 + 0.0064 = 0.01097$
- denominator: $\left(\frac{22 - 20}{20}\right)^2 + \left(\frac{25 - 22}{22}\right)^2 + \left(\frac{24 - 25}{25}\right)^2 = 0.0100 + 0.0186 + 0.0016 = 0.03020$
- $U_2 = \sqrt{0.01097/0.03020} = \sqrt{0.3632} = 0.60$

**Answer:** ME $-0.25$, MSE 1.75, MAE 1.25, MAPE 5.47%, $U_2 = 0.60 < 1$: better than naive. See [scoring forecasts](/08_2_accuracy_measures).
:::
:::

:::q D9 · Holt's method, $\alpha = 0.5$, $\beta = 0.3$, current $s_{t-1} = 16.325$, $b_{t-1} = 2.0525$, new $y_t = 19$. Find $s_t$, $b_t$ and the forecasts for $h = 1, 2$.
:::ans
**Step 1. Expected value:** $s_{t-1} + b_{t-1} = 16.325 + 2.0525 = 18.3775$.

**Step 2. Level:** $s_t = 0.5(19) + 0.5(18.3775) = 9.5 + 9.189 = 18.689$.

**Step 3. Slope:** $b_t = 0.3(18.689 - 16.325) + 0.7(2.0525) = 0.3(2.364) + 1.437 = 0.709 + 1.437 = 2.146$.

**Step 4. Forecasts:** $h = 1$: $18.689 + 2.146 = 20.835$; $h = 2$: $18.689 + 2(2.146) = 22.98$.

**Answer:** $\boxed{s_t = 18.689,\; b_t = 2.146,\; 20.835,\; 22.98}$. See [Holt and Holt–Winters](/08_4_holt_winters).
:::
:::

:::q D10 · Variance ratio. For $y = 1, 3, 2, 4, 3, 5, 4$, compute $VR(2)$ and interpret.
:::ans
**Step 1. One-step changes:** $3 - 1 = 2$, $2 - 3 = -1$, $4 - 2 = 2$, $3 - 4 = -1$, $5 - 3 = 2$, $4 - 5 = -1$. Mean $= 3/6 = 0.5$; deviations $\pm 1.5$; sample variance $= 6(2.25)/5 = 2.7$.

**Step 2. Two-step changes** $y_t - y_{t-2}$: $2 - 1 = 1$, $4 - 3 = 1$, $3 - 2 = 1$, $5 - 4 = 1$, $4 - 3 = 1$. All equal, so variance $0$.

**Step 3. Ratio:** $VR(2) = \dfrac{0}{2 \times 2.7} = 0$.

**Answer:** $\boxed{VR(2) = 0}$, far below 1: perfect mean reversion (a saw-tooth around a rising line), not a random walk. See [variance-ratio tests](/06_3_unit_root_tests).
:::
:::

## E. Explain the procedure

:::q E1 · UPES 2021. Explain the steps to forecast an I(1) GDP series using the Box–Jenkins method.
:::ans
1. **Plot and transform.** Take logs if the variance grows with the level.
2. **Decide $d$.** ADF (and KPSS) on the level and the first difference; a slowly dying ACF also signals a unit root. Here $d = 1$. Use a trend in the ADF regression if GDP has drift.
3. **Identify $p, q$** on $\nabla Y_t$: ACF/PACF cut-offs, then compare candidates by AIC/BIC.
4. **Estimate** by maximum likelihood (or least squares).
5. **Diagnose** the residuals: Ljung–Box (white noise), normality (Q–Q, Jarque–Bera), constant variance (ACF of squared residuals), overfitting check. If any fail, return to step 3.
6. **Forecast** $\nabla Y$ with the MMSE recipe and integrate back: $\hat Y_n(1) = Y_n + \widehat{\nabla Y}_n(1)$, and so on. Give prediction intervals; for an I(1) series they widen without bound.

Lessons: [unit-root tests](/06_3_unit_root_tests), [information criteria](/07_1_information_criteria), [diagnostics](/07_3_diagnostics), [the best forecast](/08_1_mmse_forecasts).
:::
:::

:::q E2 · BIT Mesra 2025, Q1. Explain the ARIMA($p,d,q$) model. How do you identify $p$ and $q$, and what diagnostic checks do you apply?
:::ans
**Model:** $\phi(B)(1-B)^dY_t = \theta(B)e_t$: difference $d$ times to reach stationarity, then fit an ARMA($p,q$).

**Choosing $d$:** time plot, ADF/KPSS, slowly decaying ACF; watch for over-differencing (lag-1 ACF near $-0.5$).

**Identifying $p, q$:** AR($p$): PACF cuts off after $p$, ACF decays. MA($q$): ACF cuts off after $q$, PACF decays. Both decaying: mixed ARMA, so compare a small grid by AIC/BIC.

**Diagnostics:** residual ACF and Ljung–Box ($df = h - p - q$); normality (Q–Q plot, Jarque–Bera); constant variance (ACF of squared residuals, Breusch–Pagan or White); overfitting (add one term and check it is insignificant); roots of $\phi$ and $\theta$ outside the unit circle.
:::
:::

:::q E3 · BIT Mesra 2025, Q4a. If a series follows ARCH(1), can its current values predict its future values? Show that past volatility describes current volatility.
:::ans
**Setup.** ARCH(1): $e_t = \sigma_tz_t$, with $z_t \sim N(0,1)$ independent of the past and $\sigma_t^2 = \alpha_0 + \alpha_1e_{t-1}^2$.

**Step 1. Can the past predict the value?**
$$E(e_{t+1} \mid \text{past}) = \sigma_{t+1}E(z_{t+1}) = \sigma_{t+1} \times 0 = 0.$$
No: the level is unpredictable.

**Step 2. Can the past predict the size?**
$$E(e_{t+1}^2 \mid \text{past}) = \sigma_{t+1}^2E(z_{t+1}^2) = \sigma_{t+1}^2 \times 1 = \alpha_0 + \alpha_1e_t^2.$$
Yes: a large shock today predicts high variance tomorrow.

**Step 3. Squares follow an AR(1).** With $v_t = e_t^2 - \sigma_t^2$ (mean zero), $e_t^2 = \alpha_0 + \alpha_1e_{t-1}^2 + v_t$.

**Answer:** current values cannot predict future **values**, but past volatility does predict current **volatility**: volatility clustering. See [diagnostic checking](/07_3_diagnostics).
:::
:::

:::q E4 · You must forecast monthly sales with a trend and a December peak that grows as the business grows. Which smoothing method, which form, and how would you choose its parameters?
:::ans
Holt–Winters (level, slope and season), because there is both a trend and seasonality. The peak grows with the level, so use the **multiplicative** form, or take logs and use the additive form. Start the level, slope and 12 seasonal factors from the first one or two years (a quick decomposition), then choose $\alpha, \beta, \gamma$ by minimising the one-step sum of squared errors. Check on a hold-out year against the seasonal naive forecast ($U_2 < 1$). A $\gamma$ pushed to 1 or an $\alpha$ pushed to 1 is a warning that the form doesn't fit. See [Holt and Holt–Winters](/08_4_holt_winters).
:::
:::
