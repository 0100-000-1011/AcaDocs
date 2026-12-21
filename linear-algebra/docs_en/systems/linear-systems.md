# Linear Systems and Matrix Representation

> Linear Systems and Matrices · Linear Systems and Gaussian Elimination  
> Lecture notes: Chapter 1 §1, §2, §3  
> Original PDFs: [Chapter 1 PDF](../assets/files/Lecture%20Notes/chapter%201.pdf)

A linear system is the most basic object in linear algebra: several linear equations to be satisfied by the same unknowns at once. Once the coefficients are collected into a matrix, solving the system becomes the study of a single matrix equation, and this framing drives the later notions of rank, determinant, inverse, and subspaces. This page introduces the vocabulary, the matrix notation, and the idea of "equivalent" systems that runs through the whole course.

## Definitions

A **linear system** with $m$ equations and $n$ unknowns has the form

$$
\begin{cases}
a_{11}x_1+\cdots+a_{1n}x_n=b_1\\
\quad\vdots\\
a_{m1}x_1+\cdots+a_{mn}x_n=b_m
\end{cases}
$$

and is called an $m\times n$ system; the set of all vectors $(x_1,\dots,x_n)$ that satisfy it is its **solution set**. A system is **overdetermined** when $m>n$ and **underdetermined** when $m<n$.

Collecting the coefficients and constants into arrays lets us write the system as $Ax=b$, with **coefficient matrix** $A\in\mathbb{R}^{m\times n}$ and right-hand side $b\in\mathbb{R}^{m\times 1}$. The stacked array $\tilde{A}=[A\mid b]$ is the **augmented matrix**. Two matrices are **row equivalent**, written $A\sim B$, when one can be turned into the other by elementary row operations (EROs).

## Key Points and Properties

- **Equivalent systems**: two linear systems are *equivalent* when they have exactly the same solution set. Equivalent systems need not share the same $m\times n$ size.
- **Three equivalence-preserving operations**: (i) interchange equations $i$ and $j$ ($E_i\leftrightarrow E_j$); (ii) multiply equation $i$ by a nonzero $\alpha$ ($E_i\to\alpha E_i$); (iii) add $\beta$ times equation $j$ to equation $i$ ($E_i\to E_i+\beta E_j$). Any combination of these still preserves equivalence.
- **Equivalence through the augmented matrix**: let $\tilde{A}=[A\mid b]$ and $\tilde{A}'=[A'\mid b']$. By the lecture result, $\tilde{A}\sim\tilde{A}'$ implies $Ax=b$ is equivalent to $A'x=b'$, so all analysis can be carried out on $\tilde{A}$.

## Examples

Consider

$$
\begin{cases}
x_1+2x_2=3\\
2x_1+5x_2=8
\end{cases}
$$

with coefficient and augmented matrices

$$
A=\begin{bmatrix}1&2\\2&5\end{bmatrix},\qquad
\tilde{A}=\begin{bmatrix}1&2&3\\2&5&8\end{bmatrix}.
$$

Applying $E_2\to E_2-2E_1$ gives $\begin{bmatrix}1&2&3\\0&1&2\end{bmatrix}$, so $x_2=2$ and back-substitution yields $x_1=3-2\cdot 2=-1$. The unique solution is $(-1,2)^T$. Only equivalence-preserving operations were used, so the simplified system has the same solution set.

## Related

- [Gaussian Elimination, REF and RREF](gaussian-elimination.md)
- [Solution Sets and Homogeneous Systems](solution-structure.md)
- [Matrix Addition, Scalar Multiplication, and Multiplication](matrix-operations.md)
