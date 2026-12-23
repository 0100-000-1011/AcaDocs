# 排列、逆序数与 Leibniz 公式

> 行列式 · 行列式的性质与组合公式  
> 对应讲义：第 15 章  
> 原始讲义：[第 15 章 PDF](../assets/files/Lecture%20Notes/chapter%2015.pdf)

余子式展开是递归的，逐层计算代价很高。Leibniz 公式给出一个一步到位的显式表达式：把行列式写成 $n!$ 项之和，每一项取自不同行、不同列的 $n$ 个元素之积，并带上由排列符号决定的符号。它是行列式的组合本质，也解释了为什么逆序数与排列的符号如此重要。

## 定义

- **排列** $\vec{\sigma}=(\sigma_1,\sigma_2,\ldots,\sigma_n)$：若 $\{\sigma_1,\ldots,\sigma_n\}=\{1,\ldots,n\}$，则称 $\vec{\sigma}$ 是 $(1,\ldots,n)$ 的一个排列。
- **排列的符号** $\tau(\vec{\sigma})=(-1)^m$，其中 $m$ 是把 $(1,\ldots,n)$ 经过对换化成 $\vec{\sigma}$ 所需的对换次数；$m$ 的奇偶性决定了符号 $\pm1$（亦记 $\operatorname{sgn}(\vec{\sigma})$）。
- **单项** $f(\vec{\sigma})=\tau(\vec{\sigma})\,a_{\sigma_1 1}a_{\sigma_2 2}\cdots a_{\sigma_n n}$，即第 $j$ 列取第 $\sigma_j$ 行的元素。

## 要点与性质

**Leibniz 公式**：对任意 $A\in\mathbb{R}^{n\times n}$，$\det(A)=\sum_{\vec{\sigma}}f(\vec{\sigma})$，求和遍历 $(1,\ldots,n)$ 的全部 $n!$ 个排列。每一项恰好从每一列取一个元素，因此也自动从每一行取一个元素（因为 $\vec{\sigma}$ 是双射）；符号由该项对应的排列是否为偶排列决定。

这一显式公式与前面各节完全相容：当 $A$ 为三角阵时，只有恒等排列 $\vec{\sigma}=(1,2,\ldots,n)$ 对应的项非零，恰好给出对角元之积，即公理 1；而对 $\det(AB)=\det(A)\det(B)$ 的验证，本质上是利用排列的复合与符号的可乘性。由公式还可直接看出 $\det(A)=\det(A^T)$：转置把"行排列"换成"列排列"，而符号不变。在 $n=2$ 时公式给出 $\det(A)=a_{11}a_{22}-a_{12}a_{21}$，在 $n=3$ 时退化为六个单项之和，即通常的"对角线法则"展开式。

## 例子

取 $A=\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$，用 Leibniz 公式验证 $\det(A)=-3$。

三个排列对应的符号分别为：恒等 $\tau=+1$；$(\sigma_1,\sigma_2,\sigma_3)$ 中 $(2,1,3)$、$(1,3,2)$、$(3,2,1)$ 为奇排列，$(2,3,1)$、$(3,1,2)$ 为偶排列。逐项计算：

\[
\det(A)=1\cdot5\cdot10-1\cdot6\cdot8-2\cdot4\cdot10+2\cdot6\cdot7+3\cdot4\cdot8-3\cdot5\cdot7.
\]

即 $50-48-80+84+96-105=-3$，与按行展开得到的 $-3$ 一致。

## 相关

- [行列式的公理化定义](determinant-axioms.md)
- [余子式、代数余子式与按行展开](cofactor-expansion.md)
- [行列式的性质与伴随矩阵](determinant-properties-adjugate.md)
