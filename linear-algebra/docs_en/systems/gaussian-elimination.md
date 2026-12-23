# Gaussian Elimination, REF and RREF

> Linear Systems and Matrices · Linear Systems and Gaussian Elimination  
> Lecture notes: Chapter 2 §1, §2  
> Original PDFs: [Chapter 2 PDF](../assets/files/Lecture%20Notes/chapter%202.pdf)

Gaussian elimination is the standard procedure for turning any matrix into a "staircase" shape, and it yields a systematic method for solving linear systems. The idea is to use elementary row operations to clear the entries below (and then above) each leading entry, reducing the augmented matrix to its simplest form so the solution can be read off directly. This page covers leading entries, row echelon form (REF), reduced row echelon form (RREF), and the forward and backward sweeps.

## Definitions

For a row $R_i$ of a matrix $A$, its leftmost nonzero entry is the **leading entry**, and the zeros before it are the **leading zeros**.

A matrix $A$ is in **row echelon form (REF)** if: (i) whenever $R_i\ne(0,\dots,0)$, every later row $R_j$ with $j>i$ has strictly more leading zeros than $R_i$; and (ii) whenever $R_i=(0,\dots,0)$, every later row $R_j$ with $j>i$ is also a zero row.

If in addition: (i) each leading entry equals $1$ (such an entry is a **pivot**); and (ii) each pivot is the only nonzero entry of its column, then $A$ is in **reduced row echelon form (RREF)**.

**Gaussian elimination (forward elimination)**: if $A$ is not in REF, process $R_1,R_2,R_3,\dots$ in order with EROs to reach REF. **Gauss–Jordan elimination (backward elimination)**: if $A$ is in REF but not RREF, process $R_n,R_{n-1},\dots$ in reverse to reach RREF.

## Key Points and Properties

- The choice of EROs is **not unique**, and consequently the resulting REF is **not unique**: the same matrix can have several different row echelon forms.
- The RREF, however, **is unique**: no matter which sequence of EROs is used, the final reduced row echelon form is the same (lecture §2.2). This makes RREF a canonical form of a matrix, useful for deciding rank, computing inverses, and more.
- Both REF and RREF have an upper-triangular structure (in the square case), and the pivot positions are fixed once they are determined.

## Examples

Start from the augmented matrix

\[
\tilde{A}=\begin{bmatrix}1&2&1&4\\2&4&3&9\\0&1&1&3\end{bmatrix}
\]

and apply $E_2\to E_2-2E_1$:

\[
\begin{bmatrix}1&2&1&4\\0&0&1&1\\0&1&1&3\end{bmatrix}.
\]

Swapping the second and third rows gives the row echelon form

\[
\begin{bmatrix}1&2&1&4\\0&1&1&3\\0&0&1&1\end{bmatrix}.
\]

Now sweep backward: $E_2\to E_2-E_3$, $E_1\to E_1-E_3$, then $E_1\to E_1-2E_2$, producing the RREF

\[
\begin{bmatrix}1&0&0&1\\0&1&0&2\\0&0&1&1\end{bmatrix},
\]

so $x=(1,2,1)^T$.

## Related

- [Linear Systems and Matrix Representation](linear-systems.md)
- [Solution Sets and Homogeneous Systems](solution-structure.md)
- [Inverse Matrices and Elementary Matrices](inverse-and-elementary.md)
