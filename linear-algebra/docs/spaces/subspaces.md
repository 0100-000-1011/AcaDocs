# 子空间的判定

> 向量空间 · 抽象向量空间与子空间  
> 对应讲义：第 9 章 §1、§2  
> 原始讲义：[第 9 章 PDF](../assets/files/Lecture%20Notes/chapter%209.pdf)

当我们面对一个向量空间时，往往更关心它的内部结构：某些子集本身是否也构成向量空间？这类子集称为子空间，它们是描述解集、像与核的基本语言。本节先整理公理的若干推论，再给出一个只需验证两条的判别法，最后说明生成空间必为子空间。

## 定义

设 $W \subseteq V$。若沿 $V$ 上的运算，$W$ 本身也构成向量空间，则称 $W$ 是 $V$ 的**子空间**（§ 9.2）。

公理的若干推论值得先记住：零元 $\emptyset$ 是唯一的；对每个 $x \in V$，其逆元 $-x$ 是唯一的；并且 $0 \boxtimes x = \emptyset$，$(-1) \boxtimes x = -x$（§ 9.1）。这些结论保证"零元""逆元"用得毫无歧义。

## 要点与性质

判断子空间其实不必逐条核对 A1–A8。关键结论是：若 $W \subseteq V$ 且 $V$ 是向量空间，则 $W$ 是子空间当且仅当 $W$ 非空且封闭（§ 9.2）。原因是 A1–A8 中的每一条都是"对 $V$ 中一切元素成立"的全称命题，只要 $W$ 沿用 $V$ 的运算，这些等式会自动在 $W$ 上成立；真正需要单独验证的只有封闭性，而非空性则用来排除空集（其中没有零元可作起点的情形）。

另一条常用结论：若 $\{u_1,\ldots,u_n\} \subseteq V$，则 $\operatorname{span}\{u_1,\ldots,u_n\}$ 是 $V$ 的子空间（§ 9.2）。因为任意两个线性组合之和、以及组合的数乘倍，仍是线性组合，封闭性显然。

实用的判别法因此可以陈述为："子空间 = 非空 + 对加法闭 + 对数乘闭"。验证时通常先看零向量是否属于 $W$，这不但是非空性的快捷检验，也是封闭性的必要前提。

## 例子

考虑 $V=\mathbb{R}^3$ 及其子集 $W=\left\{\begin{bmatrix}x\\y\\0\end{bmatrix}: x,y \in \mathbb{R}\right\}$（即 $xy$ 平面）。首先 $\begin{bmatrix}0\\0\\0\end{bmatrix} \in W$，故 $W$ 非空。其次取 $u=\begin{bmatrix}x_1\\y_1\\0\end{bmatrix}$，$v=\begin{bmatrix}x_2\\y_2\\0\end{bmatrix}$，则 $u+v=\begin{bmatrix}x_1+x_2\\y_1+y_2\\0\end{bmatrix} \in W$，且 $\alpha u=\begin{bmatrix}\alpha x_1\\\alpha y_1\\0\end{bmatrix} \in W$。两条封闭性成立，故 $W$ 是 $\mathbb{R}^3$ 的子空间。相反，集合 $S=\left\{\begin{bmatrix}x\\y\\1\end{bmatrix}\right\}$ 不含零向量，两向量相加第三分量为 2 而非 1，封闭性失败，因此不是子空间。

## 相关

- [向量空间与函数空间](vector-space-axioms.md)
- [R^n、线性组合与生成空间](vectors-and-span.md)
- [零空间、列空间与基的求法](nullspace-and-columnspace.md)
