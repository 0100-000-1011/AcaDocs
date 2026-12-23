# Minors, Cofactors, and Cofactor Expansion

> Determinants · Definition and Cofactor Expansion  
> Lecture notes: Chapter 13 §3, §4  
> Original PDFs: [Chapter 13 PDF](../assets/files/Lecture%20Notes/chapter%2013.pdf)

The axioms tell us what a determinant is but give no practical recipe for computing one. Minors and cofactors supply that recipe: they reduce an order-$n$ determinant to order $n-1$, and so on down to the familiar $2\times 2$ case. This "cofactor expansion" is convenient by hand and exposes the recursive link between a determinant and the structure of its submatrices.

## Definitions

Let $A\in\mathbb{R}^{n\times n}$.

- **Submatrix** $M_{ij}$: the $(n-1)\times(n-1)$ matrix obtained by deleting row $i$ and column $j$ of $A$.
- **Minor** $\alpha_{ij}=\det(M_{ij})$.
- **Cofactor** $A_{ij}=(-1)^{i+j}\alpha_{ij}$.

Keep $A_{ij}$ (a cofactor, a number) clearly distinct from the matrix entry $a_{ij}$.

## Key Points and Properties

The cofactor expansion theorem states that expansion along any row gives

\[
\det(A)=\sum_{j=1}^{n}a_{ij}A_{ij},
\]

while expansion along any column gives $\det(A)=\sum_{i=1}^{n}a_{ij}A_{ij}$. Since $\det(A)=\det(A^T)$, the two directions agree; in practice choose the row or column with the most zeros to minimize work.

The reasoning rests on block results. If $A=\begin{bmatrix} a_{11} & 0 \\ 0 & M_{11} \end{bmatrix}$, then $\det(A)=\det(M_{11})$. When only $a_{i1}$ is nonzero in the first column, the sign factor $(-1)^{i+1}$ appears, which is exactly where the sign in $A_{i1}$ comes from. Because the determinant is linear in a single column, $\det(A)=\sum_{i=1}^{n}a_{i1}A_{i1}$ — expansion along the first column — and transposition extends this to every row and column.

## Examples

Compute $A=\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$ two ways.

**Along the first row:**

\[
\det(A)=1\cdot\begin{vmatrix} 5 & 6 \\ 8 & 10 \end{vmatrix}-2\cdot\begin{vmatrix} 4 & 6 \\ 7 & 10 \end{vmatrix}+3\cdot\begin{vmatrix} 4 & 5 \\ 7 & 8 \end{vmatrix}.
\]

The three $2\times 2$ determinants are $50-48=2$, $40-42=-2$, and $32-35=-3$, so $\det(A)=1\cdot 2-2\cdot(-2)+3\cdot(-3)=2+4-9=-3$.

**Along the third column:** its entries are $3,6,10$ with signs $+,-,+$:

\[
\det(A)=3\cdot\begin{vmatrix} 4 & 5 \\ 7 & 8 \end{vmatrix}-6\cdot\begin{vmatrix} 1 & 2 \\ 7 & 8 \end{vmatrix}+10\cdot\begin{vmatrix} 1 & 2 \\ 4 & 5 \end{vmatrix}=3\cdot(-3)-6\cdot(-6)+10\cdot(-3)=-3.
\]

Both expansions agree, giving $-3$.

## Related

- [Axiomatic Definition of the Determinant](determinant-axioms.md)
- [Determinant Properties and the Adjugate Matrix](determinant-properties-adjugate.md)
- [Permutations, Inversions, and the Leibniz Formula](leibniz-formula.md)
