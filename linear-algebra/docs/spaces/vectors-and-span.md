# 向量、线性组合与生成空间

> 向量空间 · 向量、线性组合与解结构  
> 对应讲义：第 7 章 §1、§5、§6  
> 原始讲义：[第 7 章 PDF](../assets/files/Lecture%20Notes/chapter%207.pdf)

本章从最熟悉的数域出发：$\mathbb{R}^n$ 是全体 $n$ 维实列向量组成的集合，也是后续一切抽象向量空间的模板。我们在这里建立两件工具——把向量按系数"拼"成新向量的线性组合，以及收集所有可能拼法的生成空间。它们把线性方程组、矩阵和几何直觉统一到同一套语言里。

## 定义

**欧几里得向量空间** $\mathbb{R}^n=\left\{\begin{bmatrix}x_1\\ \vdots\\ x_n\end{bmatrix} : x_i \in \mathbb{R}\right\}$，其中两个向量相等当且仅当对应分量全部相等。给定 $u,v \in \mathbb{R}^k$ 与 $\alpha \in \mathbb{R}$，逐分量地定义加法 $u+v$、数乘 $\alpha u$，以及差 $u-v = u+(-1)v$ 和范数 $\lVert u\rVert = \sqrt{u_1^2+\cdots+u_k^2}$。

**线性组合**：对 $u_1,\ldots,u_n \in \mathbb{R}^m$ 与系数 $c_1,\ldots,c_n \in \mathbb{R}$，称 $c_1u_1+\cdots+c_nu_n$ 为这些向量的线性组合。**生成空间**定义为所有可能线性组合的全体

\[
\operatorname{span}\{u_1,\ldots,u_n\}=\{c_1u_1+\cdots+c_nu_n:\forall c_i \in \mathbb{R}\}.
\]

若 $V=\operatorname{span}\{u_1,\ldots,u_n\}$，就称 $\{u_1,\ldots,u_n\}$ 是 $V$ 的**生成集**。

## 要点与性质

$\mathbb{R}^k$ 上的加法与数乘满足交换律 $u+v=v+u$、结合律 $(u+v)+w=u+(v+w)$、以及混合律 $\alpha(\beta u)=(\alpha\beta)u$、$\alpha(u+v)=\alpha u+\alpha v$、$(\alpha+\beta)u=\alpha u+\beta u$。这些正是后来向量空间公理 A1–A8 的原型。

生成空间直接刻画了方程组的可解性：设 $A=\begin{bmatrix}a_1 & \cdots & a_n\end{bmatrix} \in \mathbb{R}^{m\times n}$，则 $Ax=b$ 有解当且仅当 $b \in \operatorname{span}\{a_1,\ldots,a_n\}$（§ 7.5）。也就是说，右端项能否被系数矩阵的列线性表示，决定方程组是否相容。

生成集一般并不唯一。若 $V=\operatorname{span}\{u_1,\ldots,u_n\}$ 且其中一个向量可由其余向量表示，比如 $u_k=\sum_{j\ne k}\alpha_j u_j$，那么删去 $u_k$ 后剩下的集合仍然是 $V$ 的生成集（§ 7.6）。这为"约简生成集、直至最小"提供了依据。

## 例子

在 $\mathbb{R}^3$ 中取 $u_1=\begin{bmatrix}1\\0\\0\end{bmatrix}$，$u_2=\begin{bmatrix}0\\1\\0\end{bmatrix}$，$u_3=\begin{bmatrix}1\\1\\0\end{bmatrix}$。由于 $u_3=u_1+u_2$，第三个向量是多余的，故 $\operatorname{span}\{u_1,u_2,u_3\}=\operatorname{span}\{u_1,u_2\}$，即 $xy$ 平面。它正对应齐次方程 $z=0$ 的解集，也对应矩阵 $A=\begin{bmatrix}1&0&1\\0&1&1\\0&0&0\end{bmatrix}$ 的列空间。可见删去冗余向量后，生成集与最小生成集给出同一个空间。

## 相关

- [线性无关与线性相关](linear-independence.md)
- [子空间的判定](subspaces.md)
- [基与维数](basis-and-dimension.md)
