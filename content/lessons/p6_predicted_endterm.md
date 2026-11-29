**The night before the endterm.** This page has two parts. First, the real Midsem 2026 paper, solved the way the professor wants it written. Second, endterm questions **predicted in his style**, each with a full exam answer. Every formula here was checked numerically (by simulation or exact algebra) before it went on the page.

## How This Professor Writes Questions

The midsem paper (Sept 25, 2026, 30 marks) shows three habits. Expect them again.

1. **General symbols, not numbers.** Q2 was "derive the ACF of ARMA(2,2)" with $\phi_1, \phi_2, \theta_1, \theta_2$ left as letters, for 10 of the 30 marks. Practise every derivation with letters.
2. **Textbook notation (Shumway & Stoffer).** He writes $x_t$ for the series, $w_t$ for white noise, and MA terms with a **plus** sign. It is the same maths as on this site, with different letters.
3. **Apply an operator, look at what is left, repeat.** Q1 differenced and smoothed a trend; Q4 asked how many seasonal differences remove everything. The answer is always found by doing it once, writing out what remains, and doing it again.

| His paper | This site | Meaning |
|---|---|---|
| $x_t$ | $Y_t$ | the series |
| $w_t$, variance $\sigma_w^2$ | $e_t$ (or $a_t$ in Ch 8), $\sigma^2$ | white noise |
| $w_t + \theta_1 w_{t-1}$ | $e_t + \theta e_{t-1}$ (Ch 3–4) | MA part, plus sign |
| $\nabla x_t$ | $\nabla Y_t$ | $x_t - x_{t-1}$ |
| $\nabla_d x_t$ | $\nabla_{12} Y_t$ for $d = 12$ | $x_t - x_{t-d}$ |

:::warn
**Sign convention.** Chapter 8 (forecasting) writes MA terms with a **minus** sign ($a_t - \theta a_{t-1}$). His paper uses **plus**. Every MA formula flips sign between the two. In the exam, write one line saying which you use, for example "with $x_t = w_t + \theta w_{t-1}$".
:::

:::tip
**Tonight, in this order.**
0. If you haven't been through the slides yet, do that first, one deck at a time, with the [Slide Companion](/p7_slide_companion).
1. The four midsem questions below: cover each answer, write it yourself, then compare. (60 min)
2. The predicted questions E1–E8, same way. (2–3 hours)
3. [Mock Endterm](/p4_mock_endterm) Section B only. (60 min)
4. [Formula Sheet](/p5_formula_sheet) and the "Common mistakes" boxes of Chapters 6–11. (30 min)
5. Sleep. A rested brain does algebra; a tired one drops signs.
:::

## Midsem 2026, Solved

:::q M1 · $x_t = \beta_0 + \beta_1 t + w_t$, $w_t \sim WN(0, \sigma_w^2)$. (a) Is $x_t$ stationary? (b) Show $\nabla x_t$ is stationary. (c) Show the mean of $v_t = \frac13(x_{t-1} + x_t + x_{t+1})$ is $\beta_0 + \beta_1 t$. (d) Find the autocovariance and autocorrelation functions as functions of lag. [2.5 + 2.5 + 2 + 3]
:::ans
**(a)** Take expectations, using $E(w_t) = 0$:

$$E(x_t) = \beta_0 + \beta_1 t.$$

The mean **changes with $t$** (whenever $\beta_1 \neq 0$), so $x_t$ is **not stationary**. Its covariances are fine: $\text{Cov}(x_t, x_{t+h}) = \text{Cov}(w_t, w_{t+h})$, which is $\sigma_w^2$ at $h = 0$ and $0$ otherwise. Only the mean fails. Such a series is called **trend-stationary**.

**(b)** Subtract the equation at $t - 1$:

$$\begin{aligned} \nabla x_t &= \beta_0 + \beta_1 t + w_t \\ &\quad - \beta_0 - \beta_1(t-1) - w_{t-1} \\ &= \beta_1 + w_t - w_{t-1}. \end{aligned}$$

- Mean: $E(\nabla x_t) = \beta_1$, a constant.
- Lag 0: $\text{Var}(w_t - w_{t-1}) = \sigma_w^2 + \sigma_w^2 = 2\sigma_w^2$ (different-time shocks are uncorrelated).
- Lag 1: $\text{Cov}(w_t - w_{t-1},\ w_{t+1} - w_t)$. The only shared shock is $w_t$, with coefficients $+1$ and $-1$, so it is $-\sigma_w^2$.
- Lag $h \ge 2$: no shared shock, so $0$.

Mean constant and covariance depending only on $h$: **stationary**. It is an MA(1) with $\theta = -1$.

**(c)** Substitute $x_{t-1}$, $x_t$, $x_{t+1}$:

$$\begin{aligned} v_t &= \tfrac13\big[3\beta_0 + \beta_1\big((t-1) + t + (t+1)\big)\big] \\ &\quad + \tfrac13(w_{t-1} + w_t + w_{t+1}) \\ &= \beta_0 + \beta_1 t + \tfrac13(w_{t-1} + w_t + w_{t+1}). \end{aligned}$$

The $-1$ and $+1$ cancel, so taking $E$ gives $E(v_t) = \beta_0 + \beta_1 t$. A symmetric average passes a straight line through unchanged and averages the noise.

**(d)** The question most likely means $v_t$ (the series just defined). The trend is not random, so only the noise part matters:

$$\begin{aligned} \gamma_v(h) = \tfrac19\,\text{Cov}(&w_{t-1} + w_t + w_{t+1}, \\ &w_{t+h-1} + w_{t+h} + w_{t+h+1}). \end{aligned}$$

Each shock that appears in both brackets contributes $\sigma_w^2$; count them:

- $h = 0$: three shared ($w_{t-1}, w_t, w_{t+1}$), so $\gamma_v(0) = \frac{3\sigma_w^2}{9} = \frac{\sigma_w^2}{3}$.
- $h = 1$: two shared ($w_t, w_{t+1}$), so $\gamma_v(1) = \frac{2\sigma_w^2}{9}$.
- $h = 2$: one shared ($w_{t+1}$), so $\gamma_v(2) = \frac{\sigma_w^2}{9}$.
- $|h| \ge 3$: none, so $0$.

In one line, $\gamma_v(h) = \frac{(3 - |h|)\sigma_w^2}{9}$ for $|h| \le 2$. Divide by $\gamma_v(0) = \sigma_w^2/3$:

$$\rho_v(h) = \frac{3 - |h|}{3}: \quad 1,\ \tfrac23,\ \tfrac13,\ 0, \dots$$

If instead he meant $\nabla x_t$ from part (b): $\rho(1) = \frac{-\sigma_w^2}{2\sigma_w^2} = -\frac12$, and $\rho(h) = 0$ for $h \ge 2$. When a part is ambiguous, **write which series you are answering for**, or answer both.
:::
:::

:::q M2 · Derive the autocovariance and autocorrelation functions of the stationary ARMA(2,2) process $x_t = \phi_1 x_{t-1} + \phi_2 x_{t-2} + w_t + \theta_1 w_{t-1} + \theta_2 w_{t-2}$. [10]
:::ans
**Assumptions.** $w_t \sim WN(0, \sigma_w^2)$; the process is stationary and causal with mean 0, so it has the MA($\infty$) form $x_t = \sum_{j \ge 0}\psi_j w_{t-j}$.

**Step 1. ψ-weights.** Write the model as $\phi(B)x_t = \theta(B)w_t$, so $\phi(B)\psi(B) = \theta(B)$:

$$\begin{aligned} &(1 - \phi_1 B - \phi_2 B^2) \\ &\quad\times(\psi_0 + \psi_1 B + \psi_2 B^2 + \cdots) \\ &= 1 + \theta_1 B + \theta_2 B^2. \end{aligned}$$

Match powers of $B$:

- $B^0$: $\psi_0 = 1$.
- $B^1$: $\psi_1 - \phi_1 = \theta_1$, so $\psi_1 = \phi_1 + \theta_1$.
- $B^2$: $\psi_2 - \phi_1\psi_1 - \phi_2 = \theta_2$, so $\psi_2 = \phi_1\psi_1 + \phi_2 + \theta_2$.
- $B^j$, $j \ge 3$: $\psi_j = \phi_1\psi_{j-1} + \phi_2\psi_{j-2}$.

**Step 2. The key fact.** $x_{t-h} = \sum_i \psi_i w_{t-h-i}$ contains $w_{t-j}$ only if $j \ge h$, with weight $\psi_{j-h}$. So

$$E(w_{t-j}\,x_{t-h}) = \begin{cases} \sigma_w^2\,\psi_{j-h}, & j \ge h \\ 0, & j < h. \end{cases}$$

When $j < h$, $w_{t-j}$ is a future shock for $x_{t-h}$.

**Step 3. Multiply by $x_{t-h}$ and take expectations.** Using $\gamma(-k) = \gamma(k)$:

$$\begin{aligned} \gamma(h) &= \phi_1\gamma(h-1) + \phi_2\gamma(h-2) \\ &\quad + E(w_t x_{t-h}) + \theta_1 E(w_{t-1}x_{t-h}) \\ &\quad + \theta_2 E(w_{t-2}x_{t-h}). \end{aligned}$$

Apply Step 2 at each lag:

$$\begin{aligned} h = 0:&\quad \gamma(0) = \phi_1\gamma(1) + \phi_2\gamma(2) + c_0 \\ h = 1:&\quad \gamma(1) = \phi_1\gamma(0) + \phi_2\gamma(1) + c_1 \\ h = 2:&\quad \gamma(2) = \phi_1\gamma(1) + \phi_2\gamma(0) + c_2 \end{aligned}$$

$$c_0 = \sigma_w^2(1 + \theta_1\psi_1 + \theta_2\psi_2)$$

$$c_1 = \sigma_w^2(\theta_1 + \theta_2\psi_1), \qquad c_2 = \sigma_w^2\theta_2$$

and for $h \ge 3$ every shock term is a future shock, so

$$\gamma(h) = \phi_1\gamma(h-1) + \phi_2\gamma(h-2).$$

**Step 4. Solve the three equations.** From $h = 1$:

$$\gamma(1) = \frac{\phi_1\gamma(0) + c_1}{1 - \phi_2}.$$

Substitute $h = 2$ into $h = 0$, then this $\gamma(1)$:

$$\gamma(0) = \frac{N}{D}, \quad\text{where}$$

$$N = \phi_1(1 + \phi_2)c_1 + (1 - \phi_2)(c_0 + \phi_2 c_2),$$

$$D = (1 + \phi_2)\big[(1 - \phi_2)^2 - \phi_1^2\big],$$

and then $\gamma(2) = \phi_1\gamma(1) + \phi_2\gamma(0) + c_2$.

**Check.** With $\theta_1 = \theta_2 = 0$: $c_0 = \sigma_w^2$, $c_1 = c_2 = 0$, and $\gamma(0) = \frac{(1 - \phi_2)\sigma_w^2}{(1 + \phi_2)[(1 - \phi_2)^2 - \phi_1^2]}$, the AR(2) variance.

**Step 5. ACF.** Divide by $\gamma(0)$: $\rho(1) = \gamma(1)/\gamma(0)$, $\rho(2) = \gamma(2)/\gamma(0)$, and for $h \ge 3$

$$\rho(h) = \phi_1\rho(h-1) + \phi_2\rho(h-2).$$

**Shape.** The MA part only changes the first $q = 2$ values. After that the AR recursion takes over: damped exponentials if the roots of $1 - \phi_1 z - \phi_2 z^2$ are real, a damped sine wave if they are complex. The ACF **tails off**; it never cuts off.

**Alternative (also accepted).** $\gamma(h) = \sigma_w^2\sum_{j \ge 0}\psi_j\psi_{j+h}$, using the ψ's of Step 1.

See [Multiply and Take Expectations](/04_2_ar2_yule_walker) and [ARMA(1,1)](/04_3_arma_weights) for the same moves on smaller models.
:::
:::

:::q M3 · Check for parameter redundancy, and reduce where possible: (1) $x_t = 0.8x_{t-1} - 0.15x_{t-2} + w_t - 0.3w_{t-1}$; (2) $x_t = x_{t-1} - 0.5x_{t-2} + w_t - w_{t-1}$. [3]
:::ans
**Method.** Write each model as $\phi(B)x_t = \theta(B)w_t$, factor both polynomials, and cancel any **common factor**. A shared factor means the model has more parameters than it needs.

**Model (1).** $(1 - 0.8B + 0.15B^2)x_t = (1 - 0.3B)w_t$.

Roots of $1 - 0.8z + 0.15z^2 = 0$:

$$\begin{aligned} z &= \frac{0.8 \pm \sqrt{0.64 - 0.6}}{0.3} \\ &= \frac{0.8 \pm 0.2}{0.3} = \frac{10}{3} \text{ or } 2. \end{aligned}$$

So $1 - 0.8B + 0.15B^2 = (1 - 0.3B)(1 - 0.5B)$. Check: $1 - 0.5B - 0.3B + 0.15B^2$ ✓.

The MA polynomial $1 - 0.3B$ has root $z = 10/3$, **shared** with the AR side. Cancel $(1 - 0.3B)$:

$$\begin{aligned} (1 - 0.5B)x_t &= w_t \\ x_t &= 0.5x_{t-1} + w_t. \end{aligned}$$

**Redundant**: the ARMA(2,1) is really an **AR(1)**.

**Model (2).** $(1 - B + 0.5B^2)x_t = (1 - B)w_t$.

Roots of $1 - z + 0.5z^2 = 0$: $z = 1 \pm \sqrt{1 - 2} = 1 \pm i$, with $|z| = \sqrt2 > 1$ (stationary, but no real factor).

The MA root is $z = 1$. Is $(1 - B)$ a factor of the AR side? Put $z = 1$: $1 - 1 + 0.5 = 0.5 \neq 0$, so **no**.

**No common factor, no redundancy.** It stays ARMA(2,1). (It is stationary, but **not invertible**: its MA root lies on the unit circle.)
:::
:::

:::q M4 · $x_t = t^3 + (1 + t + t^2)S_t + w_t$ with $S_{t-d} = S_t$. (a) Compute $\nabla_d x_t$. (b) With $\nabla_d^r x_t = \nabla_d(\nabla_d^{r-1}x_t)$, find the minimum $r$ for which $\nabla_d^r x_t$ contains no trend or seasonal component. [2 + 5]
:::ans
**The one fact used throughout.** $\nabla_d x_t = x_t - x_{t-d}$, and $S_{t-d} = S_t$. So for any polynomial $p(t)$:

$$\begin{aligned} \nabla_d\big[p(t)S_t\big] &= p(t)S_t - p(t-d)S_{t-d} \\ &= \big[p(t) - p(t-d)\big]S_t. \end{aligned}$$

The seasonal factor stays; its **coefficient** is differenced. Differencing a polynomial lowers its degree by one.

**(a)** Difference each piece:

- $t^3 - (t-d)^3 = 3dt^2 - 3d^2t + d^3$.
- $(1 + t + t^2) - \big(1 + (t-d) + (t-d)^2\big) = d + 2dt - d^2$.

$$\begin{aligned} \nabla_d x_t &= 3dt^2 - 3d^2t + d^3 \\ &\quad + (d + 2dt - d^2)S_t \\ &\quad + w_t - w_{t-d}. \end{aligned}$$

There is still a quadratic trend and a seasonal term with a linear coefficient.

**(b)** Apply $\nabla_d$ again.

- $r = 2$: trend $\to 6d^2t - 6d^3$ (linear). Seasonal: $(d + 2dt - d^2) - (d + 2d(t-d) - d^2) = 2d^2$, so $2d^2 S_t$. A **constant times $S_t$ is still seasonal**: it repeats every $d$. Not done.
- $r = 3$: trend $\to 6d^2 \cdot d = 6d^3$, a constant. Seasonal: $2d^2S_t - 2d^2S_{t-d} = 0$.

$$\nabla_d^3 x_t = 6d^3 + (1 - B^d)^3 w_t.$$

A constant plus a stationary MA: no trend, no seasonality. **Minimum $r = 3$.**

**General rule.** For $x_t = (\text{degree } m) + (\text{degree } k)\cdot S_t + w_t$, you need $r = \max(m,\ k+1)$. The trend needs $m$ differences to become a constant. The seasonal part needs $k$ to make its coefficient constant, plus **one more** to remove $cS_t$. Here $\max(3, 3) = 3$.

**About the printed definition.** The paper writes $\nabla(\nabla_d^{r-1}x_t)$ with a plain $\nabla$. Read literally, no $r$ works: $\nabla(cS_t) = c(S_t - S_{t-1})$, which is still seasonal. Say in one line that you read it as $\nabla_d$, then answer. See [Cycles, Seasonality and Seasonal Differencing](/06_4_cycles_seasonality).
:::
:::

## Predicted Endterm Questions

These follow the same pattern on the endterm syllabus (Chapters 6–11): letters instead of numbers, his notation, and "do it, look, do it again". Throughout, $w_t \sim WN(0, \sigma_w^2)$.

:::q E1 · Random walk with drift. $x_t = \delta + x_{t-1} + w_t$, $x_0 = 0$. (a) Show $x_t = \delta t + \sum_{j=1}^t w_j$ and find its mean, variance and $\text{Cov}(x_s, x_t)$. Is it stationary? (b) Show $\nabla x_t$ is stationary. (c) Find $\text{Corr}(x_t, x_{t+h})$ and explain what it does to the sample ACF. (d) Write the Dickey–Fuller regression for testing a unit root and state $H_0$.
:::ans
**(a) Unroll.** Substitute the equation into itself:

$$\begin{aligned} x_t &= \delta + x_{t-1} + w_t \\ &= 2\delta + x_{t-2} + w_{t-1} + w_t \\ &= \cdots = t\delta + x_0 + \sum_{j=1}^t w_j \\ &= \delta t + \sum_{j=1}^t w_j. \end{aligned}$$

- Mean: $E(x_t) = \delta t$.
- Variance: the $t$ shocks are uncorrelated, so $\text{Var}(x_t) = t\sigma_w^2$.
- Covariance ($s \le t$): $x_s$ and $x_t$ share $w_1, \dots, w_s$, so $\text{Cov}(x_s, x_t) = s\sigma_w^2 = \min(s,t)\,\sigma_w^2$.

Mean and variance both grow with $t$: **not stationary** (even when $\delta = 0$, the variance grows).

**(b)** $\nabla x_t = x_t - x_{t-1} = \delta + w_t$. Mean $\delta$, variance $\sigma_w^2$, covariance 0 at every lag $h \ne 0$: white noise around $\delta$, so **stationary**.

**(c)**

$$\begin{aligned} \text{Corr}(x_t, x_{t+h}) &= \frac{t\sigma_w^2}{\sqrt{t\sigma_w^2\,(t+h)\sigma_w^2}} \\ &= \sqrt{\frac{t}{t+h}}. \end{aligned}$$

For large $t$ this stays close to 1 for many lags (with $t = 100$, $h = 10$: $\sqrt{100/110} = 0.95$). The sample ACF of a random walk therefore **decays very slowly**, which is the usual sign that you should difference.

**(d)** Start from $x_t = \delta + \phi x_{t-1} + w_t$ and subtract $x_{t-1}$:

$$\nabla x_t = \delta + \gamma x_{t-1} + w_t, \qquad \gamma = \phi - 1.$$

$H_0: \gamma = 0$ (unit root, $\phi = 1$) against $H_1: \gamma < 0$ (stationary). Compare $t = \hat\gamma/\text{se}(\hat\gamma)$ with **Dickey–Fuller** critical values, not the $t$-table: under $H_0$ the regressor $x_{t-1}$ is non-stationary. See [Unit Roots](/06_2_unit_roots) and [Unit-Root Tests](/06_3_unit_root_tests).

**Contrast with M1.** $\beta_0 + \beta_1 t + w_t$ also has a linear mean, but its variance is constant. Detrend that one; difference the random walk. Differencing the trend-stationary series gives $\beta_1 + w_t - w_{t-1}$, an MA(1) with $\theta = -1$ (non-invertible, $\rho(1) = -\frac12$): the fingerprint of **over-differencing**.
:::
:::

:::q E2 · Forecasting ARMA(1,1). $x_t = \phi x_{t-1} + w_t + \theta w_{t-1}$, $|\phi| < 1$, with data up to time $n$. (a) Find the ψ-weights. (b) Find $\hat x_n(1)$ and $\hat x_n(m)$ for $m \ge 2$. (c) Show the $m$-step forecast-error variance is $P_n(m) = \sigma_w^2\big[1 + (\phi + \theta)^2\frac{1 - \phi^{2(m-1)}}{1 - \phi^2}\big]$ and find its limit. (d) Give a 95% prediction interval.
:::ans
**(a)** Match powers in $(1 - \phi B)\psi(B) = 1 + \theta B$:

- $B^1$: $\psi_1 - \phi = \theta$, so $\psi_1 = \phi + \theta$.
- $B^j$, $j \ge 2$: $\psi_j = \phi\psi_{j-1}$, so $\psi_j = \phi^{j-1}(\phi + \theta)$.

**(b)** Write the model at $n + 1$: $x_{n+1} = \phi x_n + w_{n+1} + \theta w_n$. Take $E(\cdot \mid \text{data})$: the future shock $w_{n+1}$ becomes 0, and $x_n$, $w_n$ are known (in practice $w_n$ is the last residual):

$$\hat x_n(1) = \phi x_n + \theta w_n.$$

For $m \ge 2$ both shocks are in the future:

$$\hat x_n(m) = \phi\,\hat x_n(m-1) = \phi^{m-1}\hat x_n(1).$$

The forecasts decay geometrically to the mean 0. (With a mean $\mu$, use $x - \mu$ throughout.)

**(c)** From the MA($\infty$) form, the forecast error is made of the future shocks only:

$$x_{n+m} - \hat x_n(m) = \sum_{j=0}^{m-1}\psi_j\,w_{n+m-j}.$$

The shocks are uncorrelated, so

$$\begin{aligned} P_n(m) &= \sigma_w^2\sum_{j=0}^{m-1}\psi_j^2 \\ &= \sigma_w^2\Big[1 + (\phi + \theta)^2\sum_{j=1}^{m-1}\phi^{2(j-1)}\Big] \\ &= \sigma_w^2\Big[1 + (\phi + \theta)^2\,\frac{1 - \phi^{2(m-1)}}{1 - \phi^2}\Big]. \end{aligned}$$

(The last step is a geometric series with ratio $\phi^2$.) As $m \to \infty$, $\phi^{2(m-1)} \to 0$:

$$\begin{aligned} P_n(\infty) &= \sigma_w^2\,\frac{1 - \phi^2 + \phi^2 + 2\phi\theta + \theta^2}{1 - \phi^2} \\ &= \sigma_w^2\,\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2} = \gamma(0). \end{aligned}$$

Far ahead, the forecast error is as large as the series' own variance: you know nothing beyond the mean.

**(d)** $\hat x_n(m) \pm 1.96\sqrt{P_n(m)}$ (assuming normal shocks). The interval widens with $m$ and levels off at $\pm 1.96\sqrt{\gamma(0)}$. See [The Best Forecast and Its Error](/08_1_mmse_forecasts).
:::
:::

:::q E3 · Exponential smoothing is a model. For the IMA(1,1) $x_t = x_{t-1} + w_t - \lambda w_{t-1}$, $|\lambda| < 1$: (a) show $\hat x_{n+1} = (1 - \lambda)x_n + \lambda\hat x_n$; (b) unroll it and find the weights; (c) find the ψ-weights and $P_n(m)$.
:::ans
**(a)** Write the model at $n + 1$ and take $E(\cdot \mid \text{data})$; the future shock becomes 0:

$$\hat x_{n+1} = x_n - \lambda w_n.$$

The one-step forecast error is exactly the new shock: $w_n = x_n - \hat x_n$. Substitute:

$$\begin{aligned} \hat x_{n+1} &= x_n - \lambda(x_n - \hat x_n) \\ &= (1 - \lambda)x_n + \lambda\hat x_n. \end{aligned}$$

This is **simple exponential smoothing** with $\alpha = 1 - \lambda$.

**(b)** Substitute the rule into itself:

$$\begin{aligned} \hat x_{n+1} &= (1 - \lambda)x_n \\ &\quad + \lambda\big[(1 - \lambda)x_{n-1} + \lambda\hat x_{n-1}\big] \\ &= (1 - \lambda)\sum_{j \ge 0}\lambda^j x_{n-j}. \end{aligned}$$

The weights $(1 - \lambda)\lambda^j$ fall geometrically and sum to $(1 - \lambda)\cdot\frac{1}{1 - \lambda} = 1$: an **exponentially weighted moving average**. For $m \ge 2$ the forecast stays flat: $\hat x_n(m) = \hat x_{n+1}$.

**(c)** Match powers in $(1 - B)\psi(B) = 1 - \lambda B$: $\psi_1 - 1 = -\lambda$, so $\psi_1 = 1 - \lambda$; then $\psi_j = \psi_{j-1} = 1 - \lambda$ for all $j \ge 1$. So

$$\begin{aligned} P_n(m) &= \sigma_w^2\sum_{j=0}^{m-1}\psi_j^2 \\ &= \sigma_w^2\big[1 + (m-1)(1 - \lambda)^2\big]. \end{aligned}$$

It grows **linearly** with $m$ and never levels off, because the model has a unit root. Compare E2(c). See [Exponential Smoothing](/08_3_exponential_smoothing).
:::
:::

:::q E4 · Long memory. $(1 - B)^d x_t = w_t$ with $|d| < \frac12$. (a) Show the π-weights of $(1 - B)^d = \sum_j \pi_j B^j$ satisfy $\pi_j = \pi_{j-1}\frac{j - 1 - d}{j}$, and give the ψ-weights. (b) Given $\rho(h) = \frac{\Gamma(h + d)\Gamma(1 - d)}{\Gamma(h - d + 1)\Gamma(d)}$, show $\rho(1) = \frac{d}{1 - d}$ and find the recursion for $\rho(h)$. (c) Why is $d < \frac12$ needed, and when is the process long memory? Relate $d$ to $H$. (d) Numbers for $d = 0.3$.
:::ans
**(a)** By the binomial series, the coefficient of $B^j$ in $(1 - B)^d$ is

$$\begin{aligned} \pi_j &= (-1)^j\binom{d}{j} \\ &= (-1)^j\frac{d(d-1)\cdots(d-j+1)}{j!}. \end{aligned}$$

Divide consecutive terms: $\frac{\pi_j}{\pi_{j-1}} = -\frac{d - j + 1}{j} = \frac{j - 1 - d}{j}$. So $\pi_0 = 1$, $\pi_1 = -d$, $\pi_2 = -\frac{d(1-d)}{2}$, and so on.

$x_t = (1 - B)^{-d}w_t$, so the ψ-weights are the same with $d$ replaced by $-d$:

$$\psi_0 = 1, \qquad \psi_j = \psi_{j-1}\,\frac{j - 1 + d}{j}.$$

**(b)** Put $h = 1$ and use $\Gamma(x + 1) = x\Gamma(x)$, so $\Gamma(1 + d) = d\,\Gamma(d)$ and $\Gamma(2 - d) = (1 - d)\Gamma(1 - d)$:

$$\rho(1) = \frac{d\,\Gamma(d)\,\Gamma(1 - d)}{(1 - d)\Gamma(1 - d)\,\Gamma(d)} = \frac{d}{1 - d}.$$

Divide $\rho(h)$ by $\rho(h-1)$; the constants cancel and the same identity gives

$$\rho(h) = \rho(h-1)\,\frac{h - 1 + d}{h - d}.$$

**(c)** For large $j$, $\psi_j \approx \frac{j^{d-1}}{\Gamma(d)}$. The variance is $\sigma_w^2\sum\psi_j^2$, and $\sum j^{2(d-1)}$ is finite only when $2(d - 1) < -1$, that is $d < \frac12$: **that is the stationarity condition**. Similarly $\rho(h) \approx C\,h^{2d-1}$, a slow **power-law** decay, not geometric.

- $0 < d < \frac12$: $2d - 1 > -1$, so $\sum_h \rho(h) = \infty$. **Long memory** (persistent).
- $d = 0$: white noise.
- $-\frac12 < d < 0$: $\sum|\rho(h)| < \infty$ and $\rho(1) < 0$. Anti-persistent.

Hurst exponent: $H = d + \frac12$; long memory means $\frac12 < H < 1$.

**(d)** $d = 0.3$:

- $\pi$: $-0.3$, then $-0.3 \times \frac{0.7}{2} = -0.105$, then $-0.105 \times \frac{1.7}{3} = -0.0595$.
- $\psi$: $0.3$, then $0.3 \times \frac{1.3}{2} = 0.195$, then $0.195 \times \frac{2.3}{3} = 0.1495$.
- $\rho(1) = \frac{0.3}{0.7} = 0.429$, $\rho(2) = 0.429 \times \frac{1.3}{1.7} = 0.328$.
- $H = 0.8$, and $\rho(h)$ decays like $h^{-0.4}$.

See [Fractional Differencing and ARFIMA](/09_2_arfima) and [Hurst](/09_3_hurst).
:::
:::

:::q E5 · Bivariate VAR(1). $\mathbf{x}_t = \boldsymbol\delta + \Phi\mathbf{x}_{t-1} + \mathbf{w}_t$, $\Phi = \begin{pmatrix} a & b \\ 0 & c \end{pmatrix}$, $\text{Cov}(\mathbf{w}_t) = \Sigma = \begin{pmatrix} \sigma_{11} & \sigma_{12} \\ \sigma_{12} & \sigma_{22} \end{pmatrix}$. (a) Find the mean. (b) State and justify the stationarity condition. (c) Derive every entry of $\Gamma(0)$. (d) Give $\Gamma$ at lag $h$. (e) Which series Granger-causes which?
:::ans
**(a)** Take $E$ of both sides with stationarity, $E(\mathbf x_t) = E(\mathbf x_{t-1}) = \boldsymbol\mu$:

$$\boldsymbol\mu = \boldsymbol\delta + \Phi\boldsymbol\mu \;\Rightarrow\; \boldsymbol\mu = (I - \Phi)^{-1}\boldsymbol\delta.$$

**(b)** Unroll the centred process: $\mathbf x_t - \boldsymbol\mu = \sum_{j \ge 0}\Phi^j\mathbf w_{t-j}$. This converges only if $\Phi^j \to 0$, which happens exactly when **every eigenvalue of $\Phi$ has modulus below 1**. $\Phi$ is triangular, so its eigenvalues are the diagonal entries: the condition is $|a| < 1$ and $|c| < 1$.

**(c)** Work with centred values. Row by row, $x_{1t} = a x_{1,t-1} + b x_{2,t-1} + w_{1t}$ and $x_{2t} = c x_{2,t-1} + w_{2t}$. The past values are uncorrelated with the new shocks ([future news](/03_4_future_news)).

1. **$\gamma_{22}$.** Take Var of the second row: $\gamma_{22} = c^2\gamma_{22} + \sigma_{22}$, so
$$\gamma_{22} = \frac{\sigma_{22}}{1 - c^2}.$$
2. **$\gamma_{12}$.** Take Cov of the two rows; only the pairs below survive:
$$\begin{aligned} \gamma_{12} &= \text{Cov}(a x_{1,t-1} + b x_{2,t-1} + w_{1t}, \\ &\qquad\quad c x_{2,t-1} + w_{2t}) \\ &= ac\,\gamma_{12} + bc\,\gamma_{22} + \sigma_{12}, \end{aligned}$$
so
$$\gamma_{12} = \frac{bc\,\gamma_{22} + \sigma_{12}}{1 - ac}.$$
3. **$\gamma_{11}$.** Take Var of the first row (variance of a sum):
$$\gamma_{11} = a^2\gamma_{11} + 2ab\,\gamma_{12} + b^2\gamma_{22} + \sigma_{11},$$
so
$$\gamma_{11} = \frac{b^2\gamma_{22} + 2ab\,\gamma_{12} + \sigma_{11}}{1 - a^2}.$$

In matrix form this is $\Gamma(0) = \Phi\,\Gamma(0)\,\Phi' + \Sigma$.

*Numbers:* $a = 0.6$, $b = 0.4$, $c = 0.5$, $\sigma_{11} = 1$, $\sigma_{12} = 0.3$, $\sigma_{22} = 2$ give $\gamma_{22} = 2/0.75 = 2.667$, $\gamma_{12} = (0.533 + 0.3)/0.7 = 1.190$, $\gamma_{11} = (0.427 + 0.571 + 1)/0.64 = 3.122$.

**(d)** Write the VAR at $t + h$, post-multiply by $(\mathbf x_t - \boldsymbol\mu)'$ and take $E$. For $h \ge 1$ the shock $\mathbf w_{t+h}$ is future news and drops:

$$E[(\mathbf x_{t+h} - \boldsymbol\mu)(\mathbf x_t - \boldsymbol\mu)'] = \Phi^h\,\Gamma(0).$$

(In the slides' convention $\Gamma(h) = E[\mathbf x_t\mathbf x_{t+h}']$, take the transpose: $\Gamma(0)(\Phi')^h$.) The cross-covariances decay geometrically and never cut off.

**(e)** $b \ne 0$: past $x_2$ helps predict $x_1$, so **$x_2$ Granger-causes $x_1$**. The $(2,1)$ entry is 0, so $x_1$ does not Granger-cause $x_2$. See [VAR](/10_4_var).
:::
:::

:::q E6 · Vector MA(1). $\mathbf x_t = \mathbf w_t + \Theta\mathbf w_{t-1}$, $\text{Cov}(\mathbf w_t) = \Sigma$. (a) Derive $\Gamma(0)$. (b) Derive $\Gamma(1) = E[\mathbf x_t\mathbf x_{t+1}']$ and $\Gamma(h)$ for $h \ge 2$. (c) How is $\Gamma(-1)$ related to $\Gamma(1)$? (d) When can it be written as a VAR($\infty$)?
:::ans
**(a)** Mean 0. Multiply out, keeping the matrix order:

$$\begin{aligned} \Gamma(0) &= E[(\mathbf w_t + \Theta\mathbf w_{t-1})(\mathbf w_t + \Theta\mathbf w_{t-1})'] \\ &= E[\mathbf w_t\mathbf w_t'] + \Theta E[\mathbf w_{t-1}\mathbf w_{t-1}']\Theta' \\ &\quad + (\text{cross terms} = 0) \\ &= \Sigma + \Theta\Sigma\Theta'. \end{aligned}$$

The cross terms vanish because shocks at different times are uncorrelated.

**(b)** $\mathbf x_{t+1} = \mathbf w_{t+1} + \Theta\mathbf w_t$. The only shock in both $\mathbf x_t$ and $\mathbf x_{t+1}$ is $\mathbf w_t$:

$$\begin{aligned} \Gamma(1) &= E[\mathbf w_t(\Theta\mathbf w_t)'] \\ &= E[\mathbf w_t\mathbf w_t']\Theta' = \Sigma\Theta'. \end{aligned}$$

For $h \ge 2$, $\mathbf x_t$ and $\mathbf x_{t+h}$ share no shock, so $\Gamma(h) = 0$. The VMA(1) **cuts off after lag 1**, just like the scalar MA(1).

**(c)** $\Gamma(-1) = E[\mathbf x_t\mathbf x_{t-1}'] = \Gamma(1)' = \Theta\Sigma$. Matrices are not symmetric in the lag: $\Gamma(-h) = \Gamma(h)'$.

**(d)** Solve for the shock and substitute repeatedly: $\mathbf w_t = \mathbf x_t - \Theta\mathbf w_{t-1}$, so

$$\mathbf w_t = \sum_{j \ge 0}(-\Theta)^j\mathbf x_{t-j}.$$

This converges when every eigenvalue of $\Theta$ has modulus below 1 (**invertible**). Then the VMA(1) is a VAR($\infty$) with coefficient matrices $-(-\Theta)^j$, whose signs alternate. Correlations divide each entry by the two standard deviations involved, $\rho_{ij}(h) = \gamma_{ij}(h)/\sqrt{\gamma_{ii}(0)\gamma_{jj}(0)}$. See [VMA](/10_3_vma).
:::
:::

:::q E7 · Cointegration. $x_t = x_{t-1} + u_t$ and $y_t = \beta x_t + v_t$, where $u_t$, $v_t$ are independent white noises. (a) Show both series are I(1). (b) Show they are cointegrated and give the cointegrating vector. (c) Derive the error correction form for $\nabla y_t$. (d) What goes wrong if $y_t$ were instead an independent random walk and you regressed $y$ on $x$?
:::ans
**(a)** $x_t$ is a random walk: $\text{Var}(x_t) = t\sigma_u^2$ grows, and $\nabla x_t = u_t$ is stationary. So $x_t \sim I(1)$.

For $y_t$: $\text{Var}(y_t) = \beta^2 t\sigma_u^2 + \sigma_v^2$ grows (for $\beta \ne 0$), so it is not stationary. Difference it:

$$\begin{aligned} \nabla y_t &= \beta\nabla x_t + v_t - v_{t-1} \\ &= \beta u_t + v_t - v_{t-1}. \end{aligned}$$

This is white noise plus an MA(1), which is stationary. So $y_t \sim I(1)$.

**(b)** $y_t - \beta x_t = v_t$, which is white noise: I(0). Both series are I(1), yet this combination is I(0), so they are **cointegrated** with cointegrating vector $(1, -\beta)'$. They share one stochastic trend, $x_t$, and $v_t$ is the deviation from the long-run relation $y = \beta x$.

**(c)** Subtract $y_{t-1}$ and use $x_t = x_{t-1} + \nabla x_t$:

$$\begin{aligned} \nabla y_t &= \beta x_t + v_t - y_{t-1} \\ &= \beta\nabla x_t + \beta x_{t-1} - y_{t-1} + v_t \\ &= \beta\nabla x_t - (y_{t-1} - \beta x_{t-1}) + v_t. \end{aligned}$$

Read it: $\beta\nabla x_t$ is the short-run response, and $-(y_{t-1} - \beta x_{t-1})$ is the **error correction term**. If $y$ was above its long-run value last period, it is pulled back down. The adjustment coefficient here is $-1$: the whole gap closes in one period. (Granger representation theorem: cointegration always gives such a form.)

**(d)** Two independent random walks have no true relation, yet OLS of one on the other typically gives a "significant" slope, a high $R^2$ and a Durbin–Watson statistic near 0: a **spurious regression**. The residual is itself I(1), so the usual $t$ and $F$ distributions do not apply. Test the residuals for a unit root (Engle–Granger) before trusting a levels regression. See [Spurious Regression and Cointegration](/11_1_spurious_cointegration) and [ECM](/11_2_ecm).
:::
:::

:::q E8 · Redundancy and classification. Reduce each model and classify it as ARIMA$(p, d, q)$: (a) $x_t = 0.1x_{t-1} + 0.12x_{t-2} + w_t + 0.1w_{t-1} - 0.06w_{t-2}$; (b) $x_t = 1.5x_{t-1} - 0.5x_{t-2} + w_t - 0.5w_{t-1}$.
:::ans
**Order of work:** factor both sides, cancel common factors, *then* look for $(1 - B)$ factors, then check the rest.

**(a)** $(1 - 0.1B - 0.12B^2)x_t = (1 + 0.1B - 0.06B^2)w_t$.

- AR roots: $1 - 0.1z - 0.12z^2 = 0$ gives $z = 2.5$ and $z = -\frac{10}{3}$, so $1 - 0.1B - 0.12B^2 = (1 - 0.4B)(1 + 0.3B)$. Check: $1 + 0.3B - 0.4B - 0.12B^2$ ✓.
- MA roots: $1 + 0.1z - 0.06z^2 = 0$ gives $z = 5$ and $z = -\frac{10}{3}$, so $1 + 0.1B - 0.06B^2 = (1 + 0.3B)(1 - 0.2B)$. Check: $1 - 0.2B + 0.3B - 0.06B^2$ ✓.
- Common factor $(1 + 0.3B)$. Cancel it:

$$\begin{aligned} (1 - 0.4B)x_t &= (1 - 0.2B)w_t \\ x_t &= 0.4x_{t-1} + w_t - 0.2w_{t-1}. \end{aligned}$$

**ARIMA(1,0,1)**, stationary ($|z| = 2.5 > 1$) and invertible ($|z| = 5 > 1$).

**(b)** $(1 - 1.5B + 0.5B^2)x_t = (1 - 0.5B)w_t$.

- AR side: put $z = 1$: $1 - 1.5 + 0.5 = 0$, so $(1 - B)$ is a factor: $1 - 1.5B + 0.5B^2 = (1 - B)(1 - 0.5B)$. Check: $1 - 0.5B - B + 0.5B^2$ ✓.
- Common factor $(1 - 0.5B)$ with the MA side. Cancel it:

$$(1 - B)x_t = w_t: \quad x_t = x_{t-1} + w_t.$$

A **random walk**, ARIMA(0,1,0). Before cancelling it looked like an ARMA(2,1) with a unit root; the honest model has no AR or MA terms at all. See [The Backshift Operator, Stationarity and Invertibility](/04_1_backshift_roots).
:::
:::

## Exam Habits That Win Marks Here

:::key
- **State assumptions in one line:** white noise variance, zero mean (or work with $x - \mu$), stationary/causal, which MA sign convention.
- **Give a reason for every term that vanishes:** "$E(w_t x_{t-1}) = 0$ since $x_{t-1}$ depends only on shocks before $t$."
- **Number the steps and name the rule** (variance of a sum, future news, match powers of $B$).
- **Check a special case** at the end, e.g. set $\theta = 0$ and get the AR formula back. It takes one line and catches sign errors.
- **If a part is ambiguous or has a typo, say how you read it**, then answer (M1(d), M4(b)).
- **For "how many differences" questions, write out what is left after each one.** Stop only when nothing depends on $t$ and nothing repeats with the season.
:::
