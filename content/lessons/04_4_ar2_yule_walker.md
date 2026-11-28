**For an AR(2), multiply the model by a past value $Y_{t-k}$ and take expectations: the shock drops out and you get the Yule–Walker recursion $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$. Two starting values, $\rho_1 = \frac{\phi_1}{1-\phi_2}$ and $\rho_0 = 1$, then generate the whole ACF, and the $k = 0$ equation gives the variance.** Depending on the roots, that ACF decays smoothly, flips sign every lag, or swings in a damped wave.

## The Problem: Two Lags of Memory

$$Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$$

Today depends on yesterday **and** the day before. Midsem Problem Sheet Q10 asks you to compute and plot $\gamma(h)$ for $h \le 5$ for three such models, with $\sigma^2 = 1$:

- (a) $X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$
- (b) $X_t - 0.4X_{t-1} - 0.45X_{t-2} = Z_t$
- (c) $X_t - 1.2X_{t-1} + 0.85X_{t-2} = Z_t$

[Shock bookkeeping](/02_2_shock_bookkeeping) is painful here, because $Y_t$ contains infinitely many shocks with messy weights. [Unrolling](/02_4_unrolling) an AR(2) by hand is worse. You need a method that works directly on the equation.

## The Idea: Ask How Today Relates to k Steps Back

Take the model and ask "how does $Y_t$ move with $Y_{t-k}$?". Multiply both sides by $Y_{t-k}$ and average ([multiply and take expectations](/02_3_multiply_and_expect)):

$$E(Y_tY_{t-k}) = \phi_1E(Y_{t-1}Y_{t-k}) + \phi_2E(Y_{t-2}Y_{t-k}) + E(e_tY_{t-k}).$$

Each term is an autocovariance at some lag, except the last one, which is **zero for $k \ge 1$**: $Y_{t-k}$ is built only from shocks up to time $t-k$, and today's shock $e_t$ is "future news" relative to all of them ([the future-news rule](/02_1_white_noise)). So covariances obey the same recursion as the series itself, minus the noise.

:::analogy
Rumours in an office where everyone repeats a fraction of what they heard yesterday and the day before. How much does today's rumour level resemble the level three days ago? It resembles yesterday's (which resembled the level three days ago) and the day before's (likewise). The resemblance itself passes down the same chain, with the same weights $\phi_1$ and $\phi_2$, just without fresh gossip, because fresh gossip is unrelated to anything said three days ago.
:::

## Discover It With Numbers

Take the slides' $Y_t = 0.5Y_{t-1} + 0.3Y_{t-2} + e_t$ (mean zero). Multiply by $Y_{t-1}$, take expectations, divide by $\gamma_0$:

$$\rho_1 = 0.5\rho_0 + 0.3\rho_{-1} = 0.5 + 0.3\rho_1.$$

The ACF is symmetric ($\rho_{-1} = \rho_1$), so $\rho_1$ appears on both sides. Solve: $0.7\rho_1 = 0.5$, $\rho_1 = 0.714$. Then just keep going:

$$\rho_2 = 0.5(0.714) + 0.3(1) = 0.657, \qquad \rho_3 = 0.5(0.657) + 0.3(0.714) = 0.543, \quad \dots$$

That is the entire method. The rest of this lesson writes it in symbols and adds the variance.

## How It Works: The Yule–Walker Equations

### 1. The recursion (any k ≥ 1)

Multiply by $Y_{t-k}$, take expectations, and use $E(e_tY_{t-k}) = 0$:

:::formula yw-recursion | Yule–Walker recursion
$$\gamma_k = \phi_1\gamma_{k-1} + \phi_2\gamma_{k-2}, \qquad \rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2} \quad (k \ge 1).$$

*Derive it:* multiply the model by $Y_{t-k}$ and take $E$. For $k \ge 1$ the shock term $E(e_tY_{t-k})$ is 0.
:::

### 2. The starting values (k = 1 and k = 2)

At $k = 1$, use $\rho_0 = 1$ and $\rho_{-1} = \rho_1$:

:::formula ar2-rho1 | AR(2) lag-1 correlation
$$\rho_1 = \phi_1 + \phi_2\rho_1 \quad\Rightarrow\quad \rho_1 = \frac{\phi_1}{1 - \phi_2}.$$

*Derive it:* the recursion at $k = 1$, using $\rho_{-1} = \rho_1$.
:::

At $k = 2$:

:::formula ar2-rho2 | AR(2) lag-2 correlation
$$\rho_2 = \phi_1\rho_1 + \phi_2 = \frac{\phi_1^2}{1 - \phi_2} + \phi_2.$$

*Derive it:* the recursion at $k = 2$, with $\rho_0 = 1$.
:::

These two lines are what the textbooks call the **Yule–Walker equations**. Nothing more.

### 3. The variance (k = 0)

Now multiply by $Y_t$ itself. This time the noise term does **not** vanish: $Y_t$ contains $e_t$ with coefficient 1, so $E(e_tY_t) = \sigma^2$.

$$\gamma_0 = \phi_1\gamma_1 + \phi_2\gamma_2 + \sigma^2.$$

Divide through by $\gamma_0$ to replace $\gamma_1, \gamma_2$ with $\rho_1\gamma_0, \rho_2\gamma_0$, and solve:

$$\gamma_0 = \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2}.$$

If you substitute $\rho_1$ and $\rho_2$, this is the same as the closed form some books quote:

:::formula ar2-var | Variance of AR(2)
$$\gamma_0 = \frac{(1 - \phi_2)\,\sigma^2}{(1 + \phi_2)\left[(1 - \phi_2)^2 - \phi_1^2\right]}.$$

*Derive it:* the $k = 0$ equation picks up $+\sigma^2$ from $E(e_tY_t)$; substitute $\rho_1$ and $\rho_2$.
:::

For $(0.5, 0.3)$ with $\sigma^2 = 1$ both give $\gamma_0 = 2.244$. In an exam, use the first form: it is easier to derive and to compute.

### 4. The mean (with a constant)

With $Y_t = c + \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$, take expectations with $E(Y_t) = \mu$ for all $t$:

$$\mu = c + \phi_1\mu + \phi_2\mu \quad\Rightarrow\quad \mu = \frac{c}{1 - \phi_1 - \phi_2}.$$

Slide example: $c = 3$, $\phi = (0.5, 0.2)$ gives $\mu = 3/0.3 = 10$. The constant does not change the ACF; subtract $\mu$ and the model is the mean-zero one above.

## The Shape of the ACF: Three Kinds of Roots

The recursion $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ is solved by powers: try $\rho_k = m^k$ and divide by $m^{k-2}$:

$$m^2 - \phi_1m - \phi_2 = 0.$$

The two solutions $m_1, m_2$ are the **reciprocals** of the roots of $1 - \phi_1z - \phi_2z^2$ (the "hidden AR(1) coefficients" of [the backshift lesson](/04_3_backshift_roots)), so stationarity means $|m_1|, |m_2| < 1$ and the ACF is a mix of decaying powers. What it looks like depends on the $m$'s:

| Roots | Condition | ACF shape |
|---|---|---|
| real, dominant one positive | $\phi_1^2 + 4\phi_2 \ge 0$, $\phi_1 > 0$ | smooth decay, all positive |
| real, dominant one negative | $\phi_1^2 + 4\phi_2 \ge 0$, $\phi_1 < 0$ | sign flips every lag while decaying |
| complex pair | $\phi_1^2 + 4\phi_2 < 0$ | **damped wave**: goes negative, comes back, shrinking |

### Where the cycle formula comes from

For complex roots write $m = re^{\pm i\omega}$. Read two facts off the quadratic $m^2 - \phi_1m - \phi_2 = 0$:

- **Product of the roots** $= r^2 = -\phi_2$, so the damping factor per step is $r = \sqrt{-\phi_2}$.
- **Sum of the roots** $= 2r\cos\omega = \phi_1$, so $\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}$.

The ACF behaves like $r^k\cos(\omega k + \text{phase})$: a wave of angular frequency $\omega$ that shrinks by $r$ each step, with average period

$$P = \frac{2\pi}{\omega}.$$

**Slide example** $\phi = (1.2, -0.5)$: $\rho_1 = 1.2/1.5 = 0.8$, then $0.46,\ 0.152,\ -0.048,\ -0.133,\ -0.136$. It turns negative at lag 4 and the period is $11.3$ steps.

## Worked: Midsem Q10, All Three Parts

Recipe: read off $\phi_1, \phi_2$ (watch the signs), compute $\rho_1$, run the recursion, then $\gamma_0$ and $\gamma_k = \rho_k\gamma_0$.

**(a)** $X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$ means $X_t = -1.6X_{t-1} - 0.64X_{t-2} + Z_t$, so $\phi_1 = -1.6$, $\phi_2 = -0.64$. The polynomial $1 + 1.6z + 0.64z^2 = (1 + 0.8z)^2$ has a double root at $z = -1.25$ (stationary, but only just). $\rho_1 = \frac{-1.6}{1.64} = -0.976$.

**(b)** $\phi_1 = 0.4$, $\phi_2 = 0.45$. $1 - 0.4z - 0.45z^2 = (1 - 0.9z)(1 + 0.5z)$, roots $1.11$ and $-2$. $\rho_1 = \frac{0.4}{0.55} = 0.727$.

**(c)** $\phi_1 = 1.2$, $\phi_2 = -0.85$. $\phi_1^2 + 4\phi_2 = 1.44 - 3.4 = -1.96 < 0$: complex roots of modulus $1/\sqrt{0.85} = 1.085$. $\rho_1 = \frac{1.2}{1.85} = 0.649$.

| $h$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| (a) $\gamma(h)$ | 35.15 | −34.29 | 32.37 | −29.85 | 27.04 | −24.16 |
| (b) $\gamma(h)$ | 2.662 | 1.936 | 1.972 | 1.660 | 1.551 | 1.368 |
| (c) $\gamma(h)$ | 6.221 | 4.035 | −0.446 | −3.965 | −4.379 | −1.885 |

(These were also checked independently by computing $\gamma_k = \sigma^2\sum_j\psi_j\psi_{j+k}$ from the MA($\infty$) weights; both methods agree.)

What to write about the shapes:

- **(a)** Sign flips every lag and decays slowly. The repeated root $-1.25$ is negative and close to the unit circle, so the series zig-zags and remembers for a long time. The variance is huge (35) for the same reason.
- **(b)** All positive and slowly decaying, because the root $1.11$ sits close to 1. Note $\gamma(2) > \gamma(1)$: with a large positive $\phi_2$ the lag-2 link can beat the lag-1 link, so the ACF need not decrease at every step.
- **(c)** A **damped wave**: positive, then negative from lag 2, bottoming out around lag 4, and coming back. $\cos\omega = \frac{1.2}{2\sqrt{0.85}} = 0.651$, $\omega = 0.862$, period $P = 7.29$ steps.

All three are stationary (check the triangle: for (a) $\phi_1 + \phi_2 = -2.24 < 1$, $\phi_2 - \phi_1 = 0.96 < 1$, $|\phi_2| = 0.64 < 1$).

## Running Yule–Walker Backwards: Estimation

The same two equations can be read the other way: if you know $\rho_1, \rho_2$ (from data), solve for $\phi_1, \phi_2$. In matrix form:

:::formula yw-estimate | Yule–Walker estimates for AR(2)
$$\begin{pmatrix}1 & \rho_1\\ \rho_1 & 1\end{pmatrix}\begin{pmatrix}\phi_1\\ \phi_2\end{pmatrix} = \begin{pmatrix}\rho_1\\ \rho_2\end{pmatrix}.$$

*Derive it:* the $k = 1, 2$ equations as a linear system; plug in sample $r_1, r_2$ and solve for $\phi$.
:::

**Madras School of Economics 2026** gave $\hat\rho_1 = 0.6$, $\hat\rho_2 = 0.2$; take also $\hat\gamma_0 = 4$ (as in the mock paper). Solving gives $\hat\phi_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2} = \frac{0.2 - 0.36}{0.64} = -0.25$ and $\hat\phi_1 = \frac{\rho_1(1 - \rho_2)}{1 - \rho_1^2} = \frac{0.6 \times 0.8}{0.64} = 0.75$. The $k = 0$ equation gives the noise variance: $\hat\sigma^2 = \hat\gamma_0(1 - \hat\phi_1\hat\rho_1 - \hat\phi_2\hat\rho_2) = 4(0.6) = 2.4$. This is Yule–Walker estimation, covered in [Estimation](/07_2_estimation).

Notice $\hat\phi_2$ is exactly the formula for the lag-2 PACF $\alpha_2$. That is no coincidence: for an AR(2), $\alpha_2 = \phi_2$ and $\alpha_k = 0$ beyond, which is why the [PACF](/05_2_pacf_identification) identifies the AR order.

## The Proof Is What You Just Did

"Derive the Yule–Walker equations and the variance of a stationary AR(2)."

1. Assume stationarity and mean zero; multiply $Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$ by $Y_{t-k}$ and take expectations.
2. For $k \ge 1$: $E(e_tY_{t-k}) = 0$ **because $Y_{t-k}$ depends only on $e_{t-k}, e_{t-k-1}, \dots$, all uncorrelated with $e_t$**. Hence $\gamma_k = \phi_1\gamma_{k-1} + \phi_2\gamma_{k-2}$; divide by $\gamma_0$.
3. $k = 1$ with $\rho_{-1} = \rho_1$ (symmetry of the ACF): $\rho_1 = \frac{\phi_1}{1-\phi_2}$. $k = 2$: $\rho_2 = \phi_1\rho_1 + \phi_2$.
4. For $k = 0$: $E(e_tY_t) = \sigma^2$ **because $Y_t = e_t + (\text{terms in past shocks})$**. Hence $\gamma_0 = \phi_1\gamma_1 + \phi_2\gamma_2 + \sigma^2$, giving $\gamma_0 = \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2}$.

The two bold reasons are what separate full marks from half marks.

:::key
- Multiply by $Y_{t-k}$ and take expectations: $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ for $k \ge 1$.
- $\rho_1 = \frac{\phi_1}{1-\phi_2}$ (uses $\rho_{-1} = \rho_1$), $\rho_2 = \phi_1\rho_1 + \phi_2$.
- $\gamma_0 = \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2}$ from the $k = 0$ equation, where $E(e_tY_t) = \sigma^2$.
- Complex roots ($\phi_1^2 + 4\phi_2 < 0$): damped wave, damping $\sqrt{-\phi_2}$, $\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}$, period $2\pi/\omega$.
- Read backwards, the same equations estimate $\phi_1, \phi_2$ from $\rho_1, \rho_2$.
:::

:::mistakes
- Writing $\rho_1 = \phi_1$ (true only for AR(1)). In an AR(2) the lag-2 term feeds back: $\rho_1 = \frac{\phi_1}{1 - \phi_2}$.
- Setting $E(e_tY_t) = 0$ in the variance equation. Today's value contains today's shock: it is $\sigma^2$.
- Sign slips when the model is written with everything on the left: $X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$ has $\phi_1 = -1.6$, $\phi_2 = -0.64$.
- Sketching a smooth decay for complex roots. The ACF goes negative and oscillates.
- Using $\gamma_k$ and $\rho_k$ interchangeably. Q10 asks for $\gamma(h)$: multiply each $\rho_h$ by $\gamma_0$.
:::

:::exam
- "Derive the Yule–Walker equations for an AR(2) and hence find $\rho_1$, $\rho_2$ and $\gamma_0$" (classic 8 to 10 marks).
- "Plot $\gamma(h)$ for $h \le 5$" for given AR(2)'s (midsem Q10), with a comment on the shape.
- "Find the period of the pseudo-cycle of $Y_t = 1.2Y_{t-1} - 0.7Y_{t-2} + e_t$" (slides: $P = 8.15$).
- Estimation direction: "$\hat\rho_1 = 0.6$, $\hat\rho_2 = 0.2$: write Yule–Walker in matrix form and solve" (Madras School of Economics 2026).
:::

:::def
For a stationary AR(2) $Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$, the **Yule–Walker equations** are $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ for $k \ge 1$, obtained by multiplying by $Y_{t-k}$ and taking expectations (using $E(e_tY_{t-k}) = 0$). They give $\rho_1 = \frac{\phi_1}{1-\phi_2}$, $\rho_2 = \phi_1\rho_1 + \phi_2$, and, from the $k = 0$ equation, $\gamma_0 = \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2}$.
:::

## Quick Check

:::q Q1 · AR(2) with $\phi = (0.6, 0.2)$. Find $\rho_1, \rho_2, \rho_3$ and $\gamma_0$ for $\sigma^2 = 1$.
:::ans
$\rho_1 = \frac{0.6}{0.8} = 0.75$; $\rho_2 = 0.6(0.75) + 0.2 = 0.65$; $\rho_3 = 0.6(0.65) + 0.2(0.75) = 0.54$. $\gamma_0 = \frac{1}{1 - 0.6(0.75) - 0.2(0.65)} = \frac{1}{0.42} = 2.381$.
:::
:::

:::q Q2 · Without computing the ACF, describe its shape for $Y_t = 1.2Y_{t-1} - 0.7Y_{t-2} + e_t$.
:::ans
$\phi_1^2 + 4\phi_2 = 1.44 - 2.8 = -1.36 < 0$: complex roots, so a **damped wave**. Damping $\sqrt{0.7} = 0.837$ per step; $\cos\omega = \frac{1.2}{2\sqrt{0.7}} = 0.717$, $\omega = 0.771$, period $2\pi/0.771 = 8.15$ steps. (The actual values are $0.706, 0.147, -0.318, -0.484, \dots$: negative from lag 3.)
:::
:::

:::q Q3 · Why does the $k = 1$ equation give $\rho_1$ on both sides, but the $k = 3$ equation does not?
:::ans
At $k = 1$ the term $\phi_2\rho_{k-2}$ is $\phi_2\rho_{-1}$, and by symmetry $\rho_{-1} = \rho_1$, so the unknown appears on the right as well. At $k = 3$ the right side is $\phi_1\rho_2 + \phi_2\rho_1$, both already known, so it is a straight substitution.
:::
:::
