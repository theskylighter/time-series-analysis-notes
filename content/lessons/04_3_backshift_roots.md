**The backshift operator $B$ turns every ARMA equation into polynomials, and you can add, multiply and factor them as if $B$ were an ordinary number. A model is stationary when all roots of its AR polynomial lie outside the unit circle, and invertible when all roots of its MA polynomial do; the reason is simply that each factor $(1 - aB)$ behaves like an AR(1) with coefficient $a$.** A root exactly at 1 is a unit root, and you can spot it by plugging in $B = 1$.

## The Problem: Is This Model Stationary?

Midsem Problem Sheet Q7 gives you

$$(1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t$$

and asks: what ARIMA order is it, is it stationary, is it invertible? You know from [AR(1) and the Random Walk](/04_2_ar1_random_walk) that an AR(1) is stationary when $|\phi| < 1$. But what is "$\phi$" here? There are two AR factors, and for a general AR(2) or AR(3) there is no single coefficient to check. What you need:

- a compact notation that turns a model into a polynomial,
- one test that works for any order,
- and the *reason* the test works, so you can defend it in a "show that" answer.

## The Idea: B Is Just a Number That Shifts Time

Define the **backshift operator** $B$ by

:::formula backshift | Backshift operator
$$BY_t = Y_{t-1}, \qquad B^2Y_t = B(BY_t) = Y_{t-2}, \qquad B^kY_t = Y_{t-k}.$$

*Meaning:* $B$ shifts a series one step into the past, and $Bc = c$ for a constant. It follows ordinary algebra, so polynomials in $B$ can be multiplied and factored.
:::

A constant has no time index, so $Bc = c$. That's the whole definition. The useful fact is that $B$ obeys the ordinary rules of algebra, so you can treat it like the variable in a polynomial.

| Write | It means |
|---|---|
| $(1 - B)Y_t$ | $Y_t - Y_{t-1}$, the first difference $\nabla Y_t$ |
| $(1 - B)^2Y_t = (1 - 2B + B^2)Y_t$ | $Y_t - 2Y_{t-1} + Y_{t-2}$, difference twice |
| $(1 - B^2)Y_t$ | $Y_t - Y_{t-2}$, a lag-2 difference (**not** the same as $(1-B)^2$) |
| $(1 - B^{12})Y_t$ | $Y_t - Y_{t-12}$, the seasonal difference $\nabla_{12}$ |
| $(1 - B)(1 - 0.5B)Y_t = (1 - 1.5B + 0.5B^2)Y_t$ | $Y_t - 1.5Y_{t-1} + 0.5Y_{t-2}$ |

Every ARMA model now fits on one line:

:::formula arma-b | ARMA(p, q) in B notation
$$\phi(B)Y_t = \theta(B)e_t$$
$$\phi(B) = 1 - \phi_1B - \dots - \phi_pB^p, \qquad \theta(B) = 1 + \theta_1B + \dots + \theta_qB^q$$

*Meaning:* move every AR term to the left (so they appear with minus signs) and write both sides as polynomials in $B$. Stationary if the roots of $\phi(z)$ lie outside the unit circle; invertible if those of $\theta(z)$ do.
:::

Note the signs: the AR coefficients move to the left-hand side, so they appear with a **minus**. The MA polynomial uses the **plus** convention of this chapter (in the forecasting chapter it is $1 - \theta_1B - \dots$).

:::warn Read the signs off carefully
$X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$ is $(1 + 1.6B + 0.64B^2)X_t = Z_t$, so $\phi_1 = -1.6$ and $\phi_2 = -0.64$. Getting this sign wrong is the commonest error in midsem Q10.
:::

:::analogy
$B$ is a "rewind by one step" button. Pressing it twice rewinds two steps ($B^2$). Pressing "rewind" and then "subtract from now" is $(1 - B)$. The algebra works because the order in which you press rewind buttons does not matter, exactly like multiplying numbers.
:::

## Why "Roots Outside the Unit Circle"? Start From AR(1)

Write the AR(1) as $(1 - \phi B)Y_t = e_t$. To get $Y_t$ alone, "divide" by $(1 - \phi B)$. Treat $B$ like a number and use the geometric series $\frac{1}{1-x} = 1 + x + x^2 + \cdots$ (valid only when $|x| < 1$):

$$Y_t = \frac{1}{1 - \phi B}e_t = (1 + \phi B + \phi^2B^2 + \cdots)e_t = e_t + \phi e_{t-1} + \phi^2e_{t-2} + \cdots$$

That is exactly the MA($\infty$) you got by [unrolling](/02_4_unrolling), and it converges only if $|\phi| < 1$.

Now look at the polynomial $1 - \phi z$. Its root is $z = 1/\phi$. So

$$|\phi| < 1 \quad\Longleftrightarrow\quad |z| = \frac{1}{|\phi|} > 1.$$

**"Coefficient inside the unit circle" and "root outside the unit circle" are the same statement.** The root is just the reciprocal of the coefficient.

### AR(2) and beyond: factor into AR(1) pieces

Any AR polynomial can be factored. An AR(2):

$$1 - \phi_1B - \phi_2B^2 = (1 - aB)(1 - bB).$$

The model is then two AR(1) filters applied one after the other. Each one needs its coefficient inside the unit circle, $|a| < 1$ and $|b| < 1$, which means both roots $1/a$ and $1/b$ lie outside it. The same argument works for any order (and for complex $a$, $b$, where $|\cdot|$ is the modulus). **That's the whole reason. No mystery.**

**Worked example** (slide): $Y_t = 0.5Y_{t-1} + 0.3Y_{t-2} + e_t$. Solve $1 - 0.5z - 0.3z^2 = 0$: roots $z = 1.174$ and $z = -2.840$. Both have $|z| > 1$, so the model is stationary. Their reciprocals, $a = 0.852$ and $b = -0.352$, are the two "AR(1) coefficients" hidden inside: $1 - 0.5B - 0.3B^2 = (1 - 0.852B)(1 + 0.352B)$.

Here are the roots of this example (B) and four other models, plotted against the unit circle.

<<SVG:unit_circle_roots>>

## The Unit Root Shortcut: Plug In B = 1

A root **exactly** on the unit circle at $z = 1$ is a **unit root**: one of the hidden AR(1) pieces has coefficient 1, which is a [random walk](/04_2_ar1_random_walk). Shocks never fade, and the series is not stationary.

To test for it, you don't need to solve anything. $z = 1$ is a root exactly when $\phi(1) = 0$:

:::formula unit-root | Unit-root check
$$\phi(1) = 1 - \phi_1 - \dots - \phi_p = 0 \;\Longleftrightarrow\; \text{unit root}$$

*Derive it:* treat $B$ as a number and plug in $B = 1$. If the AR polynomial vanishes, $(1 - B)$ is a factor.
:::

- $1 - 1.9B + 0.9B^2$: $1 - 1.9 + 0.9 = 0$, so it factors as $(1 - B)(1 - 0.9B)$. Roots $1$ and $1.11$. Differencing once leaves a stationary AR(1) in $\nabla Y_t$.
- $Y_t = 1.5Y_{t-1} - 0.5Y_{t-2} + e_t$ (Madras School of Economics 2026): $1 - 1.5 + 0.5 = 0$, so $1 - 1.5B + 0.5B^2 = (1 - B)(1 - 0.5B)$: **ARIMA(1,1,0)**.

**Counting the ARIMA order:** remove every $(1 - B)$ factor first. The number removed is $d$; the AR factors left give $p$; the MA polynomial gives $q$. In Q7, $(1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t$ has $p = 1$, $d = 1$, $q = 1$: **ARIMA(1,1,1)**, not ARIMA(2,1,0) or ARIMA(2,0,1).

## The AR(2) Triangle: A Test Without Solving the Quadratic

For an AR(2), "both roots outside the unit circle" is equivalent to three simple inequalities:

:::formula ar2-triangle | AR(2) stationarity triangle
$$\phi_1 + \phi_2 < 1, \qquad \phi_2 - \phi_1 < 1, \qquad |\phi_2| < 1.$$

*Derive it:* both roots of $1 - \phi_1z - \phi_2z^2$ outside the unit circle, rewritten as conditions on $\phi_1, \phi_2$ (check the corners $\phi(1) > 0$, $\phi(-1) > 0$).
:::

They draw a triangle in the $(\phi_1, \phi_2)$ plane with corners $(-2, -1)$, $(2, -1)$ and $(0, 1)$. Where do they come from?

- $\phi(z) = 1 - \phi_1z - \phi_2z^2$ equals $1$ at $z = 0$. If no real root lies in $[-1, 1]$, the polynomial must still be positive at both ends: $\phi(1) = 1 - \phi_1 - \phi_2 > 0$ gives the first inequality, and $\phi(-1) = 1 + \phi_1 - \phi_2 > 0$ gives the second.
- From the factorisation $(1 - aB)(1 - bB)$, the coefficient of $B^2$ is $ab = -\phi_2$. With $|a|, |b| < 1$, we need $|\phi_2| = |a||b| < 1$.

The slides' table, every entry verified:

| $(\phi_1, \phi_2)$ | $\phi_1 + \phi_2 < 1$ | $\phi_2 - \phi_1 < 1$ | $\lvert\phi_2\rvert < 1$ | root moduli | verdict |
|---|---|---|---|---|---|
| (0.5, 0.3) | 0.8 yes | −0.2 yes | yes | 2.84, 1.17 | stationary |
| (1.2, −0.5) | 0.7 yes | −1.7 yes | yes | 1.41, 1.41 | stationary (complex) |
| (−0.6, 0.35) | −0.25 yes | 0.95 yes | yes | 2.75, 1.04 | stationary |
| (0.8, 0.4) | 1.2 **no** | −0.4 yes | yes | 2.87, 0.87 | not stationary |
| (0.3, −1.1) | −0.8 yes | −1.4 yes | **no** | 0.95, 0.95 | not stationary |
| (−0.9, 0.3) | −0.6 yes | 1.2 **no** | yes | 3.86, 0.86 | not stationary |

Notice: whenever an inequality fails, at least one root has modulus below 1. The two tests always agree.

The same six models as points in the $(\phi_1, \phi_2)$ plane: the three stationary ones sit inside the triangle, and B sits under the parabola, where the roots are complex.

<<SVG:ar2_stationarity_triangle>>

## Complex Roots Make Cycles

The roots of $1 - \phi_1z - \phi_2z^2$ are complex when the discriminant is negative:

:::formula ar2-complex | AR(2) complex roots (cycles)
$$\phi_1^2 + 4\phi_2 < 0.$$

*Derive it:* the discriminant of $m^2 - \phi_1m - \phi_2 = 0$ is negative.
:::

That needs $\phi_2 < 0$, and it is the lower part of the triangle, below the curve $\phi_2 = -\phi_1^2/4$. Complex roots come as a conjugate pair with the same modulus. Since the product of the two roots is $-1/\phi_2$, that modulus is

$$|z| = \frac{1}{\sqrt{-\phi_2}}.$$

A complex pair means the hidden "AR(1) coefficients" are complex numbers, and powers of a complex number **rotate** as they shrink. The result is a series (and an ACF) that swings up and down in a **damped wave**: a pseudo-cycle. The damping per step is $\sqrt{-\phi_2}$ and the average cycle length is

:::formula ar2-period | AR(2) cycle period
$$P = \frac{2\pi}{\omega}, \qquad \cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}.$$

*Derive it:* write the complex roots as $r e^{\pm i\omega}$; the real part gives $2r\cos\omega = \phi_1$ and the product gives $r^2 = -\phi_2$.
:::

The derivation of $\cos\omega$ is in [AR(2) and the Yule–Walker Equations](/04_4_ar2_yule_walker).

| $(\phi_1, \phi_2)$ | $\phi_1^2 + 4\phi_2$ | modulus $1/\sqrt{-\phi_2}$ | $\cos\omega$ | $\omega$ (rad) | period $P$ |
|---|---|---|---|---|---|
| (1.2, −0.5) | −0.56 | 1.414 | 0.849 | 0.558 | 11.3 |
| (1.2, −0.7) | −1.36 | 1.195 | 0.717 | 0.771 | 8.15 |
| (1.2, −0.85), midsem Q10(c) | −1.96 | 1.085 | 0.651 | 0.862 | 7.29 |

:::note Slide typo
One slide says the roots for $(1.2, -0.5)$ are $1.2 \pm 0.75i$ "with modulus 2". The roots are right but the modulus is $\sqrt{1.2^2 + 0.748^2} = \sqrt{2} = 1.41$, as the slide's own table says (and as $1/\sqrt{0.5} = 1.41$ confirms).
:::

This is how an ARMA model produces a **cyclical** component (sunspots, lynx, business cycles): a cycle whose length is only "on average" $P$, because new shocks keep restarting it. See [Cycles and Seasonality](/06_4_cycles_seasonality).

## Invertibility: The Same Test on the MA Polynomial

In [MA processes](/04_1_ma_processes) you saw that $e_t = Y_t - \theta Y_{t-1} + \theta^2Y_{t-2} - \cdots$ converges only when $|\theta| < 1$. In operator language: $e_t = \frac{1}{1 + \theta B}Y_t$, which is a geometric series in $-\theta B$. The root of $1 + \theta z$ is $z = -1/\theta$, outside the unit circle exactly when $|\theta| < 1$. So:

| Property | Test on | Condition | Meaning |
|---|---|---|---|
| **Stationary** (causal) | AR polynomial $\phi(z)$ | all roots $\lvert z\rvert > 1$ | can write $Y_t$ as an MA($\infty$) of past shocks; shocks fade |
| **Invertible** | MA polynomial $\theta(z)$ | all roots $\lvert z\rvert > 1$ | can write $e_t$ as an AR($\infty$) of past $Y$'s; shocks recoverable |

Two free facts:

- An MA($q$) is **always stationary** (its AR polynomial is just 1, with no roots).
- An AR($p$) is **always invertible** (its MA polynomial is just 1).

**Midsem Q6.** $X_t = Z_t - 1.3Z_{t-1} + 0.4Z_{t-2} = (1 - 1.3B + 0.4B^2)Z_t$. It is an MA(2), so it is stationary automatically. For invertibility, factor: $1 - 1.3z + 0.4z^2 = (1 - 0.5z)(1 - 0.8z)$, roots $z = 2$ and $z = 1.25$, both outside the unit circle: **invertible**. (Older notes called this a "stationarity" check; it is the MA polynomial, so it is invertibility.)

## The Proof Is What You Just Did

"Show that the AR(1) $Y_t = \phi Y_{t-1} + e_t$ is stationary if and only if the root of $1 - \phi z$ lies outside the unit circle."

1. Substitute the equation into itself $n$ times: $Y_t = e_t + \phi e_{t-1} + \dots + \phi^{n-1}e_{t-n+1} + \phi^nY_{t-n}$.
2. If $|\phi| < 1$, the leftover $\phi^nY_{t-n} \to 0$ **because $\phi^n \to 0$**, and $Y_t = \sum_{j\ge0}\phi^je_{t-j}$ with $\text{Var}(Y_t) = \frac{\sigma^2}{1-\phi^2}$, finite and constant. Stationary.
3. If $|\phi| \ge 1$, the weights $\phi^j$ do not shrink, so the variance either grows with $t$ ($\phi = \pm 1$) or explodes ($|\phi| > 1$). Not stationary.
4. The root of $1 - \phi z$ is $1/\phi$, so $|\phi| < 1 \iff |z| > 1$.
5. For an AR($p$), factor $\phi(B) = \prod_i(1 - a_iB)$ and apply steps 1 to 4 to each factor: stationary iff every $|a_i| < 1$, iff every root $1/a_i$ lies outside the unit circle.

:::key
- $B^kY_t = Y_{t-k}$, $Bc = c$; treat $B$ as a number. $(1 - B)^2 \ne 1 - B^2$.
- ARMA: $\phi(B)Y_t = \theta(B)e_t$ with $\phi(B) = 1 - \phi_1B - \dots$ (minus signs) and $\theta(B) = 1 + \theta_1B + \dots$ (plus, this chapter).
- Stationary iff all roots of $\phi(z)$ have $|z| > 1$; invertible iff all roots of $\theta(z)$ do. Root = 1/coefficient of each factor.
- Unit root iff $\phi(1) = 1 - \sum\phi_j = 0$; remove $(1 - B)$ factors to find $d$ in ARIMA($p, d, q$).
- AR(2) triangle: $\phi_1 + \phi_2 < 1$, $\phi_2 - \phi_1 < 1$, $|\phi_2| < 1$. Complex roots ($\phi_1^2 + 4\phi_2 < 0$) give damped cycles.
:::

:::mistakes
- Testing the **MA** polynomial for stationarity. The MA polynomial tests invertibility; MA models are always stationary.
- Requiring roots **inside** the unit circle. It is the coefficients (reciprocals of the roots) that must be inside; the roots must be outside.
- Counting $(1 - 0.2B)(1 - B)$ as AR order 2. Remove the $(1 - B)$ first: $p = 1$, $d = 1$.
- Reading $X_t + 1.6X_{t-1}$ as $\phi_1 = +1.6$. Move it to the right-hand side: $\phi_1 = -1.6$.
- Confusing $\nabla^2 = (1 - B)^2$ (difference twice) with $\nabla_2 = 1 - B^2$ (lag-2 difference).
:::

:::exam
- "Express the model in B notation and determine whether it is stationary and/or invertible" (midsem Q6, Q8): factor, find roots, state which polynomial tests what.
- "Classify $(1 + 0.6B)(1 - B)Y_t = (1 - B + 0.25B^2)e_t$ as ARIMA($p, d, q$). Stationary? Invertible?" (STAT 520 final). See Quick Check Q2.
- "$Y_t = 1.5Y_{t-1} - 0.5Y_{t-2} + e_t$ is ARIMA($p, d, q$); find $p, d, q$" (Madras School of Economics 2026): ARIMA(1,1,0).
- "Why must the roots lie outside the unit circle?" Answer with the AR(1) geometric-series argument and the factorisation.
- "Is the AR(2) with $\phi = (0.6, 0.5)$ stationary? With $(0.4, -0.3)$? Real or complex roots?" (slide exercise).
:::

:::def
The **backshift operator** is defined by $B^kY_t = Y_{t-k}$. An ARMA($p, q$) model is $\phi(B)Y_t = \theta(B)e_t$ with $\phi(B) = 1 - \phi_1B - \dots - \phi_pB^p$ and $\theta(B) = 1 + \theta_1B + \dots + \theta_qB^q$. It is **stationary** (causal) if all roots of $\phi(z) = 0$ lie outside the unit circle, and **invertible** if all roots of $\theta(z) = 0$ lie outside the unit circle. A root at $z = 1$ is a **unit root**; it occurs exactly when $\phi(1) = 0$.
:::

## Quick Check

:::q Q1 · Is the AR(2) with $\phi = (0.6, 0.5)$ stationary? And with $\phi = (0.4, -0.3)$? Real or complex roots for the second?
:::ans
$(0.6, 0.5)$: $\phi_1 + \phi_2 = 1.1 > 1$, so **not stationary** (roots $0.936$ and $-2.136$; one is inside the unit circle).
$(0.4, -0.3)$: $0.1 < 1$, $\phi_2 - \phi_1 = -0.7 < 1$, $|\phi_2| = 0.3 < 1$: **stationary**. $\phi_1^2 + 4\phi_2 = 0.16 - 1.2 = -1.04 < 0$, so the roots are **complex** (modulus $1/\sqrt{0.3} = 1.83$) and the ACF is a damped wave.
:::
:::

:::q Q2 · (STAT 520) Classify $(1 + 0.6B)(1 - B)Y_t = (1 - B + 0.25B^2)e_t$. Stationary? Invertible?
:::ans
AR side: one $(1 - B)$ factor, so $d = 1$; the factor $(1 + 0.6B)$ gives $p = 1$ (root $-1.67$, outside). MA side: $1 - B + 0.25B^2 = (1 - 0.5B)^2$, so $q = 2$, with a double root at $z = 2$. **ARIMA(1,1,2)**. Not stationary (unit root). Invertible (MA roots $2 > 1$).
:::
:::

:::q Q3 · Midsem Q8(c). Write $X_t = 0.5X_{t-1} + Z_t - 1.3Z_{t-1} + 0.4Z_{t-2}$ in $B$ notation. Stationary? Invertible?
:::ans
$(1 - 0.5B)X_t = (1 - 1.3B + 0.4B^2)Z_t$: an ARMA(1,2). AR root $z = 2 > 1$: **stationary**. MA polynomial $(1 - 0.5z)(1 - 0.8z)$, roots $2$ and $1.25$, both $> 1$: **invertible**.
:::
:::
