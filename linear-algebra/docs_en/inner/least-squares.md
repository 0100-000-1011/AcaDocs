# Least Squares and Normal Equations

> Orthogonality and Inner Product Spaces · Least Squares  
> Lecture notes: Chapter 19 §2  
> Original PDFs: [Chapter 19 PDF](../assets/files/Lecture%20Notes/chapter%2019.pdf)

$Ax=b$ need not have a solution. Least squares answers the follow-up question: when there is none, which $x$ makes $b-Ax$ as small as possible? The answer is delivered by a remarkably simple equation, the normal equation $A^TAx=A^Tb$.

## Definitions

For $Ax=b$ and an approximate solution $\hat x$,

\[
r(\hat x)=b-A\hat x
\]

is the **residual**. A vector $\hat x$ minimising $\lVert r(\hat x)\rVert$ is a **least-squares (LS) solution**.

## Key Points and Properties

**Orthogonality characterises the minimum.** If $x^*$ satisfies

\[
r(x^*)\perp \operatorname{col}(A),
\]

i.e. $r(x^*)\perp y$ for every $y\in\operatorname{col}(A)$, then $\lVert r(x^*)\rVert\le\lVert r(\hat x)\rVert$ for every $\hat x$. Geometrically, the closest point of $\operatorname{col}(A)$ to $b$ is the orthogonal projection of $b$ onto it, and "closest" is exactly characterised by a perpendicular residual.

**The fitted vector is unique.** A vector $Ax^*$ satisfying that orthogonality condition exists and is unique. What is unique is the **fitted vector** $Ax^*$, not $x^*$ itself: different $x$ may produce the same $Ax$.

**Normal equation.** LS solutions are exactly the solutions of

\[
A^TAx=A^Tb,
\]

called the **normal equation**. The derivation is one line: $r\perp\operatorname{col}(A)$ means $A^T(b-Ax)=0$, that is $A^Tb=A^TAx$.

**The normal equation is always solvable.** $A^TAx=A^Tb$ is consistent for every $b$, because $\operatorname{col}(A^TA)=\operatorname{col}(A^T)$ and $A^Tb$ trivially lies in $\operatorname{col}(A^T)$.

**Uniqueness depends on rank.** Let $A\in\mathbb{R}^{m\times n}$:

- If $\operatorname{rank}(A)=n$ (full column rank), then $A^TA$ is invertible, $x^*$ is unique, and
  
\[
x^*=(A^TA)^{-1}A^Tb;
\]

- If $\operatorname{rank}(A)<n$, then $x^*$ is not unique, though every solution yields the same $Ax^*$.

**Projection matrix.** In the full-column-rank case the fitted vector is

\[
Ax^*=Pb,\qquad P=A(A^TA)^{-1}A^T .
\]

$P$ projects $\mathbb{R}^m$ onto $\operatorname{col}(A)$; it is idempotent ($P^k=P$) and symmetric ($P^T=P$). Idempotence says projecting twice is the same as projecting once, which is precisely the defining property of a projection.

## Example

Let

\[
A=\begin{bmatrix}1\\1\\1\end{bmatrix},\qquad b=\begin{bmatrix}1\\2\\4\end{bmatrix}.
\]

This fits three observations by a single constant $\hat x$. The normal equation reads

\[
A^TA=3,\qquad A^Tb=7 \Rightarrow 3x=7 \Rightarrow x^*=\frac73 .
\]

The fitted values are $Ax^*=(7/3,7/3,7/3)^T$ and the residual is $(-4/3,-1/3,5/3)^T$. Check orthogonality: $A^Tr=-\frac43-\frac13+\frac53=0$, as required.

For a rank-deficient case, replace $A$ by $\begin{bmatrix}1&1\\1&1\\1&1\end{bmatrix}$ with two identical columns. Then $A^TA=\begin{bmatrix}3&3\\3&3\end{bmatrix}$ is singular and the normal equation only says $x_1+x_2=7/3$: the solution set is a whole line, yet $Ax^*=(7/3,7/3,7/3)^T$ is unchanged.

## Related

- [Least-Squares Linear Fitting](least-squares-fitting.md)
- [Dot Product, Norms, and Orthogonal Projection](dot-product-and-orthogonality.md)
- [QR and Narrow QR Decomposition](qr-decomposition.md)
