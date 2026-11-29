**For an AR(2), multiply the model by a past value $Y_{t-k}$ and take expectations: the shock drops out and you get the Yule–Walker recursion $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$. Two starting values, $\rho_1 = \frac{\phi_1}{1-\phi_2}$ and $\rho_0 = 1$, then generate the whole ACF, and the $k = 0$ equation gives the variance.** Depending on the roots, that ACF decays smoothly, flips sign every lag, or swings in a damped wave. This is the move you already used for the AR(1) ACF in lesson 3.6; here it becomes a general tool for any AR or ARMA model.

*You need:* [3.4 The Future-News Rule](/03_4_future_news), [3.6 AR(1)](/03_6_ar1_random_walk) (section 4, the same move on AR(1)) and [4.1 Roots and the AR(2) Triangle](/04_1_backshift_roots).

## The Problem: Two Lags of Memory

$$Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$$

Today depends on yesterday **and** the day before. Midsem Problem Sheet Q10 asks you to compute and plot $\gamma(h)$ for $h \le 5$ for three such models, with $\sigma^2 = 1$:

- (a) $X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$
- (b) $X_t - 0.4X_{t-1} - 0.45X_{t-2} = Z_t$
- (c) $X_t - 1.2X_{t-1} + 0.85X_{t-2} = Z_t$

[Shock bookkeeping](/03_1_shock_bookkeeping) is painful here, because $Y_t$ contains infinitely many shocks with messy weights. [Unrolling](/03_3_unrolling) an AR(2) by hand is worse. You need a method that works directly on the equation.

## The Idea: Ask How Today Relates to k Steps Back

Take the model and ask "how does $Y_t$ move with $Y_{t-k}$?". Multiply both sides by $Y_{t-k}$ and average, exactly as you did for the AR(1) ACF in [lesson 3.6](/03_6_ar1_random_walk):

$$E(Y_tY_{t-k}) = \phi_1E(Y_{t-1}Y_{t-k}) + \phi_2E(Y_{t-2}Y_{t-k}) + E(e_tY_{t-k}).$$

Each term is an autocovariance at some lag, except the last one, which is **zero for $k \ge 1$**: $Y_{t-k}$ is built only from shocks up to time $t-k$, and today's shock $e_t$ is "future news" relative to all of them ([the future-news rule](/03_4_future_news)). So covariances obey the same recursion as the series itself, minus the noise.

:::analogy
Rumours in an office where everyone repeats a fraction of what they heard yesterday and the day before. How much does today's rumour level resemble the level three days ago? It resembles yesterday's (which resembled the level three days ago) and the day before's (likewise). The resemblance itself passes down the same chain, with the same weights $\phi_1$ and $\phi_2$, just without fresh gossip, because fresh gossip is unrelated to anything said three days ago.
:::

## Discover It With Numbers

Take the slides' $Y_t = 0.5Y_{t-1} + 0.3Y_{t-2} + e_t$ (mean zero, stationary).

*Step 1. Multiply by $Y_{t-1}$ and take expectations:*

$$E(Y_tY_{t-1}) = 0.5\,E(Y_{t-1}Y_{t-1}) + 0.3\,E(Y_{t-2}Y_{t-1}) + E(e_tY_{t-1}).$$

*Step 2. Name each term by its gap:* $E(Y_tY_{t-1}) = \gamma_1$; $E(Y_{t-1}Y_{t-1}) = \gamma_0$; $Y_{t-2}$ and $Y_{t-1}$ are one apart, so $E(Y_{t-2}Y_{t-1}) = \gamma_1$; and $E(e_tY_{t-1}) = 0$ (future news). So

$$\gamma_1 = 0.5\gamma_0 + 0.3\gamma_1.$$

*Step 3. Divide by $\gamma_0$:* $\rho_1 = 0.5 + 0.3\rho_1$. The unknown $\rho_1$ appears on both sides, because the gap from $Y_{t-2}$ to $Y_{t-1}$ is also 1 (in symbols, $\rho_{-1} = \rho_1$).

*Step 4. Solve:* $\rho_1 - 0.3\rho_1 = 0.5$, so $0.7\rho_1 = 0.5$ and $\rho_1 = 0.714$.

*Step 5. Keep going* with $\rho_k = 0.5\rho_{k-1} + 0.3\rho_{k-2}$:

$$\rho_2 = 0.5(0.714) + 0.3(1) = 0.357 + 0.3 = 0.657, \qquad \rho_3 = 0.5(0.657) + 0.3(0.714) = 0.329 + 0.214 = 0.543, \quad \dots$$

That is the entire method. The rest of this lesson writes it in symbols and adds the variance.

## How It Works: The Yule–Walker Equations

### 1. The recursion (any k ≥ 1)

Multiply by $Y_{t-k}$, take expectations, and use $E(e_tY_{t-k}) = 0$:

:::formula yw-recursion | Yule–Walker recursion
$$\gamma_k = \phi_1\gamma_{k-1} + \phi_2\gamma_{k-2}, \qquad \rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2} \quad (k \ge 1).$$

*Derive it:* multiply the model by $Y_{t-k}$ and take $E$. For $k \ge 1$ the shock term $E(e_tY_{t-k})$ is 0.
:::

:::try AR(2) with $(\phi_1, \phi_2) = (0.5, 0.3)$ has $\rho_1 = 0.714$, $\rho_2 = 0.657$. Use the recursion for $\rho_3$ and $\rho_4$.
:::ans
**Step 1.** $\rho_3 = 0.5\rho_2 + 0.3\rho_1 = 0.5(0.657) + 0.3(0.714) = 0.329 + 0.214 = 0.543$.

**Step 2.** $\rho_4 = 0.5\rho_3 + 0.3\rho_2 = 0.5(0.543) + 0.3(0.657) = 0.271 + 0.197 = 0.469$.

**Step 3.** Real roots with positive $\phi$'s: a smooth decay, no sign changes.
:::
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

:::try Find $\rho_1$ for the AR(2)'s $(0.5, 0.3)$ and $(1.0, -0.5)$.
:::ans
**Step 1.** $(0.5, 0.3)$: $\rho_1 = \frac{0.5}{1 - 0.3} = \frac{0.5}{0.7} = 0.714$.

**Step 2.** $(1.0, -0.5)$: $\rho_1 = \frac{1.0}{1 + 0.5} = 0.667$.

**Step 3. Check the first:** $\rho_1 = \phi_1 + \phi_2\rho_1 = 0.5 + 0.3(0.714) = 0.714$ ✓.
:::
:::

:::try Find $\rho_2$ for the same two AR(2)'s.
:::ans
**Step 1.** $(0.5, 0.3)$: $\rho_2 = 0.5(0.714) + 0.3 = 0.657$, or $\frac{0.25}{0.7} + 0.3 = 0.357 + 0.3 = 0.657$ ✓.

**Step 2.** $(1.0, -0.5)$: $\rho_2 = 1.0(0.667) - 0.5 = 0.167$.

**Step 3.** The second model's ACF drops fast and will turn negative ($\rho_3 = 0.167 - 0.333 = -0.167$): the cycle from the complex roots.
:::
:::

### 3. The variance (k = 0)

Now multiply by $Y_t$ itself. This time the noise term does **not** vanish: $Y_t$ contains $e_t$ with coefficient 1, so $E(e_tY_t) = \sigma^2$.

$$\gamma_0 = \phi_1\gamma_1 + \phi_2\gamma_2 + \sigma^2.$$

Replace $\gamma_1, \gamma_2$ with $\rho_1\gamma_0, \rho_2\gamma_0$, and solve:

$$\begin{aligned} \gamma_0 &= \phi_1\rho_1\gamma_0 + \phi_2\rho_2\gamma_0 + \sigma^2 \\ \gamma_0(1 - \phi_1\rho_1 - \phi_2\rho_2) &= \sigma^2 && \text{move the } \gamma_0 \text{ terms left, factor} \\ \gamma_0 &= \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2} \end{aligned}$$

If you substitute $\rho_1$ and $\rho_2$, this is the same as the closed form some books quote:

:::formula ar2-var | Variance of AR(2)
$$\gamma_0 = \frac{(1 - \phi_2)\,\sigma^2}{(1 + \phi_2)\left[(1 - \phi_2)^2 - \phi_1^2\right]}.$$

*Derive it:* the $k = 0$ equation picks up $+\sigma^2$ from $E(e_tY_t)$; substitute $\rho_1$ and $\rho_2$.
:::

Where the closed form comes from (you will not need to reproduce it): put $\rho_1 = \frac{\phi_1}{1-\phi_2}$ and $\rho_2 = \frac{\phi_1^2}{1-\phi_2} + \phi_2$ into the denominator and use the common denominator $1 - \phi_2$:

$$1 - \phi_1\rho_1 - \phi_2\rho_2 = \frac{(1 - \phi_2) - \phi_1^2 - \phi_2\phi_1^2 - \phi_2^2(1 - \phi_2)}{1 - \phi_2} = \frac{(1 - \phi_2)(1 - \phi_2^2) - \phi_1^2(1 + \phi_2)}{1 - \phi_2} = \frac{(1 + \phi_2)\big[(1-\phi_2)^2 - \phi_1^2\big]}{1 - \phi_2},$$

using $1 - \phi_2^2 = (1 - \phi_2)(1 + \phi_2)$ to pull out $(1 + \phi_2)$. Flip it over and multiply by $\sigma^2$.

For $(0.5, 0.3)$ with $\sigma^2 = 1$: first form, $\dfrac{1}{1 - 0.5(0.714) - 0.3(0.657)} = \dfrac{1}{1 - 0.357 - 0.197} = \dfrac{1}{0.446} = 2.244$; closed form, $\dfrac{0.7}{1.3(0.49 - 0.25)} = \dfrac{0.7}{0.312} = 2.244$. In an exam, use the first form: it is easier to derive and to compute.

:::try AR(2) $(0.5, 0.3)$ with $\sigma^2 = 1$. Find $\gamma_0$ two ways.
:::ans
**Step 1. Closed form:** $\gamma_0 = \frac{0.7}{1.3\,(0.49 - 0.25)} = \frac{0.7}{1.3 \times 0.24} = \frac{0.7}{0.312} = 2.244$.

**Step 2. From the lag-0 equation:** $\gamma_0 = \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2} = \frac{1}{1 - 0.357 - 0.197} = \frac{1}{0.446} = 2.244$ ✓.

**Step 3.** The second route is easier to remember: it is the $k = 0$ equation with $\rho_1$, $\rho_2$ plugged in.
:::
:::

### 4. The mean (with a constant)

With $Y_t = c + \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$, take expectations with $E(Y_t) = \mu$ for all $t$:

$$\mu = c + \phi_1\mu + \phi_2\mu \quad\Rightarrow\quad \mu = \frac{c}{1 - \phi_1 - \phi_2}.$$

Slide example: $c = 3$, $\phi = (0.5, 0.2)$ gives $\mu = 3/(1 - 0.5 - 0.2) = 3/0.3 = 10$. The constant does not change the ACF; subtract $\mu$ and the model is the mean-zero one above.

## The Shape of the ACF: Three Kinds of Roots

The recursion $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ is solved by powers. Guess $\rho_k = m^k$ for some number $m$ and substitute:

$$m^k = \phi_1m^{k-1} + \phi_2m^{k-2}.$$

Divide both sides by $m^{k-2}$ (so $m^k \to m^2$, $m^{k-1} \to m$, $m^{k-2} \to 1$) and move everything left:

$$m^2 - \phi_1m - \phi_2 = 0.$$

The two solutions $m_1, m_2$ are the **reciprocals** of the roots of $1 - \phi_1z - \phi_2z^2$ (the "hidden AR(1) coefficients" of [the backshift lesson](/04_1_backshift_roots)), so stationarity means $|m_1|, |m_2| < 1$ and the ACF is a mix of decaying powers. What it looks like depends on the $m$'s:

| Roots | Condition | ACF shape |
|---|---|---|
| real, dominant one positive | $\phi_1^2 + 4\phi_2 \ge 0$, $\phi_1 > 0$ | smooth decay, all positive |
| real, dominant one negative | $\phi_1^2 + 4\phi_2 \ge 0$, $\phi_1 < 0$ | sign flips every lag while decaying |
| complex pair | $\phi_1^2 + 4\phi_2 < 0$ | **damped wave**: goes negative, comes back, shrinking |

Here are an AR(1) ($\phi = 0.6$) and the slide AR(2) ($\phi_1 = 1.2$, $\phi_2 = -0.5$) side by side: a simulated path, and the ACF the recursion produces. The AR(2) has complex roots, so its ACF dips below zero at lag 4 and comes back.

<<SVG:ar_paths_acf>>

### Where the cycle formula comes from

For complex roots write $m = re^{\pm i\omega}$. Read two facts off the quadratic $m^2 - \phi_1m - \phi_2 = 0$:

- **Product of the roots** $= r^2 = -\phi_2$, so the damping factor per step is $r = \sqrt{-\phi_2}$.
- **Sum of the roots** $= 2r\cos\omega = \phi_1$, so $\cos\omega = \frac{\phi_1}{2\sqrt{-\phi_2}}$.

The ACF behaves like $r^k\cos(\omega k + \text{phase})$: a wave of angular frequency $\omega$ that shrinks by $r$ each step, with average period

$$P = \frac{2\pi}{\omega}.$$

**Slide example** $\phi = (1.2, -0.5)$: $\rho_1 = 1.2/1.5 = 0.8$, then $0.46,\ 0.152,\ -0.048,\ -0.133,\ -0.136$. It turns negative at lag 4 and the period is $11.3$ steps.

:::work the slide example's ACF and period
**Given:** $Y_t = 1.2Y_{t-1} - 0.5Y_{t-2} + e_t$, so $\phi_1 = 1.2$, $\phi_2 = -0.5$.

**Step 1. Starting value** (the $k = 1$ equation): $\rho_1 = \dfrac{\phi_1}{1 - \phi_2} = \dfrac{1.2}{1 - (-0.5)} = \dfrac{1.2}{1.5} = 0.8$, and $\rho_0 = 1$.

**Step 2. Run the recursion** $\rho_k = 1.2\rho_{k-1} - 0.5\rho_{k-2}$:

| $k$ | calculation | $\rho_k$ |
|---|---|---|
| 2 | $1.2(0.8) - 0.5(1) = 0.96 - 0.5$ | $0.46$ |
| 3 | $1.2(0.46) - 0.5(0.8) = 0.552 - 0.4$ | $0.152$ |
| 4 | $1.2(0.152) - 0.5(0.46) = 0.1824 - 0.23$ | $-0.0476$ |
| 5 | $1.2(-0.0476) - 0.5(0.152) = -0.0571 - 0.076$ | $-0.1331$ |
| 6 | $1.2(-0.1331) - 0.5(-0.0476) = -0.1597 + 0.0238$ | $-0.1359$ |

**Step 3. Complex roots?** $\phi_1^2 + 4\phi_2 = 1.44 + 4(-0.5) = 1.44 - 2 = -0.56 < 0$: yes, so the ACF is a damped wave.

**Step 4. Damping and frequency.** $r = \sqrt{-\phi_2} = \sqrt{0.5} = 0.7071$. Then, from $\cos\omega = \dfrac{\phi_1}{2\sqrt{-\phi_2}}$:

$$\cos\omega = \frac{1.2}{2(0.7071)} = \frac{1.2}{1.4142} = 0.8485$$

so $\omega = \cos^{-1}(0.8485) = 0.5576$ radians.

**Step 5. Period:** $P = \dfrac{2\pi}{\omega} = \dfrac{6.2832}{0.5576} = 11.27 \approx 11.3$ steps.
:::

## Worked: Problem Sheet Q10, All Three Parts

First, what the three models look like. Each has a different kind of root, and the ACF shape follows:

<<SVG:ar2_q10_paths_acf>>

Recipe: read off $\phi_1, \phi_2$ (watch the signs), compute $\rho_1$, run the recursion, then $\gamma_0$ and $\gamma_k = \rho_k\gamma_0$. Keep four decimals in the intermediate steps; in (a) the denominator of $\gamma_0$ is tiny, so rounding early changes the answer.

**Step 1. Read off the coefficients and $\rho_1$.**

**(a)** $X_t + 1.6X_{t-1} + 0.64X_{t-2} = Z_t$ means $X_t = -1.6X_{t-1} - 0.64X_{t-2} + Z_t$, so $\phi_1 = -1.6$, $\phi_2 = -0.64$. The polynomial $1 + 1.6z + 0.64z^2 = (1 + 0.8z)^2$ has a double root at $z = -1.25$ (stationary, but only just). $\rho_1 = \frac{-1.6}{1.64} = -0.976$.

**(b)** $\phi_1 = 0.4$, $\phi_2 = 0.45$. $1 - 0.4z - 0.45z^2 = (1 - 0.9z)(1 + 0.5z)$, roots $1.11$ and $-2$. $\rho_1 = \frac{0.4}{0.55} = 0.727$.

**(c)** $\phi_1 = 1.2$, $\phi_2 = -0.85$. $\phi_1^2 + 4\phi_2 = 1.44 - 3.4 = -1.96 < 0$: complex roots of modulus $1/\sqrt{0.85} = 1.085$. $\rho_1 = \frac{1.2}{1.85} = 0.649$.

**Step 2. Run the recursion $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ for each model.**

(a) $\phi = (-1.6, -0.64)$:

| $k$ | calculation | $\rho_k$ |
|---|---|---|
| 1 | $-1.6/1.64$ | $-0.9756$ |
| 2 | $(-1.6)(-0.9756) + (-0.64)(1) = 1.5610 - 0.64$ | $0.9210$ |
| 3 | $(-1.6)(0.9210) + (-0.64)(-0.9756) = -1.4736 + 0.6244$ | $-0.8492$ |
| 4 | $(-1.6)(-0.8492) + (-0.64)(0.9210) = 1.3587 - 0.5894$ | $0.7692$ |
| 5 | $(-1.6)(0.7692) + (-0.64)(-0.8492) = -1.2307 + 0.5435$ | $-0.6873$ |

(b) $\phi = (0.4, 0.45)$:

| $k$ | calculation | $\rho_k$ |
|---|---|---|
| 1 | $0.4/0.55$ | $0.7273$ |
| 2 | $0.4(0.7273) + 0.45(1) = 0.2909 + 0.45$ | $0.7409$ |
| 3 | $0.4(0.7409) + 0.45(0.7273) = 0.2964 + 0.3273$ | $0.6236$ |
| 4 | $0.4(0.6236) + 0.45(0.7409) = 0.2494 + 0.3334$ | $0.5829$ |
| 5 | $0.4(0.5829) + 0.45(0.6236) = 0.2332 + 0.2806$ | $0.5138$ |

(c) $\phi = (1.2, -0.85)$:

| $k$ | calculation | $\rho_k$ |
|---|---|---|
| 1 | $1.2/1.85$ | $0.6486$ |
| 2 | $1.2(0.6486) + (-0.85)(1) = 0.7784 - 0.85$ | $-0.0716$ |
| 3 | $1.2(-0.0716) + (-0.85)(0.6486) = -0.0859 - 0.5514$ | $-0.6373$ |
| 4 | $1.2(-0.6373) + (-0.85)(-0.0716) = -0.7648 + 0.0609$ | $-0.7039$ |
| 5 | $1.2(-0.7039) + (-0.85)(-0.6373) = -0.8447 + 0.5417$ | $-0.3030$ |

**Step 3. The variance** $\gamma_0 = \dfrac{1}{1 - \phi_1\rho_1 - \phi_2\rho_2}$ (with $\sigma^2 = 1$):

- (a) $1 - (-1.6)(-0.9756) - (-0.64)(0.9210) = 1 - 1.5610 + 0.5894 = 0.0284$, so $\gamma_0 = 1/0.02845 = 35.15$.
- (b) $1 - 0.4(0.7273) - 0.45(0.7409) = 1 - 0.2909 - 0.3334 = 0.3757$, so $\gamma_0 = 2.662$.
- (c) $1 - 1.2(0.6486) - (-0.85)(-0.0716) = 1 - 0.7784 - 0.0609 = 0.1607$, so $\gamma_0 = 6.221$.

**Step 4. Multiply:** $\gamma(h) = \rho_h \times \gamma_0$. For example (c) at $h = 3$: $-0.6373 \times 6.221 = -3.965$.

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

**Madras School of Economics 2026** gave $\hat\rho_1 = 0.6$, $\hat\rho_2 = 0.2$; take also $\hat\gamma_0 = 4$ (as in the mock paper). Written out, the two equations are

$$0.6 = \phi_1 + 0.6\,\phi_2 \quad (k = 1), \qquad 0.2 = 0.6\,\phi_1 + \phi_2 \quad (k = 2).$$

From the first, $\phi_1 = 0.6 - 0.6\phi_2$. Substitute into the second: $0.2 = 0.6(0.6 - 0.6\phi_2) + \phi_2 = 0.36 - 0.36\phi_2 + \phi_2 = 0.36 + 0.64\phi_2$. So $0.64\phi_2 = -0.16$ and $\hat\phi_2 = -0.25$. Back-substitute: $\hat\phi_1 = 0.6 - 0.6(-0.25) = 0.6 + 0.15 = 0.75$. (The general versions are $\hat\phi_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2}$ and $\hat\phi_1 = \frac{\rho_1(1 - \rho_2)}{1 - \rho_1^2}$.) The $k = 0$ equation gives the noise variance: $\hat\sigma^2 = \hat\gamma_0(1 - \hat\phi_1\hat\rho_1 - \hat\phi_2\hat\rho_2) = 4\big(1 - 0.75(0.6) - (-0.25)(0.2)\big) = 4(1 - 0.45 + 0.05) = 4(0.6) = 2.4$. This is Yule–Walker estimation, covered in [Estimation](/07_2_estimation).

Notice $\hat\phi_2$ is exactly the formula for the lag-2 PACF $\alpha_2$. That is no coincidence: for an AR(2), $\alpha_2 = \phi_2$ and $\alpha_k = 0$ beyond, which is why the [PACF](/05_2_pacf_identification) identifies the AR order.

:::try Sample $r_1 = 0.4$, $r_2 = 0.4$. Solve the Yule–Walker equations for $\hat\phi_1$, $\hat\phi_2$.
:::ans
**Step 1. Equations:** $\phi_1 + 0.4\phi_2 = 0.4$ and $0.4\phi_1 + \phi_2 = 0.4$.

**Step 2. Solve:** $\hat\phi_1 = \frac{0.4(1 - 0.4)}{1 - 0.16} = \frac{0.24}{0.84} = 0.286$ and $\hat\phi_2 = \frac{0.4 - 0.16}{0.84} = 0.286$.

**Step 3. Check:** $0.286 + 0.4(0.286) = 0.4$ ✓.
:::
:::

## The Move for Any AR or ARMA Model

Nothing above was special to two lags. For any stationary, mean-zero model

$$Y_t = \phi_1Y_{t-1} + \cdots + \phi_pY_{t-p} + e_t + \theta_1e_{t-1} + \cdots + \theta_qe_{t-q},$$

multiply by $Y_{t-h}$ and take expectations term by term:

$$\gamma_h = \phi_1\gamma_{h-1} + \cdots + \phi_p\gamma_{h-p} + E(e_tY_{t-h}) + \theta_1E(e_{t-1}Y_{t-h}) + \cdots + \theta_qE(e_{t-q}Y_{t-h}).$$

**Which shock terms survive?** $E(e_{t-j}Y_{t-h})$ is zero whenever the shock $e_{t-j}$ arrives *after* time $t - h$, that is, whenever $j < h$ (the future-news rule). So:

- **For $h > q$:** every shock term is future news for $Y_{t-h}$ and drops. What is left is the pure AR recursion $\gamma_h = \phi_1\gamma_{h-1} + \cdots + \phi_p\gamma_{h-p}$.
- **For $h \le q$:** some shock terms stay. Each one is $\sigma^2$ times that shock's weight in $Y_{t-h}$ (Rule 2 of [the future-news rule](/03_4_future_news)).

**Preview: ARMA(1,1).** For $Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$ ($q = 1$):

- $h \ge 2$: both shocks are future news for $Y_{t-h}$, so $\gamma_h = \phi\gamma_{h-1}$. Pure AR(1) behaviour.
- $h = 1$: $E(e_tY_{t-1}) = 0$, but $E(e_{t-1}Y_{t-1}) = \sigma^2$ (today's value contains today's shock with weight 1), so $\gamma_1 = \phi\gamma_0 + \theta\sigma^2$.

**The MA part changes only the first $q$ lags; after that the AR recursion takes over.** [Lesson 4.3](/04_3_arma_weights) finishes this calculation (the $h = 0$ equation, $\gamma_0$ and $\rho_1$).

:::warn
The move needs a **mean-zero** series. If the model has a constant $c$, first find $\mu$ (section 4 above) and work with $Y_t - \mu$; the constant does not change any $\gamma_h$.
:::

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
- Applying the move to a model with a constant without first subtracting the mean.
:::

:::exam
- "Derive the Yule–Walker equations for an AR(2) and hence find $\rho_1$, $\rho_2$ and $\gamma_0$" (classic 8 to 10 marks).
- "Plot $\gamma(h)$ for $h \le 5$" for given AR(2)'s (Problem Sheet Q10), with a comment on the shape.
- "Find the period of the pseudo-cycle of $Y_t = 1.2Y_{t-1} - 0.7Y_{t-2} + e_t$" (slides: $P = 8.15$).
- Estimation direction: "$\hat\rho_1 = 0.6$, $\hat\rho_2 = 0.2$: write Yule–Walker in matrix form and solve" (Madras School of Economics 2026).
- "Show that $\gamma(1) = 0$ for $X_t = \alpha X_{t-2} + Z_t - \beta Z_{t-2}$" (midsem Problem Sheet Q9, Quick Check Q4 below): the same move on a model that jumps two steps at a time.
:::

:::def
For a stationary AR(2) $Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$, the **Yule–Walker equations** are $\rho_k = \phi_1\rho_{k-1} + \phi_2\rho_{k-2}$ for $k \ge 1$, obtained by multiplying by $Y_{t-k}$ and taking expectations (using $E(e_tY_{t-k}) = 0$). They give $\rho_1 = \frac{\phi_1}{1-\phi_2}$, $\rho_2 = \phi_1\rho_1 + \phi_2$, and, from the $k = 0$ equation, $\gamma_0 = \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2}$.
:::

:::def
**Multiply and take expectations**: for a stationary zero-mean process $Y_t = \sum_{i=1}^p\phi_iY_{t-i} + e_t + \sum_{j=1}^q\theta_je_{t-j}$, multiplying by $Y_{t-h}$ and taking expectations gives $\gamma_h = \sum_{i=1}^p\phi_i\gamma_{h-i} + \sum_{j=0}^{q}\theta_jE(e_{t-j}Y_{t-h})$ (with $\theta_0 = 1$). Since $E(e_{t-j}Y_{t-h}) = 0$ whenever $j < h$, for $h > q$ this reduces to $\gamma_h = \sum_i\phi_i\gamma_{h-i}$, the Yule–Walker recursion.
:::

## Quick Check

:::q Q1 · AR(2) with $\phi = (0.6, 0.2)$. Find $\rho_1, \rho_2, \rho_3$ and $\gamma_0$ for $\sigma^2 = 1$.
:::ans
**Step 0. Stationary?** $0.6 + 0.2 = 0.8 < 1$, $0.2 - 0.6 = -0.4 < 1$, $|0.2| < 1$: yes.

**Step 1. $\rho_1$** (the $k = 1$ equation, using $\rho_{-1} = \rho_1$):
$$\rho_1 = 0.6 + 0.2\rho_1 \;\Rightarrow\; 0.8\rho_1 = 0.6 \;\Rightarrow\; \rho_1 = 0.75.$$

**Step 2. $\rho_2$:** $\rho_2 = 0.6\rho_1 + 0.2\rho_0 = 0.6(0.75) + 0.2(1) = 0.45 + 0.2 = 0.65$.

**Step 3. $\rho_3$:** $\rho_3 = 0.6\rho_2 + 0.2\rho_1 = 0.6(0.65) + 0.2(0.75) = 0.39 + 0.15 = 0.54$.

**Step 4. $\gamma_0$** (the $k = 0$ equation, where $E(e_tY_t) = \sigma^2 = 1$):
$$\gamma_0 = \frac{1}{1 - 0.6(0.75) - 0.2(0.65)} = \frac{1}{1 - 0.45 - 0.13} = \frac{1}{0.42} = 2.381.$$

**Answer:** $\boxed{\rho_1 = 0.75,\; \rho_2 = 0.65,\; \rho_3 = 0.54,\; \gamma_0 = 2.381}$.
:::
:::

:::q Q2 · Without computing the ACF, describe its shape for $Y_t = 1.2Y_{t-1} - 0.7Y_{t-2} + e_t$.
:::ans
**Step 1. Real or complex roots?** $\phi_1^2 + 4\phi_2 = 1.44 + 4(-0.7) = 1.44 - 2.8 = -1.36 < 0$: complex. So the ACF is a **damped wave**.

**Step 2. Damping per step:** $r = \sqrt{-\phi_2} = \sqrt{0.7} = 0.837$.

**Step 3. Frequency:** $\cos\omega = \dfrac{\phi_1}{2\sqrt{-\phi_2}} = \dfrac{1.2}{2(0.837)} = \dfrac{1.2}{1.673} = 0.717$, so $\omega = \cos^{-1}(0.717) = 0.771$ radians.

**Step 4. Period:** $P = \dfrac{2\pi}{\omega} = \dfrac{6.283}{0.771} = 8.15$ steps.

**Answer:** a damped wave, shrinking by a factor 0.837 per lag, with a pseudo-period of about **8.15** steps. (Check: the actual values are $0.706, 0.147, -0.318, -0.484, \dots$, negative from lag 3.)
:::
:::

:::q Q3 · Why does the $k = 1$ equation give $\rho_1$ on both sides, but the $k = 3$ equation does not?
:::ans
**Step 1. Write the $k = 1$ equation:** $\rho_1 = \phi_1\rho_0 + \phi_2\rho_{-1}$.

**Step 2. Symmetry.** $\rho_{-1}$ is the correlation between values one step apart, the same as $\rho_1$. So $\rho_1 = \phi_1 + \phi_2\rho_1$: the unknown is on both sides, and you solve for it.

**Step 3. Write the $k = 3$ equation:** $\rho_3 = \phi_1\rho_2 + \phi_2\rho_1$. Both $\rho_2$ and $\rho_1$ are already known from earlier steps.

**Answer:** only at $k = 1$ does the recursion reach back to a negative lag, which folds back onto $\rho_1$ itself. From $k = 2$ on, it is straight substitution.
:::
:::

:::q Q4 · Problem Sheet Q9. For $X_t = \alpha X_{t-2} + Z_t - \beta Z_{t-2}$, show that $\gamma(1) = 0$.
:::ans
**Step 1. Multiply by $X_{t-1}$ and take expectations:**
$$E(X_tX_{t-1}) = \alpha E(X_{t-2}X_{t-1}) + E(Z_tX_{t-1}) - \beta E(Z_{t-2}X_{t-1}).$$

**Step 2. Name each term.** $E(X_tX_{t-1}) = \gamma(1)$ and $E(X_{t-2}X_{t-1}) = \gamma(-1) = \gamma(1)$ (gap 1, symmetry).

**Step 3. $E(Z_tX_{t-1}) = 0$:** $Z_t$ is future news for $X_{t-1}$.

**Step 4. $E(Z_{t-2}X_{t-1}) = 0$:** apply the model at $t - 1$:
$$X_{t-1} = \alpha X_{t-3} + Z_{t-1} - \beta Z_{t-3}, \quad X_{t-3} = \alpha X_{t-5} + Z_{t-3} - \beta Z_{t-5}, \dots$$
Every step jumps by 2, so $X_{t-1}$ is built only from $Z_{t-1}, Z_{t-3}, Z_{t-5}, \dots$ (odd distances). It never contains $Z_{t-2}$, so $Z_{t-2}$ has weight 0 in it.

**Step 5. Substitute:**
$$\gamma(1) = \alpha\gamma(1) + 0 - 0 \;\Rightarrow\; \gamma(1)(1 - \alpha) = 0.$$

**Step 6.** Stationarity needs $|\alpha| < 1$, so $1 - \alpha \ne 0$ and $\gamma(1) = 0$.

**Answer:** $\boxed{\gamma(1) = 0}$. Everything moves in steps of 2, so odd lags never meet. (The same argument gives $\gamma(3) = \gamma(5) = \cdots = 0$.)
:::
:::
