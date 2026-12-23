# Diagonalizability and Eigenvector Bases

> Eigenvalues and Quadratic Forms · Diagonalization and the Spectral Theorem  
> Lecture notes: Chapter 23 §1  
> Original PDFs: [Chapter 23 PDF](../assets/files/Lecture%20Notes/chapter%2023.pdf)

The question of diagonalization is whether we can change basis so that $A$ becomes diagonal. When the answer is yes, this is the best of all worlds: $A$ acts as an independent stretch along each coordinate axis, and powers, inverses, and exponentials become immediate.

## Definition

If $A\in\mathbb{R}^{n\times n}$ can be written as

\[
A=XDX^{-1}
\]

with $X$ nonsingular and $D$ diagonal, then $A$ is **diagonalizable**; otherwise $A$ is **defective**.

The equation says exactly that $A$ is similar to a diagonal matrix. The columns of $X$ are eigenvectors and the diagonal entries of $D$ are the corresponding eigenvalues — which is where the criterion below comes from.

## Key Points and Properties

**Criterion: $n$ linearly independent eigenvectors.** $A=XDX^{-1}$ $\iff$ $A$ has $n$ linearly independent eigenvectors.

Right-multiply $A=XDX^{-1}$ by $X$ to get $AX=XD$. Write $X=[x_1\ \cdots\ x_n]$ and $D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$; comparing $j$-th columns gives

\[
Ax_j=\lambda_jx_j .
\]

Since $X$ is nonsingular, $x_1,\dots,x_n$ are linearly independent. Conversely, given $n$ independent eigenvectors, use them as the columns of $X$; the identity holds column by column, so $AX=XD$ with $X$ invertible, hence $A=XDX^{-1}$. Both directions are just column comparison; there is nothing extra.

**Distinct eigenvalues are sufficient.** If the $n$ eigenvalues are pairwise distinct, the corresponding eigenvectors are linearly independent, so $A$ is diagonalizable. This is the cheapest test: you need not compute any eigenspace, only check whether the eigenvalues repeat.

**The converse fails.** Repeated eigenvalues do not prevent diagonalization, as long as the eigenspaces are big enough. For $A=I$, $p_A(\lambda)=(1-\lambda)^n$: one eigenvalue of multiplicity $n$, yet $I=III^{-1}$ is already diagonal. The real criterion is never "eigenvalues distinct" but **"enough eigenvectors"**; in multiplicity language, the geometric multiplicity of every eigenvalue must equal its algebraic multiplicity.

**Diagonalization is not unique.** Eigenvectors may be rescaled or replaced by other basis vectors of the same eigenspace, and diagonal entries may be reordered as long as the columns of $X$ are reordered with them. Any valid pair $(X,D)$ is a correct answer.

**Powers become trivial.** If $A=XDX^{-1}$, then

\[
A^k=(XDX^{-1})^k=XD^kX^{-1},
\]

with $D^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$. Computing $A^k$ reduces to taking the $k$-th power of $n$ scalars. Likewise $A^{-1}=XD^{-1}X^{-1}$ (provided $\lambda_i\ne0$), $\det A=\prod\lambda_i$, and $\operatorname{tr}A=\sum\lambda_i$ are all visible at a glance.

## Example

Take

\[
A=\begin{bmatrix}3&1\\ 0&2\end{bmatrix}.
\]

The previous page found eigenvalues $3,2$ with eigenvectors $(1,0)^T$ and $(1,-1)^T$. They are distinct, so $A$ is diagonalizable:

\[
X=\begin{bmatrix}1&1\\ 0&-1\end{bmatrix},\qquad D=\begin{bmatrix}3&0\\ 0&2\end{bmatrix},\qquad X^{-1}=\begin{bmatrix}1&1\\ 0&-1\end{bmatrix},
\]

where $X^{-1}=X$ because $X^2=I$. Check $XDX^{-1}$:

\[
XD=\begin{bmatrix}3&2\\ 0&-2\end{bmatrix},\qquad XDX^{-1}=\begin{bmatrix}3&2\\ 0&-2\end{bmatrix}\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}=\begin{bmatrix}3&1\\ 0&2\end{bmatrix},
\]

which is $A$. Hence

\[
A^5=XD^5X^{-1}=\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}\begin{bmatrix}243&0\\ 0&32\end{bmatrix}\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}=\begin{bmatrix}243&211\\ 0&32\end{bmatrix},
\]

with no need for five matrix multiplications.

Now the standard non-diagonalizable example:

\[
B=\begin{bmatrix}1&1\\ 0&1\end{bmatrix}.
\]

The only eigenvalue is $\lambda=1$ (algebraic multiplicity $2$), while $\operatorname{Null}(B-I)=\operatorname{span}\{(1,0)^T\}$ is one-dimensional, so the geometric multiplicity is $1$. If $B$ were diagonalizable, then $B=XDX^{-1}$ with $D=I$ (the only possible diagonal entries), giving $B=XIX^{-1}=I$, a contradiction. So $B$ is defective.

## Related

- [Eigenvalues, Eigenvectors, and the Characteristic Equation](eigenvalues-and-characteristic-equation.md)
- [Eigenvalue Properties, Trace, and Determinant](eigenvalue-properties.md)
- [Schur's Theorem and the Spectral Theorem](schur-and-spectral-theorem.md)
