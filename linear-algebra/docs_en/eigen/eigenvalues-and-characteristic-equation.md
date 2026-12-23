# Eigenvalues, Eigenvectors, and the Characteristic Equation

> Eigenvalues and Quadratic Forms · Eigenvalues and Eigenvectors  
> Lecture notes: Chapter 22 §1, §2  
> Original PDFs: [Chapter 22 PDF](../assets/files/Lecture%20Notes/chapter%2022.pdf)

Multiplication by $A$ usually changes both the length and the direction of a vector. But for certain special $x$ it changes only the length, leaving the direction alone. Those directions are the eigenvectors, the scaling factors are the eigenvalues, and together they describe the principal axes of a linear map.

## Definitions

Let $A\in\mathbb{R}^{n\times n}$. If there is a **nonzero** $x\in\mathbb{R}^n$ and a real number $\lambda$ with

\[
Ax=\lambda x,
\]

then $\lambda$ is an **eigenvalue** of $A$ and $x$ is an **eigenvector** of $A$ associated with $\lambda$.

Rearrange: $(A-\lambda I)x=0$, so $x\in\operatorname{Null}(A-\lambda I)$. A nonzero solution exists exactly when $A-\lambda I$ is singular, i.e.

\[
\det(A-\lambda I)=0 .
\]

This is the **characteristic equation** of $A$; the left side $\det(A-\lambda I)$ is the **characteristic polynomial** $p_A(\lambda)$, a polynomial of degree $n$ in $\lambda$.

## Key Points and Properties

**Eigenvalues are the roots of the characteristic equation.** $\lambda$ is an eigenvalue $\iff$ $\det(A-\lambda I)=0$. The proof just reverses the two steps above: $A-\lambda I$ singular $\iff$ some nonzero $x$ has $(A-\lambda I)x=0$ $\iff$ $Ax=\lambda x$. The theorem turns "find eigenvalues" into "solve an equation".

**A two-step recipe.** First solve $p_A(\lambda)=0$ for all eigenvalues, multiplicities included. Then for each $\lambda$ solve the homogeneous system $(A-\lambda I)x=0$ and take a nonzero solution. The second step is always a linear system, so the eigenvectors of a given $\lambda$ necessarily form a subspace (minus the zero vector) rather than a single vector.

**Eigenvectors are never unique.** If $x$ is an eigenvector then for any $\alpha\ne0$, $A(\alpha x)=\alpha Ax=\alpha\lambda x=\lambda(\alpha x)$, so $\alpha x$ is one too. More generally every nonzero vector in $\operatorname{Null}(A-\lambda I)$ qualifies; this subspace is the **eigenspace** of $\lambda$. "Find the eigenvectors" therefore means "find a basis of the eigenspace".

**Algebraic versus geometric multiplicity.** If $\lambda_0$ is a root of $p_A$ of order $k$, then $k$ is its **algebraic multiplicity**; $\dim\operatorname{Null}(A-\lambda_0 I)$ is its **geometric multiplicity**. Always $1\le$ geometric $\le$ algebraic multiplicity, and when the two differ, $A$ fails to be diagonalizable — this is the central criterion of the next topic.

**Trace and determinant give a quick check.** For $2\times2$ matrices $A=\begin{bmatrix}a&b\\ c&d\end{bmatrix}$, $p_A(\lambda)=\lambda^2-(a+d)\lambda+(ad-bc)$. So the two eigenvalues sum to the trace and multiply to the determinant. After computing eigenvalues, checking these two identities is cheap insurance.

## Example

Take

\[
A=\begin{bmatrix}3&1\\ 0&2\end{bmatrix}.
\]

For an upper triangular matrix the eigenvalues are the diagonal entries: $\lambda_1=3$, $\lambda_2=2$. The characteristic equation confirms it: $\det(A-\lambda I)=(3-\lambda)(2-\lambda)$ has roots $3$ and $2$. The trace is $5=3+2$ and the determinant is $6=3\cdot2$, so both checks pass.

For $\lambda=3$: $A-3I=\begin{bmatrix}0&1\\ 0&-1\end{bmatrix}$ forces $x_2=0$, giving the eigenvector $(1,0)^T$.

For $\lambda=2$: $A-2I=\begin{bmatrix}1&1\\ 0&0\end{bmatrix}$ gives $x_1+x_2=0$, so an eigenvector is $(1,-1)^T$.

The eigenspace for $\lambda=3$ is the $x$-axis and the one for $\lambda=2$ is the line $x_1+x_2=0$; both have geometric multiplicity $1$, which sums to $2$, so $A$ is diagonalizable.

Now a counterexample:

\[
B=\begin{bmatrix}1&1\\ 0&1\end{bmatrix}.
\]

Here $p_B(\lambda)=(1-\lambda)^2$, so $\lambda=1$ is a double root. But $B-I=\begin{bmatrix}0&1\\ 0&0\end{bmatrix}$ has null space $\operatorname{span}\{(1,0)^T\}$ only, so the geometric multiplicity is $1<2$. Two independent eigenvectors cannot be found and $B$ is not diagonalizable.

## Related

- [Eigenvalue Properties, Trace, and Determinant](eigenvalue-properties.md)
- [Diagonalizability and Eigenvector Bases](diagonalization.md)
- [Similarity and Matrix Representation](../lt/similarity.md)
