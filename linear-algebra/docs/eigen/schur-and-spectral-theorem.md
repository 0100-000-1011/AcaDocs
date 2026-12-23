# Schur 分解与对称矩阵谱定理

> 特征值与二次型 · 对角化与谱定理  
> 对应讲义：第 23 章 §2、§3  
> 原始讲义：[第 23 章 PDF](../assets/files/Lecture%20Notes/chapter%2023.pdf)

不是每个矩阵都可对角化。Schur 定理退一步：实方阵总可以被正交矩阵化成上三角；而对称矩阵可以走得更远——它能被正交对角化。

## 定义

对任意 $A\in\mathbb{R}^{n\times n}$，存在正交矩阵 $Q$ 与上三角矩阵 $R$ 使

\[
A=QRQ^T .
\]

这叫 $A$ 的 **Schur 分解**（实 Schur 形式）。

若 $A$ 还是**对称矩阵**（$A^T=A$），则存在正交矩阵 $Q$ 与对角矩阵 $D$ 使

\[
A=QDQ^T .
\]

这叫 $A$ 的**正交对角化**，也就是对称矩阵的**谱定理**。注意 $Q^{-1}=Q^T$：与一般对角化 $A=XDX^{-1}$ 相比，这里要求相似变换矩阵本身是正交的。

## 要点与性质

**Schur 的证明思路是归纳加正交相似。** 取 $A$ 的一个单位特征向量 $q_1$，补成标准正交基，组成正交矩阵 $Q_1=[q_1\ \cdots\ q_n]$。于是 $Q_1^TAQ_1$ 的第一列是 $Q_1^T(\lambda_1q_1)=\lambda_1Q_1^Tq_1=(\lambda_1,0,\dots,0)^T$，形状为

\[
Q_1^TAQ_1=\begin{bmatrix}\lambda_1&*\\ 0&A_1\end{bmatrix}.
\]

对右下角的 $A_1$ 递归，就得到上三角。关键在于 $Q_1$ 正交，所以 $A$ 与 $Q_1^TAQ_1$ 相似，特征值不变；逐层剥下去，$R$ 的对角元正是全部特征值。

**对称情形需要多一条事实：对称矩阵的特征值都是实数。** 若 $Ax=\lambda x$，则 $\lambda x^Tx=x^TAx$。而 $x^TAx$ 是实数（$A$ 实对称时 $x^TAx=(x^TAx)^T=x^TA^Tx$），$x^Tx>0$，故 $\lambda$ 为实数。这一点不可省：Schur 形式的 $R$ 一般有复对角元，而实对称矩阵的 $R$ 实为对角。

**对称矩阵的不同特征值的特征向量自动正交。** 设 $Ax=\lambda x$、$Ay=\mu y$，$\lambda\ne\mu$。则

\[
\lambda\, x^Ty=(Ax)^Ty=x^TA^Ty=x^TAy=\mu\, x^Ty,
\]

故 $(\lambda-\mu)x^Ty=0$，因 $\lambda\ne\mu$ 得 $x^Ty=0$。这里 $A^T=A$ 是决定性的。所以对称矩阵的特征子空间两两正交，只需在每个子空间内部再做 Gram–Schmidt 即可整体标准正交化。

**求 $A=QDQ^T$ 的三步。** ① 求全部特征值 $\lambda_1,\dots,\lambda_n$（必为实数）；② 每个特征值求特征空间的一组基，正交化并单位化，得到 $\mathbb{R}^n$ 的标准正交特征向量基 $\{w_1,\dots,w_n\}$；③ 令 $Q=[w_1\ \cdots\ w_n]$、$D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。由对称性，「正交化」这一步只在重特征值内部需要做。

**正交对角化的意义。** $A=QDQ^T$ 意味着存在一组标准正交的主轴，沿这些轴 $A$ 只是拉伸 $\lambda_i$ 倍。这正是二次型化简、主轴定理、以及主成分分析（PCA）的数学内容。

## 例子

取

\[
A=\begin{bmatrix}2&1\\ 1&2\end{bmatrix},
\]

对称。$p_A(\lambda)=(2-\lambda)^2-1=\lambda^2-4\lambda+3$，根为 $3,1$。

对 $\lambda=3$：$A-3I=\begin{bmatrix}-1&1\\ 1&-1\end{bmatrix}$，得特征向量 $(1,1)^T$，单位化 $w_1=\frac{1}{\sqrt2}(1,1)^T$。

对 $\lambda=1$：$A-I=\begin{bmatrix}1&1\\ 1&1\end{bmatrix}$，得 $(1,-1)^T$，$w_2=\frac{1}{\sqrt2}(1,-1)^T$。

两个特征向量本来正交（对称矩阵的性质），单位化后即标准正交。于是

\[
Q=\frac{1}{\sqrt2}\begin{bmatrix}1&1\\ 1&-1\end{bmatrix},\qquad D=\begin{bmatrix}3&0\\ 0&1\end{bmatrix}.
\]

验算：$QDQ^T=\frac12\begin{bmatrix}1&1\\ 1&-1\end{bmatrix}\begin{bmatrix}3&0\\ 0&1\end{bmatrix}\begin{bmatrix}1&1\\ 1&-1\end{bmatrix}=\frac12\begin{bmatrix}3&1\\ 1&3\end{bmatrix}\begin{bmatrix}1&1\\ 1&-1\end{bmatrix}=\frac12\begin{bmatrix}4&2\\ 2&4\end{bmatrix}=\begin{bmatrix}2&1\\ 1&2\end{bmatrix}$，回到 $A$。

顺便 $Q$ 是正交矩阵（$\det Q=-1$，含反射），$A^k=QD^kQ^T$ 也立刻可得。若 $A$ 不对称，例如 $\begin{bmatrix}2&1\\ 0&2\end{bmatrix}$，特征值 $2,2$ 只能给出一个特征方向，连对角化都做不到——对称性是这里不可或缺的假设。

## 相关

- [可对角化条件与特征向量基](diagonalization.md)
- [二次型及其对称矩阵](quadratic-forms.md)
- [正定矩阵与主子矩阵判别](positive-definite-matrices.md)
