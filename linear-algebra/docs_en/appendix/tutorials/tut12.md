# Tutorial 12

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial_12_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial_12_Solutions.pdf)

## Problems

### Question 1

Compute the eigenvalues and eigenvectors. Let

\[
A=\begin{bmatrix}1&0&0\\2&2&1\\1&1&2\end{bmatrix}.
\]

Find the eigenvalues of $A$ and the corresponding eigenvectors.

### Question 2

Let $\mathbf{u},\mathbf{v}$ be linearly independent eigenvectors of $A$, with $A\mathbf{u}=2\mathbf{u}$ and $A\mathbf{v}=3\mathbf{v}$.

**(a)** Let $\mathbf{w}=a\mathbf{u}+b\mathbf{v}\neq\mathbf{0}$, where $a,b\in\mathbb{R}$. Prove that $\mathbf{w}$ is an eigenvector exactly when $a=0$ or $b=0$.

**(b)** For which real numbers $t$ is

\[
\mathbf{w}_t=(t-1)\mathbf{u}+(t+2)\mathbf{v}
\]

an eigenvector? Give the corresponding eigenvalue for each such $t$.

### Question 3

Let $A\in\mathbb{R}^{n\times n}$ have nonzero eigenvectors $\mathbf{u},\mathbf{x}$ with $A\mathbf{u}=2\mathbf{u}$ and $A\mathbf{x}=-\mathbf{x}$. Let $\mathbf{v}\in\mathbb{R}^{n}$ satisfy $\mathbf{v}^{\mathsf{T}}\mathbf{u}=0$, and set $B=A+\mathbf{u}\mathbf{v}^{\mathsf{T}}$. Here $\mathbf{u}\mathbf{v}^{\mathsf{T}}$ is a matrix: acting on a vector $\mathbf{y}$ it gives $\mathbf{u}(\mathbf{v}^{\mathsf{T}}\mathbf{y})$, that is, take the dot product $\mathbf{v}^{\mathsf{T}}\mathbf{y}$ first, then scale $\mathbf{u}$.

**(a)** Show that $\mathbf{u}$ is still an eigenvector of $B$ with eigenvalue $2$.

**(b)** Prove that there is a unique $c\in\mathbb{R}$ such that $\mathbf{x}+c\mathbf{u}$ is an eigenvector of $B$ with eigenvalue $-1$, and find $c$ in terms of $\mathbf{v}^{\mathsf{T}}\mathbf{x}$.

### Question 4

Diagonalize a matrix. Let

\[
A=\begin{bmatrix}4&1&2\\2&3&-1\\0&0&-1\end{bmatrix}.
\]

**(a)** Find the eigenvalues and a nonzero eigenvector for each.

**(b)** Construct $P$ and $D$ with $A=PDP^{-1}$. Verify $AP=PD$.

### Question 5

Gram–Schmidt and $QR$. Let $\mathbf{a}_1,\mathbf{a}_2,\mathbf{a}_3$ be the columns of the full-column-rank matrix $A$:

\[
A=\begin{bmatrix}1&2&2\\1&0&-4\\0&1&1\\0&1&1\end{bmatrix}.
\]

**(a)** Apply Gram–Schmidt to $\mathbf{a}_1,\mathbf{a}_2,\mathbf{a}_3$ in that order. Give the three nonzero orthogonal vectors before normalization.

**(b)** Normalize them to construct $Q$. Find $R$ so that $A=QR$, $Q^{\mathsf{T}}Q=I_3$, and $R$ is upper triangular with positive diagonal entries.

**(c)** Verify the third column of $QR$.

## Solutions

### Question 1

**Characteristic polynomial.** Expanding $\det(A-\lambda I_3)$ along the first row, only the $(1,1)$ entry contributes:

\[
\det(A-\lambda I_3)=(1-\lambda)\left[(2-\lambda)^{2}-1\right]=(1-\lambda)(1-\lambda)(3-\lambda).
\]

Thus $1$ is a root of multiplicity $2$, and $3$ is a root of multiplicity $1$.

**The eigenspace for $\lambda=1$.** Write $\mathbf{x}=(x_1,x_2,x_3)^{\mathsf{T}}$ and row-reduce $A-I_3$:

\[
A-I_3=\begin{bmatrix}0&0&0\\2&1&1\\1&1&1\end{bmatrix}
\xrightarrow{R_2\leftrightarrow R_3}\begin{bmatrix}1&1&1\\2&1&1\\0&0&0\end{bmatrix}
\xrightarrow{R_2\to R_2-2R_1}\begin{bmatrix}1&1&1\\0&-1&-1\\0&0&0\end{bmatrix}.
\]

The reduced system gives $x_1+x_2+x_3=0$ and $x_2+x_3=0$, hence $x_1=0$. Setting the free variable $x_3=s$,

\[
\mathbf{x}=s\begin{bmatrix}0\\-1\\1\end{bmatrix},\qquad s\in\mathbb{R}.
\]

For eigenvectors take $s\neq 0$. The eigenspace has dimension $1$, even though the eigenvalue $1$ has multiplicity $2$, so $A$ is not diagonalizable.

**The eigenspace for $\lambda=3$.** Use the first row of $A-3I_3$ to eliminate the entries below its pivot:

\[
A-3I_3=\begin{bmatrix}-2&0&0\\2&-1&1\\1&1&-1\end{bmatrix}
\xrightarrow[R_3\to R_3+\tfrac12 R_1]{R_2\to R_2+R_1}\begin{bmatrix}-2&0&0\\0&-1&1\\0&1&-1\end{bmatrix}
\xrightarrow{R_3\to R_3+R_2}\begin{bmatrix}-2&0&0\\0&-1&1\\0&0&0\end{bmatrix}.
\]

Scaling the two pivot rows gives $x_1=0$ and $x_2-x_3=0$, so with $x_3=s$,

\[
\mathbf{x}=s\begin{bmatrix}0\\1\\1\end{bmatrix},\qquad s\in\mathbb{R}.
\]

The eigenvectors for $\lambda=3$ are exactly these vectors with $s\neq 0$.

### Question 2

**(a)** Suppose $\mathbf{w}=a\mathbf{u}+b\mathbf{v}\neq\mathbf{0}$ is an eigenvector, say $A\mathbf{w}=\lambda\mathbf{w}$. By linearity,

\[
2a\mathbf{u}+3b\mathbf{v}=A\mathbf{w}=\lambda\mathbf{w}=\lambda a\mathbf{u}+\lambda b\mathbf{v}.
\]

Since $\mathbf{u},\mathbf{v}$ are linearly independent, coefficients of the same vector agree:

\[
(2-\lambda)a=0,\qquad (3-\lambda)b=0.
\]

If both $a,b$ were nonzero, these would force $\lambda=2$ and $\lambda=3$ simultaneously, which is impossible. Hence at least one coefficient is zero.

Conversely, if $b=0$ then $\mathbf{w}=a\mathbf{u}$ with $a\neq 0$ (as $\mathbf{w}\neq\mathbf{0}$) is a nonzero multiple of $\mathbf{u}$, so $A\mathbf{w}=aA\mathbf{u}=2a\mathbf{u}=2\mathbf{w}$; similarly $a=0$ gives eigenvalue $3$.

**(b)** The two coefficients $t-1$ and $t+2$ never vanish together, so $\mathbf{w}_t\neq\mathbf{0}$ for every real $t$. By part (a), $\mathbf{w}_t$ is an eigenvector exactly when one coefficient vanishes:

\[
\begin{array}{c|c|c}
t & \mathbf{w}_t & \text{eigenvalue}\\ \hline
1 & 3\mathbf{v} & 3\\
-2 & -3\mathbf{u} & 2
\end{array}
\]

For every other $t$, both coefficients are nonzero and $\mathbf{w}_t$ is not an eigenvector.

### Question 3

**(a)** Acting on $\mathbf{u}$, the added rank-one term produces a scalar multiple of $\mathbf{u}$:

\[
B\mathbf{u}=A\mathbf{u}+\mathbf{u}\left(\mathbf{v}^{\mathsf{T}}\mathbf{u}\right)=2\mathbf{u}+\mathbf{u}\cdot 0=2\mathbf{u}.
\]

So $\mathbf{u}$ is still an eigenvector of $B$, with the same eigenvalue $2$.

**(b)** Vectors belonging to distinct eigenvalues of $A$ are linearly independent, so $\mathbf{u},\mathbf{x}$ are independent; in particular $\mathbf{x}+c\mathbf{u}\neq\mathbf{0}$ for every $c$. Using $\mathbf{v}^{\mathsf{T}}\mathbf{u}=0$,

\[
B(\mathbf{x}+c\mathbf{u})=A\mathbf{x}+cA\mathbf{u}+\mathbf{u}\left(\mathbf{v}^{\mathsf{T}}\mathbf{x}+c\,\mathbf{v}^{\mathsf{T}}\mathbf{u}\right)=-\mathbf{x}+2c\mathbf{u}+\left(\mathbf{v}^{\mathsf{T}}\mathbf{x}\right)\mathbf{u}.
\]

Thus

\[
B(\mathbf{x}+c\mathbf{u})=-\mathbf{x}+\left(2c+\mathbf{v}^{\mathsf{T}}\mathbf{x}\right)\mathbf{u}.
\]

This equals $-1\cdot(\mathbf{x}+c\mathbf{u})=-\mathbf{x}-c\mathbf{u}$ exactly when the coefficients of $\mathbf{u}$ agree, since $\mathbf{u}\neq\mathbf{0}$:

\[
2c+\mathbf{v}^{\mathsf{T}}\mathbf{x}=-c\iff c=-\frac{\mathbf{v}^{\mathsf{T}}\mathbf{x}}{3}.
\]

The equation is necessary and sufficient, so exactly one such $c$ exists, namely $c=-\mathbf{v}^{\mathsf{T}}\mathbf{x}/3$.

### Question 4

**(a) Eigenvalues.** Expanding $\det(\lambda I-A)$ along the last row (which has a single nonzero entry $\lambda+1$),

\[
p_A(\lambda)=(\lambda+1)\left[(\lambda-4)(\lambda-3)-2\right]=(\lambda+1)\left(\lambda^{2}-7\lambda+10\right)=(\lambda+1)(\lambda-5)(\lambda-2).
\]

Hence the eigenvalues are $5$, $2$, $-1$. For $\lambda=5$ and $\lambda=2$ the last row of $A-\lambda I$ reads $-(\lambda+1)z=0$, forcing the third coordinate to vanish.

**Eigenvectors.** Write $\mathbf{w}=(x,y,z)^{\mathsf{T}}$ and solve $(A-\lambda I)\mathbf{w}=\mathbf{0}$.

- $\lambda=5$: $z=0$ and $-x+y=0$, so $\mathbf{w}_5=(1,1,0)^{\mathsf{T}}$.
- $\lambda=2$: $z=0$ and $2x+y=0$, so $\mathbf{w}_2=(1,-2,0)^{\mathsf{T}}$.
- $\lambda=-1$: the equations are $5x+y+2z=0$ and $2x+4y-z=0$. Setting $z=2$ gives $5x+y=-4$ and $x+2y=1$, hence $x=-1$, $y=1$, so $\mathbf{w}_{-1}=(-1,1,2)^{\mathsf{T}}$.

**(b) Assemble and check.** Put the eigenvectors in the same order as their eigenvalues:

\[
P=\begin{bmatrix}1&1&-1\\1&-2&1\\0&0&2\end{bmatrix},\qquad
D=\begin{bmatrix}5&0&0\\0&2&0\\0&0&-1\end{bmatrix}.
\]

Expanding $\det P$ along the last row gives $\det P=2\cdot(-2-1)=-6\neq 0$, so $P$ is invertible. Column by column, using $A\mathbf{w}_5=5\mathbf{w}_5$, $A\mathbf{w}_2=2\mathbf{w}_2$, $A\mathbf{w}_{-1}=-\mathbf{w}_{-1}$,

\[
AP=\begin{bmatrix}5&2&1\\5&-4&-1\\0&0&-2\end{bmatrix}=PD.
\]

Right-multiplying by $P^{-1}$ gives $A=PDP^{-1}$.

### Question 5

**(a) First two columns.** Write $\mathbf{w}_j$ for the orthogonal vectors and $\mathbf{q}_j=\mathbf{w}_j/\lVert\mathbf{w}_j\rVert$ for the normalized ones. Start from

\[
\mathbf{w}_1=\mathbf{a}_1=(1,1,0,0)^{\mathsf{T}},\qquad \mathbf{w}_1^{\mathsf{T}}\mathbf{w}_1=2 .
\]

Since $\mathbf{w}_1^{\mathsf{T}}\mathbf{a}_2=2$, subtract the component along $\mathbf{w}_1$:

\[
\mathbf{w}_2=\mathbf{a}_2-\frac{\mathbf{w}_1^{\mathsf{T}}\mathbf{a}_2}{\mathbf{w}_1^{\mathsf{T}}\mathbf{w}_1}\mathbf{w}_1
=(2,0,1,1)^{\mathsf{T}}-\frac{2}{2}(1,1,0,0)^{\mathsf{T}}=(1,-1,1,1)^{\mathsf{T}} .
\]

Indeed $\mathbf{w}_1^{\mathsf{T}}\mathbf{w}_2=1-1=0$. The first two residual norms are $\lVert\mathbf{w}_1\rVert=\sqrt{2}$ and $\lVert\mathbf{w}_2\rVert=2$.

**(a) Third column.** For $\mathbf{a}_3=(2,-4,1,1)^{\mathsf{T}}$,

\[
\mathbf{w}_1^{\mathsf{T}}\mathbf{a}_3=2-4=-2,\qquad
\mathbf{w}_2^{\mathsf{T}}\mathbf{a}_3=2+4+1+1=8,\qquad
\mathbf{w}_2^{\mathsf{T}}\mathbf{w}_2=4 .
\]

Subtracting both projections,

\[
\mathbf{w}_3=\mathbf{a}_3-\frac{-2}{2}\mathbf{w}_1-\frac{8}{4}\mathbf{w}_2
=\mathbf{a}_3+\mathbf{w}_1-2\mathbf{w}_2=(1,-1,-1,-1)^{\mathsf{T}} .
\]

Now $\mathbf{w}_1^{\mathsf{T}}\mathbf{w}_3=1-1=0$ and $\mathbf{w}_2^{\mathsf{T}}\mathbf{w}_3=1+1-1-1=0$, and $\lVert\mathbf{w}_3\rVert=2$, so all three residuals are nonzero.

**(b) Read off $R$.** The projection subtractions give

\[
\mathbf{a}_1=\mathbf{w}_1,\qquad \mathbf{a}_2=\mathbf{w}_1+\mathbf{w}_2,\qquad \mathbf{a}_3=-\mathbf{w}_1+2\mathbf{w}_2+\mathbf{w}_3 .
\]

Substituting $\mathbf{w}_1=\sqrt{2}\,\mathbf{q}_1$, $\mathbf{w}_2=2\mathbf{q}_2$, $\mathbf{w}_3=2\mathbf{q}_3$,

\[
\mathbf{a}_1=\sqrt{2}\,\mathbf{q}_1,\qquad
\mathbf{a}_2=\sqrt{2}\,\mathbf{q}_1+2\mathbf{q}_2,\qquad
\mathbf{a}_3=-\sqrt{2}\,\mathbf{q}_1+4\mathbf{q}_2+2\mathbf{q}_3 .
\]

The coefficients in each line form the corresponding column of $R$; equivalently $r_{ij}=\mathbf{q}_i^{\mathsf{T}}\mathbf{a}_j$. Since the expansion of $\mathbf{a}_j$ contains no $\mathbf{q}_i$ with $i>j$, the entries below the diagonal vanish.

**(b) The thin factors.**

\[
Q=\begin{bmatrix}\tfrac{1}{\sqrt{2}}&\tfrac12&\tfrac12\\[2pt]\tfrac{1}{\sqrt{2}}&-\tfrac12&-\tfrac12\\[2pt]0&\tfrac12&-\tfrac12\\[2pt]0&\tfrac12&-\tfrac12\end{bmatrix},
\qquad
R=\begin{bmatrix}\sqrt{2}&\sqrt{2}&-\sqrt{2}\\0&2&4\\0&0&2\end{bmatrix}.
\]

The $\mathbf{q}_i$ are pairwise orthogonal unit vectors, hence $Q^{\mathsf{T}}Q=I_3$, and the diagonal entries of $R$ are the three positive residual norms.

**(c) Third column of $QR$.** By construction

\[
QR\mathbf{e}_3=-\mathbf{w}_1+2\mathbf{w}_2+\mathbf{w}_3
=\begin{bmatrix}-1\\-1\\0\\0\end{bmatrix}+\begin{bmatrix}2\\-2\\2\\2\end{bmatrix}+\begin{bmatrix}1\\-1\\-1\\-1\end{bmatrix}
=\begin{bmatrix}2\\-4\\1\\1\end{bmatrix}=\mathbf{a}_3 .
\]
