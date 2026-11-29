**Use this page alongside the slides.** It follows the 8 lecture decks (L01–L08) in order. For each deck you get the results worth remembering, the questions likely to be asked, and where to find more on this site. It is built from each deck's own "Key takeaways" slides, so it covers what the slides cover and nothing more.

:::tip
**How to use it, one deck at a time.**
1. Read the deck's slides. Don't stop on a slide you half-understand.
2. Read that deck's card below. If a line feels new, go back to the slide it came from.
3. Do the Quick Check at the end of the linked site lesson. Only read the lesson itself if you get a question wrong.
4. After all eight decks: [Endterm Tomorrow](/p6_predicted_endterm), for the solved midsem and the predicted questions.
:::

:::warn
**MA sign convention changes between decks.** L02 and L03 write MA terms with a **plus** ($e_t + \theta e_{t-1}$, so $\rho_1 = \theta/(1+\theta^2)$). L05 and L07 write them with a **minus** ($e_t - \theta e_{t-1}$). The algebra is the same, but the sign of every $\theta$ term flips. In the exam, write one line saying which form you use.
:::

## Where the Easy Marks Are

Each likely question below has a badge. "Slide 58" means page 58 of that deck's PDF (the number in the slide's footer).

- {{T1}} **Highest return.** Very likely to come up, worth many marks, and the steps are plain. Do all of these first.
- {{T2}} **Easy marks.** Plug numbers into one formula, often as part of a bigger question.
- {{T3}} **If time is left.** Longer or more tedious work for the same kind of marks.
- {{T4}} **Theory.** A one- or two-line answer. Read it once.

These ranks are an estimate. The midsem followed Problem Sheet 01 closely (sheet Q5 became midsem Q1, Q9 became Q2, Q3 became Q4), but there is no sheet for the endterm. So the ranking comes from that paper, the slides' practice problems, and what each deck stresses.

:::exam
**The seven {{T1}} topics, in the order to revise them tonight.**
1. **ACF of an MA(q) in symbols.** Multiply the shock lists and keep only the matching pairs. L02 slides 84–86 and 89–91.
2. **Stationary or invertible?** Write it in $B$ notation, then use the roots or the AR(2) triangle. L02 slides 39–40, L03 slide 60.
3. **Differencing and seasonal products.** Expand $(1-B)(1-B^{12})$ and show that $\nabla_{12}$ removes the season. L03 slides 8, 10, 17, 87 and 89.
4. **ψ- and π-weights** by matching coefficients. L05 slide 13.
5. **AR(1): mean, variance, ACF, forecasts and intervals.** L02 slides 71–72 and 79–80, L05 slides 10 and 24.
6. **ADL to ECM, and the half-life.** L08 slides 29–30 and 34.
7. **Forecast scores: MAE, RMSE, MAPE and Theil's $U_2$.** L05 slides 33 and 36.
:::

## L01 · Introduction and Stationarity

**About:** why ordered, dependent data need their own tools, and what "stationary" means.

**Must know**
- Three kinds of data. Cross-sectional: many units at one time. Time series: one unit over many times. Panel: many units over many times.
- The four functions: $\mu_t = E Y_t$, $\sigma_t^2 = \operatorname{Var} Y_t$, $\gamma_{t,s} = \operatorname{Cov}(Y_t, Y_s)$, $\rho_{t,s} = \gamma_{t,s}/(\sigma_t\sigma_s)$.
- **Weak stationarity:** a constant mean, a finite constant variance, and $\operatorname{Cov}(Y_t, Y_{t+k}) = \gamma_k$ depending only on the lag $k$. In this course, "stationary" means this.
- **Strict stationarity:** the joint distribution of any set of times is unchanged by a shift. Strict does not imply weak (Cauchy data have no variance). Weak does not imply strict. For Gaussian series, weak implies strict.
- **Random walk** $Y_t = e_1 + \dots + e_t$: $\operatorname{Var} Y_t = t\sigma^2$ and $\operatorname{Cov}(Y_t, Y_s) = \min(t,s)\,\sigma^2$, so it is not stationary.
- **Linear trend plus noise:** the mean $a + bt$ changes with $t$, so it is not stationary.
- **White noise and MA(1):** stationary.
- Non-stationarity has three main sources: trend, seasonality or cycles, and changing variance. The remedies are detrending or differencing, logs, and modelling the season.

**Likely questions**
- {{T2}} "Is this process stationary?" Answer with the four-step checklist: mean, variance, covariance, then whether the covariance depends on $t$ or only on the lag. Typical cases are a random walk, a trend plus noise, an MA, or a random-phase cosine. Slides 61–66.
- {{T4}} "Strict versus weak stationarity: give an example of each without the other." Slides 67–70.

**On this site:** [1.1](/01_1_why_time_series), [1.2](/01_2_four_functions), [1.3](/01_3_stationarity).

## L02 · Decomposition and the Basic Processes

**About:** splitting a series into parts. Then the basic models (MA, AR, ARMA) and how their ACF and PACF identify them.

**Must know: decomposition**
- Additive $Y = T + S + C + I$: the seasonal swing stays constant. Multiplicative $Y = T \cdot S \cdot C \cdot I$: the swing grows with the level. Taking logs turns multiplicative into additive.
- Ratio-to-moving-average recipe:
  1. Take a centred moving average.
  2. Divide by it (or subtract it).
  3. Average by season.
  4. Normalise so the indices average 1 (multiplicative) or sum to 0 (additive).

**Must know: the models**
- **MA(q):** always stationary. Variance $\sigma^2(1 + \theta_1^2 + \dots + \theta_q^2)$. The ACF cuts off after lag $q$.
- **MA(1):** $\rho_1 = \theta/(1+\theta^2)$, so $|\rho_1| \le 0.5$. $\theta$ and $1/\theta$ give the same ACF, so choose the invertible one, $|\theta| < 1$.
- **MA(2):** $\gamma_1 = \theta_1(1+\theta_2)\sigma^2$, $\gamma_2 = \theta_2\sigma^2$, and $\gamma_k = 0$ for $k > 2$.
- **AR(1)** $Y_t = c + \phi Y_{t-1} + e_t$:
  - stationary when $|\phi| < 1$
  - $\mu = c/(1-\phi)$, $\gamma_0 = \sigma^2/(1-\phi^2)$, $\rho_k = \phi^k$
  - the PACF is $\phi$ at lag 1, then 0
- **AR(2):**
  - stationary inside the triangle $\phi_1 + \phi_2 < 1$, $\phi_2 - \phi_1 < 1$, $|\phi_2| < 1$
  - $\rho_1 = \phi_1/(1-\phi_2)$, and $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ (Yule–Walker)
  - the PACF cuts off after lag 2, with $\alpha_2 = \phi_2$
- **Random walk:** the AR(1) with $\phi = 1$. Differencing it gives white noise.
- **PACF from the ACF:** $\alpha_1 = \rho_1$ and $\alpha_2 = (\rho_2 - \rho_1^2)/(1-\rho_1^2)$.
- **Sample ACF:** $r_k = \sum (y_t-\bar y)(y_{t+k}-\bar y) / \sum (y_t-\bar y)^2$, with band $\pm 1.96/\sqrt n$. Expect about 1 lag in 20 outside the band by chance.
- **Identification table:**
  - AR(p): the ACF tails off, the PACF cuts off after $p$.
  - MA(q): the ACF cuts off after $q$, the PACF tails off.
  - ARMA: both tail off.

**Likely questions**
- {{T1}} "Derive the ACF of MA(q)" with symbols, not numbers. Slides 84–86 and 89–91.
- {{T1}} "Is this AR or MA stationary, or invertible?" Use the triangle or the roots. Slides 39–40.
- {{T1}} "AR(1): find the mean, variance and ACF." Slides 71–72 and 79–80.
- {{T2}} "Compute $\alpha_2$ from given $\rho$'s." Slides 61–62.
- {{T2}} "Identify the model from this correlogram." Slides 69 and 95–96.
- {{T3}} "Derive the ACF of ARMA(1,1) or ARMA(2,2)." The midsem asked ARMA(2,2) for 10 of 30 marks, so expect a different model this time. ARMA(1,1) is on slide 92; the multiply-and-take-expectations method is on slide 83 (AR(2)).
- {{T3}} "Normalise these seasonal indices." Short arithmetic, but rarely in his style. Slides 15–17.

**On this site:**
- Decomposition: [2.1](/02_1_components), [2.2](/02_2_ratio_to_moving_average)
- MA: [3.2](/03_2_ma_processes)
- AR(1): [3.6](/03_6_ar1_random_walk)
- Triangle: [4.1](/04_1_backshift_roots)
- AR(2) and Yule–Walker: [4.2](/04_2_ar2_yule_walker)
- ARMA: [4.3](/04_3_arma_weights)
- ACF and PACF: [5.1](/05_1_sample_acf), [5.2](/05_2_pacf_identification)

:::note
**Site lessons the slides don't have:** Chapter 0 and lessons [3.1](/03_1_shock_bookkeeping), [3.3](/03_3_unrolling), [3.4](/03_4_future_news) and [3.5](/03_5_mean_variance_tricks). They are the step-by-step *methods* behind the L02 derivations. Open one only when a "show that" question has you stuck.
:::

## L03 · Non-Stationarity, Seasonality and SARIMA

**About:** removing trends and seasons by differencing, unit roots and how to test for them, and seasonal ARIMA.

**Must know: differencing**
- $B Y_t = Y_{t-1}$ and $\nabla = 1 - B$.
- Don't mix these two up:
  - $\nabla^d = (1-B)^d$ means difference $d$ times.
  - $\nabla_d = 1 - B^d$ means one difference at lag $d$.
- A polynomial trend of degree $k$ needs $k$ differences. The $k$th difference of $bt^k$ is $k!\,b$.
- Seasonality with period $s$ is removed by $\nabla_s$, which works on all three kinds of seasonality (deterministic, stationary, seasonal random walk).
- **ARIMA(p, d, q):** $\nabla^d Y_t$ is a stationary ARMA(p, q).
- **Over-differencing:** if the lag-1 ACF of the differenced series is near $-0.5$, you have differenced once too often.

**Must know: cycles, unit roots, tests**
- **AR(2) cycles:** the roots are complex when $\phi_1^2 + 4\phi_2 < 0$. The pseudo-period is $P = 2\pi / \arccos\!\big(\phi_1 / (2\sqrt{-\phi_2})\big)$. In the slide example, $(1.2, -0.7)$: $\cos\omega = 1.2/(2\sqrt{0.7}) = 0.717$, so $\omega = 0.771$ and $P = 2\pi/0.771 = 8.15$.
- **Unit root:** a $(1-B)$ factor in the AR polynomial. Then the variance grows like $t$, shocks are permanent, and regressions can be spurious.
- **ADF test:**
  - regression $\nabla Y_t = \alpha + \gamma Y_{t-1} + \sum \delta_i \nabla Y_{t-i} + e_t$
  - $H_0$: $\gamma = 0$ (unit root)
  - reject only if the $t$-ratio is below about $-2.86$ (with a constant) or $-3.41$ (with a trend). Do not use the usual $t$ table.
  - the test has low power near $\phi = 1$
- **Variance ratio:** $VR(q) = \operatorname{Var}(Y_t - Y_{t-q}) / \big(q\operatorname{Var}(Y_t - Y_{t-1})\big)$, which equals 1 for a random walk. Below 1 means mean reversion; above 1 means momentum.

**Must know: SARIMA**
- The model is $\Phi_P(B^s)\phi_p(B)\,(1-B^s)^D(1-B)^d Y_t = \Theta_Q(B^s)\theta_q(B)\,e_t$.
- Multiplying the regular and seasonal factors creates extra lags. For example, $\theta\Theta$ appears at lag 13, with no new parameter.
- **Airline model** SARIMA$(0,1,1)(0,1,1)_{12}$: $(1-B)(1-B^{12})Y_t = (1+\theta B)(1+\Theta B^{12})e_t$.
  - Fitted in R to log AirPassengers (slide estimates): $\hat\theta = -0.40$ and $\hat\Theta = -0.56$.
  - The ACF of the differenced series is non-zero only at lags 1, 11, 12 and 13. The values are $\rho_1 = \theta/(1+\theta^2)$, $\rho_{12} = \Theta/(1+\Theta^2)$, and $\rho_{11} = \rho_{13} = \rho_1\rho_{12}$.

**Likely questions**
- {{T1}} "How many differences, and at which lag, make this clean?" The midsem's Q4 asked this. Slides 8, 10 and 17.
- {{T1}} "Expand a seasonal product." Slides 87 and 89.
- {{T1}} "Find the roots: is it stationary, and what is the order of integration?" Slide 60.
- {{T2}} "Write down the airline model and its ACF." Slide 91.
- {{T2}} "Do one Dickey–Fuller test by hand." Compute the $t$-ratio and compare it with $-2.86$. Slide 67.
- {{T3}} "Compute the cycle length of an AR(2)." Slide 58.
- {{T3}} "Variance ratio by hand." Slide 73.
- {{T4}} "Why can't the ordinary $t$ table be used for a unit-root test?" Slide 66.

**On this site:** [6.1](/06_1_differencing_trends), [6.2](/06_2_unit_roots), [6.3](/06_3_unit_root_tests), [6.4](/06_4_cycles_seasonality), [6.5](/06_5_arima_sarima).

## L04 · Identification, Estimation, Diagnostics

**About:** choosing $p$ and $q$, estimating the parameters, then checking that the residuals are white noise.

**Must know: choosing the order**
- $\text{AIC} = n\ln\hat\sigma^2 + 2M$, $\text{SBC} = n\ln\hat\sigma^2 + M\ln n$, $\text{HQIC} = n\ln\hat\sigma^2 + 2M\ln\ln n$. Here $M$ is the number of parameters. Choose the minimum, always comparing on the same data.
- SBC penalises the most (once $n \ge 8$) and picks the true order as $n$ grows. AIC tends to overfit.

**Must know: estimation**
- **Yule–Walker** matches $r_k$ to $\rho_k$:
  - AR(1): $\hat\phi = r_1$ and $\hat\sigma^2 = (1-\hat\phi^2)\hat\gamma_0$
  - AR(2): solve $r_1 = \phi_1 + \phi_2 r_1$ and $r_2 = \phi_1 r_1 + \phi_2$
- **Method of moments for MA(1):** solve $r_1 = \theta/(1+\theta^2)$ and keep the invertible root. It only works when $|r_1| < 0.5$.
- **Conditional least squares for AR(1):** $\hat\phi = \sum Y_t Y_{t-1} / \sum Y_{t-1}^2$.
- **MLE:** best for large samples, but needs numerical optimisation. For $n \gtrsim 100$, all three methods agree closely.

**Must know: diagnostics**
- **Normality:** check the histogram and Q–Q plot. Jarque–Bera, $JB = \frac{n}{6}\big(S^2 + \frac{(K-3)^2}{4}\big) \sim \chi^2_2$.
- **Correlation tests:**
  - Box–Pierce: $Q = n\sum_{k=1}^h \hat\rho_k^2$
  - Ljung–Box: $Q_{LB} = n(n+2)\sum_{k=1}^h \hat\rho_k^2/(n-k)$
  - both are compared with $\chi^2_{h-p-q}$; prefer Ljung–Box in small samples
  - rejecting means the model is missing terms. Look at the residual ACF to see which lag.
- **Changing variance (heteroscedasticity):** look at the ACF of $\hat e_t^2$, or use White's or Breusch–Pagan's test (both $nR^2 \sim \chi^2_m$). The fix is ARCH/GARCH.

**Likely questions**
- {{T2}} "Compute AIC and SBC for these fits and choose one." Slide 13.
- {{T2}} "Yule–Walker estimates from given $r_1, r_2$." Slides 30–31.
- {{T2}} "Invert $r_1$ to get $\theta$ for an MA(1)." Slide 32.
- {{T2}} "Ljung–Box or Box–Pierce by hand: does the model pass?" Slide 62. Jarque–Bera works the same way: slide 55.
- {{T4}} "What does heteroscedasticity cost, and how do you detect it?" Slides 76–85.

**On this site:** [7.1](/07_1_information_criteria), [7.2](/07_2_estimation), [7.3](/07_3_diagnostics).

## L05 · Forecasting

**About:** the best forecast from an ARMA model and its error, how to score forecasts, and smoothing methods.

**Must know: ARMA forecasts**
- The best forecast (minimum MSE) is the conditional mean, $\hat Y_n(l) = E(Y_{n+l} \mid Y_n, Y_{n-1}, \dots)$.
- Recipe: future shocks become 0, past shocks become residuals, and future $Y$'s become their own forecasts.
- **AR(1):** $\hat Y_n(l) = \mu + \phi^l (Y_n - \mu)$.
- **MA(q):** the forecast equals $\mu$ beyond $q$ steps ahead.
- **Error:** $e_n(l) = \sum_{i=0}^{l-1}\psi_i a_{n+l-i}$, with variance $\sigma_a^2\sum_{i=0}^{l-1}\psi_i^2$.
- **95% interval:** $\hat Y_n(l) \pm 1.96\,\sigma_a\sqrt{\textstyle\sum_{i<l}\psi_i^2}$.
- As $l \to \infty$, the forecast tends to $\mu$ and the error variance to $\gamma_0$. ARMA forecasts are for the short term.

**Must know: scoring forecasts**
- ME and MPE measure bias. MSE, RMSE, MAE and MAPE measure size. MAPE breaks down when actual values are near 0.
- **Theil's $U_2$:** compares with the naive forecast $f_{t+1} = a_t$. Below 1 is better than naive; above 1 is worse.

**Must know: smoothing**
- **Simple moving average** over $k$ values: lags behind a trend by $(k-1)/2$.
- **Exponential smoothing:** $S_t = \alpha Y_t + (1-\alpha)S_{t-1}$, with weights $\alpha(1-\alpha)^j$.
  - As a forecast: $\hat Y_{t+1} = \hat Y_t + \alpha e_t$.
  - A small $\alpha$ gives a smoother result with a longer memory.
  - Choose $\alpha$ by minimising the one-step MSE.
- **Holt:**
  - level $s_t = \alpha y_t + (1-\alpha)(s_{t-1}+b_{t-1})$
  - trend $b_t = \beta(s_t - s_{t-1}) + (1-\beta)b_{t-1}$
  - forecast $s_t + h b_t$
- **Holt–Winters:** adds a seasonal factor (smoothing constant $\gamma$, period $L$). Additive when the swings are constant, multiplicative when they grow with the level.

**Likely questions**
- {{T1}} "Forecast an AR(1) or MA for 1, 2 and 3 steps, with 95% intervals." Slides 10, 14 and 24.
- {{T1}} "Compute the ψ-weights." Slide 13.
- {{T1}} "Compute MAE, RMSE, MAPE and $U_2$ from a small table." Slides 33 and 36.
- {{T2}} "Do one exponential smoothing or Holt update by hand." Slides 52 and 67.
- {{T3}} "Do one Holt–Winters update (additive or multiplicative)." Slides 74–75.

**On this site:** [8.1](/08_1_mmse_forecasts), [8.2](/08_2_accuracy_measures), [8.3](/08_3_exponential_smoothing), [8.4](/08_4_holt_winters). ψ-weights: [4.3](/04_3_arma_weights).

## L06 · Persistence and Long Memory

**About:** series where a shock lingers for a very long time. Fractional differencing (ARFIMA) and the Hurst exponent.

**Must know: memory**
- **Short memory (ARMA):** $\rho_k \sim C r^k$, geometric decay; the sum of $|\rho_k|$ is finite.
- **Long memory:** $\rho_k \sim C k^{2d-1}$, hyperbolic decay; $\sum|\rho_k| = \infty$ for $0 < d < 0.5$.
- The first few lags can't tell the two apart. Look at the tail of the ACF.

**Must know: ARFIMA**
- **Weights:**
  - $(1-B)^d = \sum \pi_j B^j$ with $\pi_0 = 1$ and $\pi_j = \pi_{j-1}\,\frac{j-1-d}{j}$
  - $(1-B)^{-d} = \sum \psi_j B^j$ with $\psi_0 = 1$ and $\psi_j = \psi_{j-1}\,\frac{j-1+d}{j}$
- **ARFIMA(0, d, 0):**
  - stationary for $d < 0.5$, invertible for $d > -0.5$
  - $\rho_1 = d/(1-d)$ and $\rho_k = \rho_{k-1}\,\frac{k-1+d}{k-d}$
- **Ranges of $d$:**
  - $d = 0$: ARMA
  - $0 < d < 0.5$: long memory
  - $-0.5 < d < 0$: anti-persistent
  - $d \ge 0.5$: non-stationary
  - $d = 1$: ARIMA
- The full model is $\phi(B)(1-B)^d Y_t = \theta(B)e_t$.

**Must know: estimating $d$**
- **Hurst exponent:** compute the rescaled range $R/S$ over blocks of length $n$. $H$ is the slope of $\log(R/S)$ against $\log n$.
  - $H = 0.5$: no memory. $H > 0.5$: persistent. $H < 0.5$: anti-persistent.
  - $H = d + \tfrac12$.
- **GPH:** regress $\log I(\lambda_k)$ on $\log\lambda_k$ for the lowest $m$ frequencies. Then $\hat d = -\hat b/2$. The result is sensitive to $m$.
- **Moment estimate:** $\hat d = \hat\rho_1/(1+\hat\rho_1)$, from $\rho_1 = d/(1-d)$.

**Likely questions**
- {{T2}} "Compute the first few $\pi_j$ or $\psi_j$ for $d = 0.4$." Slide 24.
- {{T2}} "Find $\rho_1, \rho_2$ of ARFIMA(0, d, 0)." Slide 27.
- {{T2}} "Convert between $H$ and $d$." Slide 45.
- {{T3}} "Do an R/S or GPH calculation by hand." Slides 43 and 62.
- {{T4}} "Is it long memory or AR(1)? Compare the tail of the ACF." Slides 7 and 30.

**On this site:** [9.1](/09_1_persistence), [9.2](/09_2_arfima), [9.3](/09_3_hurst), [9.4](/09_4_periodogram_gph).

## L07 · Multivariate Time Series

**About:** several series modelled together, using cross-covariance matrices, vector MA and VAR models.

**Must know: tools**
- **Matrix facts:** $|A| = \prod\lambda_i$ and $\operatorname{tr}A = \sum\lambda_i$. The eigenvalues of $\Phi$ decide stability.
- **Linear maps:** $\operatorname{Cov}(AX + b) = A\Sigma A'$.
- **Cross-covariance matrix:** $\Gamma(l) = E(Y_t-\mu)(Y_{t+l}-\mu)'$.
  - It is not symmetric, but $\Gamma(l) = \Gamma(-l)'$.
  - $\rho(l) = V^{-1/2}\Gamma(l)V^{-1/2}$.
  - $\rho_{ij}(l) \ne 0$ at a lag $l > 0$ means $y_i$ leads $y_j$. Non-zero values at both signs mean feedback.
  - Stationarity must hold jointly; each component being stationary is not enough.
- **Vector white noise:** $\Gamma(0) = \Sigma$ and $\Gamma(k) = 0$ for $k \ne 0$, including the cross terms.

**Must know: models**
- **VMA(1)** $Y_t = e_t - \Theta e_{t-1}$: $\Gamma(0) = \Sigma + \Theta\Sigma\Theta'$, $\Gamma(1) = -\Sigma\Theta'$, and zero beyond lag 1.
  - With a plus sign, $\Gamma(1) = +\Sigma\Theta'$.
  - Don't forget the $\Sigma$, and use $\Theta'$, not $\Theta$.
- **VAR(1)** $Y_t = \delta + \Phi Y_{t-1} + e_t$:
  - mean $\mu = (I-\Phi)^{-1}\delta$
  - stationary when all eigenvalues of $\Phi$ lie inside the unit circle
  - $\Gamma(0) = \Phi\Gamma(0)\Phi' + \Sigma$
  - cross-correlations decay geometrically (a VMA's cut off)
  - forecast $\hat Y_{T+h} = \mu + \Phi^h(Y_T - \mu)$
- **VAR(p):** the companion form turns it into a VAR(1).
- **Bivariate VAR(1):** each component on its own is an ARMA(2,1).

**Likely questions**
- {{T2}} "Is this VAR(1) stationary?" Find the eigenvalues, or the roots of $\det(I - \Phi z)$. Slides 24–25 and 71.
- {{T2}} "Mean and forecasts of a VAR(1)." Slides 89 and 97.
- {{T2}} "Find $\Gamma(0)$ and $\Gamma(1)$ of a VMA(1)." Slides 76–77 and 85.
- {{T3}} "Solve for $\Gamma(0)$ of a VAR(1) by hand." Slide 92.
- {{T4}} "Who leads whom, from a cross-correlation table?" Slide 47.

**On this site:** [10.1](/10_1_matrix_toolkit), [10.2](/10_2_cross_covariance), [10.3](/10_3_vma), [10.4](/10_4_var).

## L08 · Cointegration and Causality

**About:** I(1) series that move together, error correction models, cointegration tests and Granger causality.

**Must know: cointegration and the ECM**
- $I(0)$ means stationary. $I(1)$ means stationary after one difference.
- **Spurious regression:** regressing one random walk on another independent one gives "significant" results 67–88% of the time. The warning sign is $R^2 > DW$.
- **Cointegrated:** the series are $I(1)$, but some combination $\beta'Y_t$ is $I(0)$, because they share a stochastic trend. With rank $r$, there are $k - r$ common trends.
- **ECM:**
  - form $\nabla Y_t = \alpha(\beta X_{t-1} - Y_{t-1}) + \gamma\nabla X_t + \epsilon_t$
  - $\alpha$ is the speed of adjustment and $\gamma$ the short-run effect
  - from the ADL $Y_t = a_0 + a_1Y_{t-1} + b_0X_t + b_1X_{t-1} + \epsilon_t$: $\alpha = 1 - a_1$, $\beta = (b_0+b_1)/(1-a_1)$, $\gamma = b_0$
  - half-life $= \ln 0.5/\ln(1-\alpha)$

**Must know: tests**
- **Engle–Granger:**
  1. Run OLS in levels.
  2. Run ADF on the residuals.
  3. Use the EG critical value, about $-3.34$ at 5% for 2 variables, not DF's $-2.86$.

  $H_0$: no cointegration.
- **Johansen:** tests the rank $r$ (trace and max-eigenvalue statistics). It handles more than 2 variables.
- **CRDW:** the DW statistic of the levels regression, critical value about 0.39 at $T = 100$. Use it only as a quick screen.
- **ARDL bounds:** valid when the regressors mix $I(0)$ and $I(1)$.
- **Granger causality:** $X$ Granger-causes $Y$ if past $X$ improves the prediction of $Y$ beyond $Y$'s own past.
  - $F = \frac{(RSS_R - RSS_U)/p}{RSS_U/(T-2p-1)}$
  - test both directions to check for feedback
  - it means predictive causation, not structural causation
- **Haugh–Pierce:** pre-whiten each series, then $Q = T\sum_{k}\hat\rho^2(k) \sim \chi^2_K$ on the residual cross-correlations.

**Likely questions**
- {{T1}} "Turn this ADL into an ECM: find $\alpha, \beta, \gamma$ and the half-life." Slides 29–30 and 34.
- {{T2}} "Engle–Granger with a given $t$-ratio: cointegrated or not?" The trap is the critical value. Slide 47.
- {{T2}} "Granger F-test from two RSS values." Slide 68.
- {{T3}} "Johansen trace test: find the rank." Slide 50.
- {{T4}} "Why is this regression spurious?" and "When would you use CRDW or the ARDL bounds test?" Slides 6–11 and 52–56.

**On this site:** [11.1](/11_1_spurious_cointegration), [11.2](/11_2_ecm), [11.3](/11_3_cointegration_tests), [11.4](/11_4_granger_causality).

:::key
**The professor's slides are the syllabus. This site is for when you get stuck and for practice.** After the eight decks, do [Endterm Tomorrow](/p6_predicted_endterm) (the midsem solved plus predicted questions). Then use the [Formula Sheet](/p5_formula_sheet) as your last pass.
:::
