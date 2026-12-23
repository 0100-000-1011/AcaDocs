# Orthogonal Matrices

> Orthogonality and Inner Product Spaces · Inner Product Spaces and Orthonormal Bases  
> Lecture notes: Chapter 20 §5  
> Original PDFs: [Chapter 20 PDF](../assets/files/Lecture%20Notes/chapter%2020.pdf)

An orthogonal matrix is what you get by stacking an orthonormal basis of $\mathbb{R}^n$ into the columns of a square matrix. It is equivalent to a matrix that preserves inner products, and therefore represents rotations and reflections.

## Definition

If $\{u_1,\dots,u_n\}$ is an orthonormal basis of $\mathbb{R}^n$, set

\[
Q=[\,u_1\ \cdots\ u_n\,]\in\mathbb{R}^{n\times n}.
\]

Then $Q$ is an **orthogonal matrix**.

The name is slightly misleading: the columns of the matrix are mutually orthogonal, not the matrix itself.

## Key Points and Properties

**Criterion: $Q^{-1}=Q^T$.** By definition the $(i,j)$ entry of $Q^TQ$ is $\langle u_i,u_j\rangle=\delta_{ij}$, so

\[
Q^TQ=I ,
\]

i.e. $Q^{-1}=Q^T$. Conversely, if $Q^TQ=I$ then the columns are orthonormal, hence a basis, so $Q$ is orthogonal. The criterion turns orthogonality into a single matrix multiplication.

**From $Q^TQ=I$ to $QQ^T=I$.** For square matrices a left inverse is a right inverse, so the **rows** of an orthogonal matrix are orthonormal too. This is easy to forget: $Q$ is orthogonal exactly when $Q^T$ is.

**Inner products are preserved.** For any $x,y$,

\[
\langle Qx,Qy\rangle=(Qx)^T(Qy)=x^TQ^TQy=x^Ty=\langle x,y\rangle .
\]

Taking $x=y$ gives $\lVert Qx\rVert=\lVert x\rVert$: lengths are unchanged. Geometrically, an orthogonal map is a rigid motion — a rotation, a reflection, or a composite of those.

**Angles are preserved, hence so are orthogonal complements, projections, and least-squares geometry.** Since the inner product does not change, $x\perp y\iff Qx\perp Qy$, and orthogonal complements map to orthogonal complements. This is why the $Q$ in a QR decomposition lets the least-squares problem keep its residual length.

**The determinant is $\pm1$.** Taking determinants in $Q^TQ=I$ gives $(\det Q)^2=1$, so $\det Q=\pm1$. The value $+1$ corresponds to a rotation (orientation preserved) and $-1$ to a map containing a reflection (orientation reversed).

**Orthonormal columns give coordinates for free.** If the columns of $Q$ form an orthonormal basis, then $[x]_Q=Q^Tx$, with no system to solve.

## Example

\[
Q=\frac{1}{\sqrt2}\begin{bmatrix}1&-1\\ 1&1\end{bmatrix}
\]

is the rotation by $45^\circ$. Check:

\[
Q^TQ=\frac12\begin{bmatrix}1&1\\ -1&1\end{bmatrix}\begin{bmatrix}1&-1\\ 1&1\end{bmatrix}=\frac12\begin{bmatrix}2&0\\ 0&2\end{bmatrix}=I .
\]

And $\det Q=\frac12(1\cdot1-(-1)\cdot1)=1$, consistent with a rotation. Acting on $x=(1,0)^T$ it gives $Qx=\frac{1}{\sqrt2}(1,1)^T$, still of length $1$ but turned by $45^\circ$.

Now consider

\[
P=\begin{bmatrix}1&0\\ 0&-1\end{bmatrix}.
\]

Its columns $(1,0)^T$ and $(0,-1)^T$ are orthonormal and $\det P=-1$; it reflects across the $x$-axis. Together the two examples show that $\vert\det Q\vert=1$ alone does not capture "rotation" — the sign is what separates rotations from reflections.

## Related

- [Orthogonal Sets, Orthonormal Sets, and Bases](orthonormal-sets-and-bases.md)
- [Gram–Schmidt Process](gram-schmidt.md)
- [QR and Narrow QR Decomposition](qr-decomposition.md)
