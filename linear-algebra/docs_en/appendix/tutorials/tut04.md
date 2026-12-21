# Tutorial 4

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut4_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut4_Answers.pdf)

## Problems

### Question 1

Let

\[
A=\begin{bmatrix}1&2&3\\2&5&3\\1&0&8\end{bmatrix}.
\]

(a) Use Gauss-Jordan elimination on $[A\mid I_3]$ to find $A^{-1}$.
(b) Hence solve $A\mathbf{x}=\mathbf{b}$ with $\mathbf{b}=(1,1,1)^{\mathsf{T}}$.
(c) Let $B=\begin{bmatrix}1&0\\0&1\\1&1\end{bmatrix}$. Find the matrix $X$ such that $AX=B$, using the method $[A\mid B]\to[I\mid X]$.

### Question 2

Consider the linear system

\[
\begin{cases}
x_1+2x_2+x_4=3,\\
x_3-x_4=2,\\
x_1+2x_2+x_3=5.
\end{cases}
\]

(a) Reduce the augmented matrix to reduced row-echelon form, and write the general solution in parametric vector form.
(b) Identify one particular solution $\mathbf{w}_0$ and all the homogeneous solutions.

### Question 3

Let

\[
\mathbf{v}_1=\begin{bmatrix}1\\-1\\2\end{bmatrix},\qquad
\mathbf{v}_2=\begin{bmatrix}2\\1\\-1\end{bmatrix},\qquad
\mathbf{v}_3=\begin{bmatrix}7\\-1\\4\end{bmatrix},\qquad
\mathbf{v}_4=\begin{bmatrix}0\\1\\1\end{bmatrix}.
\]

(a) Determine whether $\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3,\mathbf{v}_4\}$ is linearly independent.
(b) If it is linearly dependent, find a nontrivial linear relation, and express one of the vectors as a linear combination of the others.

### Question 4

(a) Describe $\operatorname{Span}\left\{\begin{bmatrix}1\\2\end{bmatrix},\begin{bmatrix}2\\4\end{bmatrix}\right\}$ geometrically, and decide whether it spans $\mathbb{R}^2$.
(b) Let $\mathbf{u},\mathbf{v}\in\mathbb{R}^n$ be nonzero vectors. Prove

\[
\operatorname{Span}\{\mathbf{u},\mathbf{v}\}=\operatorname{Span}\{\mathbf{u}\}\iff \mathbf{u},\mathbf{v}\text{ are linearly dependent.}
\]

### Question 5

Determine, with justification, which of the following sets are subspaces.
(a) $H=\{A\in\mathbb{R}^{n\times n}: A^{\mathsf{T}}=A\}$ (the symmetric matrices) in $\mathbb{R}^{n\times n}$.
(b) $H=\{f\in C[0,1]: f(0)=0\}$.

## Solutions

### Question 1

**(a)**

\[
[A\mid I]=\left[\begin{array}{ccc|ccc}
1&2&3&1&0&0\\
2&5&3&0&1&0\\
1&0&8&0&0&1
\end{array}\right]
\xrightarrow[R_3\to R_3-R_1]{R_2\to R_2-2R_1}
\left[\begin{array}{ccc|ccc}
1&2&3&1&0&0\\
0&1&-3&-2&1&0\\
0&-2&5&-1&0&1
\end{array}\right]
\]

\[
\xrightarrow[R_3\to -R_3]{R_3\to R_3+2R_2}
\left[\begin{array}{ccc|ccc}
1&2&3&1&0&0\\
0&1&-3&-2&1&0\\
0&0&1&5&-2&-1
\end{array}\right]
\xrightarrow[R_1\to R_1-3R_3]{R_2\to R_2+3R_3}
\left[\begin{array}{ccc|ccc}
1&2&0&-14&6&3\\
0&1&0&13&-5&-3\\
0&0&1&5&-2&-1
\end{array}\right]
\]

\[
\xrightarrow{R_1\to R_1-2R_2}
\left[\begin{array}{ccc|ccc}
1&0&0&-40&16&9\\
0&1&0&13&-5&-3\\
0&0&1&5&-2&-1
\end{array}\right].
\]

Hence

\[
A^{-1}=\begin{bmatrix}-40&16&9\\13&-5&-3\\5&-2&-1\end{bmatrix}.
\]

**(b)**

\[
\mathbf{x}=A^{-1}\mathbf{b}=\begin{bmatrix}-40&16&9\\13&-5&-3\\5&-2&-1\end{bmatrix}\begin{bmatrix}1\\1\\1\end{bmatrix}=\begin{bmatrix}-15\\5\\2\end{bmatrix},
\]

and $A\mathbf{x}=(1,1,1)^{\mathsf{T}}=\mathbf{b}$.

**(c)**

\[
X=A^{-1}B=\begin{bmatrix}-40&16&9\\13&-5&-3\\5&-2&-1\end{bmatrix}\begin{bmatrix}1&0\\0&1\\1&1\end{bmatrix}=\begin{bmatrix}-31&25\\10&-8\\4&-3\end{bmatrix}.
\]

Equivalently, one reduces $[A\mid B]$ to $[I\mid X]$ by the same row operations as in (a).

### Question 2

**(a)**

\[
\left[\begin{array}{cccc|c}
1&2&0&1&3\\
0&0&1&-1&2\\
1&2&1&0&5
\end{array}\right]
\xrightarrow{R_3\to R_3-R_1}
\left[\begin{array}{cccc|c}
1&2&0&1&3\\
0&0&1&-1&2\\
0&0&1&-1&2
\end{array}\right]
\xrightarrow{R_3\to R_3-R_2}
\left[\begin{array}{cccc|c}
1&2&0&1&3\\
0&0&1&-1&2\\
0&0&0&0&0
\end{array}\right].
\]

Pivot columns are 1, 3, so $x_2,x_4$ are free, and

\[
x_1=3-2x_2-x_4,\qquad x_3=2+x_4.
\]

Hence

\[
\mathbf{x}=\begin{bmatrix}3\\0\\2\\0\end{bmatrix}+x_2\begin{bmatrix}-2\\1\\0\\0\end{bmatrix}+x_4\begin{bmatrix}-1\\0\\1\\1\end{bmatrix},\qquad x_2,x_4\in\mathbb{R}.
\]

**(b)** By Definition 9.4,

\[
\mathbf{w}_0=\begin{bmatrix}3\\0\\2\\0\end{bmatrix}
\]

is a particular solution of $A\mathbf{x}=\mathbf{b}$, while the homogeneous solutions are exactly

\[
x_2\begin{bmatrix}-2\\1\\0\\0\end{bmatrix}+x_4\begin{bmatrix}-1\\0\\1\\1\end{bmatrix},\qquad x_2,x_4\in\mathbb{R}.
\]

### Question 3

**(a)** Let $A=[\mathbf{v}_1\ \mathbf{v}_2\ \mathbf{v}_3\ \mathbf{v}_4]$:

\[
A=\begin{bmatrix}1&2&7&0\\-1&1&-1&1\\2&-1&4&1\end{bmatrix}
\xrightarrow{\text{RREF}}
\begin{bmatrix}1&0&3&0\\0&1&2&0\\0&0&0&1\end{bmatrix}.
\]

Only 3 pivot columns for 4 vectors, so the set is linearly dependent (Definition 10.2).

**(b)** Reading column 3 (non-pivot) off the RREF,

\[
\mathbf{v}_3=3\mathbf{v}_1+2\mathbf{v}_2,\qquad\text{i.e.}\qquad 3\mathbf{v}_1+2\mathbf{v}_2-\mathbf{v}_3=\mathbf{0},
\]

with coefficients $(3,2,-1,0)\neq\mathbf{0}$.

### Question 4

**(a)** Since $(2,4)^{\mathsf{T}}=2(1,2)^{\mathsf{T}}$, the two vectors are linearly dependent, so

\[
\operatorname{Span}\left\{\begin{bmatrix}1\\2\end{bmatrix},\begin{bmatrix}2\\4\end{bmatrix}\right\}=\left\{t\begin{bmatrix}1\\2\end{bmatrix}: t\in\mathbb{R}\right\}=\operatorname{Span}\left\{\begin{bmatrix}1\\2\end{bmatrix}\right\}.
\]

Geometrically this is the line through the origin in direction $(1,2)$. It is not $\mathbb{R}^2$: if $t(1,2)^{\mathsf{T}}=(1,0)^{\mathsf{T}}$ then $2t=0$, hence $t=0$ and $t(1,2)^{\mathsf{T}}=(0,0)^{\mathsf{T}}\neq(1,0)^{\mathsf{T}}$.

**(b)** ($\Leftarrow$) Let $\mathbf{u},\mathbf{v}$ be linearly dependent and $\mathbf{u}\neq\mathbf{0}$. Then there are $c_1,c_2$, not both zero, with $c_1\mathbf{u}+c_2\mathbf{v}=\mathbf{0}$. If $c_1=0$ then $c_2\mathbf{v}=\mathbf{0}$ with $c_2\neq 0$, giving $\mathbf{v}=\mathbf{0}$, contradicting $\mathbf{v}\neq\mathbf{0}$. Hence $c_1\neq 0$ and

\[
\mathbf{v}=-\frac{c_1}{c_2}\mathbf{u}\in\operatorname{Span}\{\mathbf{u}\},
\]

so $\operatorname{Span}\{\mathbf{u},\mathbf{v}\}\subseteq\operatorname{Span}\{\mathbf{u}\}$; the reverse inclusion is obvious, hence equality.

($\Rightarrow$) Suppose $\operatorname{Span}\{\mathbf{u},\mathbf{v}\}=\operatorname{Span}\{\mathbf{u}\}$. Then $\mathbf{v}\in\operatorname{Span}\{\mathbf{u}\}$, say $\mathbf{v}=k\mathbf{u}$. Hence $k\mathbf{u}-\mathbf{v}=\mathbf{0}$ with $(k,-1)\neq(0,0)$, so $\mathbf{u},\mathbf{v}$ are linearly dependent.

### Question 5

**(a)** Here $\mathbb{R}^{n\times n}$ is a vector space (Fact 11.3). Check Definition 11.8.

(i) $O^{\mathsf{T}}=O$, so $O$ is symmetric, i.e. $O\in H$ and $H\neq\varnothing$.

(ii) Let $A,B\in H$, i.e. $A^{\mathsf{T}}=A$, $B^{\mathsf{T}}=B$. By Property 5.7,

\[
(A+B)^{\mathsf{T}}=A^{\mathsf{T}}+B^{\mathsf{T}}=A+B,
\]

so $A+B\in H$.

(iii) Let $A\in H$ and $\alpha\in\mathbb{R}$. By Property 5.7,

\[
(\alpha A)^{\mathsf{T}}=\alpha A^{\mathsf{T}}=\alpha A,
\]

so $\alpha A\in H$.

Hence $H$ is a subspace of $\mathbb{R}^{n\times n}$.

**(b)** Here $C[0,1]$ is a vector space (Example 11.5), and two functions are equal if and only if they agree at every point of $[0,1]$.

(i) The zero function $z(x)=0$ satisfies $z(0)=0$, so $z\in H$.

(ii) Let $f,g\in H$, i.e. $f(0)=g(0)=0$. Then

\[
(f+g)(0)=f(0)+g(0)=0+0=0,
\]

so $f+g\in H$.

(iii) Let $f\in H$ and $\alpha\in\mathbb{R}$. Then

\[
(\alpha f)(0)=\alpha f(0)=\alpha\cdot 0=0,
\]

so $\alpha f\in H$.

Hence $H$ is a subspace of $C[0,1]$.
