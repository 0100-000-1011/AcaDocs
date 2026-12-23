# 行列式的性质与伴随矩阵

> 行列式 · 行列式的性质与组合公式  
> 对应讲义：第 14 章 §1、§2  
> 原始讲义：[第 14 章 PDF](../assets/files/Lecture%20Notes/chapter%2014.pdf)

展开公式把行列式化为 $\sum a_{ij}A_{ij}$ 之后，一个自然的问题是：如果把展开式中的元素与代数余子式"错位"配对，会得到什么？答案引出伴随矩阵，并把求逆、Cramer 法则等内容统一起来。本节先整理行列式对行列的基本性质，再给出伴随矩阵及其求逆公式。

## 定义

设 $A\in\mathbb{R}^{n\times n}$。

- **伴随矩阵** $\operatorname{adj}A\in\mathbb{R}^{n\times n}$，其 $(i,j)$ 元为 $A_{ji}$，即把代数余子式排成的矩阵作转置：$\operatorname{adj}A=\begin{bmatrix} A_{11} & \cdots & A_{n1} \\ \vdots & & \vdots \\ A_{1n} & \cdots & A_{nn} \end{bmatrix}$。

## 要点与性质

**行列式的基本性质。** 若 $A$ 的两行（或两列）完全相同，则 $\det(A)=0$；更一般地，两行成比例也导致行列式为零。行列式对每一行（列）是线性的：单独固定其余各行，则 $\det$ 关于这一行可加、可数乘。初等行变换的效果为：交换两行变号，某行乘 $\alpha$ 则行列式乘 $\alpha$，倍加不变。又因 $\det(A)=\det(A^T)$，关于行的所有结论对列同样成立。

**代数余子式的正交性。** 关键恒等式为

\[
\sum_{j=1}^{n}a_{ij}A_{kj}=\begin{cases}\det(A), & i=k,\\ 0, & i\ne k.\end{cases}
\]

当 $i\ne k$ 时，它等于把 $A$ 的第 $k$ 行替换成第 $i$ 行（于是出现两行相同）所得矩阵的行列式，故为零。把这一条写成矩阵形式即

\[
A\,(\operatorname{adj}A)=\det(A)\,I.
\]

**求逆公式。** 若 $A$ 非奇异，则 $A^{-1}=\frac{1}{\det(A)}\operatorname{adj}A$。伴随矩阵法在小规模下便于手算，另一种方法是拼块消元 $[\,A\mid I\,]\sim[\,I\mid A^{-1}\,]$。由 $A\,(\operatorname{adj}A)=\det A\,I$ 还可推出 **Cramer 法则**：对 $Ax=b$，$x_i=\dfrac{\det(B_i)}{\det(A)}$，其中 $B_i$ 是把 $A$ 的第 $i$ 列换成 $b$ 所得矩阵。

## 例子

对 $A=\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ 求伴随矩阵并求逆。四个代数余子式为

\[
A_{11}=4,\quad A_{12}=-3,\quad A_{21}=-2,\quad A_{22}=1.
\]

于是 $\operatorname{adj}A=\begin{bmatrix} A_{11} & A_{21} \\ A_{12} & A_{22} \end{bmatrix}=\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}$。验算 $A(\operatorname{adj}A)=\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}=\begin{bmatrix} -2 & 0 \\ 0 & -2 \end{bmatrix}=\det(A)\,I$，其中 $\det(A)=1\cdot4-2\cdot3=-2$。因 $\det(A)=-2\ne0$，$A^{-1}=\frac{1}{-2}\begin{bmatrix} 4 & -2 \\ -3 & 1 \end{bmatrix}=\begin{bmatrix} -2 & 1 \\ \tfrac{3}{2} & -\tfrac{1}{2} \end{bmatrix}$。

## 相关

- [行列式的公理化定义](determinant-axioms.md)
- [余子式、代数余子式与按行展开](cofactor-expansion.md)
- [排列、逆序数与 Leibniz 公式](leibniz-formula.md)
