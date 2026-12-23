# Schur Decomposition and the Symmetric Spectral Theorem

> Eigenvalues and Quadratic Forms · Diagonalization and the Spectral Theorem  
> Lecture notes: Chapter 23 §2, §3  
> Original PDFs: [Chapter 23 PDF](../assets/files/Lecture%20Notes/chapter%2023.pdf)

Not every matrix can be diagonalized. Schur's theorem takes one step back: every real square matrix can at least be brought to upper triangular form by an orthogonal change of basis. Symmetric matrices can go all the way — they get orthogonally diagonalized.

## Definitions

For any $A\in\mathbb{R}^{n\times n}$ there are an orthogonal matrix $Q$ and an upper triangular matrix $R$ with

\[
A=QRQ^T .
\]

This is the **Schur decomposition** (real Schur form) of $A$.

If in addition $A$ is **symmetric** ($A^T=A$), then there are an orthogonal $Q$ and a diagonal $D$ with

\[
A=QDQ^T .
\]

This is the **orthogonal diagonalization** of $A$, i.e. the **spectral theorem** for symmetric matrices. Note $Q^{-1}=Q^T$: compared with general diagonalization $A=XDX^{-1}$, the similarity here is by an orthogonal matrix.

## Key Points and Properties

**Schur is proved by induction plus orthogonal similarity.** Take a unit eigenvector $q_1$ of $A$ and complete it to an orthonormal basis, forming the orthogonal matrix $Q_1=[q_1\ \cdots\ q_n]$. Then the first column of $Q_1^TAQ_1$ is $Q_1^T(\lambda_1q_1)=\lambda_1Q_1^Tq_1=(\lambda_1,0,\dots,0)^T$, so

\[
Q_1^TAQ_1=\begin{bmatrix}\lambda_1&*\\ 0&A_1\end{bmatrix}.
\]

Recursing on the lower-right block $A_1$ produces an upper triangular matrix. Orthogonality of $Q_1$ is what makes $Q_1^TAQ_1$ similar to $A$, preserving the eigenvalues; peeling off layer by layer, the diagonal of $R$ is precisely the list of eigenvalues.

**The symmetric case needs one extra fact: eigenvalues of a symmetric matrix are real.** If $Ax=\lambda x$, then $\lambda x^Tx=x^TAx$. But $x^TAx$ is real when $A$ is real symmetric, since $x^TAx=(x^TAx)^T=x^TA^Tx$, and $x^Tx>0$, so $\lambda$ is real. This cannot be skipped: in general the diagonal of $R$ may be complex, whereas for a real symmetric matrix $R$ turns out to be diagonal.

**Eigenvectors for distinct eigenvalues of a symmetric matrix are automatically orthogonal.** Let $Ax=\lambda x$ and $Ay=\mu y$ with $\lambda\ne\mu$. Then

\[
\lambda\, x^Ty=(Ax)^Ty=x^TA^Ty=x^TAy=\mu\, x^Ty,
\]

so $(\lambda-\mu)x^Ty=0$ and hence $x^Ty=0$. Here $A^T=A$ is essential. Consequently the eigenspaces of a symmetric matrix are mutually orthogonal, and Gram–Schmidt is needed only *inside* each eigenspace.

**Three steps to $A=QDQ^T$.** ① Compute all eigenvalues $\lambda_1,\dots,\lambda_n$ (all real); ② for each, find a basis of its eigenspace, orthogonalise and normalise, producing an orthonormal eigenvector basis $\{w_1,\dots,w_n\}$ of $\mathbb{R}^n$; ③ set $Q=[w_1\ \cdots\ w_n]$ and $D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$. By symmetry, the orthogonalisation step is only ever needed within repeated eigenvalues.

**What orthogonal diagonalization means.** $A=QDQ^T$ says there is an orthonormal set of principal axes along which $A$ merely stretches by $\lambda_i$. This is exactly the mathematical content of simplifying quadratic forms, the principal axis theorem, and principal component analysis.

## Example

Take

\[
A=\begin{bmatrix}2&1\\ 1&2\end{bmatrix},
\]

which is symmetric. Then $p_A(\lambda)=(2-\lambda)^2-1=\lambda^2-4\lambda+3$, with roots $3$ and $1$.

For $\lambda=3$: $A-3I=\begin{bmatrix}-1&1\\ 1&-1\end{bmatrix}$ gives eigenvector $(1,1)^T$, normalised to $w_1=\frac{1}{\sqrt2}(1,1)^T$.

For $\lambda=1$: $A-I=\begin{bmatrix}1&1\\ 1&1\end{bmatrix}$ gives $(1,-1)^T$, so $w_2=\frac{1}{\sqrt2}(1,-1)^T$.

The two eigenvectors are already orthogonal, as symmetry promises, and normalising makes them orthonormal. Thus

\[
Q=\frac{1}{\sqrt2}\begin{bmatrix}1&1\\ 1&-1\end{bmatrix},\qquad D=\begin{bmatrix}3&0\\ 0&1\end{bmatrix}.
\]

Check: $QDQ^T=\frac12\begin{bmatrix}1&1\\ 1&-1\end{bmatrix}\begin{bmatrix}3&0\\ 0&1\end{bmatrix}\begin{bmatrix}1&1\\ 1&-1\end{bmatrix}=\frac12\begin{bmatrix}3&1\\ 1&3\end{bmatrix}\begin{bmatrix}1&1\\ 1&-1\end{bmatrix}=\frac12\begin{bmatrix}4&2\\ 2&4\end{bmatrix}=\begin{bmatrix}2&1\\ 1&2\end{bmatrix}$, which is $A$.

Incidentally $Q$ is orthogonal with $\det Q=-1$, so it contains a reflection, and $A^k=QD^kQ^T$ follows at once. Without symmetry, e.g. for $\begin{bmatrix}2&1\\ 0&2\end{bmatrix}$, the double eigenvalue $2$ yields only one eigendirection and even plain diagonalization fails — the symmetry hypothesis is not decoration.

## Related

- [Diagonalizability and Eigenvector Bases](diagonalization.md)
- [Quadratic Forms and Their Symmetric Matrices](quadratic-forms.md)
- [Positive Definite Matrices and Principal Minors](positive-definite-matrices.md)
