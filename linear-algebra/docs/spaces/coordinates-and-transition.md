# 坐标向量与过渡矩阵

> 向量空间 · 基、维数与坐标  
> 对应讲义：第 10 章 §3；第 12 章 §2  
> 原始讲义：[第 10 章 PDF](../assets/files/Lecture%20Notes/chapter%2010.pdf) · [第 12 章 PDF](../assets/files/Lecture%20Notes/chapter%2012.pdf)

一旦选定基，每个向量都能用唯一的系数组合表示，这组系数就是它的坐标向量。坐标让抽象空间中的向量退化成熟悉的坐标列，便于计算；而当基更换时，同一向量的坐标会随之改变，描述这一改变的正是过渡矩阵。

## 定义

设 $U=\{u_1,\ldots,u_n\}$ 是 $V$ 的一组基。则对每个 $x \in V$，存在唯一表示 $x=c_1u_1+\cdots+c_nu_n$。称列向量

\[
[x]_U=\begin{bmatrix}c_1\\ \vdots\\ c_n\end{bmatrix}
\]

为 $x$ 关于基 $U$ 的**坐标向量**（§ 10.3）。

若 $U$ 与另一组基 $W=\{w_1,\ldots,w_n\}$ 已知，把每个 $w_j$ 关于 $U$ 的坐标向量作为第 $j$ 列，所得的矩阵

\[
A=\begin{bmatrix}[w_1]_U & \cdots & [w_n]_U\end{bmatrix}
\]

称为从 $W$ 到 $U$ 的**过渡矩阵**（§ 12.2）。

## 要点与性质

坐标向量最有用的性质是唯一性：给定基 $U$，每个 $x \in V$ 的 $[x]_U$ 唯一确定（§ 10.3）。这正是"基 = 无冗余 + 张成"的直接结果——若有两种表示，相减便得到基向量间的非平凡线性关系，与线性无关矛盾。

反过来也成立：若 $\operatorname{span}\{u_1,\ldots,u_n\}=V$，且每个 $x \in V$ 都能唯一地写成 $x=c_1u_1+\cdots+c_nu_n$，则 $\{u_1,\ldots,u_n\}$ 必是一组基（§ 10.3）。于是"唯一可表示"可以当作基的又一条等价刻画。

过渡矩阵的作用是把坐标在新旧基之间换算。由于 $A$ 的列是各新基向量关于旧基的坐标，若 $[x]_U$ 与 $[x]_W$ 分别是同一向量关于两组基的坐标，则它们通过 $A$ 相互联系，且 $A$ 可逆（因为两组基都独立）。

## 例子

在 $\mathbb{R}^2$ 中取标准基 $U=\left\{\begin{bmatrix}1\\0\end{bmatrix},\begin{bmatrix}0\\1\end{bmatrix}\right\}$ 与新基 $W=\left\{w_1=\begin{bmatrix}1\\1\end{bmatrix}, w_2=\begin{bmatrix}1\\-1\end{bmatrix}\right\}$。先写坐标：$w_1$ 关于 $U$ 的坐标即 $\begin{bmatrix}1\\1\end{bmatrix}$，$w_2$ 的坐标为 $\begin{bmatrix}1\\-1\end{bmatrix}$，故从 $W$ 到 $U$ 的过渡矩阵

\[
A=\begin{bmatrix}1 & 1\\ 1 & -1\end{bmatrix}.
\]

现在求 $x=\begin{bmatrix}3\\1\end{bmatrix}$ 关于 $W$ 的坐标。设 $x=c_1w_1+c_2w_2$，分量方程为 $c_1+c_2=3$，$c_1-c_2=1$，解得 $c_1=2$，$c_2=1$，即 $[x]_W=\begin{bmatrix}2\\1\end{bmatrix}$。而 $[x]_U=\begin{bmatrix}3\\1\end{bmatrix}$，验证 $A[x]_W=\begin{bmatrix}1&1\\1&-1\end{bmatrix}\begin{bmatrix}2\\1\end{bmatrix}=\begin{bmatrix}3\\1\end{bmatrix}=[x]_U$，与过渡关系一致。

## 相关

- [基与维数](basis-and-dimension.md)
- [零空间、列空间与基的求法](nullspace-and-columnspace.md)
- [线性无关与线性相关](linear-independence.md)
