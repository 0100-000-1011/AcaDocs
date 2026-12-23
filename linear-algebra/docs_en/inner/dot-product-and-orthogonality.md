# Dot Product, Norms, and Orthogonal Projection

> Orthogonality and Inner Product Spaces · Dot Product, Orthogonality, and Projection  
> Lecture notes: Chapter 18 §1, §2  
> Original PDFs: [Chapter 18 PDF](../assets/files/Lecture%20Notes/chapter%2018.pdf)

The single most useful operation on $\mathbb{R}^n$ is the dot product. It produces length, distance, and angle all at once, importing geometric intuition — perpendicularity, projection, closest point — into linear algebra.

## Definitions

For $x=(x_1,\dots,x_n)^T$ and $y=(y_1,\dots,y_n)^T$, the dot product is

\[
x\cdot y = x^Ty = x_1y_1+\cdots+x_ny_n.
\]

It is plainly symmetric: $x\cdot y = y\cdot x$. Two derived quantities follow:

- **Euclidean length** $\lVert x\rVert=\sqrt{x\cdot x}=\sqrt{x_1^2+\cdots+x_n^2}$;
- **Euclidean distance** $\lVert x-y\rVert=\sqrt{(x-y)\cdot(x-y)}$.

The length scales as $\lVert \alpha x\rVert = \vert\alpha\vert\,\lVert x\rVert$, and $\lVert x\rVert=0$ only when $x=0$.

## Key Points and Properties

**Dot product and angle.** If the angle between $x$ and $y$ is $\theta$, then

\[
x\cdot y = \lVert x\rVert\lVert y\rVert\cos\theta .
\]

This is the geometric content of the dot product: the sign tells you whether the vectors meet at an acute, right, or obtuse angle, while the magnitude carries the length information.

**Cauchy–Schwarz inequality.** For all $x,y\in\mathbb{R}^n$,

\[
\vert x\cdot y\vert \le \lVert x\rVert\lVert y\rVert ,
\]

equivalently $(x\cdot y)^2\le \lVert x\rVert^2\lVert y\rVert^2$. It keeps $\vert\cos\theta\vert$ below $1$, so the angle is always well defined, and it is the tool behind the triangle inequality and behind the general theory of norms induced by inner products.

**Orthogonality.** If $x\cdot y=0$, that is $\theta=90^\circ$, the vectors are **orthogonal**, written $x\perp y$. This yields the **Pythagorean law**: when $x\perp y$,

\[
\lVert x-y\rVert^2=\lVert x\rVert^2+\lVert y\rVert^2 .
\]

Note that $x\perp y$ is equivalent to $\lVert x+y\rVert=\lVert x-y\rVert$: the diagonals of the parallelogram have equal length exactly in the rectangular case.

**Projection onto $y$.** Among all vectors along $y$, the one closest to $x$ is the **projection** $w_p$ of $x$ onto $y$: it must be aligned with $y$ and minimise $\lVert w_p-x\rVert$. Its formula is

\[
w_p=\frac{x\cdot y}{\lVert y\rVert^2}\,y .
\]

To see why, write $w_p=ty$ and minimise $\lVert ty-x\rVert^2 = t^2\lVert y\rVert^2-2t(x\cdot y)+\lVert x\rVert^2$. This is a quadratic in $t$ with its vertex at $t=\dfrac{x\cdot y}{\lVert y\rVert^2}$. The residual $x-w_p$ is orthogonal to $y$, which is the geometric reason the point is closest.

## Example

Take $x=(3,4)^T$ and $y=(1,0)^T$. Then $\lVert x\rVert=5$ and $x\cdot y=3$, so

\[
w_p=\frac{3}{1}(1,0)^T=(3,0)^T,
\]

and the residual $x-w_p=(0,4)^T$ is orthogonal to $y$, as expected. Now take $y=(1,1)^T$: $\lVert y\rVert^2=2$ and $x\cdot y=7$, hence $w_p=\frac72(1,1)^T=(3.5,3.5)^T$, whose residual $(-0.5,0.5)^T$ has dot product zero with $y$.

## Related

- [Orthogonal Subspaces and Orthogonal Complements](orthogonal-subspaces.md)
- [Least Squares and Normal Equations](least-squares.md)
- [Inner Product Axioms, Norms, and Cauchy–Schwarz](inner-product-spaces.md)
