# 线性方程组与矩阵表示

> 线性方程组与矩阵 · 线性方程组与高斯消元  
> 对应讲义：第 1 章 §1、§2、§3  
> 原始讲义：[第 1 章 PDF](../assets/files/Lecture%20Notes/chapter%201.pdf)

线性方程组是线性代数最原始、最核心的问题：给定若干条线性方程，求同时满足它们的变量取值。把未知数的系数整理成矩阵后，求解方程组就等价于研究一个矩阵方程，这也是后续秩、行列式、逆矩阵、子空间等概念的出发点。本页介绍方程组的术语、矩阵记号，以及"等价变换"这一贯穿全课的思想。

## 定义

一个含 $m$ 个方程、$n$ 个未知数的**线性方程组**形如

\[
\begin{cases}
a_{11}x_1+\cdots+a_{1n}x_n=b_1\\
\quad\vdots\\
a_{m1}x_1+\cdots+a_{mn}x_n=b_m
\end{cases}
\]

称为 $m\times n$ 线性方程组；所有满足它的向量 $(x_1,\dots,x_n)$ 的集合称为**解集**。当 $m>n$ 时称方程组为**超定（overdetermined）**，当 $m<n$ 时称**欠定（underdetermined）**。

把系数与常数分别排成矩阵，方程组可记为 $Ax=b$。其中系数矩阵 $A\in\mathbb{R}^{m\times n}$，常数列 $b\in\mathbb{R}^{m\times 1}$。把两者拼接得到的 $\tilde{A}=[A\mid b]$ 称为**增广矩阵**。若矩阵可以通过初等行变换（ERO）互相转化，则称它们**行等价**，记为 $A\sim B$。

## 要点与性质

- **等价方程组的定义**：两个线性方程组若有相同的解集，就称它们**等价**。注意等价的方程组不一定具有相同的 $m\times n$ 规模。
- **保持等价的三种操作**：①互换第 $i$、$j$ 个方程（$E_i\leftrightarrow E_j$）；②用非零常数 $\alpha$ 乘第 $i$ 个方程（$E_i\to\alpha E_i$）；③把第 $j$ 个方程的 $\beta$ 倍加到第 $i$ 个方程（$E_i\to E_i+\beta E_j$）。这三种操作的任意组合仍然保持等价。
- **增广矩阵刻画等价**：设 $\tilde{A}=[A\mid b]$，$\tilde{A}'=[A'\mid b']$。则由讲义定理，$\tilde{A}\sim\tilde{A}'\Rightarrow Ax=b$ 与 $A'x=b'$ 等价，求解与分析都可在增广矩阵上进行。

## 例子

考察

\[
\begin{cases}
x_1+2x_2=3\\
2x_1+5x_2=8
\end{cases}
\]

其系数矩阵与增广矩阵为

\[
A=\begin{bmatrix}1&2\\2&5\end{bmatrix},\qquad
\tilde{A}=\begin{bmatrix}1&2&3\\2&5&8\end{bmatrix}.
\]

用 $E_2\to E_2-2E_1$ 把第二行化简，得 $\begin{bmatrix}1&2&3\\0&1&2\end{bmatrix}$，于是 $x_2=2$，回代得 $x_1=3-2\cdot 2=-1$，唯一解为 $(-1,2)^T$。整个过程只用到保持等价的行变换，故化简前后方程组同解。

## 相关

- [高斯消元、REF 与 RREF](gaussian-elimination.md)
- [线性方程组的解与齐次方程](solution-structure.md)
- [矩阵加法、数乘与乘法](matrix-operations.md)
