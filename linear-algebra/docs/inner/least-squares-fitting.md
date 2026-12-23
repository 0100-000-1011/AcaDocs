# 线性拟合与最小二乘应用

> 正交性与内积空间 · 最小二乘  
> 对应讲义：第 19 章 §3  
> 原始讲义：[第 19 章 PDF](../assets/files/Lecture%20Notes/chapter%2019.pdf)

最小二乘最日常的用法是拟合数据。给定一堆点，想画一条「尽量贴近」的直线，本质是一个超定方程组的最小二乘问题——方程比未知量多，通常无解，于是求最近似的解。

## 定义

给定点 $(x_1,y_1),\dots,(x_n,y_n)$，要直线 $y=ax+b$ 尽量贴近它们。定义残差向量

\[
r=\begin{bmatrix}y_1\\ \vdots\\ y_n\end{bmatrix}-\begin{bmatrix}ax_1+b\\ \vdots\\ ax_n+b\end{bmatrix},
\]

并让 $\lVert r\rVert$ 最小。这就是**线性拟合**（linear fitting）。

把它放进 $Ax=\beta$ 的框架：取

\[
A=\begin{bmatrix}x_1 & 1\\ \vdots & \vdots\\ x_n & 1\end{bmatrix},\qquad c=\begin{bmatrix}a\\ b\end{bmatrix},\qquad \beta=\begin{bmatrix}y_1\\ \vdots\\ y_n\end{bmatrix},
\]

于是 $Ac$ 正是拟合值向量，最小化 $\lVert \beta-Ac\rVert$ 就是最小二乘。

## 要点与性质

未知量是 $a,b$（$2$ 个），方程 $k$ 个。只要有 $k\ge 2$ 且 $x_i$ 不全相同，$A$ 的列线性无关，$\operatorname{rank}(A)=2$，于是 $A^TA$ 可逆，拟合直线唯一，由正规方程 $A^TAc=A^T\beta$ 给出。

把正规方程写开，得到中学里熟悉的两条：

\[
\left(\sum x_i^2\right)a+\left(\sum x_i\right)b=\sum x_iy_i,
\]

\[
\left(\sum x_i\right)a+k\,b=\sum y_i .
\]

它们的解就是

\[
a=\frac{k\sum x_iy_i-\left(\sum x_i\right)\left(\sum y_i\right)}{k\sum x_i^2-\left(\sum x_i\right)^2},\qquad b=\bar y-a\bar x,
\]

其中 $\bar x,\bar y$ 是平均值。所以最小二乘直线必过点 $(\bar x,\bar y)$，这是个好用的自检。

若模型不是直线而是 $y=a_0+a_1x+a_2x^2$，只要令 $A$ 的第 $j$ 列为 $x_i^{\,j}$ 即可——**线性拟合的「线性」指对参数线性，不是对 $x$ 线性**。这也是为什么多项式拟合、圆拟合都可以塞进同一套正规方程。

## 例子

四个点 $(0,1),(1,2),(2,4),(3,5)$。

\[
\textstyle\sum x_i=6,\ \sum y_i=12,\ \sum x_i^2=14,\ \sum x_iy_i=0+2+8+15=25,\ k=4 .
\]

于是

\[
a=\frac{4\cdot 25-6\cdot 12}{4\cdot 14-36}=\frac{100-72}{56-36}=\frac{28}{20}=1.4,\qquad b=3-1.4\cdot 1.5=0.9 .
\]

拟合直线 $y=1.4x+0.9$。检验过均值点：$\bar x=1.5$，$\bar y=3$，$1.4(1.5)+0.9=3$，吻合。

残差：$y_i-(1.4x_i+0.9)$ 依次为 $1-0.9=0.1$，$2-2.3=-0.3$，$4-3.7=0.3$，$5-5.1=-0.1$。残差之和为 $0$——正规方程的第二条正好保证这一点，是另一条随手可用的自检。

## 相关

- [最小二乘与正规方程](least-squares.md)
- [QR 分解与窄 QR 分解](qr-decomposition.md)
- [点积、范数与正交投影](dot-product-and-orthogonality.md)
