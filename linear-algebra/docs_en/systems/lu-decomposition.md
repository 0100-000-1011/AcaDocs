# Permutation, Triangular Matrices, and LU Decomposition

> Linear Systems and Matrices · Invertibility and LU Decomposition  
> Lecture notes: Chapter 6 §1, §2, §3  
> Original PDFs: [Chapter 6 PDF](../assets/files/Lecture%20Notes/chapter%206.pdf)

Triangular shape turns solving a system into one forward substitution and one back substitution, so it is natural to aim at splitting a matrix into two triangular factors. This page introduces permutation matrices, whose only job is to reorder rows, explains why triangular matrices are closed under multiplication, and presents the factorization $A=LU$ together with its link to elimination.

## Definitions

A matrix $P \in \mathbb{R}^{n\times n}$ is a **permutation matrix** if it can be obtained from $I$ by a sequence of row swaps (§ 6.1). Equivalently, every row and every column of $P$ contains exactly one $1$ and zeros elsewhere. Multiplying by $P$ on the right permutes the columns of $A$; multiplying on the left permutes its rows.

Let $A \in \mathbb{R}^{n\times n}$. If $a_{ij}=0$ whenever $i>j$, then $A$ is **upper triangular**; if $a_{ij}=0$ whenever $i<j$, then $A$ is **lower triangular** (§ 6.2). Diagonal matrices belong to both classes, and every REF or RREF matrix is upper triangular.

If a square matrix $A$ can be written as $A=LU$ with $L$ lower triangular and $U$ upper triangular, this is called an **LU decomposition** of $A$ (§ 6.3).

## Key Points and Properties

The inverse of a permutation matrix is its transpose: $P^{-1}=P^{T}$ (§ 6.1). The intuitive reason is that "undoing a shuffle" is just shuffling once more; along the same lines one sees that $P$ is orthogonal and that $P^{T}$ is again a permutation matrix.

Triangular matrices are closed under multiplication: a product of two upper triangular matrices is upper triangular, and likewise for lower triangular factors (§ 6.2). For an entry with $i>j$, the term $a_{ik}b_{kj}$ can be nonzero only if $k\ge i$ (else $a_{ik}=0$) and $k\le j$ (else $b_{kj}=0$); since $i>j$ these two conditions cannot both hold, so the entry vanishes. By induction, every positive power of a triangular matrix stays triangular, and a product of unit lower triangular matrices is again unit lower triangular.

The point of an LU decomposition is that it records an elimination run. If $A$ can be reduced to upper triangular form $U$ using only "add a multiple of one row to a row below it" — no row swaps, no scaling — then depositing each multiplier in the appropriate slot of a unit lower triangular matrix produces $L$. Solving $A\mathbf{x}=\mathbf{b}$ then splits into $L\mathbf{y}=\mathbf{b}$, solved top-down by forward substitution, followed by $U\mathbf{x}=\mathbf{y}$, solved bottom-up by back substitution. A general matrix may need pivoting first, and the decomposition takes the form $PA=LU$, with $P$ recording the swaps.

## Examples

Consider

\[
A=\begin{bmatrix}2&1&1\\4&3&3\\8&7&9\end{bmatrix}.
\]

Elimination uses $R_2\to R_2-2R_1$ and $R_3\to R_3-4R_1$, and the multipliers $2,4$ go into the first column of $L$. This gives $\begin{bmatrix}2&1&1\\0&1&1\\0&3&5\end{bmatrix}$; then $R_3\to R_3-3R_2$ contributes the multiplier $3$. Hence

\[
L=\begin{bmatrix}1&0&0\\2&1&0\\4&3&1\end{bmatrix},\qquad U=\begin{bmatrix}2&1&1\\0&1&1\\0&0&2\end{bmatrix}.
\]

A quick check on the third row of $LU$: $4\cdot(2,1,1)+3\cdot(0,1,1)+1\cdot(0,0,2)=(8,7,9)$, matching $A$.

## Related

- [Equivalent Characterizations of Invertibility](nonsingular-equivalences.md)
- [Gaussian Elimination, REF and RREF](gaussian-elimination.md)
- [Inverse Matrices and Elementary Matrices](inverse-and-elementary.md)
