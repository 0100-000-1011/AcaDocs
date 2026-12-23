# Inner Product Axioms, Norms, and Cauchy–Schwarz

> Orthogonality and Inner Product Spaces · Inner Product Spaces and Orthonormal Bases  
> Lecture notes: Chapter 20 §1, §2  
> Original PDFs: [Chapter 20 PDF](../assets/files/Lecture%20Notes/chapter%2020.pdf)

The dot product is only one instance of a much wider pattern. Isolate the three properties that make it work and you obtain an abstract **inner product**; the length, angle, and orthogonality that follow all survive in spaces of functions.

## Definitions

Let $V$ be a real vector space. A map $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}$ is an **inner product** on $V$ when

1. $\langle x,x\rangle\ge 0$, with $\langle x,x\rangle=0$ only if $x=\vec 0$;
2. $\langle x,y\rangle=\langle y,x\rangle$ (symmetry);
3. $\langle \alpha_1x_1+\alpha_2x_2,y\rangle=\alpha_1\langle x_1,y\rangle+\alpha_2\langle x_2,y\rangle$ (linearity in the first slot).

The pair $(V,\langle\cdot,\cdot\rangle)$ is then an **inner product space**. From it we define the **norm**

\[
\lVert x\rVert=\sqrt{\langle x,x\rangle},
\]

and the distance $\lVert x-y\rVert$. Symmetry together with linearity in the first slot makes the map linear in the second slot as well, so an inner product is really bilinear.

The **standard inner product on $\mathbb{R}^n$** is $\langle x,y\rangle=x^Ty$. The **standard inner product on $C[a,b]$** is

\[
\langle f,g\rangle=\int_a^b f(x)g(x)\,dx,
\]

which treats a function as a vector with infinitely many coordinates and the integral as the sum.

## Key Points and Properties

**Orthogonality.** In $\mathbb{R}^n$, $x\perp y\iff x^Ty=0$; in a general inner product space, $x\perp y\iff\langle x,y\rangle=0$. Orthogonality is defined relative to the inner product, and this is the crucial difference.

**Pythagoras still holds.** If $x\perp y$, then

\[
\lVert x+y\rVert^2=\lVert x\rVert^2+\lVert y\rVert^2 .
\]

Expand $\langle x+y,x+y\rangle$: the cross terms are $\langle x,y\rangle+\langle y,x\rangle=2\langle x,y\rangle=0$.

**Cauchy–Schwarz inequality.** For all $x,y\in V$,

\[
-\lVert x\rVert\lVert y\rVert\le\langle x,y\rangle\le\lVert x\rVert\lVert y\rVert .
\]

It places $\langle x,y\rangle/(\lVert x\rVert\lVert y\rVert)$ inside $[-1,1]$, which legitimises defining the angle $\theta$ by having that quotient as its cosine. Equality holds exactly when $x$ and $y$ are linearly dependent.

**An inner product norm obeys the triangle inequality.** $\lVert x+y\rVert\le\lVert x\rVert+\lVert y\rVert$, a direct corollary of Cauchy–Schwarz, and the step that qualifies the induced length as a genuine norm.

## Example

On $C[0,1]$ take $f(x)=1$ and $g(x)=x$.

\[
\langle f,f\rangle=\int_0^1 1\,dx=1,\qquad \langle g,g\rangle=\int_0^1 x^2\,dx=\frac13,\qquad \langle f,g\rangle=\int_0^1 x\,dx=\frac12 .
\]

Hence $\lVert f\rVert=1$ and $\lVert g\rVert=1/\sqrt3$. Cauchy–Schwarz reads

\[
\frac12\le 1\cdot\frac{1}{\sqrt3}\approx 0.577,
\]

true and strict, which already tells us $1$ and $x$ are not linearly dependent in the $L^2$ sense — as of course they are not.

Change the inner product and orthogonality changes with it. With $\langle f,g\rangle=\int_0^1 x fg\,dx$ we get $\langle 1,x\rangle=\int_0^1 x^2\,dx=1/3\ne0$, so $1$ and $x$ are still not orthogonal; but with $\langle f,g\rangle=\int_{-1}^{1}fg\,dx$ we get $\langle 1,x\rangle=0$, so $1\perp x$. The same pair of functions, a different inner product, a different verdict.

## Related

- [Dot Product, Norms, and Orthogonal Projection](dot-product-and-orthogonality.md)
- [Orthogonal Sets, Orthonormal Sets, and Bases](orthonormal-sets-and-bases.md)
- [Gram–Schmidt Process](gram-schmidt.md)
