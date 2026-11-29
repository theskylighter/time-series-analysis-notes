**ARIMA is "difference $d$ times, then fit an ARMA". SARIMA adds the same idea one year apart: seasonal AR and MA polynomials in $B^s$, multiplied onto the regular ones. The airline model, the most famous SARIMA, has an ACF you can derive in a few lines with shock bookkeeping.** This lesson builds the notation, the cross terms, the airline ACF and its one-step forecast.

*You need:* [3.1 Shock Bookkeeping](/03_1_shock_bookkeeping), [6.2 Unit Roots](/06_2_unit_roots) and [6.4 Seasonal Differencing](/06_4_cycles_seasonality).

## The Problem: Monthly Data with Trend and Seasonality

Log airline passengers trend upward **and** repeat every 12 months. After $\nabla$ and $\nabla_{12}$ ([Cycles, Seasonality and Seasonal Differencing](/06_4_cycles_seasonality)) the series is stationary, but its ACF has spikes at lags 1, 11, 12 and 13. An ordinary ARMA that reaches lag 13 would need 13 MA coefficients, most of them pointless. You want:

- A model with **few parameters** that still reaches lag 13.
- A notation that separates month-to-month structure from year-to-year structure.
- A way to compute its ACF and forecasts by hand.

## Step 1: ARIMA(p, d, q)

Recall from [lesson 4.1](/04_1_backshift_roots): $Y_t$ is **ARIMA($p, d, q$)** if differencing it $d$ times gives a stationary ARMA($p, q$):

$$\phi(B)(1-B)^d Y_t = \theta(B)e_t.$$

- ARIMA(0,1,0) is the random walk.
- ARIMA(1,1,0) is a random walk whose steps follow an AR(1).
- ARIMA(0,1,1) is a random walk plus noise: the model behind exponential smoothing ([Exponential Smoothing](/08_3_exponential_smoothing)).

Fitting ARIMA($p$,1,$q$) to $Y_t$ is the same as fitting ARMA($p,q$) to $\nabla Y_t$: the slides' simulated ARIMA(1,1,1) gave identical estimates ($\hat\phi = 0.541$, $\hat\theta = 0.454$) both ways.

**Classifying a model** (Problem Sheet Q7): $(1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t$.

- Count the $(1-B)$ factors: one, so $d = 1$.
- What is left of the AR side, $(1 - 0.2B)$, has degree 1: $p = 1$.
- The MA side has degree 1: $q = 1$.

So **ARIMA(1,1,1)**. Not stationary (unit root); invertible, since the MA root is $z = 2$. Always remove the $(1-B)$ factors before counting $p$; the unit roots belong to $d$ ([Random Walks and Unit Roots](/06_2_unit_roots)).

## Step 2: The Seasonal Part, in Powers of Bˢ

Seasonal structure is "the same thing, one year apart", so it is written in powers of $B^s$. A seasonal AR(1) for monthly data is

$$(1 - \Phi B^{12})Y_t = e_t, \quad\text{that is,}\quad Y_t = \Phi Y_{t-12} + e_t.$$

**Its ACF.** It is an AR(1) that steps 12 at a time. [Multiply by $Y_{t-k}$ and take expectations](/04_2_ar2_yule_walker): $\gamma_k = \Phi\gamma_{k-12}$ for $k \ge 1$, since $e_t$ is uncorrelated with the past.

- At $k = 12, 24, 36$: $\gamma_{12} = \Phi\gamma_0$, $\gamma_{24} = \Phi^2\gamma_0$, so $\rho_{12j} = \Phi^j$.
- At a lag like $k = 5$: $\gamma_5 = \Phi\gamma_{-7} = \Phi\gamma_7$, and $\gamma_7 = \Phi\gamma_{-5} = \Phi\gamma_5$. So $\gamma_5 = \Phi^2\gamma_5$, which forces $\gamma_5 = 0$ when $|\Phi| < 1$. The same holds for every lag that is not a multiple of 12.

With $\Phi = 0.6$: $\rho_{12} = 0.6$, $\rho_{24} = 0.36$, $\rho_{36} = 0.216$, and zero everywhere else.

## Step 3: SARIMA(p, d, q)(P, D, Q)ₛ

The full multiplicative model is

:::formula sarima | SARIMA(p, d, q)(P, D, Q)s
$$\Phi_P(B^s)\,\phi_p(B)\,(1-B^s)^D(1-B)^d\,Y_t = \Theta_Q(B^s)\,\theta_q(B)\,e_t.$$

*Derive it:* multiply the ordinary polynomials in $B$ by seasonal ones written in powers of $B^s$.
:::

| Symbol | Meaning |
|---|---|
| $\phi_p(B) = 1 - \phi_1 B - \cdots - \phi_p B^p$ | regular (month-to-month) AR |
| $\theta_q(B) = 1 + \theta_1 B + \cdots + \theta_q B^q$ | regular MA (plus sign, as in the slides and R) |
| $\Phi_P(B^s) = 1 - \Phi_1 B^s - \cdots - \Phi_P B^{Ps}$ | seasonal (year-to-year) AR |
| $\Theta_Q(B^s) = 1 + \Theta_1 B^s + \cdots + \Theta_Q B^{Qs}$ | seasonal MA |
| $d$, $D$ | number of regular and seasonal differences (usually $d \le 2$, $D \le 1$) |

Lowercase letters are short-run, uppercase are seasonal. Because the parts are **multiplied**, they produce **cross terms for free**.

:::analogy
Think of two dials on a radio: one tunes the month-to-month effect, the other the year-to-year effect. Turning both at once also changes the combination "last month, one year ago" (lag 13). You don't need a third dial for it: it is the product of the two settings.
:::

**Expand an example** (slides): SARIMA(1,0,0)(1,0,0)$_{12}$ with $\phi = 0.5$, $\Phi = 0.6$:

$$(1 - 0.5B)(1 - 0.6B^{12}) = 1 - 0.5B - 0.6B^{12} + 0.3B^{13}.$$

So $Y_t = 0.5Y_{t-1} + 0.6Y_{t-12} - 0.3Y_{t-13} + e_t$: an AR(13) with three non-zero coefficients but only **two** parameters. The lag-13 coefficient is $-\phi\Phi$. One-step forecast (mean-zero data) with $Y_{t-1} = 10$, $Y_{t-12} = 14$, $Y_{t-13} = 12$: $\hat Y_t = 5 + 8.4 - 3.6 = 9.8$.

**The differencing part by hand.** With quarterly data, $D = d = 1$: $Z_t = (1-B^4)(1-B)Y_t = Y_t - Y_{t-1} - Y_{t-4} + Y_{t-5}$. For $Y = 10, 14, 8, 12, 13, 18, 9, 15$:

- $Z_6 = 18 - 13 - 14 + 10 = 1$
- $Z_7 = 9 - 18 - 8 + 14 = -3$
- $Z_8 = 15 - 9 - 12 + 8 = 2$

You lose $s + d = 5$ observations at the start, and the order of the two differences does not matter (polynomials in $B$ commute).

:::try Classify $(1 - 0.5B)(1 - B^{12})Y_t = (1 + 0.3B)(1 - 0.6B^{12})e_t$ and expand its MA side.
:::ans
**Step 1. Regular part (powers of $B$):** AR $(1 - 0.5B)$ gives $p = 1$; no $(1 - B)$, so $d = 0$; MA $(1 + 0.3B)$ gives $q = 1$.

**Step 2. Seasonal part (powers of $B^{12}$):** no seasonal AR, $P = 0$; $(1 - B^{12})$ once, $D = 1$; $(1 - 0.6B^{12})$, $Q = 1$.

**Step 3.** SARIMA$(1, 0, 1)(0, 1, 1)_{12}$. MA side: $(1 + 0.3B)(1 - 0.6B^{12}) = 1 + 0.3B - 0.6B^{12} - 0.18B^{13}$.
:::
:::

## The Airline Model

Box and Jenkins' model for log airline passengers is SARIMA(0,1,1)(0,1,1)$_{12}$:

$$(1-B)(1-B^{12})\log Y_t = (1 + \theta B)(1 + \Theta B^{12})e_t.$$

Call the left side $W_t$ (the doubly differenced log series). Multiply out the right side, every term with every term:

$$(1 + \theta B)(1 + \Theta B^{12}) = 1 + \Theta B^{12} + \theta B + \theta\Theta B^{13},$$

and apply it to $e_t$ ($B^ke_t = e_{t-k}$):

$$W_t = e_t + \theta e_{t-1} + \Theta e_{t-12} + \theta\Theta e_{t-13}.$$

An MA(13) with only two free parameters. Here is what a simulated airline series looks like, before and after the two differences:

<<SVG:airline_sim>>

### Its ACF by shock bookkeeping

Use [shock bookkeeping](/03_1_shock_bookkeeping). $W_t$ is a list of four shocks at lags $\{0, 1, 12, 13\}$ with coefficients $(1, \theta, \Theta, \theta\Theta)$.

**Variance** (sum of squared coefficients):

$$\gamma_0 = \sigma^2(1 + \theta^2 + \Theta^2 + \theta^2\Theta^2) = \sigma^2(1+\theta^2)(1+\Theta^2).$$

**Which gaps can share a shock?** Two values $h$ apart share a shock only if $h$ is a difference between two lags in $\{0, 1, 12, 13\}$. The differences are:

- $1$: from the pairs $(0,1)$ and $(12,13)$
- $11$: from $(1,12)$
- $12$: from $(0,12)$ and $(1,13)$
- $13$: from $(0,13)$

Every other gap shares nothing, so $\gamma_h = 0$ there. For the four surviving gaps, multiply the coefficients of each matching pair:

| Lag | Shared pairs (coef × coef) | $\gamma_h/\sigma^2$ |
|---|---|---|
| 1 | $(1)(\theta) + (\Theta)(\theta\Theta)$ | $\theta(1+\Theta^2)$ |
| 11 | $(\theta)(\Theta)$ | $\theta\Theta$ |
| 12 | $(1)(\Theta) + (\theta)(\theta\Theta)$ | $\Theta(1+\theta^2)$ |
| 13 | $(1)(\theta\Theta)$ | $\theta\Theta$ |

Divide by $\gamma_0$, and the factors cancel neatly:

:::formula airline-acf | Airline model ACF
$$\rho_1 = \frac{\theta}{1+\theta^2}, \qquad \rho_{12} = \frac{\Theta}{1+\Theta^2}, \qquad \rho_{11} = \rho_{13} = \frac{\theta\Theta}{(1+\theta^2)(1+\Theta^2)} = \rho_1\rho_{12}.$$

*Derive it:* shock bookkeeping on $W_t = e_t + \theta e_{t-1} + \Theta e_{t-12} + \theta\Theta e_{t-13}$: only gaps 1, 11, 12 and 13 share shocks.
:::

**Reading.** The model behaves like a monthly MA(1) times a yearly MA(1), and the correlations multiply. The lag-1 value is what an MA(1) with $\theta$ would give, and the lag-12 value what an MA(1) with $\Theta$ would give.

**With the slides' numbers**, $\theta = -0.4$, $\Theta = -0.6$: $\rho_1 = -0.4/1.16 = -0.345$, $\rho_{12} = -0.6/1.36 = -0.441$, $\rho_{11} = \rho_{13} = \frac{\theta\Theta}{(1+\theta^2)(1+\Theta^2)} = \frac{(-0.4)(-0.6)}{(1.16)(1.36)} = \frac{0.24}{1.5776} = 0.152$. Fitting the model to AirPassengers gave $\hat\theta = -0.402$, $\hat\Theta = -0.557$, whose theoretical ACF ($-0.346$, $0.147$, $-0.425$, $0.147$ at lags 1, 11, 12, 13) matches the sample ACF of $\nabla\nabla_{12}\log Y$ ($-0.341$, $0.064$, $-0.387$, $0.152$) closely. It also won on both AIC and BIC ([lesson 7.1](/07_1_information_criteria)) against every alternative the slides tried; dropping the seasonal part cost 235 AIC points.

The whole theoretical correlogram for $\theta = -0.4$, $\Theta = -0.6$: four spikes and nothing anywhere else.

<<SVG:airline_acf>>

:::try Airline model with $\theta = -0.5$, $\Theta = -0.8$. Find $\rho_1$, $\rho_{12}$, $\rho_{11} = \rho_{13}$ and $\rho_2$.
:::ans
**Step 1.** $\rho_1 = \frac{-0.5}{1 + 0.25} = \frac{-0.5}{1.25} = -0.4$.

**Step 2.** $\rho_{12} = \frac{-0.8}{1 + 0.64} = \frac{-0.8}{1.64} = -0.488$.

**Step 3.** $\rho_{11} = \rho_{13} = \rho_1\rho_{12} = (-0.4)(-0.488) = 0.195$.

**Step 4.** $\rho_2 = 0$: no two terms of $W_t$ are 2 lags apart.
:::
:::

### One-step forecast by hand

Write the model for $Y_t$ (on the log scale) by moving the differences to the right:

$$Y_t = Y_{t-1} + Y_{t-12} - Y_{t-13} + e_t + \theta e_{t-1} + \Theta e_{t-12} + \theta\Theta e_{t-13}.$$

Set $t = n + 1$. The future shock $e_{n+1}$ has best guess 0 ([MMSE Forecasts](/08_1_mmse_forecasts)); everything else is known, with past shocks replaced by residuals:

$$\hat Y_n(1) = Y_n + Y_{n-11} - Y_{n-12} + \theta\hat e_n + \Theta\hat e_{n-11} + \theta\Theta\hat e_{n-12}.$$

**Slide numbers:** $Y_n = 6.10$, $Y_{n-11} = 5.90$, $Y_{n-12} = 5.80$; $\hat e_n = 0.02$, $\hat e_{n-11} = -0.03$, $\hat e_{n-12} = 0.01$; $\theta = -0.40$, $\Theta = -0.56$, so $\theta\Theta = 0.224$.

- Part 1: $6.10 + 5.90 - 5.80 = 6.20$, "last month's level plus last year's change for this month".
- Part 2: $-0.40(0.02) - 0.56(-0.03) + 0.224(0.01) = -0.008 + 0.0168 + 0.00224 = 0.0110$.
- $\hat Y_n(1) = 6.2110$ on the log scale, and $e^{6.211} \approx 498$ thousand passengers.

:::key
- ARIMA($p,d,q$): $\phi(B)(1-B)^dY_t = \theta(B)e_t$. Remove $(1-B)$ factors before counting $p$.
- SARIMA: $\Phi_P(B^s)\phi_p(B)(1-B^s)^D(1-B)^dY_t = \Theta_Q(B^s)\theta_q(B)e_t$. Seasonal parts use powers of $B^s$.
- Multiplying the parts creates cross terms (lag $s+1$) at no extra parameter cost.
- Seasonal AR(1): $\rho_{12j} = \Phi^j$, zero at all other lags.
- Airline: $W_t = e_t + \theta e_{t-1} + \Theta e_{t-12} + \theta\Theta e_{t-13}$; $\rho_1 = \frac{\theta}{1+\theta^2}$, $\rho_{12} = \frac{\Theta}{1+\Theta^2}$, $\rho_{11} = \rho_{13} = \rho_1\rho_{12}$, zero elsewhere.
- Airline one-step forecast: $Y_n + Y_{n-11} - Y_{n-12}$ plus residual corrections.
:::

:::mistakes
- Forgetting the cross term: $(1-0.5B)(1-0.6B^{12})$ has a $+0.3B^{13}$ term.
- Counting $(1-B)$ in $p$. In $(1-0.2B)(1-B)X_t$, $p = 1$, $d = 1$.
- In the airline ACF, missing the second pair at lags 1 and 12. Lag 1 gets $(1)(\theta)$ **and** $(\Theta)(\theta\Theta)$.
- Mixing sign conventions. With $(1 - \theta B)(1 - \Theta B^{12})$ the signs of $\rho_1$ and $\rho_{12}$ flip (Q1 below).
- Forecasting with $e_{n+1}$ left in. Its best guess is 0; the known past residuals stay.
:::

:::exam
- "Classify as ARIMA($p,d,q$); stationary? invertible?" (Problem Sheet Q7, STAT 520, Madras School of Economics 2026).
- "Expand $(1-0.4B)(1+0.5B^{12})$ and state the MA coefficients" (slide practice: $1 - 0.4B + 0.5B^{12} - 0.2B^{13}$).
- "Derive the ACF of the airline model" (STAT 520 final; slide practice with $\theta = -0.3$, $\Theta = -0.5$): the table above, with the reason that other lags share no shocks.
- "Write the one-step forecast of the airline model and compute it."
:::

:::def
A **SARIMA$(p,d,q)(P,D,Q)_s$** model is $\Phi_P(B^s)\phi_p(B)(1-B^s)^D(1-B)^dY_t = \Theta_Q(B^s)\theta_q(B)e_t$, where lowercase polynomials model short-run dependence, uppercase polynomials in $B^s$ model dependence across seasons, and $e_t$ is white noise. The **airline model** is SARIMA(0,1,1)(0,1,1)$_{12}$, whose differenced series $W_t = (1+\theta B)(1+\Theta B^{12})e_t$ has non-zero autocorrelations only at lags 1, 11, 12, 13.
:::

## Quick Check

:::q Q1 · (STAT 520 final) $W_t = (1 - \theta B)(1 - \Theta B^{12})e_t$. Find $\rho_1$, $\rho_{11}$, $\rho_{12}$, $\rho_{13}$.
:::ans
**Step 1. Multiply out:** $(1 - \theta B)(1 - \Theta B^{12}) = 1 - \theta B - \Theta B^{12} + \theta\Theta B^{13}$. So the shock list has coefficients $(1, -\theta, -\Theta, \theta\Theta)$ at lags $0, 1, 12, 13$.

**Step 2. Variance:** $\gamma_0 = \sigma^2(1 + \theta^2 + \Theta^2 + \theta^2\Theta^2) = \sigma^2(1+\theta^2)(1+\Theta^2)$.

**Step 3. Shared pairs** (same gaps as before, new coefficients):

| Lag | pairs | $\gamma_h/\sigma^2$ |
|---|---|---|
| 1 | $(1)(-\theta) + (-\Theta)(\theta\Theta)$ | $-\theta(1 + \Theta^2)$ |
| 11 | $(-\theta)(-\Theta)$ | $\theta\Theta$ |
| 12 | $(1)(-\Theta) + (-\theta)(\theta\Theta)$ | $-\Theta(1 + \theta^2)$ |
| 13 | $(1)(\theta\Theta)$ | $\theta\Theta$ |

**Step 4. Divide by $\gamma_0$:**
$$\rho_1 = -\frac{\theta}{1+\theta^2}, \quad \rho_{12} = -\frac{\Theta}{1+\Theta^2}, \quad \rho_{11} = \rho_{13} = \frac{\theta\Theta}{(1+\theta^2)(1+\Theta^2)},$$
and 0 at every other lag.

**Answer:** as in Step 4: the same shape as the plus-convention model, with the signs of $\rho_1$ and $\rho_{12}$ flipped.
:::
:::

:::q Q2 · (Slide practice) Airline model with $\theta = -0.3$, $\Theta = -0.5$. Find $\rho_1$, $\rho_{11}$, $\rho_{12}$, $\rho_{13}$.
:::ans
**Step 1. Lag 1:** $\rho_1 = \dfrac{\theta}{1 + \theta^2} = \dfrac{-0.3}{1 + 0.09} = \dfrac{-0.3}{1.09} = -0.275$.

**Step 2. Lag 12:** $\rho_{12} = \dfrac{\Theta}{1 + \Theta^2} = \dfrac{-0.5}{1 + 0.25} = \dfrac{-0.5}{1.25} = -0.4$.

**Step 3. Lags 11 and 13:** $\rho_{11} = \rho_{13} = \rho_1\rho_{12} = (-0.275)(-0.4) = 0.110$.

**Answer:** $\boxed{\rho_1 = -0.275,\; \rho_{12} = -0.4,\; \rho_{11} = \rho_{13} = 0.110}$, zero elsewhere.
:::
:::

:::q Q3 · After $\nabla\nabla_{12}$, a monthly series has significant sample autocorrelations only at lags 1, 11, 12 and 13, with $r_1 = -0.34$ and $r_{12} = -0.39$. Propose a model, write it in $B$ notation, and predict $\rho_{11}$.
:::ans
**Step 1. Read the spikes.** Lag 1: a regular MA(1). Lag 12: a seasonal MA(1). Lags 11 and 13: their cross terms. Differencing used: $d = 1$, $D = 1$.

**Step 2. Model:** SARIMA$(0, 1, 1)(0, 1, 1)_{12}$, the airline model:
$$(1 - B)(1 - B^{12})Y_t = (1 + \theta B)(1 + \Theta B^{12})e_t.$$

**Step 3. Expand the left side:** $(1 - B - B^{12} + B^{13})Y_t$, that is $Y_t - Y_{t-1} - Y_{t-12} + Y_{t-13}$.

**Step 4. Check:** the airline model predicts $\rho_{11} = \rho_{13} = \rho_1\rho_{12} \approx (-0.34)(-0.39) = 0.13$. Small positive spikes at 11 and 13 confirm the choice.
:::
:::
