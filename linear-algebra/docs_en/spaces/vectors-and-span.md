# Vectors, Linear Combinations, and Span

> Vector Spaces · Vectors, Linear Combinations, and Solution Structure  
> Lecture notes: Chapter 7 §1, §5, §6  
> Original PDFs: [Chapter 7 PDF](../assets/files/Lecture%20Notes/chapter%207.pdf)

We begin with the most concrete setting: $\mathbb{R}^n$, the set of all $n$-dimensional real column vectors. It is the prototype that every abstract vector space later imitates. Here we build two tools — linear combinations, which blend vectors using scalar coefficients, and the span, which collects every blend that is possible. Together they translate linear systems, matrices, and geometry into one shared language.

## Definitions

The **Euclidean vector space** is $\mathbb{R}^n=\left\{\begin{bmatrix}x_1\\ \vdots\\ x_n\end{bmatrix} : x_i \in \mathbb{R}\right\}$, where two vectors are equal exactly when all corresponding entries agree. For $u,v \in \mathbb{R}^k$ and $\alpha \in \mathbb{R}$ we define addition $u+v$ and scalar multiplication $\alpha u$ entrywise, together with the difference $u-v = u+(-1)v$ and the norm $\lVert u\rVert = \sqrt{u_1^2+\cdots+u_k^2}$.

A **linear combination** of $u_1,\ldots,u_n \in \mathbb{R}^m$ with coefficients $c_1,\ldots,c_n \in \mathbb{R}$ is the vector $c_1u_1+\cdots+c_nu_n$. The **span** is the set of all such combinations,

\[
\operatorname{span}\{u_1,\ldots,u_n\}=\{c_1u_1+\cdots+c_nu_n:\forall c_i \in \mathbb{R}\}.
\]

If $V=\operatorname{span}\{u_1,\ldots,u_n\}$, the list $\{u_1,\ldots,u_n\}$ is called a **spanning set** of $V$.

## Key Points and Properties

Addition and scalar multiplication on $\mathbb{R}^k$ obey commutativity $u+v=v+u$, associativity $(u+v)+w=u+(v+w)$, and the distributive/mixed rules $\alpha(\beta u)=(\alpha\beta)u$, $\alpha(u+v)=\alpha u+\alpha v$, $(\alpha+\beta)u=\alpha u+\beta u$. These identities are exactly the axioms A1–A8 that abstract vector spaces will later assume.

Span captures solvability directly. For $A=\begin{bmatrix}a_1 & \cdots & a_n\end{bmatrix} \in \mathbb{R}^{m\times n}$, the system $Ax=b$ is consistent if and only if $b \in \operatorname{span}\{a_1,\ldots,a_n\}$ (§ 7.5). In words, whether the right-hand side is expressible as a combination of the columns decides whether the system has a solution.

Spanning sets are generally not unique. If $V=\operatorname{span}\{u_1,\ldots,u_n\}$ and one vector is a combination of the others, say $u_k=\sum_{j\ne k}\alpha_j u_j$, then deleting $u_k$ leaves a set that still spans $V$ (§ 7.6). This reduction step is what makes "smallest spanning set" a meaningful notion.

## Examples

In $\mathbb{R}^3$ take $u_1=\begin{bmatrix}1\\0\\0\end{bmatrix}$, $u_2=\begin{bmatrix}0\\1\\0\end{bmatrix}$, $u_3=\begin{bmatrix}1\\1\\0\end{bmatrix}$. Since $u_3=u_1+u_2$, the third vector is redundant, so $\operatorname{span}\{u_1,u_2,u_3\}=\operatorname{span}\{u_1,u_2\}$, the $xy$-plane. This space is simultaneously the solution set of $z=0$ and the column space of $A=\begin{bmatrix}1&0&1\\0&1&1\\0&0&0\end{bmatrix}$. Removing the redundant vector yields the same space from a smaller spanning set.

## Related

- [Linear Independence and Dependence](linear-independence.md)
- [Subspace Criteria](subspaces.md)
- [Basis and Dimension](basis-and-dimension.md)
