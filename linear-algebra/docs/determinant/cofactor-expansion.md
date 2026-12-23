# 余子式、代数余子式与按行展开

> 行列式 · 行列式的定义与展开  
> 对应讲义：第 13 章 §3、§4  
> 原始讲义：[第 13 章 PDF](../assets/files/Lecture%20Notes/chapter%2013.pdf)

公理只告诉我们什么是行列式，却没有给出一个能实际动手计算的方法。余子式与代数余子式提供了这样的工具：把 $n$ 阶行列式逐步降为 $(n-1)$ 阶，最终化到熟悉的二阶情形。这条"按行展开"的路线既便于手算，又揭示了行列式与子矩阵结构之间的递归关系。

## 定义

设 $A\in\mathbb{R}^{n\times n}$。

- **子矩阵** $M_{ij}$：删去 $A$ 的第 $i$ 行与第 $j$ 列后留下的 $(n-1)\times(n-1)$ 矩阵。
- **余子式** $\alpha_{ij}=\det(M_{ij})$。
- **代数余子式** $A_{ij}=(-1)^{i+j}\alpha_{ij}$。

注意区分 $A_{ij}$（代数余子式，是个数）与矩阵元素 $a_{ij}$。

## 要点与性质

余子式展开定理指出，沿任意一行展开都有

\[
\det(A)=\sum_{j=1}^{n}a_{ij}A_{ij},
\]

沿任意一列展开则有 $\det(A)=\sum_{i=1}^{n}a_{ij}A_{ij}$。由于 $\det(A)=\det(A^T)$，行展开与列展开给出同一结果，实际计算时优先选取零元素最多的那一行或列，以减少工作量。

展开的推理基础是若干分块结论：若 $A=\begin{bmatrix} a_{11} & 0 \\ 0 & M_{11} \end{bmatrix}$，则 $\det(A)=\det(M_{11})$；而第一列只有 $a_{i1}$ 非零时将取到符号 $(-1)^{i+1}$，这正是 $A_{i1}$ 中符号因子的来源。行列式对单列是线性的，于是 $\det(A)=\sum_{i=1}^{n}a_{i1}A_{i1}$，即沿第一列展开，再经转置推广到任意行列。

## 例子

用两种方式计算 $A=\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$。

**按第一行展开：**

\[
\det(A)=1\cdot\begin{vmatrix} 5 & 6 \\ 8 & 10 \end{vmatrix}-2\cdot\begin{vmatrix} 4 & 6 \\ 7 & 10 \end{vmatrix}+3\cdot\begin{vmatrix} 4 & 5 \\ 7 & 8 \end{vmatrix}.
\]

三个二阶行列式分别为 $50-48=2$，$40-42=-2$，$32-35=-3$，故 $\det(A)=1\cdot 2-2\cdot(-2)+3\cdot(-3)=2+4-9=-3$。

**按第三列展开：** 列元素为 $3,6,10$，符号依次为 $+,-,+$：

\[
\det(A)=3\cdot\begin{vmatrix} 4 & 5 \\ 7 & 8 \end{vmatrix}-6\cdot\begin{vmatrix} 1 & 2 \\ 7 & 8 \end{vmatrix}+10\cdot\begin{vmatrix} 1 & 2 \\ 4 & 5 \end{vmatrix}=3\cdot(-3)-6\cdot(-6)+10\cdot(-3)=-3.
\]

两种展开结果一致，均为 $-3$。

## 相关

- [行列式的公理化定义](determinant-axioms.md)
- [行列式的性质与伴随矩阵](determinant-properties-adjugate.md)
- [排列、逆序数与 Leibniz 公式](leibniz-formula.md)
