# Quadratic Forms and Their Symmetric Matrices

> Eigenvalues and Quadratic Forms · Quadratic Forms and Positive Definite Matrices  
> Lecture notes: Chapter 24 §1  
> Original PDFs: [Chapter 24 PDF](../assets/files/Lecture%20Notes/chapter%2024.pdf)

A quadratic form is a polynomial with only degree-two terms. It appears throughout optimisation, geometry (classifying conics), and statistics (quadratic loss). There is really only one core fact: every quadratic form can be written as $x^TAx$, and $A$ can always be taken symmetric.

## Definition

For $x_1,\dots,x_n\in\mathbb{R}$, a function of the shape

\[
f(x_1,\dots,x_n)=\sum_{i=1}^{n}\sum_{j=1}^{n}c_{ij}x_ix_j,\qquad c_{ij}\in\mathbb{R}
\]

is a **quadratic form**. Every term is a constant times some $x_ix_j$; there are no linear terms and no constant term.

Any quadratic form can be written in matrix form

\[
f(x)=x^TAx,\qquad x=\begin{bmatrix}x_1\\ \vdots\\ x_n\end{bmatrix},
\]

simply by taking

\[
a_{ij}=a_{ji}=\frac{1}{2}(c_{ij}+c_{ji}).
\]

This $A$ is **symmetric** and is called the (symmetric) matrix of the quadratic form.

## Key Points and Properties

**Why symmetry can be imposed.** The value of $x^TAx$ depends only on the symmetric part of $A$. Split $A=\frac{A+A^T}{2}+\frac{A-A^T}{2}$; for any $x$,

\[
x^T\frac{A-A^T}{2}x=\frac{1}{2}\big(x^TAx-x^TA^Tx\big)=\frac{1}{2}\big(x^TAx-x^TAx\big)=0,
\]

because $x^TAx$ is a scalar and equals its own transpose. The antisymmetric part contributes nothing to the value. This is where the definition's $\frac12(c_{ij}+c_{ji})$ comes from: averaging $c_{ij}$ with $c_{ji}$ makes their combined contribution to $x_ix_j$ come out to the original sum.

**Cross-term coefficients are halved.** This is the most common slip. Take $f=2x_1x_2$, which in the definition corresponds to $c_{12}=c_{21}=1$. Then

\[
a_{12}=a_{21}=\frac12(1+1)=1,\qquad A=\begin{bmatrix}0&1\\ 1&0\end{bmatrix},
\]

not $\begin{bmatrix}0&2\\ 2&0\end{bmatrix}$. The reason is that expanding $x^TAx$ produces $a_{12}x_1x_2$ and $a_{21}x_2x_1$ separately, totalling $2a_{12}x_1x_2$, so the coefficient gets counted twice. The reliable check is always to expand $x^TAx$ term by term rather than recite a formula.

**Symmetry unlocks the spectral theorem, and that is the whole point.** Since $A$ is symmetric, there are orthogonal $Q$ and diagonal $D$ with $A=QDQ^T$. Substituting $x=Qy$ — an orthogonal change of variable, so lengths are untouched — gives

\[
f=x^TAx=y^TQ^TAQy=y^TDy=\lambda_1y_1^2+\cdots+\lambda_ny_n^2 .
\]

So every quadratic form becomes a sum of squares, with no cross terms, after a single rotation. This is precisely how conics and quadrics are classified: look at the signs of the $\lambda_i$.

**Normal form and inertia.** The $\lambda_i$ above are the eigenvalues of $A$, so the number of positive terms equals the number of positive eigenvalues and likewise for negative ones. Among nonzero terms these counts are invariant under orthogonal changes of variable; they are the **inertia indices** of the form (Sylvester's law of inertia).

**Eigenvalues sandwich the values.** From $f(x)=\sum\lambda_iy_i^2$ and $\lVert y\rVert=\lVert x\rVert$,

\[
\lambda_{\min}\lVert x\rVert^2\le f(x)\le\lambda_{\max}\lVert x\rVert^2 .
\]

This is the Rayleigh quotient bound, and it is the quantitative version of definiteness.

## Example

Take $f(x_1,x_2)=3x_1^2+4x_1x_2+x_2^2$. Here $c_{11}=3$, $c_{22}=1$, $c_{12}=c_{21}=2$, so

\[
A=\begin{bmatrix}3&2\\ 2&1\end{bmatrix}.
\]

Check: $x^TAx=3x_1^2+2x_1x_2+2x_2x_1+x_2^2=3x_1^2+4x_1x_2+x_2^2$, correct.

The eigenvalues: $p_A(\lambda)=(3-\lambda)(1-\lambda)-4=\lambda^2-4\lambda-1$, with roots $\lambda=2\pm\sqrt5$ — one positive, one negative, so the form is **indefinite**. For the positive root, $2x_1-(1+\sqrt5)x_2=0$ gives the eigenvector $(1+\sqrt5,\,2)^T$. Along that direction $f$ increases and along the other eigen-direction it decreases, so the origin is a saddle.

A second, hand-computable example: $g(x_1,x_2)=x_1^2+2x_1x_2+x_2^2$. Its matrix is $A=\begin{bmatrix}1&1\\ 1&1\end{bmatrix}$ with eigenvalues $2$ and $0$, so $g=2y_1^2$ — it is simply another way of writing $(x_1+x_2)^2$. Indeed $x^TAx=x_1^2+2x_1x_2+x_2^2$. This shows a quadratic form can be **degenerate** (a zero eigenvalue), in which case its graph is a parabolic cylinder rather than an ellipse or a hyperbola.

## Related

- [Schur's Theorem and the Spectral Theorem](schur-and-spectral-theorem.md)
- [Positive Definite Matrices and Principal Minors](positive-definite-matrices.md)
- [Inner Product Axioms, Norms, and Cauchy–Schwarz](../inner/inner-product-spaces.md)
