**When you study several series together, every number from the one-series world becomes a matrix: the variance $\sigma^2$ becomes a covariance matrix $\Sigma$, and the AR coefficient $\phi$ becomes a matrix $\Phi$ whose eigenvalues decide whether shocks die out.** This lesson gives you only the matrix tools the rest of the chapter needs, with a one-line proof for each.

*You need:* [0.3 Covariance](/00_3_covariance) (covariance of sums) and how to multiply two $2 \times 2$ matrices (row of the first times column of the second).

## The Problem: A Series That Looks Like Pure Noise

Take two independent white-noise series $X_t, e_t \sim WN(0,1)$ and build

$$Y_t = 0.8X_{t-1} + e_t.$$

Study $Y$ on its own. $Y_t$ and $Y_{t-1}$ contain completely different shocks ($X_{t-1}, e_t$ versus $X_{t-2}, e_{t-1}$), so by [shock bookkeeping](/03_1_shock_bookkeeping) their covariance is zero. $Y$ is white noise. Its own past is useless, the best forecast is its mean $0$, and the forecast error has variance

$$\text{Var}(Y_{t+1}) = 0.8^2(1) + 1 = 1.64.$$

Now let yourself look at $X$ too. At time $t$ you already know $X_t$, so forecast $\hat Y_{t+1} = 0.8X_t$. The only thing you miss is $e_{t+1}$, so the error variance is $1$.

The error variance fell from $1.64$ to $1$, a cut of $1 - 1/1.64 \approx 39\%$. A one-series analysis would never see it. What's missing from our toolkit?

- A way to store "how every series relates to every other series" in one object.
- Rules to compute variances of combinations like $0.5X_1 + 0.5X_2$ without expanding by hand.
- A way to tell whether a system of series that feed into each other is stable.

All three are matrix tools. If your linear algebra is rusty, the next section is all you need.

## Matrix Notation in Five Minutes

- A **vector** is a column of numbers: $X = \begin{pmatrix} X_1 \\ X_2 \end{pmatrix}$. In this chapter, capitals like $X_t$ and $Y_t$ usually stand for vectors.
- The **transpose** $X'$ turns a column into a row: $X' = (X_1,\ X_2)$. For a matrix, rows become columns.
- **Multiplying** a row by a column gives one number: $a'X = a_1X_1 + a_2X_2$. Multiplying a column by a row gives a whole matrix: $XX'$ has entry $(i,j)$ equal to $X_iX_j$.
- Order matters: $AB \ne BA$ in general, and $(AB)' = B'A'$ (the order flips when you transpose).
- The **identity** $I$ has 1s on the diagonal and 0s elsewhere; $IA = A$.
- For a $2\times 2$ matrix $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$: the **trace** is $\text{tr}A = a + d$, the **determinant** is $|A| = ad - bc$, and the **inverse** is $A^{-1} = \frac{1}{ad-bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ (swap the diagonal, negate the off-diagonal, divide by the determinant).

## The Covariance Matrix Σ

For a random vector $X$ with mean vector $\mu = E(X)$, the **covariance matrix** (also called the dispersion matrix) is

$$\Sigma = E\big[(X-\mu)(X-\mu)'\big].$$

Because $(X-\mu)(X-\mu)'$ has entry $(i,j)$ equal to $(X_i-\mu_i)(X_j-\mu_j)$, the entry $\sigma_{ij}$ of $\Sigma$ is $\text{Cov}(X_i, X_j)$. So **variances sit on the diagonal and covariances off it**:

$$\Sigma = \begin{pmatrix} \text{Var}(X_1) & \text{Cov}(X_1,X_2) \\ \text{Cov}(X_2,X_1) & \text{Var}(X_2) \end{pmatrix}.$$

:::analogy
Think of $\Sigma$ as a seating chart for a class. Each student's own seat (the diagonal) records how much they fidget alone. Each off-diagonal seat records how much two students fidget together. One table holds the whole room's behaviour, instead of a separate sheet per pair.
:::

### Four properties, each with a one-line proof

1. **Symmetric:** $\sigma_{ij} = \sigma_{ji}$, because $\text{Cov}(X_i,X_j) = \text{Cov}(X_j,X_i)$. So $\Sigma = \Sigma'$.
2. **Linear transformations:** for a constant matrix $A$ and vector $b$,

:::formula cov-linear | Covariance of a linear transform
$$\text{Cov}(AX + b) = A\Sigma A'.$$

*Derive it:* $AX + b - E(AX + b) = A(X - \mu)$; put it in $E[(\cdot)(\cdot)']$ and pull $A$ and $A'$ outside.
:::

*Proof.* The mean of $AX+b$ is $A\mu + b$, so the deviation is $AX + b - (A\mu + b) = A(X-\mu)$. Then $E\big[A(X-\mu)(X-\mu)'A'\big] = A\,E\big[(X-\mu)(X-\mu)'\big]A' = A\Sigma A'$. The constant $b$ vanishes because shifting does not change spread, and $A$ comes out of the expectation because it is not random.

3. **Variance of a combination:** take $A = a'$ (a single row). Then

:::try $\text{Cov}(X) = \Sigma = \begin{pmatrix} 4 & 1 \\ 1 & 2 \end{pmatrix}$. Find the covariance matrix of the sum and difference, $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
:::ans
**Step 1.** $A\Sigma = \begin{pmatrix} 4 + 1 & 1 + 2 \\ 4 - 1 & 1 - 2 \end{pmatrix} = \begin{pmatrix} 5 & 3 \\ 3 & -1 \end{pmatrix}$.

**Step 2.** $(A\Sigma)A'$: entry $(1,1) = 5 + 3 = 8$, $(1,2) = 5 - 3 = 2$, $(2,2) = 3 + 1 = 4$. So $A\Sigma A' = \begin{pmatrix} 8 & 2 \\ 2 & 4 \end{pmatrix}$.

**Step 3. Check with scalar rules:** $\text{Var}(X_1 + X_2) = 4 + 2 + 2(1) = 8$ ✓, $\text{Var}(X_1 - X_2) = 4 + 2 - 2 = 4$ ✓, $\text{Cov}(X_1 + X_2, X_1 - X_2) = 4 - 2 = 2$ ✓.
:::
:::

:::formula var-lincomb | Variance of a weighted sum a'X
$$\text{Var}(a'X) = a'\Sigma a = \sum_i\sum_j a_ia_j\sigma_{ij}.$$

*Derive it:* the one-row case $A = a'$; it is the covariance table weighted by $a_ia_j$.
:::

This is the matrix version of $\text{Var}(aX_1 + bX_2) = a^2\sigma_{11} + b^2\sigma_{22} + 2ab\sigma_{12}$.

4. **Positive semi-definite (PSD):** $a'\Sigma a \ge 0$ for every vector $a$. *Proof:* $a'\Sigma a = \text{Var}(a'X)$, and a variance cannot be negative. Consequences: every eigenvalue of $\Sigma$ is $\ge 0$ and $|\Sigma| \ge 0$.

The **correlation matrix** divides each entry by the two standard deviations: $\rho_{ij} = \frac{\sigma_{ij}}{\sqrt{\sigma_{ii}\sigma_{jj}}}$, written $R = D^{-1/2}\Sigma D^{-1/2}$ with $D = \text{diag}(\sigma_{11}, \dots, \sigma_{pp})$.

:::try Same $\Sigma$. Find $\text{Var}(2X_1 - X_2)$ with $a'\Sigma a$.
:::ans
**Step 1.** $a = (2, -1)'$. Weighted table: $a_1^2\sigma_{11} = 4 \times 4 = 16$, $a_2^2\sigma_{22} = 1 \times 2 = 2$.

**Step 2. Cross terms** (both off-diagonal cells): $2a_1a_2\sigma_{12} = 2(2)(-1)(1) = -4$.

**Step 3.** $\text{Var} = 16 + 2 - 4 = 14$.
:::
:::

### Discover it with small numbers

Let $\Sigma = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$ (the slides' Solved Example 6).

| Quantity | Working | Value |
|---|---|---|
| $\rho_{12}$ | $\frac{2}{\sqrt{5\times 2}}$ | $0.632$ |
| $\text{Var}(X_1 + X_2)$ | $5 + 2 + 2(2)$ | $11$ |
| $\text{Var}(X_1 - X_2)$ | $5 + 2 - 2(2)$ | $3$ |
| Portfolio $a = (0.5, 0.5)'$ | $0.25(5) + 0.25(2) + 2(0.25)(2)$ | $2.75$ |

**Which matrices can be covariance matrices?** Check symmetry, then PSD (for $2\times 2$: diagonal entries $\ge 0$ and determinant $\ge 0$).

- $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$: symmetric, but $|A| = 1 - 4 = -3 < 0$, so it has a negative eigenvalue. **No.**
- $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$: not symmetric. **No.**
- $\begin{pmatrix} 4 & -2 \\ -2 & 3 \end{pmatrix}$: symmetric, $4 > 0$, $|C| = 12 - 4 = 8 > 0$. **Yes.**

## Eigenvalues: Directions a Matrix Only Stretches

Most vectors get turned *and* stretched when you multiply them by a matrix $A$. An **eigenvector** $q$ is special: $A$ only stretches it, by a factor $\lambda$ (the **eigenvalue**):

$$Aq = \lambda q.$$

Rewrite as $(A - \lambda I)q = 0$. A non-zero $q$ can solve this only if $A - \lambda I$ is singular, that is $|A - \lambda I| = 0$. For a $2\times 2$ matrix:

:::formula eig-2x2 | Eigenvalues of a 2×2 matrix
$$|A - \lambda I| = (a-\lambda)(d-\lambda) - bc = \lambda^2 - (\text{tr}A)\lambda + |A|.$$

*Derive it:* $Aq = \lambda q$ has a nonzero $q$ only if $A - \lambda I$ is singular, so set its determinant to 0.
:::

So you only need the trace and the determinant. And because the quadratic factors as $(\lambda - \lambda_1)(\lambda-\lambda_2)$, matching coefficients gives two free checks: $\lambda_1 + \lambda_2 = \text{tr}A$ and $\lambda_1\lambda_2 = |A|$.

:::try Find the eigenvalues of $A = \begin{pmatrix} 0.6 & 0.2 \\ 0.2 & 0.6 \end{pmatrix}$. Would a VAR(1) with this $\Phi$ be stable?
:::ans
**Step 1.** Trace $= 1.2$, determinant $= 0.36 - 0.04 = 0.32$.

**Step 2.** $\lambda^2 - 1.2\lambda + 0.32 = 0$: $\lambda = \frac{1.2 \pm \sqrt{1.44 - 1.28}}{2} = \frac{1.2 \pm 0.4}{2}$, so $\lambda = 0.8$ or $0.4$.

**Step 3.** Both have $|\lambda| < 1$: **stable**. Check: $0.8 + 0.4 = 1.2$ = trace, $0.8 \times 0.4 = 0.32$ = determinant ✓.
:::
:::

### Worked example: a VAR coefficient matrix

$\Phi = \begin{pmatrix} 0.5 & 0.2 \\ 0.3 & 0.4 \end{pmatrix}$ (you will meet it again in [VAR](/10_4_var)).

1. $\text{tr}\Phi = 0.9$, $|\Phi| = 0.20 - 0.06 = 0.14$.
2. $\lambda^2 - 0.9\lambda + 0.14 = 0$ gives $\lambda_1 = 0.7$, $\lambda_2 = 0.2$. Check: $0.7 + 0.2 = 0.9$, $0.7 \times 0.2 = 0.14$.
3. Eigenvector for $0.7$: first row of $(\Phi - 0.7I)q = 0$ is $-0.2q_1 + 0.2q_2 = 0$, so $q_1 = (1, 1)'$.
4. Eigenvector for $0.2$: first row is $0.3q_1 + 0.2q_2 = 0$, so $q_2 = (2, -3)'$.

### Why powers become easy

Put the eigenvectors side by side as columns of $Q$ and the eigenvalues on the diagonal of $\Lambda$. Then $AQ = Q\Lambda$, so $A = Q\Lambda Q^{-1}$. Now square it:

:::formula mat-power | Matrix powers via eigenvalues
$$A^2 = Q\Lambda Q^{-1}\,Q\Lambda Q^{-1} = Q\Lambda^2Q^{-1}.$$

*Derive it:* $Q^{-1}Q = I$ cancels in the middle, so $A^m = Q\Lambda^mQ^{-1}$.
:::

The middle $Q^{-1}Q$ cancels to $I$. Repeating, $A^m = Q\Lambda^mQ^{-1}$, and $\Lambda^m$ just raises each diagonal entry to the power $m$.

For $\Phi$ above, $Q = \begin{pmatrix} 1 & 2 \\ 1 & -3 \end{pmatrix}$ and $Q^{-1} = \begin{pmatrix} 0.6 & 0.4 \\ 0.2 & -0.2 \end{pmatrix}$, which gives

$$\Phi^m = \begin{pmatrix} 0.6(0.7)^m + 0.4(0.2)^m & 0.4(0.7)^m - 0.4(0.2)^m \\ 0.6(0.7)^m - 0.6(0.2)^m & 0.4(0.7)^m + 0.6(0.2)^m \end{pmatrix}.$$

At $m = 2$ this gives $\begin{pmatrix} 0.31 & 0.18 \\ 0.27 & 0.22 \end{pmatrix}$, the same as multiplying $\Phi\Phi$ directly.

**Why a time-series student cares.** A VAR(1) $Y_t = \Phi Y_{t-1} + e_t$ iterates to $Y_{t+m} = \Phi^mY_t + \dots$, so a shock today is multiplied by $\Phi^m$ after $m$ periods. That dies out exactly when every $|\lambda_i| < 1$. The largest $|\lambda|$ sets the speed: here $(0.2)^m$ vanishes quickly and the decay follows $(0.7)^m$. This is the matrix version of "$|\phi| < 1$" from [AR(1)](/03_6_ar1_random_walk).

:::try For the same $A$, eigenvectors are $(1, 1)'$ for $0.8$ and $(1, -1)'$ for $0.4$. Find $A^2$ with $Q\Lambda^2Q^{-1}$ and check by multiplying directly.
:::ans
**Step 1.** $\Lambda^2 = \text{diag}(0.64, 0.16)$; with $Q = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, $Q^{-1} = \frac12 Q$.

**Step 2.** $Q\Lambda^2Q^{-1}$: diagonal entries $\frac{0.64 + 0.16}{2} = 0.40$, off-diagonal $\frac{0.64 - 0.16}{2} = 0.24$.

**Step 3. Directly:** $(1,1) = 0.36 + 0.04 = 0.40$, $(1,2) = 0.12 + 0.12 = 0.24$ ✓. So $A^2 = \begin{pmatrix} 0.40 & 0.24 \\ 0.24 & 0.40 \end{pmatrix}$.
:::
:::

## Symmetric Matrices and Principal Components

Covariance matrices are symmetric, and symmetric matrices have extra structure: **real eigenvalues and orthogonal eigenvectors**, so $Q^{-1} = Q'$ (no inverse needed once the eigenvectors have unit length).

### The proof is two lines

Take $Aq_1 = \lambda_1q_1$ and $Aq_2 = \lambda_2q_2$ with $\lambda_1 \ne \lambda_2$ and $A = A'$. Compute the number $q_2'Aq_1$ in two ways:

$$q_2'Aq_1 = \lambda_1\,q_2'q_1 \quad\text{and}\quad q_2'Aq_1 = (A'q_2)'q_1 = (Aq_2)'q_1 = \lambda_2\,q_2'q_1.$$

Subtract: $(\lambda_1 - \lambda_2)\,q_2'q_1 = 0$. Since $\lambda_1 \ne \lambda_2$, we get $q_2'q_1 = 0$: the eigenvectors are perpendicular. The step that needs symmetry is $A' = A$.

Contrast: $\Phi$ above is not symmetric, and $(1,1)\cdot(2,-3) = -1 \ne 0$, so its $Q^{-1}$ had to be computed by hand.

### Principal components: the direction of most variance

Back to $\Sigma = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$. Trace $7$, determinant $6$, so $\lambda^2 - 7\lambda + 6 = 0$ gives $\lambda = 6, 1$. The eigenvectors are $\frac{1}{\sqrt 5}(2, 1)'$ and $\frac{1}{\sqrt 5}(1, -2)'$, perpendicular as promised.

Because $\text{Var}(q'X) = q'\Sigma q = \lambda\,q'q = \lambda$ for a unit eigenvector, the combination $q_1'X$ has variance $6$, the **largest possible** for any unit-length weight vector, and $q_2'X$ has variance $1$, the smallest. The top eigenvector points along the direction in which the data spreads most. That is a **principal component**.

The lecture's real example: for daily returns of DAX, SMI, CAC and FTSE, the $4\times 4$ correlation matrix has eigenvalues $2.966, 0.429, 0.362, 0.243$. They add up to $4 = \text{tr}R$, and the top one carries $2.966/4 = 74.1\%$ of the total. Its eigenvector has nearly equal weights $(0.52, 0.49, 0.51, 0.48)$: one "European market factor" moves all four indices together.

:::key
- $\Sigma = E[(X-\mu)(X-\mu)']$: variances on the diagonal, covariances off it; symmetric and PSD.
- $\text{Cov}(AX + b) = A\Sigma A'$; special case $\text{Var}(a'X) = a'\Sigma a$.
- PSD because $a'\Sigma a$ is a variance, so eigenvalues $\ge 0$ and $|\Sigma| \ge 0$.
- $2\times 2$ eigenvalues: $\lambda^2 - (\text{tr}A)\lambda + |A| = 0$; check with sum = trace, product = determinant.
- $A^m = Q\Lambda^mQ^{-1}$. Shocks in a VAR(1) die out iff all $|\lambda_i| < 1$.
- Symmetric matrices have orthogonal eigenvectors; the top eigenvector of $\Sigma$ is the direction of maximum variance.
:::

:::mistakes
- Writing $\text{Cov}(AX) = A^2\Sigma$ or $A'\Sigma A$. The order is $A\Sigma A'$: $A$ on the left, its transpose on the right.
- Forgetting the factor 2 on the covariance term in $\text{Var}(X_1 + X_2) = \sigma_{11} + \sigma_{22} + 2\sigma_{12}$.
- Accepting a symmetric matrix as a covariance matrix without checking the determinant. $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ would give a negative variance for $X_1 - X_2$.
- Assuming eigenvectors are orthogonal for any matrix. Only symmetric matrices guarantee it.
- Thinking "all entries of $\Phi$ are below 1" means stable. Stability depends on the eigenvalues, not the entries.
:::

:::exam
- "Find the eigenvalues and eigenvectors of $A$; verify $|A|$ and $\text{tr}A$; write $A^m$ in closed form." (Slide practice Q1.)
- "Given $\Sigma$, find $\rho_{12}$, $\text{Var}(2X_1 + X_2)$, $\text{Cov}(X_1 + X_2, X_1 - X_2)$." Use $a'\Sigma b$.
- "Show that $\text{Cov}(AX+b) = A\Sigma A'$ and that $\Sigma$ is positive semi-definite." One line each, as above.
- "Which of these can be a covariance matrix?" Check symmetry, then the determinant and diagonal.
:::

:::def
For a random vector $X$ with mean $\mu$, the **covariance (dispersion) matrix** is $\Sigma = E[(X-\mu)(X-\mu)']$, with $\sigma_{ii} = \text{Var}(X_i)$ and $\sigma_{ij} = \text{Cov}(X_i,X_j)$. It is symmetric and positive semi-definite, and $\text{Cov}(AX+b) = A\Sigma A'$. An **eigenvalue** $\lambda$ and **eigenvector** $q \ne 0$ of a square matrix $A$ satisfy $Aq = \lambda q$; if $A = Q\Lambda Q^{-1}$ then $A^m = Q\Lambda^mQ^{-1}$.
:::

## Quick Check

:::q Q1 · Find the eigenvalues and eigenvectors of $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$, and write $A^m$.
:::ans
**Step 1. Characteristic equation.** For a $2 \times 2$ matrix, $\lambda^2 - (\text{tr}A)\lambda + |A| = 0$. Here $\text{tr}A = 4 + 3 = 7$ and $|A| = 4(3) - 1(2) = 10$:
$$\lambda^2 - 7\lambda + 10 = 0 \;\Rightarrow\; (\lambda - 5)(\lambda - 2) = 0 \;\Rightarrow\; \lambda = 5, 2.$$
Check: sum $7 = $ trace, product $10 = $ determinant. ✓

**Step 2. Eigenvector for $\lambda = 5$.** Solve $(A - 5I)q = 0$: $A - 5I = \begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}$, first row $-q_1 + q_2 = 0$, so $q = (1, 1)'$. Check: $A(1,1)' = (5, 5)' = 5(1,1)'$. ✓

**Step 3. Eigenvector for $\lambda = 2$.** $A - 2I = \begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}$, so $2q_1 + q_2 = 0$: $q = (1, -2)'$. Check: $A(1,-2)' = (2, -4)' = 2(1,-2)'$. ✓

**Step 4. Diagonalise.** $Q = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}$ (eigenvectors as columns), $|Q| = -2 - 1 = -3$, so $Q^{-1} = \frac{1}{-3}\begin{pmatrix} -2 & -1 \\ -1 & 1 \end{pmatrix} = \frac13\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}$.

**Step 5. Power.** $A^m = Q\,\text{diag}(5^m, 2^m)\,Q^{-1}$. First $Q\,\text{diag}(5^m, 2^m) = \begin{pmatrix} 5^m & 2^m \\ 5^m & -2\cdot2^m \end{pmatrix}$; then multiply by $Q^{-1}$:

$$A^m = \frac13\begin{pmatrix} 2\cdot 5^m + 2^m & 5^m - 2^m \\ 2\cdot 5^m - 2\cdot 2^m & 5^m + 2\cdot 2^m \end{pmatrix}.$$

**Check at $m = 1$:** $\frac13\begin{pmatrix} 12 & 3 \\ 6 & 9 \end{pmatrix} = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix} = A$. ✓
:::
:::

:::q Q2 · $\Sigma = \begin{pmatrix} 9 & -3 \\ -3 & 4 \end{pmatrix}$. Find $\rho_{12}$, $\text{Var}(2X_1 + X_2)$ and $\text{Cov}(X_1 + X_2,\ X_1 - X_2)$.
:::ans
**Step 1. Read $\Sigma$:** $\text{Var}(X_1) = 9$, $\text{Var}(X_2) = 4$, $\text{Cov}(X_1, X_2) = -3$.

**Step 2. Correlation:** $\rho_{12} = \dfrac{-3}{\sqrt{9}\sqrt{4}} = \dfrac{-3}{6} = -0.5$.

**Step 3. Variance of $2X_1 + X_2$** (lesson 0.2):
$$2^2(9) + 1^2(4) + 2(2)(1)(-3) = 36 + 4 - 12 = 28.$$

**Step 4. Covariance of the sum and difference** (multiply out every term with every term):
$$\text{Cov}(X_1, X_1) - \text{Cov}(X_1, X_2) + \text{Cov}(X_2, X_1) - \text{Cov}(X_2, X_2) = 9 - (-3) + (-3) - 4 = 5.$$
The two cross terms cancel, leaving $\sigma_{11} - \sigma_{22}$.

**Answer:** $\boxed{\rho_{12} = -0.5,\; \text{Var} = 28,\; \text{Cov} = 5}$.
:::
:::

:::q Q3 · A $2\times 2$ coefficient matrix has trace $1.5$ and determinant $0.5$. Is the VAR(1) built on it stable?
:::ans
**Step 1. Eigenvalues** from $\lambda^2 - (\text{tr})\lambda + \det = 0$: $\lambda^2 - 1.5\lambda + 0.5 = 0$.

**Step 2. Solve:** $(\lambda - 1)(\lambda - 0.5) = 0$, so $\lambda = 1$ and $0.5$. (Check: sum 1.5, product 0.5.)

**Step 3. Compare with the unit circle.** $|0.5| < 1$ is fine, but $\lambda = 1$ sits **on** the unit circle: $\Phi^m$ keeps a part that never shrinks, so shocks along that eigenvector never fade.

**Answer:** **not stable** (a unit root in one direction), even though the other direction decays.
:::
:::
