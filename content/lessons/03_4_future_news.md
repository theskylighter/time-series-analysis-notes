**A value built only from the past cannot be correlated with news that has not happened yet.** This "future-news rule", together with its partner $E(e_{t-j}Y_t) = \sigma^2 \times (\text{weight of } e_{t-j} \text{ in } Y_t)$, is the justification behind almost every zero in every proof in this course.

*You need:* [0.4 White Noise and Sums of Shocks](/00_4_white_noise): $E(e_t) = 0$, $E(e_t^2) = \sigma^2$, $E(e_te_s) = 0$ for $t \neq s$.

## The Problem: Where Do the Zeros Come From?

Read any "show that" solution in this course and you will see lines like

$$E(e_t\,Y_{t-1}) = 0, \qquad E(e_t\,Y_t) = \sigma^2, \qquad E(e_{t-1}\,Y_t) = (\phi + \theta)\sigma^2.$$

Students copy these without knowing why one is zero and another is not. That causes three problems:

- You can't tell which cross terms vanish, so you either keep too many or drop ones that matter.
- You lose the marks that are given for *saying why* a term is zero.
- You get the ARMA proofs wrong, because there $E(e_{t-1}Y_t)$ is **not** $\sigma^2$ (the old practice set made exactly this error).

Every later derivation (AR(1) in lesson 3.6, AR(2) in 4.2, ARMA in 4.3, forecasting in 8.1) stands on this one fact.

## The Idea: News That Arrives at Time t

From [lesson 0.4](/00_4_white_noise), think of $e_t$ as **the news that arrives at time $t$**: unbiased ($E(e_t) = 0$), of fixed size ($\text{Var}(e_t) = \sigma^2$), and unrelated to the news on any other day ($E(e_te_s) = 0$ for $s \neq t$). The slides also write it $Z_t$, $a_t$ or $\varepsilon_t$; it is the same thing.

Every process in this course is a weighted sum of current and past news:

$$Y_t = \psi_0 e_t + \psi_1 e_{t-1} + \psi_2 e_{t-2} + \cdots$$

The weight $\psi_j$ says how much of the news from $j$ steps ago is still inside today's value. Here is what that looks like for an AR(1):

<<SVG:future_news_timeline>>

:::analogy
A die rolled once a day. Your **bank balance** is built from all past deposits and withdrawals. Today's roll cannot be correlated with your balance as of last night, because the balance was settled before today's roll happened. But your balance *tonight* includes today's roll, so it is correlated with it.
:::

## The Two Rules

**Rule 1: the future-news rule.** If $Y_{t-1}$ is built from $e_{t-1}, e_{t-2}, \dots$ only, then each piece of it is uncorrelated with $e_t$:

:::formula future-news | Future-news rule
$$\text{Cov}(Y_{t-1}, e_t) = E(Y_{t-1}e_t) = 0.$$

*Derive it:* $Y_{t-1}$ is built only from shocks up to time $t-1$, and white noise is uncorrelated across time.
:::

**Rule 2: how much of an old shock is in today.** If $Y_t = \sum_i \psi_i e_{t-i}$, then

:::try $Y_t = 0.5Y_{t-1} + e_t$. Which are zero: $E(Y_{t-1}e_t)$, $E(Y_te_t)$, $E(Y_{t-2}e_{t-1})$, $E(Y_te_{t+1})$?
:::ans
**Step 1.** $E(Y_{t-1}e_t) = 0$: $e_t$ is future news for $Y_{t-1}$.

**Step 2.** $E(Y_{t-2}e_{t-1}) = 0$ and $E(Y_te_{t+1}) = 0$: the same rule, one step shifted.

**Step 3.** $E(Y_te_t) \neq 0$: $Y_t$ contains $e_t$ with weight 1, so it equals $\sigma^2$.
:::
:::

:::formula shock-overlap | How much of an old shock is in today
$$E(e_{t-j}\,Y_t) = \psi_j\,\sigma^2.$$

*Derive it:* write $Y_t = \sum \psi_i e_{t-i}$; only the $i = j$ term survives the expectation.
:::

**Derivation of Rule 2, step by step.**

$$\begin{aligned} E(e_{t-j}Y_t) &= E\big(e_{t-j}(\psi_0e_t + \psi_1e_{t-1} + \cdots + \psi_je_{t-j} + \cdots)\big) && \text{substitute } Y_t \\ &= \psi_0E(e_{t-j}e_t) + \psi_1E(e_{t-j}e_{t-1}) + \cdots + \psi_jE(e_{t-j}^2) + \cdots && \text{expectation of a sum} \\ &= 0 + 0 + \cdots + \psi_j\sigma^2 + 0 + \cdots && E(e_se_u) = 0 \text{ unless } s = u \\ &= \psi_j\sigma^2 \end{aligned}$$

In words: **$E(\text{shock} \times Y_t) = \sigma^2 \times$ the weight of that shock in $Y_t$.** Rule 1 is the special case of a shock whose weight is 0 because it arrives later.

:::try $Y_t = 0.5Y_{t-1} + e_t$ with $\sigma^2 = 2$, so $\psi_j = 0.5^j$. Find $E(e_tY_t)$, $E(e_{t-2}Y_t)$ and $E(e_{t+1}Y_t)$.
:::ans
**Step 1.** $E(e_tY_t) = \psi_0\sigma^2 = 1 \times 2 = 2$.

**Step 2.** $E(e_{t-2}Y_t) = \psi_2\sigma^2 = 0.25 \times 2 = 0.5$.

**Step 3.** $E(e_{t+1}Y_t) = 0$: a future shock is not inside $Y_t$ at all.
:::
:::

## Discover It with Small Numbers

Let the news be a fair coin: $e_t = +1$ or $-1$, each with probability $\frac12$. So $\sigma^2 = 1$. Take the MA(1)

$$Y_t = e_t + 0.5e_{t-1},$$

which has weight 1 on $e_t$, 0.5 on $e_{t-1}$ and 0 on the future shock $e_{t+1}$. Three coins matter, so there are 8 equally likely outcomes:

| $e_{t-1}$ | $e_t$ | $e_{t+1}$ | $Y_t = e_t + 0.5e_{t-1}$ | $e_tY_t$ | $e_{t-1}Y_t$ | $e_{t+1}Y_t$ |
|---|---|---|---|---|---|---|
| $-1$ | $-1$ | $-1$ | $-1.5$ | 1.5 | 1.5 | 1.5 |
| $-1$ | $-1$ | $+1$ | $-1.5$ | 1.5 | 1.5 | $-1.5$ |
| $-1$ | $+1$ | $-1$ | $0.5$ | 0.5 | $-0.5$ | $-0.5$ |
| $-1$ | $+1$ | $+1$ | $0.5$ | 0.5 | $-0.5$ | 0.5 |
| $+1$ | $-1$ | $-1$ | $-0.5$ | 0.5 | $-0.5$ | 0.5 |
| $+1$ | $-1$ | $+1$ | $-0.5$ | 0.5 | $-0.5$ | $-0.5$ |
| $+1$ | $+1$ | $-1$ | $1.5$ | 1.5 | 1.5 | $-1.5$ |
| $+1$ | $+1$ | $+1$ | $1.5$ | 1.5 | 1.5 | 1.5 |
| **sum** | | | | **8** | **4** | **0** |
| **÷ 8** | | | | **1** | **0.5** | **0** |

Each average is exactly $\sigma^2 \times$ the weight: $1 \times 1$, $1 \times 0.5$, $1 \times 0$. The future shock $e_{t+1}$ gives 0 because, for every row, the row with the opposite $e_{t+1}$ cancels it.

The algebra says the same in one line. For example

$$E(e_{t-1}Y_t) = E(e_{t-1}e_t) + 0.5\,E(e_{t-1}^2) = 0 + 0.5 \times 1 = 0.5.$$

## Using It: Three Patterns You Will See Again

**1. AR(1), $Y_t = \phi Y_{t-1} + e_t$.**

*Step 1. What is $Y_{t-1}$ built from?* Apply the model one step earlier: $Y_{t-1} = \phi Y_{t-2} + e_{t-1}$, and $Y_{t-2} = \phi Y_{t-3} + e_{t-2}$, and so on. Substituting back gives (see [Unrolling Recursions](/03_3_unrolling) for the details)

$$Y_t = e_t + \phi e_{t-1} + \phi^2 e_{t-2} + \cdots, \qquad Y_{t-1} = e_{t-1} + \phi e_{t-2} + \cdots$$

*Step 2. Read off the weights and apply the rules:*

| Expectation | Weight of that shock | Value |
|---|---|---|
| $E(e_tY_{t-1})$ | $e_t$ is not in $Y_{t-1}$ | $0$ |
| $E(e_tY_t)$ | 1 | $\sigma^2$ |
| $E(e_{t-1}Y_t)$ | $\phi$ | $\phi\sigma^2$ |
| $E(e_{t-j}Y_t)$ | $\phi^j$ | $\phi^j\sigma^2$ |

You can also get $E(e_tY_t)$ without unrolling. Multiply the model by $e_t$ and take expectations:

$$E(e_tY_t) = \phi\,E(e_tY_{t-1}) + E(e_t^2) = \phi \times 0 + \sigma^2 = \sigma^2.$$

**2. The variance of "past + news".** For $Y_t = \phi Y_{t-1} + e_t$:

$$\begin{aligned} \text{Var}(Y_t) &= \text{Var}(\phi Y_{t-1}) + \text{Var}(e_t) + 2\,\text{Cov}(\phi Y_{t-1}, e_t) && \text{variance of a sum} \\ &= \phi^2\,\text{Var}(Y_{t-1}) + \sigma^2 + 2\phi \times 0 && \text{Rule 1: } \text{Cov}(Y_{t-1}, e_t) = 0 \end{aligned}$$

The cross term vanishes by the future-news rule. This one line is how the AR(1) variance is found in [Three Shortcuts](/03_5_mean_variance_tricks).

**3. ARMA(1,1), $Y_t = \phi Y_{t-1} + e_t + \theta e_{t-1}$.** This is an AR(1) with an MA(1) term added: yesterday's value *and* yesterday's shock both feed today. [Lesson 4.3](/04_3_arma_weights) studies it in full; its proofs need $E(e_{t-1}Y_t)$, so we find that here.

*Step 1. Substitute the model:*

$$E(e_{t-1}Y_t) = E\big(e_{t-1}(\phi Y_{t-1} + e_t + \theta e_{t-1})\big).$$

*Step 2. Split into three expectations:*

$$= \phi\,E(e_{t-1}Y_{t-1}) + E(e_{t-1}e_t) + \theta\,E(e_{t-1}^2).$$

*Step 3. Evaluate each one:*

- $E(e_{t-1}Y_{t-1}) = \sigma^2$: this is "$E(e_tY_t) = \sigma^2$" one step earlier ($Y_{t-1}$ contains $e_{t-1}$ with weight 1).
- $E(e_{t-1}e_t) = 0$: different times.
- $E(e_{t-1}^2) = \sigma^2$.

*Step 4. Add:*

$$E(e_{t-1}Y_t) = \phi\sigma^2 + 0 + \theta\sigma^2 = (\phi + \theta)\sigma^2.$$

So it is **not** $\sigma^2$ and not $\theta\sigma^2$. The shock $e_{t-1}$ reaches $Y_t$ by two roads: directly (weight $\theta$) and through $Y_{t-1}$ (weight $\phi$). Its total weight $\psi_1 = \phi + \theta$ is exactly what Rule 2 predicts.

## White Noise Versus i.i.d. Noise

White noise only requires *uncorrelated* shocks. The slides often write it as an i.i.d. sequence (independent and identically distributed), which is stronger. If the shocks are also normal, $e_t \sim N(0, \sigma^2)$ i.i.d., it is **Gaussian white noise**, and then uncorrelated and independent coincide.

Uncorrelated does not mean independent: $Y_t = e_t e_{t-1}$ (with i.i.d. $e_t$) is white noise, yet $Y_t$ and $Y_{t+1}$ share $e_t$ (worked out in full in [lesson 0.4, Q3](/00_4_white_noise)). Knowing $|Y_t|$ is large tells you $|e_t|$ was probably large, which makes $|Y_{t+1}|$ likely to be large too.

## How to Write It in the Exam

Every time a cross term with a shock vanishes, write one sentence of justification. Examiners give the marks for that sentence.

1. **State** the assumption: "$e_t \sim WN(0, \sigma^2)$, so $E(e_te_s) = 0$ for $s \ne t$."
2. **Name** what each value is built from: "$Y_{t-h}$ depends only on $e_{t-h}, e_{t-h-1}, \dots$"
3. **Conclude**: "which are uncorrelated with $e_t$, so $E(e_tY_{t-h}) = 0$ for $h \ge 1$."
4. When the shock **is** inside the value, find its weight: "$Y_t$ contains $e_t$ with weight 1, so $E(e_tY_t) = \sigma^2$."

:::key
- Future-news rule: a value built from the past is uncorrelated with present and future shocks.
- $E(e_{t-j}Y_t) = \psi_j\sigma^2$: $\sigma^2$ times that shock's weight in $Y_t$.
- For AR(1): $E(e_tY_t) = \sigma^2$, $E(e_tY_{t-1}) = 0$, $E(e_{t-j}Y_t) = \phi^j\sigma^2$.
- For ARMA(1,1): $E(e_{t-1}Y_t) = (\phi + \theta)\sigma^2$, because $e_{t-1}$ reaches $Y_t$ two ways.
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
A process $\{e_t\}$ is **white noise**, $e_t \sim WN(0, \sigma^2)$, if $E(e_t) = 0$, $\text{Var}(e_t) = \sigma^2$ for all $t$ and $\text{Cov}(e_s, e_t) = 0$ for all $s \ne t$. For a causal process $Y_t = \sum_{j \ge 0}\psi_je_{t-j}$, $E(e_{t-j}Y_t) = \psi_j\sigma^2$ for $j \ge 0$ and $E(e_{t+j}Y_t) = 0$ for $j \ge 1$.
:::

## Quick Check

:::q Q1 · For $Y_t = e_t - 1.3e_{t-1} + 0.4e_{t-2}$, find $E(e_tY_t)$, $E(e_{t-2}Y_t)$ and $E(e_{t+1}Y_t)$.
:::ans
**Step 1. Read off the weights:** $e_t$ has weight 1, $e_{t-1}$ has $-1.3$, $e_{t-2}$ has $0.4$, and $e_{t+1}$ does not appear (weight 0).

**Step 2. $E(e_tY_t)$**, expanded so you can see which terms survive:
$$E(e_tY_t) = E(e_t^2) - 1.3E(e_te_{t-1}) + 0.4E(e_te_{t-2}) = \sigma^2 - 0 + 0 = \sigma^2.$$

**Step 3. $E(e_{t-2}Y_t)$:**
$$E(e_{t-2}Y_t) = E(e_{t-2}e_t) - 1.3E(e_{t-2}e_{t-1}) + 0.4E(e_{t-2}^2) = 0 - 0 + 0.4\sigma^2 = 0.4\sigma^2.$$

**Step 4. $E(e_{t+1}Y_t)$:** every product pairs $e_{t+1}$ with an earlier shock, so every term is 0 (future news).

**Answer:** $\boxed{\sigma^2,\; 0.4\sigma^2,\; 0}$.
:::
:::

:::q Q2 · AR(1), $Y_t = 0.6Y_{t-1} + e_t$ with $\sigma^2 = 2$. Find $E(e_{t-2}Y_t)$.
:::ans
**Step 1. Unroll two steps** to see where $e_{t-2}$ sits:
$$\begin{aligned} Y_t &= 0.6Y_{t-1} + e_t \\ &= 0.6(0.6Y_{t-2} + e_{t-1}) + e_t = 0.36Y_{t-2} + 0.6e_{t-1} + e_t \\ &= 0.36(0.6Y_{t-3} + e_{t-2}) + 0.6e_{t-1} + e_t = 0.216Y_{t-3} + 0.36e_{t-2} + 0.6e_{t-1} + e_t \end{aligned}$$

**Step 2. Multiply by $e_{t-2}$ and take expectations:**
$$E(e_{t-2}Y_t) = 0.216E(e_{t-2}Y_{t-3}) + 0.36E(e_{t-2}^2) + 0.6E(e_{t-2}e_{t-1}) + E(e_{t-2}e_t)$$

**Step 3. Evaluate each term:**
- $E(e_{t-2}Y_{t-3}) = 0$: $Y_{t-3}$ is built from shocks up to $t-3$, before $e_{t-2}$ (future-news rule).
- $E(e_{t-2}^2) = \sigma^2 = 2$.
- The last two are different times: 0.

**Step 4.** $E(e_{t-2}Y_t) = 0 + 0.36 \times 2 + 0 + 0 = 0.72$.

**Answer:** $\boxed{0.72}$, which is $\phi^2\sigma^2 = 0.36 \times 2$.
:::
:::

:::q Q3 · $Y_t = 0.5Y_{t-1} + e_t + 0.3e_{t-1}$. Why is $E(e_{t-1}Y_t)$ not $0.3\sigma^2$?
:::ans
**Step 1. Substitute and split:**
$$E(e_{t-1}Y_t) = 0.5\,E(e_{t-1}Y_{t-1}) + E(e_{t-1}e_t) + 0.3\,E(e_{t-1}^2).$$

**Step 2. Evaluate:**
- $E(e_{t-1}Y_{t-1}) = \sigma^2$, because $Y_{t-1}$ contains $e_{t-1}$ with weight 1 (from $Y_{t-1} = 0.5Y_{t-2} + e_{t-1} + 0.3e_{t-2}$).
- $E(e_{t-1}e_t) = 0$ (different times).
- $E(e_{t-1}^2) = \sigma^2$.

**Step 3. Add:** $E(e_{t-1}Y_t) = 0.5\sigma^2 + 0 + 0.3\sigma^2 = 0.8\sigma^2$.

**Answer:** $\boxed{0.8\sigma^2}$. Writing $0.3\sigma^2$ forgets that $e_{t-1}$ also reaches $Y_t$ through $Y_{t-1}$. Its total weight is $\phi + \theta = 0.5 + 0.3 = 0.8$.
:::
:::
