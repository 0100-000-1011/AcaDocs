# QR 分解与窄 QR 分解

> 正交性与内积空间 · Gram-Schmidt 与 QR 分解  
> 对应讲义：第 21 章 §2、§3  
> 原始讲义：[第 21 章 PDF](../assets/files/Lecture%20Notes/chapter%2021.pdf)

Gram–Schmidt 的矩阵版本就是 QR 分解。它把 $A$ 拆成一个「正交的」因子和一个「上三角的」因子，而这两者各自都很好用。

## 定义

若 $A\in\mathbb{R}^{n\times n}$ 可写成

\[
A=QR,
\]

其中 $Q\in\mathbb{R}^{n\times n}$ 是正交矩阵，$R\in\mathbb{R}^{n\times n}$ 是上三角矩阵，则称这是 $A$ 的 **QR 分解**。

对长方（「胖」）矩阵 $A\in\mathbb{R}^{m\times n}$（$m>n$），若

\[
A=QR,\qquad Q\in\mathbb{R}^{m\times n},\ R\in\mathbb{R}^{n\times n},
\]

其中 $Q$ 的列构成标准正交集、$R$ 上三角，则称这是**窄 QR 分解**。这样的 $Q$ 称为**半正交矩阵**：$Q^TQ=I_n$，但 $QQ^T\ne I_m$（秩为 $n$，不可能等于 $I_m$）。

## 要点与性质

**从 Gram–Schmidt 读出 QR。** 把 $A$ 的列记作 $a_1,\dots,a_n$，对它跑 Gram–Schmidt 得标准正交列 $q_1,\dots,q_n$。每一步的残差写法反过来用：

\[
a_i=\sum_{j<i}\langle a_i,q_j\rangle q_j+r_i=\sum_{j<i}\langle a_i,q_j\rangle q_j+\lVert r_i\rVert q_i .
\]

于是 $a_i$ 就是 $q_1,\dots,q_i$ 的组合，系数只到第 $i$ 项——这正是「$Q$ 的列乘以 $R$ 的列」的上三角结构：

\[
R_{ji}=\langle a_i,q_j\rangle\ (j<i),\qquad R_{ii}=\lVert r_i\rVert,\qquad R_{ji}=0\ (j>i).
\]

因此 QR 分解与 Gram–Schmidt 是同一件事的两种说法，$R$ 的对角元就是每步残差的长度。这也说明：**只要 $A$ 的列线性无关，QR 分解就存在**；若允许 $R$ 对角元为零，则任意矩阵都有（此时 $Q$ 的列只要求标准正交，不做满秩要求）。

**唯一性要加符号约定。** 若规定 $R$ 的对角元全为正，则分解唯一。否则把 $Q$ 的某一列和 $R$ 的对应行同时变号，等式仍成立。

**与正规方程的关系。** 把 $A=QR$ 代入正规方程 $A^TA\hat x=A^Tb$：

\[
R^TQ^TQR\hat x=R^TQ^Tb\ \Longrightarrow\ R^T R\hat x=R^TQ^Tb\ \Longrightarrow\ R\hat x=Q^Tb .
\]

$R$ 上三角，回代即可。QR 把最小二乘化成一个三角方程组，且不形成 $A^TA$（后者会把条件数平方，是数值上的大忌）。这是 QR 在计算中取代正规方程的原因。

**窄 QR 与最小二乘。** 长方情形下 $Q$ 只有 $n$ 列，$QQ^T$ 是到 $\operatorname{Col}(A)$ 的投影矩阵。于是

\[
\hat x=R^{-1}Q^Tb,\qquad p=QQ^Tb,\qquad b-p=(I-QQ^T)b .
\]

残差与 $\operatorname{Col}(A)$ 正交，这就是最小二乘的正交性条件在 QR 语言下的样子。

**列主元（pivoting）。** 若 $A$ 的列近似相关，$R$ 的对角元可能很小，算法不稳。实际实现会先对列做置换，得到 $AP=QR$，让对角元按绝对值递减。

## 例子

取

\[
A=\begin{bmatrix}1&1\\ 1&0\\ 0&1\end{bmatrix}.
\]

它的列正是前一页 Gram–Schmidt 例子的 $u_1,u_2$，于是

\[
q_1=\frac{1}{\sqrt2}(1,1,0)^T,\qquad q_2=\frac{1}{\sqrt6}(1,-1,2)^T .
\]

$R$ 的元素：$R_{11}=\lVert a_1\rVert=\sqrt2$，$R_{12}=\langle a_2,q_1\rangle=\frac{1}{\sqrt2}$，$R_{22}=\lVert r_2\rVert=\sqrt{\tfrac32}$。所以

\[
A=\begin{bmatrix}\frac{1}{\sqrt2}&\frac{1}{\sqrt6}\\ \frac{1}{\sqrt2}&-\frac{1}{\sqrt6}\\ 0&\frac{2}{\sqrt6}\end{bmatrix}\begin{bmatrix}\sqrt2&\frac{1}{\sqrt2}\\ 0&\sqrt{\frac32}\end{bmatrix}.
\]

验算第 $(2,1)$ 元：$\frac{1}{\sqrt2}\cdot\sqrt2+(-\frac{1}{\sqrt6})\cdot0=1$，正确；第 $(1,2)$ 元：$\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}+\frac{1}{\sqrt6}\cdot\sqrt{\frac32}=\frac12+\frac{1}{2}=1$，正确。这里 $A$ 是 $3\times2$，$Q$ 是 $3\times2$ 半正交，$R$ 是 $2\times2$ 上三角——正是窄 QR 分解。

## 相关

- [Gram–Schmidt 正交化](gram-schmidt.md)
- [正交矩阵](orthogonal-matrices.md)
- [最小二乘与正规方程](least-squares.md)
