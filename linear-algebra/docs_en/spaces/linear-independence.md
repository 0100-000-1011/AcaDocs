# Linear Independence and Dependence

> Vector Spaces · Vectors, Linear Combinations, and Solution Structure  
> Lecture notes: Chapter 7 §3, §4  
> Original PDFs: [Chapter 7 PDF](../assets/files/Lecture%20Notes/chapter%207.pdf)

Linear combinations can produce infinitely many vectors, but do all the vectors in a list actually pull their weight? Linear independence answers precisely this. It separates a list whose members each contribute a genuinely new direction from one containing a dependency that can be deleted. This notion is the foundation for bases, dimension, and rank.

## Definitions

Let $u_1,\ldots,u_n \in \mathbb{R}^m$. They are **linearly independent (LI)** if the homogeneous relation

\[
c_1u_1+\cdots+c_nu_n=0
\]

forces every coefficient to vanish, i.e. $c_1=c_2=\cdots=c_n=0$. Otherwise they are **linearly dependent (LD)**: some nontrivial choice of coefficients produces the zero vector.

Equivalently, independence means the zero vector has a unique representation, while dependence means the zero vector admits a nontrivial combination.

## Key Points and Properties

Dependence imposes structure inside the list. If $u_1,\ldots,u_n$ are linearly dependent, then for some $k \in \{1,\ldots,n\}$

\[
u_k=\sum_{j\ne k}\alpha_j u_j,\qquad \alpha_j \in \mathbb{R}.
\]

(§ 7.3). This translates "a nontrivial zero combination exists" into "a redundant vector exists," which is exactly what lets us shrink a spanning set.

The most useful criterion connects to systems. For $A=\begin{bmatrix}a_1 & \cdots & a_n\end{bmatrix} \in \mathbb{R}^{m\times n}$, the columns $a_1,\ldots,a_n$ are linearly independent if and only if $Ax=0$ has the unique solution $x=0$ (§ 7.4). Thus independence reduces to reading off the solution set of a homogeneous system.

There is also a hard counting constraint: for $a_1,\ldots,a_n \in \mathbb{R}^m$, if $m<n$ then the vectors must be linearly dependent (§ 7.4). In other words, an $m$-dimensional space cannot host more than $m$ independent vectors.

## Examples

In $\mathbb{R}^3$ take $u_1=\begin{bmatrix}1\\0\\0\end{bmatrix}$, $u_2=\begin{bmatrix}0\\1\\0\end{bmatrix}$, $u_3=\begin{bmatrix}2\\3\\0\end{bmatrix}$. Since $u_3=2u_1+3u_2$, the relation $2u_1+3u_2-u_3=0$ is nontrivial, so the three vectors are dependent and $u_3$ is redundant. If instead $u_3=\begin{bmatrix}0\\0\\1\end{bmatrix}$, the equation $c_1u_1+c_2u_2+c_3u_3=0$ reads off $c_1=c_2=c_3=0$ componentwise, so the list is independent. The column matrix $A=I_3$ then has only the zero solution to $Ax=0$, matching the criterion above.

## Related

- [R^n, Linear Combinations, and Span](vectors-and-span.md)
- [Basis and Dimension](basis-and-dimension.md)
- [Null Space, Column Space, and Finding Bases](nullspace-and-columnspace.md)
