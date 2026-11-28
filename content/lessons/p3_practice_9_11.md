**Mixed practice for Chapters 9–11: long memory, ARFIMA, Hurst and GPH; covariance matrices, VMA and VAR; spurious regression, cointegration, the ECM, cointegration tests and Granger causality.** Try each question before opening the answer. Every answer names the lesson to revisit.

Throughout, $e_t$ is white noise and $\Gamma(l) = E[(Y_t - \mu)(Y_{t+l} - \mu)']$ as in the slides.

## A. Short answers

:::q A1 · State the mathematical definition of long memory. For which values of $d$ is ARFIMA(0, $d$, 0) stationary and long-memory?
:::ans
**Step 1. Definition.** Long memory: the autocorrelations are not summable, $\sum_k\rho_k = \infty$. (Short memory: $\sum_k|\rho_k| < \infty$.)

**Step 2. ARFIMA's ACF.** $\rho_k \sim Ck^{2d-1}$. The sum $\sum_k k^{2d-1}$ is a $p$-series with $p = 1 - 2d$, which diverges when $p \le 1$, that is when $d \ge 0$ (and for $d > 0$ the terms are positive).

**Step 3. Stationarity** needs $d < 0.5$ (otherwise the variance is infinite).

**Answer:** long memory **and** stationary exactly when $\boxed{0 < d < 0.5}$. See [Short Memory vs Long Memory](/09_1_persistence).
:::
:::

:::q A2 · A series has Hurst exponent $H = 0.3$. Find $d$ and describe the series.
:::ans
**Step 1. Link:** $d = H - 0.5 = 0.3 - 0.5 = -0.2$.

**Step 2. Sign of $d$:** negative, so the autocorrelations are small and negative at all lags.

**Answer:** $\boxed{d = -0.2}$: **anti-persistent**. High values tend to be followed by low ones (mean reversion). See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q A3 · An analyst computes $H = 0.98$ on stock **price levels** and claims strong momentum. What is wrong?
:::ans
Prices are I(1). R/S on the levels of a random walk gives $H$ near 1 regardless of any memory in returns. Compute $H$ on returns (or $|r_t|$ for volatility). See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q A4 · Can $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ be the covariance matrix $\Gamma(0)$ of a stationary bivariate process?
:::ans
**Step 1. Symmetric?** Yes ($\gamma_{12} = \gamma_{21} = 2$).

**Step 2. Positive semi-definite?** Determinant $= 1(1) - 2(2) = -3 < 0$. Eigenvalues solve $\lambda^2 - 2\lambda - 3 = 0$: $\lambda = 3$ and $-1$. A negative eigenvalue fails.

**Step 3. A concrete contradiction:** $\text{Var}(X_1 - X_2) = 1 + 1 - 2(2) = -2$, a negative variance.

**Answer:** **no**: a covariance matrix must be positive semi-definite. See [Covariance Matrices and Eigenvalues](/10_1_matrix_toolkit).
:::
:::

:::q A5 · Is componentwise white noise always vector white noise? Give an example.
:::ans
**Step 1. Example.** Let $u_t \sim WN(0,1)$ and $Y_t = (u_t, u_{t-1})'$.

**Step 2. Each component on its own** is white noise (just $u$ shifted).

**Step 3. Cross-covariance at lag 1:** $\gamma_{12}(1) = \text{Cov}(y_{1t}, y_{2,t+1}) = \text{Cov}(u_t, u_t) = 1 \ne 0$.

**Answer:** **no**: vector white noise also needs zero cross-covariances at every non-zero lag. See [Cross-Covariance and Vector White Noise](/10_2_cross_covariance).
:::
:::

:::q A6 · Four interest rates are driven by a single common stochastic trend. What is the cointegration rank? What if there were two common trends?
:::ans
**Step 1. Rule:** number of common trends $= k - r$, so $r = k - (\text{trends})$.

**Step 2. One trend:** $r = 4 - 1 = 3$.

**Step 3. Two trends:** $r = 4 - 2 = 2$.

**Answer:** $\boxed{r = 3}$ with one common trend; $\boxed{r = 2}$ with two. See [Spurious Regression and Cointegration](/11_1_spurious_cointegration).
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
**Step 1. Stationarity range:** ARFIMA is stationary only for $d < 0.5$. Here $d = 0.6$, so the variance is infinite: **not stationary**.

**Step 2. Mean reversion:** for $d < 1$ the ψ-weights still shrink to zero, so shocks die out eventually. ($d = 1$ would be a unit root.)

**Answer:** **(b)**, non-stationary but mean-reverting. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q B2 · A GPH regression of $\log I(\lambda_k)$ on $\log\lambda_k$ gives slope $-0.5$. The estimate of $d$ is
(a) $-0.5$ (b) $0.5$ (c) $0.25$ (d) $1$
:::ans
**Step 1. GPH model:** near frequency 0, $\log f(\lambda) \approx \log c - 2d\log\lambda$, so the slope is $b = -2d$.

**Step 2. Solve:** $\hat d = -\hat b/2 = -(-0.5)/2 = 0.25$ (and $H = 0.75$).

**Answer:** **(c)** $0.25$. See [The Periodogram and the GPH Estimator](/09_4_periodogram_gph).
:::
:::

:::q B3 · For a stationary vector process, $\Gamma(-1)$ equals
(a) $\Gamma(1)$ (b) $\Gamma(1)'$ (c) $-\Gamma(1)$ (d) $\Gamma(1)^{-1}$
:::ans
**Step 1. Entry by entry:** $\gamma_{ij}(-l) = \text{Cov}(y_{it}, y_{j,t-l})$. Shift time by $l$ (stationarity): $= \text{Cov}(y_{i,t+l}, y_{jt}) = \gamma_{ji}(l)$.

**Step 2. As a matrix:** swapping $i$ and $j$ is the transpose, so $\Gamma(-l) = \Gamma(l)'$.

**Answer:** **(b)** $\Gamma(1)'$. See [Cross-Covariance and Vector White Noise](/10_2_cross_covariance).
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
**Step 1.** Full rank means $\Pi$ is invertible.

**Step 2.** In the VECM $\nabla Y_t = \Pi Y_{t-1} + \cdots$, solve for the level: $Y_{t-1} = \Pi^{-1}(\nabla Y_t - \cdots)$, a combination of I(0) terms. So the levels are stationary.

**Answer:** **(c)**: the series are already stationary in levels. (Rank 0 would mean no cointegration.) See [Testing for Cointegration](/11_3_cointegration_tests).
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
**Step 1.** A VMA(2) value $Y_t = e_t + \Theta_1e_{t-1} + \Theta_2e_{t-2}$ contains only the shocks dated $t, t-1, t-2$.

**Step 2.** $Y_t$ and $Y_{t+l}$ share a shock only if $|l| \le 2$; otherwise every pair is at different times, so $\Gamma(l) = 0$.

**Answer:** **(b)**, they cut off after lag 2. Geometric decay is the VAR signature. See [Vector MA Processes](/10_3_vma).
:::
:::

## C. Derivations

:::q C1 · For ARFIMA(0, $d$, 0), $\rho_k = \frac{\Gamma(1-d)\Gamma(k+d)}{\Gamma(d)\Gamma(k-d+1)}$. Show that $\rho_1 = \frac{d}{1-d}$ and that $\rho_k = \rho_{k-1}\frac{k-1+d}{k-d}$.
:::ans
**Tool:** $\Gamma(x + 1) = x\,\Gamma(x)$.

**Step 1. Put $k = 1$:** $\rho_1 = \dfrac{\Gamma(1-d)\,\Gamma(1+d)}{\Gamma(d)\,\Gamma(2-d)}$.

**Step 2. Rewrite two factors:** $\Gamma(1 + d) = d\,\Gamma(d)$ and $\Gamma(2 - d) = (1 - d)\,\Gamma(1 - d)$.

**Step 3. Cancel:**
$$\rho_1 = \frac{\Gamma(1-d)\cdot d\,\Gamma(d)}{\Gamma(d)\cdot(1-d)\,\Gamma(1-d)} = \frac{d}{1-d}.$$

**Step 4. Recursion.** Divide $\rho_k$ by $\rho_{k-1}$; the factor $\Gamma(1-d)/\Gamma(d)$ cancels:
$$\frac{\rho_k}{\rho_{k-1}} = \frac{\Gamma(k+d)}{\Gamma(k-1+d)}\cdot\frac{\Gamma(k-d)}{\Gamma(k-d+1)} = (k - 1 + d)\cdot\frac{1}{k - d}.$$

**Answer:** $\rho_1 = \dfrac{d}{1-d}$ and $\rho_k = \rho_{k-1}\dfrac{k-1+d}{k-d}$. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q C2 · For $Y_t = e_t + \Theta e_{t-1}$ with $e_t \sim WN(0,\Sigma)$, show that $\Gamma(0) = \Sigma + \Theta\Sigma\Theta'$, $\Gamma(1) = \Sigma\Theta'$ and $\Gamma(l) = 0$ for $|l| \ge 2$.
:::ans
**Step 1. Lag 0.** Multiply out $E[(e_t + \Theta e_{t-1})(e_t' + e_{t-1}'\Theta')]$:
- $E(e_te_t') = \Sigma$;
- $E(e_te_{t-1}')\Theta' = 0$ and $\Theta E(e_{t-1}e_t') = 0$ (different times);
- $\Theta E(e_{t-1}e_{t-1}')\Theta' = \Theta\Sigma\Theta'$.

So $\Gamma(0) = \Sigma + \Theta\Sigma\Theta'$.

**Step 2. Lag 1.** $E[(e_t + \Theta e_{t-1})(e_{t+1}' + e_t'\Theta')]$: the only same-time pair is $e_t$ with $e_t'\Theta'$, giving $\Sigma\Theta'$. So $\Gamma(1) = \Sigma\Theta'$.

**Step 3. Lag $|l| \ge 2$.** $Y_t$ has shocks $\{t, t-1\}$ and $Y_{t+l}$ has $\{t+l, t+l-1\}$: no date in common, so every term is 0.

**Answer:** as stated. See [Vector MA Processes](/10_3_vma).
:::
:::

:::q C3 · For the VAR(1) $Y_t = \Phi Y_{t-1} + e_t$, show (a) that it is stationary iff all eigenvalues of $\Phi$ lie inside the unit circle, and (b) that $\Gamma(0) = \Phi\Gamma(0)\Phi' + \Sigma$.
:::ans
**(a) Stationarity.**

*Step 1. Unroll:* $Y_t = \sum_{j=0}^{n-1}\Phi^je_{t-j} + \Phi^nY_{t-n}$. The remainder must vanish.

*Step 2. Diagonalise:* $\Phi = Q\Lambda Q^{-1}$, so $\Phi^n = Q\Lambda^nQ^{-1}$, and $\Lambda^n = \text{diag}(\lambda_1^n, \dots)$.

*Step 3.* $\Lambda^n \to 0$ exactly when every $|\lambda_i| < 1$. (Equivalently, $\det(I - \Phi z) = 0$ iff $1/z$ is an eigenvalue, so all roots lie outside the unit circle.)

**(b) Variance equation.**

*Step 4.* $Y_{t-1}$ contains only shocks before $t$, so $\text{Cov}(Y_{t-1}, e_t) = 0$ (future news).

*Step 5.* $\text{Var}(Y_t) = \text{Var}(\Phi Y_{t-1}) + \text{Var}(e_t) = \Phi\,\text{Var}(Y_{t-1})\Phi' + \Sigma$, using $\text{Var}(AX) = A\,\text{Var}(X)A'$.

*Step 6.* Stationarity: $\text{Var}(Y_t) = \text{Var}(Y_{t-1}) = \Gamma(0)$, giving $\Gamma(0) = \Phi\Gamma(0)\Phi' + \Sigma$. See [Vector Autoregression (VAR)](/10_4_var).
:::
:::

:::q C4 · Rewrite $Y_t = c + a_1Y_{t-1} + b_0X_t + b_1X_{t-1} + \epsilon_t$ as an error correction model. Interpret each term and derive the half-life of a disequilibrium.
:::ans
**Step 1. Subtract $Y_{t-1}$:** $\nabla Y_t = c - (1 - a_1)Y_{t-1} + b_0X_t + b_1X_{t-1} + \epsilon_t$.

**Step 2. Write $b_0X_t = b_0\nabla X_t + b_0X_{t-1}$:**
$$\nabla Y_t = b_0\nabla X_t + c - (1 - a_1)Y_{t-1} + (b_0 + b_1)X_{t-1} + \epsilon_t.$$

**Step 3. Factor out $(1 - a_1)$** from the level terms:

$$\nabla Y_t = b_0\nabla X_t - (1 - a_1)\Big[Y_{t-1} - \frac{c}{1-a_1} - \theta X_{t-1}\Big] + \epsilon_t, \quad \theta = \frac{b_0 + b_1}{1 - a_1}.$$

**Step 4. Interpret:** $\alpha = 1 - a_1$ is the speed of adjustment, $\theta$ the long-run multiplier, $b_0$ the short-run effect, and the bracket is last period's gap from equilibrium.

**Step 5. Half-life.** With $\nabla X = 0$ the gap obeys $g_t = (1 - \alpha)g_{t-1}$, so after $h$ periods $(1 - \alpha)^h$ is left. Set it to 0.5: $h = \dfrac{\ln 0.5}{\ln(1 - \alpha)}$. See [The Error Correction Model](/11_2_ecm).
:::
:::

:::q C5 · $x_t$ and $y_t$ are independent random walks. Show that $y_t - \beta x_t$ is a random walk for every $\beta$, and explain what this implies for the OLS regression of $y$ on $x$.
:::ans
**Step 1. Write both as sums:** $x_t = \sum_{s\le t}v_s$ and $y_t = \sum_{s\le t}u_s$, with $u$, $v$ independent white noise.

**Step 2. Combine:** $y_t - \beta x_t = \sum_{s\le t}(u_s - \beta v_s)$: a running sum of uncorrelated shocks with variance $\sigma_u^2 + \beta^2\sigma_v^2$, which is a random walk, for **every** $\beta$.

**Step 3. Consequence for OLS.** No $\beta$ makes the error stationary, so the regression error is I(1). The OLS standard errors are far too small, the $t$-statistic grows like $\sqrt T$, and $R^2$ stays random.

**Answer:** the regression is **spurious**. See [Spurious Regression and Cointegration](/11_1_spurious_cointegration).
:::
:::

## D. Numericals

:::q D1 · ARFIMA(0, 0.25, 0). Find (a) $\psi_1, \psi_2, \psi_3$; (b) $\pi_1, \pi_2, \pi_3$; (c) $\rho_1, \rho_2$; (d) $H$ and the decay rate of $\rho_k$.
:::ans
**(a) ψ-weights**, $\psi_j = \psi_{j-1}\frac{j - 1 + d}{j}$ with $d = 0.25$:
- $\psi_1 = 0.25$
- $\psi_2 = 0.25 \times \frac{1.25}{2} = 0.15625$
- $\psi_3 = 0.15625 \times \frac{2.25}{3} = 0.1172$

**(b) π-weights**, $\pi_j = \pi_{j-1}\frac{j - 1 - d}{j}$:
- $\pi_1 = -0.25$
- $\pi_2 = -0.25 \times \frac{0.75}{2} = -0.09375$
- $\pi_3 = -0.09375 \times \frac{1.75}{3} = -0.0547$

**(c) ACF:** $\rho_1 = \frac{d}{1 - d} = \frac{0.25}{0.75} = 0.333$; $\rho_2 = 0.333 \times \frac{1 + 0.25}{2 - 0.25} = 0.333 \times \frac{1.25}{1.75} = 0.238$.

**(d)** $H = d + 0.5 = 0.75$; $\rho_k \sim Ck^{2d - 1} = Ck^{-0.5}$: long memory. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q D2 · R/S analysis gives the points $(\ln n, \ln R/S) = (3, 1.1), (4, 1.5), (5, 1.9), (6, 2.3)$. Estimate $H$ and $d$ and classify the series.
:::ans
**Step 1. Slope:** each step of 1 in $\ln n$ raises $\ln R/S$ by $1.5 - 1.1 = 0.4$, $1.9 - 1.5 = 0.4$, $2.3 - 1.9 = 0.4$. So $\hat H = 0.4$.

**Step 2.** $\hat d = H - 0.5 = -0.1$.

**Answer:** $\boxed{\hat H = 0.4,\; \hat d = -0.1}$: $H < 0.5$, so **anti-persistent** (mean-reverting). See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q D3 · GPH with $m = 36$ gives slope $\hat b = -0.6$. Find $\hat d$, $\hat H$, the standard error and a 95% interval. Is long memory significant?
:::ans
**Step 1.** $\hat d = -\hat b/2 = 0.6/2 = 0.3$; $\hat H = 0.3 + 0.5 = 0.8$.

**Step 2. Standard error:** $\pi/\sqrt{24m} = 3.1416/\sqrt{864} = 3.1416/29.39 = 0.107$.

**Step 3. 95% CI:** $0.3 \pm 1.96(0.107) = 0.3 \pm 0.21 = (0.09, 0.51)$.

**Answer:** the interval **excludes 0**, so long memory is significant. See [The Periodogram and the GPH Estimator](/09_4_periodogram_gph).
:::
:::

:::q D4 · VMA(1) $Y_t = e_t + \Theta e_{t-1}$ with $\Theta = \begin{pmatrix} 0.5 & 0 \\ 0.2 & 0.4 \end{pmatrix}$, $\Sigma = I$. Find $\Gamma(0)$, $\Gamma(1)$, $\rho(1)$, and say which series leads. Is it invertible?
:::ans
**Step 1. $\Theta\Theta'$** ($\Sigma = I$), row times column:
- $(1,1)$: $0.5^2 + 0^2 = 0.25$
- $(1,2) = (2,1)$: $0.5(0.2) + 0(0.4) = 0.10$
- $(2,2)$: $0.2^2 + 0.4^2 = 0.04 + 0.16 = 0.20$

So $\Gamma(0) = I + \Theta\Theta' = \begin{pmatrix} 1.25 & 0.10 \\ 0.10 & 1.20 \end{pmatrix}$.

**Step 2.** $\Gamma(1) = \Sigma\Theta' = \Theta' = \begin{pmatrix} 0.5 & 0.2 \\ 0 & 0.4 \end{pmatrix}$.

**Step 3. Correlations** (divide by $\sqrt{\gamma_{ii}(0)\gamma_{jj}(0)}$): $0.5/1.25 = 0.400$; $0.2/\sqrt{1.25 \times 1.20} = 0.2/1.225 = 0.163$; $0$; $0.4/1.20 = 0.333$.

$$\rho(1) = \begin{pmatrix} 0.400 & 0.163 \\ 0 & 0.333 \end{pmatrix}$$

**Step 4. Who leads?** $\rho_{12}(1) = 0.163 \ne 0$ while $\rho_{21}(1) = 0$: $y_1$ leads $y_2$ (because $e_{1,t-1}$ enters $y_{2t}$).

**Step 5. Invertible?** $\Theta$ is triangular, so its eigenvalues are $0.5$ and $0.4$, inside the unit circle: **yes**. See [Vector MA Processes](/10_3_vma).
:::
:::

:::q D5 · VAR(1) with $\delta = (1, 1)'$, $\Phi = \begin{pmatrix} 0.4 & 0.1 \\ 0.2 & 0.3 \end{pmatrix}$, $\Sigma = I$. (a) Check stationarity. (b) Find $\mu$. (c) Set up and solve $\Gamma(0) = \Phi\Gamma(0)\Phi' + I$. (d) With $Y_T = (3, 1)'$, find $\hat Y_{T+1}$ and $\text{MSE}(2)$.
:::ans
**(a) Stationarity.** $\text{tr}\,\Phi = 0.7$, $|\Phi| = 0.4(0.3) - 0.1(0.2) = 0.10$. Eigenvalues: $\lambda^2 - 0.7\lambda + 0.1 = 0$, $(\lambda - 0.5)(\lambda - 0.2) = 0$. Both inside the unit circle: **stationary**.

**(b) Mean.** $I - \Phi = \begin{pmatrix} 0.6 & -0.1 \\ -0.2 & 0.7 \end{pmatrix}$, determinant $0.42 - 0.02 = 0.40$, inverse $\frac{1}{0.4}\begin{pmatrix} 0.7 & 0.1 \\ 0.2 & 0.6 \end{pmatrix} = \begin{pmatrix} 1.75 & 0.25 \\ 0.5 & 1.5 \end{pmatrix}$. So $\mu = (1.75 + 0.25,\; 0.5 + 1.5)' = (2, 2)'$.

**(c) $\Gamma(0)$.** Write $\Gamma(0) = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$ and multiply out $\Phi\Gamma(0)\Phi' + I$ entry by entry:
- $(1,1)$: $a = 0.16a + 0.08b + 0.01c + 1$
- $(1,2)$: $b = 0.08a + 0.14b + 0.03c$
- $(2,2)$: $c = 0.04a + 0.12b + 0.09c + 1$

Solving the three linear equations: $a = 1.219$, $b = 0.154$, $c = 1.173$.

**(d) Forecast.** $Y_T - \mu = (1, -1)'$; $\Phi(1, -1)' = (0.4 - 0.1,\; 0.2 - 0.3)' = (0.3, -0.1)'$, so $\hat Y_{T+1} = (2.3, 1.9)'$. $\Phi\Phi' = \begin{pmatrix} 0.17 & 0.11 \\ 0.11 & 0.13 \end{pmatrix}$, so $\text{MSE}(2) = I + \Phi\Phi' = \begin{pmatrix} 1.17 & 0.11 \\ 0.11 & 1.13 \end{pmatrix}$. See [Vector Autoregression (VAR)](/10_4_var).
:::
:::

:::q D6 · Johansen with $T = 150$, $k = 3$, $\hat\lambda = (0.20, 0.06, 0.02)$. Compute the trace statistics for $r = 0, 1, 2$ and $\lambda_{\max}(0)$. With 5% trace critical values $29.8, 15.5, 3.8$, find $\hat r$.
:::ans
**Step 1. Logs:** $-\ln(1 - 0.20) = 0.2231$, $-\ln(1 - 0.06) = 0.0619$, $-\ln(1 - 0.02) = 0.0202$.

**Step 2. Trace statistics** $-T\sum_{i>r}\ln(1 - \hat\lambda_i)$:
- $r = 0$: $150(0.2231 + 0.0619 + 0.0202) = 150(0.3052) = 45.78$
- $r = 1$: $150(0.0619 + 0.0202) = 150(0.0821) = 12.31$
- $r = 2$: $150(0.0202) = 3.03$

**Step 3. Max-eigenvalue for $r = 0$:** $150(0.2231) = 33.47$.

**Step 4. Sequence:** $45.78 > 29.8$: reject $r = 0$. $12.31 < 15.5$: do not reject $r \le 1$. Stop.

**Answer:** $\boxed{\hat r = 1}$, with $3 - 1 = 2$ common trends. See [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q D7 · Granger test with $T = 80$ usable observations, $p = 2$, $RSS_R = 64$, $RSS_U = 56$. Decide at 5% ($F_{2,75} = 3.12$). Also give the Wald statistic.
:::ans
**Step 1. Degrees of freedom:** unrestricted model has $2p + 1 = 5$ coefficients, so the denominator df is $80 - 5 = 75$.

**Step 2. $F$:**
$$F = \frac{(64 - 56)/2}{56/75} = \frac{4}{0.7467} = 5.36.$$

**Step 3. Compare:** $5.36 > 3.12$: **reject**: $X$ Granger-causes $Y$ ($p \approx 0.007$).

**Step 4. Wald:** $W = T(RSS_R - RSS_U)/RSS_U = 80 \times 8/56 = 11.43 > \chi^2_{2,0.95} = 5.99$: same conclusion. See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q D8 · An ECM is $\nabla Y_t = 0.01 + 0.5\,\nabla X_t - 0.2\,\hat u_{t-1}$ with $\hat u = Y - a - bX$. Currently $\hat u_t = 0.15$ and $\nabla X_{t+1} = 0.04$ is expected. Predict $\nabla Y_{t+1}$, interpret, and give the half-life of a disequilibrium.
:::ans
**Step 1. Substitute:** $\nabla Y_{t+1} = 0.01 + 0.5(0.04) - 0.2(0.15) = 0.01 + 0.02 - 0.03 = 0.00$.

**Step 2. Interpret.** $\hat u_t = 0.15 > 0$: $Y$ is above equilibrium, so the correction term $-0.03$ pulls it down, exactly cancelling the short-run push from $X$ and the drift.

**Step 3. Half-life.** 20% of the gap closes per period, so $0.8^h = 0.5$: $h = \ln 0.5/\ln 0.8 = -0.693/-0.223 = 3.1$ periods.

**Answer:** $\boxed{\nabla Y_{t+1} = 0}$; half-life $\boxed{3.1}$ periods. See [The Error Correction Model](/11_2_ecm).
:::
:::

:::q D9 · Haugh–Pierce with $T = 100$: prewhitened cross-correlations at lags 1–4 are $0.25, 0.15, 0.05, 0.05$. Test at 5% ($\chi^2_{4,0.95} = 9.49$).
:::ans
**Step 1. Squares:** $0.25^2 = 0.0625$, $0.15^2 = 0.0225$, $0.05^2 = 0.0025$, $0.05^2 = 0.0025$; sum $0.09$.

**Step 2. Statistic:** $Q = T\sum\hat\rho^2 = 100 \times 0.09 = 9.0$.

**Step 3. Compare:** $9.0 < 9.49$.

**Answer:** **do not reject**: no significant evidence of causality at 5%, although lag 1 alone ($100 \times 0.0625 = 6.25$) is suggestive. See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q D10 · An MA(1) has $\rho_1 = 0.4$ and $n = 50$. Find the effective sample size of the mean. Why is this far worse under long memory?
:::ans
**Step 1. Bracket** (only $\rho_1$ is non-zero): $1 + 2\left(1 - \frac{1}{50}\right)(0.4) = 1 + 0.784 = 1.784$.

**Step 2.** $\text{Var}(\bar y) = \dfrac{\sigma^2}{50} \times 1.784$, so $n_{\text{eff}} = 50/1.784 = 28.0$.

**Step 3. Long memory.** There $\sum_{k<n}\rho_k$ grows like $n^{2d}$, so $\text{Var}(\bar y) \sim n^{2d - 1}$, which shrinks much more slowly than $1/n$.

**Answer:** $\boxed{n_{\text{eff}} = 28.0}$. Under long memory, averages stay noisy however long the sample. See [Short Memory vs Long Memory](/09_1_persistence).
:::
:::

## E. Explain the procedure

:::q E1 · Explain how to build an error correction model for two series by the Engle–Granger method. (10 marks)
:::ans
1. **Orders of integration.** ADF on levels and on differences: show both series are I(1).
2. **Levels regression.** OLS $Y_t = a + bX_t + u_t$; save the residuals $\hat u_t$.
3. **Cointegration test.** ADF on $\hat u_t$ with Engle–Granger critical values ($-3.34$ at 5% for two variables). Reject → cointegrated.
4. **ECM by OLS:** $\nabla Y_t = \mu + \gamma\nabla X_t + \alpha'\hat u_{t-1} + \text{(lags)} + \epsilon_t$. OLS is valid: every term is I(0), and $\hat b$ is super-consistent.
5. **Interpret:** $b$ = long-run effect, $\gamma$ = short-run effect, $\alpha' < 0$ = speed of adjustment (half-life $\ln 0.5/\ln(1 + \alpha')$).
6. **Warning:** a high $R^2$ in the levels regression is not evidence of cointegration (the consumption–income example).

See [The Error Correction Model](/11_2_ecm) and [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q E2 · Describe the Johansen procedure for determining the cointegration rank of $k$ series.
:::ans
1. **VECM form:** $\nabla Y_t = \Pi Y_{t-1} + \sum\Gamma_i\nabla Y_{t-i} + \mu + e_t$, with $\Pi = \alpha\beta'$.
2. **Why the rank:** the left side is I(0), so $\Pi Y_{t-1}$ must be I(0); that is possible only through $r = \text{rank}(\Pi)$ cointegrating combinations.
3. **Eigenvalues:** estimate the ordered eigenvalues $\hat\lambda_1 > \cdots > \hat\lambda_k$.
4. **Statistics:** trace $= -T\sum_{i>r}\ln(1 - \hat\lambda_i)$, or max-eigenvalue $= -T\ln(1 - \hat\lambda_{r+1})$.
5. **Sequence:** test $r = 0$, then $r \le 1$, … against non-standard critical values (they depend on the deterministic terms); $\hat r$ is the first non-rejection.
6. **Interpret:** $r$ cointegrating vectors and $k - r$ common trends. Rank 0: VAR in differences. Rank $k$: the levels are stationary.

See [Testing for Cointegration](/11_3_cointegration_tests).
:::
:::

:::q E3 · Explain how the GPH estimator of $d$ works and the bandwidth trade-off.
:::ans
1. **Idea:** near frequency 0 the ARFIMA spectrum behaves like $c\lambda^{-2d}$, so $\log f(\lambda) \approx \log c - 2d\log\lambda$: a straight line in log–log scale.
2. **Periodogram:** compute $I(\lambda_k)$ at the lowest $m$ Fourier frequencies $\lambda_k = 2\pi k/T$ (often $m = \lfloor\sqrt T\rfloor$).
3. **Regression:** regress $\log I(\lambda_k)$ on $\log\lambda_k$; set $\hat d = -\hat b/2$, with standard error about $\pi/\sqrt{24m}$.
4. **Bandwidth trade-off:** small $m$ means few, noisy points (high variance); large $m$ reaches frequencies where the AR/MA part bends the spectrum (bias). Report several $m$.
5. **Then:** fractionally difference by $\hat d$ and fit an ARMA to the result.

See [The Periodogram and the GPH Estimator](/09_4_periodogram_gph).
:::
:::

:::q E4 · Explain the Haugh–Pierce test and Hsiao's FPE procedure for causality. Why is prewhitening needed?
:::ans
**Haugh–Pierce:**
1. Fit a univariate ARIMA to each series; keep the residuals $\hat u$ (from $X$) and $\hat v$ (from $Y$).
2. Compute their cross-correlations at lags $1, \dots, K$.
3. Form $Q = T\sum_{k=1}^{K}\hat\rho^2(k) \sim \chi^2_K$ under no causality.
4. **Why prewhiten:** own autocorrelation inflates the variance of sample cross-correlations above $1/T$, creating spurious spikes; the residuals remove it.

**Hsiao's FPE procedure:**
1. Choose own lags $m^*$ minimising $\text{FPE} = \frac{T + k}{T - k}\cdot\frac{RSS}{T}$.
2. Add lags of $X$ and choose $n^*$ the same way.
3. If $\text{FPE}(m^*, n^*) < \text{FPE}(m^*)$, $X$ Granger-causes $Y$. Its advantage is systematic lag selection.

See [Granger Causality](/11_4_granger_causality).
:::
:::

:::q E5 · Describe R/S analysis for estimating the Hurst exponent.
:::ans
1. **One block of length $n$:** subtract the block mean and form the running sums $Z_t$ (they end at 0, a check).
2. **Range:** $R = \max Z - \min Z$.
3. **Rescale:** divide by the block's standard deviation $S$.
4. **Average:** repeat over many blocks for each block size $n$ and average $R/S$.
5. **Regress** $\log(R/S)$ on $\log n$: the slope is $\hat H$.
6. **Read it:** $H = 0.5$ no memory; $H > 0.5$ persistent; $H < 0.5$ anti-persistent; $d = H - 0.5$.
7. **Cautions:** apply to returns, not price levels; classical R/S is biased upward in small samples.

See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::
