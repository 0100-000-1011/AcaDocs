# 矩阵加法、数乘与乘法

> 线性方程组与矩阵 · 矩阵运算与逆矩阵  
> 对应讲义：第 3 章 §1、§2、§3  
> 原始讲义：[第 3 章 PDF](../assets/files/Lecture%20Notes/chapter%203.pdf)

矩阵不只是方程组的"速记本"，它本身也是一种可以进行运算的对象。加法与数乘给出向量空间式的线性结构，而乘法定义了矩阵之间的复合，是线性变换、逆矩阵与分解的共同语言。本页介绍这三种基本运算及其代数规律，特别注意乘法**不可交换**这一与普通数运算不同的特征。

## 定义

设 $A,B\in\mathbb{R}^{m\times n}$。当且仅当对一切 $i,j$ 都有 $a_{ij}=b_{ij}$ 时 $A=B$；**加法**为 $A+B=[a_{ij}+b_{ij}]$；**数乘**为 $\alpha A=[\alpha a_{ij}]$。若所有 $a_{ij}=0$，则 $A=O$ 称为零矩阵。

**列向量** $a=\begin{bmatrix}a_1\\ \vdots\\ a_n\end{bmatrix}$ 属于 $\mathbb{R}^{n\times1}=\mathbb{R}^n$；**行向量** $\bar{a}=\begin{bmatrix}a_1&\cdots&a_n\end{bmatrix}$ 属于 $\mathbb{R}^{1\times n}$。

**矩阵乘法**：设 $A\in\mathbb{R}^{m\times n}$、$B\in\mathbb{R}^{n\times\ell}$。把 $B$ 按列写成 $B=[b_1\ \cdots\ b_\ell]$，则

$$
AB=A[b_1\ \cdots\ b_\ell]=[Ab_1\ \cdots\ Ab_\ell]\in\mathbb{R}^{m\times\ell}.
$$

其 $(i,j)$ 元由行向量与列向量的点积给出：若 $C=AB$，则 $c_{ij}=\bar{a}_i\cdot b_j=a_{i1}b_{1j}+\cdots+a_{in}b_{nj}$。

## 要点与性质

**加法与数乘（$A,B,C\in\mathbb{R}^{m\times n}$，$\alpha,\beta\in\mathbb{R}$）**：① $A+B=B+A$；② $(A+B)+C=A+(B+C)$；③ $\alpha(A+B)=\alpha A+\alpha B$；④ $\alpha(\beta A)=(\alpha\beta)A$；⑤ $(\alpha+\beta)A=\alpha A+\beta A$。

**矩阵-向量乘积的两种算法**：① 逐行取点积，$Ab$ 的第 $i$ 个分量为 $a_{i1}b_1+\cdots+a_{in}b_n$；② 按列作线性组合，$Ab=b_1a_1+\cdots+b_na_n$。对 $A\in\mathbb{R}^{m\times n}$、$x,y\in\mathbb{R}^n$、$\alpha\in\mathbb{R}$，有 $A(x+y)=Ax+Ay$ 与 $A(\alpha x)=(\alpha A)x=\alpha(Ax)$。

**乘法的规律**：$AB$ 有意义当且仅当 $A$ 的列数等于 $B$ 的行数；乘法满足结合律 $(AB)C=A(BC)$ 与分配律 $A(B+C)=AB+AC$、$(A+B)C=AC+BC$，以及 $\alpha(AB)=(\alpha A)B=A(\alpha B)$。但要注意：① 一般地 $AB\ne BA$；② $AB=O$ 不能推出 $A=O$ 或 $B=O$。

## 例子

设 $A=\begin{bmatrix}1&2\\0&1\end{bmatrix}$，$B=\begin{bmatrix}0&1\\1&0\end{bmatrix}$，则

$$
AB=\begin{bmatrix}1\cdot0+2\cdot1&1\cdot1+2\cdot0\\0\cdot0+1\cdot1&0\cdot1+1\cdot0\end{bmatrix}
=\begin{bmatrix}2&1\\1&0\end{bmatrix},
$$

而

$$
BA=\begin{bmatrix}0&1\\1&0\end{bmatrix}\begin{bmatrix}1&2\\0&1\end{bmatrix}
=\begin{bmatrix}0&1\\1&2\end{bmatrix}.
$$

可见 $AB\ne BA$，说明矩阵乘法一般不满足交换律。

## 相关

- [特殊矩阵与转置](special-matrices-transpose.md)
- [逆矩阵与初等矩阵](inverse-and-elementary.md)
- [线性方程组与矩阵表示](linear-systems.md)
