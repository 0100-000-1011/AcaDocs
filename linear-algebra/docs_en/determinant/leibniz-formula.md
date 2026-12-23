# Permutations, Inversions, and the Leibniz Formula

> Determinants · Properties and the Leibniz Formula  
> Lecture notes: Chapter 15  
> Original PDFs: [Chapter 15 PDF](../assets/files/Lecture%20Notes/chapter%2015.pdf)

Cofactor expansion is recursive, and expanding layer by layer is expensive. The Leibniz formula gives a flat, explicit expression instead: the determinant is a sum of $n!$ terms, each the product of $n$ entries taken from distinct rows and distinct columns, carrying a sign determined by a permutation. This is the combinatorial essence of the determinant, and it explains why permutation signs and inversion counts matter at all.

## Definitions

- A **permutation** $\vec{\sigma}=(\sigma_1,\sigma_2,\ldots,\sigma_n)$ of $(1,\ldots,n)$ is a tuple with $\{\sigma_1,\ldots,\sigma_n\}=\{1,\ldots,n\}$.
- Its **sign** is $\tau(\vec{\sigma})=(-1)^m$, where $m$ is the number of transpositions needed to turn $(1,\ldots,n)$ into $\vec{\sigma}$; only the parity of $m$ matters, giving $\pm1$ (also written $\operatorname{sgn}(\vec{\sigma})$).
- The associated **monomial** is $f(\vec{\sigma})=\tau(\vec{\sigma})\,a_{\sigma_1 1}a_{\sigma_2 2}\cdots a_{\sigma_n n}$, i.e. column $j$ contributes the entry in row $\sigma_j$.

## Key Points and Properties

**The Leibniz formula.** For any $A\in\mathbb{R}^{n\times n}$,

\[
\det(A)=\sum_{\vec{\sigma}}f(\vec{\sigma}),
\]

the sum running over all $n!$ permutations of $(1,\ldots,n)$. Each term takes exactly one entry from each column, and hence automatically one from each row as well, since $\vec{\sigma}$ is a bijection; the sign is $+1$ or $-1$ according to whether the permutation is even or odd.

This explicit formula is fully consistent with everything established earlier. For a triangular $A$ only the identity permutation $\vec{\sigma}=(1,2,\ldots,n)$ contributes, giving the product of the diagonal entries — axiom 1. Verifying $\det(AB)=\det(A)\det(B)$ amounts to using that permutations compose and that signs multiply. The formula also shows $\det(A)=\det(A^T)$ directly: transposing swaps "row permutations" for "column permutations" without changing signs. For $n=2$ it reduces to $\det(A)=a_{11}a_{22}-a_{12}a_{21}$, and for $n=3$ to the sum of six monomials, i.e. the familiar diagonal-rule expansion.

## Example

Take $A=\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$ and verify with the Leibniz formula that $\det(A)=-3$.

The signs: the identity permutation has $\tau=+1$; among the others $(2,1,3)$, $(1,3,2)$, $(3,2,1)$ are odd while $(2,3,1)$, $(3,1,2)$ are even. Term by term,

\[
\det(A)=1\cdot5\cdot10-1\cdot6\cdot8-2\cdot4\cdot10+2\cdot6\cdot7+3\cdot4\cdot8-3\cdot5\cdot7 .
\]

That is $50-48-80+84+96-105=-3$, matching the value from cofactor expansion.

A remark on why the signs behave: reading a permutation as a rearrangement of columns, each transposition flips the sign, so only the parity survives. That is the whole content of "the determinant is alternating in the columns", which in turn is why a repeated column forces the determinant to vanish.

## Related

- [Axiomatic Definition of the Determinant](determinant-axioms.md)
- [Cofactors, Cofactor Expansion along a Row](cofactor-expansion.md)
- [Determinant Properties and the Adjugate](determinant-properties-adjugate.md)
