# Eigenvalue Properties, Trace, and Determinant

> Eigenvalues and Quadratic Forms · Eigenvalues and Eigenvectors  
> Lecture notes: Chapter 22 §3, §4  
> Original PDFs: [Chapter 22 PDF](../assets/files/Lecture%20Notes/chapter%2022.pdf)

Eigenvalues turn matrix multiplication into multiplication by a number, so almost every operation on $A$ translates into an operation on $\lambda$. This page collects the useful translations, plus two conserved quantities that make verification cheap.

## Definitions

Let $A\in\mathbb{R}^{n\times n}$.

- The **trace** of $A$ is the sum of its diagonal entries: $\operatorname{tr}(A)=\sum_{i=1}^n a_{ii}$.
- Denote the $n$ roots of $p_A(\lambda)$, counted with algebraic multiplicity, by $\lambda_1,\dots,\lambda_n$; these are all the eigenvalues of $A$.

## Key Points and Properties

**Powers: $A^kx=\lambda^k x$.** Left-multiply $Ax=\lambda x$ by $A$ repeatedly; the identity holds for every $k=1,2,3,\dots$. Hence the eigenvalues of $A^k$ are $\lambda^k$ with the same eigenvectors. This explosive growth is the starting point for analysing difference equations and the convergence of Markov chains.

**Scaling and polynomials.** $\alpha x$ is still an eigenvector for $\lambda$, and $\alpha A$ has eigenvalue $\alpha\lambda$. More generally, for any polynomial $q$, the matrix $q(A)$ has eigenvalues $q(\lambda)$ with the same eigenvectors, because $q(A)x=q(\lambda)x$ holds term by term.

**Inverse: $1/\lambda$.** Let $A$ be nonsingular with $Ax=\lambda x$. If $\lambda=0$ then $Ax=0$ has a nonzero solution, contradicting invertibility, so $\lambda\ne0$. Then

\[
A^{-1}x=\frac{1}{\lambda}x,
\]

so $A^{-1}$ has eigenvalues $1/\lambda$ with the same eigenvectors. Equivalently, "$0$ is an eigenvalue $\iff$ $A$ is singular" — two ways of saying one thing.

**Transpose: same eigenvalues.** $\det(A^T-\lambda I)=\det((A-\lambda I)^T)=\det(A-\lambda I)$, so $p_{A^T}=p_A$ and the eigenvalues agree including multiplicities. But the **eigenvectors generally change**, which is a standard source of errors.

**Similarity: same characteristic polynomial.** If $B=S^{-1}AS$, then

\[
p_B(\lambda)=\det(S^{-1}AS-\lambda I)=\det\big(S^{-1}(A-\lambda I)S\big)=\det(S^{-1})\det(A-\lambda I)\det(S)=\det(A-\lambda I)=p_A(\lambda).
\]

Similar matrices therefore share eigenvalues, trace, and determinant. The converse fails: equal characteristic polynomials do not imply similarity.

**Eigenvectors for distinct eigenvalues are independent.** If $x_1,\dots,x_k$ correspond to pairwise distinct $\lambda_1,\dots,\lambda_k$, they are linearly independent. Induct: from $\sum\alpha_ix_i=0$, left-multiply by $(A-\lambda_kI)$ to kill the last term, obtaining $\sum_{i<k}\alpha_i(\lambda_i-\lambda_k)x_i=0$; the induction hypothesis gives $\alpha_i=0$ for $i<k$, and then $\alpha_k=0$ as well. This theorem is the sufficient condition for diagonalizability.

**Sums and products: $\sum\lambda_i=\operatorname{tr}(A)$ and $\prod\lambda_i=\det(A)$.** Compare the coefficients of $\lambda^{n-1}$ and the constant term in the expansion of $p_A(\lambda)=\det(A-\lambda I)$. These are the two most practical checks available: verify them right after computing eigenvalues and a large share of arithmetic slips disappear.

## Example

Take

\[
A=\begin{bmatrix}4&1\\ 2&3\end{bmatrix}.
\]

Then $p_A(\lambda)=\lambda^2-7\lambda+10$, with roots $\lambda_1=5$ and $\lambda_2=2$. Check: $5+2=7=\operatorname{tr}A$ and $5\cdot2=10=\det A=12-2$.

Consequently $A^{-1}$ has eigenvalues $1/5$ and $1/2$; $A^3$ has $125$ and $8$; and $A^2-3A+2I$ has $25-15+2=12$ and $4-6+2=0$. The second value is worth pausing over: $\lambda=2$ makes that polynomial vanish, so $A^2-3A+2I$ must be singular.

Now the transpose trap. $A^T=\begin{bmatrix}4&2\\ 1&3\end{bmatrix}$ still has eigenvalues $5$ and $2$, but the eigenvector of $A$ for $\lambda=5$ is $(1,1)^T$ while that of $A^T$ is $(2,1)^T$ — different.

## Related

- [Eigenvalues, Eigenvectors, and the Characteristic Equation](eigenvalues-and-characteristic-equation.md)
- [Diagonalizability and Eigenvector Bases](diagonalization.md)
- [Similarity and Matrix Representation](../lt/similarity.md)
