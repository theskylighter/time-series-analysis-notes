**Once $p$ and $q$ are chosen, three methods estimate the parameters: Yule–Walker (make the model's autocorrelations match the sample's), least squares (make the one-step errors as small as possible), and maximum likelihood (make the data as probable as possible). For an AR model the last two give the same $\hat\phi$, and all three agree in large samples.** Each method is one idea plus one derivation.

*You need:* [3.6 AR(1)](/03_6_ar1_random_walk), [4.2 Yule–Walker](/04_2_ar2_yule_walker) and one bit of calculus: to find the lowest point of a curve, set its derivative to zero.

## The Problem: Known Orders, Unknown Numbers

[Choosing p and q](/07_1_information_criteria) told you to fit, say, an AR(1). Now you need actual numbers for $\phi$ and $\sigma^2$ from data such as $y = 12, 13, 11, 9, 7, 8, 11, 9$.

- An AR(1) looks like a regression of $Y_t$ on $Y_{t-1}$. Can you just run one?
- The observations are **dependent**, so the textbook likelihood "product of the densities" does not apply. What do you multiply instead?
- MA models have no lagged $Y$ to regress on. How do you estimate $\theta$?

**Setup.** If the series has a non-zero mean, subtract $\bar Y$ first, fit a zero-mean model to $X_t = Y_t - \bar Y$, and add $\bar Y$ back at the end. In the example, $\bar y = 10$, so

$$x = 2, 3, 1, -1, -3, -2, 1, -1.$$

The two sums every method uses:

- squares: $4 + 9 + 1 + 1 + 9 + 4 + 1 + 1 = 30$, so $\sum x_t^2 = 30$;
- neighbour products $x_tx_{t-1}$: $(3)(2) + (1)(3) + (-1)(1) + (-3)(-1) + (-2)(-3) + (1)(-2) + (-1)(1) = 6 + 3 - 1 + 3 + 6 - 2 - 1 = 14$.

## Method 1: Yule–Walker (Method of Moments)

**Idea: make theory match data.** The model says what $\rho_1, \rho_2, \dots$ should be in terms of the parameters. The data give $\hat\rho_1, \hat\rho_2, \dots$. Set them equal and solve.

:::analogy
Tuning a guitar string by ear. The string's pitch (the model's ACF) depends on the tension (the parameter). You turn the peg until the pitch matches the reference note (the sample ACF). Yule–Walker is "turn until it matches".
:::

### AR(1)

Theory ([AR(1) and the Random Walk](/03_6_ar1_random_walk)): $\rho_1 = \phi$ and $\gamma_0 = \frac{\sigma^2}{1-\phi^2}$. Matching:

:::formula yw-ar1 | Yule–Walker estimate for AR(1)
$$\hat\phi = \hat\rho_1 = \frac{\sum_{t=2}^{n} x_t x_{t-1}}{\sum_{t=1}^{n} x_t^2}, \qquad \hat\sigma^2 = (1 - \hat\phi^2)\,\hat\gamma_0.$$

*Derive it:* the $k = 1$ equation says $\rho_1 = \phi$, so use $r_1$. Then $\gamma_0 = \sigma^2/(1 - \phi^2)$ gives $\hat\sigma^2$.
:::

**Example:** $\hat\phi = 14/30 = 0.467$; $\hat\gamma_0 = 30/8 = 3.75$; $\hat\sigma^2 = (1 - 0.467^2)(3.75) = 2.93$. The fitted model is $Y_t - 10 = 0.467(Y_{t-1} - 10) + e_t$, and the one-step forecast from $y_8 = 9$ is $10 + 0.467(9 - 10) = 9.53$.

A bonus: because $|\hat\rho_1| < 1$ always, the Yule–Walker AR fit is **always stationary**. (The slide writes the numerator sum from $t = 1$; it must start at $t = 2$, since $x_0$ does not exist.)

:::try Mean-zero data $x = 2, -1, 1, 0, -2$. Find the Yule–Walker estimates $\hat\phi$ and $\hat\sigma^2$ for an AR(1).
:::ans
**Step 1. Numerator** $\sum x_tx_{t-1}$: $(-1)(2) + (1)(-1) + (0)(1) + (-2)(0) = -2 - 1 + 0 + 0 = -3$.

**Step 2. Denominator** $\sum x_t^2 = 4 + 1 + 1 + 0 + 4 = 10$, so $\hat\phi = \frac{-3}{10} = -0.3$.

**Step 3.** $\hat\gamma_0 = \frac{10}{5} = 2$, so $\hat\sigma^2 = (1 - 0.09)(2) = 1.82$.
:::
:::

### AR(2): the matrix form

Multiply $Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + e_t$ by $Y_{t-1}$ and by $Y_{t-2}$, take expectations, and divide by $\gamma_0$ ([Multiply and Take Expectations](/04_2_ar2_yule_walker)):

$$\rho_1 = \phi_1 + \phi_2\rho_1, \qquad \rho_2 = \phi_1\rho_1 + \phi_2.$$

In matrix form, which is how a past paper asked it:

$$\begin{pmatrix} 1 & \rho_1 \\ \rho_1 & 1 \end{pmatrix}\begin{pmatrix} \phi_1 \\ \phi_2 \end{pmatrix} = \begin{pmatrix} \rho_1 \\ \rho_2 \end{pmatrix}.$$

Solving (Cramer's rule, determinant $1 - \rho_1^2$):

:::formula yw-ar2-solved | Yule–Walker solution for AR(2)
$$\phi_1 = \frac{\rho_1(1-\rho_2)}{1-\rho_1^2}, \qquad \phi_2 = \frac{\rho_2 - \rho_1^2}{1-\rho_1^2}, \qquad \sigma^2 = \gamma_0(1 - \phi_1\rho_1 - \phi_2\rho_2).$$

*Derive it:* solve the 2×2 system by Cramer's rule; $\sigma^2$ comes from the $k = 0$ equation.
:::

The last formula is the lag-0 equation (multiply by $Y_t$ instead). Notice $\hat\phi_2$ equals the lag-2 PACF $\phi_{22}$: the last AR coefficient is the direct link at lag 2.

**Example (Madras School of Economics 2026, Q13; also a slide example):** $\hat\rho_1 = 0.6$, $\hat\rho_2 = 0.2$, $\hat\gamma_0 = 4$. Then $\hat\phi_1 = \frac{0.6(0.8)}{0.64} = 0.75$, $\hat\phi_2 = \frac{0.2 - 0.36}{0.64} = -0.25$, $\hat\sigma^2 = 4[1 - 0.75(0.6) + 0.25(0.2)] = 4(0.60) = 2.40$. Stationary: $\phi_1 + \phi_2 = 0.5 < 1$, $\phi_2 - \phi_1 = -1 < 1$, $|\phi_2| = 0.25 < 1$ (the roots of $1 - 0.75z + 0.25z^2$ have modulus 2).

:::try $\hat\rho_1 = 0.5$, $\hat\rho_2 = 0.1$, $\hat\gamma_0 = 2$. Find $\hat\phi_1$, $\hat\phi_2$ and $\hat\sigma^2$ for an AR(2).
:::ans
**Step 1.** $1 - \rho_1^2 = 1 - 0.25 = 0.75$.

**Step 2.** $\hat\phi_1 = \frac{0.5(1 - 0.1)}{0.75} = \frac{0.45}{0.75} = 0.6$ and $\hat\phi_2 = \frac{0.1 - 0.25}{0.75} = -0.2$.

**Step 3.** $\hat\sigma^2 = 2\big(1 - 0.6 \times 0.5 - (-0.2)(0.1)\big) = 2(1 - 0.3 + 0.02) = 1.44$.
:::
:::

### MA(1): where moments go wrong

For $Y_t = e_t + \theta e_{t-1}$, theory says $\rho_1 = \frac{\theta}{1+\theta^2}$. Set it equal to $\hat\rho_1$ and multiply out:

:::formula mm-ma1 | Moment estimate for MA(1)
$$\hat\rho_1\theta^2 - \theta + \hat\rho_1 = 0 \quad\Rightarrow\quad \theta = \frac{1 \pm \sqrt{1 - 4\hat\rho_1^2}}{2\hat\rho_1}.$$

*Derive it:* set $\theta/(1+\theta^2) = r_1$, a quadratic in $\theta$. Keep the invertible root $|\theta| < 1$; a real root needs $|r_1| \le 1/2$.
:::

Three things to see:

1. **Two roots whose product is 1.** For $a\theta^2 + b\theta + c = 0$ the product of the roots is $c/a = \hat\rho_1/\hat\rho_1 = 1$. So $\theta$ and $1/\theta$ give the **same** ACF. With $\hat\rho_1 = 0.4$: $\theta = 0.5$ or $2$. Take the **invertible** one, $|\theta| < 1$: $\hat\theta = 0.5$.
2. **No real root if $|\hat\rho_1| > \frac12$.** The discriminant $1 - 4\hat\rho_1^2$ is negative. That is because no MA(1) can have $|\rho_1| > \frac12$:

$$\frac{|\theta|}{1+\theta^2} \le \frac12 \iff 2|\theta| \le 1 + \theta^2 \iff (1 - |\theta|)^2 \ge 0,$$

which is always true. With $\hat\rho_1 = 0.55$, the discriminant is $1 - 4(0.3025) = -0.21$: the method simply fails. In the slides' simulation ($\theta = 0.5$, $n = 100$) it failed in 7.4% of samples.
3. **So moments are trusted only for AR models**, or as starting values for something better.

:::try (a) $r_1 = 0.4$: find the moment estimate of $\theta$ for an MA(1). (b) What if $r_1 = 0.6$?
:::ans
**(a) Step 1.** Set $\frac{\theta}{1 + \theta^2} = 0.4$: $0.4\theta^2 - \theta + 0.4 = 0$.

**Step 2.** $\theta = \frac{1 \pm \sqrt{1 - 4(0.16)}}{0.8} = \frac{1 \pm 0.6}{0.8}$, so $\theta = 2$ or $\theta = 0.5$ (product 1, as expected).

**Step 3.** Keep the invertible root: $\hat\theta = 0.5$. Check: $\frac{0.5}{1.25} = 0.4$ ✓.

**(b)** $1 - 4(0.36) = -0.44 < 0$: no real root. An MA(1) cannot have $|\rho_1| > 0.5$, so the MA(1) is the wrong model.
:::
:::

## Method 2: Least Squares

**Idea: make the one-step-ahead errors as small as possible.** For an AR(1), $e_t = Y_t - \phi Y_{t-1}$, so minimise the conditional sum of squares

$$S(\phi) = \sum_{t=2}^{n}(Y_t - \phi Y_{t-1})^2.$$

Differentiate and set to zero:

:::formula ls-ar1 | Least-squares estimate for AR(1)
$$\frac{dS}{d\phi} = -2\sum_{t=2}^{n} Y_{t-1}(Y_t - \phi Y_{t-1}) = 0 \quad\Rightarrow\quad \hat\phi = \frac{\sum_{t=2}^{n} Y_t Y_{t-1}}{\sum_{t=2}^{n} Y_{t-1}^2}.$$

*Derive it:* minimise $\sum (Y_t - \phi Y_{t-1})^2$: differentiate with respect to $\phi$ and set the derivative to 0.
:::

This is just the regression slope of $Y_t$ on $Y_{t-1}$ through the origin. The only difference from Yule–Walker is the denominator: it runs over $Y_1, \dots, Y_{n-1}$, leaving out the last observation's square.

**Example:** $\sum_{t=2}^{8} x_{t-1}^2 = 30 - x_8^2 = 30 - 1 = 29$, so $\hat\phi_{\text{CLS}} = 14/29 = 0.483$ (Yule–Walker: 0.467). The residuals $x_t - 0.483x_{t-1}$ are $2.034, -0.448, -1.483, -2.517, -0.552, 1.966, -1.483$; their squares add to $19.24$, giving $\hat\sigma^2 = 19.24/7 = 2.75$.

The sum of squares as a function of $\phi$ is a parabola, and the derivative step finds its bottom:

<<SVG:ls_curve>>

:::try $Y = 1, -1, 2, 1$. Find the least-squares $\hat\phi$ for an AR(1) and compare it with Yule–Walker.
:::ans
**Step 1. Numerator** $\sum_{t=2}^{4}Y_tY_{t-1} = (-1)(1) + (2)(-1) + (1)(2) = -1 - 2 + 2 = -1$.

**Step 2. LS denominator** $\sum_{t=2}^{4}Y_{t-1}^2 = 1 + 1 + 4 = 6$, so $\hat\phi_{LS} = -\frac16 = -0.167$.

**Step 3. Yule–Walker** divides by all four squares, $1 + 1 + 4 + 1 = 7$: $\hat\phi_{YW} = -\frac17 = -0.143$. Same numerator; only the denominator differs, and the gap shrinks as $n$ grows.
:::
:::

## Method 3: Maximum Likelihood

**Idea: choose the parameters that make the observed data least surprising.** Assume $e_t \sim N(0, \sigma^2)$ independently.

**The difficulty.** The $Y_t$ are dependent, so $f(y_1, \dots, y_n) \ne f(y_1)f(y_2)\cdots f(y_n)$.

**The trick.** The **shocks** are independent, and each one is a function of the data: $e_t = Y_t - \phi Y_{t-1}$. Condition on the first value $Y_1$ and build the likelihood from $e_2, \dots, e_n$, which is a product of $n - 1$ normal densities:

$$\ln L(\phi, \sigma^2) = -\frac{n-1}{2}\ln(2\pi\sigma^2) - \frac{1}{2\sigma^2}\sum_{t=2}^{n}(Y_t - \phi Y_{t-1})^2.$$

1. **Maximise over $\phi$.** $\phi$ appears only in the sum of squares, with a minus sign. So maximising $\ln L$ means **minimising $S(\phi)$**: the conditional MLE of $\phi$ is the least-squares estimate.
2. **Maximise over $\sigma^2$.** Differentiate:

$$-\frac{n-1}{2\sigma^2} + \frac{S(\hat\phi)}{2\sigma^4} = 0 \quad\Rightarrow\quad \hat\sigma^2 = \frac{S(\hat\phi)}{n-1}.$$

3. **The maximised log-likelihood.** Substituting back, the second term becomes $\frac{n-1}{2}$:

:::formula mle-ar1 | Maximised log-likelihood for AR(1)
$$\ln L_{\max} = -\frac{n-1}{2}\left[\ln(2\pi\hat\sigma^2) + 1\right].$$

*Derive it:* put $\hat\sigma^2 = S(\hat\phi)/(n-1)$ back into $\ln L$; the sum-of-squares term becomes $(n-1)/2$.
:::

With MA terms, $e_t$ depends on $\theta$ non-linearly (through $e_{t-1}$), so the maximisation is numerical. R's `arima` uses the exact likelihood by default.

:::try An AR(1) fitted to $n = 11$ values gives $\hat\sigma^2 = 2$. Find $\ln L_{\max}$ and AIC (2 parameters: $\phi$ and $\sigma^2$).
:::ans
**Step 1.** $\ln(2\pi \times 2) = \ln 12.566 = 2.531$.

**Step 2.** $\ln L_{\max} = -\frac{10}{2}(2.531 + 1) = -5 \times 3.531 = -17.655$.

**Step 3.** AIC $= -2\ln L_{\max} + 2k = 35.310 + 4 = 39.310$.
:::
:::

### Past paper: Madras School of Economics 2026, Q15

> Data $\{2, 2, 3, 1, 2\}$, AR(1) $X_t = \phi X_{t-1} + e_t$, conditioning on $X_1$. Find $\hat\phi$ and $\hat\sigma^2$ and show that AIC $= 4\ln(11\pi/4) + 8$.

1. **Sums.** $\sum X_t X_{t-1} = 2 \cdot 2 + 3 \cdot 2 + 1 \cdot 3 + 2 \cdot 1 = 15$ and $\sum X_{t-1}^2 = 4 + 4 + 9 + 1 = 18$. So $\hat\phi = \frac{15}{18} = \frac56 = 0.833$.
2. **Residuals** $X_t - \frac56 X_{t-1}$: $2 - \frac53 = \frac13$, $3 - \frac53 = \frac43$, $1 - \frac52 = -\frac32$, $2 - \frac56 = \frac76$.
3. **Sum of squares:** $\frac19 + \frac{16}{9} + \frac94 + \frac{49}{36} = \frac{4 + 64 + 81 + 49}{36} = \frac{198}{36} = 5.5$. With $n - 1 = 4$ terms, $\hat\sigma^2 = \frac{5.5}{4} = \frac{11}{8}$.
4. **AIC** $= -2\ln L_{\max} + 2k$ with $k = 2$ parameters ($\phi$ and $\sigma^2$). From step 3 of the derivation with $n - 1 = 4$:

$$-2\ln L_{\max} = 4\left[\ln\left(2\pi \cdot \tfrac{11}{8}\right) + 1\right] = 4\ln\frac{11\pi}{4} + 4.$$

Add $2k = 4$: AIC $= 4\ln(11\pi/4) + 8 \approx 16.63$.

## Comparing the Three

| | Yule–Walker | Least squares | Maximum likelihood |
|---|---|---|---|
| Models | AR only | AR in closed form; ARMA numerically | any ARMA |
| Needs normality | no | no | yes (for the likelihood) |
| Efficiency | lowest; most biased in short persistent series | good | best in large samples |
| Typical use | starting values | quick regression-style fit | default in software |

For the 8-point example: Yule–Walker $\hat\phi = 0.467$, conditional LS $0.483$, exact MLE $0.489$. Close, and they converge as $n$ grows. In the slides' Monte Carlo ($\phi = 0.9$, $n = 30$) all three were biased downward, Yule–Walker most (mean 0.721) and MLE least (0.771). The standard error of an AR(1) estimate is about $\sqrt{(1-\phi^2)/n}$.

:::key
- Subtract the mean first, add it back after.
- Yule–Walker AR(1): $\hat\phi = \hat\rho_1$, $\hat\sigma^2 = (1-\hat\phi^2)\hat\gamma_0$. AR(2): solve the $2 \times 2$ system; $\sigma^2 = \gamma_0(1 - \phi_1\rho_1 - \phi_2\rho_2)$.
- MA(1) moments: $\hat\rho_1\theta^2 - \theta + \hat\rho_1 = 0$, roots $\theta$ and $1/\theta$; take $|\theta| < 1$; no solution if $|\hat\rho_1| > \frac12$.
- Least squares AR(1): $\hat\phi = \sum Y_tY_{t-1} / \sum Y_{t-1}^2$ (denominator stops at $n-1$).
- Conditional MLE: likelihood from the independent shocks; for AR it equals least squares; $\hat\sigma^2 = S/(n-1)$.
:::

:::mistakes
- Writing the joint density of the $Y$'s as a product of marginals. They are dependent; the **shocks** are independent.
- Keeping the non-invertible MA root ($\theta = 2$ instead of $0.5$).
- Dividing the sum of squares by $n$ in the conditional MLE. Conditioning on $Y_1$ leaves $n - 1$ terms.
- In the AIC past-paper question, forgetting that $k = 2$ counts $\sigma^2$ as well as $\phi$.
- Using the Yule–Walker denominator in least squares (or vice versa): $14/30$ vs $14/29$.
:::

:::exam
- "Derive the Yule–Walker estimators for AR(1)/AR(2); write them in matrix form; solve for given $\hat\rho_1, \hat\rho_2$; check stationarity" (MSE 2026 Q13).
- "Find the method-of-moments estimate for an MA(1) with $\hat\rho_1 = \dots$; why can it fail?"
- "Derive the conditional least squares / ML estimator of $\phi$ in an AR(1)" and the MSE 2026 Q15 numerical above.
- "Why does the likelihood use the $e_t$ rather than the $Y_t$?"
:::

:::def
**Yule–Walker** estimation sets the model autocorrelations equal to the sample autocorrelations and solves for the AR parameters. **Conditional least squares** minimises $S = \sum e_t^2$, the sum of squared one-step errors computed from the data given starting values. **Conditional maximum likelihood** maximises $\ln L = -\frac{m}{2}\ln(2\pi\sigma^2) - \frac{S}{2\sigma^2}$ over the $m$ independent normal shocks; for AR models it gives the least-squares $\hat\phi$ and $\hat\sigma^2 = S/m$.
:::

## Quick Check

:::q Q1 · (Madras School of Economics 2026, Q14) A zero-mean stationary series has $\gamma_0 = 4$, $\gamma_1 = 2$, $\gamma_2 = 1$. Find the best linear predictor $\hat Y_{t+1} = \alpha_1 Y_t + \alpha_2 Y_{t-1}$, its MSE and $R^2$.
:::ans
The best predictor makes the error $Y_{t+1} - \hat Y_{t+1}$ uncorrelated with everything it used (otherwise you could still improve it).
**Step 1. Error uncorrelated with $Y_t$:** $E[(Y_{t+1} - \alpha_1Y_t - \alpha_2Y_{t-1})Y_t] = 0$ gives $\gamma_1 = \alpha_1\gamma_0 + \alpha_2\gamma_1$, i.e. $2 = 4\alpha_1 + 2\alpha_2$.

**Step 2. Error uncorrelated with $Y_{t-1}$:** gives $\gamma_2 = \alpha_1\gamma_1 + \alpha_2\gamma_0$, i.e. $1 = 2\alpha_1 + 4\alpha_2$.

**Step 3. Solve.** Double the second equation: $2 = 4\alpha_1 + 8\alpha_2$. Subtract the first: $0 = 6\alpha_2$, so $\alpha_2 = 0$. Then $2 = 4\alpha_1$, so $\alpha_1 = 0.5$.

**Step 4. MSE:** $\gamma_0 - \alpha_1\gamma_1 - \alpha_2\gamma_2 = 4 - 0.5(2) - 0 = 3$, and $R^2 = 1 - \frac{\text{MSE}}{\gamma_0} = 1 - \frac34 = 0.25$.

**Answer:** $\boxed{\hat Y_{t+1} = 0.5Y_t,\; \text{MSE} = 3,\; R^2 = 0.25}$. These are the Yule–Walker equations again: the series behaves like an AR(1) with $\phi = 0.5$ (indeed $\rho_2 = 0.25 = \rho_1^2$).
:::
:::

:::q Q2 · (Slide practice) $x = 1, 2, 0, -2, -1$ (mean 0). Find the Yule–Walker and least-squares estimates of $\phi$, and $\hat\sigma^2$ by Yule–Walker.
:::ans
**Step 1. Sums.** Squares: $1 + 4 + 0 + 4 + 1 = 10$. Neighbour products: $(2)(1) + (0)(2) + (-2)(0) + (-1)(-2) = 2 + 0 + 0 + 2 = 4$.

**Step 2. Yule–Walker:** $\hat\phi = 4/10 = 0.40$.

**Step 3. Least squares:** the denominator leaves out the last square: $10 - x_5^2 = 10 - 1 = 9$, so $\hat\phi = 4/9 = 0.444$.

**Step 4. $\hat\sigma^2$ by Yule–Walker:** $\hat\gamma_0 = 10/5 = 2$, so $\hat\sigma^2 = (1 - 0.4^2)(2) = 0.84 \times 2 = 1.68$.

**Answer:** $\boxed{\hat\phi_{YW} = 0.40,\; \hat\phi_{LS} = 0.444,\; \hat\sigma^2_{YW} = 1.68}$.
:::
:::

:::q Q3 · (Slide practice) MA(1) with $\hat\rho_1 = -0.35$. Find the invertible moment estimate of $\theta$.
:::ans
**Step 1. Equation:** $\dfrac{\theta}{1 + \theta^2} = -0.35$, so $\theta = -0.35 - 0.35\theta^2$, i.e. $0.35\theta^2 + \theta + 0.35 = 0$.

**Step 2. Quadratic formula** ($a = 0.35$, $b = 1$, $c = 0.35$):
$$\theta = \frac{-1 \pm \sqrt{1 - 4(0.35)(0.35)}}{2(0.35)} = \frac{-1 \pm \sqrt{1 - 0.49}}{0.7} = \frac{-1 \pm 0.714}{0.7}.$$
So $\theta = -0.286/0.7 = -0.408$ or $\theta = -1.714/0.7 = -2.449$. Their product is 1, as expected.

**Step 3. Choose the invertible root**, $|\theta| < 1$.

**Answer:** $\boxed{\hat\theta = -0.408}$.
:::
:::
