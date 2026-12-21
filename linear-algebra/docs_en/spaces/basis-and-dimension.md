# Basis and Dimension

> Vector Spaces · Bases, Dimension, and Coordinates  
> Lecture notes: Chapter 10 §1, §2  
> Original PDFs: [Chapter 10 PDF](../assets/files/Lecture%20Notes/chapter%2010.pdf)

A spanning set may be redundant, while an independent list may not reach far enough. Pushing both ideas to their limit gives a basis: a list that spans the whole space yet contains no superfluous vector. A basis is the most economical frame for describing a space, and its number of elements — the dimension — is an invariant of the space, independent of which basis we pick.

## Definitions

If $\{u_1,\ldots,u_n\}$ is the smallest spanning set of $V$, it is called a **basis** of $V$. By "smallest" we mean: if $\{w_1,\ldots,w_m\}$ is any other spanning set, then $n \le m$ (§ 10.1).

A basis is generally not unique. In $\mathbb{R}^2$, for instance, $\left\{\begin{bmatrix}1\\0\end{bmatrix}, \begin{bmatrix}0\\1\end{bmatrix}\right\}$ is a basis, and so is any two non-collinear vectors. A space may have many differently looking bases, all describing the same $V$.

If $\{u_1,\ldots,u_n\}$ is a basis of $V$, the **dimension** of $V$ is defined as $\dim(V)=n$ (§ 10.2).

## Key Points and Properties

A basis admits several equivalent descriptions, convenient from different angles. If $\operatorname{span}\{u_1,\ldots,u_n\}=V$, then $\{u_1,\ldots,u_n\}$ is a basis if and only if $u_1,\ldots,u_n$ are linearly independent (§ 10.1). Given spanning, "no redundancy" and "being a basis" are the same thing.

If $\{u_1,\ldots,u_n\}$ and $\{w_1,\ldots,w_m\}$ are both bases of $V$, then $n=m$ (§ 10.1). This theorem makes the definition of dimension consistent: any basis you choose yields the same count.

Moreover, if $\{u_1,\ldots,u_n\}$ is independent, it is a basis if and only if it is a maximal independent list (§ 10.1). Putting it together: $\{u_1,\ldots,u_n\}$ is a basis precisely when it spans $V$ and is independent; equivalently it is a smallest spanning set, and equivalently a longest independent list. In practice, you attack from whichever of these four viewpoints is easiest.

## Examples

Take $u_1=\begin{bmatrix}1\\0\end{bmatrix}$ and $u_2=\begin{bmatrix}1\\1\end{bmatrix}$ in $\mathbb{R}^2$. Independence: from $c_1u_1+c_2u_2=0$, the second component gives $c_2=0$ and the first gives $c_1+c_2=0$, so $c_1=c_2=0$. Spanning: for a general $\begin{bmatrix}a\\b\end{bmatrix}$, set $c_2=b$ and $c_1=a-b$; then $c_1u_1+c_2u_2=\begin{bmatrix}a\\b\end{bmatrix}$. Hence $\{u_1,u_2\}$ is a basis of $\mathbb{R}^2$ and $\dim(\mathbb{R}^2)=2$, as expected. The same reasoning shows that any three vectors in $\mathbb{R}^2$ are dependent — dimension gives an upper bound on the size of an independent list.

## Related

- [Linear Independence and Dependence](linear-independence.md)
- [Coordinate Vectors and Transition Matrices](coordinates-and-transition.md)
- [Row Space and Rank](rowspace-and-rank.md)
