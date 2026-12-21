# Rank-Nullity Theorem

> Vector Spaces · Fundamental Subspaces and Rank  
> Lecture notes: Chapter 12 §4  
> Original PDFs: [Chapter 12 PDF](../assets/files/Lecture%20Notes/chapter%2012.pdf)

A matrix in $\mathbb{R}^{m\times n}$ has only $n$ columns, and row reduction can remove only their redundancy. The harder the compression — the smaller the rank — the more inputs get crushed to zero — the larger the nullity. The rank-nullity theorem turns this trade-off into an exact identity, and it is the most frequently used conservation law in the course.

## Definitions

Let $A \in \mathbb{R}^{m\times n}$. The dimension of the null space $\operatorname{null}(A)$ is the **nullity** of $A$, written $n(A)$, so $n(A)=\dim(\operatorname{null}(A))$ (§ 12.4). The rank $\operatorname{rank}(A)$ is the dimension of the column space, equivalently of the row space (§ 12.3).

## Key Points and Properties

The central result: for $A \in \mathbb{R}^{m\times n}$,

$$
n(A)+\operatorname{rank}(A)=n .
$$

Note that the right-hand side is the number of **columns** $n$, independent of the number of rows $m$ (§ 12.4). This matches intuition: the null space lives in $\mathbb{R}^n$, and although the column space lives in $\mathbb{R}^m$, its dimension is still governed by how many of the $n$ columns are genuinely independent.

The proof is a counting argument on the RREF. Suppose the RREF has $r$ pivots. Then exactly $r$ columns are pivot columns and they form a basis of $\operatorname{col}(A)$, so $\operatorname{rank}(A)=r$. The remaining $n-r$ columns are free columns, and each free variable contributes one parameter and one basis vector to the solution set, so $n(A)=n-r$. Adding the two equations gives the theorem. Rank and nullity are therefore by-products of the same row reduction and need no separate computation.

Several corollaries are worth memorizing. For $A$ of size $n\times n$, $A$ is nonsingular exactly when $n(A)=0$, i.e. when the null space is just the zero element, and then $\operatorname{rank}(A)=n$. If $m<n$ then $n-r\ge n-m>0$, so the homogeneous system always has a nonzero solution. If $m>n$, the columns can never span all of $\mathbb{R}^m$.

## Examples

Take

$$
A=\begin{bmatrix}1&2&1&0\\2&4&0&2\\3&6&1&2\end{bmatrix}\in\mathbb{R}^{3\times 4}.
$$

Reduce: $R_2\to R_2-2R_1$ gives $(0,0,-2,2)$ and $R_3\to R_3-3R_1$ gives $(0,0,-2,2)$, so those rows cancel; scaling the second row by $-\frac12$ and clearing above yields the RREF

$$
\begin{bmatrix}1&2&0&1\\0&0&1&-1\\0&0&0&0\end{bmatrix}.
$$

There are two pivots, so $\operatorname{rank}(A)=2$; with $n=4$ this gives $n(A)=4-2=2$. Checking directly: the free variables $x_2=s$ and $x_4=t$ produce

$$
\mathbf{x}=s\begin{bmatrix}-2\\1\\0\\0\end{bmatrix}+t\begin{bmatrix}-1\\0\\1\\1\end{bmatrix},
$$

two independent basis vectors, confirming nullity 2. Since $n=4>m=3$, the homogeneous system must have a nonzero solution, and indeed it does.

## Related

- [Null Space, Column Space, and Finding Bases](nullspace-and-columnspace.md)
- [Row Space and Rank](rowspace-and-rank.md)
- [Kernel, Image, Injectivity, and Surjectivity](../lt/kernel-and-image.md)
