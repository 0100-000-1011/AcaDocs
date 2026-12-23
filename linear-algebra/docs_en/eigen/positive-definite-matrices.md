# Positive Definite Matrices and Principal Minors

> Eigenvalues and Quadratic Forms · Quadratic Forms and Positive Definite Matrices  
> Lecture notes: Chapter 24 §2, §3  
> Original PDFs: [Chapter 24 PDF](../assets/files/Lecture%20Notes/chapter%2024.pdf)

The sign of the quadratic form $x^TAx$ determines its geometry, and it decides whether many optimisation problems have a solution at all. Classifying symmetric matrices by that sign is where the chapter lands.

## Definitions

Let $A\in\mathbb{R}^{n\times n}$ be symmetric. Classify it by the sign of $x^TAx$ for all $x\ne\vec0$:

- if $x^TAx>0$ always, $A$ is **positive definite**, written $A\succ0$;
- if $x^TAx\ge0$ always, $A$ is **positive semidefinite**, $A\succeq0$;
- if $x^TAx<0$ always, $A$ is **negative definite**, $A\prec0$;
- if $x^TAx\le0$ always, $A$ is **negative semidefinite**, $A\preceq0$;
- if $x^TAx$ takes both signs, $A$ is **indefinite**.

For $S\subseteq\{1,\dots,n\}$, the submatrix $A_S$ formed from entries $a_{ij}$ with both $i,j\in S$ is the **principal submatrix** of $A$ on $S$. When $S=\{1,\dots,k\}$ it is called a **leading principal submatrix**.

## Key Points and Properties

**The classification is entirely governed by eigenvalue signs.** By the spectral theorem $A=QDQ^T$; put $x=Qy$ to get $x^TAx=\sum_i\lambda_iy_i^2$, and $y$ ranges over $\mathbb{R}^n$ exactly when $x$ does. Hence

\[
A\succ0\iff\lambda_1,\dots,\lambda_n>0,\qquad A\succeq0\iff\lambda_i\ge0\ \forall i,
\]

with the negative cases analogous and indefiniteness equivalent to having both a positive and a negative eigenvalue. Taking $y=e_i$ supplies the converse half: if some $\lambda_i\le0$, the corresponding eigenvector breaks positive definiteness.

**$\det A>0$ is only necessary.** If $A\succ0$ then $\det A=\prod\lambda_i>0$. The converse fails: $\begin{bmatrix}-1&0\\ 0&-2\end{bmatrix}$ has determinant $2>0$ yet is negative definite. A positive determinant is never a valid test for positive definiteness.

**Principal submatrices inherit positive definiteness.** If $A\succ0$ then $A_S\succ0$ for every $S$. The reason is immediate: given nonzero $y\in\mathbb{R}^{|S|}$, extend it to $x\in\mathbb{R}^n$ by inserting zeros outside $S$; then $y^TA_Sy=x^TAx>0$.

The practical value lies in the contrapositive: **if a single principal submatrix fails to be positive definite (for instance $\det A_S\le0$), then $A$ is not positive definite.** One small $1\times1$ or $2\times2$ determinant can rule out the whole matrix at negligible cost.

**All leading principal minors positive is necessary and sufficient.** This is Sylvester's criterion: a symmetric $A$ is positive definite $\iff$ its $n$ leading principal minors

\[
\det A_{\{1\}},\ \det A_{\{1,2\}},\ \dots,\ \det A_{\{1,\dots,n\}}
\]

are all positive. The word "leading" cannot be dropped. A test proceeds for $k=1,2,\dots,n$ and stops as soon as a value $\le0$ appears.

**Semidefiniteness is subtler.** Positive semidefiniteness requires **all** principal minors to be $\ge0$ (not just the leading ones), equivalently all eigenvalues $\ge0$. Checking only the leading minors for $\ge0$ does not exclude the indefinite case.

**Relation to Cholesky.** $A\succ0$ is equivalent to the existence of a lower triangular $L$ with positive diagonal such that $A=LL^T$. This is the Cholesky decomposition, and it is the standard numerical test for positive definiteness: the factorisation fails the moment a negative number would need a square root.

## Example

Take

\[
A=\begin{bmatrix}2&-1&0\\ -1&2&-1\\ 0&-1&2\end{bmatrix}.
\]

The leading minors: $\det A_{\{1\}}=2>0$; $\det A_{\{1,2\}}=2\cdot2-1=3>0$; $\det A=2(4-1)-(-1)(-2)=6-2=4>0$. All three positive, so $A\succ0$. (This is the one-dimensional discrete Laplacian, the energy matrix of the discretised heat equation, so its definiteness carries physical meaning.)

Next,

\[
B=\begin{bmatrix}1&2\\ 2&1\end{bmatrix}.
\]

Since $\det B=1-4=-3<0$, the principal-minor test immediately shows $B$ is not positive definite; indeed its eigenvalues are $3$ and $-1$, so $B$ is indefinite.

Finally a determinant trap:

\[
C=\begin{bmatrix}-1&0&0\\ 0&-2&0\\ 0&0&-3\end{bmatrix}.
\]

Here $\det C=-6$, but taking $S=\{1\}$ gives $\det C_{\{1\}}=-1\le0$, which settles the matter without any determinant computation. Work from the smallest minors upward: checking diagonal entries first usually ends the question in one step.

## Related

- [Quadratic Forms and Their Symmetric Matrices](quadratic-forms.md)
- [Schur's Theorem and the Spectral Theorem](schur-and-spectral-theorem.md)
- [Axiomatic Definition of the Determinant](../determinant/determinant-axioms.md)
