# Special Matrices and Transpose

> Linear Systems and Matrices · Matrix Operations and Inverses  
> Lecture notes: Chapter 3 §4, §5  
> Original PDFs: [Chapter 3 PDF](../assets/files/Lecture%20Notes/chapter%203.pdf)

A family of specially structured matrices recurs throughout computation: diagonal, identity, and triangular matrices, as well as symmetric and skew-symmetric ones. Their structure simplifies multiplication, inversion, and factorization. The **transpose**—which swaps rows and columns—is the tool that expresses symmetry. This page covers these matrices, matrix powers and partitioning, and the rules of the transpose.

## Definitions

For $A\in\mathbb{R}^{n\times n}$, if $a_{ij}=0$ whenever $i\ne j$ then $A$ is a **diagonal matrix**. When every diagonal entry is $1$, $A$ is the **identity matrix**, written $I_n$.

Writing a matrix in blocks, $\begin{bmatrix}A_{11}&\cdots&A_{1t}\\ \vdots\\ A_{s1}&\cdots&A_{st}\end{bmatrix}$ where each $A_{ij}$ is itself a matrix, is a **partition** of the matrix and each $A_{ij}$ is a **block**.

**Transpose**: for $A=\begin{bmatrix}a_1&\cdots&a_n\end{bmatrix}=\begin{bmatrix}\bar{a}_1\\ \vdots\\ \bar{a}_m\end{bmatrix}\in\mathbb{R}^{m\times n}$, its transpose is $A^T=\begin{bmatrix}a_1^T\\ \vdots\\ a_n^T\end{bmatrix}=\begin{bmatrix}\bar{a}_1^T&\cdots&\bar{a}_m^T\end{bmatrix}\in\mathbb{R}^{n\times m}$, i.e. rows and columns are exchanged.

For $A\in\mathbb{R}^{n\times n}$: if $a_{ij}=a_{ji}$ then $A$ is **symmetric**; if $a_{ij}=-a_{ji}$ then $A$ is **skew-symmetric**.

## Key Points and Properties

- **Identity and zero matrices**: for $A\in\mathbb{R}^{m\times n}$, $AI_n=I_mA=A$ and $AO=OA=O$.
- **Block operations**: $A[B_1\mid B_2]=[AB_1\mid AB_2]$; $\begin{bmatrix}A_1\\ A_2\end{bmatrix}B=\begin{bmatrix}A_1B\\ A_2B\end{bmatrix}$; $[A_1\mid A_2]\begin{bmatrix}B_1\\ B_2\end{bmatrix}=A_1B_1+A_2B_2$. In general each block may be treated as a single entry, so all matrix rules extend, and $O$ and $I$ blocks may be inserted to simplify computation.
- **Transpose rules**: (i) if $A=B^T$ then $a_{ij}=b_{ji}$; (ii) $(A+B)^T=A^T+B^T$; (iii) $(\alpha A)^T=\alpha A^T$; (iv) $(A^T)^T=A$; (v) **the order reverses**: $(AB)^T=B^TA^T$, generally $\ne A^TB^T$.
- **Symmetry**: $A$ is symmetric $\iff A=A^T$. For any $A\in\mathbb{R}^{m\times n}$, both $A^TA$ and $AA^T$ are symmetric.
- **Skew-symmetry**: $A$ is skew-symmetric $\iff A=-A^T$. Moreover every $A\in\mathbb{R}^{n\times n}$ splits uniquely as $A=S+Q$ with $S=S^T$ and $Q=-Q^T$.

## Examples

Take $A=\begin{bmatrix}1&2&3\\0&4&5\end{bmatrix}$. Its transpose is

$$
A^T=\begin{bmatrix}1&0\\2&4\\3&5\end{bmatrix}.
$$

Computing $A^TA$:

$$
A^TA=\begin{bmatrix}1&0\\2&4\\3&5\end{bmatrix}\begin{bmatrix}1&2&3\\0&4&5\end{bmatrix}
=\begin{bmatrix}1&2&3\\2&20&26\\3&26&34\end{bmatrix},
$$

and the off-diagonal pairs $(1,2)/(2,1)$, $(1,3)/(3,1)$, $(2,3)/(3,2)$ agree, confirming that $A^TA$ is symmetric.

## Related

- [Matrix Addition, Scalar Multiplication, and Multiplication](matrix-operations.md)
- [Inverse Matrices and Elementary Matrices](inverse-and-elementary.md)
- [Permutation, Triangular Matrices, and LU Decomposition](lu-decomposition.md)
