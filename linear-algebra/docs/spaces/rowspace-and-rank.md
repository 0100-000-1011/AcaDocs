# 行空间与秩

> 向量空间 · 四个基本子空间与秩  
> 对应讲义：第 12 章 §1、§3  
> 原始讲义：[第 12 章 PDF](../assets/files/Lecture%20Notes/chapter%2012.pdf)

列空间取自矩阵的列，行空间取自矩阵的行，两者的地位看上去并不对称，但它们的维数竟然总相等。这个共同的数就是秩，它衡量矩阵携带了多少独立信息。本页说明行空间的定义与它和转置的关系，并说明行变换为什么保持行空间却会破坏列空间。

## 定义

设 $A \in \mathbb{R}^{m\times n}$，把它的各行写成 $1\times n$ 的行向量，转置后得到 $\mathbb{R}^n$ 中的 $m$ 个向量。这些向量的生成空间称为 $A$ 的**行空间**，记作 $\operatorname{row}(A)$（§ 12.1）。它是 $\mathbb{R}^n$ 的子空间。

对 $A \in \mathbb{R}^{m\times n}$，$\dim(\operatorname{col}(A))$ 称为**列秩**，$\dim(\operatorname{row}(A))$ 称为**行秩**（§ 12.3）。若 $\operatorname{rank}(A)=\min\{m,n\}$，即秩取到可能的最大值，则称 $A$ 为**满秩**。

## 要点与性质

行空间与列空间通过转置互换：$\operatorname{row}(A)=\operatorname{col}(A^{T})$，$\operatorname{col}(A)=\operatorname{row}(A^{T})$（§ 12.1）。所以凡是对列空间成立的结论，转置后立刻给出行空间的对应版本。

行变换保持行空间：若 $A\sim B$，则 $\operatorname{row}(A)=\operatorname{row}(B)$（§ 12.1）。理由是对每一类初等行变换，$B$ 的每一行都是 $A$ 的行的线性组合，反过来也行；于是两个行集合互相生成同一空间。但行变换**不**保持列空间，一般只有 $\operatorname{col}(A)\neq\operatorname{col}(B)$。这正是求列空间基时必须回到原矩阵、而求行空间基可以直接用 RREF 的原因。

由此得到行空间的求法：把 $A$ 化为 RREF $B$，$B$ 的非零行（即主元行）转置后构成 $\operatorname{row}(A)$ 的基（§ 12.1）。行秩与列秩相等，故统称为 $A$ 的**秩**，记作 $\operatorname{rank}(A)$（§ 12.3）。于是 $\operatorname{rank}(A)=\operatorname{rank}(A^{T})$，且 $\operatorname{rank}(A)\le\min\{m,n\}$。

## 例子

取

\[
A=\begin{bmatrix}1&2&3\\2&4&7\\1&2&4\end{bmatrix}.
\]

$R_2\to R_2-2R_1$ 后得 $(0,0,1)$，$R_3\to R_3-R_1$ 后得 $(0,0,1)$，再相消并回代，RREF 为

\[
B=\begin{bmatrix}1&2&0\\0&0&1\\0&0&0\end{bmatrix}.
\]

非零行两个，故 $\operatorname{row}(A)$ 的基为 $(1,2,0)^{T}$ 与 $(0,0,1)^{T}$，$\operatorname{rank}(A)=2$。列空间方面，主元在第 1、3 列，故 $\operatorname{col}(A)$ 的基是 $A$ 的第 1、3 列，维数同样是 2——行秩等于列秩在这里得到验证。秩 $2<3=\min\{3,3\}$，因此 $A$ 不是满秩，也就是奇异。

## 相关

- [零空间、列空间与基的求法](nullspace-and-columnspace.md)
- [秩-零度定理](rank-nullity.md)
- [基与维数](basis-and-dimension.md)
