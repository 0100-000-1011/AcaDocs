# Axiomatic Definition of the Determinant

> Determinants · Definition and Cofactor Expansion  
> Lecture notes: Chapter 13 §1, §2  
> Original PDFs: [Chapter 13 PDF](../assets/files/Lecture%20Notes/chapter%2013.pdf)

The determinant assigns a single real number $\det(A)$ to every square matrix $A\in\mathbb{R}^{n\times n}$, recording how the linear map it represents scales volume. Rather than writing down a formula right away, we start from two axioms and derive everything else from them. This axiomatic route is powerful: facts such as sign reversal under a row swap or invariance under a row addition follow directly from the axioms, without committing to any particular expansion.

## Definitions

For $A\in\mathbb{R}^{n\times n}$, the determinant $\det(A)$ is a real number satisfying two axioms:

- **Axiom 1 (triangular matrices):** If $A$ is upper or lower triangular, then $\det(A)=a_{11}a_{22}\cdots a_{nn}$, the product of the diagonal entries.
- **Axiom 2 (multiplicativity):** For all $A,B\in\mathbb{R}^{n\times n}$, $\det(AB)=\det(A)\det(B)$.

A companion characterization fixes the qualitative meaning: $\det(A)=0$ when $A$ is singular, and $\det(A)\ne 0$ when $A$ is nonsingular. In particular $\det(I)=1$.

## Key Points and Properties

Several consequences follow at once. First, $\det(A)=0$ iff $A$ is not invertible, linking the determinant to invertibility and to the solution structure of linear systems. Second, taking $B=A^{-1}$ in Axiom 2 gives $\det(A^{-1})=1/\det(A)$, so a nonsingular matrix never has determinant zero. Third, a zero row forces $\det(A)=0$, and swapping two rows changes the sign of the determinant. The full catalogue of such rules appears in [Determinant Properties and the Adjugate Matrix](determinant-properties-adjugate.md).

It is worth stressing that the two axioms determine $\det$ uniquely. Every other method of computation — cofactor expansion or the Leibniz formula — is merely an equivalent algorithm consistent with these axioms, and each is treated separately below.

## Examples

Let $A=\begin{bmatrix} 2 & 5 \\ 3 & 4 \end{bmatrix}$. It is not triangular, but the row operation $R_2\to R_2-\tfrac{3}{2}R_1$ turns it into $\begin{bmatrix} 2 & 5 \\ 0 & 4-\tfrac{15}{2} \end{bmatrix}$. A row addition leaves the determinant unchanged, so by Axiom 1,

\[
\det(A)=2\cdot\left(4-\tfrac{15}{2}\right)=2\cdot\left(-\tfrac{7}{2}\right)=-7.
\]

To test multiplicativity, take $B=\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$ with $\det(B)=2$. Then $AB=\begin{bmatrix} 2 & 10 \\ 3 & 8 \end{bmatrix}$ has determinant $16-30=-14=\det(A)\det(B)$.

## Related

- [Minors, Cofactors, and Cofactor Expansion](cofactor-expansion.md)
- [Determinant Properties and the Adjugate Matrix](determinant-properties-adjugate.md)
- [Permutations, Inversions, and the Leibniz Formula](leibniz-formula.md)
