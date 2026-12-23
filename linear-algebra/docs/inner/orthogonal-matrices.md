# 正交矩阵

> 正交性与内积空间 · 内积空间与标准正交基  
> 对应讲义：第 20 章 §5  
> 原始讲义：[第 20 章 PDF](../assets/files/Lecture%20Notes/chapter%2020.pdf)

正交矩阵是把标准正交基按列堆起来得到的方阵。它等价于「保持内积」的矩阵，因此代表旋转与反射。

## 定义

若 $\{u_1,\dots,u_n\}$ 是 $\mathbb{R}^n$ 的标准正交基，令

\[
Q=[\,u_1\ \cdots\ u_n\,]\in\mathbb{R}^{n\times n},
\]

则称 $Q$ 为**正交矩阵**。

注意「正交矩阵」这个名字略有误导：矩阵的列彼此正交，矩阵本身并不是「正交于某物」。

## 要点与性质

**判据：$Q^{-1}=Q^T$。** 由定义，$Q^TQ$ 的第 $(i,j)$ 元是 $\langle u_i,u_j\rangle=\delta_{ij}$，故

\[
Q^TQ=I ,
\]

即 $Q^{-1}=Q^T$。反过来，若 $Q^TQ=I$，则各列标准正交，是 $\mathbb{R}^n$ 的基，所以 $Q$ 正交。这条判据把正交性变成一个只需一次矩阵乘法的检验。

**从 $Q^TQ=I$ 到 $QQ^T=I$。** 方阵左逆即右逆，所以正交矩阵的**行**也标准正交。这一点常被忽略：$Q$ 正交等价于 $Q^T$ 正交。

**保持内积。** 对任意 $x,y$：

\[
\langle Qx,Qy\rangle=(Qx)^T(Qy)=x^TQ^TQy=x^Ty=\langle x,y\rangle .
\]

特别地取 $x=y$ 得 $\lVert Qx\rVert=\lVert x\rVert$：长度不变。几何上，正交变换就是刚体运动——旋转、反射，以及它们的复合。

**保持夹角，因此保持正交补、投影与最小二乘的几何。** 因为内积不变，$x\perp y\iff Qx\perp Qy$，正交补映射到正交补。这也是为什么 QR 分解中的 $Q$ 能让最小二乘问题「不改变残差长度」。

**行列式为 $\pm1$。** 由 $Q^TQ=I$ 取行列式：$(\det Q)^2=1$，故 $\det Q=\pm1$。$\det Q=1$ 对应旋转（保持定向），$\det Q=-1$ 对应含反射的变换（翻转定向）。

**行列标准正交带来方便的坐标公式。** 若 $Q$ 的列为标准正交基，则 $[x]_Q=Q^Tx$，无需解方程。

## 例子

\[
Q=\frac{1}{\sqrt2}\begin{bmatrix}1&-1\\ 1&1\end{bmatrix}
\]

是 $2\times2$ 的旋转 $45^\circ$。检验：

\[
Q^TQ=\frac12\begin{bmatrix}1&1\\ -1&1\end{bmatrix}\begin{bmatrix}1&-1\\ 1&1\end{bmatrix}=\frac12\begin{bmatrix}2&0\\ 0&2\end{bmatrix}=I .
\]

$\det Q=\frac12(1\cdot1-(-1)\cdot1)=1$，确实是旋转。作用在 $x=(1,0)^T$ 上得 $Qx=\frac{1}{\sqrt2}(1,1)^T$，长度仍为 $1$，方向转了 $45^\circ$。

再看

\[
P=\begin{bmatrix}1&0\\ 0&-1\end{bmatrix},
\]

列 $(1,0)^T,(0,-1)^T$ 标准正交，$\det P=-1$，它关于 $x$ 轴作反射。两个例子说明 $|\det Q|=1$ 还不够刻画「旋转」：符号才区分旋转与反射。

## 相关

- [正交集、标准正交集与标准正交基](orthonormal-sets-and-bases.md)
- [Gram–Schmidt 正交化](gram-schmidt.md)
- [QR 分解与窄 QR 分解](qr-decomposition.md)
