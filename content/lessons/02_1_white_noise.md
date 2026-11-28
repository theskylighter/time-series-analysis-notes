**White noise is a stream of fresh, unpredictable surprises, and you only ever use three facts about it: it averages zero, it has a fixed size $\sigma^2$, and surprises at different times are uncorrelated.** From those follows one rule that powers nearly every proof in this course: *a value built only from the past cannot be correlated with news that has not happened yet.*

## The Problem: Where Do the Zeros Come From?

Read any "show that" solution in this course and you will see lines like

$$E(e_t\,Y_{t-1}) = 0, \qquad E(e_t\,Y_t) = \sigma^2, \qquad E(e_{t-1}\,Y_t) = (\phi + \theta)\sigma^2.$$

Students copy these without knowing why one is zero and another is not. That causes three problems:

- You can't tell which cross terms vanish, so you either keep too many or drop ones that matter.
- You lose the marks that are given for *saying why* a term is zero.
- You get the ARMA proofs wrong, because there $E(e_{t-1}Y_t)$ is **not** $\sigma^2$ (the old practice set made exactly this error).

This lesson is "Move 0" of the derivation toolkit: the facts every other move stands on.

## The Idea: News That Arrives at Time t

Think of $e_t$ as **the news that arrives at time $t$**. Each day's news is a fresh surprise. (The slides also write it $Z_t$, $a_t$ or $\varepsilon_t$; it is the same thing.)

| Fact | In words | In symbols |
|---|---|---|
| Surprises average zero | news is not biased up or down | $E(e_t) = 0$ |
| Every surprise has the same size | | $\text{Var}(e_t) = E(e_t^2) = \sigma^2$ |
| Different days' surprises are unrelated | today's news says nothing about tomorrow's | $\text{Cov}(e_s, e_t) = E(e_se_t) = 0$ for $s \ne t$ |

:::formula white-noise | White noise
$$E(e_t) = 0, \qquad \text{Var}(e_t) = \sigma^2, \qquad \text{Cov}(e_s, e_t) = 0 \ \ (s \ne t)$$

*Meaning:* news that is unbiased, the same size every day, and unrelated across days. Written $e_t \sim WN(0, \sigma^2)$.
:::

We write $e_t \sim WN(0, \sigma^2)$. Every process in this course (MA, AR, ARMA, random walk) is white noise passed through some filter: a weighted sum of current and past news.

:::analogy
A die rolled once a day. Yesterday's six does not make today's six more or less likely. Your **bank balance**, though, is built from all past deposits and withdrawals. Today's roll cannot be correlated with your balance as of last night, because the balance was settled before today's roll happened. But your balance *tonight* includes today's roll, so it is correlated with it.
:::

## The Future-News Rule

> **Anything built only from news up to time $t-1$ is uncorrelated with the news at time $t$ or later.**

If $Y_{t-1}$ is built from $e_{t-1}, e_{t-2}, \dots$, then every piece of it is uncorrelated with $e_t$, so

:::formula future-news | Future-news rule
$$\text{Cov}(Y_{t-1}, e_t) = 0.$$

*Derive it:* $Y_{t-1}$ is built only from shocks up to time $t-1$, and white noise is uncorrelated across time.
:::

But today's value *contains* today's news, so it is correlated with it. In general, if $Y_t = \psi_0 e_t + \psi_1 e_{t-1} + \psi_2 e_{t-2} + \cdots$, then

:::formula shock-overlap | How much of an old shock is in today
$$E(e_{t-j}\,Y_t) = \psi_j\,\sigma^2.$$

*Derive it:* write $Y_t = \sum \psi_i e_{t-i}$; only the $i = j$ term survives the expectation.
:::

In words: **the covariance of $Y_t$ with a shock equals $\sigma^2$ times that shock's coefficient in $Y_t$.** A future shock has coefficient 0, so it gives 0.

## Discover It with Small Numbers

Let the news be a fair coin: $e_t = +1$ or $-1$, each with probability $\frac12$. Then $E(e_t) = 0$, $\sigma^2 = E(e_t^2) = 1$, and different days are independent, so this is white noise. Take the MA(1)

$$Y_t = e_t + 0.5e_{t-1}.$$

Three coins matter ($e_{t-1}, e_t, e_{t+1}$), so there are 8 equally likely outcomes. Averaging the products over all 8:

| Product | Average over the 8 outcomes | Coefficient of that shock in $Y_t$ |
|---|---|---|
| $e_t\,Y_t$ | 1 | 1 |
| $e_{t-1}\,Y_t$ | 0.5 | 0.5 |
| $e_{t+1}\,Y_t$ | 0 | 0 (future news) |

Each average is exactly $\sigma^2$ times the coefficient. Why? Expand $e_{t-1}Y_t = e_{t-1}e_t + 0.5e_{t-1}^2$. The first part averages to 0 (different days), the second to $0.5 \times 1$. Only the matching shock survives. That is the whole rule.

## Using It: Three Patterns You Will See Again

**1. AR(1), $Y_t = \phi Y_{t-1} + e_t$.** $Y_{t-1}$ is built from $e_{t-1}, e_{t-2}, \dots$, so $E(e_tY_{t-1}) = 0$. Unrolled (see [Unrolling Recursions](/02_4_unrolling)), $Y_t = e_t + \phi e_{t-1} + \phi^2 e_{t-2} + \cdots$, so

$$E(e_tY_t) = \sigma^2, \qquad E(e_{t-1}Y_t) = \phi\sigma^2, \qquad E(e_{t-j}Y_t) = \phi^j\sigma^2.$$

**2. The variance of "past + news".** Because $Y_{t-1}$ and $e_t$ are uncorrelated, there is no cross term:

$$\text{Var}(\phi Y_{t-1} + e_t) = \phi^2\,\text{Var}(Y_{t-1}) + \sigma^2.$$

This one line is how the AR(1) variance is found in [Three Shortcuts](/02_5_mean_variance_tricks).

**3. ARMA(1,1), $Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$.** The helper you need is $E(e_{t-1}Y_t)$. Substitute the model and take each piece:

$$E(e_{t-1}Y_t) = \phi\,E(e_{t-1}Y_{t-1}) + E(e_{t-1}e_t) + \theta\,E(e_{t-1}^2) = \phi\sigma^2 + 0 + \theta\sigma^2.$$

So $E(e_{t-1}Y_t) = (\phi + \theta)\sigma^2$, not $\sigma^2$. In the first term, $Y_{t-1}$ contains $e_{t-1}$ with coefficient 1, so it gives $\sigma^2$. It is the $\psi_1 = \phi + \theta$ weight of the ARMA(1,1), exactly as the rule predicts.

## White Noise Versus i.i.d. Noise

White noise only requires *uncorrelated* shocks. The slides often write it as an i.i.d. sequence (independent and identically distributed), which is stronger. If the shocks are also normal, $e_t \sim N(0, \sigma^2)$ i.i.d., it is **Gaussian white noise**, and then uncorrelated and independent coincide.

The difference matters in one place: uncorrelated does not mean independent. $Y_t = e_t e_{t-1}$ (with i.i.d. $e_t$) has mean 0, constant variance $\sigma^4$, and zero autocovariances, so it is itself white noise. But $Y_t$ and $Y_{t+1}$ both contain $e_t$, so they are not independent: knowing $|Y_t|$ is large tells you $|e_t|$ was probably large, which makes $|Y_{t+1}|$ likely to be large too.

## How to Write It in the Exam

Every time a cross term with a shock vanishes, write one sentence of justification. Examiners give the marks for that sentence.

1. **State** the assumption: "$e_t \sim WN(0, \sigma^2)$, so $E(e_te_s) = 0$ for $s \ne t$."
2. **Name** what each value is built from: "$Y_{t-h}$ depends only on $e_{t-h}, e_{t-h-1}, \dots$"
3. **Conclude**: "which are uncorrelated with $e_t$, so $E(e_tY_{t-h}) = 0$ for $h \ge 1$."
4. When the shock **is** inside the value, find its coefficient: "$Y_t$ contains $e_t$ with coefficient 1, so $E(e_tY_t) = \sigma^2$."

:::key
- White noise: $E(e_t) = 0$, $\text{Var}(e_t) = \sigma^2$, $\text{Cov}(e_s, e_t) = 0$ for $s \ne t$.
- Future-news rule: a value built from the past is uncorrelated with present and future shocks.
- $E(e_{t-j}Y_t) = \psi_j\sigma^2$: $\sigma^2$ times that shock's coefficient in $Y_t$.
- For AR(1): $E(e_tY_t) = \sigma^2$, $E(e_tY_{t-1}) = 0$.
- For ARMA(1,1): $E(e_{t-1}Y_t) = (\phi + \theta)\sigma^2$.
- White noise is uncorrelated, not necessarily independent; Gaussian white noise is both.
:::

:::mistakes
- Writing $E(e_tY_{t-1}) = \sigma^2$. It is 0: $Y_{t-1}$ was settled before $e_t$ arrived.
- Writing $E(e_{t-1}Y_t) = \sigma^2$ in an ARMA proof. It is $\psi_1\sigma^2$, which is $(\phi + \theta)\sigma^2$ for ARMA(1,1). The old practice set's $\gamma_0 = \phi\gamma_1 + \sigma^2(1 + \theta)$ came from this mistake.
- Saying a shock is uncorrelated with a value that *contains* it. Check the timing first: is the shock older or newer than every shock in the value?
- Assuming white noise means independent. It means uncorrelated.
:::

:::exam
- This move never appears alone; it is the justification line inside every AR, ARMA, variance and forecasting proof.
- "Define white noise. Is it stationary?" Yes: mean 0, variance $\sigma^2$, $\gamma_k = 0$ for $k \ne 0$, none depend on $t$.
- "Is uncorrelated the same as independent?" Give $Y_t = e_te_{t-1}$.
:::

:::def
A process $\{e_t\}$ is **white noise**, $e_t \sim WN(0, \sigma^2)$, if $E(e_t) = 0$, $\text{Var}(e_t) = \sigma^2$ for all $t$ and $\text{Cov}(e_s, e_t) = 0$ for all $s \ne t$. If in addition the $e_t$ are i.i.d. $N(0, \sigma^2)$ it is Gaussian white noise. For a causal process $Y_t = \sum_{j \ge 0}\psi_je_{t-j}$, $E(e_{t-j}Y_t) = \psi_j\sigma^2$ for $j \ge 0$ and $E(e_{t+j}Y_t) = 0$ for $j \ge 1$.
:::

## Quick Check

:::q Q1 · For $Y_t = e_t - 1.3e_{t-1} + 0.4e_{t-2}$, find $E(e_tY_t)$, $E(e_{t-2}Y_t)$ and $E(e_{t+1}Y_t)$.
:::ans
Read off the coefficients: $E(e_tY_t) = \sigma^2$, $E(e_{t-2}Y_t) = 0.4\sigma^2$, $E(e_{t+1}Y_t) = 0$ (future news: $e_{t+1}$ is not in $Y_t$).
:::
:::

:::q Q2 · AR(1), $Y_t = 0.6Y_{t-1} + e_t$ with $\sigma^2 = 2$. Find $E(e_{t-2}Y_t)$.
:::ans
The coefficient of $e_{t-2}$ in the unrolled $Y_t = e_t + 0.6e_{t-1} + 0.36e_{t-2} + \cdots$ is $0.6^2 = 0.36$. So $E(e_{t-2}Y_t) = 0.36 \times 2 = 0.72$.
:::
:::

:::q Q3 · $Y_t = 0.5Y_{t-1} + e_t + 0.3e_{t-1}$. Why is $E(e_{t-1}Y_t)$ not $0.3\sigma^2$?
:::ans
Because $e_{t-1}$ also reaches $Y_t$ through $Y_{t-1}$: $E(e_{t-1}Y_t) = 0.5E(e_{t-1}Y_{t-1}) + 0 + 0.3\sigma^2 = 0.5\sigma^2 + 0.3\sigma^2 = 0.8\sigma^2$. The total coefficient of $e_{t-1}$ in $Y_t$ is $\phi + \theta = 0.8$.
:::
:::
