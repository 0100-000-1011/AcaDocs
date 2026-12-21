# Tutorial 5

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial_5_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial_5_Solutions.pdf)

## Problems

### Question 1

Let $S=\{\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3\}\subset\mathbb{R}^m$ and $\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3$ are linearly independent. Define

\[
\begin{aligned}
\mathbf{u}_1 &= \mathbf{v}_1+\mathbf{v}_2+\mathbf{v}_3,\\
\mathbf{u}_2 &= -\mathbf{v}_1+\mathbf{v}_2+\mathbf{v}_3,\\
\mathbf{u}_3 &= 3\mathbf{v}_2+\mathbf{v}_3.
\end{aligned}
\]

Show that $\mathbf{u}_1,\mathbf{u}_2,\mathbf{u}_3$ are linearly independent.

### Question 2

Determine the dimensions of the following spaces over $\mathbb{R}$.

(a)

\[
W_a=\operatorname{Span}\left\{\begin{bmatrix}1\\-2\\2\end{bmatrix},\begin{bmatrix}2\\-2\\4\end{bmatrix},\begin{bmatrix}-3\\3\\6\end{bmatrix}\right\}.
\]

(b)

\[
W_b=\operatorname{Span}\left\{(x-2)(x+2),\ x^2(x^4-2),\ x^6-8\right\}.
\]

### Question 3

Let $A$ be a fixed matrix in $\mathbb{R}^{n\times n}$ and let $S$ be the set of all matrices that commute with $A$, that is,

\[
S=\{B\in\mathbb{R}^{n\times n}: AB=BA\}.
\]

Show that $S$ is a subspace of $\mathbb{R}^{n\times n}$.

### Question 4

Let $B$ and $C$ be the following ordered bases of $\mathbb{R}^3$:

\[
B=\left\{\begin{bmatrix}1\\1\\0\end{bmatrix},\begin{bmatrix}0\\1\\1\end{bmatrix},\begin{bmatrix}1\\0\\1\end{bmatrix}\right\},\qquad C=\left\{\begin{bmatrix}1\\0\\0\end{bmatrix},\begin{bmatrix}1\\1\\0\end{bmatrix},\begin{bmatrix}1\\1\\1\end{bmatrix}\right\}.
\]

Let $\mathbf{v}=(3,1,0)^{\mathsf{T}}$.

(a) Find the coordinate vector $[\mathbf{v}]_B$.

(b) Find the matrix $T$ in the coordinate relation

\[
[\mathbf{u}]_C=T[\mathbf{u}]_B\quad\text{for every }\mathbf{u}\in\mathbb{R}^3,
\]

where $T$ is the transition matrix corresponding to the change of basis from $B$ to $C$.

(c) Use $T$ to find $[\mathbf{v}]_C$, and verify your answer by expressing $\mathbf{v}$ as a linear combination of the vectors in $C$.

## Solutions

### Question 1

Suppose $a_1\mathbf{u}_1+a_2\mathbf{u}_2+a_3\mathbf{u}_3=\mathbf{0}$. Substituting the definitions gives

\[
(a_1-a_2)\mathbf{v}_1+(a_1+a_2+3a_3)\mathbf{v}_2+(a_1+a_2+a_3)\mathbf{v}_3=\mathbf{0}.
\]

Since $\mathbf{v}_1,\mathbf{v}_2,\mathbf{v}_3$ are linearly independent,

\[
\begin{cases}
a_1-a_2=0,\\
a_1+a_2+3a_3=0,\\
a_1+a_2+a_3=0.
\end{cases}
\]

Subtracting the last two equations gives $2a_3=0$. The remaining equations give $a_1=a_2=0$.

Thus the only solution is $a_1=a_2=a_3=0$, so $\mathbf{u}_1,\mathbf{u}_2,\mathbf{u}_3$ are linearly independent.

### Question 2

**(a)** Place the three vectors in the columns of a matrix:

\[
A=\begin{bmatrix}1&2&-3\\-2&-2&3\\2&4&6\end{bmatrix}
\xrightarrow[R_3\to R_3-2R_1]{R_2\to R_2+2R_1}
\begin{bmatrix}1&2&-3\\0&2&-3\\0&0&12\end{bmatrix}.
\]

There are three pivots, so $\operatorname{rank}(A)=3$. The three columns of $A$ are linearly independent and form a basis of $W_a$.

\[
\boxed{\dim W_a=3.}
\]

In fact, $W_a=\mathbb{R}^3$.

**(b)** Write

\[
p_1=x^2-4,\qquad p_2=x^6-2x^2,\qquad p_3=x^6-8.
\]

Since $p_3=2p_1+p_2$,

\[
W_b=\operatorname{Span}\{p_1,p_2\}.
\]

To check independence, suppose $ap_1+bp_2=0$. Then

\[
bx^6+(a-2b)x^2-4a=0.
\]

Comparing the coefficients of $x^6$ and the constant term gives $b=0$ and $-4a=0$. Thus $a=b=0$.

Hence $\{p_1,p_2\}$ is a basis of $W_b$, and

\[
\boxed{\dim W_b=2.}
\]

### Question 3

The zero matrix $O$ belongs to $S$, since $AO=O=OA$.

Let $B,C\in S$ and $\alpha,\beta\in\mathbb{R}$. Since $AB=BA$ and $AC=CA$,

\[
\begin{aligned}
A(\alpha B+\beta C) &= \alpha AB+\beta AC\\
&= \alpha BA+\beta CA\\
&= (\alpha B+\beta C)A.
\end{aligned}
\]

Thus $\alpha B+\beta C\in S$.

Therefore $S$ is a subspace of $\mathbb{R}^{n\times n}$.

### Question 4

**(a)** Write $B=\{\mathbf{b}_1,\mathbf{b}_2,\mathbf{b}_3\}$ and let $[\mathbf{v}]_B=(a_1,a_2,a_3)^{\mathsf{T}}$. Then

\[
a_1\mathbf{b}_1+a_2\mathbf{b}_2+a_3\mathbf{b}_3=\mathbf{v},
\]

so

\[
\begin{bmatrix}1&0&1\\1&1&0\\0&1&1\end{bmatrix}\begin{bmatrix}a_1\\a_2\\a_3\end{bmatrix}=\begin{bmatrix}3\\1\\0\end{bmatrix}.
\]

Equivalently, $a_1+a_3=3$, $a_1+a_2=1$, and $a_2+a_3=0$. Solving gives $a_1=2$, $a_2=-1$, and $a_3=1$.

\[
\boxed{[\mathbf{v}]_B=\begin{bmatrix}2\\-1\\1\end{bmatrix}}.
\]

**(b)** Write $C=\{\mathbf{c}_1,\mathbf{c}_2,\mathbf{c}_3\}$. Since

\[
\mathbf{b}_1=\mathbf{c}_2,\qquad \mathbf{b}_2=-\mathbf{c}_1+\mathbf{c}_3,\qquad \mathbf{b}_3=\mathbf{c}_1-\mathbf{c}_2+\mathbf{c}_3,
\]

their coordinate vectors relative to $C$ are

\[
[\mathbf{b}_1]_C=\begin{bmatrix}0\\1\\0\end{bmatrix},\qquad
[\mathbf{b}_2]_C=\begin{bmatrix}-1\\0\\1\end{bmatrix},\qquad
[\mathbf{b}_3]_C=\begin{bmatrix}1\\-1\\1\end{bmatrix}.
\]

By Theorem 12.15 (Slide 12), these coordinate vectors are the columns of $T$:

\[
T=\begin{bmatrix}[\mathbf{b}_1]_C&[\mathbf{b}_2]_C&[\mathbf{b}_3]_C\end{bmatrix}=\boxed{\begin{bmatrix}0&-1&1\\1&0&-1\\0&1&1\end{bmatrix}}.
\]

**(c)** Apply the transition matrix $T$ to $[\mathbf{v}]_B$:

\[
[\mathbf{v}]_C=T[\mathbf{v}]_B=\begin{bmatrix}0&-1&1\\1&0&-1\\0&1&1\end{bmatrix}\begin{bmatrix}2\\-1\\1\end{bmatrix}=\boxed{\begin{bmatrix}2\\1\\0\end{bmatrix}}.
\]

To verify, write $C=\{\mathbf{c}_1,\mathbf{c}_2,\mathbf{c}_3\}$. Then

\[
2\mathbf{c}_1+\mathbf{c}_2+0\mathbf{c}_3=2\begin{bmatrix}1\\0\\0\end{bmatrix}+\begin{bmatrix}1\\1\\0\end{bmatrix}=\begin{bmatrix}3\\1\\0\end{bmatrix}=\mathbf{v}.
\]

The same vector has different coordinates relative to $B$ and $C$.
