**The partial autocorrelation $\alpha_k$ is the correlation between $Y_t$ and $Y_{t-k}$ after removing everything the values in between already explain: the "direct link" at lag $k$. An AR($p$) has direct links only up to lag $p$, so its PACF cuts off after $p$; an MA has a decaying PACF. Read the AR order from the PACF and the MA order from the ACF.** This lesson builds the formulas for $\alpha_1$, $\alpha_2$, $\alpha_3$ from that one idea and proves the AR(1) cut-off.

*You need:* [4.2 AR(2) and Yule–Walker](/04_2_ar2_yule_walker) and [5.1 The Sample ACF](/05_1_sample_acf).

## The Problem: The ACF Can't Tell AR(1) From AR(2)

Here are two theoretical ACFs:

| Lag | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| AR(1), $\phi = 0.7$ | 0.70 | 0.49 | 0.343 | 0.240 |
| AR(2), $\phi = (0.5, 0.3)$ | 0.714 | 0.657 | 0.543 | 0.469 |

Both decay smoothly with no cut-off. Looking at a noisy sample version of either, you couldn't say whether the series needs one lag or two. The ACF has a built-in problem:

- $\rho_2$ mixes the **direct** effect of $Y_{t-2}$ on $Y_t$ with the **indirect** effect that passes through $Y_{t-1}$.
- For an AR(1) there is no direct lag-2 effect at all, yet $\rho_2 = \phi^2 \ne 0$, purely from the chain $Y_{t-2} \to Y_{t-1} \to Y_t$.

You need a measure that strips out the chain and keeps only the direct link.

## The Idea: Remove the Middle-Man

The **PACF at lag $k$**, written $\alpha_k$ (or $\phi_{kk}$), is

:::formula pacf-def | PACF definition
$$\alpha_k = \text{Corr}\left(Y_t,\ Y_{t-k} \;\middle|\; Y_{t-1}, \dots, Y_{t-k+1}\right),$$

*Derive it:* the correlation of $Y_t$ and $Y_{t-k}$ left after removing what the lags in between explain; it equals the last coefficient $\phi_{kk}$ of an AR($k$) fit.
:::

the correlation between $Y_t$ and $Y_{t-k}$ once the linear effect of the values in between has been removed.

- **Lag 1:** nothing lies in between, so $\alpha_1 = \rho_1$.
- **Lag 2:** remove what $Y_{t-1}$ explains from both $Y_t$ and $Y_{t-2}$, then correlate what's left.

:::analogy
A gossip chain: Day 1 tells Day 2, Day 2 tells Day 3. Days 1 and 3 seem to agree (ACF at lag 2 is not zero), but only because Day 2 passed the story along. Ask instead: "if I already know what Day 2 said, does Day 1 tell me anything extra about Day 3?" No: the direct link is zero. That conditional question is the PACF.
:::

**The practical definition (regression).** Regress $Y_t$ on its first $k$ lags:

$$Y_t = \phi_{k1}Y_{t-1} + \phi_{k2}Y_{t-2} + \dots + \phi_{kk}Y_{t-k} + \text{error}.$$

The **last** coefficient is the PACF: $\alpha_k = \phi_{kk}$. A coefficient in a multiple regression is exactly the effect of that variable "holding the others fixed", which is what "removing the middle-men" means. So the PACF at lag $k$ is: fit an AR($k$), and read off the coefficient on the furthest lag.

:::try AR(1) $Y_t = 0.6Y_{t-1} + e_t$ has $\rho_2 = 0.36$. Explain why its PACF at lag 2 is 0 and give $\alpha_1$.
:::ans
**Step 1.** Lag 1 has nothing in between: $\alpha_1 = \rho_1 = 0.6$.

**Step 2.** $Y_{t-2}$ affects $Y_t$ only through $Y_{t-1}$: $\rho_2 = 0.6 \times 0.6 = 0.36$ is all "via the middle-man".

**Step 3.** Once $Y_{t-1}$ is known, $Y_{t-2}$ adds nothing: $\alpha_2 = 0$ (and $\alpha_k = 0$ for every $k \ge 2$).
:::
:::

## How It Works: α1, α2, α3 From the ACF

### Lag 2: the excess over the middle-man

Fit an AR(2), $Y_t = \phi_{21}Y_{t-1} + \phi_{22}Y_{t-2} + \text{error}$, and write its two [Yule–Walker equations](/04_2_ar2_yule_walker):

$$\rho_1 = \phi_{21} + \phi_{22}\rho_1 \quad (k = 1), \qquad \rho_2 = \phi_{21}\rho_1 + \phi_{22} \quad (k = 2).$$

*Step 1.* From the first: $\phi_{21} = \rho_1 - \phi_{22}\rho_1 = \rho_1(1 - \phi_{22})$.

*Step 2.* Substitute into the second: $\rho_2 = \rho_1(1 - \phi_{22})\rho_1 + \phi_{22} = \rho_1^2 - \phi_{22}\rho_1^2 + \phi_{22} = \rho_1^2 + \phi_{22}(1 - \rho_1^2)$.

*Step 3.* Solve for $\phi_{22}$: $\phi_{22}(1 - \rho_1^2) = \rho_2 - \rho_1^2$, so

:::formula pacf-lag2 | PACF at lag 2
$$\alpha_2 = \phi_{22} = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2}, \qquad \phi_{21} = \rho_1(1 - \phi_{22}).$$

*Derive it:* fit an AR(2): solve its two Yule–Walker equations for $\phi_{22}$.
:::

**Feel the formula.** If the only route from lag 2 to today were through the middle-man (an AR(1) with $\phi = \rho_1$), you would see exactly $\rho_2 = \rho_1^2$. The numerator $\rho_2 - \rho_1^2$ is the **excess** lag-2 correlation beyond what the chain explains. The denominator just rescales it.

:::try $\rho_1 = 0.4$, $\rho_2 = 0.3$. Find $\alpha_2 = \phi_{22}$ and $\phi_{21}$.
:::ans
**Step 1.** What the middle-man would give: $\rho_1^2 = 0.16$.

**Step 2.** $\phi_{22} = \frac{0.3 - 0.16}{1 - 0.16} = \frac{0.14}{0.84} = 0.167$.

**Step 3.** $\phi_{21} = 0.4(1 - 0.167) = 0.333$.
:::
:::

### Lag 3

Fit an AR(3) (or use the Durbin–Levinson recursion, which reuses the lag-2 fit):

:::formula pacf-lag3 | PACF at lag 3
$$\alpha_3 = \frac{\rho_3 - \phi_{21}\rho_2 - \phi_{22}\rho_1}{1 - \phi_{21}\rho_1 - \phi_{22}\rho_2}.$$

*Derive it:* the Durbin–Levinson step: what $\rho_3$ adds beyond the lag-2 fit's prediction, scaled by what that fit leaves unexplained.
:::

The numerator is again "what is left of $\rho_3$ after the best AR(2) prediction" ($\phi_{21}\rho_2 + \phi_{22}\rho_1$ is what the lag-2 fit predicts for $\rho_3$). The denominator is the share of the variance that the lag-2 fit leaves unexplained. You can quote this formula; it is the AR(3) Yule–Walker system solved for its last coefficient. Replace each $\rho_k$ by the sample $r_k$ to get the **sample PACF**.

:::try Continue: $\rho_3 = 0.1$, with $\phi_{21} = 0.333$, $\phi_{22} = 0.167$. Find $\alpha_3$.
:::ans
**Step 1. Numerator:** $0.1 - 0.333(0.3) - 0.167(0.4) = 0.1 - 0.1 - 0.067 = -0.067$.

**Step 2. Denominator:** $1 - 0.333(0.4) - 0.167(0.3) = 1 - 0.133 - 0.05 = 0.817$.

**Step 3.** $\alpha_3 = \frac{-0.067}{0.817} = -0.082$: small, so lag 3 adds little beyond an AR(2).
:::
:::

### Worked: the slides' example, ρ = 0.8, 0.5, 0.3

1. $\alpha_1 = \rho_1 = 0.8$.
2. $\alpha_2 = \dfrac{\rho_2 - \rho_1^2}{1 - \rho_1^2} = \dfrac{0.5 - 0.64}{1 - 0.64} = \dfrac{-0.14}{0.36} = -0.389$. Then $\phi_{21} = \rho_1(1 - \phi_{22}) = 0.8(1 - (-0.389)) = 0.8 \times 1.389 = 1.111$.
3. Numerator: $\rho_3 - \phi_{21}\rho_2 - \phi_{22}\rho_1 = 0.3 - 1.111(0.5) - (-0.389)(0.8) = 0.3 - 0.556 + 0.311 = 0.0556$. Denominator: $1 - \phi_{21}\rho_1 - \phi_{22}\rho_2 = 1 - 1.111(0.8) - (-0.389)(0.5) = 1 - 0.889 + 0.194 = 0.3056$. So $\alpha_3 = 0.0556/0.3056 = 0.182$.

The ACF decays smoothly ($0.8, 0.5, 0.3$), but the PACF is $0.8, -0.389, 0.182$. A lag-2 correlation of $0.5$ is actually **less** than the $0.64$ the middle-man alone would produce, so the direct lag-2 link is negative.

**Sample version (the 10-point series of [Lesson 5.1](/05_1_sample_acf)):** $r = 0.4, 0.3, 0.2167$ gives $\hat\alpha_1 = 0.40$ and $\hat\alpha_2 = \frac{0.3 - 0.16}{1 - 0.16} = \frac{0.14}{0.84} = 0.167$. Then $\hat\phi_{21} = 0.4(1 - 0.167) = 0.333$, and $\hat\alpha_3 = \frac{0.2167 - 0.333(0.3) - 0.167(0.4)}{1 - 0.333(0.4) - 0.167(0.3)} = \frac{0.2167 - 0.1 - 0.0667}{1 - 0.1333 - 0.05} = \frac{0.05}{0.8167} = 0.061$. All inside the band $\pm 0.62$.

## The AR(1) Cut-Off: Proof

For an AR(1), $\rho_k = \phi^k$ ([AR(1)](/03_6_ar1_random_walk)).

- **Lag 1:** $\alpha_1 = \rho_1 = \phi$.
- **Lag 2:** $\alpha_2 = \frac{\phi^2 - \phi^2}{1 - \phi^2} = 0$. The whole of $\rho_2$ is explained by the chain through $Y_{t-1}$: there is no excess.
- **Lag 3:** with $\phi_{22} = 0$ and $\phi_{21} = \rho_1(1 - 0) = \phi$, the numerator is $\phi^3 - \phi \cdot \phi^2 - 0 = 0$, so $\alpha_3 = 0$.

In regression language: the best predictor of $Y_t$ from all its past is $\phi Y_{t-1}$ alone, so the coefficient on any older lag is zero. The same argument for an AR($p$): the best predictor uses only $Y_{t-1}, \dots, Y_{t-p}$, so **$\alpha_p = \phi_p$ and $\alpha_k = 0$ for $k > p$**.

Check with the AR(2) $\phi = (0.5, 0.3)$: $\rho = 0.714, 0.657, 0.543$ gives $\alpha_1 = 0.714$ and $\alpha_2 = \frac{0.657 - 0.510}{1 - 0.510} = \frac{0.147}{0.490} = 0.300 = \phi_2$. Then $\phi_{21} = 0.714(0.7) = 0.5 = \phi_1$, and the $\alpha_3$ numerator is $0.543 - 0.5(0.657) - 0.3(0.714) = 0.543 - 0.329 - 0.214 = 0$. The cut-off appears exactly where the theory says.

## Why the MA PACF Never Cuts Off

An invertible MA can be written as an AR($\infty$) (its [π-weights](/04_3_arma_weights)): $e_t = Y_t - \theta Y_{t-1} + \theta^2Y_{t-2} - \cdots$. So $Y_t$ has a direct link to **every** past lag, with shrinking weights. The PACF therefore decays but never reaches zero: the mirror image of the AR's decaying ACF.

For an MA(1) there is a closed form:

:::formula ma1-pacf | PACF of MA(1)
$$\alpha_k = -\frac{(-\theta)^k(1 - \theta^2)}{1 - \theta^{2(k+1)}}.$$

*Derive it:* an invertible MA(1) is an AR($\infty$), so every lag adds something new and the PACF decays instead of cutting off. At $k = 1$ it gives $\theta/(1+\theta^2) = \rho_1$.
:::

| $\theta$ | $\rho_1$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ |
|---|---|---|---|---|---|---|
| 0.5 | 0.4 | 0.4 | −0.190 | 0.094 | −0.047 | 0.023 |
| 0.6 | 0.441 | 0.441 | −0.242 | 0.141 | −0.083 | 0.050 |
| −0.4 | −0.345 | −0.345 | −0.135 | −0.054 | −0.022 | −0.009 |

Check the $\theta = 0.5$ row against the general lag-2 formula: an MA(1) has $\rho_1 = 0.4$ and $\rho_2 = 0$, so $\alpha_2 = \frac{0 - 0.16}{1 - 0.16} = \frac{-0.16}{0.84} = -0.190$. ✓

With $\theta > 0$ the PACF **alternates** in sign while shrinking; with $\theta < 0$ it stays negative and shrinks. Either way it **tails off**. (The ACF of all three is a single spike at lag 1.)

:::try MA(1) with $\theta = 0.6$. Find $\alpha_1$, $\alpha_2$, $\alpha_3$.
:::ans
**Step 1.** $k = 1$: $-\frac{(-0.6)(0.64)}{1 - 0.6^4} = \frac{0.384}{0.8704} = 0.441$ (equals $\rho_1 = \frac{0.6}{1.36}$ ✓).

**Step 2.** $k = 2$: $-\frac{(0.36)(0.64)}{1 - 0.6^6} = -\frac{0.2304}{0.9533} = -0.242$.

**Step 3.** $k = 3$: $-\frac{(-0.216)(0.64)}{1 - 0.6^8} = \frac{0.1382}{0.9832} = 0.141$. The signs alternate and the size shrinks: the PACF decays, it does not cut off.
:::
:::

## The Identification Table

| Process | ACF | PACF |
|---|---|---|
| White noise | all ≈ 0 | all ≈ 0 |
| AR($p$) | tails off (geometric, or damped wave) | **cuts off after lag $p$** |
| MA($q$) | **cuts off after lag $q$** | tails off |
| ARMA($p, q$) | tails off | tails off |

**Memory aid:** AR is read from the PACF, MA from the ACF; the two are mirror images. "Cuts off" means the later sample values stay inside $\pm 1.96/\sqrt n$. When both tail off, the model is mixed and you choose $p, q$ with AIC/BIC ([Choosing p and q](/07_1_information_criteria)).

The mirror image, drawn for an AR(1) with $\phi = 0.7$ and an MA(1) with $\theta = 0.5$:

<<SVG:acf_pacf_signatures>>

### Worked: identify the model (slides, n = 200, band ±0.139)

| Case | sample ACF, lags 1–5 | sample PACF, lags 1–5 | Verdict |
|---|---|---|---|
| A | 0.70, 0.50, 0.35, 0.25, 0.17 | 0.70, 0.02, −0.05, 0.04, −0.01 | ACF decays like $0.7^k$, PACF cuts at 1: **AR(1)**, $\hat\phi \approx 0.70$ |
| B | 0.45, 0.03, −0.02, 0.04, 0.01 | 0.45, −0.20, 0.10, −0.08, 0.05 | ACF cuts at 1, PACF decays and alternates: **MA(1)**, $\hat\theta = 0.627$ |
| C | 0.60, 0.15, −0.10, −0.20, −0.15 | 0.60, −0.35, 0.10, 0.03, −0.05 | ACF damped wave, PACF cuts at 2: **AR(2)**, $\hat\phi_2 \approx -0.35$, $\hat\phi_1 \approx 0.60(1.35) = 0.81$ |

For B, $\hat\theta$ is the invertible root of $\frac{\theta}{1+\theta^2} = 0.45$ (see [MA processes](/03_2_ma_processes)). For C, $\hat\phi_1 = r_1(1 - \hat\phi_2)$ is the $\phi_{21}$ formula above.

## The Proof Is What You Just Did

"Show that the PACF of an AR(1) cuts off after lag 1." Write:

1. Define $\alpha_k$ as the last coefficient $\phi_{kk}$ of the best linear AR($k$) predictor, so $\alpha_1 = \rho_1$, $\alpha_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2}$.
2. For an AR(1), $\rho_k = \phi^k$ (multiply by $Y_{t-k}$ and take expectations).
3. Substitute: $\alpha_1 = \phi$, $\alpha_2 = \frac{\phi^2 - \phi^2}{1 - \phi^2} = 0$, and similarly $\alpha_3 = 0$.
4. Reason: $Y_t$ depends on $Y_{t-2}$ **only through $Y_{t-1}$**, so once $Y_{t-1}$ is in the regression, older lags add nothing.

:::key
- PACF $\alpha_k$ = correlation of $Y_t$ and $Y_{t-k}$ with the in-between values removed = last coefficient of an AR($k$) fit.
- $\alpha_1 = \rho_1$; $\alpha_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2}$ (the excess of $\rho_2$ over the middle-man's $\rho_1^2$).
- AR($p$): PACF cuts off after $p$, with $\alpha_p = \phi_p$. MA($q$): ACF cuts off after $q$, PACF tails off.
- MA(1) PACF alternates in sign when $\theta > 0$, stays negative when $\theta < 0$.
- Both tail off → ARMA; choose orders with AIC/BIC ([lesson 7.1](/07_1_information_criteria)).
:::

:::mistakes
- Thinking the AR(1) **ACF** cuts off after lag 1. The ACF decays as $\phi^k$; it is the **PACF** that cuts off.
- Reading the MA order from the PACF, or the AR order from the ACF. It is the other way round.
- Writing $\alpha_2 = \rho_2$. Only $\alpha_1 = \rho_1$; from lag 2 on the middle-man must be removed.
- Using $\phi_{21} = \rho_1$ in the $\alpha_3$ formula. It is $\phi_{21} = \rho_1(1 - \phi_{22})$.
- Calling a single PACF bar just outside the band at lag 4 "proof" of an AR(4). Judge the pattern.
:::

:::exam
- "Define the PACF. Explain why $\alpha_1 = \rho_1$ but $\alpha_2 \ne \rho_2$ in general." (slides)
- "Given $\rho_1 = 0.8$, $\rho_2 = 0.5$, $\rho_3 = 0.3$, compute the PACF up to lag 3."
- "Show that the PACF of an AR(1) cuts off after lag 1" and "why does the PACF of an MA decay?"
- "Explain how the ACF and PACF are used to identify $p$ and $q$" (part of the BIT Mesra 2025 Box–Jenkins question): the identification table plus one worked case.
:::

:::def
The **partial autocorrelation function** at lag $k$, $\alpha_k = \phi_{kk}$, is the correlation between $Y_t$ and $Y_{t-k}$ after removing the linear dependence on $Y_{t-1}, \dots, Y_{t-k+1}$; equivalently, the coefficient of $Y_{t-k}$ in the best linear predictor of $Y_t$ from $Y_{t-1}, \dots, Y_{t-k}$. In particular $\alpha_1 = \rho_1$ and $\alpha_2 = \frac{\rho_2 - \rho_1^2}{1 - \rho_1^2}$. For an AR($p$), $\alpha_k = 0$ for all $k > p$.
:::

## Quick Check

:::q Q1 · $\rho_1 = 0.6$ and $\rho_2 = 0.2$. Find $\alpha_2$. Is a pure AR(1) plausible?
:::ans
**Step 1. Formula:** $\alpha_2 = \dfrac{\rho_2 - \rho_1^2}{1 - \rho_1^2}$.

**Step 2. Substitute:** $\rho_1^2 = 0.36$, so
$$\alpha_2 = \frac{0.2 - 0.36}{1 - 0.36} = \frac{-0.16}{0.64} = -0.25.$$

**Step 3. Compare with AR(1).** An AR(1) has $\rho_2 = \rho_1^2 = 0.36$ and therefore $\alpha_2 = 0$. Here $\rho_2 = 0.2$ is below $0.36$, so the direct lag-2 link is negative, not zero.

**Answer:** $\boxed{\alpha_2 = -0.25}$. A pure AR(1) is **not** supported; an AR(2) is suggested.
:::
:::

:::q Q2 · $\rho_1 = 0.5$, $\rho_2 = 0.4$, $\rho_3 = 0.3$. Find $\alpha_1, \alpha_2, \alpha_3$.
:::ans
**Step 1.** $\alpha_1 = \rho_1 = 0.5$.

**Step 2.** $\alpha_2 = \dfrac{0.4 - 0.25}{1 - 0.25} = \dfrac{0.15}{0.75} = 0.2$.

**Step 3. Helper:** $\phi_{21} = \rho_1(1 - \alpha_2) = 0.5(1 - 0.2) = 0.4$, and $\phi_{22} = 0.2$.

**Step 4. Lag 3:**
$$\alpha_3 = \frac{\rho_3 - \phi_{21}\rho_2 - \phi_{22}\rho_1}{1 - \phi_{21}\rho_1 - \phi_{22}\rho_2} = \frac{0.3 - 0.4(0.4) - 0.2(0.5)}{1 - 0.4(0.5) - 0.2(0.4)} = \frac{0.3 - 0.16 - 0.1}{1 - 0.2 - 0.08} = \frac{0.04}{0.72} = 0.056.$$

**Answer:** $\boxed{\alpha_1 = 0.5,\; \alpha_2 = 0.2,\; \alpha_3 = 0.056}$.
:::
:::

:::q Q3 · MA(1) with $\theta = -0.4$. Find $\rho_1$ and $\alpha_2$, and describe the PACF.
:::ans
**Step 1. $\rho_1$:** $\dfrac{\theta}{1 + \theta^2} = \dfrac{-0.4}{1 + 0.16} = \dfrac{-0.4}{1.16} = -0.345$.

**Step 2. $\rho_2$:** an MA(1) shares no shock at lag 2, so $\rho_2 = 0$.

**Step 3. $\alpha_2$:** $\rho_1^2 = 0.119$, so
$$\alpha_2 = \frac{0 - 0.119}{1 - 0.119} = \frac{-0.119}{0.881} = -0.135.$$

**Step 4. Describe.** The closed form continues $-0.054, -0.022, \dots$: all negative (because $\theta < 0$), shrinking towards zero but never cutting off.

**Answer:** $\boxed{\rho_1 = -0.345,\; \alpha_2 = -0.135}$. The PACF **tails off** (all negative), while the ACF is a single negative spike at lag 1: the MA(1) signature.
:::
:::

:::q Q4 · $n = 100$. Sample ACF: $0.55, 0.30, 0.17, 0.09$. Sample PACF: $0.55, 0.02, -0.05, 0.03$. Identify the model and give a rough parameter.
:::ans
**Step 1. Band:** $\pm\frac{1.96}{\sqrt{100}} = \pm 0.196$.

**Step 2. PACF:** only lag 1 ($0.55$) is outside the band: it **cuts off after lag 1**.

**Step 3. ACF:** it **decays** like $0.55^k$: $0.55^2 = 0.30$, $0.55^3 = 0.17$, $0.55^4 = 0.09$ ✓.

**Step 4.** ACF tails off, PACF cuts off after 1: an **AR(1)** with $\phi \approx r_1 = 0.55$.
:::
:::
