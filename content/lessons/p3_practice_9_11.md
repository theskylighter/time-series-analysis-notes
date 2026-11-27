**Mixed practice for Chapters 9–11: long memory, ARFIMA, Hurst and GPH; covariance matrices, VMA and VAR; spurious regression, cointegration, the ECM, cointegration tests and Granger causality.** Try each question before opening the answer. Every answer names the lesson to revisit.

Throughout, $e_t$ is white noise and $\Gamma(l) = E[(Y_t - \mu)(Y_{t+l} - \mu)']$ as in the slides.

## A. Short answers

:::q A1 · State the mathematical definition of long memory. For which values of $d$ is ARFIMA(0, $d$, 0) stationary and long-memory?
:::ans
Long memory: $\sum_k\rho_k = \infty$ (short memory: $\sum_k|\rho_k| < \infty$). For ARFIMA, $\rho_k \sim Ck^{2d-1}$, a $p$-series with $p = 1 - 2d$, which diverges iff $d \ge 0$; stationarity needs $d < 0.5$. So long memory and stationary iff $0 < d < 0.5$. See [Short Memory vs Long Memory](/09_1_persistence).
:::
:::

:::q A2 · A series has Hurst exponent $H = 0.3$. Find $d$ and describe the series.
:::ans
$d = H - 0.5 = -0.2$. Anti-persistent: small negative correlations at all lags, so high values tend to be followed by low ones (mean reversion). See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q A3 · An analyst computes $H = 0.98$ on stock **price levels** and claims strong momentum. What is wrong?
:::ans
Prices are I(1). R/S on the levels of a random walk gives $H$ near 1 regardless of any memory in returns. Compute $H$ on returns (or $|r_t|$ for volatility). See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q A4 · Can $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ be the covariance matrix $\Gamma(0)$ of a stationary bivariate process?
:::ans
No. It is symmetric, but its determinant is $1 - 4 = -3 < 0$, so it has a negative eigenvalue ($-1$), and $\text{Var}(X_1 - X_2) = 1 + 1 - 4 = -2$ would be negative. A covariance matrix must be positive semi-definite. See [Covariance Matrices and Eigenvalues](/10_1_matrix_toolkit).
:::
:::

:::q A5 · Is componentwise white noise always vector white noise? Give an example.
:::ans
No. $Y_t = (u_t, u_{t-1})'$ with $u_t \sim WN(0,1)$: each component is white noise, but $\gamma_{12}(1) = \text{Cov}(u_t, u_t) = 1 \ne 0$. See [Cross-Covariance and Vector White Noise](/10_2_cross_covariance).
:::
:::

:::q A6 · Four interest rates are driven by a single common stochastic trend. What is the cointegration rank? What if there were two common trends?
:::ans
Common trends $= k - r$. One trend: $r = 4 - 1 = 3$. Two trends: $r = 2$. See [Spurious Regression and Cointegration](/11_1_spurious_cointegration).
:::
:::

:::q A7 · A regression of one price index on another gives $R^2 = 0.62$ and $DW = 0.08$. What do you suspect, and what would you check?
:::ans
A spurious regression: $R^2 > DW$ and $DW$ near 0, so the residuals behave like a random walk. Check that both series are I(1) and test the residuals for a unit root with Engle–Granger critical values. If there is no cointegration, model the differences. See [Spurious Regression and Cointegration](/11_1_spurious_cointegration).
:::
:::

:::q A8 · State the null hypothesis of the Engle–Granger test and explain why the ordinary Dickey–Fuller critical values cannot be used.
:::ans
$H_0$: no cointegration (the residuals have a unit root). OLS chooses the residuals to have minimum variance, so they look as stationary as possible and the ADF statistic is pushed toward rejection. The EG critical values are more negative ($-3.34$ at 5% for two variables, versus DF's $-2.86$). See [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

## B. MCQ

:::q B1 · An ARFIMA(0, $d$, 0) with $d = 0.6$ is
(a) stationary with long memory (b) non-stationary but mean-reverting (c) a unit-root process (d) anti-persistent
:::ans
**(b)**. For $0.5 \le d < 1$ the variance is infinite (not stationary), but shocks still die out eventually (mean-reverting). $d = 1$ would be a unit root. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q B2 · A GPH regression of $\log I(\lambda_k)$ on $\log\lambda_k$ gives slope $-0.5$. The estimate of $d$ is
(a) $-0.5$ (b) $0.5$ (c) $0.25$ (d) $1$
:::ans
**(c)**. Near frequency 0, $\log f(\lambda) \approx \log c - 2d\log\lambda$, so $\hat d = -\hat b/2 = 0.25$ (and $H = 0.75$). See [The Periodogram and the GPH Estimator](/09_4_periodogram_gph).
:::
:::

:::q B3 · For a stationary vector process, $\Gamma(-1)$ equals
(a) $\Gamma(1)$ (b) $\Gamma(1)'$ (c) $-\Gamma(1)$ (d) $\Gamma(1)^{-1}$
:::ans
**(b)**. $\gamma_{ij}(-l) = \gamma_{ji}(l)$ by renaming the time index and using stationarity, so $\Gamma(-l) = \Gamma(l)'$. See [Cross-Covariance and Vector White Noise](/10_2_cross_covariance).
:::
:::

:::q B4 · The VAR(1) with $\Phi = \begin{pmatrix} 1 & 0.3 \\ 0 & 0.5 \end{pmatrix}$ is
(a) stationary because $0.3 < 1$ (b) stationary because the trace is below 2 (c) not stationary: it has a unit root (d) explosive
:::ans
**(c)**. $\Phi$ is triangular, so its eigenvalues are $1$ and $0.5$. An eigenvalue on the unit circle means shocks in that direction never fade. See [Vector Autoregression (VAR)](/10_4_var).
:::
:::

:::q B5 · In a Johansen analysis of $k$ series, $\text{rank}(\Pi) = k$ means
(a) no cointegration (b) $k$ common trends (c) the series are already stationary in levels (d) the test failed
:::ans
**(c)**. Full rank means $\Pi$ is invertible, so $Y_{t-1} = \Pi^{-1}(\nabla Y_t - \cdots)$ is a combination of I(0) terms: the levels are stationary. Rank 0 means no cointegration. See [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q B6 · Rejecting "$X$ does not Granger-cause $Y$" shows that
(a) $X$ causes $Y$ (b) past $X$ improves forecasts of $Y$ (c) $Y$ does not cause $X$ (d) $X$ and $Y$ are cointegrated
:::ans
**(b)**. Granger causality is predictive precedence only; a third variable or anticipation can produce it. It says nothing about the reverse direction or about cointegration. See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q B7 · The cross-correlations of a VMA(2) process
(a) decay geometrically (b) cut off after lag 2 (c) are zero at lag 0 (d) are symmetric in the lag
:::ans
**(b)**. $Y_t$ and $Y_{t+l}$ share no shocks once $|l| > 2$, so $\Gamma(l) = 0$. Geometric decay is the VAR signature. See [Vector MA Processes](/10_3_vma).
:::
:::

## C. Derivations

:::q C1 · For ARFIMA(0, $d$, 0), $\rho_k = \frac{\Gamma(1-d)\Gamma(k+d)}{\Gamma(d)\Gamma(k-d+1)}$. Show that $\rho_1 = \frac{d}{1-d}$ and that $\rho_k = \rho_{k-1}\frac{k-1+d}{k-d}$.
:::ans
**$\rho_1$:** put $k = 1$: $\rho_1 = \frac{\Gamma(1-d)\Gamma(1+d)}{\Gamma(d)\Gamma(2-d)}$. Use $\Gamma(x+1) = x\Gamma(x)$: $\Gamma(1+d) = d\Gamma(d)$ and $\Gamma(2-d) = (1-d)\Gamma(1-d)$. Everything cancels except $\frac{d}{1-d}$.

**Recursion:** divide $\rho_k$ by $\rho_{k-1}$; the $\Gamma(1-d)/\Gamma(d)$ factor cancels, leaving $\frac{\Gamma(k+d)}{\Gamma(k-1+d)}\cdot\frac{\Gamma(k-d)}{\Gamma(k-d+1)} = (k-1+d)\cdot\frac{1}{k-d}$, again by $\Gamma(x+1) = x\Gamma(x)$. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q C2 · For $Y_t = e_t + \Theta e_{t-1}$ with $e_t \sim WN(0,\Sigma)$, show that $\Gamma(0) = \Sigma + \Theta\Sigma\Theta'$, $\Gamma(1) = \Sigma\Theta'$ and $\Gamma(l) = 0$ for $|l| \ge 2$.
:::ans
$\Gamma(0) = E[(e_t + \Theta e_{t-1})(e_t' + e_{t-1}'\Theta')]$. The cross terms $E[e_te_{t-1}']$ and $E[e_{t-1}e_t']$ are zero (different times), leaving $\Sigma + \Theta\Sigma\Theta'$. $\Gamma(1) = E[(e_t + \Theta e_{t-1})(e_{t+1}' + e_t'\Theta')]$: the only same-time pair is $e_t$ with $e_t'\Theta'$, giving $\Sigma\Theta'$. For $|l| \ge 2$ the two values share no shock, so every term vanishes. See [Vector MA Processes](/10_3_vma).
:::
:::

:::q C3 · For the VAR(1) $Y_t = \Phi Y_{t-1} + e_t$, show (a) that it is stationary iff all eigenvalues of $\Phi$ lie inside the unit circle, and (b) that $\Gamma(0) = \Phi\Gamma(0)\Phi' + \Sigma$.
:::ans
**(a)** Unroll: $Y_t = \sum_{j=0}^{n-1}\Phi^je_{t-j} + \Phi^nY_{t-n}$. The remainder must vanish. With $\Phi = Q\Lambda Q^{-1}$, $\Phi^n = Q\Lambda^nQ^{-1} \to 0$ iff every $|\lambda_i| < 1$. Equivalently, $\det(I - \Phi z) = 0$ iff $1/z$ is an eigenvalue, so the roots lie outside the unit circle.

**(b)** $Y_{t-1}$ contains only shocks before $t$, so $\text{Cov}(Y_{t-1}, e_t) = 0$. Then $\text{Var}(Y_t) = \Phi\,\text{Var}(Y_{t-1})\Phi' + \Sigma$ by $\text{Cov}(AX) = A\Sigma A'$, and stationarity sets $\text{Var}(Y_t) = \text{Var}(Y_{t-1}) = \Gamma(0)$. See [Vector Autoregression (VAR)](/10_4_var).
:::
:::

:::q C4 · Rewrite $Y_t = c + a_1Y_{t-1} + b_0X_t + b_1X_{t-1} + \epsilon_t$ as an error correction model. Interpret each term and derive the half-life of a disequilibrium.
:::ans
Subtract $Y_{t-1}$; add and subtract $b_0X_{t-1}$; factor $(1 - a_1)$:

$$\nabla Y_t = b_0\nabla X_t - (1 - a_1)\Big[Y_{t-1} - \frac{c}{1-a_1} - \theta X_{t-1}\Big] + \epsilon_t, \quad \theta = \frac{b_0 + b_1}{1 - a_1}.$$

$\alpha = 1 - a_1$ is the speed of adjustment, $\theta$ the long-run multiplier, $b_0$ the short-run effect. With $\nabla X = 0$ the gap obeys $g_t = (1 - \alpha)g_{t-1}$, so it halves after $h = \frac{\ln 0.5}{\ln(1-\alpha)}$ periods. See [The Error Correction Model](/11_2_ecm).
:::
:::

:::q C5 · $x_t$ and $y_t$ are independent random walks. Show that $y_t - \beta x_t$ is a random walk for every $\beta$, and explain what this implies for the OLS regression of $y$ on $x$.
:::ans
$x_t = \sum_{s\le t}v_s$ and $y_t = \sum_{s\le t}u_s$, so $y_t - \beta x_t = \sum_{s\le t}(u_s - \beta v_s)$: a running sum of i.i.d. shocks with variance $\sigma_u^2 + \beta^2\sigma_v^2$, i.e. a random walk. No $\beta$ makes the error stationary, so the OLS assumptions fail, standard errors are far too small, the $t$-statistic grows like $\sqrt T$ and $R^2$ stays random: spurious regression. See [Spurious Regression and Cointegration](/11_1_spurious_cointegration).
:::
:::

## D. Numericals

:::q D1 · ARFIMA(0, 0.25, 0). Find (a) $\psi_1, \psi_2, \psi_3$; (b) $\pi_1, \pi_2, \pi_3$; (c) $\rho_1, \rho_2$; (d) $H$ and the decay rate of $\rho_k$.
:::ans
(a) $\psi_j = \psi_{j-1}\frac{j-1+d}{j}$: $0.25$, $0.25 \cdot \frac{1.25}{2} = 0.15625$, $0.15625 \cdot \frac{2.25}{3} = 0.1172$.
(b) $\pi_j = \pi_{j-1}\frac{j-1-d}{j}$: $-0.25$, $-0.25 \cdot \frac{0.75}{2} = -0.09375$, $-0.09375 \cdot \frac{1.75}{3} = -0.0547$.
(c) $\rho_1 = \frac{0.25}{0.75} = 0.333$, $\rho_2 = 0.333 \cdot \frac{1.25}{1.75} = 0.238$.
(d) $H = d + 0.5 = 0.75$; $\rho_k \sim Ck^{2d-1} = Ck^{-0.5}$: long memory. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q D2 · R/S analysis gives the points $(\ln n, \ln R/S) = (3, 1.1), (4, 1.5), (5, 1.9), (6, 2.3)$. Estimate $H$ and $d$ and classify the series.
:::ans
The points lie on a line of slope $0.4/1 = 0.4$, so $\hat H = 0.4$ and $\hat d = -0.1$. $H < 0.5$: anti-persistent (mean-reverting). See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q D3 · GPH with $m = 36$ gives slope $\hat b = -0.6$. Find $\hat d$, $\hat H$, the standard error and a 95% interval. Is long memory significant?
:::ans
$\hat d = 0.3$, $\hat H = 0.8$. s.e. $= \pi/\sqrt{24m} = \pi/\sqrt{864} = 0.107$. 95% CI: $0.3 \pm 1.96(0.107) = (0.09, 0.51)$. It excludes 0, so long memory is significant. See [The Periodogram and the GPH Estimator](/09_4_periodogram_gph).
:::
:::

:::q D4 · VMA(1) $Y_t = e_t + \Theta e_{t-1}$ with $\Theta = \begin{pmatrix} 0.5 & 0 \\ 0.2 & 0.4 \end{pmatrix}$, $\Sigma = I$. Find $\Gamma(0)$, $\Gamma(1)$, $\rho(1)$, and say which series leads. Is it invertible?
:::ans
$\Gamma(0) = I + \Theta\Theta' = \begin{pmatrix} 1.25 & 0.10 \\ 0.10 & 1.20 \end{pmatrix}$. $\Gamma(1) = \Theta' = \begin{pmatrix} 0.5 & 0.2 \\ 0 & 0.4 \end{pmatrix}$. Dividing by $\sqrt{\gamma_{ii}(0)\gamma_{jj}(0)}$: $\rho(1) = \begin{pmatrix} 0.400 & 0.163 \\ 0 & 0.333 \end{pmatrix}$. $\rho_{12}(1) = 0.163 \ne 0$ while $\rho_{21}(1) = 0$: $y_1$ leads $y_2$ ($e_{1,t-1}$ enters $y_{2t}$). Eigenvalues of the triangular $\Theta$ are $0.5$ and $0.4$: invertible. See [Vector MA Processes](/10_3_vma).
:::
:::

:::q D5 · VAR(1) with $\delta = (1, 1)'$, $\Phi = \begin{pmatrix} 0.4 & 0.1 \\ 0.2 & 0.3 \end{pmatrix}$, $\Sigma = I$. (a) Check stationarity. (b) Find $\mu$. (c) Set up and solve $\Gamma(0) = \Phi\Gamma(0)\Phi' + I$. (d) With $Y_T = (3, 1)'$, find $\hat Y_{T+1}$ and $\text{MSE}(2)$.
:::ans
(a) $\text{tr}\Phi = 0.7$, $|\Phi| = 0.12 - 0.02 = 0.1$: $\lambda^2 - 0.7\lambda + 0.1 = 0$ gives $\lambda = 0.5, 0.2$. Inside the unit circle: stationary.
(b) $I - \Phi = \begin{pmatrix} 0.6 & -0.1 \\ -0.2 & 0.7 \end{pmatrix}$, determinant $0.4$, inverse $\begin{pmatrix} 1.75 & 0.25 \\ 0.5 & 1.5 \end{pmatrix}$, so $\mu = (2, 2)'$.
(c) With $\Gamma(0) = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$: $a = 0.16a + 0.08b + 0.01c + 1$; $b = 0.08a + 0.14b + 0.03c$; $c = 0.04a + 0.12b + 0.09c + 1$. Solving: $a = 1.219$, $b = 0.154$, $c = 1.173$.
(d) $\hat Y_{T+1} = \mu + \Phi(1, -1)' = (2.3, 1.9)'$. $\text{MSE}(2) = I + \Phi\Phi' = \begin{pmatrix} 1.17 & 0.11 \\ 0.11 & 1.13 \end{pmatrix}$. See [Vector Autoregression (VAR)](/10_4_var).
:::
:::

:::q D6 · Johansen with $T = 150$, $k = 3$, $\hat\lambda = (0.20, 0.06, 0.02)$. Compute the trace statistics for $r = 0, 1, 2$ and $\lambda_{\max}(0)$. With 5% trace critical values $29.8, 15.5, 3.8$, find $\hat r$.
:::ans
$-\ln 0.80 = 0.2231$, $-\ln 0.94 = 0.0619$, $-\ln 0.98 = 0.0202$. Trace: $r = 0$: $150(0.3052) = 45.78$; $r = 1$: $150(0.0821) = 12.31$; $r = 2$: $3.03$. $\lambda_{\max}(0) = 150(0.2231) = 33.47$. Reject $r = 0$ ($45.78 > 29.8$); do not reject $r \le 1$ ($12.31 < 15.5$): $\hat r = 1$, two common trends. See [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q D7 · Granger test with $T = 80$ usable observations, $p = 2$, $RSS_R = 64$, $RSS_U = 56$. Decide at 5% ($F_{2,75} = 3.12$). Also give the Wald statistic.
:::ans
$F = \frac{(64 - 56)/2}{56/(80 - 5)} = \frac{4}{0.7467} = 5.36 > 3.12$: reject; $X$ Granger-causes $Y$ ($p \approx 0.007$). $W = 80 \times 8/56 = 11.43 > \chi^2_{2,0.95} = 5.99$. See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q D8 · An ECM is $\nabla Y_t = 0.01 + 0.5\,\nabla X_t - 0.2\,\hat u_{t-1}$ with $\hat u = Y - a - bX$. Currently $\hat u_t = 0.15$ and $\nabla X_{t+1} = 0.04$ is expected. Predict $\nabla Y_{t+1}$, interpret, and give the half-life of a disequilibrium.
:::ans
$0.01 + 0.5(0.04) - 0.2(0.15) = 0.01 + 0.02 - 0.03 = 0.00$. $Y$ is above equilibrium, so the correction ($-0.03$) cancels the short-run push from $X$ and the drift. Half-life $= \ln 0.5/\ln 0.8 = 3.1$ periods. See [The Error Correction Model](/11_2_ecm).
:::
:::

:::q D9 · Haugh–Pierce with $T = 100$: prewhitened cross-correlations at lags 1–4 are $0.25, 0.15, 0.05, 0.05$. Test at 5% ($\chi^2_{4,0.95} = 9.49$).
:::ans
$Q = 100(0.0625 + 0.0225 + 0.0025 + 0.0025) = 9.0 < 9.49$. Do not reject: no significant evidence of causality at 5%, although lag 1 alone ($100 \times 0.0625 = 6.25$) is suggestive. See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q D10 · An MA(1) has $\rho_1 = 0.4$ and $n = 50$. Find the effective sample size of the mean. Why is this far worse under long memory?
:::ans
$\text{Var}(\bar y) = \frac{\sigma^2}{n}\big[1 + 2(1 - \tfrac{1}{50})(0.4)\big] = \frac{\sigma^2}{n}(1.784)$, so $n_{\text{eff}} = 50/1.784 = 28.0$. Under long memory $\sum_{k<n}\rho_k$ grows like $n^{2d}$, so $\text{Var}(\bar y) \sim n^{2d-1}$, much slower than $1/n$: averages stay noisy however long the sample. See [Short Memory vs Long Memory](/09_1_persistence).
:::
:::

## E. Explain the procedure

:::q E1 · Explain how to build an error correction model for two series by the Engle–Granger method. (10 marks)
:::ans
Outline: (1) ADF on levels and differences to show both are I(1). (2) OLS levels regression $Y_t = a + bX_t + u_t$; save $\hat u_t$. (3) ADF on $\hat u_t$ with EG critical values ($-3.34$ at 5% for two variables); reject = cointegrated. (4) OLS on $\nabla Y_t = \mu + \gamma\nabla X_t + \alpha'\hat u_{t-1} + \text{lags} + \epsilon_t$. Justify OLS: all terms I(0), $\hat b$ super-consistent. Interpret $b$ (long run), $\gamma$ (short run), $\alpha' < 0$ (speed). Mention the consumption–income warning: high $R^2$ in levels is not cointegration. See [The Error Correction Model](/11_2_ecm) and [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q E2 · Describe the Johansen procedure for determining the cointegration rank of $k$ series.
:::ans
Write the VAR in VECM form $\nabla Y_t = \Pi Y_{t-1} + \sum\Gamma_i\nabla Y_{t-i} + \mu + e_t$, $\Pi = \alpha\beta'$. Explain why $\text{rank}(\Pi) = r$ (the equation balances only if $\Pi Y_{t-1}$ is I(0)). Obtain ordered eigenvalues $\hat\lambda_1 > \cdots > \hat\lambda_k$. Compute trace $-T\sum_{i>r}\ln(1 - \hat\lambda_i)$ or max-eig $-T\ln(1 - \hat\lambda_{r+1})$; test $r = 0, \le 1, \dots$ against non-standard critical values (depending on deterministic terms); $\hat r$ = first non-rejection. Interpret: $r$ cointegrating vectors, $k - r$ common trends; rank 0 = VAR in differences, rank $k$ = stationary. See [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q E3 · Explain how the GPH estimator of $d$ works and the bandwidth trade-off.
:::ans
Near frequency 0 the ARFIMA spectrum behaves like $c\lambda^{-2d}$, so $\log f(\lambda) \approx \log c - 2d\log\lambda$. Compute the periodogram at the lowest $m$ Fourier frequencies $\lambda_k = 2\pi k/T$ (often $m = \lfloor\sqrt T\rfloor$), regress $\log I(\lambda_k)$ on $\log\lambda_k$, and set $\hat d = -\hat b/2$ with s.e. $\approx \pi/\sqrt{24m}$. Small $m$: few, noisy points (high variance). Large $m$: higher frequencies where the AR/MA part bends the spectrum (bias). Report several $m$. Then fractionally difference by $\hat d$ and fit an ARMA. See [The Periodogram and the GPH Estimator](/09_4_periodogram_gph).
:::
:::

:::q E4 · Explain the Haugh–Pierce test and Hsiao's FPE procedure for causality. Why is prewhitening needed?
:::ans
**Haugh–Pierce:** fit a univariate ARIMA to each series, take residuals $\hat u$ (from $X$) and $\hat v$ (from $Y$), compute their cross-correlations at lags $1..K$, form $Q = T\sum\hat\rho^2(k) \sim \chi^2_K$ under no causality. Prewhitening is needed because own autocorrelation inflates the variance of sample cross-correlations above $1/T$, creating spurious spikes. **Hsiao:** choose own lags $m^*$ minimising $\text{FPE} = \frac{T+k}{T-k}\frac{RSS}{T}$, then add lags of $X$ and choose $n^*$; if $\text{FPE}(m^*, n^*) < \text{FPE}(m^*)$, $X$ Granger-causes $Y$. Its advantage is systematic lag selection. See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q E5 · Describe R/S analysis for estimating the Hurst exponent.
:::ans
For a block of length $n$: subtract the mean, form running sums $Z_t$ (they end at 0, a check), take the range $R = \max Z - \min Z$, divide by the standard deviation $S$. Repeat over many blocks and block sizes, average $R/S$ per size, and regress $\log(R/S)$ on $\log n$: the slope is $\hat H$. $H = 0.5$: no memory; $H > 0.5$: persistent; $H < 0.5$: anti-persistent; $d = H - 0.5$. Apply to returns, not price levels; classical R/S is biased upward in small samples. See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::
