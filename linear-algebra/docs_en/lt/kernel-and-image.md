# Kernel, Image, Injectivity, and Surjectivity

> Linear Transformations · Linear Maps, Kernel, and Image  
> Lecture notes: Chapter 16 §4  
> Original PDFs: [Chapter 16 PDF](../assets/files/Lecture%20Notes/chapter%2016.pdf)

Whether a linear map flattens the difference between $v_1$ and $v_2$ depends on which vectors it sends to zero. The set of all such vectors is the kernel, and it measures exactly how much information the map destroys; the image describes which outputs are reachable. Connecting these two sets with the geometric notions of injectivity and surjectivity yields the most frequently used toolkit of the chapter.

## Definitions

Let $L:V\to W$ be linear. The **kernel** of $L$ is

\[
\operatorname{ker}(L)=\{v\in V:\ L(v)=\vec{0}_W\}
\]

(§ 16.4). Because $L(\vec{0}_V)=\vec{0}_W$, the kernel always contains the zero vector and is therefore nonempty.

For a subspace $S\le V$, the **image** of $S$ is $L(S)=\{L(v):\ v\in S\}$; when $S=V$, the image $L(V)$ is called the **range** of $L$ (§ 16.4).

The map $L$ is **injective** if $v_1\ne v_2$ always implies $L(v_1)\ne L(v_2)$, and **surjective** if $L(V)=W$ (§ 16.4).

## Key Points and Properties

The kernel is a subspace of the domain and the image is a subspace of the codomain (§ 16.4). Closure of the kernel follows from linearity: if $L(u)=L(v)=\vec{0}_W$, then $L(\alpha u+\beta v)=\alpha\vec{0}_W+\beta\vec{0}_W=\vec{0}_W$, so $\alpha u+\beta v$ stays in the kernel. The image is closed for the same reason: a combination $\alpha L(u)+\beta L(v)=L(\alpha u+\beta v)$ is again an image.

The decisive criterion is that $L$ is injective if and only if $\operatorname{ker}(L)=\{\vec{0}_V\}$ (§ 16.4). Sufficiency takes one line: if $L(v_1)=L(v_2)$, then $L(v_1-v_2)=\vec{0}_W$, so $v_1-v_2$ lies in the kernel, which contains only zero, hence $v_1=v_2$. Necessity is even more direct: injectivity together with $L(\vec{0}_V)=\vec{0}_W$ means the zero vector is the only vector mapped to zero.

This equivalence converts a statement about sets into a statement about equations — "the equation $L(v)=\vec{0}_W$ has only the trivial solution" — which is far cheaper to check in practice. It also tells us that a linear map with trivial kernel is invertible on its image, and that the inverse is again linear. Surjectivity has no comparably simple kernel test; usually one compares $\dim W$ with $\dim L(V)$.

## Examples

Let $L:\mathbb{R}^3\to\mathbb{R}^3$ be the projection onto the $xy$-plane, $L(x,y,z)=(x,y,0)$. The kernel is the whole vertical $z$-axis, $\operatorname{ker}(L)=\{(0,0,z)\}$, of dimension 1; the range is the entire $xy$-plane, of dimension 2. A nontrivial kernel means $L$ is not injective — $(1,2,0)$ and $(1,2,7)$ share an image. The range is not all of $\mathbb{R}^3$, so $L$ is not surjective either. Note that $1+2=3$ equals the dimension of the domain; this is no accident.

Next consider $T:\mathbb{R}^2\to\mathbb{R}^2$ with $T(x,y)=(x+y,\ 2x+2y)$. Solving $T(x,y)=(0,0)$ gives $x+y=0$, so the kernel is $\operatorname{span}\{(1,-1)\}$, nontrivial, and $T$ is not injective. In fact the two columns are proportional, so the image is just the line $\operatorname{span}\{(1,2)\}$ of dimension 1, and $T$ is not surjective either.

## Related

- [Linear Transformations: Definition and Properties](linear-transformations.md)
- [Null Space, Column Space, and Finding Bases](../spaces/nullspace-and-columnspace.md)
- [Rank and Nullity](../spaces/rank-nullity.md)
