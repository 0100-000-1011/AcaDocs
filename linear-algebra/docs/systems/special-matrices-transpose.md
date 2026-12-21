# 特殊矩阵与转置

> 线性方程组与矩阵 · 矩阵运算与逆矩阵  
> 对应讲义：第 3 章 §4、§5  
> 原始讲义：[第 3 章 PDF](../assets/files/Lecture%20Notes/chapter%203.pdf)

有一批结构特殊的矩阵在计算中反复出现：对角矩阵、单位矩阵、三角矩阵，以及对称、反对称矩阵。它们让乘法、求逆和分解变得简单；而**转置**则是把行与列互换的运算，是描述对称性的工具。本页介绍这些特殊矩阵、矩阵的幂与分块，以及转置的运算法则。

## 定义

设 $A\in\mathbb{R}^{n\times n}$。若 $i\ne j$ 时 $a_{ij}=0$，则称 $A$ 为**对角矩阵**。若对角元全为 $1$，则 $A$ 为**单位矩阵**，记为 $I_n$。

把矩阵按行列划分成若干小块写成 $\begin{bmatrix}A_{11}&\cdots&A_{1t}\\ \vdots\\ A_{s1}&\cdots&A_{st}\end{bmatrix}$，其中每个 $A_{ij}$ 仍是矩阵，这称为**矩阵分块**，$A_{ij}$ 称为**块**。

**转置**：对 $A=\begin{bmatrix}a_1&\cdots&a_n\end{bmatrix}=\begin{bmatrix}\bar{a}_1\\ \vdots\\ \bar{a}_m\end{bmatrix}\in\mathbb{R}^{m\times n}$，其转置 $A^T=\begin{bmatrix}a_1^T\\ \vdots\\ a_n^T\end{bmatrix}=\begin{bmatrix}\bar{a}_1^T&\cdots&\bar{a}_m^T\end{bmatrix}\in\mathbb{R}^{n\times m}$，即把行与列互换。

设 $A\in\mathbb{R}^{n\times n}$。若 $a_{ij}=a_{ji}$，称 $A$ 为**对称矩阵**；若 $a_{ij}=-a_{ji}$，称 $A$ 为**反对称（斜对称）矩阵**。

## 要点与性质

- **单位矩阵与零矩阵**：对 $A\in\mathbb{R}^{m\times n}$，有 $AI_n=I_mA=A$ 以及 $AO=OA=O$。
- **分块运算**：$A[B_1\mid B_2]=[AB_1\mid AB_2]$；$\begin{bmatrix}A_1\\ A_2\end{bmatrix}B=\begin{bmatrix}A_1B\\ A_2B\end{bmatrix}$；$[A_1\mid A_2]\begin{bmatrix}B_1\\ B_2\end{bmatrix}=A_1B_1+A_2B_2$。一般地，把每个块当作一个元素即可沿用全部矩阵运算法则，且可灵活插入 $O$ 块与 $I$ 块以简化计算。
- **转置法则**：① 若 $A=B^T$，则 $a_{ij}=b_{ji}$；② $(A+B)^T=A^T+B^T$；③ $(\alpha A)^T=\alpha A^T$；④ $(A^T)^T=A$；⑤ **反转次序**：$(AB)^T=B^TA^T$，一般 $\ne A^TB^T$。
- **对称性的刻画**：$A$ 对称 $\iff A=A^T$。对任意 $A\in\mathbb{R}^{m\times n}$，$A^TA$ 与 $AA^T$ 都是对称矩阵。
- **反对称性的刻画**：$A$ 反对称 $\iff A=-A^T$。并且任意 $A\in\mathbb{R}^{n\times n}$ 都可唯一地分解为对称部分与反对称部分之和 $A=S+Q$，其中 $S=S^T$、$Q=-Q^T$。

## 例子

取 $A=\begin{bmatrix}1&2&3\\0&4&5\end{bmatrix}$。其转置为

$$
A^T=\begin{bmatrix}1&0\\2&4\\3&5\end{bmatrix}.
$$

计算 $A^TA$：

$$
A^TA=\begin{bmatrix}1&0\\2&4\\3&5\end{bmatrix}\begin{bmatrix}1&2&3\\0&4&5\end{bmatrix}
=\begin{bmatrix}1&2&3\\2&20&26\\3&26&34\end{bmatrix},
$$

对角元之外 $(1,2)$ 与 $(2,1)$、$(1,3)$ 与 $(3,1)$、$(2,3)$ 与 $(3,2)$ 的元两两相等，验证了 $A^TA$ 对称。

## 相关

- [矩阵加法、数乘与乘法](matrix-operations.md)
- [逆矩阵与初等矩阵](inverse-and-elementary.md)
- [置换矩阵、三角矩阵与 LU 分解](lu-decomposition.md)
