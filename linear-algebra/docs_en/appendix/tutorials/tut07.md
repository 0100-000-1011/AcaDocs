# Tutorial 7

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial7_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial7_Answers.pdf)

## Problems

### Question 1

Let

\[
A=\begin{bmatrix}1&-3&2&0\\0&1&0&-1\\0&0&-4&-3\\0&0&0&-2\end{bmatrix}
\begin{bmatrix}-2&0&0&0\\-3&-4&0&0\\-1&0&1&0\\0&2&-3&1\end{bmatrix}
\begin{bmatrix}1&0&0&0\\0&1&0&0\\0&0&-4&0\\0&0&0&-2\end{bmatrix}.
\]

(a) Calculate the determinant of $A$.

(b) Find $B$, the reduced REF of $A$.

(c) Calculate the rank and nullity of $A$.

### Question 2

Let

\[
A=\begin{bmatrix}1&-3&2&0\\2&1&0&-1\\4&8&-4&-3\\1&10&-6&-2\end{bmatrix}.
\]

(a) Transform $A$ to RREF.

(b) Deduce the value of $\lvert A\rvert$.

### Question 3

Let $A=(a_{ij})$ be an $n\times n$ matrix such that the sum of the entries in each row of $A$ is equal to $0$, i.e.,

\[
a_{i1}+a_{i2}+\cdots+a_{in}=0,\qquad i=1,2,\dots,n.
\]

Using the properties of determinants under row/column operations, prove that

\[
\det(A)=0.
\]

### Question 4

Let $V=C[0,2\pi]$ be the set of all real-valued continuous functions on $[0,2\pi]$, with the usual addition and scalar multiplication. Consider the following subsets of $V$:

\[
W_1=\{f\in V\mid f(0)+f(2\pi)=0\},
\]

\[
W_2=\left\{f\in V\ \middle|\ \int_0^{2\pi} f(x)\,dx=0\right\}.
\]

(a) Prove that both $W_1$ and $W_2$ are subspaces of $V$.

(b) Is $W_1\cup W_2$ a subspace of $V$? Justify your answer.

### Question 5

Let $A,B\in\mathbb{R}^{n\times n}$, and $A+2I=B+AB$. Show that $AB=BA$.

## Solutions

### Question 1

(a) $A=ULD$, where the first matrix $U$ is upper triangular, the second matrix $L$ is lower triangular, and the third matrix $D$ is diagonal. The determinant of $A$ is

\[
\begin{aligned}
\lvert A\rvert
&=\bigl(1\times 1\times(-4)\times(-2)\bigr)\times\bigl((-2)\times(-4)\times 1\times 1\bigr)\\
&\qquad\times\bigl(1\times 1\times(-4)\times(-2)\bigr)\\
&=8^{3}.
\end{aligned}
\]

(b) Because $\lvert A\rvert\neq 0$, then $A$ is invertible. Consequently, the reduced REF of $A$ is the identity matrix, so $B=I\in\mathbb{R}^{4\times 4}$.

(c) The number of non-zero rows of $B$ is $4$, so $\operatorname{rank}(A)=4$, and by the rank-nullity theorem, $n(A)=4-\operatorname{rank}(A)=0$, where $n(A)$ denotes the nullity of $A$.

### Question 2

(a)

\[
\begin{aligned}
A&=\begin{bmatrix}1&-3&2&0\\2&1&0&-1\\4&8&-4&-3\\1&10&-6&-2\end{bmatrix}
\xrightarrow{\substack{R_2\to R_2-2R_1\\ R_3\to R_3-4R_1\\ R_4\to R_4-R_1}}
A_1=\begin{bmatrix}1&-3&2&0\\0&7&-4&-1\\0&20&-12&-3\\0&13&-8&-2\end{bmatrix}\\
&\xrightarrow{\substack{R_3\to R_3-\frac{20}{7}R_2\\ R_4\to R_4-\frac{13}{7}R_2}}
A_2=\begin{bmatrix}1&-3&2&0\\0&7&-4&-1\\0&0&-\frac{4}{7}&-\frac{1}{7}\\0&0&-\frac{4}{7}&-\frac{1}{7}\end{bmatrix}\\
&\xrightarrow{\substack{R_4\to R_4-R_3\\ R_3\to -\frac{7}{4}R_3\\ R_2\to \frac{1}{7}R_2}}
A_3=\begin{bmatrix}1&-3&2&0\\0&1&-\frac{4}{7}&-\frac{1}{7}\\0&0&1&\frac{1}{4}\\0&0&0&0\end{bmatrix}\\
&\xrightarrow{\substack{R_2\to R_2+\frac{4}{7}R_3\\ R_1\to R_1-2R_3}}
A_4=\begin{bmatrix}1&-3&0&-\frac{1}{2}\\0&1&0&0\\0&0&1&\frac{1}{4}\\0&0&0&0\end{bmatrix}
\xrightarrow{R_1\to R_1+3R_2}
A_5=\begin{bmatrix}1&0&0&-\frac{1}{2}\\0&1&0&0\\0&0&1&\frac{1}{4}\\0&0&0&0\end{bmatrix}=\operatorname{RREF}(A).
\end{aligned}
\]

(b) We have $\lvert A\rvert=\lvert A_1\rvert=\lvert A_2\rvert=-4\lvert A_3\rvert$ and $\lvert A_3\rvert=\lvert A_4\rvert=\lvert A_5\rvert$. Moreover, $\lvert A_5\rvert$ is the product of the diagonal entries, so it is equal to $0$. Thus $\lvert A\rvert=0$.

Alternatively, we can say that $A$ is not invertible, because $A_5\neq I$, hence $\lvert A\rvert=0$.

### Question 3

Apply the column operation

\[
C_1\leftarrow C_1+C_2+\cdots+C_n
\]

to $A$, and denote the resulting matrix by $B$. By the column-operation property of determinants, we have

\[
\det(B)=\det(A).
\]

For the first column of $B$, its $i$-th entry is

\[
b_{i1}=a_{i1}+a_{i2}+\cdots+a_{in}.
\]

By assumption, $b_{i1}=0$ for all $i$, so the first column of $B$ is a zero column. Hence

\[
\det(B)=0.
\]

Since $\det(A)=\det(B)$, we conclude that $\det(A)=0$. $\square$

### Question 4

(a) The zero function $0(x)=0$ for any $x\in[0,2\pi]$. The zero function satisfies $0(0)+0(2\pi)=0$, so $\mathbf{0}\in W_1$. Let $f,g\in W_1$ and $c\in\mathbb{R}$. Then

\[
(f+g)(0)+(f+g)(2\pi)=\bigl(f(0)+f(2\pi)\bigr)+\bigl(g(0)+g(2\pi)\bigr)=0+0=0,
\]

and

\[
(cf)(0)+(cf)(2\pi)=c\bigl(f(0)+f(2\pi)\bigr)=0.
\]

So $W_1$ is closed under addition and scalar multiplication, and hence is a subspace of $V$.

The zero function has integral $0$, so $\mathbf{0}\in W_2$. Let $f,g\in W_2$ and $c\in\mathbb{R}$. By linearity of the integral,

\[
\int_0^{2\pi}(f+g)(x)\,dx=\int_0^{2\pi}f(x)\,dx+\int_0^{2\pi}g(x)\,dx=0,\qquad (1)
\]

\[
\int_0^{2\pi}(cf)(x)\,dx=c\int_0^{2\pi}f(x)\,dx=0.\qquad (2)
\]

So $W_2$ is closed under addition and scalar multiplication, and hence is a subspace of $V$.

(b) No.

Take $f(x)=\cos x$ and $g(x)=\cos x-1$. Then $\int_0^{2\pi}\cos x\,dx=0$, so $f\in W_2\subseteq W_1\cup W_2$; and $g(0)+g(2\pi)=0$, so $g\in W_1\subseteq W_1\cup W_2$. But for $h(x)=f(x)+g(x)=2\cos x-1$ we have $h(0)+h(2\pi)=2\neq 0$ and $\int_0^{2\pi}h(x)\,dx=-2\pi\neq 0$, so $h\notin W_1$ and $h\notin W_2$, thus $h\notin W_1\cup W_2$.

For $W_1\cup W_2$ the union is not closed under addition, and therefore is not a subspace.

### Question 5

By the properties of matrices operations, we have

\[
A+2I=(A+I)+I=B(I+A)\ \Rightarrow\ (I+A)(B-I)=I.
\]

By the definition of invertible matrix, we have

\[
(I+A)(B-I)=(B-I)(I+A)=I,
\]

which indicates that

\[
B+AB-I-A=B+BA-I-A.
\]

Thus, we prove that $AB=BA$.
