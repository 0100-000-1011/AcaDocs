# Solution Sets and Homogeneous Systems

> Linear Systems and Matrices · Linear Systems and Gaussian Elimination  
> Lecture notes: Chapter 2 §3, §4, §5  
> Original PDFs: [Chapter 2 PDF](../assets/files/Lecture%20Notes/chapter%202.pdf)

Once the augmented matrix has been reduced to RREF, it is immediate whether the system has no solution, a unique solution, or infinitely many. This page covers the split into basic and free variables, the consistency criterion, and the structure of the solution set of a homogeneous system—results that bridge to null spaces and rank.

## Definitions

Let the augmented matrix $\tilde{A}$ be in RREF. An unknown $x_i$ whose column contains a pivot is a **basic (dependent) variable**; every other unknown is a **free variable**.

A system $Ax=b$ is **consistent** if it has at least one solution and **inconsistent** if it has none.

When $b=\begin{bmatrix}0\\ \vdots\\ 0\end{bmatrix}$, the system $Ax=b$ is **homogeneous**; otherwise it is **nonhomogeneous**.

## Key Points and Properties

- **Counting variables**: by the lecture result, if $A$ is $m\times n$ then (number of basic variables) + (number of free variables) $=n$, and the number of basic variables equals the number of pivots of $\tilde{A}$.
- **Consistency criterion**: let $\tilde{A}'$ be the RREF of $\tilde{A}=[A\mid b]$. Then $Ax=b$ is inconsistent if and only if $\tilde{A}'$ has a pivot in its last column (a contradictory row $\begin{bmatrix}0&\cdots&0&\ast\end{bmatrix}$ with $\ast\ne0$).
- **Number of solutions**: if $Ax=b$ is consistent, it has a unique solution when there are no free variables, and infinitely many when at least one free variable exists.
- **A homogeneous system is always consistent**: $Ax=0$ always has the zero solution $x=0$.
- **Fat matrices**: if $A$ is fat ($m<n$), then $Ax=0$ has infinitely many solutions—there are more unknowns than equations, so a free variable must exist.

## Examples

Consider the homogeneous system

\[
\begin{cases}
x_1+x_2-x_3=0\\
2x_1+x_2\quad\;\;=0
\end{cases}
\]

with augmented matrix

\[
\begin{bmatrix}1&1&-1&0\\2&1&0&0\end{bmatrix}
\xrightarrow{E_2\to E_2-2E_1}
\begin{bmatrix}1&1&-1&0\\0&-1&2&0\end{bmatrix}.
\]

Reducing further to RREF gives $\begin{bmatrix}1&0&1&0\\0&1&-2&0\end{bmatrix}$. The pivots are in columns 1 and 2, so $x_1,x_2$ are basic and $x_3$ is free. Setting $x_3=t$ yields

\[
x_1=-t,\qquad x_2=2t,
\]

so the solution set is $\{t(-1,2,1)^T:t\in\mathbb{R}\}$—infinitely many solutions forming a line through the origin.

## Related

- [Linear Systems and Matrix Representation](linear-systems.md)
- [Gaussian Elimination, REF and RREF](gaussian-elimination.md)
- [Equivalent Characterizations of Invertibility](nonsingular-equivalences.md)
