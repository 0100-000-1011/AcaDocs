# Orthogonal Sets, Orthonormal Sets, and Bases

> Orthogonality and Inner Product Spaces · Inner Product Spaces and Orthonormal Bases  
> Lecture notes: Chapter 20 §3, §4  
> Original PDFs: [Chapter 20 PDF](../assets/files/Lecture%20Notes/chapter%2020.pdf)

Finding coordinates in a general basis means solving a linear system. In an orthonormal basis a coordinate is just an inner product. That is why orthonormal bases are worth the effort of constructing.

## Definitions

Let $S=\{v_1,\dots,v_k\}$ be a set of nonzero vectors in an inner product space.

- $S$ is an **orthogonal set** if $\langle v_i,v_j\rangle=0$ for all $i\ne j$;
- it is an **orthonormal set** if in addition $\lVert v_i\rVert=1$ for every $i$;
- it is an **orthonormal basis** of a subspace $W$ if it is an orthonormal set and a basis of $W$.

Normalising an orthogonal set gives an orthonormal one: $\{v_1/\lVert v_1\rVert,\dots,v_k/\lVert v_k\rVert\}$. The two notions differ only by rescaling, so they are essentially the same thing.

## Key Points and Properties

**An orthogonal set is automatically linearly independent.** Suppose $\alpha_1v_1+\cdots+\alpha_kv_k=\vec 0$ and take the inner product with $v_i$:

\[
\alpha_i\langle v_i,v_i\rangle=0 .
\]

Since $\langle v_i,v_i\rangle=\lVert v_i\rVert^2>0$ — this is exactly why the definition insists $v_i\ne\vec 0$ — we get $\alpha_i=0$ for every $i$. Consequently $n$ nonzero orthogonal vectors in an $n$-dimensional space form a basis for free.

The converses fail. Linear independence does not imply orthogonality, and orthogonality does not imply unit length. Take $(1,0)^T$ and $(1,1)^T$: independent but not orthogonal, and not both of length $1$. Orthogonal sets are a special, and especially convenient, kind of independent set.

**Coordinates in an orthonormal basis are inner products.** If $\{u_1,\dots,u_n\}$ is an orthonormal basis of $W$ and $x=x_1u_1+\cdots+x_nu_n$, then taking the inner product with $u_i$ kills every term but one:

\[
x_i=\langle x,u_i\rangle .
\]

Hence

\[
[x]_U=\begin{bmatrix}\langle x,u_1\rangle\\ \vdots\\ \langle x,u_n\rangle\end{bmatrix}.
\]

This is the computational engine of the whole orthogonality chapter: projections, least squares, and Fourier coefficients are all variants of it.

**A Fourier expansion in disguise.** The formula can be read as $x=\sum_i \langle x,u_i\rangle u_i$. Each term $\langle x,u_i\rangle u_i$ is the component of $x$ along one axis and $\langle x,u_i\rangle$ is its amplitude. For $C[-\pi,\pi]$ with the orthonormal system $\{1/\sqrt{2\pi},\cos nx/\sqrt\pi,\sin nx/\sqrt\pi\}$, these inner products are precisely the classical Fourier coefficients.

## Example

In $\mathbb{R}^3$ take

\[
u_1=\frac{1}{\sqrt2}(1,1,0)^T,\quad u_2=\frac{1}{\sqrt2}(1,-1,0)^T,\quad u_3=(0,0,1)^T .
\]

Checking pairwise: $\langle u_1,u_2\rangle=\frac12(1-1+0)=0$, $\langle u_1,u_3\rangle=0$, $\langle u_2,u_3\rangle=0$, and each vector has length $1$. So this is an orthonormal basis of $\mathbb{R}^3$.

For $x=(3,1,4)^T$ we get

\[
\langle x,u_1\rangle=\frac{4}{\sqrt2}=2\sqrt2,\qquad \langle x,u_2\rangle=\frac{2}{\sqrt2}=\sqrt2,\qquad \langle x,u_3\rangle=4,
\]

so the coordinates are $(2\sqrt2,\sqrt2,4)^T$. Check: $2\sqrt2u_1+\sqrt2u_2+4u_3=(2,2,0)+(1,-1,0)+(0,0,4)=(3,1,4)$, correct. In the original basis $(1,0,0)^T,(1,1,0)^T,(0,0,1)^T$ the same task requires solving a $3\times 3$ system — that is the whole difference.

## Related

- [Inner Product Axioms, Norms, and Cauchy–Schwarz](inner-product-spaces.md)
- [Orthogonal Matrices](orthogonal-matrices.md)
- [Gram–Schmidt Process](gram-schmidt.md)
