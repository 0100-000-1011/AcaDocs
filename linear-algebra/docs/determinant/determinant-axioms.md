# 行列式的公理化定义

> 行列式 · 行列式的定义与展开  
> 对应讲义：第 13 章 §1、§2  
> 原始讲义：[第 13 章 PDF](../assets/files/Lecture%20Notes/chapter%2013.pdf)

行列式是给每个方阵 $A\in\mathbb{R}^{n\times n}$ 赋予一个实数 $\det(A)$ 的运算，它用单个数字记录了矩阵所代表的线性变换对"体积"的缩放比例。本节不急于写出 $\det(A)$ 的展开式，而是先给出两条基本公理，并由此推出所有后续结论。公理化的好处在于：许多性质（如换行变号、倍加不变）可以直接从公理导出，而不必依赖某个特定公式。

## 定义

设 $A\in\mathbb{R}^{n\times n}$。行列式记为 $\det(A)$，它是一个实数，并满足下面两条公理：

- **公理 1（三角阵）**：若 $A$ 是上三角或下三角矩阵，则 $\det(A)=a_{11}a_{22}\cdots a_{nn}$，即对角线元素之积。
- **公理 2（乘法性）**：对任意 $A,B\in\mathbb{R}^{n\times n}$，有 $\det(AB)=\det(A)\det(B)$。

与之配套的定性刻画是：$A$ 奇异时 $\det(A)=0$，$A$ 非奇异时 $\det(A)\ne 0$。特别地，单位阵满足 $\det(I)=1$。

## 要点与性质

由公理立即得到几条常用结论。第一，$\det(A)=0$ 与"$A$ 不可逆"互为充要条件，这把行列式与可逆性、方程组的解结构联系起来。第二，在公理 2 中令 $B=A^{-1}$ 可得 $\det(A^{-1})=1/\det(A)$，说明非奇异矩阵的行列式非零。第三，若 $A$ 有一行为零行，则由公理 1 经初等变换可推出 $\det(A)=0$；类似地交换 $A$ 的两行会使行列式变号。这些性质的完整列表见 [行列式的性质与伴随矩阵](determinant-properties-adjugate.md)。

需要强调的是，两条公理唯一确定了 $\det$ 这个函数。任何其他的计算方式——无论是按行展开还是 Leibniz 公式——都只是满足公理的等效算法，后文将分别讨论。

## 例子

取 $A=\begin{bmatrix} 2 & 5 \\ 3 & 4 \end{bmatrix}$。它不是三角阵，但可用初等行变换化为上三角：$R_2\to R_2-\tfrac{3}{2}R_1$ 得 $\begin{bmatrix} 2 & 5 \\ 0 & 4-\tfrac{15}{2} \end{bmatrix}$。倍加变换不改变行列式，故由公理 1：

\[
\det(A)=2\cdot\left(4-\tfrac{15}{2}\right)=2\cdot\left(-\tfrac{7}{2}\right)=-7.
\]

验证乘法性：令 $B=\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$，则 $\det(B)=2$，且 $AB=\begin{bmatrix} 2 & 10 \\ 3 & 8 \end{bmatrix}$，其行列式为 $16-30=-14=\det(A)\det(B)$。

## 相关

- [余子式、代数余子式与按行展开](cofactor-expansion.md)
- [行列式的性质与伴随矩阵](determinant-properties-adjugate.md)
- [排列、逆序数与 Leibniz 公式](leibniz-formula.md)
