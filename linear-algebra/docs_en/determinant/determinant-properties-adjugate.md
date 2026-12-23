# Determinant Properties and the Adjugate Matrix

> Determinants · Properties and the Leibniz Formula  
> Lecture notes: Chapter 14 §1, §2  
> Original PDFs: [Chapter 14 PDF](../assets/files/Lecture%20Notes/chapter%2014.pdf)

Once a determinant is written as $\sum a_{ij}A_{ij}$, a natural question arises: what happens if we pair the entries with the "wrong" cofactors? The answer produces the adjugate matrix and unifies matrix inversion with Cramer's rule. This page collects the basic row and column properties of the determinant, then defines the adjugate and its inversion formula.

## Definitions

Let $A\in\mathbb{R}^{n\times n}$.

- **Adjugate matrix** $\operatorname{adj}A\in\mathbb{R}^{n\times n}$, whose $(i,j)$ entry is $A_{ji}$ — the transpose of the cofactor array: $\operatorname{adj}A=\begin{bmatrix} A_{11} & \cdots & A_{n1} \\ \vdots & & \vdots \\ A_{1n} & \cdots & A_{nn} \end{bmatrix}$.

## Key Points and Properties

**Basic properties.** If two rows (or columns) of $A$ are identical, then $\det(A)=0$; more generally, proportional rows also give zero. The determinant is linear in each row (and each column): fixing all other rows, $\det$ is additive and scalar-homogeneous in that row. Elementary row operations act as expected: swapping two rows flips the sign, scaling a row by $\alpha$ scales the determinant by $\alpha$, and a row addition leaves it unchanged. Since $\det(A)=\det(A^T)$, every statement about rows also holds for columns.

**Orthogonality of cofactors.** The key identity is

\[
\sum_{j=1}^{n}a_{ij}A_{kj}=\begin{cases}\det(A), & i=k,\\ 0, & i\ne k.\end{cases}
\]

For $i\ne k$ it equals the determinant of the matrix obtained by replacing row $k$ of $A$ with row $i$ (creating a repeated row), hence is zero. In matrix form this says

\[
A\,(\operatorname{adj}A)=\det(A)\,I.
\]

**Inversion formula.** When $A$ is nonsingular, $A^{-1}=\frac{1}{\det(A)}\operatorname{adj}A$. The adjugate is handy for small matrices by hand; an alternative is the augmented elimination $[\,A\mid I\,]\sim[\,I\mid A^{-1}\,]$. From $A\,(\operatorname{adj}A)=\det A\,I$ one also derives **Cramer's rule**: for $Ax=b$, $x_i=\dfrac{\det(B_i)}{\det(A)}$, where $B_i$ is $A$ with column $i$ replaced by $b$.

## Examples

Take $A=\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and find its adjugate and inverse. The four cofactors are

\[
A_{11}=4,\quad A_{12}=-3,\quad A_{21}=-2,\quad A_{22}=1.
\]

Hence $\operatorname{adj}A=\begin{bmatrix} A_{11} & A_{21} \\ A_{12} & A_{22} \end{bmatrix}=\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}$. Checking, $A(\operatorname{adj}A)=\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}=\begin{bmatrix} -2 & 0 \\ 0 & -2 \end{bmatrix}=\det(A)\,I$, where $\det(A)=1\cdot4-2\cdot3=-2$. Since $\det(A)=-2\ne0$, $A^{-1}=\frac{1}{-2}\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}=\begin{bmatrix} -2 & 1 \\ \tfrac{3}{2} & -\tfrac{1}{2} \end{bmatrix}$.

## Related

- [Axiomatic Definition of the Determinant](determinant-axioms.md)
- [Minors, Cofactors, and Cofactor Expansion](cofactor-expansion.md)
- [Permutations, Inversions, and the Leibniz Formula](leibniz-formula.md)
