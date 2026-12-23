# Vector Space Axioms and Function Spaces

> Vector Spaces · Abstract Vector Spaces and Subspaces  
> Lecture notes: Chapter 8 §1, §2, §3, §4  
> Original PDFs: [Chapter 8 PDF](../assets/files/Lecture%20Notes/chapter%208.pdf)

The algebra of $\mathbb{R}^n$ is only one example among many. Abstracting the rules that truly matter produces the notion of a vector space: a set equipped with two operations that, once the axioms hold, inherits the entire linear theory of $\mathbb{R}^n$. Polynomial spaces and spaces of continuous functions are the two most important non-vector examples, showing that "vectors" are far from limited to coordinate columns.

## Definitions

Suppose a set $V$ carries two operations, written $\boxplus$ (addition) and $\boxtimes$ (scalar multiplication). $V$ is **closed** under this pair if $x \boxplus y \in V$ and $\alpha \boxtimes x \in V$ for all $x,y \in V$ and $\alpha \in \mathbb{R}$ (§ 8.1).

If $V$ is closed and satisfies axioms A1–A8 (commutativity and associativity of addition, existence of a zero and inverses, compatibility of scalar multiplication, and the distributive laws), then $V$ is a **vector space** under the operations (§ 8.2). A notation warning: the zero element $\emptyset$ and the inverse $-x$ are merely abstract symbols satisfying the axioms; they are not the coordinate zero vector or the entrywise negation.

Two typical examples. The **polynomial space** $P_n=\{f(x): \deg f \le n\}$ consists of $f(x)=a_nx^n+\cdots+a_1x+a_0$; defining $f \boxplus g$ by adding coefficients termwise and $\alpha \boxtimes f$ by scaling all coefficients makes $P_n$ a vector space (§ 8.3). Likewise the space of **continuous functions** $C[a,b]=\{\text{continuous } f(x) \text{ on } a\le x\le b\}$ with pointwise addition $f \boxplus g=f+g$ and $\alpha \boxtimes f = \alpha f$ is a vector space (§ 8.4).

## Key Points and Properties

The axioms A1–A8 are not an arbitrary list; they abstract the operation laws already verified in $\mathbb{R}^n$. Consequently every consequence derived from the axioms holds in all vector spaces — whether the elements are polynomials, functions, or matrices. To test a candidate set, confirm closure first, then check the axioms one by one; often the subspace test of the next section spares you the repetitive verification.

## Examples

Take $P_2=\{a_2x^2+a_1x+a_0\}$. For $f=a_2x^2+a_1x+a_0$ and $g=b_2x^2+b_1x+b_0$,

\[
f \boxplus g=(a_2+b_2)x^2+(a_1+b_1)x+(a_0+b_0) \in P_2,\qquad \alpha \boxtimes f=(\alpha a_2)x^2+(\alpha a_1)x+\alpha a_0 \in P_2.
\]

Both results remain polynomials of degree at most two, so $P_2$ is closed. The zero element is $f\equiv 0$ and the inverse of $f$ negates its coefficients. Checking A1–A8, each is inherited from the field laws of the reals, so $P_2$ is a vector space. If instead we took the set of polynomials of degree *exactly* two, adding two such polynomials could cancel the quadratic term and break closure — so that set is not a vector space.

## Related

- [Subspace Criteria](subspaces.md)
- [R^n, Linear Combinations, and Span](vectors-and-span.md)
- [Basis and Dimension](basis-and-dimension.md)
