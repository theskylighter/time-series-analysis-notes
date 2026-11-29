**A full mock endterm: 3 hours, 100 marks, built from the professor's slide exercises, the midsem problem sheet, and real end-semester papers on the same syllabus (BIT Mesra 2025, Madras School of Economics 2026, UPES 2021, U. South Carolina STAT 520).** Sit it in one go, closed book, then mark yourself with the hidden answers. For questions in **your professor's own style** (his notation, general symbols, the real midsem solved), see [Endterm Tomorrow](/p6_predicted_endterm).

:::tip
**Timing.** Section A: 25 minutes. Section B: 75 minutes (about 18 per question). Section C: 70 minutes. Keep 10 minutes to check signs. Assume $e_t\sim WN(0,\sigma^2)$ throughout, and MA terms written with $+\theta$ unless stated.
:::

## Section A · Short Answers (10 × 2 = 20 marks)

:::q A1 · Classify $(1+0.6B)(1-B)Y_t=(1-B+0.25B^2)e_t$ as ARIMA(p,d,q). Is it stationary? Invertible? (STAT 520)
:::ans
**Step 1. Unit roots:** one factor $(1 - B)$, so $d = 1$. **Not stationary.**

**Step 2. Other AR factor:** $(1 + 0.6B)$, so $p = 1$.

**Step 3. MA part:** $1 - B + 0.25B^2 = (1 - 0.5B)^2$ (check: $1 - 0.5B - 0.5B + 0.25B^2$ ✓), degree 2, so $q = 2$; a double root at $z = 2$, outside the unit circle: **invertible**.

**Answer:** **ARIMA(1,1,2)**, not stationary, invertible. See [The Backshift Operator, Stationarity and Invertibility](/04_1_backshift_roots).
:::
:::

:::q A2 · Why can't the ordinary $t$-table be used for the Dickey–Fuller statistic?
:::ans
Under $H_0$ the regressor $Y_{t-1}$ is a random walk, not a stationary series, so the usual central-limit argument fails. The statistic follows the left-skewed Dickey–Fuller distribution, with more negative critical values (about $-2.86$ with a constant). See [ADF, KPSS and Variance-Ratio Tests](/06_3_unit_root_tests).
:::
:::

:::q A3 · Write AIC and BIC. For which sample sizes does BIC penalise extra parameters more?
:::ans
**Step 1. Formulas:** $\text{AIC} = n\ln\hat\sigma^2 + 2M$ and $\text{BIC} = n\ln\hat\sigma^2 + M\ln n$, where $M$ is the number of parameters.

**Step 2. Compare the fees:** BIC charges $\ln n$ per parameter, AIC charges 2. $\ln n > 2$ exactly when $n > e^2 \approx 7.39$.

**Answer:** BIC is stricter for every sample with $n \ge 8$, that is, any realistic sample. See [Choosing p and q](/07_1_information_criteria).
:::
:::

:::q A4 · For $Y_t=0.5Y_{t-1}+e_t$, give $E(Y_{t+1}\mid Y_t,Y_{t-1},\dots)$ and the variance of the one-step forecast error. (MSE 2026)
:::ans
$0.5Y_t$, and $\sigma^2$: the one-step error is just the next shock $e_{t+1}$. See [The Best Forecast and Its Error](/08_1_mmse_forecasts).
:::
:::

:::q A5 · If $a_t+b_t=c_t$ and all three are I(1), give a cointegrating vector for $(a,b,c)'$. (MSE 2026)
:::ans
**Step 1. Rearrange the identity:** $a_t + b_t - c_t = 0$ for every $t$.

**Step 2. Check:** a constant is trivially I(0), so this combination of three I(1) series is stationary.

**Answer:** $\boxed{(1, 1, -1)'}$ (or any non-zero multiple). See [Spurious Regression and Cointegration](/11_1_spurious_cointegration).
:::
:::

:::q A6 · State the null hypothesis of the Ljung–Box test. Why are its degrees of freedom $h-p-q$?
:::ans
$H_0$: the residuals are uncorrelated up to lag $h$ (the model is adequate). Estimating $p+q$ ARMA parameters uses up $p+q$ degrees of freedom. See [Diagnostic Checking of Residuals](/07_3_diagnostics).
:::
:::

:::q A7 · A regression of one I(1) series on another gives $R^2=0.62$ and $DW=0.08$. What do you suspect? (UPES 2021)
:::ans
A spurious regression. $R^2>DW$ with DW near zero means the residuals behave like a random walk, so the $t$-statistics are meaningless. Test for cointegration; if there is none, model the differences.
:::
:::

:::q A8 · A series has Hurst exponent $H=0.3$. Find $d$ and describe the series.
:::ans
**Step 1. Link:** $d = H - \frac12 = 0.3 - 0.5 = -0.2$.

**Step 2. Sign:** $d < 0$ means small negative autocorrelations at all lags.

**Answer:** $\boxed{d = -0.2}$: **anti-persistent**, mean-reverting; high values tend to be followed by low ones. See [The Hurst Exponent and R/S Analysis](/09_3_hurst).
:::
:::

:::q A9 · Four interest rates share one common stochastic trend. What is the cointegration rank?
:::ans
**Step 1. Rule:** common trends $= k - r$, so $r = k - (\text{number of trends})$.

**Step 2. Substitute:** $r = 4 - 1 = 3$.

**Answer:** $\boxed{r = 3}$ cointegrating relations.
:::
:::

:::q A10 · Is a vector whose components are each white noise always vector white noise? Give an example.
:::ans
**Step 1. Example:** $u_t$ white noise, $Y_t = (u_t,\,u_{t-1})'$.

**Step 2. Each component alone** is white noise.

**Step 3. Cross-covariance at lag 1:** $\gamma_{12}(1) = \text{Cov}(u_t, u_t) = 1 \ne 0$: component 1 today *is* component 2 tomorrow.

**Answer:** **no**: vector white noise also needs zero cross-covariances at non-zero lags. See [Cross-Covariance and Vector White Noise](/10_2_cross_covariance).
:::
:::

## Section B · Derivations (4 × 10 = 40 marks)

:::q B1 · (a) Show that the ACF of $X_t=Z_t+0.7Z_{t-1}-0.2Z_{t-2}$ is $1,\ 0.37,\ -0.13,\ 0$. (b) For $Y_t=(1-\theta B)(1-\Theta B^{12})e_t$, derive $\gamma_0$ and every non-zero $\gamma_k$. (STAT 520)
:::ans
**(a)** Coefficient list $(1,0.7,-0.2)$. $\gamma_0=1.53\sigma^2$; $\gamma_1=(0.7-0.14)\sigma^2=0.56\sigma^2$; $\gamma_2=-0.2\sigma^2$; $\gamma_3=0$. Dividing: $0.366$, $-0.131$, $0$. Justify: shocks at different times are uncorrelated, so only shared shocks contribute ([Shock Bookkeeping](/03_1_shock_bookkeeping)).

**(b)** Expand: $Y_t=e_t-\theta e_{t-1}-\Theta e_{t-12}+\theta\Theta e_{t-13}$, list $(1,-\theta,-\Theta,\theta\Theta)$ at lags $0,1,12,13$.
- $\gamma_0=\sigma^2(1+\theta^2)(1+\Theta^2)$
- $\gamma_1=-\theta(1+\Theta^2)\sigma^2$
- $\gamma_{11}=\gamma_{13}=\theta\Theta\sigma^2$
- $\gamma_{12}=-\Theta(1+\theta^2)\sigma^2$
- all other lags $0$ (no shared shocks).

See [ARIMA, SARIMA and the Airline Model](/06_5_arima_sarima).
:::
:::

:::q B2 · (a) Starting from an AR(2), derive the ADF regression and show that $\gamma=0$ exactly when there is a unit root. (b) For a random walk with $Y_0=0$, show $\text{Corr}(Y_t,Y_{t+k})=\sqrt{t/(t+k)}$ and explain what this implies for the sample ACF.
:::ans
**(a)** Subtract $Y_{t-1}$, then add and subtract $\phi_2Y_{t-1}$:
$$\nabla Y_t=(\phi_1+\phi_2-1)Y_{t-1}-\phi_2\nabla Y_{t-1}+e_t.$$
So $\gamma=\phi_1+\phi_2-1=-\phi(1)$, which is zero exactly when $B=1$ is a root of $\phi(B)$.

**(b)** Unroll: $Y_t=e_1+\dots+e_t$. $Y_t$ and $Y_{t+k}$ share $e_1,\dots,e_t$, so $\text{Cov}=t\sigma^2$; variances $t\sigma^2$ and $(t+k)\sigma^2$. The correlation stays close to 1 for many lags, so the sample ACF of a random walk decays very slowly, which is how you spot non-stationarity. See [AR(1) and the Random Walk](/03_6_ar1_random_walk).
:::
:::

:::q B3 · (a) Show that the minimum-MSE forecast is the conditional mean. (b) For $Y_t=\phi Y_{t-1}+e_t-\theta e_{t-1}$, derive $\psi_j$ and $\text{Var}[e_n(2)]$. (c) Show that the AR(1) forecast-error variance tends to $\gamma_0$.
:::ans
**(a)** Let $m=E(Y\mid\text{data})$. Then $E(Y-g)^2=E(Y-m)^2+2(m-g)E(Y-m\mid\text{data})+(m-g)^2$, and the middle term is zero, so the MSE is smallest at $g=m$.

**(b)** Match powers in $(1-\phi B)\psi(B)=1-\theta B$: $\psi_1=\phi-\theta$, $\psi_j=\phi^{j-1}(\phi-\theta)$. $\text{Var}[e_n(2)]=\sigma^2\left(1+(\phi-\theta)^2\right)$.

**(c)** $\psi_i=\phi^i$, so $\text{Var}[e_n(l)]=\sigma^2\dfrac{1-\phi^{2l}}{1-\phi^2}\to\dfrac{\sigma^2}{1-\phi^2}=\gamma_0$: far ahead, you know nothing beyond the mean. See [The Best Forecast and Its Error](/08_1_mmse_forecasts).
:::
:::

:::q B4 · (a) Rewrite $Y_t=c+a_1Y_{t-1}+b_0X_t+b_1X_{t-1}+\epsilon_t$ as an error correction model and interpret each term. (b) Give the half-life of a disequilibrium. (c) Can the ECM be estimated by OLS? (BIT Mesra 2025)
:::ans
**(a)** Subtract $Y_{t-1}$; write $b_0X_t=b_0\nabla X_t+b_0X_{t-1}$; factor out $(1-a_1)$:
$$\nabla Y_t=b_0\nabla X_t-(1-a_1)\left[Y_{t-1}-\frac{c}{1-a_1}-\theta X_{t-1}\right]+\epsilon_t,\qquad\theta=\frac{b_0+b_1}{1-a_1}.$$
$b_0$: short-run effect. $1-a_1$: speed of adjustment. The bracket: last period's gap from the long-run equilibrium $Y=\frac{c}{1-a_1}+\theta X$.

**(b)** With $\alpha=1-a_1$, the gap shrinks by a factor $(1-\alpha)$ each period, so the half-life is $\dfrac{\ln0.5}{\ln(1-\alpha)}$.

**(c)** Yes, if the variables are cointegrated: every term is then I(0), so OLS and the usual $t$/F inference are valid, and the long-run coefficient from the first-step regression is super-consistent. Without cointegration the error-correction term is I(1) and the regression is unbalanced. See [The Error Correction Model](/11_2_ecm).
:::
:::

## Section C · Numericals and Applied (4 × 10 = 40 marks)

:::q C1 · $\hat\rho_1=0.6$, $\hat\rho_2=0.2$, $\hat\gamma_0=4$. (a) Write the AR(2) Yule–Walker equations in matrix form. (b) Find $\hat\phi_1$, $\hat\phi_2$, $\hat\sigma^2$. (c) Check stationarity. (MSE 2026)
:::ans
**(a)** $\begin{pmatrix}1&\rho_1\\\rho_1&1\end{pmatrix}\begin{pmatrix}\phi_1\\\phi_2\end{pmatrix}=\begin{pmatrix}\rho_1\\\rho_2\end{pmatrix}$.

**(b)** $\hat\phi_1=\dfrac{0.6(0.8)}{0.64}=0.75$, $\hat\phi_2=\dfrac{0.2-0.36}{0.64}=-0.25$, $\hat\sigma^2=4\,[1-0.75(0.6)+0.25(0.2)]=2.4$.

**(c)** $\phi_1+\phi_2=0.5<1$, $\phi_2-\phi_1=-1<1$, $\lvert\phi_2\rvert=0.25<1$: stationary. See [Estimation](/07_2_estimation).
:::
:::

:::q C2 · VAR(1) $Y_t=\delta+\Phi Y_{t-1}+e_t$ with $\delta=(2,1)'$, $\Phi=\begin{pmatrix}0.6&0\\0.2&0.5\end{pmatrix}$, $\Sigma=I$. (a) Stationary? (b) Find $\mu$. (c) Find $\Gamma(0)$. (d) With $Y_T=(7,3)'$, find $\hat Y_{T+1}$ and $\text{MSE}(2)$.
:::ans
**(a)** Triangular, so the eigenvalues are 0.6 and 0.5, both inside the unit circle: stationary.

**(b)** $(I-\Phi)^{-1}=\begin{pmatrix}2.5&0\\1&2\end{pmatrix}$, so $\mu=(5,4)'$.

**(c)** Solve $\Gamma(0)=\Phi\Gamma(0)\Phi'+I$ entry by entry: $a=0.36a+1\Rightarrow a=1.5625$; $b=0.12a+0.3b\Rightarrow b=0.268$; $c=0.04a+0.2b+0.25c+1\Rightarrow c=1.488$. So $\Gamma(0)=\begin{pmatrix}1.5625&0.268\\0.268&1.488\end{pmatrix}$.

**(d)** $\hat Y_{T+1}=\mu+\Phi(Y_T-\mu)=(5,4)'+\Phi(2,-1)'=(6.2,\,3.9)'$. $\text{MSE}(2)=I+\Phi\Phi'=\begin{pmatrix}1.36&0.12\\0.12&1.29\end{pmatrix}$. See [Vector Autoregression](/10_4_var).
:::
:::

:::q C3 · ARFIMA(0, 0.3, 0). (a) Find $\psi_1,\psi_2,\psi_3$ and $\pi_1,\pi_2,\pi_3$. (b) Find $\rho_1,\rho_2$. (c) Find $H$ and the decay exponent of $\rho_k$. (d) Is it long memory? Justify using $\sum\rho_k$.
:::ans
**(a)** $\psi$: $0.3$, $0.3\cdot\frac{1.3}{2}=0.195$, $0.195\cdot\frac{2.3}{3}=0.1495$. $\pi$: $-0.3$, $-0.3\cdot\frac{0.7}{2}=-0.105$, $-0.105\cdot\frac{1.7}{3}=-0.0595$.

**(b)** $\rho_1=\frac{0.3}{0.7}=0.429$, $\rho_2=0.429\cdot\frac{1.3}{1.7}=0.328$.

**(c)** $H=0.8$; $\rho_k\sim Ck^{2d-1}=Ck^{-0.4}$.

**(d)** Yes: $\sum k^{-0.4}$ is a $p$-series with $p=0.4\le1$, so it diverges. Infinite total correlation means long memory. See [Fractional Differencing and ARFIMA](/09_2_arfima).
:::
:::

:::q C4 · (a) $T=100$ usable observations, $p=2$ lags, $RSS_R=150$, $RSS_U=135$. Test whether X Granger-causes Y at 5% ($F_{2,95}=3.09$). (b) Johansen with $T=200$, eigenvalues $(0.15,0.04,0.01)$, 5% trace critical values $(29.8,15.5,3.8)$: find $\hat r$. (c) If X and Y are cointegrated, how do you test short-run and long-run causality? (UPES 2021)
:::ans
**(a)** $F=\dfrac{(150-135)/2}{135/95}=\dfrac{7.5}{1.421}=5.28>3.09$: reject $H_0$, X Granger-causes Y.

**(b)** Trace statistics: $r=0$: $200(0.1625+0.0408+0.0101)=42.68>29.8$, reject. $r\le1$: $200(0.0509)=10.17<15.5$, don't reject. So $\hat r=1$.

**(c)** Fit a VECM: $\nabla Y_t=\mu+\alpha_y\hat u_{t-1}+\sum\phi_i\nabla Y_{t-i}+\sum\gamma_j\nabla X_{t-j}+\epsilon_t$. Short-run causality: F-test of all $\gamma_j=0$. Long-run causality: $t$-test of $\alpha_y=0$. See [Granger Causality](/11_4_granger_causality).
:::
:::
