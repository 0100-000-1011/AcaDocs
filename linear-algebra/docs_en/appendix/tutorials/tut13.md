# Tutorial 13

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial13_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial13_Solutions.pdf)

## Problems

### Question 1

Show that if $A$ and $B$ are two $n\times n$ matrices with the same diagonalizing matrix $X$, then $AB=BA$.

### Question 2

Find an orthogonal matrix $U$ that diagonalizes the following matrix $A$:

\[
A=\begin{bmatrix} 1 & 1 & 1\\ 1 & 1 & 1\\ 1 & 1 & 1 \end{bmatrix}.
\]

### Question 3

Find the symmetric matrix associated with the quadratic forms

\[
x^2+4xy+y^2+2xz+2yz+2z^2
\]

and verify whether the matrix is positive definite or not.

### Question 4

Let $a\in\mathbb{R}$ and

\[
A=\begin{bmatrix} 1 & 1\\ 1 & a \end{bmatrix},\qquad
B=\begin{bmatrix} -2 & 1 & 1\\ 1 & a-4 & 0\\ 1 & 0 & -1 \end{bmatrix}.
\]

Find all values of $a$ for which $A$ is positive definite and $B$ is negative definite.

### Question 5

Rewrite the equation

\[
5x^2+2xy+5y^2=4
\]

in the form $au^2+bv^2=1$ using the change of coordinates

\[
\begin{pmatrix} x\\ y \end{pmatrix}=Q\begin{pmatrix} u\\ v \end{pmatrix},
\]

where $Q$ is orthogonal. Find $a$, $b$, and $Q$.

## Solutions

### Question 1

If $A=XD_1X^{-1}$ and $B=XD_2X^{-1}$, where $D_1$ and $D_2$ are diagonal matrices, then

\[
\begin{aligned}
AB &= (XD_1X^{-1})(XD_2X^{-1})\\
&= XD_1D_2X^{-1}\\
&= XD_2D_1X^{-1}\\
&= (XD_2X^{-1})(XD_1X^{-1})\\
&= BA.
\end{aligned}
\]

### Question 2

\[
\det(A-\lambda I)=-\lambda^2(\lambda-3)=0 \quad\Rightarrow\quad \lambda_1=3,\ \lambda_2=\lambda_3=0.
\]

For $\lambda_1=3$,

\[
A-3I=\begin{bmatrix} -2 & 1 & 1\\ 1 & -2 & 1\\ 1 & 1 & -2 \end{bmatrix},
\]

which has a unit eigenvector

\[
\mathbf{q}_1=\begin{bmatrix} \frac{1}{\sqrt{3}}\\ \frac{1}{\sqrt{3}}\\ \frac{1}{\sqrt{3}} \end{bmatrix}.
\]

$\lambda_2=\lambda_3=0$. The eigenspace corresponding to $\lambda=0$ has dimension $2$. It consists of all vectors $\mathbf{x}$ such that

\[
x_1+x_2+x_3=0.
\]

In this case, we must choose a basis for the eigenspace consisting of orthogonal unit vectors. If we take

\[
\mathbf{q}_2=\frac{1}{\sqrt{2}}\begin{bmatrix} -1\\ 0\\ 1 \end{bmatrix}
\quad\text{and}\quad
\mathbf{q}_3=\frac{1}{\sqrt{6}}\begin{bmatrix} -1\\ 2\\ -1 \end{bmatrix},
\]

then

\[
Q=\begin{bmatrix}
\frac{1}{\sqrt{3}} & -\frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}}\\
\frac{1}{\sqrt{3}} & 0 & \frac{2}{\sqrt{6}}\\
\frac{1}{\sqrt{3}} & \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}}
\end{bmatrix}.
\]

Hence, we have

\[
\begin{bmatrix} 1 & 1 & 1\\ 1 & 1 & 1\\ 1 & 1 & 1 \end{bmatrix}
=
\begin{bmatrix}
\frac{1}{\sqrt{3}} & -\frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}}\\
\frac{1}{\sqrt{3}} & 0 & \frac{2}{\sqrt{6}}\\
\frac{1}{\sqrt{3}} & \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{6}}
\end{bmatrix}
\begin{bmatrix} 3 & 0 & 0\\ 0 & 0 & 0\\ 0 & 0 & 0 \end{bmatrix}
\begin{bmatrix}
\frac{1}{\sqrt{3}} & \frac{1}{\sqrt{3}} & \frac{1}{\sqrt{3}}\\
-\frac{1}{\sqrt{2}} & 0 & \frac{1}{\sqrt{2}}\\
-\frac{1}{\sqrt{6}} & \frac{2}{\sqrt{6}} & -\frac{1}{\sqrt{6}}
\end{bmatrix}.
\]

Note that if you chose different eigenvectors, your matrices will be different. The order of columns in $Q$ should be the same as the order of eigenvalues in the middle matrix.

### Question 3

\[
x^2+4xy+y^2+2xz+2yz+2z^2
=\begin{bmatrix} x & y & z \end{bmatrix}
\begin{bmatrix} 1 & 2 & 1\\ 2 & 1 & 1\\ 1 & 1 & 2 \end{bmatrix}
\begin{bmatrix} x\\ y\\ z \end{bmatrix}.
\]

Let

\[
A=\begin{bmatrix} 1 & 2 & 1\\ 2 & 1 & 1\\ 1 & 1 & 2 \end{bmatrix}.
\]

\[
\det(A-\lambda I)
=\begin{vmatrix} 1-\lambda & 2 & 1\\ 2 & 1-\lambda & 1\\ 1 & 1 & 2-\lambda \end{vmatrix}
=-(\lambda-1)(\lambda-4)(\lambda+1).
\]

The eigenvalues are $1,-1,4$, hence the matrix $A$ is not positive definite. Matrix $A$ is indefinite.

### Question 4

Let $\Delta_k$ be the $k$-th leading principal determinant.

**For $A$.** The determinants are $\Delta_1=1$ and $\Delta_2=a-1$. Positive definiteness requires the signs $(+,+,+)$. $A$ is positive definite exactly when $a>1$.

**For $B$.** The determinants are

\[
\Delta_1=-2,\qquad \Delta_2=7-2a,\qquad \Delta_3=a-3.
\]

Negative definiteness requires the signs $(-,+,-)$. Since $a<3$ implies $7-2a>0$, $B$ is negative definite exactly when $a<3$.

Therefore, both conditions hold exactly when $1<a<3$.

### Question 5

Write the quadratic form as

\[
5x^2+2xy+5y^2
=\begin{bmatrix} x & y \end{bmatrix}
\underbrace{\begin{bmatrix} 5 & 1\\ 1 & 5 \end{bmatrix}}_{A}
\begin{pmatrix} x\\ y \end{pmatrix}.
\]

The off-diagonal entries are both $1$ because each contributes one $xy$ term.

The characteristic equation is

\[
\det(A-\lambda I)
=\begin{vmatrix} 5-\lambda & 1\\ 1 & 5-\lambda \end{vmatrix}
=(5-\lambda)^2-1=(\lambda-4)(\lambda-6)=0.
\]

Thus the eigenvalues are $\lambda_1=4$ and $\lambda_2=6$.

For $\lambda_1=4$, the equation $(A-4I)(s,t)^{\mathsf{T}}=0$ reduces to $s+t=0$, giving the unit eigenvector

\[
\mathbf{q}_1=\frac{1}{\sqrt{2}}\begin{pmatrix} -1\\ 1 \end{pmatrix}.
\]

For $\lambda_2=6$, the equation $(A-6I)(s,t)^{\mathsf{T}}=0$ reduces to $-s+t=0$, giving the unit eigenvector

\[
\mathbf{q}_2=\frac{1}{\sqrt{2}}\begin{pmatrix} 1\\ 1 \end{pmatrix}.
\]

The columns $\mathbf{q}_1,\mathbf{q}_2$ are orthonormal, so $Q=\begin{bmatrix} \mathbf{q}_1 & \mathbf{q}_2 \end{bmatrix}$ is orthogonal and

\[
Q=\frac{1}{\sqrt{2}}\begin{bmatrix} -1 & 1\\ 1 & 1 \end{bmatrix},\qquad
Q^{\mathsf{T}}AQ=\begin{bmatrix} 4 & 0\\ 0 & 6 \end{bmatrix}.
\]

Since $Q=\begin{bmatrix} \mathbf{q}_1 & \mathbf{q}_2 \end{bmatrix}$, the change of coordinates is

\[
\begin{pmatrix} x\\ y \end{pmatrix}
=Q\begin{pmatrix} u\\ v \end{pmatrix}
=u\mathbf{q}_1+v\mathbf{q}_2.
\]

Substituting into the quadratic form gives

\[
\begin{bmatrix} x & y \end{bmatrix} A \begin{pmatrix} x\\ y \end{pmatrix}
=\begin{bmatrix} u & v \end{bmatrix}
\underbrace{Q^{\mathsf{T}}AQ}_{\operatorname{diag}(4,6)}
\begin{pmatrix} u\\ v \end{pmatrix}
=\begin{bmatrix} u & v \end{bmatrix}\begin{pmatrix} 4u\\ 6v \end{pmatrix}
=4u^2+6v^2.
\]

The equation is therefore $4u^2+6v^2=4$. Dividing by $4$ gives

\[
u^2+\frac{3}{2}v^2=1.
\]

Hence $a=1$ and $b=\frac{3}{2}$.
