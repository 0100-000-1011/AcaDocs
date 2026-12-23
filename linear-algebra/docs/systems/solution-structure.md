# 线性方程组的解与齐次方程

> 线性方程组与矩阵 · 线性方程组与高斯消元  
> 对应讲义：第 2 章 §3、§4、§5  
> 原始讲义：[第 2 章 PDF](../assets/files/Lecture%20Notes/chapter%202.pdf)

把增广矩阵化成 RREF 之后，方程组是否有解、有唯一解还是有无穷多解，都能立刻判断出来。本页介绍主变量与自由变量的划分、相容性判据，以及齐次方程组解集的结构——这些结论是理解解空间、零空间与秩的桥梁。

## 定义

设增广矩阵 $\tilde{A}$ 已化为 RREF。对应主元所在列的未知数 $x_i$ 称为**主变量（dependent variable）**，其余未知数称为**自由变量（free variable）**。

若 $Ax=b$ 至少有一个解，称它是**相容的（consistent）**；若一个解都没有，称它**不相容（inconsistent）**。

当 $b=\begin{bmatrix}0\\ \vdots\\ 0\end{bmatrix}$ 时称 $Ax=b$ 为**齐次方程组**，否则称为**非齐次方程组**。

## 要点与性质

- **变量计数**：由讲义定理，若 $A$ 是 $m\times n$ 矩阵，则主变量个数 + 自由变量个数 $=n$；且主变量个数等于 $\tilde{A}$ 中主元的个数。
- **相容性判据**：设 $\tilde{A}'$ 是 $\tilde{A}=[A\mid b]$ 的 RREF。则 $Ax=b$ 不相容当且仅当 $\tilde{A}'$ 的最后一列含有主元（即出现 $\begin{bmatrix}0&\cdots&0&\ast\end{bmatrix}$ 且 $\ast\ne0$ 的矛盾行）。
- **解的个数**：若 $Ax=b$ 相容，则当没有自由变量时解唯一，当至少有一个自由变量时有无穷多解。
- **齐次方程组必相容**：$Ax=0$ 总有零解 $x=0$，因此必定相容。
- **fat 矩阵的结论**：若 $A$ 是 fat 矩阵（$m<n$），则 $Ax=0$ 必有无穷多解——变量数多于方程数，自由变量必然存在。

## 例子

考察齐次方程组

\[
\begin{cases}
x_1+x_2-x_3=0\\
2x_1+x_2\quad\;\;=0
\end{cases}
\]

增广矩阵为

\[
\begin{bmatrix}1&1&-1&0\\2&1&0&0\end{bmatrix}
\xrightarrow{E_2\to E_2-2E_1}
\begin{bmatrix}1&1&-1&0\\0&-1&2&0\end{bmatrix}.
\]

继续化到 RREF，得 $\begin{bmatrix}1&0&1&0\\0&1&-2&0\end{bmatrix}$。主元在第 1、2 列，故 $x_1,x_2$ 是主变量，$x_3$ 是自由变量。令 $x_3=t$，则

\[
x_1=-t,\qquad x_2=2t,
\]

解集为 $\{t(-1,2,1)^T:t\in\mathbb{R}\}$，即无穷多个解，且构成一条过原点的直线。

## 相关

- [线性方程组与矩阵表示](linear-systems.md)
- [高斯消元、REF 与 RREF](gaussian-elimination.md)
- [可逆矩阵的等价刻画](nonsingular-equivalences.md)
