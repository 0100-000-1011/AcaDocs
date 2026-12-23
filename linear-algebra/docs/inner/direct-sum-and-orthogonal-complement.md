# 直和分解与二次正交补

> 正交性与内积空间 · 点积、正交与投影  
> 对应讲义：第 19 章 §1  
> 原始讲义：[第 19 章 PDF](../assets/files/Lecture%20Notes/chapter%2019.pdf)

有了正交补，$\mathbb{R}^n$ 可以被干净地劈成两半：$V$ 与 $V^\perp$。这一页说明这种「劈法」的准确含义（直和），以及再取一次正交补会回到原空间。

## 定义

设 $U,W$ 是向量空间 $V$ 的子空间。若每个 $x\in V$ 都能**唯一**地写成

\[
x=y+z,\qquad y\in U,\ z\in W,
\]

则称 $V$ 是 $U$ 与 $W$ 的**直和**（direct sum），记

\[
V=U\oplus W .
\]

关键字是「唯一」。只要求「能写成」是普通的和 $V=U+W$；要求表示唯一，才排除两个子空间有非零交集的情形。事实上

\[
V=U\oplus W \iff V=U+W \text{ 且 } U\cap W=\{0\}.
\]

## 要点与性质

**正交补给出直和。** 对 $\mathbb{R}^n$ 的任意子空间 $V$，

\[
\mathbb{R}^n=V\oplus V^\perp .
\]

证明分两步。存在性：取 $V$ 的一组正交基，把 $x$ 投影到 $V$ 上得 $y$，则 $x-y\perp V$，故 $x=y+(x-y)$ 且 $x-y\in V^\perp$。唯一性：若 $y_1+z_1=y_2+z_2$，则 $y_1-y_2=z_2-z_1\in V\cap V^\perp=\{0\}$。这一步用的正是上一页的「正交子空间只交于零」。

**二次正交补回到自身。**

\[
(V^\perp)^\perp=V .
\]

一个方向是显然的：$x\in V$ 与 $V^\perp$ 中每个向量正交，故 $x\in(V^\perp)^\perp$，即 $V\subseteq(V^\perp)^\perp$。另一方向靠维数：由 $\dim V+\dim V^\perp=n$ 与 $\dim V^\perp+\dim(V^\perp)^\perp=n$，两式相减得 $\dim V=\dim(V^\perp)^\perp$。同维数 + 包含关系，得等号。

注意这条对**有限维**子空间才成立；无穷维空间里 $(V^\perp)^\perp$ 可能严格大于 $V$ 的闭包。

**直和让坐标唯一。** 一旦 $\mathbb{R}^n=V\oplus V^\perp$，每个向量 $x$ 就有了唯一的「$V$ 分量 + 垂直分量」。这正是最小二乘的出发点：方程 $Ax=b$ 一般无解，但可以把 $b$ 拆成 $\operatorname{col}(A)$ 内的部分与垂直部分，前者可解，后者是最小残差。

## 例子

取 $V=\operatorname{span}\{(1,1,0)^T\}$ 于 $\mathbb{R}^3$。$V^\perp$ 是方程 $x_1+x_2=0$ 的解空间，维数 $2$，基可取 $(1,-1,0)^T$、$(0,0,1)^T$。

取 $x=(3,1,5)^T$。它在 $V$ 上的分量是投影

\[
y=\frac{x\cdot (1,1,0)^T}{\lVert (1,1,0)^T\rVert^2}(1,1,0)^T=\frac{4}{2}(1,1,0)^T=(2,2,0)^T,
\]

垂直分量为 $z=x-y=(1,-1,5)^T$。检验：$z\cdot(1,1,0)^T=1-1=0$，确实落在 $V^\perp$。于是

\[
(3,1,5)^T=\underbrace{(2,2,0)^T}_{\in V}+\underbrace{(1,-1,5)^T}_{\in V^\perp},
\]

表示唯一。再取一次正交补：$V^\perp$ 的正交补由「与 $(1,-1,0)^T$ 和 $(0,0,1)^T$ 都正交」决定，即 $x_1-x_2=0$ 且 $x_3=0$，解空间正是 $\operatorname{span}\{(1,1,0)^T\}=V$。

## 相关

- [正交子空间与正交补](orthogonal-subspaces.md)
- [最小二乘与正规方程](least-squares.md)
- [基与维数](../spaces/basis-and-dimension.md)
