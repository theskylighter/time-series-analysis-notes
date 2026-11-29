**To test for cointegration you ask whether the "gap" between I(1) series is stationary. Residual-based tests (Engle–Granger, Phillips–Ouliaris, CRDW) and the ARDL bounds test all take "no cointegration" as the null; Johansen instead counts how many independent stationary combinations exist.** The catch in every test is the critical values: they are not the ordinary ones.

*You need:* [6.3 ADF](/06_3_unit_root_tests) and [11.1 Cointegration](/11_1_spurious_cointegration).

## The Problem: The Obvious Test Is Biased

Step 3 of building an [ECM](/11_2_ecm) is "check that the residuals $\hat u_t$ of the levels regression are stationary". The obvious move is to run an [ADF test](/06_3_unit_root_tests) on $\hat u_t$ and compare with the usual Dickey–Fuller critical value $-2.86$. What's wrong with that?

- $\hat u_t$ is not an observed series. It was **chosen by OLS** to have the smallest possible variance, which makes it look as stationary as possible.
- So the ADF statistic is pushed toward rejection, and with $-2.86$ you "find" cointegration far too often.
- And with three or more series there may be several cointegrating vectors; a single residual test cannot count them.

## The Idea: Test the Gap, Then Count the Gaps

All tests share one logic. If the series are cointegrated, some combination is I(0); if not, every combination is I(1). For residual-based tests:

> $H_0$: no cointegration (the residuals have a unit root). Rejecting $H_0$ is evidence **for** cointegration.

Note the direction: it is the same as ADF on the gap, so a **more negative** statistic means stronger evidence of cointegration.

:::analogy
A tailor trying to prove two people are the same height range by picking the best possible measuring angle. Because the tailor chose the angle that makes them look closest, you need a stricter standard of "close" before you believe it. Engle–Granger critical values are that stricter standard.
:::

## Engle–Granger: ADF on the Residuals

1. Regress $Y_t = \alpha + \beta X_t + \epsilon_t$ by OLS; save $\hat\epsilon_t$.
2. Run an ADF regression on the residuals (no constant needed, they already have mean zero):

$$\nabla\hat\epsilon_t = \gamma\,\hat\epsilon_{t-1} + \sum_i\delta_i\nabla\hat\epsilon_{t-i} + e_t.$$

3. $H_0: \gamma = 0$ (unit root, no cointegration) against $H_1: \gamma < 0$ (stationary residuals, cointegrated). Compare the $t$-ratio of $\hat\gamma$ with **Engle–Granger (MacKinnon) critical values**:

| Asymptotic critical values (constant) | 1% | 5% | 10% |
|---|---|---|---|
| ADF on an observed series (Dickey–Fuller) | −3.43 | −2.86 | −2.57 |
| EG residuals, 2 variables | −3.90 | −3.34 | −3.04 |
| EG residuals, 3 variables | −4.29 | −3.74 | −3.45 |

**Why more negative, and why more so with more variables?** OLS minimises the residual variance, so residuals are made to look stationary. With more regressors OLS has more freedom to fit, so the residuals look even more stationary under $H_0$, and the bar must be raised further.

### Discover it: a borderline statistic

An EG statistic of $-3.10$ for two variables:

- $-3.10 > -3.34$: **cannot reject** at 5%.
- $-3.10 < -3.04$: reject at 10%. Weak evidence of cointegration.
- With DF's $-2.86$ you would have wrongly claimed 5% significance.

**Pepper prices (lecture).** Log white on log black: $\log W_t = 0.479 + 0.979\log B_t$, $R^2 = 0.888$. ADF on residuals: $-3.38$ against the finite-sample 5% value $-3.37$: cointegrated, just ($p = 0.046$), not at 1%. The estimate $\hat\gamma = -0.088$ says about 9% of the gap closes per month, a half-life of $\ln 0.5/\ln 0.912 \approx 7.5$ months. Consumption–income: $-1.27$ ($p = 0.84$), no cointegration.

## Johansen: Count the Cointegrating Vectors

### The VECM and its rank

Start from a VAR(1) in levels, $Y_t = \Phi Y_{t-1} + e_t$, and subtract $Y_{t-1}$ from both sides:

$$\nabla Y_t = (\Phi - I)\,Y_{t-1} + e_t = \Pi\,Y_{t-1} + e_t.$$

With more lags you get the **vector error correction model (VECM)**:

:::formula vecm | VECM
$$\nabla Y_t = \Pi Y_{t-1} + \sum_{i=1}^{p-1}\Gamma_i\nabla Y_{t-i} + \mu + e_t, \qquad \Pi = \alpha\beta'.$$

*Derive it:* subtract $Y_{t-1}$ from both sides of the VAR. The rank of $\Pi = \alpha\beta'$ counts the cointegrating relations.
:::

**Why the rank of $\Pi$ is the number of cointegrating vectors.** If the series are I(1), the left side $\nabla Y_t$ and every $\nabla Y_{t-i}$ are I(0). An equation must balance, so $\Pi Y_{t-1}$ must be I(0) too. Each row of $\Pi Y_{t-1}$ is a combination of the levels, so each row of $\Pi$ must be a cointegrating vector (or zero). The number of independent rows is $\text{rank}(\Pi) = r$.

| $\text{rank}(\Pi)$ | Meaning | Model |
|---|---|---|
| $0$ | no cointegration ($\Pi = 0$, e.g. $\Phi = I$: pure random walks) | VAR in differences |
| $0 < r < k$ | $r$ cointegrating vectors, $k - r$ common trends | VECM |
| $k$ | $\Pi$ invertible, so $Y_t$ itself is stationary | VAR in levels |

In $\Pi = \alpha\beta'$, the columns of $\beta$ are the cointegrating vectors and $\alpha$ holds the adjustment speeds: the same "leash and speed" as the single-equation ECM, now for the whole system.

:::try Bivariate VAR(1) $Y_t = \Phi Y_{t-1} + e_t$ with $\Phi = \begin{pmatrix} 0.8 & 0.2 \\ 0.1 & 0.9 \end{pmatrix}$. Find $\Pi$, its rank, and write $\Pi = \alpha\beta'$.
:::ans
**Step 1.** $\Pi = \Phi - I = \begin{pmatrix} -0.2 & 0.2 \\ 0.1 & -0.1 \end{pmatrix}$.

**Step 2.** Row 2 $= -0.5 \times$ row 1, so **rank 1**: one cointegrating relation.

**Step 3.** $\beta = (1, -1)'$, $\alpha = (-0.2, 0.1)'$: $\alpha\beta' = \begin{pmatrix} -0.2 & 0.2 \\ 0.1 & -0.1 \end{pmatrix}$ ✓. So $y_1 - y_2$ is stationary; $y_1$ falls and $y_2$ rises when $y_1 - y_2$ is positive. (Eigenvalues of $\Phi$: $1$ and $0.7$, one unit root.)
:::
:::

### The two statistics

Johansen's method produces ordered eigenvalues $\hat\lambda_1 > \hat\lambda_2 > \cdots > \hat\lambda_k$ between 0 and 1. Each measures how strongly one combination of the levels predicts the changes (a squared canonical correlation). A $\hat\lambda_i$ **near 0** means that direction has no error correction: it is a non-cointegrating, random-walk direction. Since $-\ln(1 - \lambda) \approx \lambda$ for small $\lambda$, these terms add little.

:::formula johansen | Johansen trace and max-eigenvalue statistics
$$\lambda_{\text{trace}}(r) = -T\sum_{i=r+1}^{k}\ln(1 - \hat\lambda_i) \qquad H_0: \text{rank} \le r$$

$$\lambda_{\max}(r) = -T\ln(1 - \hat\lambda_{r+1}) \qquad H_0: \text{rank} = r \text{ vs } r + 1$$

*Derive it:* likelihood-ratio tests: a small eigenvalue $\hat\lambda_i$ means no extra cointegrating relation, and then $-\ln(1 - \hat\lambda_i)$ is near 0.
:::

**Sequential procedure:** test $r = 0$; if rejected, test $r \le 1$; and so on. $\hat r$ is the **first** $r$ not rejected. Critical values are non-standard and depend on the deterministic terms (constant, trend).

:::try $T = 100$, $k = 2$ series, eigenvalues $\hat\lambda = 0.20, 0.03$. 5% trace critical values: $15.49$ for $r = 0$, $3.84$ for $r \le 1$. Find $\hat r$.
:::ans
**Step 1. Test $r = 0$:** $-100[\ln 0.80 + \ln 0.97] = -100[-0.223 - 0.030] = 25.36 > 15.49$. Reject.

**Step 2. Test $r \le 1$:** $-100\ln 0.97 = 3.05 < 3.84$. Do not reject.

**Step 3.** $\hat r = 1$: one cointegrating vector.
:::
:::

### Worked example: T = 200

$\hat\lambda = (0.15, 0.04, 0.01)$, $k = 3$. First the pieces:

$$-\ln 0.85 = 0.1625, \qquad -\ln 0.96 = 0.0408, \qquad -\ln 0.99 = 0.0101.$$

| $H_0$ | Trace | 5% cv | $\lambda_{\max}$ | 5% cv | Decision |
|---|---|---|---|---|---|
| $r = 0$ | $200(0.2134) = 42.68$ | 29.8 | $200(0.1625) = 32.50$ | 21.13 | reject |
| $r \le 1$ | $200(0.0509) = 10.17$ | 15.5 | $200(0.0408) = 8.16$ | 14.26 | do not reject |
| $r \le 2$ | $200(0.0101) = 2.01$ | 3.8 | $2.01$ | 3.84 | – |

Stop at the first non-rejection: $\hat r = 1$, so there are $k - r = 2$ common trends. (Critical values from the lecture's Treasury table for $k = 3$ with a constant.)

**Real data: US Treasury yields** (1-, 5-, 10-year, $T = 528$). $\hat\lambda = (0.0643, 0.0466, 0.0045)$; trace $62.68, 27.58, 2.38$ against $29.80, 15.49, 3.84$. Check the middle one: $-528[\ln(1 - 0.0466) + \ln(1 - 0.0045)] = 27.58$. Reject $r = 0$ and $r \le 1$, not $r \le 2$: $\hat r = 2$, **one common trend**, and the spreads are stationary, as the expectations hypothesis predicts.

## Three More Tests in Brief

**Phillips–Ouliaris (PO).** Residual-based like EG, $H_0$: no cointegration. Instead of adding lagged differences, it fits $\hat\epsilon_t = \rho\hat\epsilon_{t-1} + v_t$ and corrects the statistic **non-parametrically** for autocorrelation and heteroscedasticity in $v_t$ (Phillips–Perron style). Pepper: $\hat Z_t = -3.37$ ($p = 0.046$), agreeing with EG.

**Cointegrating regression Durbin–Watson (CRDW).** Use the DW statistic of the levels regression. Under $H_0$ the residuals are a random walk, so $DW \to 0$. **Reject no-cointegration if DW exceeds a small critical value**: about $0.39$ at $T = 100$, $0.19$ at $T = 204$, $0.15$ at $T = 271$ (5%, two variables, simulated). The slide's "DW above 1.5–2" is the rule for *no residual autocorrelation*, not this test; cointegrated residuals are usually autocorrelated, so their DW is typically well below 1.5. A quick, fragile screen.

**ARDL bounds test** (Pesaran, Shin and Smith). Fit the unrestricted ECM

$$\nabla Y_t = c + \pi_yY_{t-1} + \pi_xX_{t-1} + \sum\phi_i\nabla Y_{t-i} + \sum\theta_i\nabla X_{t-i} + e_t$$

and $F$-test $H_0: \pi_y = \pi_x = 0$ (no long-run relation). It works even when regressors are a **mix of I(0) and I(1)**, so it gives two bounds: $F$ below the lower (all-I(0)) bound means no cointegration; above the upper (all-I(1)) bound means cointegration; in between is inconclusive. The long-run slope is $-\hat\pi_x/\hat\pi_y$.

## Tests Disagree on Borderline Cases

| Test (5%) | Pepper ($T = 271$) | Consumption–income ($T = 204$) |
|---|---|---|
| Engle–Granger | −3.38, cointegrated | −1.27, not |
| Phillips–Ouliaris $\hat Z_t$ | −3.37, cointegrated | −1.80, not |
| Johansen trace, $r = 0$ | 17.00 > 15.49, cointegrated | 8.86, not |
| Johansen max-eig, $r = 0$ | 13.58 < 14.26, not | 8.86, not |
| CRDW | 0.172 > 0.148, cointegrated | 0.186 < 0.192, not |
| ARDL bounds $F$ | 3.91 < 4.94, not | 0.26, not |

Clear cases (consumption–income: no; Treasury yields: $r = 2$) give consistent answers. Borderline cases (pepper) split. Report several tests, check lag and deterministic choices, and use economic reasoning.

:::key
- Residual tests (EG, PO, CRDW) and ARDL bounds: $H_0$ = no cointegration; rejecting supports cointegration.
- EG: ADF on OLS residuals with EG critical values ($-3.34$ at 5% for 2 variables), not DF's $-2.86$, because OLS makes residuals look stationary.
- Johansen: $\nabla Y_t = \Pi Y_{t-1} + \cdots$; $\text{rank}(\Pi) = r$ because $\Pi Y_{t-1}$ must be I(0).
- Trace $-T\sum_{i>r}\ln(1-\hat\lambda_i)$ tests rank $\le r$; max-eig $-T\ln(1 - \hat\lambda_{r+1})$ tests $r$ vs $r+1$; stop at the first non-rejection.
- CRDW rejects for DW above a small value (about 0.39 at $T = 100$); ARDL bounds handles mixed I(0)/I(1).
:::

:::mistakes
- Using Dickey–Fuller critical values on EG residuals: far too many false cointegration findings.
- Reading the null backwards. In EG, *rejecting* means cointegration; in KPSS-style thinking students often flip it.
- In Johansen, choosing $\hat r$ as the last rejection instead of the first non-rejection, or forgetting that trace sums over $i = r+1, \dots, k$.
- Treating "DW near 2" as the CRDW threshold.
- Reporting one test on a borderline case as if it settled the question.
:::

:::exam
- "What is cointegration? In a single equation, how do you identify it?" (BIT Mesra 2025 Q2a.) Definition, then Engle–Granger steps with EG critical values; mention CRDW and ARDL bounds.
- "EG statistic $-3.10$ for two variables: conclusion at 5% and 10%? What if you wrongly used $-2.86$?"
- "Given $T$ and $\hat\lambda$, compute the trace and max-eigenvalue statistics and find $\hat r$ and the number of common trends."
- "ARDL bounds $F = 6.2$ / $5.2$ with bounds $[4.94, 5.73]$: decide."
- "Why can't the usual DF table be used on cointegration residuals?"
:::

:::def
The **Engle–Granger test** regresses $Y_t$ on $X_t$ by OLS and applies an ADF test to the residuals, with $H_0$: no cointegration, using Engle–Granger/MacKinnon critical values (about $-3.34$ at 5% for two variables). The **Johansen test** writes the VAR as a VECM $\nabla Y_t = \Pi Y_{t-1} + \sum\Gamma_i\nabla Y_{t-i} + \mu + e_t$ with $\Pi = \alpha\beta'$ and estimates the cointegration rank $r = \text{rank}(\Pi)$ by the trace statistic $-T\sum_{i=r+1}^k\ln(1-\hat\lambda_i)$ or the maximum-eigenvalue statistic $-T\ln(1-\hat\lambda_{r+1})$.
:::

## Quick Check

:::q Q1 · For $k = 3$, Johansen trace statistics are $45.2, 12.1, 2.9$ with 5% critical values $29.8, 15.5, 3.8$. Find $\hat r$ and the number of common trends.
:::ans
**Step 1. Test $H_0: r = 0$:** $45.2 > 29.8$: reject. There is at least one cointegrating vector.

**Step 2. Test $H_0: r \le 1$:** $12.1 < 15.5$: do not reject. Stop here (the sequence stops at the first non-rejection).

**Step 3. Common trends:** $k - r = 3 - 1 = 2$.

**Answer:** $\boxed{\hat r = 1}$, with **2** common stochastic trends.
:::
:::

:::q Q2 · A cointegrating regression with $T = 100$ gives $DW = 0.55$. Is there evidence of cointegration by the CRDW test?
:::ans
**Step 1. Hypotheses.** CRDW tests $H_0$: no cointegration (residuals have a unit root, $DW \approx 0$). Reject when $DW$ is large enough.

**Step 2. Critical values at $T = 100$:** about $0.39$ (5%) and $0.51$ (1%).

**Step 3. Compare:** $0.55 > 0.51 > 0.39$.

**Answer:** **reject** "no cointegration" at both levels: evidence of cointegration. ($0.55$ would fail the usual "DW near 2" rule, which is the wrong rule here.)
:::
:::

:::q Q3 · ARDL bounds $F$-statistics of $6.2$ and $5.2$ are obtained with 5% bounds $[4.94, 5.73]$. Decide in each case.
:::ans
**Step 1. Rule:** above the upper bound → cointegration; below the lower bound → none; in between → inconclusive.

**Step 2. $F = 6.2$:** $6.2 > 5.73$: above the upper bound, so **cointegration**, whatever the integration orders.

**Step 3. $F = 5.2$:** $4.94 < 5.2 < 5.73$: between the bounds, so **inconclusive**; pin down whether the regressors are I(0) or I(1) first.
:::
:::

:::q Q4 · An Engle–Granger regression of $Y$ on $X$ gives residuals whose ADF statistic is $-3.1$. The ordinary DF 5% value is $-2.86$; the Engle–Granger 5% value for two variables is $-3.34$. Cointegrated?
:::ans
**Step 1. Right table:** the residuals come from an OLS fit that already made them look as stationary as possible, so use the stricter **Engle–Granger** value, $-3.34$.

**Step 2. Compare:** $-3.1 > -3.34$: do **not** reject $H_0$ (no cointegration) at 5%.

**Step 3. The trap:** with the ordinary DF value, $-3.1 < -2.86$ would wrongly suggest cointegration.
:::
:::
