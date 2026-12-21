# Tutorial 2

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut2_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut2_Answers.pdf)

## Problems

### Question 1

If

\[
A=\begin{bmatrix} 1 & 1 & 2 \\ 1 & 1 & -1 \\ 2 & -1 & 1 \end{bmatrix},\qquad
B=\begin{bmatrix} 1 & 2 & 3 \\ -1 & -2 & 2 \\ 0 & 3 & -1 \end{bmatrix},
\]

$\mathbf{x}$ is a vector and

\[
\mathbf{x}=\begin{bmatrix} 3 \\ 4 \\ 5 \end{bmatrix}.
\]

Calculate $3AB-2A^{\mathsf{T}}$, $(AB)^{\mathsf{T}}$, and $A\mathbf{x}$.

### Question 2

If

\[
A=\begin{bmatrix} 2 & 1 \\ 6 & 3 \\ -2 & 4 \end{bmatrix}
\quad\text{and}\quad
B=\begin{bmatrix} 2 & 4 \\ 1 & 6 \end{bmatrix},
\]

verify that

(a) $3(AB)=(3A)B=A(3B)$.

(b) $(AB)^{\mathsf{T}}=B^{\mathsf{T}}A^{\mathsf{T}}$.

### Question 3

Let matrices

\[
A=\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix},
\]

and let $P$ satisfy $PP^{\mathsf{T}}=I$, where $I$ is the identity matrix.

(a) Find $A^{3}$.

(b) Prove that $(P^{\mathsf{T}}AP)^{2024}=P^{\mathsf{T}}P$.

### Question 4

Let matrix $A\in\mathbb{R}^{m\times n}$, and $A^{\mathsf{T}}A=O$, where $O$ is a zero matrix, then show that $A=O$.

### Question 5

Let $A$ and $B$ be $n\times n$ square matrices and $AB=BA=I$, where $I$ is a $n\times n$ identity matrix. If linear system $A\mathbf{x}=\mathbf{b}$ is consistent, prove that there exists a column vector $\mathbf{c}$ that makes linear system $B\mathbf{x}=\mathbf{c}$ consistent.

## Solutions

### Question 1

\[
AB=\begin{bmatrix} 0 & 6 & 3 \\ 0 & -3 & 6 \\ 3 & 9 & 3 \end{bmatrix},\qquad
A^{\mathsf{T}}=\begin{bmatrix} 1 & 1 & 2 \\ 1 & 1 & -1 \\ 2 & -1 & 1 \end{bmatrix},\qquad
(AB)^{\mathsf{T}}=\begin{bmatrix} 0 & 0 & 3 \\ 6 & -3 & 9 \\ 3 & 6 & 3 \end{bmatrix}.
\]

\[
\begin{aligned}
3AB-2A^{\mathsf{T}}
&=3\begin{bmatrix} 0 & 6 & 3 \\ 0 & -3 & 6 \\ 3 & 9 & 3 \end{bmatrix}
-2\begin{bmatrix} 1 & 1 & 2 \\ 1 & 1 & -1 \\ 2 & -1 & 1 \end{bmatrix}\\
&=\begin{bmatrix} 0 & 18 & 9 \\ 0 & -9 & 18 \\ 9 & 27 & 9 \end{bmatrix}
-\begin{bmatrix} 2 & 2 & 4 \\ 2 & 2 & -2 \\ 4 & -2 & 2 \end{bmatrix}\\
&=\begin{bmatrix} -2 & 16 & 5 \\ -2 & -11 & 20 \\ 5 & 29 & 7 \end{bmatrix}.
\end{aligned}
\]

\[
A\mathbf{x}=3\begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}
+4\begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix}
+5\begin{bmatrix} 2 \\ -1 \\ 1 \end{bmatrix}
=\begin{bmatrix} 17 \\ 2 \\ 7 \end{bmatrix}.
\]

### Question 2

(a)

\[
3(AB)=3\begin{bmatrix} 5 & 14 \\ 15 & 42 \\ 0 & 16 \end{bmatrix}
=\begin{bmatrix} 15 & 42 \\ 45 & 126 \\ 0 & 48 \end{bmatrix},
\]

\[
(3A)B=\begin{bmatrix} 6 & 3 \\ 18 & 9 \\ -6 & 12 \end{bmatrix}
\begin{bmatrix} 2 & 4 \\ 1 & 6 \end{bmatrix}
=\begin{bmatrix} 15 & 42 \\ 45 & 126 \\ 0 & 48 \end{bmatrix},
\]

\[
A(3B)=\begin{bmatrix} 2 & 1 \\ 6 & 3 \\ -2 & 4 \end{bmatrix}
\begin{bmatrix} 6 & 12 \\ 3 & 18 \end{bmatrix}
=\begin{bmatrix} 15 & 42 \\ 45 & 126 \\ 0 & 48 \end{bmatrix}.
\]

So $3(AB)=(3A)B=A(3B)$.

(b)

\[
(AB)^{\mathsf{T}}=\begin{bmatrix} 5 & 14 \\ 15 & 42 \\ 0 & 16 \end{bmatrix}^{\mathsf{T}}
=\begin{bmatrix} 5 & 15 & 0 \\ 14 & 42 & 16 \end{bmatrix},
\]

\[
B^{\mathsf{T}}A^{\mathsf{T}}=\begin{bmatrix} 2 & 1 \\ 4 & 6 \end{bmatrix}
\begin{bmatrix} 2 & 6 & -2 \\ 1 & 3 & 4 \end{bmatrix}
=\begin{bmatrix} 5 & 15 & 0 \\ 14 & 42 & 16 \end{bmatrix}.
\]

So $(AB)^{\mathsf{T}}=B^{\mathsf{T}}A^{\mathsf{T}}$.

### Question 3

(a)

\[
A^{2}=\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
=\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}=I,
\]

\[
A^{3}=IA=A=\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}.
\]

(b) Since $PP^{\mathsf{T}}=I$ and $A^{2}=I$, we have

\[
\begin{aligned}
(P^{\mathsf{T}}AP)^{2024}
&=(P^{\mathsf{T}}AP)(P^{\mathsf{T}}AP)\cdots(P^{\mathsf{T}}AP)\\
&=P^{\mathsf{T}}A(PP^{\mathsf{T}})A(PP^{\mathsf{T}})\cdots AP\\
&=P^{\mathsf{T}}A^{2024}P\\
&=P^{\mathsf{T}}I^{1012}P\\
&=P^{\mathsf{T}}P.
\end{aligned}
\]

### Question 4

**Proof.** Let the columns of $A$ be $\mathbf{a}_1,\mathbf{a}_2,\dots,\mathbf{a}_n\in\mathbb{R}^{m}$, and we know $A^{\mathsf{T}}A\in\mathbb{R}^{n\times n}$. For the $(i,j)$-th entry $s_{i,j}$ of matrix $A^{\mathsf{T}}A$, we have $s_{i,j}=\mathbf{a}_i^{\mathsf{T}}\mathbf{a}_j$. In particular, for the diagonal entries ($i=j$), we have $s_{i,i}=\mathbf{a}_i^{\mathsf{T}}\mathbf{a}_i$. Notice that $\mathbf{a}_i^{\mathsf{T}}\mathbf{a}_i$ is a sum of squares of the components of $\mathbf{a}_i$, so $\mathbf{a}_i^{\mathsf{T}}\mathbf{a}_i\ge 0$. Since $A^{\mathsf{T}}A=O$, all diagonal entries are zero. Thus, for each $i$ we have $s_{i,i}=\mathbf{a}_i^{\mathsf{T}}\mathbf{a}_i=0$, so $\mathbf{a}_i$ is the zero vector. Therefore, every column of $A$ is the zero vector, so $A$ is the zero matrix. Hence, $A=O$.

### Question 5

**Proof.** We are given that $A\mathbf{x}=\mathbf{b}$ is consistent, which means that there exists a column vector $\xi$ that satisfies the equation $A\xi=\mathbf{b}$. Left multiply the equation by matrix $B$, we have $BA\xi=B\mathbf{b}$, where $BA=I$. Thus, we have $B\mathbf{b}=\xi$. Let $\mathbf{c}=\xi$, that makes linear system $B\mathbf{x}=\mathbf{c}$ consistent since $\mathbf{b}$ is one of the solution(s).
