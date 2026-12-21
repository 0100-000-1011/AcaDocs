# Equivalent Characterizations of Invertibility

> Linear Systems and Matrices · Invertibility and LU Decomposition  
> Lecture notes: Chapter 5 §1, §2, §3  
> Original PDFs: [Chapter 5 PDF](../assets/files/Lecture%20Notes/chapter%205.pdf)

Deciding whether a square matrix is invertible does not require actually computing its inverse. The final shape of a row reduction, the solution set of a homogeneous system, and a product of elementary matrices look like unrelated objects, yet each of them reports the same property from a different angle. This page assembles them into a single equivalence chain and highlights the surprising fact that a one-sided inverse is automatically two-sided.

## Definitions

Let $A \in \mathbb{R}^{n\times n}$. If $A^{-1}$ exists, $A$ is **nonsingular**; otherwise it is **singular** (§ 4.1). A matrix $B$ of the same size with $AB=I$ is called a right inverse of $A$, and one with $BA=I$ a left inverse. The definition demands both, but the next section shows that in the square case this extra assumption is redundant.

## Key Points and Properties

For $A \in \mathbb{R}^{n\times n}$ the following are equivalent (§ 5.1, § 5.3): $A$ is nonsingular; $A\mathbf{x}=\emptyset$ has only the solution $\mathbf{x}=\emptyset$; $A\sim I$, meaning $A$ is row equivalent to the identity; some product of elementary matrices satisfies $E_k\cdots E_1A=I$; $A$ has a right inverse; $A$ has a left inverse. Here $\emptyset$ denotes the zero element, not the empty set.

The engine of the argument is row reduction plus counting. If $A\mathbf{x}=\emptyset$ has only the zero solution, the RREF has no free variables, so all $n$ columns are pivot columns and the RREF must be $I$. Conversely, if $A\sim I$ then $A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}$ is a product of elementary matrices; each factor is invertible, hence so is the product.

That one side implies the other deserves separate mention. Suppose $AB=I$ while $A$ is singular, and let $R$ be the RREF of $A$. Since not all $n$ columns can be pivots, $R$ has a zero row. Writing $R=E_k\cdots E_1A$, we get $RB=E_k\cdots E_1AB=E_k\cdots E_1$, whose left side has a zero row while the right side is invertible — a contradiction. So $A$ is nonsingular, and then $B=A^{-1}AB=A^{-1}$. Thus $AB=I$ and $BA=I$ imply each other. A further consequence is that invertibility is multiplicative: $AB$ is nonsingular exactly when both $A$ and $B$ are (§ 5.3).

## Examples

Let $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$. The homogeneous system $A\mathbf{x}=\emptyset$ has the nonzero solution $\mathbf{x}=\begin{bmatrix}2\\-1\end{bmatrix}$, since both rows have zero dot product with it, so $A$ is singular. Row reduction gives $\begin{bmatrix}1&2\\0&0\end{bmatrix}$, which has only one pivot column and can never reach $I$ — two tests, one verdict.

Now consider the upper triangular $C=\begin{bmatrix}1&2\\0&3\end{bmatrix}$. Its two diagonal entries are nonzero, one scaling and one elimination step bring it to $I$, and $C\mathbf{x}=\emptyset$ forces $\mathbf{x}=\emptyset$. Hence $C$ is nonsingular, with

$$
C^{-1}=\begin{bmatrix}1&-\frac{2}{3}\\ 0&\frac{1}{3}\end{bmatrix}.
$$

## Related

- [Inverse Matrices and Elementary Matrices](inverse-and-elementary.md)
- [Null Space, Column Space, and Finding Bases](../spaces/nullspace-and-columnspace.md)
- [Gaussian Elimination, REF and RREF](gaussian-elimination.md)
