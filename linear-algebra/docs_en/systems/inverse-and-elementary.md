# Inverse Matrices and Elementary Matrices

> Linear Systems and Matrices · Matrix Operations and Inverses  
> Lecture notes: Chapter 4 §1, §2, §3  
> Original PDFs: [Chapter 4 PDF](../assets/files/Lecture%20Notes/chapter%204.pdf)

Matrices have no division, yet a square matrix that can be "cancelled" under multiplication behaves much like a nonzero number. This page gives the definition of an inverse, records its uniqueness and its algebraic rules, and explains why an elementary row operation is nothing but multiplication on the left by an invertible matrix. That correspondence is the principle behind the standard inverse algorithm and a tool for testing invertibility later.

## Definitions

Let $A \in \mathbb{R}^{n\times n}$. A matrix $B \in \mathbb{R}^{n\times n}$ is an **inverse** of $A$ if $AB=BA=I$; it is written $B=A^{-1}$ (§ 4.1). A square matrix possessing an inverse is **nonsingular**; one without is **singular**. The definition asks for both products to equal $I$, although later we shall see that for square matrices one side suffices.

If $I$ becomes $E$ after a single elementary row operation, then $E$ is an **elementary matrix** (§ 4.2). There are three kinds: swapping two rows, multiplying a row by a nonzero scalar $\alpha$, and adding $\beta$ times one row to another.

## Key Points and Properties

An inverse, when it exists, is unique (§ 4.1). Indeed, if $B_1A=I$ and $AB_2=I$, then $B_1=B_1I=B_1(AB_2)=(B_1A)B_2=B_2$. Uniqueness immediately yields $(A^{-1})^{-1}=A$ and the symmetry "$B=A^{-1}$ implies $A=B^{-1}$".

The arithmetic rules mirror the transpose rules line by line: $(\alpha A)^{-1}=\frac{1}{\alpha}A^{-1}$ for $\alpha\neq 0$, $(A^{T})^{-1}=(A^{-1})^{T}$, and $(AB)^{-1}=B^{-1}A^{-1}$. The reversal of order in the last identity is essential; for sums there is no rule at all, and in general $(A+B)^{-1}\neq A^{-1}+B^{-1}$ (§ 4.1).

The role of elementary matrices compresses into one sentence: **multiplying on the left performs a row operation.** If a row operation turns $I$ into $E$, then for every $A$ the product $EA$ is exactly the result of applying that same operation to $A$ (§ 4.2). Hence a chain of operations corresponds to multiplying on the left by $E_k\cdots E_2E_1$. Every elementary matrix is invertible, and its inverse is again elementary of the same type: a swap is its own inverse, multiplying by $\alpha$ is undone by $1/\alpha$, and adding $\beta$ times a row is undone by subtracting it (§ 4.3).

## Examples

Take $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$ and work on $[A \mid I]$. First $R_2\to R_2-3R_1$ gives $\begin{bmatrix}1&2&1&0\\0&-2&-3&1\end{bmatrix}$; then $R_2\to-\frac{1}{2}R_2$ gives $\begin{bmatrix}1&2&1&0\\0&1&\frac{3}{2}&-\frac{1}{2}\end{bmatrix}$; finally $R_1\to R_1-2R_2$ gives $\begin{bmatrix}1&0&-2&1\\0&1&\frac{3}{2}&-\frac{1}{2}\end{bmatrix}$. The right half is

$$
A^{-1}=\begin{bmatrix}-2&1\\ \frac{3}{2}&-\frac{1}{2}\end{bmatrix},
$$

and $AA^{-1}=I$ is confirmed by direct multiplication. Writing the three operations as $E_1,E_2,E_3$, we have $E_3E_2E_1A=I$, so $A^{-1}=E_3E_2E_1$. The inverse is itself a product of elementary matrices, which is precisely why the condition $A\sim I$ can serve as an invertibility test.

## Related

- [Equivalent Characterizations of Invertibility](nonsingular-equivalences.md)
- [Gaussian Elimination, REF and RREF](gaussian-elimination.md)
- [Special Matrices and Transpose](special-matrices-transpose.md)
