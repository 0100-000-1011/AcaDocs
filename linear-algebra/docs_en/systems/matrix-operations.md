# Matrix Addition, Scalar Multiplication, and Multiplication

> Linear Systems and Matrices · Matrix Operations and Inverses  
> Lecture notes: Chapter 3 §1, §2, §3  
> Original PDFs: [Chapter 3 PDF](../assets/files/Lecture%20Notes/chapter%203.pdf)

A matrix is more than shorthand for a linear system: it is itself an object that can be added, scaled, and multiplied. Addition and scalar multiplication provide a vector-space-like linear structure, while multiplication defines composition and is the shared language of linear transformations, inverses, and factorizations. This page presents these three operations and their algebraic rules, with special attention to the fact that multiplication is **not commutative**—unlike ordinary numbers.

## Definitions

For $A,B\in\mathbb{R}^{m\times n}$: $A=B$ exactly when $a_{ij}=b_{ij}$ for all $i,j$; **addition** is $A+B=[a_{ij}+b_{ij}]$; **scalar multiplication** is $\alpha A=[\alpha a_{ij}]$. If every $a_{ij}=0$, then $A=O$ is the zero matrix.

A **column vector** $a=\begin{bmatrix}a_1\\ \vdots\\ a_n\end{bmatrix}$ lies in $\mathbb{R}^{n\times1}=\mathbb{R}^n$, while a **row vector** $\bar{a}=\begin{bmatrix}a_1&\cdots&a_n\end{bmatrix}$ lies in $\mathbb{R}^{1\times n}$.

**Matrix multiplication**: for $A\in\mathbb{R}^{m\times n}$ and $B\in\mathbb{R}^{n\times\ell}$, writing $B$ by columns as $B=[b_1\ \cdots\ b_\ell]$, define

\[
AB=A[b_1\ \cdots\ b_\ell]=[Ab_1\ \cdots\ Ab_\ell]\in\mathbb{R}^{m\times\ell}.
\]

Its $(i,j)$ entry is a row-column dot product: if $C=AB$ then $c_{ij}=\bar{a}_i\cdot b_j=a_{i1}b_{1j}+\cdots+a_{in}b_{nj}$.

## Key Points and Properties

**Addition and scalar multiplication** ($A,B,C\in\mathbb{R}^{m\times n}$, $\alpha,\beta\in\mathbb{R}$): (i) $A+B=B+A$; (ii) $(A+B)+C=A+(B+C)$; (iii) $\alpha(A+B)=\alpha A+\alpha B$; (iv) $\alpha(\beta A)=(\alpha\beta)A$; (v) $(\alpha+\beta)A=\alpha A+\beta A$.

**Two ways to compute a matrix-vector product**: (i) row by row, the $i$-th entry of $Ab$ is $a_{i1}b_1+\cdots+a_{in}b_n$; (ii) by columns, $Ab=b_1a_1+\cdots+b_na_n$. For $A\in\mathbb{R}^{m\times n}$, $x,y\in\mathbb{R}^n$, $\alpha\in\mathbb{R}$ we have $A(x+y)=Ax+Ay$ and $A(\alpha x)=(\alpha A)x=\alpha(Ax)$.

**Rules of multiplication**: $AB$ is defined exactly when the number of columns of $A$ equals the number of rows of $B$; multiplication is associative, $(AB)C=A(BC)$, distributive ($A(B+C)=AB+AC$ and $(A+B)C=AC+BC$), and respects scalars, $\alpha(AB)=(\alpha A)B=A(\alpha B)$. Two caveats: (i) in general $AB\ne BA$; (ii) $AB=O$ does **not** force $A=O$ or $B=O$.

## Examples

Let $A=\begin{bmatrix}1&2\\0&1\end{bmatrix}$ and $B=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. Then

\[
AB=\begin{bmatrix}1\cdot0+2\cdot1&1\cdot1+2\cdot0\\0\cdot0+1\cdot1&0\cdot1+1\cdot0\end{bmatrix}
=\begin{bmatrix}2&1\\1&0\end{bmatrix},
\]

whereas

\[
BA=\begin{bmatrix}0&1\\1&0\end{bmatrix}\begin{bmatrix}1&2\\0&1\end{bmatrix}
=\begin{bmatrix}0&1\\1&2\end{bmatrix}.
\]

Since $AB\ne BA$, matrix multiplication is generally not commutative.

## Related

- [Special Matrices and Transpose](special-matrices-transpose.md)
- [Inverse Matrices and Elementary Matrices](inverse-and-elementary.md)
- [Linear Systems and Matrix Representation](linear-systems.md)
