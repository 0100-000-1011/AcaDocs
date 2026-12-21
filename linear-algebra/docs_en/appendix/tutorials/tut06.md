# Tutorial 6

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial6_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial6_Solutions.pdf)

## Problems

### Question 1

Let

\[
A=\begin{bmatrix}
1 & 2 & 3 & 4 & 5\\
2 & 4 & 6 & 9 & 10\\
3 & 6 & 9 & 12 & 15\\
4 & 8 & 12 & 16 & 20
\end{bmatrix}.
\]

Determine

(a) a basis for the column space of $A$;

(b) a basis for the null space of $A$;

(c) a basis for the row space of $A$.

### Question 2

Let $A$ be an $m\times n$ matrix with $m>n$. Let $\mathbf{b}\in\mathbb{R}^m$, and suppose that $\operatorname{Null}(A)=\{\mathbf{0}\}$.

(a) What can you conclude about the column vectors of $A$? Are they linearly independent? Do they span $\mathbb{R}^m$? Explain.

(b) How many solutions does $A\mathbf{x}=\mathbf{b}$ have if $\mathbf{b}$ is not in the column space of $A$? How many solutions are there if $\mathbf{b}$ is in the column space of $A$? Explain.

### Question 3

Consider a $4\times 5$ matrix $A=[\mathbf{a}_1\ \mathbf{a}_2\ \mathbf{a}_3\ \mathbf{a}_4\ \mathbf{a}_5]$. Its reduced row-echelon form is

\[
U=\begin{bmatrix}
1 & 0 & 2 & 0 & -1\\
0 & 1 & 3 & 0 & -2\\
0 & 0 & 0 & 1 & 5\\
0 & 0 & 0 & 0 & 0
\end{bmatrix}.
\]

Moreover, $\mathbf{x}_0=(3,2,0,2,0)^{\mathsf{T}}$ is a solution to $A\mathbf{x}=\mathbf{b}$, where $\mathbf{b}=(0,5,3,4)^{\mathsf{T}}$.

(a) Find a basis of $\operatorname{Null}(A)$.

(b) Find the solution set of $A\mathbf{x}=\mathbf{b}$.

(c) Recover $A$, given that $\mathbf{a}_1=(2,1,-3,-2)^{\mathsf{T}}$ and $\mathbf{a}_2=(-1,2,3,1)^{\mathsf{T}}$.

### Question 4

For different values of $\lambda$, what is the rank of

\[
A=\begin{bmatrix}
1 & \lambda & -1 & 2\\
2 & -1 & \lambda & 5\\
1 & 10 & -6 & 1
\end{bmatrix}?
\]

### Question 5

Let $A$ be a real matrix. Prove that

\[
\operatorname{rank}(A^{\mathsf{T}}A)=\operatorname{rank}(A).
\]

## Solutions

### Question 1

Row reducing $A$,

\[
A\sim B=\begin{bmatrix}
1 & 2 & 3 & 0 & 5\\
0 & 0 & 0 & 1 & 0\\
0 & 0 & 0 & 0 & 0\\
0 & 0 & 0 & 0 & 0
\end{bmatrix}.
\]

The pivot columns are $1$ and $4$, so

\[
\dim\operatorname{Col}(A)=2,\qquad \dim\operatorname{Null}(A)=5-2=3.
\]

Hence

\[
\operatorname{Col}(A)=\operatorname{Span}\left\{
\begin{bmatrix} 1\\ 2\\ 3\\ 4 \end{bmatrix},
\begin{bmatrix} 4\\ 9\\ 12\\ 16 \end{bmatrix}
\right\},
\]

and

\[
\operatorname{Row}(A)=\operatorname{Span}\left\{
\begin{bmatrix} 1 & 2 & 3 & 0 & 5 \end{bmatrix}^{\mathsf{T}},
\begin{bmatrix} 0 & 0 & 0 & 1 & 0 \end{bmatrix}^{\mathsf{T}}
\right\}.
\]

From $B\mathbf{x}=\mathbf{0}$,

\[
x_1=-2x_2-3x_3-5x_5,\qquad x_4=0,
\]

where $x_2,x_3,x_5$ are free. Therefore

\[
\mathbf{x}=x_2\begin{bmatrix} -2\\ 1\\ 0\\ 0\\ 0 \end{bmatrix}
+x_3\begin{bmatrix} -3\\ 0\\ 1\\ 0\\ 0 \end{bmatrix}
+x_5\begin{bmatrix} -5\\ 0\\ 0\\ 0\\ 1 \end{bmatrix}.
\]

Hence a basis for $\operatorname{Null}(A)$ is

\[
\left\{
\begin{bmatrix} -2\\ 1\\ 0\\ 0\\ 0 \end{bmatrix},
\begin{bmatrix} -3\\ 0\\ 1\\ 0\\ 0 \end{bmatrix},
\begin{bmatrix} -5\\ 0\\ 0\\ 0\\ 1 \end{bmatrix}
\right\}.
\]

### Question 2

**(a)** Since $\operatorname{Null}(A)=\{\mathbf{0}\}$, the equation

\[
A\mathbf{x}=x_1\mathbf{a}_1+\cdots+x_n\mathbf{a}_n=\mathbf{0}
\]

has only the trivial solution. Hence the columns $\mathbf{a}_1,\dots,\mathbf{a}_n$ are linearly independent.

They cannot span $\mathbb{R}^m$: there are only $n$ column vectors, and $n<m=\dim\mathbb{R}^m$.

**(b)** If $\mathbf{b}\notin\operatorname{Col}(A)$, then $A\mathbf{x}=\mathbf{b}$ is inconsistent, so there are no solutions.

If $\mathbf{b}\in\operatorname{Col}(A)$, then the system is consistent, so at least one solution exists.

For uniqueness, suppose $A\mathbf{x}_1=A\mathbf{x}_2=\mathbf{b}$. Then

\[
A(\mathbf{x}_1-\mathbf{x}_2)=\mathbf{0}.
\]

Since $\operatorname{Null}(A)=\{\mathbf{0}\}$, we get $\mathbf{x}_1-\mathbf{x}_2=\mathbf{0}$. Thus the solution is unique.

### Question 3

**(a)** From $U\mathbf{x}=\mathbf{0}$,

\[
\mathbf{x}=x_3\begin{bmatrix} -2\\ -3\\ 1\\ 0\\ 0 \end{bmatrix}
+x_5\begin{bmatrix} 1\\ 2\\ 0\\ -5\\ 1 \end{bmatrix}.
\]

Thus

\[
\left\{
\mathbf{c}_1=\begin{bmatrix} -2\\ -3\\ 1\\ 0\\ 0 \end{bmatrix},\quad
\mathbf{c}_2=\begin{bmatrix} 1\\ 2\\ 0\\ -5\\ 1 \end{bmatrix}
\right\}
\]

is a basis of $\operatorname{Null}(A)$.

**(b)** The solution set is

\[
\mathbf{x}_0+\operatorname{Span}\{\mathbf{c}_1,\mathbf{c}_2\}.
\]

**(c)** Since row operations preserve linear relations among columns,

\[
\mathbf{u}_3=2\mathbf{u}_1+3\mathbf{u}_2,\qquad
\mathbf{u}_5=-\mathbf{u}_1-2\mathbf{u}_2+5\mathbf{u}_4.
\]

Hence

\[
\mathbf{a}_3=2\mathbf{a}_1+3\mathbf{a}_2=\begin{bmatrix} 1\\ 8\\ 3\\ -1 \end{bmatrix},
\]

and

\[
\mathbf{a}_5=-\mathbf{a}_1-2\mathbf{a}_2+5\mathbf{a}_4=\begin{bmatrix} 0\\ -5\\ -3\\ 0 \end{bmatrix}+5\mathbf{a}_4.
\]

Using $A\mathbf{x}_0=\mathbf{b}$,

\[
3\mathbf{a}_1+2\mathbf{a}_2+2\mathbf{a}_4=\mathbf{b},
\]

so

\[
\mathbf{a}_4=\begin{bmatrix} -2\\ -1\\ 3\\ 4 \end{bmatrix},\qquad
\mathbf{a}_5=\begin{bmatrix} -10\\ -10\\ 12\\ 20 \end{bmatrix}.
\]

Therefore

\[
A=\begin{bmatrix}
2 & -1 & 1 & -2 & -10\\
1 & 2 & 8 & -1 & -10\\
-3 & 3 & 3 & 3 & 12\\
-2 & 1 & -1 & 4 & 20
\end{bmatrix}.
\]

### Question 4

\[
A=\begin{bmatrix}
1 & \lambda & -1 & 2\\
2 & -1 & \lambda & 5\\
1 & 10 & -6 & 1
\end{bmatrix}
\to
\begin{bmatrix}
1 & \lambda & -1 & 2\\
0 & -1-2\lambda & \lambda+2 & 1\\
0 & 10-\lambda & -5 & -1
\end{bmatrix}.
\]

If $-1-2\lambda\neq 0$, i.e. $\lambda\neq -1/2$, then

\[
\begin{bmatrix}
1 & \lambda & -1 & 2\\
0 & -1-2\lambda & \lambda+2 & 1\\
0 & 10-\lambda & -5 & -1
\end{bmatrix}
\to
\begin{bmatrix}
1 & \lambda & -1 & 2\\
0 & 1 & -\dfrac{\lambda+2}{1+2\lambda} & -\dfrac{1}{1+2\lambda}\\
0 & 0 & -\dfrac{(\lambda-3)(\lambda+5)}{1+2\lambda} & -\dfrac{3\lambda-9}{1+2\lambda}
\end{bmatrix}.
\]

- If $\lambda\neq 3$ and $\lambda\neq -5$, then $\operatorname{rank}(A)=3$.
- If $\lambda=3$, then $\operatorname{rank}(A)=2$.
- If $\lambda=-5$, then $\operatorname{rank}(A)=3$.

If $\lambda=-1/2$, then

\[
A\to
\begin{bmatrix}
1 & -\frac{1}{2} & -1 & 2\\
0 & 0 & \frac{3}{2} & 1\\
0 & \frac{21}{2} & -5 & -1
\end{bmatrix}
\to
\begin{bmatrix}
1 & -\frac{1}{2} & -1 & 2\\
0 & \frac{21}{2} & -5 & -1\\
0 & 0 & \frac{3}{2} & 1
\end{bmatrix}.
\]

Thus, $\operatorname{rank}(A)=3$.

Conclusion: If $\lambda=3$, $\operatorname{rank}(A)=2$; if $\lambda\neq 3$, $\operatorname{rank}(A)=3$.

### Question 5

Let $A\in\mathbb{R}^{m\times n}$. We first show that

\[
\operatorname{Null}(A^{\mathsf{T}}A)=\operatorname{Null}(A).
\]

If $A\mathbf{x}=\mathbf{0}$, then

\[
A^{\mathsf{T}}A\mathbf{x}=A^{\mathsf{T}}(A\mathbf{x})=\mathbf{0}.
\]

Therefore,

\[
\operatorname{Null}(A)\subseteq\operatorname{Null}(A^{\mathsf{T}}A).
\]

Conversely, suppose $A^{\mathsf{T}}A\mathbf{x}=\mathbf{0}$. Write

\[
A\mathbf{x}=\begin{bmatrix} y_1\\ y_2\\ \vdots\\ y_m \end{bmatrix}.
\]

Multiplying on the left by $\mathbf{x}^{\mathsf{T}}$, we obtain

\[
0=\mathbf{x}^{\mathsf{T}}A^{\mathsf{T}}A\mathbf{x}=(A\mathbf{x})^{\mathsf{T}}(A\mathbf{x})=y_1^2+y_2^2+\cdots+y_m^2.
\]

Since the $y_i$ are real, each term is nonnegative. Thus every $y_i=0$, so $A\mathbf{x}=\mathbf{0}$. Hence,

\[
\operatorname{Null}(A^{\mathsf{T}}A)\subseteq\operatorname{Null}(A).
\]

The null spaces are therefore equal. Since both $A$ and $A^{\mathsf{T}}A$ have $n$ columns, the rank-nullity theorem gives

\[
\begin{aligned}
\operatorname{rank}(A^{\mathsf{T}}A) &= n-\dim\operatorname{Null}(A^{\mathsf{T}}A)\\
&= n-\dim\operatorname{Null}(A)\\
&= \operatorname{rank}(A).
\end{aligned}
\]

Therefore,

\[
\operatorname{rank}(A^{\mathsf{T}}A)=\operatorname{rank}(A).
\]
