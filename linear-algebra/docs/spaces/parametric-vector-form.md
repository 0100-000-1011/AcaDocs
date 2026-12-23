# 参数向量形式

> 向量空间 · 向量、线性组合与解结构  
> 对应讲义：第 7 章 §2  
> 原始讲义：[第 7 章 PDF](../assets/files/Lecture%20Notes/chapter%207.pdf)

线性方程组的解常常有无穷多个，如何把它们"一次性"写清楚？参数向量形式提供了统一的记法：用自由变量作参数，把整个解集描述成一个特解加上齐次解空间。这种写法既揭示了解集的几何结构，也为后面零空间与列空间的讨论铺路。

## 定义

设 $x$ 是方程组 $Ax=b$ 的解。若

\[
x=\sum_i x_i p_i + q,
\]

其中 $x_i$ 取遍自由变量、$p_i$ 与 $q$ 为常向量，则称 $x$ 处于**参数向量形式**。这里参数是自由变量本身，$q$ 是一个确定的解，而 $\sum_i x_i p_i$ 描述齐次部分的全部变化（§ 7.2）。

需要留意两点：其一，上式中的 $q$ 必须确实是一个解；其二，这种表示一般不唯一，不同的参数化方式可以给出同一个解集。

## 要点与性质

参数向量形式的核心定理把非齐次解集与齐次解集联系起来：若 $\tilde{x}$ 是 $Ax=b$ 的一个**特解**，而 $\{x=\sum_i x_i p_i\}$ 是齐次方程 $Ax=0$ 的解集，则

\[
\left\{x=\tilde{x}+\sum_i x_i p_i\right\}
\]

恰为 $Ax=b$ 的整个解集（§ 7.2）。

直观地说，非齐次解集 = 一个特解 + 齐次解集。这也解释了为什么解集要么为空、要么是一个仿射集合：它的"形状"完全由齐次部分决定，特解只负责平移。当 $Ax=0$ 只有零解时，解集退化为单点 $\tilde{x}$。

## 例子

解方程组

\[
x_1+2x_2+3x_3=6.
\]

把它写成增广矩阵并化到 RREF，自由变量为 $x_2$ 与 $x_3$，主变量 $x_1=6-2x_2-3x_3$。于是

\[
x=\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}=\begin{bmatrix}6\\0\\0\end{bmatrix}+x_2\begin{bmatrix}-2\\1\\0\end{bmatrix}+x_3\begin{bmatrix}-3\\0\\1\end{bmatrix}.
\]

这里 $\tilde{x}=\begin{bmatrix}6\\0\\0\end{bmatrix}$ 是一个特解，两个方向向量 $\begin{bmatrix}-2\\1\\0\end{bmatrix}$ 与 $\begin{bmatrix}-3\\0\\1\end{bmatrix}$ 张成齐次解空间。取 $x_2=1,x_3=0$ 得另一个解 $\begin{bmatrix}4\\1\\0\end{bmatrix}$，验证可见它同样满足方程，而它与特解之差落在齐次解空间内。

## 相关

- [零空间、列空间与基的求法](nullspace-and-columnspace.md)
- [向量空间与函数空间](vector-space-axioms.md)
- [秩-零度定理](rank-nullity.md)
