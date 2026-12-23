# Coordinate Vectors and Transition Matrices

> Vector Spaces · Bases, Dimension, and Coordinates  
> Lecture notes: Chapter 10 §3; Chapter 12 §2  
> Original PDFs: [Chapter 10 PDF](../assets/files/Lecture%20Notes/chapter%2010.pdf) · [Chapter 12 PDF](../assets/files/Lecture%20Notes/chapter%2012.pdf)

Once a basis is chosen, every vector is a unique combination of the basis vectors, and the coefficients form its coordinate vector. Coordinates turn an abstract vector into a familiar coordinate column and make computation easy. When the basis changes, the same vector's coordinates change too, and the transition matrix is exactly what describes that change.

## Definitions

Let $U=\{u_1,\ldots,u_n\}$ be a basis of $V$. Then every $x \in V$ has a unique representation $x=c_1u_1+\cdots+c_nu_n$. The column

\[
[x]_U=\begin{bmatrix}c_1\\ \vdots\\ c_n\end{bmatrix}
\]

is the **coordinate vector** of $x$ relative to the basis $U$ (§ 10.3).

Given $U$ and another basis $W=\{w_1,\ldots,w_n\}$, form the matrix whose $j$-th column is the coordinate vector of $w_j$ relative to $U$:

\[
A=\begin{bmatrix}[w_1]_U & \cdots & [w_n]_U\end{bmatrix}.
\]

This $A$ is the **transition matrix** from $W$ to $U$ (§ 12.2).

## Key Points and Properties

The most useful property is uniqueness: for a fixed basis $U$, each $x \in V$ has a unique $[x]_U$ (§ 10.3). This is the direct consequence of "basis = independent + spanning" — two different representations would subtract to a nontrivial linear relation among the basis vectors, contradicting independence.

The converse holds: if $\operatorname{span}\{u_1,\ldots,u_n\}=V$ and every $x \in V$ can be written uniquely as $x=c_1u_1+\cdots+c_nu_n$, then $\{u_1,\ldots,u_n\}$ is a basis (§ 10.3). So "unique representability" is yet another equivalent characterization of a basis.

The transition matrix converts coordinates between two bases. Since its columns are the new basis vectors written in the old basis, if $[x]_U$ and $[x]_W$ are the coordinates of the same vector in the two bases, they are related through $A$; moreover $A$ is invertible, because both lists are independent.

## Examples

In $\mathbb{R}^2$ take the standard basis $U=\left\{\begin{bmatrix}1\\0\end{bmatrix},\begin{bmatrix}0\\1\end{bmatrix}\right\}$ and the new basis $W=\left\{w_1=\begin{bmatrix}1\\1\end{bmatrix}, w_2=\begin{bmatrix}1\\-1\end{bmatrix}\right\}$. Writing coordinates, $w_1$ has $U$-coordinate $\begin{bmatrix}1\\1\end{bmatrix}$ and $w_2$ has $U$-coordinate $\begin{bmatrix}1\\-1\end{bmatrix}$, so the transition matrix from $W$ to $U$ is

\[
A=\begin{bmatrix}1 & 1\\ 1 & -1\end{bmatrix}.
\]

Now find the $W$-coordinates of $x=\begin{bmatrix}3\\1\end{bmatrix}$. Setting $x=c_1w_1+c_2w_2$ gives $c_1+c_2=3$ and $c_1-c_2=1$, so $c_1=2$, $c_2=1$, i.e. $[x]_W=\begin{bmatrix}2\\1\end{bmatrix}$. With $[x]_U=\begin{bmatrix}3\\1\end{bmatrix}$, we verify $A[x]_W=\begin{bmatrix}1&1\\1&-1\end{bmatrix}\begin{bmatrix}2\\1\end{bmatrix}=\begin{bmatrix}3\\1\end{bmatrix}=[x]_U$, matching the transition relation.

## Related

- [Basis and Dimension](basis-and-dimension.md)
- [Null Space, Column Space, and Finding Bases](nullspace-and-columnspace.md)
- [Linear Independence and Dependence](linear-independence.md)
