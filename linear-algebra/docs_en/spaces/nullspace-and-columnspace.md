# Null Space, Column Space, and Finding Bases

> Vector Spaces · Fundamental Subspaces and Rank  
> Lecture notes: Chapter 11 §1, §2, §3, §4  
> Original PDFs: [Chapter 11 PDF](../assets/files/Lecture%20Notes/chapter%2011.pdf)

A matrix moves vectors around, so two questions come naturally: which vectors are sent to zero, and what outputs are possible at all. The answers are the null space and the column space. Both are subspaces, and both bases can be read off from a single RREF — but in opposite ways: the null space from the free variables, the column space from the pivot columns.

## Definitions

Let $A \in \mathbb{R}^{m\times n}$. The set $\{\mathbf{x} \in \mathbb{R}^n : A\mathbf{x}=\emptyset\}$ is the **null space** of $A$, written $\operatorname{null}(A)$ (§ 11.1). It is simply the solution set of the homogeneous system $A\mathbf{x}=\emptyset$, where $\emptyset$ denotes the zero element (not the empty set), so it always contains $\mathbf{x}=\emptyset$.

If $A=[\mathbf{a}_1\ \cdots\ \mathbf{a}_n]$, then $\operatorname{span}\{\mathbf{a}_1,\ldots,\mathbf{a}_n\}$ is the **column space** of $A$, written $\operatorname{col}(A)$ (§ 11.2).

## Key Points and Properties

Both are subspaces: $\operatorname{null}(A)\subseteq\mathbb{R}^n$ and $\operatorname{col}(A)\subseteq\mathbb{R}^m$ (§ 11.1, § 11.2). Closure of the null space follows from $A(\mathbf{x}+\mathbf{y})=A\mathbf{x}+A\mathbf{y}=\emptyset$ and $A(\alpha\mathbf{x})=\alpha A\mathbf{x}=\emptyset$, while the column space inherits its subspace status from being a span.

The column space settles solvability: $A\mathbf{x}=\mathbf{b}$ is consistent exactly when $\mathbf{b}\in\operatorname{col}(A)$ (§ 11.2). For square matrices there is a sharper statement: $A$ is nonsingular if and only if $\operatorname{null}(A)=\{\emptyset\}$ (§ 11.1), that is, when the null space shrinks to the zero element alone.

Finding bases takes two steps. Reduce $A$ to its RREF $B$ and let the pivot columns of $B$ be columns $\ell_1,\ldots,\ell_k$. For the column space, the columns $\ell_1,\ldots,\ell_k$ **of the original matrix $A$** form a basis of $\operatorname{col}(A)$ (§ 11.4) — original columns, because row operations change the column space. The step is legitimate since row equivalence preserves linear independence of any fixed set of column indices (§ 11.4). For the null space, write the solutions of $A\mathbf{x}=\emptyset$ in parametric vector form $\mathbf{x}=\sum_i x_i\mathbf{v}_i$; the vectors $\{\mathbf{v}_i\}$ automatically form a basis of $\operatorname{null}(A)$ (§ 11.3).

## Examples

Take

$$
A=\begin{bmatrix}1&2&0&1\\0&0&1&3\\1&2&1&4\end{bmatrix}.
$$

After $R_3\to R_3-R_1$ the third row cancels against the second, and the RREF is

$$
B=\begin{bmatrix}1&2&0&1\\0&0&1&3\\0&0&0&0\end{bmatrix}.
$$

The pivots sit in columns 1 and 3, so a basis of $\operatorname{col}(A)$ is $\begin{bmatrix}1\\0\\1\end{bmatrix}$ and $\begin{bmatrix}0\\1\\1\end{bmatrix}$, giving dimension 2. In the null space $x_2$ and $x_4$ are free; putting $x_2=s$ and $x_4=t$ yields $x_1=-2s-t$ and $x_3=-3t$, so

$$
\mathbf{x}=s\begin{bmatrix}-2\\1\\0\\0\end{bmatrix}+t\begin{bmatrix}-1\\0\\-3\\1\end{bmatrix}.
$$

These two vectors form a basis of $\operatorname{null}(A)$, also of dimension 2.

## Related

- [Row Space and Rank](rowspace-and-rank.md)
- [Rank-Nullity Theorem](rank-nullity.md)
- [Subspace Criteria](subspaces.md)
