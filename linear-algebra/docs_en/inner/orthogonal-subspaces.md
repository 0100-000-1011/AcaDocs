# Orthogonal Subspaces and Orthogonal Complements

> Orthogonality and Inner Product Spaces · Dot Product, Orthogonality, and Projection  
> Lecture notes: Chapter 18 §3, §4  
> Original PDFs: [Chapter 18 PDF](../assets/files/Lecture%20Notes/chapter%2018.pdf)

The dot product decides whether two vectors are perpendicular. This page upgrades "perpendicular" into a relation between subspaces, and states the most important decomposition in linear algebra: null space versus row space, column space versus left null space.

## Definitions

Let $V,W$ be subspaces of $\mathbb{R}^n$. If $x\perp y$ for every $x\in V$ and $y\in W$, then $V$ and $W$ are **orthogonal**, written $V\perp W$.

For a given $V\subseteq\mathbb{R}^n$, the vectors orthogonal to every element of $V$ form the **orthogonal complement** $V^\perp$:

\[
V^\perp=\{y\in\mathbb{R}^n : x\cdot y=0\ \text{for all } x\in V\}.
\]

It is the **largest** subspace $W$ with $V\perp W$: any $W$ orthogonal to $V$ sits inside $V^\perp$.

## Key Points and Properties

**Orthogonal subspaces meet only at zero.** If $V\perp W$, then $V\cap W=\{\vec 0\}$. The proof is short: for $z\in V\cap W$ we have $z\perp z$, so $\lVert z\rVert^2=z\cdot z=0$ and $z=0$. This is the precondition for the direct sums discussed on the next page.

**The orthogonal complement is a subspace.** $V^\perp$ is closed under addition and scaling: if $y_1,y_2\perp x$ then $(y_1+y_2)\cdot x=0$ and $(\alpha y_1)\cdot x=0$. So $V^\perp$ is itself a subspace and has a dimension.

**Fundamental subspace theorem.** For $A\in\mathbb{R}^{m\times n}$,

\[
\operatorname{null}(A)=\operatorname{row}(A)^\perp .
\]

The reason: $Ax=0$, written row by row, says precisely that $x$ is orthogonal to every row of $A$, and the rows span $\operatorname{row}(A)$. Applying the same result to $A^T$ gives $\operatorname{null}(A^T)=\operatorname{col}(A)^\perp$: the left null space is the orthogonal complement of the column space.

**Complementary dimensions.** For any subspace $V$ of $\mathbb{R}^n$,

\[
\dim V+\dim V^\perp=n .
\]

For a matrix this reads $\dim\operatorname{row}(A)+\dim\operatorname{row}(A)^\perp=n$, which is the geometric form of rank–nullity: $\dim\operatorname{row}(A)=\operatorname{rank}(A)$ and $\dim\operatorname{row}(A)^\perp=\dim\operatorname{null}(A)=n(A)$.

**Bases concatenate.** If $\{a_1,\dots,a_r\}$ is a basis of $V$ and $\{b_1,\dots,b_s\}$ a basis of $V^\perp$, then $\{a_1,\dots,a_r,b_1,\dots,b_s\}$ is a basis of $\mathbb{R}^n$, with $r+s=n$. This upgrades "the dimensions add to $n$" into "the bases glue directly".

## Example

Take $A=\begin{bmatrix}1&2&3\\2&4&6\end{bmatrix}$. Its rows are proportional, so $\operatorname{rank}(A)=1$ and $\operatorname{row}(A)=\operatorname{span}\{(1,2,3)^T\}$. Hence $\operatorname{null}(A)=\operatorname{row}(A)^\perp$ is the solution space of $x_1+2x_2+3x_3=0$, of dimension $3-1=2$, with basis $(-2,1,0)^T$ and $(-3,0,1)^T$. Are the three vectors

\[
(1,2,3)^T,\quad (-2,1,0)^T,\quad (-3,0,1)^T
\]

pairwise orthogonal? First with second: $-2+2+0=0$. First with third: $-3+0+3=0$. Second with third: $6+0+0=6\ne0$. So $V$ and $V^\perp$ are mutually orthogonal, but the two basis vectors inside $V^\perp$ need not be orthogonal to each other — orthogonality is only guaranteed *across* the two subspaces. Making a basis orthogonal inside a subspace is the job of Gram–Schmidt.

## Related

- [Dot Product, Norms, and Orthogonal Projection](dot-product-and-orthogonality.md)
- [Direct Sums and Double Orthogonal Complements](direct-sum-and-orthogonal-complement.md)
- [Null Space, Column Space, and Finding Bases](../spaces/nullspace-and-columnspace.md)
