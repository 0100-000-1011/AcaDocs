# Row Space and Rank

> Vector Spaces · Fundamental Subspaces and Rank  
> Lecture notes: Chapter 12 §1, §3  
> Original PDFs: [Chapter 12 PDF](../assets/files/Lecture%20Notes/chapter%2012.pdf)

The column space comes from the columns of a matrix and the row space from its rows, an apparently lopsided pair — yet their dimensions always agree. That common number is the rank, and it measures how much independent information the matrix carries. This page defines the row space, relates it to the transpose, and explains why row operations preserve the row space while disturbing the column space.

## Definitions

Let $A \in \mathbb{R}^{m\times n}$ and write its rows as vectors of length $n$. The span of these $m$ vectors is the **row space** of $A$, written $\operatorname{row}(A)$ (§ 12.1); it is a subspace of $\mathbb{R}^n$.

For $A \in \mathbb{R}^{m\times n}$, $\dim(\operatorname{col}(A))$ is the **column rank** and $\dim(\operatorname{row}(A))$ the **row rank** (§ 12.3). If $\operatorname{rank}(A)=\min\{m,n\}$, so the rank attains its largest possible value, $A$ is said to have **full rank**.

## Key Points and Properties

Row and column spaces trade places under transposition: $\operatorname{row}(A)=\operatorname{col}(A^{T})$ and $\operatorname{col}(A)=\operatorname{row}(A^{T})$ (§ 12.1). Consequently every statement about column spaces yields a companion statement about row spaces.

Row operations preserve the row space: if $A\sim B$ then $\operatorname{row}(A)=\operatorname{row}(B)$ (§ 12.1). The reason is that under each type of elementary row operation, every row of $B$ is a linear combination of rows of $A$, and the process is reversible, so the two row sets generate the same space. Row operations do **not** preserve the column space, and in general $\operatorname{col}(A)\neq\operatorname{col}(B)$. This is exactly why the column-space basis must be taken from the original matrix, while the row-space basis can be read directly from the RREF.

Hence the recipe for a row-space basis: reduce $A$ to RREF $B$; the nonzero rows of $B$, the pivot rows, transposed, form a basis of $\operatorname{row}(A)$ (§ 12.1). Since row rank equals column rank, both are simply called the **rank** of $A$, written $\operatorname{rank}(A)$ (§ 12.3). In particular $\operatorname{rank}(A)=\operatorname{rank}(A^{T})$ and $\operatorname{rank}(A)\le\min\{m,n\}$.

## Examples

Take

\[
A=\begin{bmatrix}1&2&3\\2&4&7\\1&2&4\end{bmatrix}.
\]

After $R_2\to R_2-2R_1$ the second row becomes $(0,0,1)$, and after $R_3\to R_3-R_1$ the third becomes $(0,0,1)$; eliminating upward and clearing gives the RREF

\[
B=\begin{bmatrix}1&2&0\\0&0&1\\0&0&0\end{bmatrix}.
\]

There are two nonzero rows, so a basis of $\operatorname{row}(A)$ is $(1,2,0)^{T}$ and $(0,0,1)^{T}$, and $\operatorname{rank}(A)=2$. For the column space the pivots lie in columns 1 and 3, so columns 1 and 3 of $A$ form a basis, again of dimension 2 — the equality of row and column rank verified in miniature. Since $2<3=\min\{3,3\}$, the matrix is not of full rank, i.e. it is singular.

## Related

- [Null Space, Column Space, and Finding Bases](nullspace-and-columnspace.md)
- [Rank-Nullity Theorem](rank-nullity.md)
- [Basis and Dimension](basis-and-dimension.md)
