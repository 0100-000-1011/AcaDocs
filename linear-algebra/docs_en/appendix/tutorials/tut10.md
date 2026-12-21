# Tutorial 10

> Original files：[Questions](../../assets/files/Tutorial%20Slides/Tutorial10_Question.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/Tutorial%2010_Solution.pdf)

## Problems

### Question 1

Let $V=\mathbb{R}^{3}$, show that the following are not inner product.

**(a)** $\langle \mathbf{x},\mathbf{y}\rangle = x_1y_1+x_2y_2+x_3y_3+1$

**(b)** $\langle \mathbf{x},\mathbf{y}\rangle = x_1^{2}y_1^{2}+x_2^{2}y_2^{2}+x_3^{2}y_3^{2}$

where $\mathbf{x}=(x_1,x_2,x_3)^{\mathsf{T}}$, $\mathbf{y}=(y_1,y_2,y_3)^{\mathsf{T}}$.

### Question 2

Let $V$ be an inner product space. Suppose $\mathbf{x}$ and $\mathbf{y}$ are orthogonal vectors in $V$ with $\lVert\mathbf{x}\rVert=2$ and $\lVert\mathbf{y}\rVert=3$. Calculate $\lVert\mathbf{x}+\mathbf{y}\rVert$ and $\lVert\mathbf{x}-\mathbf{y}\rVert$.

### Question 3

Consider the following two vectors in $\mathbb{R}^{3}$:

\[
\mathbf{v}_1=\begin{bmatrix}1\\1\\1\end{bmatrix},
\qquad
\mathbf{v}_2=\begin{bmatrix}1\\-1\\0\end{bmatrix}.
\]

**(a)** Verify that $\mathbf{v}_1$ and $\mathbf{v}_2$ are orthogonal. Then, find a non-zero vector $\mathbf{v}_3$ that is orthogonal to both $\mathbf{v}_1$ and $\mathbf{v}_2$ (i.e., $\mathbf{v}_3$ is in the orthogonal complement of $\operatorname{Span}\{\mathbf{v}_1,\mathbf{v}_2\}$).

**(b)** Normalize the set $\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3\}$ to obtain an orthonormal basis $B=\{\mathbf{u}_1,\mathbf{u}_2,\mathbf{u}_3\}$ for $\mathbb{R}^{3}$.

**(c)** Let $\mathbf{y}=\begin{bmatrix}3\\1\\2\end{bmatrix}$. Using the properties of the orthonormal basis (specifically Slide21 Theorem 21.13), calculate the coordinates of $\mathbf{y}$ with respect to $B$. That is, find scalars $c_1,c_2,c_3$ such that:

\[
\mathbf{y}=c_1\mathbf{u}_1+c_2\mathbf{u}_2+c_3\mathbf{u}_3.
\]

### Question 4

Since $C[a,b]$ is an inner product space (from Slide21), we can define the concept of **Orthogonal Projection**. The "best approximation" of a function $f$ in a subspace $W$ is the projection of $f$ onto $W$.

Consider the function $f(x)=x^{2}$ on the interval $[0,1]$. Find the best linear polynomial approximation $p(x)=c_0+c_1x$ that minimizes the error $\lVert f-p\rVert^{2}$. Use the inner product $\langle f,g\rangle=\int_0^1 f(x)g(x)\,dx$.

### Question 5

Given a collection of points $(x_1,y_1),(x_2,y_2),\dots,(x_n,y_n)$. Let

\[
\mathbf{x}=(x_1,x_2,\dots,x_n)^{\mathsf{T}},\qquad \mathbf{y}=(y_1,y_2,\dots,y_n)^{\mathsf{T}},
\]

\[
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i,\qquad \bar{y}=\frac{1}{n}\sum_{i=1}^{n}y_i,
\]

and let $y=c_0+c_1x$ be the line that gives the least square's solution for the points. Show that if $\bar{x}=0$, then

\[
c_0=\bar{y},\qquad c_1=\frac{\mathbf{x}^{\mathsf{T}}\mathbf{y}}{\mathbf{x}^{\mathsf{T}}\mathbf{x}}.
\]

## Solutions

> 解答幻灯片（11 月 24 日）的 Question 1–3 是课上改用的**修订版**题目，与题目讲义（11 月 19 日）的 Question 1–3 并不相同；Question 4、5 与讲义一致。故讲义版 Question 1–3 在本解答中无对应过程，下面按幻灯片原样给出修订版题干与解答。
> Questions 1–3 of the solution deck (Nov 24) are **revised** versions used in class and differ from Questions 1–3 of the handout (Nov 19); Questions 4 and 5 agree with the handout. The handout versions of Questions 1–3 therefore have no worked solution here, and the revised statements are reproduced below as printed on the slides.

### Question 1

> 本页解答对应课上使用的修订版 Question 1（$2\times 2$ 矩阵空间的正交补），题干与上面讲义中的 Question 1 不同；此处按解答幻灯片原样给出。
> This solution answers the revised Question 1 used in the tutorial session (orthogonal complement in the $2\times 2$ matrix space); its statement differs from Question 1 of the handout above and is reproduced here as printed on the solution slides.

Let $V=M(\mathbb{R}_{2\times 2})$ be the vector space of $2\times 2$ real matrices equipped with the Frobenius inner product defined by $\langle A,B\rangle=\operatorname{tr}(A^{\mathsf{T}}B)$. Let $W$ be the subspace of $V$ consisting of all symmetric matrices (i.e., $W=\{A\in V \mid A=A^{\mathsf{T}}\}$). Find a basis for the orthogonal complement $W^{\perp}$.

Let $A=\begin{bmatrix}a & b\\ c & d\end{bmatrix}\in W^{\perp}$. We require $\langle A,S\rangle=0$ for all symmetric matrices $S=\begin{bmatrix}x & y\\ y & z\end{bmatrix}\in W$. Calculate the inner product:

\[
\langle A,S\rangle=\operatorname{tr}(A^{\mathsf{T}}S)
=\operatorname{tr}\left(\begin{bmatrix}a & c\\ b & d\end{bmatrix}\begin{bmatrix}x & y\\ y & z\end{bmatrix}\right)
=ax+(b+c)y+dz.
\]

For this to be zero for all $x,y,z$, their coefficients must vanish: $a=0$, $d=0$, and $b+c=0\Rightarrow c=-b$. Thus

\[
A=\begin{bmatrix}0 & b\\ -b & 0\end{bmatrix}=b\begin{bmatrix}0 & 1\\ -1 & 0\end{bmatrix}.
\]

Therefore, a basis for $W^{\perp}$ is

\[
\left\{\begin{bmatrix}0 & 1\\ -1 & 0\end{bmatrix}\right\}.
\]

### Question 2

> 本页解答对应课上使用的修订版 Question 2（直和 $U_t\oplus W$），题干与上面讲义中的 Question 2 不同；此处按解答幻灯片原样给出。
> This solution answers the revised Question 2 used in the tutorial session (the direct sum $U_t\oplus W$); its statement differs from Question 2 of the handout above and is reproduced here as printed on the solution slides.

Let $V=\mathbb{R}^{3}$. Let $W=\{(x,y,z)^{\mathsf{T}} \mid x-y=0\}$ and $U_t=\operatorname{span}\{(1,t,t^{2})^{\mathsf{T}}\}$, where $t\in\mathbb{R}$.

**(a)** Find a basis for $W$ and state $\dim(W)$.

**(b)** Find the value(s) of $t$ such that $V=U_t\oplus W$.

**(c)** For $t=2$, decompose the vector $\mathbf{v}=(1,2,3)^{\mathsf{T}}$ into a sum $\mathbf{v}=\mathbf{u}+\mathbf{w}$, where $\mathbf{u}\in U_2$ and $\mathbf{w}\in W$. Show that this decomposition is unique.

**(d)** Let $t=1$. Show that $V\neq U_1\oplus W$. Find a $2$-dimensional subspace $\tilde{W}\subset V$ such that $V=U_1\oplus\tilde{W}$.

**(a)** The subspace $W$ consists of all vectors $(x,y,z)^{\mathsf{T}}$ such that $x=y$. A general vector in $W$ can be written as:

\[
\begin{bmatrix}x\\ x\\ z\end{bmatrix}
=x\begin{bmatrix}1\\ 1\\ 0\end{bmatrix}+z\begin{bmatrix}0\\ 0\\ 1\end{bmatrix}.
\]

Thus, a basis for $W$ is $\{(1,1,0)^{\mathsf{T}},(0,0,1)^{\mathsf{T}}\}$ and $\dim(W)=2$.

**(b)** For $V=U_t\oplus W$ to hold, every vector $\mathbf{v}=(x,y,z)^{\mathsf{T}}\in\mathbb{R}^{3}$ must have a **unique** decomposition $\mathbf{v}=c(1,t,t^{2})^{\mathsf{T}}+(a,a,b)^{\mathsf{T}}$, where $c\in\mathbb{R}$ and $(a,a,b)^{\mathsf{T}}\in W$. This leads to the linear system:

\[
\begin{cases}
x=c+a\\
y=ct+a\\
z=ct^{2}+b
\end{cases}
\quad\Longrightarrow\quad
\begin{bmatrix}1 & 1 & 0\\ t & 1 & 0\\ t^{2} & 0 & 1\end{bmatrix}
\begin{bmatrix}c\\ a\\ b\end{bmatrix}
=\begin{bmatrix}x\\ y\\ z\end{bmatrix}.
\]

The system has a unique solution for all $\mathbf{v}$ if and only if the coefficient matrix is invertible (determinant is non-zero):

\[
\begin{vmatrix}1 & 1 & 0\\ t & 1 & 0\\ t^{2} & 0 & 1\end{vmatrix}
=1(1\cdot 1-0)-1(t\cdot 1-0)+0=1-t.
\]

Setting the determinant to zero gives $1-t=0\Rightarrow t=1$. Therefore, $V=U_t\oplus W$ for all $t\in\mathbb{R}$ **except** $t=1$.

**(c)** For $t=2$, $U_2=\operatorname{span}\{(1,2,4)^{\mathsf{T}}\}$. We want to find scalars $a,b,c$ such that:

\[
\begin{bmatrix}1\\ 2\\ 3\end{bmatrix}
=a\begin{bmatrix}1\\ 2\\ 4\end{bmatrix}+b\begin{bmatrix}1\\ 1\\ 0\end{bmatrix}+c\begin{bmatrix}0\\ 0\\ 1\end{bmatrix}.
\]

This yields the system:

\[
\begin{cases}
a+b=1\\
2a+b=2\\
4a+c=3
\end{cases}
\]

Subtracting the first equation from the second gives $a=1$. Then $b=1-1=0$. Finally, $4(1)+c=3\Rightarrow c=-1$. So, $\mathbf{u}=(1,2,4)^{\mathsf{T}}\in U_2$ and $\mathbf{w}=(0,0,-1)^{\mathsf{T}}\in W$. Thus, $\mathbf{v}=\mathbf{u}+\mathbf{w}$.

Uniqueness follows directly from the fact that $U_2\cap W=\{\mathbf{0}\}$ (as proven in part b, $t=2\neq 1$).

**(d)** For $t=1$, $U_1=\operatorname{span}\{(1,1,1)^{\mathsf{T}}\}$. Since $(1,1,1)^{\mathsf{T}}=(1,1,0)^{\mathsf{T}}+(0,0,1)^{\mathsf{T}}\in W$, we have $U_1\subset W$. Thus $U_1\cap W=U_1\neq\{\mathbf{0}\}$, so $V\neq U_1\oplus W$.

To find a $2$-dimensional subspace $\tilde{W}$ such that $V=U_1\oplus\tilde{W}$, we need a basis for $\tilde{W}$ that is linearly independent from $(1,1,1)^{\mathsf{T}}$. Choose:

\[
\tilde{W}=\operatorname{span}\left\{
\begin{bmatrix}1\\ -1\\ 0\end{bmatrix},
\begin{bmatrix}0\\ 0\\ 1\end{bmatrix}
\right\}.
\]

Consider the matrix formed by the spanning vectors:

\[
\begin{vmatrix}1 & 1 & 0\\ 1 & -1 & 0\\ 1 & 0 & 1\end{vmatrix}=-2\neq 0.
\]

Since the determinant is non-zero, the vectors are linearly independent. Therefore, $U_1\cap\tilde{W}=\{\mathbf{0}\}$ and $\dim(U_1)+\dim(\tilde{W})=3$, which implies $V=U_1\oplus\tilde{W}$.

### Question 3

> 本页解答对应课上使用的修订版 Question 3（最小二乘拟合圆），题干与上面讲义中的 Question 3 不同；此处按解答幻灯片原样给出。
> This solution answers the revised Question 3 used in the tutorial session (least squares circle fitting); its statement differs from Question 3 of the handout above and is reproduced here as printed on the solution slides.

Given three data points in 2D space: $(0,1)$, $(2,1)$, and $(1,0)$. We want to fit a circle with equation $x^{2}+y^{2}+Dx+Ey+F=0$ using the least squares method.

**(a)** Formulate this as a linear system $A\mathbf{c}=\mathbf{b}$ where $\mathbf{c}=(D,E,F)^{\mathsf{T}}$.

**(b)** Solve the normal equations $A^{\mathsf{T}}A\mathbf{c}=A^{\mathsf{T}}\mathbf{b}$ to find $D,E,F$. What is the estimated center and radius?

**(a)** For each $(x_i,y_i)$, $Dx_i+Ey_i+F=-(x_i^{2}+y_i^{2})$. The system is:

\[
\begin{bmatrix}0 & 1 & 1\\ 2 & 1 & 1\\ 1 & 0 & 1\end{bmatrix}
\begin{bmatrix}D\\ E\\ F\end{bmatrix}
=\begin{bmatrix}-1\\ -5\\ -1\end{bmatrix}.
\]

**(b)** Compute normal equations:

\[
A^{\mathsf{T}}A=\begin{bmatrix}5 & 2 & 3\\ 2 & 2 & 2\\ 3 & 2 & 3\end{bmatrix},
\qquad
A^{\mathsf{T}}\mathbf{b}=\begin{bmatrix}-11\\ -6\\ -7\end{bmatrix}.
\]

Solving

\[
\begin{bmatrix}5 & 2 & 3\\ 2 & 2 & 2\\ 3 & 2 & 3\end{bmatrix}
\begin{bmatrix}D\\ E\\ F\end{bmatrix}
=\begin{bmatrix}-11\\ -6\\ -7\end{bmatrix}
\]

yields $D=-2$, $E=-2$, $F=1$. The equation is $x^{2}+y^{2}-2x-2y+1=0\Rightarrow (x-1)^{2}+(y-1)^{2}=1$. The center is $(1,1)$ and radius is $1$.

### Question 4

We seek $p$ such that $f-p$ is orthogonal to the basis $\{1,x\}$. The normal equations are:

\[
\begin{cases}
c_0\langle 1,1\rangle+c_1\langle x,1\rangle=\langle x^{2},1\rangle\\
c_0\langle 1,x\rangle+c_1\langle x,x\rangle=\langle x^{2},x\rangle
\end{cases}
\]

Compute the integrals:

\[
\langle 1,1\rangle=1,\qquad \langle x,1\rangle=\frac{1}{2},\qquad \langle x,x\rangle=\frac{1}{3},
\]

\[
\langle x^{2},1\rangle=\int_0^1 x^{2}\,dx=\frac{1}{3},\qquad
\langle x^{2},x\rangle=\int_0^1 x^{3}\,dx=\frac{1}{4}.
\]

The system becomes:

\[
\begin{cases}
c_0+\frac{1}{2}c_1=\frac{1}{3}\\[2pt]
\frac{1}{2}c_0+\frac{1}{3}c_1=\frac{1}{4}
\end{cases}
\]

Solving yields $c_1=1$, $c_0=-\frac{1}{6}$. The best approximation is $p(x)=-\frac{1}{6}+x$.

### Question 5

This is equivalent to find least square solution to linear system

\[
\begin{bmatrix}1 & x_1\\ 1 & x_2\\ \vdots & \vdots\\ 1 & x_n\end{bmatrix}
\begin{bmatrix}c_0\\ c_1\end{bmatrix}
=\begin{bmatrix}y_1\\ y_2\\ \vdots\\ y_n\end{bmatrix},
\]

\[
\begin{bmatrix}1 & 1 & \dots & 1\\ x_1 & x_2 & \dots & x_n\end{bmatrix}
\begin{bmatrix}1 & x_1\\ 1 & x_2\\ \vdots & \vdots\\ 1 & x_n\end{bmatrix}
\begin{bmatrix}c_0\\ c_1\end{bmatrix}
=
\begin{bmatrix}1 & 1 & \dots & 1\\ x_1 & x_2 & \dots & x_n\end{bmatrix}
\begin{bmatrix}y_1\\ y_2\\ \vdots\\ y_n\end{bmatrix},
\]

so the system becomes

\[
\begin{bmatrix}n & \sum_{i=1}^{n}x_i\\[4pt] \sum_{i=1}^{n}x_i & \sum_{i=1}^{n}x_i^{2}\end{bmatrix}
\begin{bmatrix}c_0\\ c_1\end{bmatrix}
=\begin{bmatrix}\sum_{i=1}^{n}y_i\\[4pt] \sum_{i=1}^{n}x_iy_i\end{bmatrix}.
\]

Note that $\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i=0$, we obtain that

\[
c_0=\frac{1}{n}\sum_{i=1}^{n}y_i=\bar{y},
\qquad
c_1=\frac{\sum_{i=1}^{n}x_iy_i}{\sum_{i=1}^{n}x_i^{2}}=\frac{\mathbf{x}^{\mathsf{T}}\mathbf{y}}{\mathbf{x}^{\mathsf{T}}\mathbf{x}}.
\]
