# Tutorial 3

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut3_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut3_Answers.pdf)

## Problems

### Question 1

Let

\[
A=\left[\begin{array}{cc|cc} 0 & 1 & 1 & 0 \\ 1 & 0 & 2 & 1 \\ \hline 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 1 \end{array}\right]=\begin{bmatrix} A_{11} & A_{12} \\ O & A_{22} \end{bmatrix},
\]

(a) Using block multiplication, compute $A^{2}$.

(b) Find $A^{-1}$ in block form, and then write it out explicitly.

### Question 2

For each of the following pairs of matrices, find an elementary matrix $E$ such that $EA=B$.

(a) $A=\begin{bmatrix} 4 & 1 \\ 3 & 2 \end{bmatrix}$, $B=\begin{bmatrix} 12 & 3 \\ 3 & 2 \end{bmatrix}$

(b) $A=\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{bmatrix}$, $B=\begin{bmatrix} 1 & 2 & 3 \\ 7 & 8 & 9 \\ 4 & 5 & 6 \end{bmatrix}$

(c) $A=\begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \\ 2 & 1 & 0 \end{bmatrix}$, $B=\begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \\ 4 & 1 & 4 \end{bmatrix}$

For each elementary matrix $E$ obtained above, write down $E^{-1}$ and state which type it belongs to.

### Question 3

Let

\[
P=\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}.
\]

Compute $P^{2}$, $P^{3}$ and $P^{-1}$, and express $P$ as a product of row-exchange elementary matrices $E_{R_iR_j}$.

### Question 4

Let

\[
A=\begin{bmatrix} 1 & 2 & 4 \\ 3 & 8 & 14 \\ 2 & 6 & 13 \end{bmatrix}.
\]

(a) Find the $LU$ decomposition $A=LU$, where $L$ is unit lower triangular and $U$ is upper triangular.

(b) Use the decomposition to solve $A\mathbf{x}=\mathbf{b}$ with

\[
\mathbf{b}=\begin{bmatrix} 7 \\ 23 \\ 22 \end{bmatrix},
\]

by solving $L\mathbf{y}=\mathbf{b}$ (forward substitution) and then $U\mathbf{x}=\mathbf{y}$ (backward substitution).

### Question 5

Let

\[
A=LU,
\]

where $L$ is an $n\times n$ unit lower triangular matrix and $U$ is an $n\times n$ upper triangular matrix whose diagonal entries are all nonzero. Prove that $A$ is nonsingular, and conclude that $A\mathbf{x}=\mathbf{b}$ has a unique solution for every $\mathbf{b}\in\mathbb{R}^{n}$.

## Solutions

### Question 1

(a) $A_{21}=O$, and

\[
A_{11}=\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix},\qquad A_{12}=\begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix},\qquad A_{22}=\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}.
\]

Hence

\[
A^{2}=\begin{bmatrix} A_{11}^{2} & A_{11}A_{12}+A_{12}A_{22} \\ O & A_{22}^{2} \end{bmatrix},
\]

where

\[
A_{11}^{2}=I_{2},\qquad A_{22}^{2}=\begin{bmatrix} 1 & 6 \\ 0 & 1 \end{bmatrix},\qquad A_{11}A_{12}+A_{12}A_{22}=\begin{bmatrix} 3 & 4 \\ 3 & 7 \end{bmatrix},
\]

so

\[
A^{2}=\left[\begin{array}{cc|cc} 1 & 0 & 3 & 4 \\ 0 & 1 & 3 & 7 \\ \hline 0 & 0 & 1 & 6 \\ 0 & 0 & 0 & 1 \end{array}\right].
\]

(b) Let

\[
A^{-1}=\begin{bmatrix} X_{11} & X_{12} \\ X_{21} & X_{22} \end{bmatrix}.
\]

From $AA^{-1}=I_{4}$,

\[
\begin{bmatrix} A_{11}X_{11}+A_{12}X_{21} & A_{11}X_{12}+A_{12}X_{22} \\ A_{22}X_{21} & A_{22}X_{22} \end{bmatrix}=\begin{bmatrix} I_{2} & O \\ O & I_{2} \end{bmatrix}.
\]

The $(2,1)$-block gives $A_{22}X_{21}=O$; since $A_{22}$ is nonsingular,

\[
X_{21}=A_{22}^{-1}O=O
\]

(so $A^{-1}$ is block upper triangular necessarily, not by assumption). Hence $X_{11}=A_{11}^{-1}$, $X_{22}=A_{22}^{-1}$, and

\[
A_{11}X_{12}+A_{12}X_{22}=O\implies X_{12}=-A_{11}^{-1}A_{12}A_{22}^{-1}.
\]

Now

\[
X_{11}=A_{11}^{-1}=A_{11}=\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix},\qquad X_{22}=A_{22}^{-1}=\begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix},
\]

\[
X_{12}=-A_{11}A_{12}A_{22}^{-1}=-\begin{bmatrix} 2 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & -3 \\ 0 & 1 \end{bmatrix}=-\begin{bmatrix} 2 & -5 \\ 1 & -3 \end{bmatrix}=\begin{bmatrix} -2 & 5 \\ -1 & 3 \end{bmatrix}.
\]

Therefore

\[
A^{-1}=\left[\begin{array}{cc|cc} 0 & 1 & -2 & 5 \\ 1 & 0 & -1 & 3 \\ \hline 0 & 0 & 1 & -3 \\ 0 & 0 & 0 & 1 \end{array}\right],
\]

and

\[
AA^{-1}=\begin{bmatrix} I_{2} & O \\ O & I_{2} \end{bmatrix}=I_{4}.
\]

### Question 2

(a) $R_{1}\to 3R_{1}$ (type II):

\[
E=\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix},\qquad E^{-1}=\begin{bmatrix} \frac{1}{3} & 0 \\ 0 & 1 \end{bmatrix}.
\]

(b) $R_{2}\leftrightarrow R_{3}$ (type I):

\[
E=\begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix},\qquad E^{-1}=E.
\]

(c) $R_{3}\to 2R_{1}+R_{3}$ (type III):

\[
E=\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 0 & 1 \end{bmatrix},\qquad E^{-1}=\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -2 & 0 & 1 \end{bmatrix}.
\]

### Question 3

\[
P^{2}=\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}^{2}=\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix},\qquad P^{3}=P^{2}P=I_{3}.
\]

Since $P^{3}=I_{3}$,

\[
P^{-1}=P^{2}=P^{\mathsf{T}}\qquad(\text{also Property 6.10}).
\]

Finally,

\[
P=E_{R_1R_2}E_{R_2R_3}=\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}=\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}.
\]

### Question 4

(a) Gaussian elimination without row exchange:

\[
\left[\begin{array}{ccc} 1 & 2 & 4 \\ 3 & 8 & 14 \\ 2 & 6 & 13 \end{array}\right]\xrightarrow[R_{3}\to -2R_{1}+R_{3}]{R_{2}\to -3R_{1}+R_{2}}\left[\begin{array}{ccc} 1 & 2 & 4 \\ 0 & 2 & 2 \\ 0 & 2 & 5 \end{array}\right]\xrightarrow{R_{3}\to -R_{2}+R_{3}}\left[\begin{array}{ccc} 1 & 2 & 4 \\ 0 & 2 & 2 \\ 0 & 0 & 3 \end{array}\right].
\]

The multipliers are

\[
l_{21}=3,\qquad l_{31}=2,\qquad l_{32}=\frac{2}{2}=1,
\]

so

\[
L=\begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 2 & 1 & 1 \end{bmatrix},\qquad U=\begin{bmatrix} 1 & 2 & 4 \\ 0 & 2 & 2 \\ 0 & 0 & 3 \end{bmatrix}.
\]

As a check,

\[
LU=\begin{bmatrix} 1 & 2 & 4 \\ 3 & 8 & 14 \\ 2 & 6 & 13 \end{bmatrix}=A.
\]

(b) **Step 1:** solve $L\mathbf{y}=\mathbf{b}$ by forward substitution:

\[
\begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 2 & 1 & 1 \end{bmatrix}\begin{bmatrix} y_{1} \\ y_{2} \\ y_{3} \end{bmatrix}=\begin{bmatrix} 7 \\ 23 \\ 22 \end{bmatrix}\implies\begin{bmatrix} y_{1} \\ y_{2} \\ y_{3} \end{bmatrix}=\begin{bmatrix} 7 \\ 2 \\ 6 \end{bmatrix}.
\]

**Step 2:** solve $U\mathbf{x}=\mathbf{y}$ by backward substitution:

\[
\begin{bmatrix} 1 & 2 & 4 \\ 0 & 2 & 2 \\ 0 & 0 & 3 \end{bmatrix}\begin{bmatrix} x_{1} \\ x_{2} \\ x_{3} \end{bmatrix}=\begin{bmatrix} 7 \\ 2 \\ 6 \end{bmatrix}\implies\begin{bmatrix} x_{1} \\ x_{2} \\ x_{3} \end{bmatrix}=\begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}.
\]

Indeed $A\mathbf{x}=(7,23,22)^{\mathsf{T}}=\mathbf{b}$.

### Question 5

**Proof.**

**(1) $L$ nonsingular.** Let $L\mathbf{y}=\mathbf{0}$. Since $l_{ii}=1$, the $i$-th equation reads $y_{i}+\sum_{j<i}l_{ij}y_{j}=0$. Induction on $i$ gives $\mathbf{y}=\mathbf{0}$; hence $L\mathbf{y}=\mathbf{0}$ has only the trivial solution, so $L$ is nonsingular.

**(2) $U$ nonsingular.** Let $U\mathbf{x}=\mathbf{0}$. Since $u_{ii}\neq 0$, the $i$-th equation gives $u_{ii}x_{i}=-\sum_{j>i}u_{ij}x_{j}$. Backward induction on $i$ gives $\mathbf{x}=\mathbf{0}$, so $U$ is nonsingular.

**(3) $A$ nonsingular.** By (1), (2) and $(LU)^{-1}=U^{-1}L^{-1}$: $A\mathbf{x}=\mathbf{b}\iff\mathbf{x}=U^{-1}L^{-1}\mathbf{b}$, the unique solution, for every $\mathbf{b}\in\mathbb{R}^{n}$.
