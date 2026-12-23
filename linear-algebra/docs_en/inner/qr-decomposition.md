# QR and Narrow QR Decomposition

> Orthogonality and Inner Product Spaces · Gram-Schmidt and QR Decomposition  
> Lecture notes: Chapter 21 §2, §3  
> Original PDFs: [Chapter 21 PDF](../assets/files/Lecture%20Notes/chapter%2021.pdf)

The matrix version of Gram–Schmidt is the QR decomposition. It splits $A$ into an "orthogonal" factor and an "upper triangular" factor, and each of them is useful in its own right.

## Definitions

If $A\in\mathbb{R}^{n\times n}$ can be written as

\[
A=QR,
\]

with $Q\in\mathbb{R}^{n\times n}$ orthogonal and $R\in\mathbb{R}^{n\times n}$ upper triangular, this is a **QR decomposition** of $A$.

For a rectangular ("fat") matrix $A\in\mathbb{R}^{m\times n}$ with $m>n$, a **narrow QR decomposition** is

\[
A=QR,\qquad Q\in\mathbb{R}^{m\times n},\ R\in\mathbb{R}^{n\times n},
\]

where the columns of $Q$ form an orthonormal set and $R$ is upper triangular. Such a $Q$ is called **semi-orthogonal**: $Q^TQ=I_n$, but $QQ^T\ne I_m$ since its rank is $n<m$.

## Key Points and Properties

**Read QR off Gram–Schmidt.** Write the columns of $A$ as $a_1,\dots,a_n$ and run Gram–Schmidt to get orthonormal columns $q_1,\dots,q_n$. Then invert the residual formula:

\[
a_i=\sum_{j<i}\langle a_i,q_j\rangle q_j+r_i=\sum_{j<i}\langle a_i,q_j\rangle q_j+\lVert r_i\rVert q_i .
\]

So $a_i$ is a combination of $q_1,\dots,q_i$ only — precisely the upper triangular pattern "$Q$ times $R$":

\[
R_{ji}=\langle a_i,q_j\rangle\ (j<i),\qquad R_{ii}=\lVert r_i\rVert,\qquad R_{ji}=0\ (j>i).
\]

QR and Gram–Schmidt are two ways of saying the same thing, with the diagonal of $R$ holding the residual lengths. Consequently **a QR decomposition exists whenever the columns of $A$ are linearly independent**; if zero diagonal entries are allowed, every matrix has one (with $Q$ only required to have orthonormal columns).

**Uniqueness needs a sign convention.** If the diagonal of $R$ is required to be positive, the decomposition is unique. Otherwise flipping the sign of one column of $Q$ and the corresponding row of $R$ leaves the product unchanged.

**Relation to the normal equations.** Substitute $A=QR$ into $A^TA\hat x=A^Tb$:

\[
R^TQ^TQR\hat x=R^TQ^Tb\ \Longrightarrow\ R^T R\hat x=R^TQ^Tb\ \Longrightarrow\ R\hat x=Q^Tb .
\]

Since $R$ is upper triangular, back substitution finishes the job. QR turns least squares into a triangular solve and never forms $A^TA$ — which would square the condition number, a numerical sin. That is why QR has displaced the normal equations in practice.

**Narrow QR and least squares.** In the rectangular case $Q$ has only $n$ columns and $QQ^T$ is the projection onto $\operatorname{Col}(A)$. Hence

\[
\hat x=R^{-1}Q^Tb,\qquad p=QQ^Tb,\qquad b-p=(I-QQ^T)b .
\]

The residual is orthogonal to $\operatorname{Col}(A)$, which is the least-squares orthogonality condition expressed in the language of QR.

**Column pivoting.** If the columns of $A$ are nearly dependent, diagonal entries of $R$ can be tiny and the algorithm unstable. Real implementations permute columns first, computing $AP=QR$, so that the diagonal decreases in absolute value.

## Example

Take

\[
A=\begin{bmatrix}1&1\\ 1&0\\ 0&1\end{bmatrix}.
\]

Its columns are exactly the $u_1,u_2$ of the Gram–Schmidt example on the previous page, so

\[
q_1=\frac{1}{\sqrt2}(1,1,0)^T,\qquad q_2=\frac{1}{\sqrt6}(1,-1,2)^T .
\]

The entries of $R$: $R_{11}=\lVert a_1\rVert=\sqrt2$, $R_{12}=\langle a_2,q_1\rangle=\frac{1}{\sqrt2}$, $R_{22}=\lVert r_2\rVert=\sqrt{\tfrac32}$. Therefore

\[
A=\begin{bmatrix}\frac{1}{\sqrt2}&\frac{1}{\sqrt6}\\ \frac{1}{\sqrt2}&-\frac{1}{\sqrt6}\\ 0&\frac{2}{\sqrt6}\end{bmatrix}\begin{bmatrix}\sqrt2&\frac{1}{\sqrt2}\\ 0&\sqrt{\frac32}\end{bmatrix}.
\]

Check the $(2,1)$ entry: $\frac{1}{\sqrt2}\cdot\sqrt2+(-\frac{1}{\sqrt6})\cdot0=1$, correct. Check $(1,2)$: $\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}+\frac{1}{\sqrt6}\cdot\sqrt{\frac32}=\frac12+\frac12=1$, correct. Here $A$ is $3\times2$, $Q$ is $3\times2$ semi-orthogonal and $R$ is $2\times2$ upper triangular — a narrow QR decomposition.

## Related

- [Gram–Schmidt Process](gram-schmidt.md)
- [Orthogonal Matrices](orthogonal-matrices.md)
- [Least Squares and Normal Equations](least-squares.md)
