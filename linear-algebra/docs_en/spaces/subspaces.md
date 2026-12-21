# Subspace Criteria

> Vector Spaces · Abstract Vector Spaces and Subspaces  
> Lecture notes: Chapter 9 §1, §2  
> Original PDFs: [Chapter 9 PDF](../assets/files/Lecture%20Notes/chapter%209.pdf)

When we meet a vector space, we often care about its internal structure: are some of its subsets themselves vector spaces? Such subsets are called subspaces, and they form the basic language for describing solution sets, images, and kernels. This section first collects consequences of the axioms, then gives a test requiring only two checks, and finally explains why every span is a subspace.

## Definitions

Let $W \subseteq V$. If, using the operations of $V$, the set $W$ is itself a vector space, then $W$ is a **subspace** of $V$ (§ 9.2).

A few consequences of the axioms are worth recording first: the zero element $\emptyset$ is unique; for each $x \in V$ the inverse $-x$ is unique; and $0 \boxtimes x = \emptyset$, $(-1) \boxtimes x = -x$ (§ 9.1). These facts make the words "zero element" and "inverse" unambiguous.

## Key Points and Properties

Testing a subspace does not require checking A1–A8 one by one. The key result: if $W \subseteq V$ and $V$ is a vector space, then $W$ is a subspace if and only if $W$ is nonempty and closed (§ 9.2). The reason is that each axiom A1–A8 is a universally quantified statement about all elements of $V$; as long as $W$ reuses the operations of $V$, those identities carry over automatically. Only closure needs separate verification, and nonemptiness rules out the empty set (in which no zero element is available to start from).

Another standard fact: if $\{u_1,\ldots,u_n\} \subseteq V$, then $\operatorname{span}\{u_1,\ldots,u_n\}$ is a subspace of $V$ (§ 9.2). The sum of two linear combinations, and any scalar multiple of a linear combination, is again a linear combination, so closure is immediate.

The practical test can therefore be stated as: "subspace = nonempty + closed under addition + closed under scalar multiplication." In practice one first checks that the zero vector lies in $W$ — a quick nonemptiness check and a necessary prerequisite for closure.

## Examples

Take $V=\mathbb{R}^3$ and $W=\left\{\begin{bmatrix}x\\y\\0\end{bmatrix}: x,y \in \mathbb{R}\right\}$, the $xy$-plane. First, $\begin{bmatrix}0\\0\\0\end{bmatrix} \in W$, so $W$ is nonempty. Next, for $u=\begin{bmatrix}x_1\\y_1\\0\end{bmatrix}$ and $v=\begin{bmatrix}x_2\\y_2\\0\end{bmatrix}$, $u+v=\begin{bmatrix}x_1+x_2\\y_1+y_2\\0\end{bmatrix} \in W$ and $\alpha u=\begin{bmatrix}\alpha x_1\\\alpha y_1\\0\end{bmatrix} \in W$. Both closures hold, so $W$ is a subspace of $\mathbb{R}^3$. By contrast, $S=\left\{\begin{bmatrix}x\\y\\1\end{bmatrix}\right\}$ contains no zero vector, and the sum of two members has third entry 2 rather than 1, so closure fails and $S$ is not a subspace.

## Related

- [Vector Space Axioms and Function Spaces](vector-space-axioms.md)
- [R^n, Linear Combinations, and Span](vectors-and-span.md)
- [Null Space, Column Space, and Finding Bases](nullspace-and-columnspace.md)
