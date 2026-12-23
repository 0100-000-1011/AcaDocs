# Gram–Schmidt Process

> Orthogonality and Inner Product Spaces · Gram-Schmidt and QR Decomposition  
> Lecture notes: Chapter 21 §1  
> Original PDFs: [Chapter 21 PDF](../assets/files/Lecture%20Notes/chapter%2021.pdf)

Orthonormal bases are convenient, but the basis you are handed is rarely orthonormal. The Gram–Schmidt process takes an arbitrary basis and returns an orthonormal one, while preserving the span at every step.

## Definition

Let $\{u_1,\dots,u_n\}$ be a basis of an inner product space $V$. Construct recursively:

\[
v_1=\frac{u_1}{\lVert u_1\rVert},
\]

and for $i=2,\dots,n$,

\[
r_i=u_i-\sum_{j=1}^{i-1}\langle u_i,v_j\rangle\,v_j,\qquad v_i=\frac{r_i}{\lVert r_i\rVert}.
\]

The result $\{v_1,\dots,v_n\}$ is orthonormal. The division is legitimate because $\lVert r_i\rVert\ne0$: the vector $u_i$ does not lie in the span of $u_1,\dots,u_{i-1}$, which is exactly what "the original set is a basis" guarantees.

## Key Points and Properties

**The span is preserved step by step.** The invariant is

\[
\operatorname{span}(u_1,\dots,u_i)=\operatorname{span}(v_1,\dots,v_i),\quad i=1,\dots,n.
\]

The induction is transparent: $r_i$ differs from $u_i$ by a vector lying in $\operatorname{span}(v_1,\dots,v_{i-1})$, so swapping $u_i$ for $r_i$ leaves the span unchanged; and $v_i$ differs from $r_i$ by a nonzero scalar, which also changes nothing.

**Why every previous direction must be subtracted.** Subtracting only $\langle u_2,v_1\rangle v_1$ already makes $r_2$ orthogonal to $v_1$. But when processing $u_3$ you must remove the components along both $v_1$ and $v_2$, otherwise $r_3$ will not be orthogonal to $v_2$. The sum in the recursion is precisely "project out all earlier directions at once".

**Relation to the projection theorem.** The sum $\sum_{j<i}\langle u_i,v_j\rangle v_j$ is the orthogonal projection of $u_i$ onto $W_{i-1}=\operatorname{span}(v_1,\dots,v_{i-1})$: since $\{v_j\}$ is an orthonormal basis of $W_{i-1}$, the projection formula collapses to that sum. So $r_i$ is the residual and $r_i\perp W_{i-1}$. Each Gram–Schmidt step performs one projection, just cheaply.

**Numerically it leaves something to be desired.** In floating point the classical form loses orthogonality — the new vector ends up with a nonzero inner product against earlier ones. Practical codes use Modified Gram–Schmidt (re-projecting after each subtraction) or Householder transformations, which are more stable. Theoretically, though, it delivers a clean constructive proof that **every finite-dimensional inner product space has an orthonormal basis**.

## Example

In $\mathbb{R}^3$ take $u_1=(1,1,0)^T$, $u_2=(1,0,1)^T$, $u_3=(0,1,1)^T$. The determinant is $-2\ne0$, so this is indeed a basis.

Step one: $\lVert u_1\rVert=\sqrt2$, so $v_1=\frac{1}{\sqrt2}(1,1,0)^T$.

Step two: $\langle u_2,v_1\rangle=\frac{1}{\sqrt2}(1+0+0)=\frac{1}{\sqrt2}$, hence

\[
r_2=(1,0,1)^T-\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}(1,1,0)^T=(1,0,1)^T-\tfrac12(1,1,0)^T=\left(\tfrac12,-\tfrac12,1\right)^T .
\]

With $\lVert r_2\rVert=\sqrt{\tfrac14+\tfrac14+1}=\sqrt{\tfrac32}$,

\[
v_2=\sqrt{\tfrac23}\left(\tfrac12,-\tfrac12,1\right)^T=\frac{1}{\sqrt6}(1,-1,2)^T .
\]

Step three: $\langle u_3,v_1\rangle=\frac{1}{\sqrt2}(0+1+0)=\frac{1}{\sqrt2}$ and $\langle u_3,v_2\rangle=\frac{1}{\sqrt6}(0-1+2)=\frac{1}{\sqrt6}$, so

\[
r_3=(0,1,1)^T-\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}(1,1,0)^T-\frac{1}{\sqrt6}\cdot\frac{1}{\sqrt6}(1,-1,2)^T .
\]

The first subtraction is $\tfrac12(1,1,0)^T$ and the second is $\tfrac16(1,-1,2)^T$:

\[
r_3=\left(0-\tfrac12-\tfrac16,\ 1-\tfrac12+\tfrac16,\ 1-0-\tfrac13\right)^T=\left(-\tfrac23,\ \tfrac23,\ \tfrac23\right)^T .
\]

Since $\lVert r_3\rVert=\sqrt{\tfrac49\cdot3}=\sqrt{\tfrac43}=\tfrac{2}{\sqrt3}$,

\[
v_3=\frac{\sqrt3}{2}\cdot\frac23(-1,1,1)^T=\frac{1}{\sqrt3}(-1,1,1)^T .
\]

All three vectors have unit length and pairwise zero inner product, so the construction checks out — and as a by-product the matrix with these three as columns is orthogonal.

## Related

- [Orthogonal Sets, Orthonormal Sets, and Bases](orthonormal-sets-and-bases.md)
- [QR and Narrow QR Decomposition](qr-decomposition.md)
- [Inner Product Axioms, Norms, and Cauchy–Schwarz](inner-product-spaces.md)
