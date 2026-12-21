# Tutorial 8

> Original files：[Questions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial8_Questions.pdf) · [Solutions](../../assets/files/Tutorial%20Slides/MAT2040_Tutorial8_Answers.pdf)

## Problems

### Question 1

Using the properties of determinants and without expanding, prove that:

**(a)**

\[
\begin{vmatrix}
a-b & b-c & c-a\\
b-c & c-a & a-b\\
c-a & a-b & b-c
\end{vmatrix}=0,
\]

**(b)**

\[
\begin{vmatrix}
1 & bc & a(b+c)\\
1 & ca & b(c+a)\\
1 & ab & c(a+b)
\end{vmatrix}=0
\]

**(c)**

\[
\begin{vmatrix}
b+c & q+r & y+z\\
c+a & r+p & z+x\\
a+b & p+q & x+y
\end{vmatrix}
=2\begin{vmatrix}
a & p & x\\
b & q & y\\
c & r & z
\end{vmatrix},
\]

**(d)**

\[
\begin{vmatrix}
0 & a & -b\\
-a & 0 & -c\\
b & c & 0
\end{vmatrix}=0
\]

### Question 2

Let $a,b,c,d\in\mathbb{R}$ and

\[
A=\begin{bmatrix}
1 & 1 & 1 & 1\\
a & b & c & d\\
a^2 & b^2 & c^2 & d^2\\
a^3 & b^3 & c^3 & d^3
\end{bmatrix}.
\]

Show that

\[
\det(A)=(d-a)(c-a)(b-a)(d-b)(c-b)(d-c).
\]

### Question 3

Let $A$ and $B$ be $n\times n$ matrices. Prove that if $A$ is invertible, then

\[
\det(A^{-1}BA)=\det(B).
\]

### Question 4

Let $a,b,c$ be real numbers with $a\ne b$. Given the $3\times 3$ matrix $M$ and its determinant:

\[
\det(M)=\begin{vmatrix}
a & b & c\\
b & c & a\\
c & a & b
\end{vmatrix}=0,
\]

where $a,b,c$ are not all zero. Using the properties of determinants, prove that $a+b+c=0$.

## Solutions

### Question 1

**(a)** Operate $C_1\to C_1+C_2+C_3$:

\[
\begin{aligned}
\begin{vmatrix}
a-b & b-c & c-a\\
b-c & c-a & a-b\\
c-a & a-b & b-c
\end{vmatrix}
&=\begin{vmatrix}
a-b+b-c+c-a & b-c & c-a\\
b-c+c-a+a-b & c-a & a-b\\
c-a+a-b+b-c & a-b & b-c
\end{vmatrix}\\[2pt]
&=\begin{vmatrix}
0 & b-c & c-a\\
0 & c-a & a-b\\
0 & a-b & b-c
\end{vmatrix}=0,
\end{aligned}
\]

since all entries of one column are $0$.

**(b)**

\[
\begin{aligned}
\begin{vmatrix}
1 & bc & a(b+c)\\
1 & ca & b(c+a)\\
1 & ab & c(a+b)
\end{vmatrix}
&=\begin{vmatrix}
1 & bc & ab+ac\\
1 & ca & bc+ba\\
1 & ab & ca+cb
\end{vmatrix}
\xrightarrow{C_3\to C_3+C_2}
\begin{vmatrix}
1 & bc & ab+bc+ac\\
1 & ca & ab+bc+ac\\
1 & ab & ab+bc+ac
\end{vmatrix}\\[2pt]
&=(ab+bc+ac)\begin{vmatrix}
1 & bc & 1\\
1 & ca & 1\\
1 & ab & 1
\end{vmatrix}
=(ab+bc+ac)\cdot 0=0,
\end{aligned}
\]

since $C_1$ and $C_3$ are identical.

**(c)**

\[
\begin{aligned}
\text{L.H.S}
&\xrightarrow{R_1\to R_1+R_2+R_3}
\begin{vmatrix}
2(a+b+c) & 2(p+q+r) & 2(x+y+z)\\
c+a & r+p & z+x\\
a+b & p+q & x+y
\end{vmatrix}\\[2pt]
&=2\begin{vmatrix}
a+b+c & p+q+r & x+y+z\\
c+a & r+p & z+x\\
a+b & p+q & x+y
\end{vmatrix}\\[2pt]
&\xrightarrow{\substack{R_1\to R_1-R_2\\ R_3\to R_3-R_1\\ R_2\to R_2-R_3}}
2\begin{vmatrix}
b & q & y\\
c & r & z\\
a & p & x
\end{vmatrix}
\xrightarrow{\substack{R_2\leftrightarrow R_3\\ R_1\leftrightarrow R_2}}
\text{R.H.S.}
\end{aligned}
\]

The three row operations on the last arrow are carried out successively in the order listed: $R_1\to R_1-R_2$ gives $(b,q,y)$, then $R_3\to R_3-R_1$ gives $(a,p,x)$, and finally $R_2\to R_2-R_3$ gives $(c,r,z)$. The two interchanges then give $2\begin{vmatrix}a&p&x\\b&q&y\\c&r&z\end{vmatrix}$: first $R_2\leftrightarrow R_3$, then $R_1\leftrightarrow R_2$.

**(d)** Let

\[
\Delta=\begin{vmatrix}
0 & a & -b\\
-a & 0 & -c\\
b & c & 0
\end{vmatrix}.
\]

Taking $(-1)$ common from each row, we have

\[
\Delta=(-1)^3\begin{vmatrix}
0 & -a & b\\
a & 0 & c\\
-b & -c & 0
\end{vmatrix}.
\]

Taking the transpose of the determinant on the R.H.S. ($\lvert A\rvert=\lvert A^{\mathsf{T}}\rvert$),

\[
\Delta=-\begin{vmatrix}
0 & a & -b\\
-a & 0 & -c\\
b & c & 0
\end{vmatrix}
\qquad\bigl(\text{since }(-1)^3=-1\bigr),
\]

so $\Delta=-\Delta$, hence $\Delta=0$. (We can also do this by taking $-1$ common from each column.)

### Question 2

Operate $-aR_3+R_4$, $-aR_2+R_3$, $-aR_1+R_2$ successively and expand along the first column, we get

\[
\det(A)=\begin{vmatrix}
1 & 1 & 1 & 1\\
0 & b-a & c-a & d-a\\
0 & b(b-a) & c(c-a) & d(d-a)\\
0 & b^2(b-a) & c^2(c-a) & d^2(d-a)
\end{vmatrix}
=(b-a)(c-a)(d-a)\begin{vmatrix}
1 & 1 & 1\\
b & c & d\\
b^2 & c^2 & d^2
\end{vmatrix}.
\]

Operate $-bR_2+R_3$, $-bR_1+R_2$ and expand along the first column, we get

\[
\begin{aligned}
\begin{vmatrix}
1 & 1 & 1\\
b & c & d\\
b^2 & c^2 & d^2
\end{vmatrix}
&=\begin{vmatrix}
1 & 1 & 1\\
0 & c-b & d-b\\
0 & c(c-b) & d(d-b)
\end{vmatrix}\\[2pt]
&=(c-b)(d-b)\begin{vmatrix}
1 & 1\\
c & d
\end{vmatrix}
=(c-b)(d-b)(d-c).
\end{aligned}
\]

Thus

\[
\det(A)=(d-a)(c-a)(b-a)(d-b)(c-b)(d-c).
\]

### Question 3

Since the determinant of a product of matrices equals the product of their determinants, we have

\[
\det(A^{-1}BA)=\det(A^{-1})\det(B)\det(A).
\]

Because $A$ is invertible, $\det(A)\ne 0$. Moreover, we have

\[
\begin{aligned}
A^{-1}A&=I\\
&\Rightarrow\ \det(A^{-1}A)=\det(A^{-1})\det(A)=\det(I)=1\\
&\Rightarrow\ \det(A^{-1})=\frac{1}{\det(A)}.
\end{aligned}
\]

Substituting this into the previous expression gives

\[
\det(A^{-1}BA)=\frac{1}{\det(A)}\det(B)\det(A)=\det(B).
\]

### Question 4

Add the 2nd and 3rd columns to the 1st column ($C_1\to C_1+C_2+C_3$) and extract the common factor:

\[
\det(M)=\begin{vmatrix}
a+b+c & b & c\\
a+b+c & c & a\\
a+b+c & a & b
\end{vmatrix}
=(a+b+c)\begin{vmatrix}
1 & b & c\\
1 & c & a\\
1 & a & b
\end{vmatrix}.
\]

Operate $-R_1+R_2$ and $-R_1+R_3$, then expand along the first column:

\[
\det(M)=(a+b+c)\begin{vmatrix}
1 & b & c\\
0 & c-b & a-c\\
0 & a-b & b-c
\end{vmatrix}
=(a+b+c)\begin{vmatrix}
c-b & a-c\\
a-b & b-c
\end{vmatrix}.
\]

Expand and factorize the $2\times 2$ determinant:

\[
\begin{aligned}
\det(M)&=(a+b+c)\bigl[(c-b)(b-c)-(a-c)(a-b)\bigr]\\
&=(a+b+c)\bigl[-(b-c)^2-(a^2-ab-ac+bc)\bigr]\\
&=(a+b+c)\bigl(-a^2-b^2-c^2+ab+bc+ca\bigr)\\
&=-\frac{1}{2}(a+b+c)\bigl[(a-b)^2+(b-c)^2+(c-a)^2\bigr].
\end{aligned}
\]

Since $\det(M)=0$ and $a\ne b$, we have $(a-b)^2+(b-c)^2+(c-a)^2>0$. Therefore,

\[
a+b+c=0.
\]
