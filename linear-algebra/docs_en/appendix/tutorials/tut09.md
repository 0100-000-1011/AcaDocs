# Tutorial 9

> Original files：[Questions](../../assets/files/Tutorial%20Slides/Tutorial9_Question.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/Tutorial9_Answer.pdf)

## Problems

### Question 1

Consider the linear transformation $L:\mathbb{R}^3\to\mathbb{R}^3$ defined as

\[
L\left(\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\right)=\begin{bmatrix}x_1+x_2\\x_2+x_3\\x_3+x_1\end{bmatrix}.
\]

**(a)** Write the matrix representation of $L$ with respect to the standard basis $B$ of $\mathbb{R}^3$.

**(b)** Write the matrix representation of $L$ with respect to the basis

\[
B'=\left\{u_1=\begin{bmatrix}1\\1\\0\end{bmatrix},\ u_2=\begin{bmatrix}0\\1\\1\end{bmatrix},\ u_3=\begin{bmatrix}0\\0\\-1\end{bmatrix}\right\}.
\]

**(c)** Let $S$ be the transition matrix from $B'$ to $B$. Calculate $S$, and calculate

\[
S^{-1}\begin{bmatrix}1 & 1 & 0\\0 & 1 & 1\\1 & 0 & 1\end{bmatrix}S.
\]

### Question 2

**(1)** Consider the mapping $L:P_2\to P_3$ defined as

\[
L(a_0+a_1x+a_2x^2)=1+a_0x+a_1x^2+a_2x^3.
\]

Is $L$ a linear transformation?

**(2)** Consider the linear transformation $L:P_2\to P_3$ defined as

\[
L(a_0+a_1x+a_2x^2)=a_0x+a_1x^2+a_2x^3,
\]

find the representative matrix of $L$ with respect to the ordered bases $B=\{p_1=1+x,\ p_2=1-x,\ p_3=x+x^2\}$ and $B'=\{q_1=x,\ q_2=1,\ q_3=x^2,\ q_4=x^3\}$.

### Question 3

Let $L_1:U\to V$ and $L_2:V\to W$ be linear transformations, and let $L=L_2\circ L_1$ be the mapping defined by $L(u)=L_2(L_1(u))$ for each $u\in U$. Show that $L$ is a linear transformation mapping $U$ into $W$.

### Question 4

Let $V=\{a+bx+cy+dx^2+exy+fy^2: a,b,c,d,e,f\in\mathbb{R}\}$. Let $T$ be the linear operator on $V$ defined by

\[
T(v)=\frac{\partial v}{\partial x}-\frac{\partial v}{\partial y}
\]

for all $v\in V$. Prove that $T$ is a linear transformation.

## Solutions

### Question 1

**(a)**

\[
L(e_1)=\begin{bmatrix}1\\0\\1\end{bmatrix},\qquad
L(e_2)=\begin{bmatrix}1\\1\\0\end{bmatrix},\qquad
L(e_3)=\begin{bmatrix}0\\1\\1\end{bmatrix}.
\]

Then the matrix representation of $L$ in the standard basis $B$ of $\mathbb{R}^3$ is

\[
A=[L]_B=\begin{bmatrix}
1 & 1 & 0\\
0 & 1 & 1\\
1 & 0 & 1
\end{bmatrix}.
\]

**(b)** We express $L(u_1)$, $L(u_2)$, and $L(u_3)$ as linear combinations of $u_1$, $u_2$, and $u_3$ respectively:

\[
L(u_1)=\begin{bmatrix}2\\1\\1\end{bmatrix}=c_1u_1+c_2u_2+c_3u_3,\quad\text{where }c_1=2,\ c_2=-1,\ c_3=-2,
\]

\[
L(u_2)=\begin{bmatrix}1\\2\\1\end{bmatrix}=c_1u_1+c_2u_2+c_3u_3,\quad\text{where }c_1=1,\ c_2=1,\ c_3=0,
\]

\[
L(u_3)=\begin{bmatrix}0\\-1\\-1\end{bmatrix}=c_1u_1+c_2u_2+c_3u_3,\quad\text{where }c_1=0,\ c_2=-1,\ c_3=0.
\]

The matrix representation of $L$ in the basis $B'$ is

\[
[L]_{B'}=\begin{bmatrix}
2 & 1 & 0\\
-1 & 1 & -1\\
-2 & 0 & 0
\end{bmatrix}.
\]

**(c)** We have

\[
\begin{aligned}
u_1&=1e_1+1e_2+0e_3,\\
u_2&=0e_1+1e_2+1e_3,\\
u_3&=0e_1+0e_2+(-1)e_3.
\end{aligned}
\]

Let $S$ be the transition matrix from $B'$ to $B$. We have

\[
S=[I]_{B',B}=\begin{bmatrix}
1 & 0 & 0\\
1 & 1 & 0\\
0 & 1 & -1
\end{bmatrix}.
\]

Then we have

\[
S^{-1}\begin{bmatrix}1 & 1 & 0\\0 & 1 & 1\\1 & 0 & 1\end{bmatrix}S=S^{-1}[L]_B\,S=[L]_{B'}=\begin{bmatrix}
2 & 1 & 0\\
-1 & 1 & -1\\
-2 & 0 & 0
\end{bmatrix}.
\]

### Question 2

**(1)** No, because for $p=0$, $L(p)=1\ne 0$.

**(2)**

\[
\begin{aligned}
L(p_1)&=x+x^2=1q_1+0q_2+1q_3+0q_4,\\
L(p_2)&=x-x^2=1q_1+0q_2+(-1)q_3+0q_4,\\
L(p_3)&=x^2+x^3=0q_1+0q_2+1q_3+1q_4.
\end{aligned}
\]

\[
[L(p_1)]_{B'}=\begin{bmatrix}1\\0\\1\\0\end{bmatrix},\qquad
[L(p_2)]_{B'}=\begin{bmatrix}1\\0\\-1\\0\end{bmatrix},\qquad
[L(p_3)]_{B'}=\begin{bmatrix}0\\0\\1\\1\end{bmatrix}.
\]

Then

\[
[L]_{B,B'}=\begin{bmatrix}
1 & 1 & 0\\
0 & 0 & 0\\
1 & -1 & 1\\
0 & 0 & 1
\end{bmatrix}.
\]

### Question 3

If $u_1,u_2\in U$, then

\[
\begin{aligned}
L(\alpha u_1+\beta u_2)&=L_2\bigl(L_1(\alpha u_1+\beta u_2)\bigr)\\
&=L_2\bigl(\alpha L_1(u_1)+\beta L_1(u_2)\bigr)\\
&=\alpha L_2\bigl(L_1(u_1)\bigr)+\beta L_2\bigl(L_1(u_2)\bigr)\\
&=\alpha L(u_1)+\beta L(u_2).
\end{aligned}
\]

Therefore $L$ is a linear transformation.

### Question 4

Let $v_1,v_2\in V$. Then

\[
\begin{aligned}
T(v_1+v_2)&=\frac{\partial(v_1+v_2)}{\partial x}-\frac{\partial(v_1+v_2)}{\partial y}\\
&=\frac{\partial(v_1)}{\partial x}+\frac{\partial(v_2)}{\partial x}-\frac{\partial(v_1)}{\partial y}-\frac{\partial(v_2)}{\partial y}\\
&=\left(\frac{\partial(v_1)}{\partial x}-\frac{\partial(v_1)}{\partial y}\right)+\left(\frac{\partial(v_2)}{\partial x}-\frac{\partial(v_2)}{\partial y}\right)\\
&=T(v_1)+T(v_2).
\end{aligned}
\]

Similarly, one can show that $T(cv)=cT(v)$ for any scalar $c$, using the fact that $\frac{\partial cv}{\partial x}=c\frac{\partial v}{\partial x}$:

\[
T(cv)=\frac{\partial cv}{\partial x}-\frac{\partial cv}{\partial y}=c\left(\frac{\partial v}{\partial x}-\frac{\partial v}{\partial y}\right)=cT(v).
\]
