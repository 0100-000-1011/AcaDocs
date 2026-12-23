# Direct Sums and Double Orthogonal Complements

> Orthogonality and Inner Product Spaces · Dot Product, Orthogonality, and Projection  
> Lecture notes: Chapter 19 §1  
> Original PDFs: [Chapter 19 PDF](../assets/files/Lecture%20Notes/chapter%2019.pdf)

With orthogonal complements available, $\mathbb{R}^n$ splits cleanly into $V$ and $V^\perp$. This page pins down what that split means (a direct sum) and shows that taking the orthogonal complement twice returns the original space.

## Definition

Let $U,W$ be subspaces of a vector space $V$. If every $x\in V$ can be written **uniquely** as

\[
x=y+z,\qquad y\in U,\ z\in W,
\]

then $V$ is the **direct sum** of $U$ and $W$, written

\[
V=U\oplus W .
\]

The key word is *uniquely*. Merely being expressible is an ordinary sum $V=U+W$; uniqueness rules out a nonzero intersection. Indeed

\[
V=U\oplus W \iff V=U+W \text{ and } U\cap W=\{0\}.
\]

## Key Points and Properties

**An orthogonal complement always gives a direct sum.** For any subspace $V$ of $\mathbb{R}^n$,

\[
\mathbb{R}^n=V\oplus V^\perp .
\]

Existence: take an orthogonal basis of $V$, project $x$ onto $V$ to get $y$; then $x-y\perp V$, so $x=y+(x-y)$ with $x-y\in V^\perp$. Uniqueness: if $y_1+z_1=y_2+z_2$, then $y_1-y_2=z_2-z_1\in V\cap V^\perp=\{0\}$. That step uses exactly the fact that orthogonal subspaces meet only at zero.

**The double complement returns the space.**

\[
(V^\perp)^\perp=V .
\]

One inclusion is immediate: $x\in V$ is orthogonal to everything in $V^\perp$, so $x\in(V^\perp)^\perp$, i.e. $V\subseteq(V^\perp)^\perp$. The other direction is a dimension count: from $\dim V+\dim V^\perp=n$ and $\dim V^\perp+\dim(V^\perp)^\perp=n$, subtract to get $\dim V=\dim(V^\perp)^\perp$. Equal dimension plus one inclusion forces equality.

Caveat: this holds for finite-dimensional subspaces. In infinite dimensions $(V^\perp)^\perp$ can be strictly larger than $V$ — it equals the closure of $V$.

**Direct sums make coordinates unique.** Once $\mathbb{R}^n=V\oplus V^\perp$, every $x$ has a unique "$V$ part plus perpendicular part". That is the starting point of least squares: $Ax=b$ usually has no solution, but $b$ can be split into a part inside $\operatorname{col}(A)$, which is attainable, and a perpendicular part, which is exactly the minimal residual.

## Example

Take $V=\operatorname{span}\{(1,1,0)^T\}$ in $\mathbb{R}^3$. Then $V^\perp$ is the solution space of $x_1+x_2=0$, of dimension $2$, with basis $(1,-1,0)^T$ and $(0,0,1)^T$.

Let $x=(3,1,5)^T$. Its component in $V$ is the projection

\[
y=\frac{x\cdot (1,1,0)^T}{\lVert (1,1,0)^T\rVert^2}(1,1,0)^T=\frac{4}{2}(1,1,0)^T=(2,2,0)^T,
\]

and the perpendicular component is $z=x-y=(1,-1,5)^T$. Check: $z\cdot(1,1,0)^T=1-1=0$, so $z\in V^\perp$. Thus

\[
(3,1,5)^T=\underbrace{(2,2,0)^T}_{\in V}+\underbrace{(1,-1,5)^T}_{\in V^\perp},
\]

and the decomposition is unique. Taking the complement again: $(V^\perp)^\perp$ consists of vectors orthogonal to both $(1,-1,0)^T$ and $(0,0,1)^T$, i.e. $x_1-x_2=0$ and $x_3=0$, whose solution space is $\operatorname{span}\{(1,1,0)^T\}=V$.

## Related

- [Orthogonal Subspaces and Orthogonal Complements](orthogonal-subspaces.md)
- [Least Squares and Normal Equations](least-squares.md)
- [Basis and Dimension](../spaces/basis-and-dimension.md)
