# Linear Transformations: Definition and Properties

> Linear Transformations · Linear Maps, Kernel, and Image  
> Lecture notes: Chapter 16 §1, §2, §3  
> Original PDFs: [Chapter 16 PDF](../assets/files/Lecture%20Notes/chapter%2016.pdf)

Set matrix multiplication aside for a moment: the true protagonists of linear algebra are the maps that preserve the structure of a space — addition in, addition out; scalar multiple in, scalar multiple out. Such a map is called a linear transformation, and it is what turns a matrix from a table of numbers into a geometric object. The same transformation, written in different bases, produces different matrices, while the transformation itself never changes.

## Definitions

Let $V$ and $W$ be vector spaces. A map $L:V\to W$ is a **linear transformation** if, for all $v_1,v_2\in V$ and all $\alpha\in\mathbb{R}$,

\[
L(v_1+v_2)=L(v_1)+L(v_2),\qquad L(\alpha v)=\alpha L(v).
\]

Here $V$ is the domain and $W$ the codomain (§ 16.1).

The two conditions collapse into one: $L$ is linear exactly when, for all $v_1,v_2$ and all $\alpha_1,\alpha_2\in\mathbb{R}$,

\[
L(\alpha_1v_1+\alpha_2v_2)=\alpha_1L(v_1)+\alpha_2L(v_2)
\]

(§ 16.1). Taking $\alpha_1=\alpha_2=1$ recovers additivity; taking $v_2=\vec{0}_V$ and $\alpha_2=0$ recovers homogeneity, using $L(\vec{0}_V)=\vec{0}_W$. Conversely, applying additivity once and homogeneity twice to $\alpha_1v_1+\alpha_2v_2$ reproduces the single identity from the pair.

## Key Points and Properties

The most basic fact is that zero must go to zero: $L(\vec{0}_V)=\vec{0}_W$ (§ 16.3). Indeed $L(\vec{0}_V)=L(\vec{0}_V+\vec{0}_V)=L(\vec{0}_V)+L(\vec{0}_V)$, and subtracting $L(\vec{0}_V)$ from both sides settles it. The practical value lies in the contrapositive: if a computation shows $L(\vec{0})\ne\vec{0}_W$, no further work is needed — $L$ is definitely not linear.

Linearity extends to any finite combination: for $u_1,\ldots,u_n\in V$,

\[
L(\alpha_1u_1+\cdots+\alpha_nu_n)=\alpha_1L(u_1)+\cdots+\alpha_nL(u_n)
\]

(§ 16.3), by induction on $n$. This also explains why a linear map is completely determined by its values on a basis: once the coordinates of the basis vectors are fixed, every image is pinned down by the displayed identity.

From $v_1+v_2=\vec{0}_V$ we get $L(v_1)+L(v_2)=\vec{0}_W$ (§ 16.3); with $v_2=-v_1$ this reads $L(-v)=-L(v)$, so linear maps automatically respect inverses. Moreover, composites of linear maps and scalar multiples of linear maps remain linear, so the set of all linear maps $V\to W$ is itself a vector space.

## Examples

Let $L:\mathbb{R}^3\to\mathbb{R}^2$ be given by $L(x,y,z)=(2x-y,\ x+3z)$, i.e.

\[
L\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}2&-1&0\\1&0&3\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}.
\]

Matrix multiplication is linear in the input, so $L$ is a linear transformation. With $u=(1,0,2)$ and $v=(0,3,-1)$ we get $L(u)=(2,7)$ and $L(v)=(-3,-3)$. Since $2u-v=(2,-3,5)$, we compute $L(2u-v)=(4+3,\ 2+15)=(7,17)$, matching $2L(u)-L(v)=(4,14)-(-3,-3)=(7,17)$.

Now a nonlinear contrast: $T(x,y)=(x^2,y)$. It satisfies $T(\vec{0})=\vec{0}$, which looks promising, yet $T(2,1)=(4,1)$ while $2T(1,1)=(2,2)$; homogeneity fails, so $T$ is not linear. Sending zero to zero is only a necessary condition, never a test on its own.

## Related

- [Subspace Criteria](../spaces/subspaces.md)
- [Kernel, Image, Injectivity, and Surjectivity](kernel-and-image.md)
- [Matrix Representation of Linear Transformations](matrix-representation.md)
