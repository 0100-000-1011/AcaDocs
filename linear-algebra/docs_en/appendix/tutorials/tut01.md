# Tutorial 1

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut1_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_2610_tut1_Answers.pdf)

## Problems

### Question 1

Given a system of the form

\[
\begin{aligned}
-m_1x_1+x_2&=b_1\\
-m_2x_1+x_2&=b_2
\end{aligned}
\]

where $m_1$, $m_2$, $b_1$, and $b_2$ are constants:

(a) Using the equation operation, show that the system will have a unique solution if $m_1\ne m_2$.

(b) Show that if $m_1=m_2$, then the system will be consistent only if $b_1=b_2$.

(c) Give a geometric interpretation of parts (a) and (b) by middle school mathematics knowledge.

### Question 2

Given the following two linear systems,

\[
\begin{cases}
x_1+x_2+x_3=4\\
2x_1+3x_2-x_3=0\\
5x_1-3x_2+2x_3=3
\end{cases}
\qquad\text{and}\qquad
\begin{cases}
x_2-3x_3=-8\\
x_1+x_2-x_3=-2\\
x_3=3
\end{cases}
\]

(a) Write down the coefficient matrix and the augmented matrix for these linear systems.

(b) Are these two linear systems equivalent?

### Question 3

Let

\[
A=\left[\begin{array}{cccc|c}
1&1&2&4&0\\
2&3&3&-1&0\\
2&-1&7&2&0
\end{array}\right]
\]

be the augmented matrix for a linear system.

(a) Write the reduced row echelon form of this system.

(b) Find the solution and determine the number of dependent & independent (free) variables.

### Question 4

Given the following linear system,

\[
\begin{cases}
x+ky=1\\
kx+y=1
\end{cases}
\]

Determine the values of $k$ ($k\ne 0$) that will make the system have:

(a) No solution

(b) Unique solution

(c) Infinitely many solutions

### Question 5

Prove that a homogeneous linear system $A\mathbf{x}=\mathbf{0}$ either has only the trivial solution or has infinitely many solutions.

## Solutions

### Question 1

We are given the system

\[
\begin{aligned}
-m_1x_1+x_2&=b_1,\\
-m_2x_1+x_2&=b_2.
\end{aligned}
\]

Multiplying the first equation on both sides by $(-1)$ and adding the resulting equation into the second equation, one has

\[
(m_1-m_2)x_1=b_2-b_1.
\]

(a) If $m_1\ne m_2$, then one can solve directly for $x_1$:

\[
x_1=\frac{b_2-b_1}{m_1-m_2}.
\]

Substituting this into the first equation gives

\[
x_2=b_1+m_1x_1=b_1+m_1\frac{b_2-b_1}{m_1-m_2}.
\]

Hence, when $m_1\ne m_2$, the system has a **unique solution** $(x_1,x_2)$.

(b) If $m_1=m_2$, then the $x_1$ term cancels, leaving

\[
0=b_2-b_1.
\]

Thus the system is consistent only if $b_1=b_2$.

- If $b_1=b_2$, the two equations are identical, so there are infinitely many solutions.
- If $b_1\ne b_2$, the equations are inconsistent, so there is no solution.

(c) Geometric interpretation: Each equation can be written as

\[
x_2=m_ix_1+b_i.
\]

- If $m_1\ne m_2$, the two lines have different slopes and intersect at exactly one point $\Rightarrow$ unique solution.
- If $m_1=m_2$ and $b_1=b_2$, the lines coincide $\Rightarrow$ infinitely many solutions.
- If $m_1=m_2$ and $b_1\ne b_2$, the lines are parallel and distinct $\Rightarrow$ no solution.

### Question 2

(a) Coefficient matrix:

\[
\begin{bmatrix}
1&1&1\\
2&3&-1\\
5&-3&2
\end{bmatrix},
\qquad
\begin{bmatrix}
0&1&-3\\
1&1&-1\\
0&0&1
\end{bmatrix}.
\]

Augmented matrix:

\[
\left[\begin{array}{ccc|c}
1&1&1&4\\
2&3&-1&0\\
5&-3&2&3
\end{array}\right],
\qquad
\left[\begin{array}{ccc|c}
0&1&-3&-8\\
1&1&-1&-2\\
0&0&1&3
\end{array}\right].
\]

(b) From equation system's view, the solution set of the first and second system, respectively, are

\[
\begin{cases}
x_1=0\\
x_2=1\\
x_3=3
\end{cases}
\qquad\text{and}\qquad
\begin{cases}
x_1=0\\
x_2=1\\
x_3=3
\end{cases}
\]

Since the two linear systems have the same solution set, they are equivalent.

From the row operation's view,

\[
\left[\begin{array}{ccc|c}
1&1&1&4\\
2&3&-1&0\\
5&-3&2&3
\end{array}\right]
\xrightarrow[R_3\to R_3-5R_1]{R_2\to R_2-2R_1}
\left[\begin{array}{ccc|c}
1&1&1&4\\
0&1&-3&-8\\
0&-8&-3&-17
\end{array}\right]
\xrightarrow{R_3\to R_3+8R_2}
\left[\begin{array}{ccc|c}
1&1&1&4\\
0&1&-3&-8\\
0&0&-27&-81
\end{array}\right]
\]

\[
\xrightarrow{R_3\to-\frac{1}{27}R_3}
\left[\begin{array}{ccc|c}
1&1&1&4\\
0&1&-3&-8\\
0&0&1&3
\end{array}\right]
\xrightarrow{R_1\to R_1-2R_3}
\left[\begin{array}{ccc|c}
1&1&-1&-2\\
0&1&-3&-8\\
0&0&1&3
\end{array}\right]
\xrightarrow{R_1\leftrightarrow R_2}
\left[\begin{array}{ccc|c}
0&1&-3&-8\\
1&1&-1&-2\\
0&0&1&3
\end{array}\right]
\]

which implies that the two systems are equivalent.

### Question 3

(a) Performing row operations on the augmented matrix yields,

\[
\left[\begin{array}{cccc|c}
1&1&2&4&0\\
2&3&3&-1&0\\
2&-1&7&2&0
\end{array}\right]
\xrightarrow[R_3\to R_3-2R_1]{R_2\to R_2-2R_1}
\left[\begin{array}{cccc|c}
1&1&2&4&0\\
0&1&-1&-9&0\\
0&-3&3&-6&0
\end{array}\right]
\xrightarrow{R_3\to R_3+3R_2}
\left[\begin{array}{cccc|c}
1&1&2&4&0\\
0&1&-1&-9&0\\
0&0&0&-33&0
\end{array}\right]
\]

\[
\xrightarrow{R_3\to-\frac{1}{33}R_3}
\left[\begin{array}{cccc|c}
1&1&2&4&0\\
0&1&-1&-9&0\\
0&0&0&1&0
\end{array}\right]
\xrightarrow[R_2\to R_2+9R_3]{R_1\to R_1-4R_3}
\left[\begin{array}{cccc|c}
1&1&2&0&0\\
0&1&-1&0&0\\
0&0&0&1&0
\end{array}\right]
\]

\[
\xrightarrow{R_1\to R_1-R_2}
\left[\begin{array}{cccc|c}
1&0&3&0&0\\
0&1&-1&0&0\\
0&0&0&1&0
\end{array}\right]
\]

(b) The solution is given by,

\[
\begin{cases}
x_1=-3x_3\\
x_2=x_3\\
x_3=x_3\\
x_4=0
\end{cases}
\]

where $x_1$, $x_2$, $x_4$ are the dependent variables and $x_3$ is the free variable. Hence, there are $3$ dependent variables and $1$ free variable.

### Question 4

We first write its augmented matrix form,

\[
\left[\begin{array}{cc|c}
1&k&1\\
k&1&1
\end{array}\right]
\xrightarrow{R_2\to R_2-kR_1}
\left[\begin{array}{cc|c}
1&k&1\\
0&1-k^2&1-k
\end{array}\right]
\]

(a) The system has no solution when $1-k^2=0$ and $1\ne k\Rightarrow k=-1$.

(b) The system has a unique solution when $1-k^2\ne 0\Rightarrow k\ne\pm 1$.

(c) The system has infinitely many solutions when $1-k^2=0$ and $1=k\Rightarrow k=1$.

### Question 5

Clearly, $\mathbf{x}=\mathbf{0}$ is always a solution (called the trivial solution). Suppose there is a nonzero solution $\mathbf{x}_0\ne\mathbf{0}$. Then for any real number $t$, consider $t\mathbf{x}_0$. Since the system is homogeneous, substituting $t\mathbf{x}_0$ gives

\[
A(t\mathbf{x}_0)=tA\mathbf{x}_0=t\cdot\mathbf{0}=\mathbf{0}.
\]

Hence $t\mathbf{x}_0$ is also a solution for every real number $t$. Because $\mathbf{x}_0\ne\mathbf{0}$, different values of $t$ produce distinct vectors. Thus we obtain infinitely many solutions.
