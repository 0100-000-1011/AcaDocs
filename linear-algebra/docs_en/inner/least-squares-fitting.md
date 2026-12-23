# Least-Squares Linear Fitting

> Orthogonality and Inner Product Spaces · Least Squares  
> Lecture notes: Chapter 19 §3  
> Original PDFs: [Chapter 19 PDF](../assets/files/Lecture%20Notes/chapter%2019.pdf)

The everyday use of least squares is fitting data. Given a cloud of points, drawing the line that "hugs them best" is nothing but a least-squares problem for an overdetermined system — more equations than unknowns, usually unsolvable, so we settle for the closest approximation.

## Definitions

Given points $(x_1,y_1),\dots,(x_n,y_n)$, we want the line $y=ax+b$ to stay close to all of them. Define the residual vector

\[
r=\begin{bmatrix}y_1\\ \vdots\\ y_n\end{bmatrix}-\begin{bmatrix}ax_1+b\\ \vdots\\ ax_n+b\end{bmatrix},
\]

and minimise $\lVert r\rVert$. This is **linear fitting**.

Cast it as $Ac=\beta$: take

\[
A=\begin{bmatrix}x_1 & 1\\ \vdots & \vdots\\ x_n & 1\end{bmatrix},\qquad c=\begin{bmatrix}a\\ b\end{bmatrix},\qquad \beta=\begin{bmatrix}y_1\\ \vdots\\ y_n\end{bmatrix}.
\]

Then $Ac$ is exactly the vector of fitted values, and we are minimising $\lVert \beta-Ac\rVert$.

## Key Points and Properties

There are two unknowns $a,b$ and $k$ equations. As soon as $k\ge 2$ and the $x_i$ are not all equal, the columns of $A$ are independent, $\operatorname{rank}(A)=2$, $A^TA$ is invertible, and the fitted line is unique, given by the normal equation $A^TAc=A^T\beta$.

Written out, the normal equation becomes the two familiar relations

\[
\left(\sum x_i^2\right)a+\left(\sum x_i\right)b=\sum x_iy_i,
\]

\[
\left(\sum x_i\right)a+k\,b=\sum y_i .
\]

Their solution is

\[
a=\frac{k\sum x_iy_i-\left(\sum x_i\right)\left(\sum y_i\right)}{k\sum x_i^2-\left(\sum x_i\right)^2},\qquad b=\bar y-a\bar x,
\]

where $\bar x,\bar y$ are the means. In particular the least-squares line always passes through $(\bar x,\bar y)$ — a handy self-check.

If the model is a polynomial $y=a_0+a_1x+a_2x^2$ rather than a line, simply take the $j$-th column of $A$ to be $x_i^{\,j}$. **"Linear" in linear fitting means linear in the parameters, not in $x$.** That is why polynomial fitting and even circle fitting fit into the same normal-equation machinery.

## Example

Four points $(0,1),(1,2),(2,4),(3,5)$.

\[
\textstyle\sum x_i=6,\ \sum y_i=12,\ \sum x_i^2=14,\ \sum x_iy_i=0+2+8+15=25,\ k=4 .
\]

Hence

\[
a=\frac{4\cdot 25-6\cdot 12}{4\cdot 14-36}=\frac{100-72}{56-36}=\frac{28}{20}=1.4,\qquad b=3-1.4\cdot 1.5=0.9 .
\]

The fitted line is $y=1.4x+0.9$. Check the mean point: $\bar x=1.5$, $\bar y=3$, and $1.4(1.5)+0.9=3$, as required.

The residuals $y_i-(1.4x_i+0.9)$ are $0.1$, $-0.3$, $0.3$, $-0.1$. They sum to zero — the second normal equation guarantees exactly that, giving another instant sanity check.

## Related

- [Least Squares and Normal Equations](least-squares.md)
- [QR and Narrow QR Decomposition](qr-decomposition.md)
- [Dot Product, Norms, and Orthogonal Projection](dot-product-and-orthogonality.md)
