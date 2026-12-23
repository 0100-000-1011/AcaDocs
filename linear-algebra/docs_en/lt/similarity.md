# Similar Matrices and Change of Basis

> Linear Transformations · Matrix Representation and Similarity  
> Lecture notes: Chapter 17 §3  
> Original PDFs: [Chapter 17 PDF](../assets/files/Lecture%20Notes/chapter%2017.pdf)

Describe the same linear transformation in another basis and its matrix changes. These seemingly different matrices describe one and the same object, so they ought to share everything intrinsic to the map: rank, determinant, trace, eigenvalues. Grouping them into a single class gives the notion of similar matrices, and the invertible matrix connecting them is essentially a ledger of coordinate conversion.

## Definitions

Let $L:V\to V$ and let $V$ have two bases $P=\{\gamma_1,\ldots,\gamma_n\}$ and $Q=\{\delta_1,\ldots,\delta_n\}$. Suppose $[L(v)]_P=A[v]_P$ in the basis $P$ and $[L(v)]_Q=B[v]_Q$ in the basis $Q$, and let $S$ convert $P$-coordinates to $Q$-coordinates, so that for every $v$

\[
[v]_Q=S\,[v]_P.
\]

Then the two matrices satisfy (§ 17.3)

\[
B=S\,A\,S^{-1}.
\]

If some invertible $S$ makes $B=SAS^{-1}$, the matrices $A$ and $B$ are called **similar**, written $A\sim B$ (§ 17.3).

The form $B=SAS^{-1}$ above uses $S$ mapping $P$-coordinates to $Q$-coordinates. Some texts reverse the direction, taking $S$ to map $Q$-coordinates to $P$-coordinates, in which case the conclusion reads $B=S^{-1}AS$. The two conventions differ by an inverse and say the same thing; this page consistently uses $B=SAS^{-1}$ with "$S$: $P$-coordinates $\to$ $Q$-coordinates."

## Key Points and Properties

The derivation is three lines, but the direction in each must be watched. From $[v]_Q=S[v]_P$ we also get $[L(v)]_Q=S[L(v)]_P$ — the same $S$, since conversion depends only on the vector, not on whether it is $v$ or $L(v)$. Substituting into the relation in $Q$,

\[
B\,S\,[v]_P=[L(v)]_Q=S\,[L(v)]_P=S\,A\,[v]_P.
\]

This holds for every $[v]_P$, so $BS=SA$. Since $S$ is invertible (both lists are independent, and a conversion matrix between bases must be invertible), right-multiplying by $S^{-1}$ gives $B=SAS^{-1}$.

Similarity is an equivalence relation: reflexive ($S=I$), symmetric ($B=SAS^{-1}$ yields $A=S^{-1}BS$), and transitive ($B=S_1AS_1^{-1}$ and $C=S_2BS_2^{-1}$ yield $C=(S_2S_1)A(S_2S_1)^{-1}$). This is what makes classification up to similarity legitimate.

The most useful consequence is invariance. From $B=SAS^{-1}$ and multiplicativity of the determinant,

\[
\det B=\det S\cdot\det A\cdot\det S^{-1}=\det A.
\]

Likewise $B^k=SA^kS^{-1}$, so trace, rank, and characteristic polynomial all agree — the last because $\det(\lambda I-B)=\det(S(\lambda I-A)S^{-1})=\det(\lambda I-A)$. This is the quantitative form of "the basis changed but the map did not." Conversely, differing determinants or traces are enough to prove two matrices are not similar.

## Examples

Take $A=\begin{bmatrix}2&1\\1&-1\end{bmatrix}$, the matrix of $L(x,y)=(2x+y,\ x-y)$. Let $P$ be the standard basis and $Q=\left\{v_1=\begin{bmatrix}1\\1\end{bmatrix},\ v_2=\begin{bmatrix}1\\-1\end{bmatrix}\right\}$. The conversion matrix satisfies $[v]_Q=S[v]_P$; since $[v]_P$ is just $v$ and the coefficients in $Q$ come from solving a system, we obtain

\[
S=\begin{bmatrix}0.5&0.5\\0.5&-0.5\end{bmatrix},\qquad S^{-1}=\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
\]

A direct computation gives

\[
SAS^{-1}=\begin{bmatrix}0.5&0.5\\0.5&-0.5\end{bmatrix}\begin{bmatrix}2&1\\1&-1\end{bmatrix}\begin{bmatrix}1&1\\1&-1\end{bmatrix}=\begin{bmatrix}1.5&1.5\\1.5&-0.5\end{bmatrix}=B.
\]

Both matrices have determinant $-3$ and trace $1$, in agreement with invariance. By contrast $\begin{bmatrix}1&0\\0&-3\end{bmatrix}$ is not similar to $A$, since its trace is $-2\ne 1$.

## Related

- [Matrix Representation of Linear Transformations](matrix-representation.md)
- [Coordinate Vectors and Transition Matrices](../spaces/coordinates-and-transition.md)
- [Eigenvalues and the Characteristic Equation](../eigen/eigenvalues-and-characteristic-equation.md)
