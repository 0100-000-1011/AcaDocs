# Matrix Representation of Linear Transformations

> Linear Transformations · Matrix Representation and Similarity  
> Lecture notes: Chapter 17 §1, §2  
> Original PDFs: [Chapter 17 PDF](../assets/files/Lecture%20Notes/chapter%2017.pdf)

A linear transformation is a geometric object; a matrix is a numerical one. Coordinates relative to chosen bases form the bridge. Once a basis is fixed in the domain and another in the codomain, the transformation can be written out completely as a matrix, and every column of that matrix has a precise pedigree. Understanding where the columns come from turns the matrix from an abstract symbol into a photograph of the map in a chosen coordinate system.

## Definitions

Start with the simplest case. For $L:\mathbb{R}^n\to\mathbb{R}^m$, if some $A\in\mathbb{R}^{m\times n}$ satisfies $L(x)=Ax$ for every $x$, then $A$ is the matrix representation of $L$ (§ 17.1). Its $j$-th column is the value of $L$ on the standard basis vector $e_j$:

\[
A=[\,L(e_1)\ \cdots\ L(e_n)\,].
\]

The general case needs bases. Let $L:V\to W$, let $P=\{\gamma_1,\ldots,\gamma_n\}$ be a basis of $V$ and $Q=\{\delta_1,\ldots,\delta_m\}$ a basis of $W$. A matrix $A\in\mathbb{R}^{m\times n}$ is the matrix representation of $L$ with respect to the pair $(P,Q)$ if for every $v\in V$

\[
[L(v)]_Q=A\,[v]_P
\]

(§ 17.2). Its columns are given by

\[
a_j=[L(\gamma_j)]_Q,
\]

that is, send the $j$-th domain basis vector across and read off its coordinates in $Q$ (§ 17.2).

## Key Points and Properties

The column formula deserves close reading. A general $v=\sum_j c_j\gamma_j$ has coordinates $[v]_P=(c_1,\ldots,c_n)^{T}$, and linearity gives $L(v)=\sum_j c_j L(\gamma_j)$. Taking coordinates in $Q$ is itself linear, so

\[
[L(v)]_Q=\sum_j c_j\,[L(\gamma_j)]_Q=\sum_j c_j\,a_j=A[v]_P.
\]

Hence the matrix relation is not an extra assumption to verify: it follows automatically from the definition of the columns plus linearity. This also shows that the representation is unique for a fixed pair of bases; conversely, once the matrix is given, the values of $L$ on the basis are fully pinned down, so $L$ itself is uniquely determined.

The standard-basis case is a special case: with $P$ and $Q$ both standard, coordinates are the vectors themselves, $a_j=[L(e_j)]_Q=L(e_j)$, and we recover $A=[L(e_1)\ \cdots\ L(e_n)]$.

The shape is dictated by dimensions: $\dim V=n$ and $\dim W=m$ force $A$ to be $m\times n$. If the kernel and image of $L$ are known, bookkeeping continues with rank and nullity: the rank of $A$ equals $\dim L(V)$.

## Examples

Take $V=W=\mathbb{R}^2$ and $L(x,y)=(2x+y,\ x-y)$. In the standard basis,

\[
A=\begin{bmatrix}2&1\\1&-1\end{bmatrix},
\]

whose columns are $L(e_1)=(2,1)$ and $L(e_2)=(1,-1)$.

Now change basis. Let $P=Q=\{v_1,v_2\}$ with $v_1=\begin{bmatrix}1\\1\end{bmatrix}$ and $v_2=\begin{bmatrix}1\\-1\end{bmatrix}$. First compute images: $L(v_1)=L(1,1)=(3,0)$ and $L(v_2)=L(1,-1)=(1,2)$. Express them in $v_1,v_2$. Writing $(3,0)=c_1(1,1)+c_2(1,-1)$ gives $c_1+c_2=3$ and $c_1-c_2=0$, so $c_1=c_2=1.5$ and $[L(v_1)]_Q=\begin{bmatrix}1.5\\1.5\end{bmatrix}$. For $(1,2)$: $c_1+c_2=1$ and $c_1-c_2=2$, so $c_1=1.5$, $c_2=-0.5$. Thus

\[
B=\begin{bmatrix}1.5&1.5\\1.5&-0.5\end{bmatrix}.
\]

Check with $v=(1,1)$: here $[v]_P=(1,0)^{T}$, so $B[v]_P=(1.5,1.5)^{T}$, and indeed $L(v)=(3,0)=1.5v_1+1.5v_2$. One transformation, two bases, two different matrices — precisely the situation that the next page formalizes as similarity.

## Related

- [Linear Transformations: Definition and Properties](linear-transformations.md)
- [Coordinate Vectors and Transition Matrices](../spaces/coordinates-and-transition.md)
- [Similar Matrices and Change of Basis](similarity.md)
