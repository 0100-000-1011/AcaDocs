# 可对角化条件与特征向量基

> 特征值与二次型 · 对角化与谱定理  
> 对应讲义：第 23 章 §1  
> 原始讲义：[第 23 章 PDF](../assets/files/Lecture%20Notes/chapter%2023.pdf)

对角化的问题是：能不能换一组基，让 $A$ 变成对角矩阵？如果行，这是最好的情形——$A$ 的作用变成在各坐标轴上分别拉伸，幂、逆、指数全部随手可得。

## 定义

若 $A\in\mathbb{R}^{n\times n}$ 可以写成

\[
A=XDX^{-1},
\]

其中 $X$ 非奇异、$D$ 为对角矩阵，则称 $A$ **可对角化**；否则称 $A$ 为**亏损矩阵**（defective）。

注意这个式子等价于说 $A$ 相似于对角矩阵。$X$ 的列就是特征向量，$D$ 的对角元就是对应的特征值——这正是下面判据的来源。

## 要点与性质

**判据：有 $n$ 个线性无关的特征向量。** $A=XDX^{-1}$ $\iff$ $A$ 有 $n$ 个线性无关的特征向量。

把 $A=XDX^{-1}$ 右乘 $X$ 得 $AX=XD$。设 $X=[x_1\ \cdots\ x_n]$、$D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$，比较两边第 $j$ 列：

\[
Ax_j=\lambda_jx_j .
\]

而 $X$ 非奇异意味着 $x_1,\dots,x_n$ 线性无关。反之若已有 $n$ 个线性无关的特征向量，以它们为列构造 $X$，上式对每列成立，于是 $AX=XD$ 且 $X$ 可逆，得 $A=XDX^{-1}$。两个方向都是逐列比较，没有额外内容。

**互异特征值是充分条件。** 若 $n$ 个特征值互不相同，对应的 $n$ 个特征向量线性无关（互异特征值定理），因此 $A$ 可对角化。这是最省事的判别法：不用解特征空间，只看特征值有没有重复。

**反过来不成立。** 特征值有重复时仍可能可对角化，只要特征空间足够大。例如 $A=I$：$p_A(\lambda)=(1-\lambda)^n$，只有一个特征值且重数为 $n$，但 $I=III^{-1}$ 已经是对角的。判据的关键从来不是特征值互异，而是**特征向量够不够**；用几何重数说，就是每个 $\lambda$ 的几何重数必须等于代数重数。

**对角化不唯一。** 特征向量的选取可以差一个标量倍数、可以换基，$D$ 中特征值的排列也可以换（同时重排 $X$ 的列）。所以「求 $X,D$」的答案本来就不唯一，只要满足等式即可。

**好处：幂变得平凡。** 若 $A=XDX^{-1}$，则

\[
A^k=(XDX^{-1})^k=XD^kX^{-1},
\]

而 $D^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$。于是求 $A^k$ 归结为求两个数的 $k$ 次幂。同理 $A^{-1}=XD^{-1}X^{-1}$（要求 $\lambda_i\ne0$），$\det A=\prod\lambda_i$，$\operatorname{tr}A=\sum\lambda_i$ 也都一眼可见。

## 例子

取

\[
A=\begin{bmatrix}3&1\\ 0&2\end{bmatrix}.
\]

上一页已算出特征值 $3,2$ 与特征向量 $(1,0)^T$、$(1,-1)^T$。互异，故可对角化：

\[
X=\begin{bmatrix}1&1\\ 0&-1\end{bmatrix},\qquad D=\begin{bmatrix}3&0\\ 0&2\end{bmatrix},\qquad X^{-1}=\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}
\]

（这里 $X^{-1}=X$，因为 $X^2=I$）。验算 $XDX^{-1}$：

\[
XD=\begin{bmatrix}3&2\\ 0&-2\end{bmatrix},\qquad XDX^{-1}=\begin{bmatrix}3&2\\ 0&-2\end{bmatrix}\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}=\begin{bmatrix}3&1\\ 0&2\end{bmatrix},
\]

回到 $A$。于是

\[
A^5=XD^5X^{-1}=\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}\begin{bmatrix}243&0\\ 0&32\end{bmatrix}\begin{bmatrix}1&1\\ 0&-1\end{bmatrix}=\begin{bmatrix}243&211\\ 0&32\end{bmatrix},
\]

不用做五次矩阵乘法。

再看不可对角化的典型例子：

\[
B=\begin{bmatrix}1&1\\ 0&1\end{bmatrix}.
\]

特征值只有 $\lambda=1$（代数重数 $2$），而 $\operatorname{Null}(B-I)=\operatorname{span}\{(1,0)^T\}$ 只有一维，几何重数 $1$。若 $B$ 可对角化，则 $B=XDX^{-1}$ 且 $D=I$（对角元只能是 $1$），于是 $B=XIX^{-1}=I$，矛盾。所以 $B$ 是亏损矩阵。

## 相关

- [特征值、特征向量与特征方程](eigenvalues-and-characteristic-equation.md)
- [特征值的运算性质、迹与行列式](eigenvalue-properties.md)
- [Schur 定理与谱定理](schur-and-spectral-theorem.md)
