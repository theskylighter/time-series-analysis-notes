**Every formula of the course on one page, grouped by chapter.** Use it the night before the exam, after you have learned where each one comes from. A formula you can't derive is a formula you'll misremember under pressure.

## The Eight Moves

| Move | Use it for |
|---|---|
| White noise: $E(e_t)=0$, $\text{Var}(e_t)=\sigma^2$, $\text{Cov}(e_s,e_t)=0$ for $s\ne t$; past values are uncorrelated with future shocks | every derivation |
| Shock bookkeeping: $\text{Cov} = \sigma^2\sum_{\text{shared}}(\text{coef})(\text{coef})$ | MA, seasonal MA, VMA autocovariances |
| Multiply by $Y_{t-k}$ and take $E$ | AR / ARMA autocovariances (Yule–Walker) |
| Unroll the recursion; $1+r+r^2+\cdots=\frac1{1-r}$ | MA(∞) forms, EMA weights, half-lives |
| Treat $B$ as a number; roots outside the unit circle; plug in $B=1$ | stationarity, invertibility, unit roots, ψ and π weights |
| Take $E$ of the whole equation | means of AR, VAR |
| Stationarity closes the variance equation | AR(1) variance, VAR $\Gamma(0)$ |
| $\text{Var}(\sum X_i)=\sum_i\sum_j\text{Cov}(X_i,X_j)$ | $\text{Var}(\bar y)$, variance ratio |

## Midsem Foundations

| Formula | What it is |
|---|---|
| $E(Y_t)=\mu$, $\text{Var}(Y_t)=\sigma^2$, $\text{Cov}(Y_t,Y_{t+k})=\gamma_k$ | weak stationarity |
| $\rho_k=\gamma_k/\gamma_0$, $\rho_0=1$, $\lvert\rho_k\rvert\le1$, $\rho_k=\rho_{-k}$ | ACF properties |
| $r_k=\dfrac{\sum_{t=1}^{n-k}(y_t-\bar y)(y_{t+k}-\bar y)}{\sum_{t=1}^{n}(y_t-\bar y)^2}$, band $\pm1.96/\sqrt n$ | sample ACF |
| $\gamma_k=\sigma^2\sum_j\theta_j\theta_{j+k}$, zero for $k>q$ | MA($q$) |
| $\rho_1=\dfrac{\theta}{1+\theta^2}$, $\lvert\rho_1\rvert\le\tfrac12$ | MA(1) |
| $\mu=\dfrac{c}{1-\phi}$, $\gamma_0=\dfrac{\sigma^2}{1-\phi^2}$, $\rho_k=\phi^k$ | AR(1) |
| $\text{Var}(Y_t)=t\sigma^2$, $\text{Corr}(Y_t,Y_{t+k})=\sqrt{t/(t+k)}$ | random walk |
| $\rho_1=\dfrac{\phi_1}{1-\phi_2}$, $\rho_k=\phi_1\rho_{k-1}+\phi_2\rho_{k-2}$, $\gamma_0=\dfrac{\sigma^2}{1-\phi_1\rho_1-\phi_2\rho_2}$ | AR(2) Yule–Walker |
| $\phi_1+\phi_2<1$, $\phi_2-\phi_1<1$, $\lvert\phi_2\rvert<1$ | AR(2) stationarity triangle |
| $\cos\omega=\dfrac{\phi_1}{2\sqrt{-\phi_2}}$, $P=2\pi/\omega$ (when $\phi_1^2+4\phi_2<0$) | AR(2) pseudo-cycle |
| $\gamma_0=\sigma^2\dfrac{1+2\phi\theta+\theta^2}{1-\phi^2}$, $\rho_1=\dfrac{(\phi+\theta)(1+\phi\theta)}{1+2\phi\theta+\theta^2}$, $\rho_k=\phi\rho_{k-1}$ | ARMA(1,1), $+\theta$ convention |
| $\alpha_1=\rho_1$, $\alpha_2=\dfrac{\rho_2-\rho_1^2}{1-\rho_1^2}$ | PACF |

## Non-Stationarity and SARIMA

| Formula | What it is |
|---|---|
| $\nabla=1-B$, $\nabla^d=(1-B)^d$, $\nabla_s=1-B^s$; $\nabla^k t^k=k!$ | differencing |
| $\nabla Y_t=\alpha+\gamma Y_{t-1}+\sum\delta_i\nabla Y_{t-i}+e_t$, $H_0:\gamma=0$; 5% cv about $-2.86$ (constant), $-3.41$ (trend) | ADF |
| $VR(q)=\dfrac{\text{Var}(Y_t-Y_{t-q})}{q\,\text{Var}(Y_t-Y_{t-1})}=1$ for a random walk | variance ratio |
| $\Phi(B^s)\phi(B)(1-B^s)^D(1-B)^dY_t=\Theta(B^s)\theta(B)e_t$ | SARIMA |
| $\rho_1=\dfrac{\theta}{1+\theta^2}$, $\rho_{12}=\dfrac{\Theta}{1+\Theta^2}$, $\rho_{11}=\rho_{13}=\rho_1\rho_{12}$ | airline model |
| $\rho_{sk}=\Phi^k$, zero elsewhere | seasonal AR(1)$_s$ |

## Box–Jenkins

| Formula | What it is |
|---|---|
| $\text{AIC}=n\ln\hat\sigma^2+2M$, $\text{BIC}=n\ln\hat\sigma^2+M\ln n$, $\text{HQ}=n\ln\hat\sigma^2+2M\ln\ln n$ | information criteria (BIC stricter when $n>e^2$) |
| $\hat\phi=\hat\rho_1$, $\hat\sigma^2=(1-\hat\phi^2)\hat\gamma_0$ | Yule–Walker AR(1) |
| $\hat\phi_1=\dfrac{\rho_1(1-\rho_2)}{1-\rho_1^2}$, $\hat\phi_2=\dfrac{\rho_2-\rho_1^2}{1-\rho_1^2}$ | Yule–Walker AR(2) |
| $\hat\phi=\dfrac{\sum_{t=2}^nY_tY_{t-1}}{\sum_{t=2}^nY_{t-1}^2}$ | conditional least squares / MLE, AR(1) |
| $Q_{BP}=n\sum_{k=1}^h\hat\rho_k^2$, $Q_{LB}=n(n+2)\sum_{k=1}^h\dfrac{\hat\rho_k^2}{n-k}$, $\sim\chi^2_{h-p-q}$ | residual autocorrelation tests |
| $JB=\dfrac n6\left[\hat\beta_1^2+\dfrac{(\hat\beta_2-3)^2}{4}\right]\sim\chi^2_2$ | normality |
| $nR^2\sim\chi^2_m$ | Breusch–Pagan, White |

## Forecasting

| Formula | What it is |
|---|---|
| $\hat Y_n(l)=E(Y_{n+l}\mid Y_n,Y_{n-1},\dots)$ | minimum-MSE forecast |
| $e_n(l)=\sum_{i=0}^{l-1}\psi_ie_{n+l-i}$, $\text{Var}=\sigma^2\sum_{i<l}\psi_i^2\to\gamma_0$ | forecast error |
| $\hat Y_n(l)\pm1.96\,\sigma\sqrt{\sum_{i<l}\psi_i^2}$ | 95% prediction interval |
| $\hat Y_n(l)=\mu+\phi^l(y_n-\mu)$ | AR(1) forecast |
| $S_t=\alpha Y_t+(1-\alpha)S_{t-1}$; weights $\alpha(1-\alpha)^j$; mean age $\dfrac{1-\alpha}{\alpha}$ | simple exponential smoothing |
| $s_t=\alpha y_t+(1-\alpha)(s_{t-1}+b_{t-1})$, $b_t=\beta(s_t-s_{t-1})+(1-\beta)b_{t-1}$, $\hat y_{t+h}=s_t+hb_t$ | Holt |
| $U_2=\sqrt{\dfrac{\sum\left((f_{t+1}-a_{t+1})/a_t\right)^2}{\sum\left((a_{t+1}-a_t)/a_t\right)^2}}$ | Theil's U, $<1$ beats naive |

## Long Memory

| Formula | What it is |
|---|---|
| $\pi_j=\pi_{j-1}\dfrac{j-1-d}{j}$, $\psi_j=\psi_{j-1}\dfrac{j-1+d}{j}$ | weights of $(1-B)^d$ and $(1-B)^{-d}$ |
| $\rho_1=\dfrac{d}{1-d}$, $\rho_k=\rho_{k-1}\dfrac{k-1+d}{k-d}$, $\rho_k\sim Ck^{2d-1}$ | ARFIMA(0,d,0) ACF |
| stationary $d<0.5$, invertible $d>-0.5$, long memory $0<d<0.5$ | ranges of $d$ |
| $H=d+\tfrac12$ | Hurst exponent |
| $\text{Var}(\bar y)=\dfrac{\sigma^2}{n}\left[1+2\sum_{k=1}^{n-1}\left(1-\dfrac kn\right)\rho_k\right]$ | variance of the mean |
| $I(f)=\dfrac1T\left\lvert\sum_t y_te^{-i2\pi ft}\right\rvert^2$ | periodogram |
| $\log I(\lambda_k)=a+b\log\lambda_k$, $\hat d=-\hat b/2$, s.e. $\approx\dfrac{\pi}{\sqrt{24m}}$ | GPH |

## Multivariate

| Formula | What it is |
|---|---|
| $\text{Cov}(AX+b)=A\Sigma A'$, $\text{Var}(a'X)=a'\Sigma a\ge0$ | linear transforms |
| $\gamma_{ij}(l)=\text{Cov}(y_{i,t},y_{j,t+l})$, $\Gamma(-l)=\Gamma(l)'$ | cross-covariance |
| $\Gamma(0)=\Sigma+\Theta\Sigma\Theta'$, $\Gamma(1)=\Sigma\Theta'$, zero beyond | VMA(1), $e_t+\Theta e_{t-1}$ |
| $\mu=(I-\Phi)^{-1}\delta$, $\Gamma(0)=\Phi\Gamma(0)\Phi'+\Sigma$, $\Psi_j=\Phi^j$ | VAR(1) |
| stationary iff all eigenvalues of $\Phi$ satisfy $\lvert\lambda\rvert<1$ | VAR(1) stationarity |
| $\hat Y_{T+h}=\mu+\Phi^h(Y_T-\mu)$, $\text{MSE}(h)=\sum_{j<h}\Psi_j\Sigma\Psi_j'$ | VAR forecasting |

## Cointegration and Causality

| Formula | What it is |
|---|---|
| $\beta'Y_t\sim I(0)$ with $Y_t\sim I(1)$; rank $r$, $k-r$ common trends | cointegration |
| $\nabla Y_t=\alpha(\beta X_{t-1}-Y_{t-1})+\gamma\nabla X_t+\epsilon_t$ | ECM |
| $\alpha=1-a_1$, $\theta=\dfrac{b_0+b_1}{1-a_1}$, $\gamma=b_0$ | ADL(1,1) to ECM |
| half-life $=\dfrac{\ln0.5}{\ln(1-\alpha)}$ | speed of adjustment |
| EG 5% cv (2 variables) $\approx-3.34$ | Engle–Granger |
| $\lambda_{\text{trace}}(r)=-T\sum_{i>r}\ln(1-\hat\lambda_i)$, $\lambda_{\max}(r)=-T\ln(1-\hat\lambda_{r+1})$ | Johansen |
| $F=\dfrac{(RSS_R-RSS_U)/p}{RSS_U/(T-2p-1)}$, $W=T\,\dfrac{RSS_R-RSS_U}{RSS_U}\sim\chi^2_p$ | Granger causality |
| $Q=T\sum_{k=1}^K\hat\rho_{uv}^2(k)\sim\chi^2_K$ | Haugh–Pierce |
| $\text{FPE}=\dfrac{T+k}{T-k}\cdot\dfrac{RSS}{T}$ | Hsiao |

## Critical Values to Remember

| $\chi^2$ df | 1 | 2 | 3 | 4 | 5 | 10 |
|---|---|---|---|---|---|---|
| 5% critical value | 3.84 | 5.99 | 7.81 | 9.49 | 11.07 | 18.31 |

:::warn
**Sign conventions.** Most chapters write MA terms as $+\theta$. The forecasting chapter follows the slides' $-\theta$, so there ARMA(1,1) gives $\psi_j=\phi^{j-1}(\phi-\theta)$. Always say which convention you are using in an answer.
:::
