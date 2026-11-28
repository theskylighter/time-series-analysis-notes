**For anything with an AR part, multiply the model equation by a past value $Y_{t-h}$ and take expectations: the shock terms drop out by the future-news rule, and you are left with an equation linking the covariances.** That one move gives the AR(1) ACF, the Yule–Walker equations for AR(2), the variance (from $h = 0$), and the ARMA(1,1) ACF.

*You need:* [0.3 Covariance](/00_3_covariance) and [2.1 The Future-News Rule](/02_1_white_noise): $E(e_tY_{t-h}) = 0$ for $h \ge 1$, $E(e_tY_t) = \sigma^2$.

## The Problem: Infinitely Many Shocks

[Shock bookkeeping](/02_2_shock_bookkeeping) is perfect for MA models: list the shocks, slide, multiply. But an AR model like

$$Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$$

contains **every** past shock, with weights that follow a complicated pattern. Listing them all is slow and error-prone. What's wrong with trying anyway?

- You would first need the infinite list of weights, then an infinite sum of products.
- For AR(2) the weights themselves need a recursion, so you'd be solving one recursion to feed another.
- It hides the simple fact that the ACF of an AR model obeys **the same recursion as the model itself**.

## The Idea: Ask How Today Relates to h Steps Back

The model says "today = a mix of recent values + fresh news". You want to know how today co-moves with the value $h$ steps back. So multiply both sides by $Y_{t-h}$ and average. Each $E(Y_{t-i}Y_{t-h})$ is a covariance $\gamma_{h-i}$, and the news term $E(e_tY_{t-h})$ is zero for $h \ge 1$, because $Y_{t-h}$ was settled before $e_t$ arrived ([the future-news rule](/02_1_white_noise)). What remains is a recursion between covariances.

:::analogy
A rumour passed down a line of people, each repeating 60% of what they heard plus some noise of their own. How strongly does person 5's version match person 1's? Each hand-off keeps 60% of the link, so after four hand-offs the link is $0.6^4$ of the original. Multiplying by a past value and averaging is how you measure "how much of the link survives each hand-off".
:::

## Discover It with Small Numbers

Take the AR(1) $Y_t = 0.6Y_{t-1} + e_t$, mean 0, stationary.

**Why $E(Y_tY_{t-h})$ is a covariance.** The mean is 0, so $\text{Cov}(Y_t, Y_{t-h}) = E(Y_tY_{t-h}) - 0 \cdot 0 = E(Y_tY_{t-h})$ (shortcut from lesson 0.3). Stationarity means this depends only on the gap $h$; call it $\gamma_h$. In particular $E(Y_{t-1}Y_{t-1}) = \gamma_0$ and $E(Y_{t-1}Y_{t-2}) = \gamma_1$: what matters is the gap, not the date.

**Lag 1.**

$$\begin{aligned} Y_tY_{t-1} &= (0.6Y_{t-1} + e_t)\,Y_{t-1} = 0.6\,Y_{t-1}Y_{t-1} + e_tY_{t-1} && \text{multiply both sides by } Y_{t-1} \\ E(Y_tY_{t-1}) &= 0.6\,E(Y_{t-1}Y_{t-1}) + E(e_tY_{t-1}) && \text{take } E \text{ of each term} \\ \gamma_1 &= 0.6\,\gamma_0 + 0 && \text{gap 1, gap 0; future-news rule} \end{aligned}$$

Divide both sides by $\gamma_0$: $\rho_1 = \gamma_1/\gamma_0 = 0.6$.

**Lag 2.** Multiply by $Y_{t-2}$ instead:

$$\begin{aligned} E(Y_tY_{t-2}) &= 0.6\,E(Y_{t-1}Y_{t-2}) + E(e_tY_{t-2}) \\ \gamma_2 &= 0.6\,\gamma_1 + 0 && Y_{t-1}, Y_{t-2} \text{ are 1 apart; } e_t \text{ is future news for } Y_{t-2} \end{aligned}$$

Divide by $\gamma_0$: $\rho_2 = 0.6\,\rho_1 = 0.6 \times 0.6 = 0.36$.

**Keep going:** each extra lag multiplies by 0.6 again.

| $h$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $\rho_h = 0.6^h$ | 0.6 | 0.36 | 0.216 | 0.1296 |

The ACF obeys the model's own recursion, $\rho_h = 0.6\,\rho_{h-1}$, and never cuts off. You did not have to list a single shock.

## The Move in Symbols: AR(2) and Yule–Walker

$Y_t = \phi_1Y_{t-1} + \phi_2Y_{t-2} + e_t$. Multiply by $Y_{t-h}$ with $h \ge 1$ and take $E$:

$$\begin{aligned} E(Y_tY_{t-h}) &= \phi_1E(Y_{t-1}Y_{t-h}) + \phi_2E(Y_{t-2}Y_{t-h}) + E(e_tY_{t-h}) \\ \gamma_h &= \phi_1\gamma_{h-1} + \phi_2\gamma_{h-2} + E(e_tY_{t-h}) && \text{gaps } h-1 \text{ and } h-2 \end{aligned}$$

The last term is 0 for $h \ge 1$ (future-news rule). Divide by $\gamma_0$:

$$\rho_h = \phi_1\rho_{h-1} + \phi_2\rho_{h-2}, \qquad h \ge 1.$$

Now use $\rho_0 = 1$ and the symmetry $\rho_{-1} = \rho_1$:

- $h = 1$: $\rho_1 = \phi_1\rho_0 + \phi_2\rho_{-1} = \phi_1 + \phi_2\rho_1$. Collect the $\rho_1$ terms: $\rho_1 - \phi_2\rho_1 = \phi_1$, so $\rho_1(1 - \phi_2) = \phi_1$ and $\rho_1 = \dfrac{\phi_1}{1 - \phi_2}$.
- $h = 2$: $\rho_2 = \phi_1\rho_1 + \phi_2\rho_0 = \phi_1\rho_1 + \phi_2$.
- $h \ge 3$: run the recursion forward.

These lines **are** the Yule–Walker equations. Nothing more is hidden in the name.

Here are both models side by side: a simulated path, and the ACF the recursion produces.

<<SVG:ar_paths_acf>>

Slide example, $\phi_1 = 1.2$, $\phi_2 = -0.5$:

| $h$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $\rho_h$ | 0.8 | 0.46 | 0.152 | $-0.048$ | $-0.133$ | $-0.136$ |

$\rho_1 = 1.2/1.5 = 0.8$, $\rho_2 = 1.2(0.8) - 0.5 = 0.46$, then $\rho_3 = 1.2(0.46) - 0.5(0.8) = 0.152$, and so on. The ACF swings negative at lag 4: a damped wave, because this AR(2) has complex roots (see [AR(2) and Yule–Walker](/04_4_ar2_yule_walker)).

## h = 0 Gives the Variance

Multiply by $Y_t$ itself. Now the shock term does **not** vanish, because $Y_t$ contains $e_t$ with coefficient 1, so $E(e_tY_t) = \sigma^2$:

$$\gamma_0 = \phi_1\gamma_1 + \phi_2\gamma_2 + \sigma^2.$$

Replace $\gamma_1 = \rho_1\gamma_0$ and $\gamma_2 = \rho_2\gamma_0$, then solve for $\gamma_0$:

$$\begin{aligned} \gamma_0 &= \phi_1\rho_1\gamma_0 + \phi_2\rho_2\gamma_0 + \sigma^2 \\ \gamma_0 - \phi_1\rho_1\gamma_0 - \phi_2\rho_2\gamma_0 &= \sigma^2 && \text{move the } \gamma_0 \text{ terms left} \\ \gamma_0(1 - \phi_1\rho_1 - \phi_2\rho_2) &= \sigma^2 && \text{factor out } \gamma_0 \\ \gamma_0 &= \frac{\sigma^2}{1 - \phi_1\rho_1 - \phi_2\rho_2} \end{aligned}$$

For the slide example with $\sigma^2 = 1$:

$$\gamma_0 = \frac{1}{1 - (1.2)(0.8) - (-0.5)(0.46)} = \frac{1}{1 - 0.96 + 0.23} = \frac{1}{0.27} = 3.704.$$

For AR(1) the same step gives $\gamma_0 = \phi\gamma_1 + \sigma^2$. Substitute $\gamma_1 = \phi\gamma_0$: $\gamma_0 = \phi^2\gamma_0 + \sigma^2$, so $\gamma_0(1 - \phi^2) = \sigma^2$ and $\gamma_0 = \sigma^2/(1 - \phi^2)$.

:::warn
This is where students lose marks. $E(e_tY_{t-h}) = 0$ for $h \ge 1$, but $E(e_tY_t) = \sigma^2$. Write *why* each time.
:::

## ARMA(1,1): Where the MA Term Bites

$Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$. Multiplying by $Y_{t-h}$ now leaves two shock terms:

$$\gamma_h = \phi\gamma_{h-1} + E(e_tY_{t-h}) + \theta\,E(e_{t-1}Y_{t-h}).$$

**For $h \ge 2$:** both $e_t$ and $e_{t-1}$ are future news relative to $Y_{t-h}$, so both terms vanish and $\gamma_h = \phi\gamma_{h-1}$. Pure AR behaviour.

**For $h = 1$:** $E(e_tY_{t-1}) = 0$, but $E(e_{t-1}Y_{t-1}) = \sigma^2$ (today's value contains today's news). So

$$\gamma_1 = \phi\gamma_0 + \theta\sigma^2.$$

**For $h = 0$:** you need $E(e_tY_t) = \sigma^2$ and the helper $E(e_{t-1}Y_t) = (\phi + \theta)\sigma^2$ (derived in [White Noise](/02_1_white_noise)):

$$\gamma_0 = \phi\gamma_1 + \sigma^2 + \theta(\phi + \theta)\sigma^2.$$

Now solve the two equations together. Put the $h = 1$ result into the $h = 0$ equation:

$$\begin{aligned} \gamma_0 &= \phi(\phi\gamma_0 + \theta\sigma^2) + \sigma^2 + \theta\phi\sigma^2 + \theta^2\sigma^2 && \text{replace } \gamma_1 \\ &= \phi^2\gamma_0 + \phi\theta\sigma^2 + \sigma^2 + \phi\theta\sigma^2 + \theta^2\sigma^2 && \text{multiply out} \\ \gamma_0 - \phi^2\gamma_0 &= \sigma^2(1 + 2\phi\theta + \theta^2) && \text{collect: } \phi\theta \text{ appears twice} \\ \gamma_0 &= \sigma^2\,\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2} \end{aligned}$$

For $\rho_1$, divide the $h = 1$ equation by $\gamma_0$ and substitute $\gamma_0$:

$$\begin{aligned} \rho_1 = \frac{\gamma_1}{\gamma_0} &= \phi + \frac{\theta\sigma^2}{\gamma_0} = \phi + \frac{\theta(1 - \phi^2)}{1 + 2\phi\theta + \theta^2} \\ &= \frac{\phi(1 + 2\phi\theta + \theta^2) + \theta - \theta\phi^2}{1 + 2\phi\theta + \theta^2} && \text{common denominator} \\ &= \frac{\phi + \theta + \phi^2\theta + \phi\theta^2}{1 + 2\phi\theta + \theta^2} && 2\phi^2\theta - \phi^2\theta = \phi^2\theta \\ &= \frac{(\phi + \theta)(1 + \phi\theta)}{1 + 2\phi\theta + \theta^2} && \text{factor: } (\phi+\theta)(1+\phi\theta) = \phi + \phi^2\theta + \theta + \phi\theta^2 \end{aligned}$$

$$\rho_h = \phi\,\rho_{h-1}\quad (h \ge 2)$$

Slide example, $\phi = 0.7$, $\theta = 0.5$, $\sigma^2 = 1$:

- $1 + 2\phi\theta + \theta^2 = 1 + 2(0.7)(0.5) + 0.25 = 1 + 0.7 + 0.25 = 1.95$ and $1 - \phi^2 = 1 - 0.49 = 0.51$, so $\gamma_0 = 1.95/0.51 = 3.82$.
- $(\phi + \theta)(1 + \phi\theta) = (1.2)(1.35) = 1.62$, so $\rho_1 = 1.62/1.95 = 0.831$.
- Then $\rho_2 = 0.582$, $\rho_3 = 0.407$, $\rho_4 = 0.285$. With $\theta = 0$ you would have had $\rho_1 = 0.7$: **the MA part changes only the first $q$ lags; after that the AR recursion takes over.** That is why an ARMA ACF "decays from lag $q$".

## The Proof Is What You Just Did

To answer "show that $\rho_h = \dots$" for any AR or ARMA:

1. **State** the model, $e_t \sim WN(0, \sigma^2)$, mean 0 (subtract $\mu$ first if there is a constant) and stationarity, so $E(Y_tY_{t-h}) = \gamma_h$ for every $t$.
2. **Multiply** both sides by $Y_{t-h}$ and take expectations term by term.
3. **Kill** each shock term with a reason: "$Y_{t-h}$ depends only on $e_{t-h}, e_{t-h-1}, \dots$, uncorrelated with $e_t$." Keep the ones whose shock is inside $Y_{t-h}$, with value $\psi_j\sigma^2$.
4. **Divide** by $\gamma_0$, use $\rho_0 = 1$ and $\rho_{-h} = \rho_h$, solve.
5. **Box** the result and add one sentence of meaning ("geometric decay, no cut-off").

:::key
- Multiply by $Y_{t-h}$, take $E$: AR coefficients carry over to the covariances.
- For $h$ beyond the MA order, every shock term is future news and vanishes.
- AR(1): $\rho_h = \phi^h$. AR(2): $\rho_h = \phi_1\rho_{h-1} + \phi_2\rho_{h-2}$, $\rho_1 = \frac{\phi_1}{1-\phi_2}$.
- $h = 0$ keeps $E(e_tY_t) = \sigma^2$ and gives the variance.
- ARMA(1,1): $\gamma_1 = \phi\gamma_0 + \theta\sigma^2$; for $h \ge 2$, $\rho_h = \phi\rho_{h-1}$.
:::

:::mistakes
- Setting $E(e_tY_t) = 0$ in the $h = 0$ equation. It is $\sigma^2$.
- Forgetting $\rho_{-1} = \rho_1$ in the AR(2) lag-1 equation, then getting $\rho_1 = \phi_1$.
- In ARMA(1,1), using $E(e_{t-1}Y_t) = \sigma^2$ instead of $(\phi + \theta)\sigma^2$. The old practice set's $\gamma_0 = \phi\gamma_1 + \sigma^2(1 + \theta)$ is wrong for this reason.
- Applying the move to a model with a constant without first subtracting the mean. Work with $Y_t - \mu$.
:::

:::exam
- "Derive the ACF of an AR(1)/AR(2)" and "write down the Yule–Walker equations".
- "Find $\gamma_0$ for the AR(2) $\dots$" (the $h = 0$ equation).
- "For ARMA(1,1) show that $\rho_h = \phi\rho_{h-1}$ for $h \ge 2$ but not for $h = 1$. Why?"
- Midsem Problem Sheet Q9 and Q10 are this move.
:::

:::def
**Multiply and take expectations**: for a stationary zero-mean process satisfying $Y_t = \sum_{i=1}^p\phi_iY_{t-i} + e_t + \sum_{j=1}^q\theta_je_{t-j}$, multiplying by $Y_{t-h}$ and taking expectations gives $\gamma_h = \sum_{i=1}^p\phi_i\gamma_{h-i} + \sum_{j}\theta_jE(e_{t-j}Y_{t-h})$. Since $E(e_{t-j}Y_{t-h}) = 0$ whenever $j < h$, for $h > q$ this reduces to $\gamma_h = \sum_i\phi_i\gamma_{h-i}$, the Yule–Walker recursion.
:::

## Quick Check

:::q Q1 · Midsem Q10(b). For $X_t = 0.4X_{t-1} + 0.45X_{t-2} + Z_t$ with $\sigma^2 = 1$, find $\rho_1$, $\rho_2$ and $\gamma_0$.
:::ans
**Given:** AR(2), $\phi_1 = 0.4$, $\phi_2 = 0.45$, $\sigma^2 = 1$, mean 0.

**Step 1. Lag 1.** Multiply by $X_{t-1}$, take $E$, divide by $\gamma_0$, using $\rho_{-1} = \rho_1$:
$$\rho_1 = 0.4 + 0.45\rho_1 \;\Rightarrow\; 0.55\rho_1 = 0.4 \;\Rightarrow\; \rho_1 = \frac{0.4}{0.55} = 0.727.$$

**Step 2. Lag 2.** Multiply by $X_{t-2}$:
$$\rho_2 = 0.4\rho_1 + 0.45\rho_0 = 0.4(0.727) + 0.45 = 0.291 + 0.45 = 0.741.$$

**Step 3. Lag 0.** Multiply by $X_t$; now $E(Z_tX_t) = \sigma^2 = 1$ because $X_t$ contains $Z_t$ with weight 1:
$$\gamma_0 = 0.4\gamma_1 + 0.45\gamma_2 + 1 = \gamma_0(0.4\rho_1 + 0.45\rho_2) + 1.$$

**Step 4. Solve:**
$$\gamma_0 = \frac{1}{1 - 0.4(0.727) - 0.45(0.741)} = \frac{1}{1 - 0.291 - 0.333} = \frac{1}{0.376} = 2.662.$$

**Step 5.** $\gamma_1 = \rho_1\gamma_0 = 0.727 \times 2.662 = 1.936$; $\gamma_2 = 0.741 \times 2.662 = 1.972$.

**Answer:** $\boxed{\rho_1 = 0.727,\; \rho_2 = 0.741,\; \gamma_0 = 2.662}$. Positive and slowly decaying (one AR root, 1.11, is close to 1).
:::
:::

:::q Q2 · Midsem Q9. For $X_t = \alpha X_{t-2} + Z_t - \beta Z_{t-2}$, show that $\gamma(1) = 0$.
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

:::q Q3 · ARMA(1,1) with $\phi = 0.5$, $\theta = 0.3$, $\sigma^2 = 1$. Find $\gamma_0$, $\gamma_1$, $\rho_1$, $\rho_2$.
:::ans
**Step 1. $\gamma_0$** from the formula derived above:
$$\gamma_0 = \sigma^2\,\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2} = \frac{1 + 2(0.5)(0.3) + 0.09}{1 - 0.25} = \frac{1 + 0.3 + 0.09}{0.75} = \frac{1.39}{0.75} = 1.853.$$

**Step 2. $\gamma_1$** from the $h = 1$ equation:
$$\gamma_1 = \phi\gamma_0 + \theta\sigma^2 = 0.5(1.853) + 0.3(1) = 0.927 + 0.3 = 1.227.$$

**Step 3. $\rho_1$:** $1.227/1.853 = 0.662$. Check with the closed form: $\dfrac{(0.8)(1.15)}{1.39} = \dfrac{0.92}{1.39} = 0.662$. ✓

**Step 4. $\rho_2$:** for $h \ge 2$ both shocks are future news for $Y_{t-2}$, so $\rho_2 = \phi\rho_1 = 0.5 \times 0.662 = 0.331$.

**Answer:** $\boxed{\gamma_0 = 1.853,\; \gamma_1 = 1.227,\; \rho_1 = 0.662,\; \rho_2 = 0.331}$.
:::
:::
