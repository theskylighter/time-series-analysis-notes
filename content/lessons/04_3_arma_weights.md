**An ARMA(1,1) has both memory (an AR term) and an echo (an MA term). Its variance and ACF come from multiplying by past values, exactly as for an AR, except that one extra covariance, $E(e_{t-1}Y_t) = (\phi + \theta)\sigma^2$, must be worked out first. Any ARMA can also be rewritten as an MA($\infty$) (ψ-weights) or an AR($\infty$) (π-weights), and you find those weights by multiplying out polynomials in $B$ and matching powers.** The problem sheet's hardest question (Q7) is exactly this, done correctly here.

*You need:* [3.4 The Future-News Rule](/03_4_future_news) (especially pattern 3), [4.2 Multiply and Take Expectations](/04_2_ar2_yule_walker) and [4.1 The Backshift Operator](/04_1_backshift_roots).

## The Problem: The Proof Everyone Gets Wrong

$$Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$$

Find $\gamma_0$, $\gamma_1$ and $\rho_k$. The natural move is to multiply by $Y_t$ and take expectations:

$$\gamma_0 = \phi\gamma_1 + E(e_tY_t) + \theta E(e_{t-1}Y_t).$$

Then many students (and the older course notes) write $E(e_{t-1}Y_t) = \sigma^2$, giving $\gamma_0 = \phi\gamma_1 + \sigma^2(1 + \theta)$. **That is wrong**, and every number that follows is wrong. What's the problem?

- $Y_t$ does contain $e_{t-1}$, but not only through the "$\theta e_{t-1}$" term. It also contains it **inside $\phi Y_{t-1}$**, because $Y_{t-1}$ contains $e_{t-1}$ with coefficient 1.
- So the coefficient of $e_{t-1}$ in $Y_t$ is $\phi + \theta$, not $\theta$ and not 1.

The same mistake breaks the ψ-weights, the forecast variance and Problem Sheet Q9. This lesson fixes it at the root.

## The Idea: How Much of Each Old Shock Is Still Inside Today?

Every stationary ARMA can be written as a list of shocks, $Y_t = \psi_0e_t + \psi_1e_{t-1} + \psi_2e_{t-2} + \cdots$, with $\psi_0 = 1$. The number $\psi_j$ is "how much of the shock from $j$ steps ago is still inside today's value". By [shock bookkeeping](/03_1_shock_bookkeeping):

$$E(e_{t-j}Y_t) = \psi_j\sigma^2.$$

That one line tells you every helper covariance you need. For ARMA(1,1):

- $E(e_tY_t) = \sigma^2$, because today's shock enters with coefficient $\psi_0 = 1$.
- $E(e_{t-1}Y_t)$: substitute the model, $E(e_{t-1}Y_t) = \phi E(e_{t-1}Y_{t-1}) + E(e_{t-1}e_t) + \theta E(e_{t-1}^2) = \phi\sigma^2 + 0 + \theta\sigma^2$. So $\psi_1 = \phi + \theta$.

:::analogy
A rumour (the shock) reaches you two ways. Your friend repeats it to you directly the next day (the MA echo, weight $\theta$). And yesterday's general mood, which already included the rumour, carries a fraction $\phi$ of it into today (the AR memory). Total exposure today: $\phi + \theta$. Counting only the direct route is the classic error.
:::

## How It Works: Variance and ACF of ARMA(1,1)

Mean zero, stationary ($|\phi| < 1$), $e_t \sim WN(0, \sigma^2)$.

### Step 1. Multiply by Y(t) (lag 0)

$$\gamma_0 = \phi\gamma_1 + E(e_tY_t) + \theta E(e_{t-1}Y_t) = \phi\gamma_1 + \sigma^2 + \theta(\phi + \theta)\sigma^2.$$

### Step 2. Multiply by Y(t−1) (lag 1)

$$\gamma_1 = \phi\gamma_0 + E(e_tY_{t-1}) + \theta E(e_{t-1}Y_{t-1}) = \phi\gamma_0 + 0 + \theta\sigma^2.$$

$E(e_tY_{t-1}) = 0$ because $e_t$ is future news for $Y_{t-1}$; $E(e_{t-1}Y_{t-1}) = \sigma^2$ because that is "today's shock" one step back.

### Step 3. Solve the two equations

Substitute step 2 into step 1:

$$\begin{aligned} \gamma_0 &= \phi(\phi\gamma_0 + \theta\sigma^2) + \sigma^2 + \theta(\phi + \theta)\sigma^2 && \text{replace } \gamma_1 \\ &= \phi^2\gamma_0 + \phi\theta\sigma^2 + \sigma^2 + \phi\theta\sigma^2 + \theta^2\sigma^2 && \text{multiply out} \\ \gamma_0 - \phi^2\gamma_0 &= \sigma^2(1 + 2\phi\theta + \theta^2) && \text{collect; } \phi\theta \text{ appears twice} \\ \gamma_0(1 - \phi^2) &= \sigma^2(1 + 2\phi\theta + \theta^2) \end{aligned}$$

:::formula arma11-var | Variance of ARMA(1,1)
$$\gamma_0 = \sigma^2\,\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2}.$$

*Derive it:* multiply by $Y_t$ and by $Y_{t-1}$, take $E$ (using $\psi_1 = \phi + \theta$), and solve the two equations.
:::

Put this back into step 2. Use the common denominator $1 - \phi^2$:

$$\begin{aligned} \gamma_1 = \phi\gamma_0 + \theta\sigma^2 &= \sigma^2\,\frac{\phi(1 + 2\phi\theta + \theta^2) + \theta(1 - \phi^2)}{1 - \phi^2} \\ &= \sigma^2\,\frac{\phi + 2\phi^2\theta + \phi\theta^2 + \theta - \phi^2\theta}{1 - \phi^2} = \sigma^2\,\frac{\phi + \theta + \phi^2\theta + \phi\theta^2}{1 - \phi^2} \\ &= \sigma^2\,\frac{(\phi + \theta)(1 + \phi\theta)}{1 - \phi^2} && \text{check: } (\phi+\theta)(1+\phi\theta) = \phi + \phi^2\theta + \theta + \phi\theta^2 \end{aligned}$$

Dividing $\gamma_1$ by $\gamma_0$, the $\sigma^2$ and the $1 - \phi^2$ cancel:

:::formula arma11-acf | Lag-1 autocovariance and ACF of ARMA(1,1)
$$\gamma_1 = \sigma^2\,\frac{(\phi + \theta)(1 + \phi\theta)}{1 - \phi^2}, \qquad \rho_1 = \frac{(\phi + \theta)(1 + \phi\theta)}{1 + 2\phi\theta + \theta^2}.$$

*Derive it:* put $\gamma_0$ back into $\gamma_1 = \phi\gamma_0 + \theta\sigma^2$.
:::

:::try ARMA(1,1) with $\phi = 0.5$, $\theta = 0.4$, $\sigma^2 = 1$. Find $\gamma_0$.
:::ans
**Step 1. Numerator:** $1 + 2(0.5)(0.4) + 0.16 = 1 + 0.4 + 0.16 = 1.56$.

**Step 2. Denominator:** $1 - 0.25 = 0.75$.

**Step 3.** $\gamma_0 = \frac{1.56}{0.75} = 2.08$. (An AR(1) with the same $\phi$ would give only $1.33$: the MA term adds variance.)
:::
:::

:::try Same model ($\phi = 0.5$, $\theta = 0.4$). Find $\gamma_1$ and $\rho_1$. Then find $\rho_1$ for $\phi = -0.5$, $\theta = 0.8$.
:::ans
**Step 1.** $\gamma_1 = \frac{(0.9)(1.2)}{0.75} = \frac{1.08}{0.75} = 1.44$.

**Step 2.** $\rho_1 = \frac{1.44}{2.08} = 0.692$, or directly $\frac{0.9 \times 1.2}{1.56} = 0.692$ ✓.

**Step 3.** $\phi = -0.5$, $\theta = 0.8$: $\rho_1 = \frac{(0.3)(0.6)}{1 - 0.8 + 0.64} = \frac{0.18}{0.84} = 0.214$.
:::
:::

### Step 4. Lags 2 and beyond

Multiply by $Y_{t-k}$ with $k \ge 2$. Now **both** $e_t$ and $e_{t-1}$ are future news relative to $Y_{t-k}$, so both noise terms vanish:

:::formula arma11-decay | ARMA(1,1) ACF beyond lag 1
$$\gamma_k = \phi\gamma_{k-1}, \qquad \rho_k = \phi\rho_{k-1} = \phi^{k-1}\rho_1 \quad (k \ge 2).$$

*Derive it:* from lag 2 on, both shocks in the model are in the future of $Y_{t-k}$, so only the AR part remains.
:::

So the MA part only affects the **first** lag; after that the AR recursion takes over. The ACF decays geometrically from lag 1 onwards, but starts from $\rho_1$ instead of $\phi$. No cut-off. Side by side with the AR(1) that has the same $\phi$:

<<SVG:arma11_paths_acf>>

:::try Continue $\phi = 0.5$, $\theta = 0.4$ with $\rho_1 = 0.692$: find $\rho_2$ and $\rho_3$.
:::ans
**Step 1.** $\rho_2 = \phi\rho_1 = 0.5 \times 0.692 = 0.346$.

**Step 2.** $\rho_3 = 0.5 \times 0.346 = 0.173$.

**Step 3.** From lag 1 on, each value halves. Only $\rho_1$ carries the MA's fingerprint.
:::
:::

### Numbers

| $(\phi, \theta)$, $\sigma^2 = 1$ | $\gamma_0$ | $\gamma_1$ | $\rho_1$ | $\rho_2, \rho_3, \rho_4$ |
|---|---|---|---|---|
| (0.5, 0.3) | $\frac{1 + 0.3 + 0.09}{0.75} = \frac{1.39}{0.75} = 1.853$ | $\frac{0.8 \times 1.15}{0.75} = 1.227$ | $\frac{0.92}{1.39} = 0.662$ | 0.331, 0.165, 0.083 |
| (0.7, 0.5), slides | $\frac{1 + 0.7 + 0.25}{0.51} = \frac{1.95}{0.51} = 3.824$ | $\frac{1.2 \times 1.35}{0.51} = 3.176$ | $\frac{1.62}{1.95} = 0.831$ | 0.582, 0.407, 0.285 |

**Independent check.** For $(0.5, 0.3)$ the ψ-weights (found below) are $1, 0.8, 0.4, 0.2, 0.1, \dots$. Shock bookkeeping gives $\gamma_0 = \sigma^2\sum\psi_j^2 = 1 + 0.64 + 0.16 + 0.04 + \dots = 1.853$ and $\gamma_1 = \sigma^2\sum\psi_j\psi_{j+1} = 1.227$. Same answers by a completely different route. With the wrong helper ($\sigma^2$ instead of $(\phi + \theta)\sigma^2$) you would get $\gamma_0 = 1.933$, which fails this check.

## Parameter Redundancy: Cancel Common Factors First

With $\phi = 0.5$ and $\theta = -0.5$ the model is $(1 - 0.5B)Y_t = (1 - 0.5B)e_t$. The factors cancel and $Y_t = e_t$: plain white noise. The formulas agree: $\gamma_0 = \frac{1 - 0.5 + 0.25}{0.75} = 1$ and $\phi + \theta = 0$, so $\rho_1 = 0$.

Whenever the AR and MA polynomials **share a root**, the model has more parameters than it needs (it is *over-parameterised*). The two versions produce exactly the same series, the same ψ-weights and the same ACF, so the data could never tell them apart. The method:

1. Write the model as $\phi(B)Y_t = \theta(B)e_t$.
2. Factor both polynomials ([lesson 4.1](/04_1_backshift_roots)): find the roots, or test a suspected factor by plugging in its root.
3. Cancel every common factor. What is left is the honest (parsimonious) model.
4. Only then classify it: unit roots, stationarity, invertibility.

**Worked (Midsem 2026 Q3).** $Y_t = 0.8Y_{t-1} - 0.15Y_{t-2} + e_t - 0.3e_{t-1}$, that is $(1 - 0.8B + 0.15B^2)Y_t = (1 - 0.3B)e_t$.

- AR roots: $z = \frac{0.8 \pm \sqrt{0.64 - 0.6}}{0.3} = \frac{0.8 \pm 0.2}{0.3}$, so $z = \frac{10}{3}$ or $2$, and $1 - 0.8B + 0.15B^2 = (1 - 0.3B)(1 - 0.5B)$.
- MA root: $1 - 0.3z = 0$ gives $z = \frac{10}{3}$, the same as an AR root.
- Cancel $(1 - 0.3B)$: $(1 - 0.5B)Y_t = e_t$, an **AR(1)** with $\phi = 0.5$.

By contrast, $(1 - B + 0.5B^2)Y_t = (1 - B)e_t$ is **not** redundant: plugging the MA root $z = 1$ into the AR side gives $1 - 1 + 0.5 = 0.5 \neq 0$, so $(1 - B)$ is not an AR factor. The full solution, with a second worked pair, is in [Midsem 2026 Q3, solved](/p6_predicted_endterm).

## ψ-Weights: Rewriting ARMA as MA(∞)

In operator form, $\phi(B)Y_t = \theta(B)e_t$, so formally $Y_t = \frac{\theta(B)}{\phi(B)}e_t = \psi(B)e_t$ with $\psi(B) = 1 + \psi_1B + \psi_2B^2 + \cdots$. Do not try to divide polynomials. Instead **multiply out** and match powers of $B$:

:::formula psi-identity | ψ-weights identity
$$\phi(B)\,\psi(B) = \theta(B).$$

*Derive it:* $Y_t = \psi(B)e_t$ and $\phi(B)Y_t = \theta(B)e_t$; match coefficients of each power of $B$.
:::

:::try Use $\phi(B)\psi(B) = \theta(B)$ to find $\psi_1, \psi_2, \psi_3$ for the AR(2) $Y_t = 0.5Y_{t-1} + 0.3Y_{t-2} + e_t$.
:::ans
**Step 1.** Here $\theta(B) = 1$. Match $B^1$: $\psi_1 - 0.5 = 0$, so $\psi_1 = 0.5$.

**Step 2.** $B^2$: $\psi_2 - 0.5\psi_1 - 0.3 = 0$, so $\psi_2 = 0.25 + 0.3 = 0.55$.

**Step 3.** $B^3$: $\psi_3 = 0.5\psi_2 + 0.3\psi_1 = 0.275 + 0.15 = 0.425$.
:::
:::

### ARMA(1,1)

$$(1 - \phi B)(1 + \psi_1B + \psi_2B^2 + \cdots) = 1 + \theta B.$$

Multiply out the left side, collecting each power of $B$:

$$\begin{aligned} &1 + \psi_1B + \psi_2B^2 + \psi_3B^3 + \cdots \\ - &\phi B - \phi\psi_1B^2 - \phi\psi_2B^3 - \cdots \\ = &1 + (\psi_1 - \phi)B + (\psi_2 - \phi\psi_1)B^2 + (\psi_3 - \phi\psi_2)B^3 + \cdots \end{aligned}$$

Now match each power with the right side $1 + \theta B$ (which has nothing from $B^2$ on):

| Power | Left side coefficient | Right side | So |
|---|---|---|---|
| $B^0$ | $1$ | $1$ | $\psi_0 = 1$ |
| $B^1$ | $\psi_1 - \phi$ | $\theta$ | $\psi_1 = \phi + \theta$ |
| $B^2$ | $\psi_2 - \phi\psi_1$ | $0$ | $\psi_2 = \phi(\phi + \theta)$ |
| $B^j$, $j \ge 2$ | $\psi_j - \phi\psi_{j-1}$ | $0$ | $\psi_j = \phi\psi_{j-1}$ |

:::formula arma11-psi | ψ-weights of ARMA(1,1)
$$\psi_j = \phi^{j-1}(\phi + \theta), \quad j \ge 1.$$

*Derive it:* multiply out $(1 - \phi B)(1 + \psi_1B + \cdots) = 1 + \theta B$ and match powers of $B$.
:::

For the slides' $(0.7, 0.5)$: $1, 1.2, 0.84, 0.588, 0.412, \dots$. The $\psi_1 = \phi + \theta$ here is exactly the helper covariance coefficient above; it is the same fact seen two ways.

Next to the AR(1) weights, you can see that the MA term changes only $\psi_1$; after that both lists shrink by the same factor 0.7.

<<SVG:psi_weights_arma11>>

:::warn Sign convention for forecasting
The forecasting chapter follows the slides there and writes ARMA(1,1) as $Y_t = \phi Y_{t-1} + e_t - \theta e_{t-1}$. Then $\theta$ becomes $-\theta$ everywhere: $\psi_j = \phi^{j-1}(\phi - \theta)$.
:::

The ψ-weights are what you need for forecast-error variances later ([The Best Forecast and Its Error](/08_1_mmse_forecasts)): $\text{Var}[e_n(l)] = \sigma^2\sum_{j<l}\psi_j^2$.

:::try Find $\psi_1, \psi_2, \psi_3$ for ARMA(1,1) with $\phi = 0.8$, $\theta = -0.3$.
:::ans
**Step 1.** $\psi_1 = \phi + \theta = 0.8 - 0.3 = 0.5$.

**Step 2.** $\psi_2 = 0.8 \times 0.5 = 0.4$.

**Step 3.** $\psi_3 = 0.8 \times 0.4 = 0.32$. After $\psi_1$, each weight is $0.8$ times the last.
:::
:::

## π-Weights: Rewriting ARMA as AR(∞)

If the model is invertible, you can go the other way: $e_t = \frac{\phi(B)}{\theta(B)}Y_t = \pi(B)Y_t$ with $\pi(B) = 1 + \pi_1B + \pi_2B^2 + \cdots$. Match powers in

:::formula pi-identity | π-weights identity
$$\theta(B)\,\pi(B) = \phi(B).$$

*Derive it:* the AR($\infty$) form $\pi(B)Y_t = e_t$; multiply both sides by $\theta(B)$ and compare with the model.
:::

For ARMA(1,1), multiply out $(1 + \theta B)(1 + \pi_1B + \pi_2B^2 + \cdots) = 1 + (\pi_1 + \theta)B + (\pi_2 + \theta\pi_1)B^2 + \cdots$ and match it with $1 - \phi B$:

| Power | Equation | So |
|---|---|---|
| $B^1$ | $\pi_1 + \theta = -\phi$ | $\pi_1 = -(\phi + \theta)$ |
| $B^2$ | $\pi_2 + \theta\pi_1 = 0$ | $\pi_2 = -\theta\pi_1 = \theta(\phi + \theta)$ |
| $B^j$, $j \ge 2$ | $\pi_j + \theta\pi_{j-1} = 0$ | $\pi_j = -\theta\pi_{j-1}$ |

So

$$\pi(B) = 1 - (\phi + \theta)B + \theta(\phi + \theta)B^2 - \theta^2(\phi + \theta)B^3 + \cdots$$

For $(0.5, 0.3)$: $1, -0.8, 0.24, -0.072, \dots$. They shrink like $\theta^j$, so they converge only if $|\theta| < 1$: the invertibility condition again.

:::warn Two conventions for π
Here $\pi_j$ are the coefficients of the polynomial $\pi(B)$ with $\pi(B)Y_t = e_t$, which is the convention used in the problem-sheet solutions. Many textbooks instead write $Y_t = \pi_1Y_{t-1} + \pi_2Y_{t-2} + \dots + e_t$, which flips the sign of every $\pi_j$ for $j \ge 1$. State your convention in the exam; the magnitudes are the same.
:::

:::try Find $\pi_1, \pi_2, \pi_3$ for ARMA(1,1) with $\phi = 0.5$, $\theta = 0.4$, using $\theta(B)\pi(B) = \phi(B)$.
:::ans
**Step 1.** $(1 + 0.4B)(1 + \pi_1B + \pi_2B^2 + \cdots) = 1 - 0.5B$. Match $B^1$: $\pi_1 + 0.4 = -0.5$, so $\pi_1 = -0.9$.

**Step 2.** $B^2$: $\pi_2 + 0.4\pi_1 = 0$, so $\pi_2 = 0.36$. $B^3$: $\pi_3 = -0.4\pi_2 = -0.144$.

**Step 3.** So $Y_t = 0.9Y_{t-1} - 0.36Y_{t-2} + 0.144Y_{t-3} - \cdots + e_t$: alternating weights that shrink by $0.4$ (invertible, $|\theta| < 1$).
:::
:::

## Worked: Problem Sheet Q7, Done Correctly

$$(1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t$$

**(a) ARIMA order.** Remove the $(1 - B)$ factor: $d = 1$. The remaining AR factor $(1 - 0.2B)$ gives $p = 1$. The MA factor $(1 - 0.5B)$ gives $q = 1$. **ARIMA(1,1,1).** (Not ARIMA(2,1,0) as older notes claimed: the MA side is clearly not empty.)

**(b) Stationary? Invertible?** AR roots: $z = 5$ (from $1 - 0.2z$) and $z = 1$ (from $1 - z$). The unit root means **not stationary**. MA root: $z = 2 > 1$, so **invertible**. See [The Backshift Operator](/04_1_backshift_roots).

**(c) First ψ-weights.** Multiply out the AR side: $\phi(B) = (1 - 0.2B)(1 - B) = 1 - 1.2B + 0.2B^2$. Match powers in $(1 - 1.2B + 0.2B^2)\psi(B) = 1 - 0.5B$:

| Power | Equation | Result |
|---|---|---|
| $B^0$ | $\psi_0 = 1$ | $\psi_0 = 1$ |
| $B^1$ | $\psi_1 - 1.2\psi_0 = -0.5$ | $\psi_1 = 0.7$ |
| $B^2$ | $\psi_2 - 1.2\psi_1 + 0.2\psi_0 = 0$ | $\psi_2 = 0.84 - 0.2 = 0.64$ |
| $B^3$ | $\psi_3 - 1.2\psi_2 + 0.2\psi_1 = 0$ | $\psi_3 = 0.768 - 0.14 = 0.628$ |

Each row: move every known term to the right. For example at $B^2$: $\psi_2 = 1.2\psi_1 - 0.2\psi_0 = 1.2(0.7) - 0.2(1) = 0.84 - 0.2 = 0.64$. Continuing: $\psi_4 = 1.2(0.628) - 0.2(0.64) = 0.7536 - 0.128 = 0.6256$, then $0.62512, \dots \to 0.625$.

**(d) First four π-weights.** Match powers in $(1 - 0.5B)\pi(B) = 1 - 1.2B + 0.2B^2$:

| Power | Equation | Result |
|---|---|---|
| $B^0$ | $\pi_0 = 1$ | $\pi_0 = 1$ |
| $B^1$ | $\pi_1 - 0.5 = -1.2$ | $\pi_1 = -0.7$ |
| $B^2$ | $\pi_2 - 0.5\pi_1 = 0.2$ | $\pi_2 = 0.2 - 0.35 = -0.15$ |
| $B^3$ | $\pi_3 - 0.5\pi_2 = 0$ | $\pi_3 = -0.075$ |

(If the question counts "four" as $\pi_1$ to $\pi_4$, add $\pi_4 = 0.5\pi_3 = -0.0375$.)

**(e) Is this behaviour expected?** Yes, and it is the point of the question:

<<SVG:q7_weights>>

- The ψ-weights **do not die out**; they settle at $\frac{\theta(1)}{1 - 0.2} = \frac{0.5}{0.8} = 0.625$. A unit root makes every shock **permanent**: 62.5% of any shock stays in the level forever. If your ψ's decay to zero for this model, you have made an error.
- The π-weights **do** decay (each is half the previous from $\pi_3$ on), because the MA root is outside the unit circle: the model is invertible. They even sum to zero, $1 - 0.7 - 0.15 - 0.075 - \dots = 0$, which is $\pi(1) = \phi(1)/\theta(1) = 0$, another fingerprint of the unit root.

**Problem Sheet Q8(a) for comparison.** $X_t = 0.3X_{t-1} + Z_t$ is a stationary AR(1), so $\psi_j = 0.3^j$: $X_t = Z_t + 0.3Z_{t-1} + 0.09Z_{t-2} + 0.027Z_{t-3} + \cdots$, weights dying out geometrically. Contrast that with Q7.

## The Proof Is What You Just Did

"For the ARMA(1,1) $Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$, $|\phi| < 1$, derive $\gamma_0$, $\gamma_1$ and $\rho_k$."

1. **Helpers.** $E(e_tY_t) = \sigma^2$ since $Y_t = e_t + $ (past shocks). $E(e_{t-1}Y_t) = \phi E(e_{t-1}Y_{t-1}) + \theta\sigma^2 = (\phi + \theta)\sigma^2$, **because $e_{t-1}$ enters $Y_t$ both directly and through $Y_{t-1}$**.
2. **Lag 0.** Multiply by $Y_t$: $\gamma_0 = \phi\gamma_1 + \sigma^2 + \theta(\phi + \theta)\sigma^2$.
3. **Lag 1.** Multiply by $Y_{t-1}$: $\gamma_1 = \phi\gamma_0 + \theta\sigma^2$, using $E(e_tY_{t-1}) = 0$ (future news).
4. **Solve:** $\gamma_0 = \sigma^2\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2}$, $\gamma_1 = \sigma^2\frac{(\phi + \theta)(1 + \phi\theta)}{1 - \phi^2}$.
5. **Lag $k \ge 2$.** Both $e_t$ and $e_{t-1}$ are future news for $Y_{t-k}$, so $\gamma_k = \phi\gamma_{k-1}$ and $\rho_k = \phi^{k-1}\rho_1$.

## Any ARMA(p, q): the Same Four Moves

The exam can ask for a bigger model with letters, as Midsem 2026 Q2 did with ARMA(2,2) for 10 marks. Nothing new is needed; the ARMA(1,1) proof generalises step for step.

1. **ψ-weights.** Match powers of $B$ in $\phi(B)\psi(B) = \theta(B)$, as in the ψ-weights section above.
2. **Helpers.** $Y_{t-h}$ contains $e_{t-j}$ only if $j \ge h$, with weight $\psi_{j-h}$. So $E(e_{t-j}Y_{t-h}) = \sigma^2\psi_{j-h}$ when $j \ge h$, and $0$ otherwise (future news).
3. **Multiply by $Y_{t-h}$ and take $E$** for $h = 0, 1, \dots, q$. Each equation is the AR part, $\phi_1\gamma(h-1) + \dots + \phi_p\gamma(h-p)$, plus the helper terms from step 2. Solve these linear equations for the first values $\gamma(0), \dots$.
4. **For $h > q$** every shock in the equation is future news, so only the AR recursion is left: $\gamma(h) = \phi_1\gamma(h-1) + \dots + \phi_p\gamma(h-p)$. Divide by $\gamma(0)$ for the ACF.

**Shape.** The MA part changes only the first $q$ values; after that the ACF follows the AR recursion and tails off (damped exponentials, or a damped sine for complex roots). The full ARMA(2,2) derivation, with the closed form for $\gamma(0)$ and a check against the AR(2) formula, is [Midsem 2026 Q2, solved](/p6_predicted_endterm).

:::key
- $E(e_{t-j}Y_t) = \psi_j\sigma^2$: the covariance of today's value with an old shock is $\sigma^2$ times that shock's weight.
- ARMA(1,1): $\psi_1 = \phi + \theta$, so $E(e_{t-1}Y_t) = (\phi + \theta)\sigma^2$, not $\sigma^2$.
- $\gamma_0 = \sigma^2\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2}$, $\rho_1 = \frac{(\phi + \theta)(1 + \phi\theta)}{1 + 2\phi\theta + \theta^2}$, $\rho_k = \phi\rho_{k-1}$ for $k \ge 2$.
- ψ-weights: match powers in $\phi(B)\psi(B) = \theta(B)$. π-weights: match powers in $\theta(B)\pi(B) = \phi(B)$.
- Unit root ⇒ ψ-weights do not decay. Invertible ⇒ π-weights decay.
:::

:::mistakes
- $E(e_{t-1}Y_t) = \sigma^2$ in the ARMA(1,1) variance. It is $(\phi + \theta)\sigma^2$.
- Writing $\rho_k = \phi^k$ for ARMA(1,1). It is $\phi^{k-1}\rho_1$; the MA term changes the starting point.
- Classifying $(1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t$ as ARIMA(2,1,0) or ARIMA(2,0,1). It is ARIMA(1,1,1).
- Dividing polynomials by long division and losing a sign. Multiply out and match powers instead, one power at a time.
- "Well-behaved, decaying" ψ-weights for a model with a unit root. That is a red flag that the algebra is wrong.
- Not cancelling common AR and MA factors (for example $\phi = 0.5$, $\theta = -0.5$ is just white noise).
:::

:::exam
- "Derive the variance and ACF of an ARMA(1,1)" (8 to 10 marks): the five-step proof above; the helper covariance is where marks are won or lost.
- Problem Sheet Q7: ARIMA order, stationarity and invertibility, first ψ and π weights, and "is this behaviour expected?".
- Problem Sheet Q8(a): "find the equivalent MA representation" of an AR(1).
- Problem Sheet Q9 is an ARMA(1,1) "in steps of 2" and uses the same helper idea: see [Practice 1](/p1_midsem_problem_sheet).
- Later: ψ-weights give forecast-error variances; π-weights explain why an invertible MA has a PACF that never cuts off.
:::

:::def
An **ARMA($p, q$)** process satisfies $\phi(B)Y_t = \theta(B)e_t$. If it is stationary it has the **MA($\infty$) (ψ-weight) form** $Y_t = \sum_{j\ge0}\psi_je_{t-j}$, with $\psi(B)$ defined by $\phi(B)\psi(B) = \theta(B)$; if it is invertible it has the **AR($\infty$) (π-weight) form** $\pi(B)Y_t = e_t$, with $\theta(B)\pi(B) = \phi(B)$. For ARMA(1,1) with $+\theta$: $\psi_j = \phi^{j-1}(\phi + \theta)$, $\gamma_0 = \sigma^2\frac{1 + 2\phi\theta + \theta^2}{1 - \phi^2}$ and $\rho_k = \phi^{k-1}\frac{(\phi + \theta)(1 + \phi\theta)}{1 + 2\phi\theta + \theta^2}$ for $k \ge 1$.
:::

## Quick Check

:::q Q1 · ARMA(1,1) with $\phi = 0.6$, $\theta = 0.2$, $\sigma^2 = 1$. Find $\gamma_0$, $\rho_1$ and $\rho_2$.
:::ans
**Step 1. Pieces:** $\phi\theta = 0.12$, $\theta^2 = 0.04$, $\phi^2 = 0.36$, $\phi + \theta = 0.8$, $1 + \phi\theta = 1.12$.

**Step 2. $\gamma_0$:**
$$\gamma_0 = \frac{1 + 2(0.12) + 0.04}{1 - 0.36} = \frac{1 + 0.24 + 0.04}{0.64} = \frac{1.28}{0.64} = 2.$$

**Step 3. $\rho_1$:**
$$\rho_1 = \frac{(\phi + \theta)(1 + \phi\theta)}{1 + 2\phi\theta + \theta^2} = \frac{0.8 \times 1.12}{1.28} = \frac{0.896}{1.28} = 0.7.$$

**Step 4. $\rho_2$:** from lag 2 the MA term is future news, so $\rho_2 = \phi\rho_1 = 0.6 \times 0.7 = 0.42$.

**Step 5. Check with ψ-weights:** $\psi = 1,\ 0.8,\ 0.48,\ 0.288, \dots$ ($\psi_1 = \phi + \theta$, then $\times 0.6$). $\sum\psi_j^2 = 1 + \dfrac{0.64}{1 - 0.36} = 1 + 1 = 2$. ✓

**Answer:** $\boxed{\gamma_0 = 2,\; \rho_1 = 0.7,\; \rho_2 = 0.42}$.
:::
:::

:::q Q2 · Find the first four ψ-weights of $Y_t = 0.8Y_{t-1} + e_t - 0.4e_{t-1}$.
:::ans
**Step 1. Polynomials:** $\phi(B) = 1 - 0.8B$ and $\theta(B) = 1 - 0.4B$ (so $\theta = -0.4$ in the plus convention).

**Step 2. Multiply out** $(1 - 0.8B)(1 + \psi_1B + \psi_2B^2 + \psi_3B^3 + \cdots)$:
$$1 + (\psi_1 - 0.8)B + (\psi_2 - 0.8\psi_1)B^2 + (\psi_3 - 0.8\psi_2)B^3 + \cdots$$

**Step 3. Match with $1 - 0.4B$:**

| Power | Equation | Result |
|---|---|---|
| $B^0$ | $\psi_0 = 1$ | 1 |
| $B^1$ | $\psi_1 - 0.8 = -0.4$ | $\psi_1 = 0.4$ |
| $B^2$ | $\psi_2 - 0.8(0.4) = 0$ | $\psi_2 = 0.32$ |
| $B^3$ | $\psi_3 - 0.8(0.32) = 0$ | $\psi_3 = 0.256$ |

**Answer:** $\boxed{\psi = 1,\; 0.4,\; 0.32,\; 0.256}$. Check with the formula $\psi_j = \phi^{j-1}(\phi + \theta)$: $\psi_1 = 0.8 - 0.4 = 0.4$. ✓
:::
:::

:::q Q3 · In Q7 the ψ-weights tend to 0.625. Where does that number come from, and what does it mean?
:::ans
**Step 1. Strip the unit root.** Let $W_t = (1 - B)X_t = X_t - X_{t-1}$. Then $(1 - 0.2B)W_t = (1 - 0.5B)Z_t$: a stationary ARMA(1,1) for the changes.

**Step 2. Total effect of one shock on $W$.** Add up all of $W$'s ψ-weights. Setting $B = 1$ in $\psi_W(B) = \dfrac{1 - 0.5B}{1 - 0.2B}$ gives that sum:
$$\frac{1 - 0.5}{1 - 0.2} = \frac{0.5}{0.8} = 0.625.$$

**Step 3. From $W$ to $X$.** $X$ is the running sum of the $W$'s, so the effect of a shock on the **level** of $X$ after $j$ steps is the sum of $W$'s first $j + 1$ weights. That sum climbs to the total, 0.625.

**Answer:** 0.625 is $\theta(1)/\phi^*(1)$, the total effect of a shock on the changes. Each shock moves $X$ **permanently** by 62.5% of its size, which is why a unit-root process never returns to a fixed mean.
:::
:::

:::q Q4 · Check $(1 - 0.9B + 0.2B^2)Y_t = (1 - 0.4B)e_t$ for parameter redundancy and reduce it.
:::ans
**Step 1. AR roots:** $1 - 0.9z + 0.2z^2 = 0$ gives $z = \frac{0.9 \pm \sqrt{0.81 - 0.8}}{0.4} = \frac{0.9 \pm 0.1}{0.4}$, so $z = 2.5$ or $2$.

**Step 2. Factor:** $1 - 0.9B + 0.2B^2 = (1 - 0.4B)(1 - 0.5B)$. Check: $1 - 0.5B - 0.4B + 0.2B^2$ ✓.

**Step 3. MA root:** $1 - 0.4z = 0$ gives $z = 2.5$, shared with the AR side.

**Step 4. Cancel** $(1 - 0.4B)$: $(1 - 0.5B)Y_t = e_t$, the **AR(1)** $Y_t = 0.5Y_{t-1} + e_t$. The ARMA(2,1) was over-parameterised.
:::
:::
