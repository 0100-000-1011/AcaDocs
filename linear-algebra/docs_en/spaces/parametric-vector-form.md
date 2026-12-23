# Parametric Vector Form

> Vector Spaces · Vectors, Linear Combinations, and Solution Structure  
> Lecture notes: Chapter 7 §2  
> Original PDFs: [Chapter 7 PDF](../assets/files/Lecture%20Notes/chapter%207.pdf)

A linear system often has infinitely many solutions. How can we write them all down at once? Parametric vector form gives a uniform notation: it uses the free variables as parameters and describes the whole solution set as one particular solution plus the homogeneous solution space. This exposes the geometric structure of the solution set and prepares the ground for null spaces and column spaces.

## Definitions

Let $x$ solve $Ax=b$. We say $x$ is in **parametric vector form** if

\[
x=\sum_i x_i p_i + q,
\]

where the $x_i$ range over the free variables and $p_i$ and $q$ are constant vectors. The parameters are precisely the free variables, $q$ is a definite solution, and $\sum_i x_i p_i$ describes all variation of the homogeneous part (§ 7.2).

Two cautions apply. First, $q$ in this expression must genuinely be a solution. Second, the representation is generally not unique: different parameterizations can describe the same solution set.

## Key Points and Properties

The central theorem links inhomogeneous and homogeneous solution sets. If $\tilde{x}$ is a **particular solution** of $Ax=b$ and $\{x=\sum_i x_i p_i\}$ is the solution set of $Ax=0$, then

\[
\left\{x=\tilde{x}+\sum_i x_i p_i\right\}
\]

is exactly the solution set of $Ax=b$ (§ 7.2).

In short, the inhomogeneous solution set equals one particular solution plus the homogeneous solution set. This explains why a solution set is either empty or affine: its shape is governed entirely by the homogeneous part, while the particular solution merely shifts it. When $Ax=0$ has only the zero solution, the set collapses to the single point $\tilde{x}$.

## Examples

Solve

\[
x_1+2x_2+3x_3=6.
\]

Row-reducing to RREF leaves $x_2$ and $x_3$ free, with pivot variable $x_1=6-2x_2-3x_3$. Hence

\[
x=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=\begin{bmatrix}6\\0\\0\end{bmatrix}+x_2\begin{bmatrix}-2\\1\\0\end{bmatrix}+x_3\begin{bmatrix}-3\\0\\1\end{bmatrix}.
\]

Here $\tilde{x}=\begin{bmatrix}6\\0\\0\end{bmatrix}$ is a particular solution, and the two direction vectors $\begin{bmatrix}-2\\1\\0\end{bmatrix}$ and $\begin{bmatrix}-3\\0\\1\end{bmatrix}$ span the homogeneous solution space. Choosing $x_2=1,x_3=0$ yields another solution $\begin{bmatrix}4\\1\\0\end{bmatrix}$; it satisfies the equation, and its difference from $\tilde{x}$ lies in the homogeneous space.

## Related

- [Null Space, Column Space, and Finding Bases](nullspace-and-columnspace.md)
- [Vector Space Axioms and Function Spaces](vector-space-axioms.md)
- [Rank-Nullity Theorem](rank-nullity.md)
