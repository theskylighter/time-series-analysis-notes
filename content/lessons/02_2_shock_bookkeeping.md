**Two values of a series are related only through the shocks they both contain. List the shocks, find the shared ones, multiply their coefficients, and you have the covariance.** This one move computes the ACF of every MA model, the seasonal airline model, and vector MA models later in the course.

## The Problem: "Show that the ACF is…"

A typical midsem question:

> Show that the ACF of $X_t = Z_t + 0.7Z_{t-1} - 0.2Z_{t-2}$ is $\rho(1) = 0.37$, $\rho(2) = -0.13$, and $0$ for higher lags.

Most students start expanding $\text{Cov}(Z_t + 0.7Z_{t-1} - 0.2Z_{t-2},\; Z_{t-1} + 0.7Z_{t-2} - 0.2Z_{t-3})$ into nine terms, lose a sign, and run out of time. What's wrong with that approach?

- It hides the structure: eight of the nine terms are zero, and you only find that out after writing them.
- It doesn't scale: an MA(3) gives sixteen terms, the airline model even more.
- It gives no intuition for *why* MA models have an ACF that cuts off.

## The Idea: Only Shared Shocks Matter

Write each value of the series as a **shopping list of shocks**, each with a coefficient. Shocks from different times are uncorrelated (that is what white noise means), so when you compute a covariance, every pair of *different* shocks contributes zero. Only a shock that appears in **both** lists survives, and it contributes $\sigma^2$ times the product of its two coefficients.

:::formula shared-shocks | Covariance of two shock lists
$$\text{Cov}(\text{list A},\ \text{list B}) = \sigma^2 \sum_{\text{shared shocks}} (\text{coef in A})\times(\text{coef in B})$$

*Derive it:* multiply the lists out. Every cross term with two different shocks has expectation 0; each shared shock gives $\sigma^2$ times its two coefficients.
:::

The variance is the special case where both lists are the same: $\text{Var} = \sigma^2 \times \sum (\text{coef})^2$.

:::analogy
Two friends' moods today. Friend A's mood depends on today's news and yesterday's news; friend B's mood depends on yesterday's news and the day before's. The only reason their moods move together is **yesterday's news**, which both of them heard. News only one of them heard can't make them agree. Covariance counts exactly that shared news.
:::

## Discover It with Small Numbers

Take the MA(1) $Y_t = e_t + 0.5e_{t-1}$ and write the lists side by side:

| Value | $e_{t+1}$ | $e_t$ | $e_{t-1}$ |
|---|---|---|---|
| $Y_t$ | — | 1 | 0.5 |
| $Y_{t+1}$ | 1 | 0.5 | — |
| $Y_{t+2}$ | (only $e_{t+2}$, $e_{t+1}$) | — | — |

Read off the answers:

1. **Variance.** $Y_t$ with itself: $\gamma(0) = \sigma^2(1^2 + 0.5^2) = 1.25\sigma^2$.
2. **Lag 1.** $Y_t$ and $Y_{t+1}$ share only $e_t$, with coefficients $1$ and $0.5$: $\gamma(1) = 0.5\sigma^2$.
3. **Lag 2.** $Y_t$ and $Y_{t+2}$ share **nothing**: $\gamma(2) = 0$.
4. **ACF.** $\rho(1) = 0.5/1.25 = 0.4$, and $\rho(k) = 0$ for $k \ge 2$.

Notice what just happened: the ACF **cut off** after lag 1 because the lists stopped overlapping. An MA($q$) is a list of $q+1$ consecutive shocks, so two values more than $q$ apart share nothing. That is the whole reason **the ACF of an MA($q$) cuts off after lag $q$**. You did not have to memorise it.

## The Shortcut: Slide and Multiply

For any MA with coefficient list $(\theta_0 = 1, \theta_1, \dots, \theta_q)$, sliding the list $k$ places against itself lines up exactly the shared shocks:

$$\gamma(k) = \sigma^2 \sum_{j} \theta_j \theta_{j+k}, \qquad \gamma(k) = 0 \text{ for } k > q$$

Now the midsem question takes three lines. The list is $(1,\ 0.7,\ -0.2)$:

| Lag | Overlapping pairs | $\gamma(k)/\sigma^2$ | $\rho(k)$ |
|---|---|---|---|
| 0 | $1^2 + 0.7^2 + 0.2^2$ | $1.53$ | $1$ |
| 1 | $(1)(0.7) + (0.7)(-0.2)$ | $0.56$ | $0.56/1.53 = 0.366$ |
| 2 | $(1)(-0.2)$ | $-0.2$ | $-0.2/1.53 = -0.131$ |
| 3 | none | $0$ | $0$ |

That matches $0.37$ and $-0.13$.

Step through the same calculation: the second row slides one place per lag, the shared shocks light up, and the ACF bars build on the right.

<<ANIM:ma_slide_multiply>>

## The Proof Is What You Just Did

When an exam says "show that", write the same steps with the reason for each:

1. $X_t = \sum_j \theta_j Z_{t-j}$ and $X_{t+k} = \sum_i \theta_i Z_{t+k-i}$.
2. By bilinearity, $\text{Cov}(X_t, X_{t+k}) = \sum_j \sum_i \theta_j\theta_i\,\text{Cov}(Z_{t-j}, Z_{t+k-i})$.
3. Since $Z$ is white noise, $\text{Cov}(Z_s, Z_u) = \sigma^2$ if $s = u$ and $0$ otherwise. So only the terms with $t - j = t + k - i$, that is $i = j + k$, survive.
4. Hence $\gamma(k) = \sigma^2 \sum_j \theta_j\theta_{j+k}$, which is zero once $k > q$ (no index overlaps).

Step 3 is where the marks are. Say *why* the cross terms vanish.

:::key
- Covariance comes only from shocks that appear in both values.
- Variance = $\sigma^2 \times$ (sum of squared coefficients).
- MA($q$) ACF cuts off after lag $q$ because the shock lists stop overlapping.
- "Slide and multiply" gives $\gamma(k) = \sigma^2\sum_j\theta_j\theta_{j+k}$.
:::

:::mistakes
- Writing $\rho(1) = \theta$ for an MA(1). It is $\theta/(1+\theta^2)$: you must divide by the variance, which includes the $1^2$ from today's shock.
- Forgetting the leading coefficient $\theta_0 = 1$ when sliding the list.
- Dropping a sign: with $-0.2$ in the list, the lag-2 term is negative.
- Using this move on AR models directly. An AR has infinitely many shocks; use [Multiply and Take Expectations](/02_3_multiply_and_expect) or unroll it first.
:::

:::exam
- "Show that the ACF of [an MA model] is …" (midsem Problem Sheet Q4, Q5): exactly this move.
- "Why does the ACF of an MA($q$) cut off after lag $q$?": no shared shocks beyond lag $q$.
- Later: the airline model, seasonal MA and vector MA questions use the same move.
:::

:::def
For an MA($q$) process $X_t = \sum_{j=0}^{q}\theta_j e_{t-j}$ with $\theta_0 = 1$ and $e_t \sim WN(0,\sigma^2)$, the autocovariance is $\gamma(k) = \sigma^2\sum_{j=0}^{q-k}\theta_j\theta_{j+k}$ for $0 \le k \le q$ and $\gamma(k) = 0$ for $k > q$, because values more than $q$ apart share no shocks.
:::

## Quick Check

:::q Q1 · Equal-weight MA (midsem Q5). Find $\rho(h)$ for $X_t = \frac{1}{m+1}\sum_{j=0}^{m} Z_{t-j}$.
:::ans
Every coefficient is $c = \frac{1}{m+1}$. Sliding a list of length $m+1$ by $h$ leaves $m+1-h$ overlapping places, each giving $c^2$. So $\gamma(h) = \sigma^2(m+1-h)c^2$ and $\gamma(0) = \sigma^2(m+1)c^2$, giving $\rho(h) = \frac{m+1-h}{m+1}$ for $0 \le h \le m$, and $0$ for $h > m$.
:::
:::

:::q Q2 · Over-differencing. Find $\rho(1)$ for $W_t = e_t - e_{t-1}$.
:::ans
List $(1, -1)$. $\gamma(0) = 2\sigma^2$; sliding by one gives the single overlap $(1)(-1)$, so $\gamma(1) = -\sigma^2$. Hence $\rho(1) = -\tfrac12$. This $-0.5$ is the fingerprint of differencing a series that was already stationary.
:::
:::

:::q Q3 · Can $\rho(1)$ of an MA(1) ever be 0.6?
:::ans
No. $\rho(1) = \frac{\theta}{1+\theta^2}$, and $(1-|\theta|)^2 \ge 0$ gives $1 + \theta^2 \ge 2|\theta|$, so $|\rho(1)| \le \tfrac12$. An observed lag-1 autocorrelation of 0.6 with nothing beyond it cannot come from an MA(1).
:::
:::
