# Mathematical Symbol Table

This page collects the notation used in the MAT2040 lecture notes and assignments, grouped by category. The numbering format is `k.m`, where `k` is the category number.

## 1 Matrices and Vectors

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 1.1 | $A\in\mathbb{R}^{m\times n}$ | Real $m\times n$ matrix; $a_{ij}$ is its $(i,j)$ entry | $m$ rows, $n$ columns |
| 1.2 | $I$ | Identity matrix | 1 on the diagonal, 0 elsewhere |
| 1.3 | $O$, $\vec{0}$ | Zero matrix, zero vector | $\vec{0}\in\mathbb{R}^n$ |
| 1.4 | $A^T$ | Transpose | $\operatorname{row}(A^T)=\operatorname{col}(A)$ |
| 1.5 | $A^{-1}$ | Inverse matrix, when it exists | $AB=BA=I$ |
| 1.6 | $E$ | Elementary matrix | $I\xrightarrow{ERO}E$ |
| 1.7 | $P$ | Permutation matrix | $P^{-1}=P^T$ |
| 1.8 | $\alpha A$ | Scalar multiplication | $[a_{ij}]\mapsto[\alpha a_{ij}]$ |

## 2 Linear Systems and Gaussian Elimination

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 2.1 | $Ax=b$ | $m\times n$ linear system | $A$ is the coefficient matrix, $b$ the constant vector |
| 2.2 | $\tilde{A}=[A\mid b]$ | Augmented matrix | Equivalent systems share the same solution set |
| 2.3 | $A\sim B$ | Row equivalence | Related by elementary row operations (EROs) |
| 2.4 | $E_i\leftrightarrow E_j$, $E_i\to\alpha E_i$, $E_i\to E_i+\beta E_j$ | Three elementary row operations | Preserve the solution set |
| 2.5 | $R_i$, leading entry, pivot | Row $i$, leading nonzero entry, pivot | Leading zeros strictly increase down a REF |
| 2.6 | REF / RREF | Row echelon form / reduced row echelon form | RREF is unique; REF is not |
| 2.7 | dependent / free variable | Basic / free variable | Number of basic variables = number of pivots |
| 2.8 | $Ax=0$ | Homogeneous system | Always consistent; infinitely many solutions for a fat matrix |

## 3 Vector Spaces, Span, and Bases

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 3.1 | $\mathbb{R}^n$ | All real $n$-column vectors | $x=\begin{bmatrix}x_1\\ \vdots\\ x_n\end{bmatrix}$ |
| 3.2 | $\operatorname{span}\{u_1,\ldots,u_n\}$ | Span (all linear combinations) | Always a subspace |
| 3.3 | $u\boxplus v$, $\alpha\boxtimes u$ | Abstract vector addition and scalar multiplication | Distinguished from matrix operations |
| 3.4 | $W\subseteq V$ | Subspace | Nonempty and closed under addition and scalar multiplication |
| 3.5 | L.I. / L.D. | Linearly independent / dependent | $c_1u_1+\cdots+c_nu_n=0$ has only the trivial solution iff L.I. |
| 3.6 | basis, $\dim(V)$ | Basis; dimension | Bases are not unique; dimension is |
| 3.7 | $[x]_U$ | Coordinate vector of $x$ relative to basis $U$ | $x=c_1u_1+\cdots+c_nu_n\Rightarrow[x]_U=(c_1,\ldots,c_n)^T$ |
| 3.8 | $A=[[w_1]_U\ \cdots\ [w_n]_U]$ | Transition matrix | Columns are new basis vectors in old coordinates |

## 4 Fundamental Subspaces and Rank

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 4.1 | $\operatorname{null}(A)$ | Null space | $\{x:Ax=0\}\subseteq\mathbb{R}^n$ |
| 4.2 | $\operatorname{col}(A)$ | Column space | $\operatorname{span}\{a_1,\ldots,a_n\}\subseteq\mathbb{R}^m$ |
| 4.3 | $\operatorname{row}(A)$ | Row space | $\operatorname{row}(A)=\operatorname{col}(A^T)$ |
| 4.4 | $\operatorname{rank}(A)$ | Rank | Row rank = column rank; $\operatorname{rank}(A)=\operatorname{rank}(A^T)$ |
| 4.5 | pivot columns of RREF | Basis of $\operatorname{col}(A)$ | Use pivot indices from RREF, then take those columns of $A$ |
| 4.6 | full rank | Full rank | $\operatorname{rank}(A)=\min\{m,n\}$ |

## 5 Determinants

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 5.1 | $\det(A)$ | Determinant | Triangular: product of diagonal entries; $\det(AB)=\det A\det B$ |
| 5.2 | $M_{ij}$ | Submatrix after deleting row $i$ and column $j$ | Order $(n-1)\times(n-1)$ |
| 5.3 | $\alpha_{ij}=\det(M_{ij})$, $A_{ij}=(-1)^{i+j}\alpha_{ij}$ | Minor and cofactor | Used in cofactor expansion |
| 5.4 | $\operatorname{adj}(A)$ | Adjugate matrix | Its $(i,j)$ entry is $A_{ji}$ |
| 5.5 | $\sigma$, $\operatorname{sgn}(\sigma)$ | Permutation and its sign | Determined by the number of inversions |

## 6 Linear Transformations and Similarity

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 6.1 | $L:V\to W$ | Linear transformation | $L(\alpha_1v_1+\alpha_2v_2)=\alpha_1L(v_1)+\alpha_2L(v_2)$ |
| 6.2 | $\operatorname{ker}(L)$ | Kernel | $\{v\in V:L(v)=\vec{0}_W\}\le V$ |
| 6.3 | $L(S)$, range $L(V)$ | Image of a subspace; range of $L$ | $L(V)\le W$ |
| 6.4 | $[L(v)]_Q=A[v]_P$ | Matrix representation | $A=[[L(\gamma_1)]_Q\ \cdots\ [L(\gamma_n)]_Q]$ |
| 6.5 | $B=SAS^{-1}$ | Similarity | Same linear map in different bases |
| 6.6 | injective / surjective | One-to-one / onto | $L$ is injective iff $\operatorname{ker}(L)=\{\vec{0}\}$ |

## 7 Dot Product, Orthogonality, Projection, and Least Squares

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 7.1 | $x\cdot y=x^Ty$ | Dot product | $x_1y_1+\cdots+x_ny_n$ |
| 7.2 | $\lVert x\rVert$ | Euclidean norm | $\sqrt{x\cdot x}$; $\lVert x-y\rVert$ is Euclidean distance |
| 7.3 | $x\perp y$ | Orthogonal | $x\cdot y=0$ |
| 7.4 | $w_p=\dfrac{x\cdot y}{\lVert y\rVert^2}\,y$ | Projection of $x$ onto the direction $y$ | Lecture notation; $\lVert w_p-x\rVert$ is minimal |
| 7.5 | $W^\perp$ | Orthogonal complement | $\{x:x\perp w\ \forall w\in W\}$; $(W^\perp)^\perp=W$ |
| 7.6 | $V=U\oplus W$ | Direct sum | Every $x$ has a unique decomposition $x=y+z$, $y\in U$, $z\in W$ |
| 7.7 | $r(\hat x)=b-A\hat x$ | Residual | Least-squares solution minimizes $\lVert r(\hat x)\rVert$ |
| 7.8 | $A^TAx=A^Tb$ | Normal equations | Solved by least-squares solutions; $r(x^*)\perp\operatorname{col}(A)$ |
| 7.9 | $\hat x$, $x^*$ | Approximate / least-squares solution | $\lVert r(x^*)\rVert\le\lVert r(\hat x)\rVert$ for all $\hat x$ |

## 8 Inner Product Spaces and Orthogonalization

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 8.1 | $\langle x,y\rangle$ | General inner product | Positive definite, symmetric, linear in the first argument |
| 8.2 | $\lVert x\rVert$ | Norm induced by the inner product | $\sqrt{\langle x,x\rangle}$ |
| 8.3 | orthogonal / orthonormal set | Orthogonal and orthonormal sets | Orthogonal nonzero sets are L.I.; normalize to get an orthonormal set |
| 8.4 | ONB | Orthonormal basis | Pairwise orthogonal unit vectors |
| 8.5 | Gram–Schmidt process | Builds an orthonormal basis from a basis | $v_i=r_i/\lVert r_i\rVert$, $r_i=u_i-\sum_{j<i}\langle u_i,v_j\rangle v_j$ |
| 8.6 | $A=QR$ | QR decomposition | $Q$ has orthonormal columns, $R$ is upper triangular |

## 9 Eigenvalues, Diagonalization, and Quadratic Forms

| No. | Symbol | Meaning | Remarks and Examples |
|---|---|---|---|
| 9.1 | $\lambda$, $x$ | Eigenvalue, eigenvector | $Ax=\lambda x$, $x\ne\vec{0}$ |
| 9.2 | $p_A(\lambda)=\det(A-\lambda I)$ | Characteristic polynomial | Characteristic equation $p_A(\lambda)=0$ |
| 9.3 | $\operatorname{tr}(A)$ | Trace | $\sum_i a_{ii}=\sum_i\lambda_i$; $\det(A)=\prod_i\lambda_i$ |
| 9.4 | $A=XDX^{-1}$ | Diagonalizable | Iff $A$ has $n$ linearly independent eigenvectors |
| 9.5 | $A=QRQ^T$ | Schur decomposition | $Q$ orthogonal, $R$ upper triangular; symmetric $A$ gives diagonal $D$ |
| 9.6 | $A=QDQ^T$ | Orthogonal diagonalization | Always possible for symmetric $A$; columns of $Q$ are orthonormal eigenvectors |
| 9.7 | $f(x)=x^TAx$ | Quadratic form | $A$ symmetric; $a_{ij}=a_{ji}=\frac{1}{2}(c_{ij}+c_{ji})$ |
| 9.8 | $A\succ0$, $A\succeq0$, $A\prec0$, $A\preceq0$ | Positive/negative (semi)definite | Equivalently, all eigenvalues are $>0$, $\ge0$, $<0$, $\le0$ |
| 9.9 | $A_S$ | Principal submatrix | Entries indexed by $i,j\in S$; $A\succ0\Rightarrow A_S\succ0$ |

## 10 Sets, Logic, and Quantifiers

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| 10.1 | $\in$, $\notin$ | Belongs to / does not belong to | $x\in\mathbb{R}^n$; $x\notin W$ |
| 10.2 | $\subseteq$, $\subset$ | Is a subset of | $U\subseteq V$ means $U$ is a subspace of $V$ |
| 10.3 | $\emptyset$ | Empty set | On this site the zero element is written $\vec{0}$, never $\emptyset$ |
| 10.4 | $\cap$, $\cup$ | Intersection / union | $U\cap W$ is a subspace; $U\cup W$ is generally not closed |
| 10.5 | $\setminus$ | Set difference | $\mathbb{R}^3\setminus\{\vec{0}\}$ removes the zero vector |
| 10.6 | $\forall$, $\exists$ | For all / there exists | $\forall x\ne\vec0$; $\exists S$ nonsingular with $B=S^{-1}AS$ |
| 10.7 | $\Rightarrow$, $\Leftarrow$, $\iff$ | Implies / is implied by / iff | $A$ invertible $\iff\det A\ne0$ |
| 10.8 | $\nRightarrow$ | Does not imply | Linear independence $\nRightarrow$ orthogonality |
| 10.9 | $\{x:\text{condition}\}$ | Set-builder notation | $\operatorname{Null}(A)=\{x:Ax=\vec0\}$ |
| 10.10 | $\infty$ | Infinity | Interval $[0,\infty)$ |

## 11 Common Functions, Constants, and Typesetting Marks

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| 11.1 | $\alpha,\beta,\gamma$ | Greek letters (coefficients) | Scalar coefficients in a linear combination |
| 11.2 | $\lambda,\mu$ | Greek letters (eigenvalues) | $Ax=\lambda x$; distinct $\lambda\ne\mu$ |
| 11.3 | $\theta$ | Greek letter (angle) | $x\cdot y=\lVert x\rVert\lVert y\rVert\cos\theta$ |
| 11.4 | $\tau(\vec\sigma)$ | Sign of a permutation | $(-1)^m$ with $m$ transpositions; also $\operatorname{sgn}$ |
| 11.5 | $\pi$ | Pi | Appears as $1/\sqrt{2\pi}$ in the Fourier system |
| 11.6 | $\Delta$ | Triangle sign / discriminant | The notes write "upper $\Delta$" for upper triangular |
| 11.7 | $\bar{x}$, $\hat{x}$ | Mean / estimator | $\hat x$ is a least-squares solution; $\bar U$ is the orthonormalised basis |
| 11.8 | $\cos\theta$, $\sin\theta$ | Trigonometric functions | Used in the dot-product angle formula and Fourier bases |
| 11.9 | $\circ$ | Composition / degrees | $L\circ M$ for composed maps; $90^\circ$ for angles |
| 11.10 | $\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ | Diagonal matrix | Diagonal entries $\lambda_1,\dots,\lambda_n$ |
| 11.11 | $\lVert\cdot\rVert$, $\vert\cdot\vert$ | Norm / absolute value | $\lVert x\rVert$ is length; $\vert\alpha\vert$ is a scalar modulus |
| 11.12 | $\vdots$, $\ddots$ | Vertical / diagonal ellipsis | Omitted rows, columns, and diagonal entries in matrices |

## 12 Typesetting Marks and General Operations

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| 12.1 | $\approx$ | Approximately equal | $\sqrt{1/3}\approx0.577$ |
| 12.2 | $\pm$ | Plus or minus | $\lambda=2\pm\sqrt5$ |
| 12.3 | $\equiv$ | Identically equal / congruent | $x\equiv0$ means identically zero |
| 12.4 | $\Longrightarrow$, $\leftarrow$ | Long implication arrow / left arrow | Used to separate proof steps in the notes |
| 12.5 | $\delta$ | Lower-case delta | Increments, Kronecker $\delta_{ij}$ |
| 12.6 | $\ell$ | Script l | Distinguishes the letter from the digit $1$ |
| 12.7 | $\int_a^b f\,dx$ | Definite integral | Building block of the $C[a,b]$ inner product |
| 12.8 | $\max$, $\min$ | Maximum / minimum | $\lambda_{\max}$, $\lambda_{\min}$ are extremal eigenvalues |
| 12.9 | $\neq$, $\ne$ | Not equal | $\lambda\ne\mu$ |
| 12.10 | $A^*$ | Adjoint / conjugate transpose mark | Occasionally used for the conjugate transpose |
| 12.11 | $\checkmark$ | Check mark | Marks a step that works in the notes |
| 12.12 | $\displaystyle$, $\textstyle$ | Display / inline math style | Controls the size of fractions and sums |
| 12.13 | $\dfrac{a}{b}$, $\tfrac{a}{b}$ | Large / small fraction | Both mean $a/b$; the two forms typeset at different sizes |
| 12.14 | $\quad$, $\qquad$ | Math spacing | Separates parallel equalities in one display |
| 12.15 | $\bigl(\;\bigr)$, $\Bigl(\;\Bigr)$, $\left(\dots\right)$ | Bracket sizing | Wraps fractions and matrices |
| 12.16 | $\mathbf{v}$ | Bold vector | Emphasises the vector rather than its components |
| 12.17 | $\underbrace{\cdots}_{\text{annotation}}$ | Under-brace annotation | Writes an explanation beneath a formula |
| 12.18 | $\ast$ | Placeholder for an arbitrary entry | In a matrix, means "this entry is irrelevant", e.g. $\begin{bmatrix}0&\cdots&0&\ast\end{bmatrix}$ |
| 12.19 | $\deg f$ | Degree of a polynomial | $P_n=\{f:\deg f\le n\}$ |
