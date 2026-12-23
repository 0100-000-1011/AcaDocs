# 最小二乘与正规方程

> 正交性与内积空间 · 最小二乘  
> 对应讲义：第 19 章 §2  
> 原始讲义：[第 19 章 PDF](../assets/files/Lecture%20Notes/chapter%2019.pdf)

$Ax=b$ 未必有解。最小二乘处理的是「无解时怎么办」：找一个 $x$，让 $b-Ax$ 尽量小。它的解由一条极简的方程给出——正规方程 $A^TAx=A^Tb$。

## 定义

对 $Ax=b$，用近似解 $\hat x$ 代入后，

\[
r(\hat x)=b-A\hat x
\]

称为**残差**（residual）。使 $\lVert r(\hat x)\rVert$ 取最小的 $\hat x$ 称为**最小二乘解**（LS solution）。

## 要点与性质

**正交条件等价于最小。** 若 $x^*$ 满足

\[
r(x^*)\perp \operatorname{col}(A),
\]

即 $r(x^*)\perp y$ 对一切 $y\in\operatorname{col}(A)$ 成立，则 $\lVert r(x^*)\rVert\le\lVert r(\hat x)\rVert$ 对一切 $\hat x$ 成立。几何上，$\operatorname{col}(A)$ 中离 $b$ 最近的点就是 $b$ 在其上的正交投影，而最近点的判定正是「残差垂直于该子空间」。

**投影点唯一。** 满足上述正交条件的 $Ax^*$ 存在且唯一。注意唯一的是**拟合向量** $Ax^*$，不是 $x^*$ 本身——不同的 $x$ 可以给出同一个 $Ax$。

**正规方程。** 最小二乘解由

\[
A^TAx=A^Tb
\]

给出，这条方程称为**正规方程**（normal equation）。推导一行就够：$r\perp\operatorname{col}(A)$ 意味着 $A^T(b-Ax)=0$，即 $A^Tb=A^TAx$。

**正规方程必有解。** $A^TAx=A^Tb$ 对任意 $b$ 都相容。原因是 $\operatorname{col}(A^TA)=\operatorname{col}(A^T)$，而 $A^Tb$ 当然落在 $\operatorname{col}(A^T)$ 里。

**唯一性取决于秩。** 设 $A\in\mathbb{R}^{m\times n}$：

- 若 $\operatorname{rank}(A)=n$（列满秩），$A^TA$ 可逆，$x^*$ 唯一，且
  
\[
x^*=(A^TA)^{-1}A^Tb;
\]

- 若 $\operatorname{rank}(A)<n$，$x^*$ 不唯一，但所有解给出同一个 $Ax^*$。

**投影矩阵。** 列满秩时，拟合向量为

\[
Ax^*=Pb,\qquad P=A(A^TA)^{-1}A^T .
\]

$P$ 把 $\mathbb{R}^m$ 投到 $\operatorname{col}(A)$ 上，满足 $P^k=P$（幂等），且 $P^T=P$（对称）。幂等的含义是「投两次与投一次一样」，这正是投影的定义性质。

## 例子

设

\[
A=\begin{bmatrix}1\\1\\1\end{bmatrix},\qquad b=\begin{bmatrix}1\\2\\4\end{bmatrix}.
\]

这是用常数 $\hat x$ 去拟合三个观测值。正规方程：

\[
A^TA=3,\qquad A^Tb=7 \Rightarrow 3x=7 \Rightarrow x^*=\frac73 .
\]

拟合值 $Ax^*=(7/3,7/3,7/3)^T$，残差 $(1-7/3,\,2-7/3,\,4-7/3)^T=(-4/3,-1/3,5/3)^T$。检验正交性：$A^Tr=-\frac43-\frac13+\frac53=0$，符合。

再看列不满秩的情形：把 $A$ 换成两列相同的 $\begin{bmatrix}1&1\\1&1\\1&1\end{bmatrix}$，$A^TA=\begin{bmatrix}3&3\\3&3\end{bmatrix}$ 奇异，正规方程只给出 $x_1+x_2=7/3$，解是一整条直线，但每组的 $Ax^*$ 仍是 $(7/3,7/3,7/3)^T$。

## 相关

- [线性拟合与最小二乘应用](least-squares-fitting.md)
- [点积、范数与正交投影](dot-product-and-orthogonality.md)
- [QR 分解与窄 QR 分解](qr-decomposition.md)
