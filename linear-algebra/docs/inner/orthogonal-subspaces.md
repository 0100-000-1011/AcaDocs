# 正交子空间与正交补

> 正交性与内积空间 · 点积、正交与投影  
> 对应讲义：第 18 章 §3、§4  
> 原始讲义：[第 18 章 PDF](../assets/files/Lecture%20Notes/chapter%2018.pdf)

点积用来判断两个向量是否垂直；这一页把「垂直」升级成子空间之间的关系，并给出线性代数里最重要的一组分解：零空间与行空间、列空间与左零空间互为正交补。

## 定义

设 $V,W$ 是 $\mathbb{R}^n$ 的子空间。若对一切 $x\in V$、$y\in W$ 都有 $x\perp y$，称 $V$ 与 $W$ **正交**，记 $V\perp W$。

对给定的 $V\subseteq\mathbb{R}^n$，所有与 $V$ 中每个向量都正交的向量组成 $V$ 的**正交补**（orthogonal complement），记 $V^\perp$：

\[
V^\perp=\{y\in\mathbb{R}^n : x\cdot y=0,\ \forall x\in V\}.
\]

它是满足 $V\perp W$ 的**最大**子空间——任何与 $V$ 正交的 $W$ 都含于 $V^\perp$ 之内。

## 要点与性质

**正交子空间只交于零。** 若 $V\perp W$，则 $V\cap W=\{\vec 0\}$。理由很短：$z\in V\cap W$ 时 $z\perp z$，于是 $\lVert z\rVert^2=z\cdot z=0$，故 $z=0$。这条性质是后面「直和」的前提。

**正交补是子空间。** $V^\perp$ 对加法与数乘封闭：若 $y_1,y_2\perp x$，则 $(y_1+y_2)\cdot x=0$，$(\alpha y_1)\cdot x=0$。所以 $V^\perp$ 自身也是子空间，可以谈它的维数。

**四个基本子空间定理。** 设 $A\in\mathbb{R}^{m\times n}$，则

\[
\operatorname{null}(A)=\operatorname{row}(A)^\perp .
\]

原因是 $Ax=0$ 逐行展开就是「$x$ 与 $A$ 的每一行正交」，而 $A$ 的行张成 $\operatorname{row}(A)$。对 $A^T$ 用同一结论，得到 $\operatorname{null}(A^T)=\operatorname{col}(A)^\perp$，即左零空间是列空间的正交补。

**维数互补。** 对 $\mathbb{R}^n$ 的任意子空间 $V$，

\[
\dim V+\dim V^\perp=n .
\]

对矩阵则有 $\dim\operatorname{row}(A)+\dim\operatorname{row}(A)^\perp=n$，这正是秩–零度定理的几何形式：$\dim\operatorname{row}(A)=\operatorname{rank}(A)$，$\dim\operatorname{row}(A)^\perp=\dim\operatorname{null}(A)=n(A)$。

**拼起来就是全空间的一组基。** 若 $\{a_1,\dots,a_r\}$ 是 $V$ 的基，$\{b_1,\dots,b_s\}$ 是 $V^\perp$ 的基，则 $\{a_1,\dots,a_r,b_1,\dots,b_s\}$ 是 $\mathbb{R}^n$ 的基，共 $r+s=n$ 个。这条把「维数之和为 $n$」升级为「基可以直接拼」。

## 例子

取 $A=\begin{bmatrix}1&2&3\\2&4&6\end{bmatrix}$。两行成比例，$\operatorname{rank}(A)=1$，$\operatorname{row}(A)=\operatorname{span}\{(1,2,3)^T\}$。于是 $\operatorname{null}(A)=\operatorname{row}(A)^\perp$ 是方程 $x_1+2x_2+3x_3=0$ 的解空间，维数 $3-1=2$，一组基可取 $(-2,1,0)^T$、$(-3,0,1)^T$。三个向量

\[
(1,2,3)^T,\quad (-2,1,0)^T,\quad (-3,0,1)^T
\]

两两正交吗？第一与第二：$-2+2+0=0$；第一与第三：$-3+0+3=0$；第二与第三：$6+0+0=6\ne0$。所以 $V$ 与 $V^\perp$ 互相正交，但 $V^\perp$ 内部的两个基向量不必正交——正交补只保证「跨空间」正交。要空间内部也正交，需要用 Gram–Schmidt。

## 相关

- [点积、范数与正交投影](dot-product-and-orthogonality.md)
- [直和分解与二次正交补](direct-sum-and-orthogonal-complement.md)
- [零空间、列空间与基的求法](../spaces/nullspace-and-columnspace.md)
