# 零空间、列空间与基的求法

> 向量空间 · 四个基本子空间与秩  
> 对应讲义：第 11 章 §1、§2、§3、§4  
> 原始讲义：[第 11 章 PDF](../assets/files/Lecture%20Notes/chapter%2011.pdf)

矩阵把向量搬来搬去，值得追问两个问题：哪些向量被搬到零，以及所有可能的输出是什么。前者是零空间，后者是列空间。两者都是子空间，而且都能从同一个 RREF 里读出基，只是读法相反：零空间看自由变量，列空间看主元列。

## 定义

设 $A \in \mathbb{R}^{m\times n}$。集合 $\{\mathbf{x} \in \mathbb{R}^n : A\mathbf{x}=\emptyset\}$ 称为 $A$ 的**零空间**，记作 $\operatorname{null}(A)$（§ 11.1）。它就是齐次方程 $A\mathbf{x}=\emptyset$ 的解集，其中 $\emptyset$ 为零元，不是空集，因此它至少含 $\mathbf{x}=\emptyset$。

若 $A=[\mathbf{a}_1\ \cdots\ \mathbf{a}_n]$，则 $\operatorname{span}\{\mathbf{a}_1,\ldots,\mathbf{a}_n\}$ 称为 $A$ 的**列空间**，记作 $\operatorname{col}(A)$（§ 11.2）。

## 要点与性质

两者都是子空间：$\operatorname{null}(A)\subseteq\mathbb{R}^n$，$\operatorname{col}(A)\subseteq\mathbb{R}^m$（§ 11.1、§ 11.2）。零空间的封闭性来自 $A(\mathbf{x}+\mathbf{y})=A\mathbf{x}+A\mathbf{y}=\emptyset$ 与 $A(\alpha\mathbf{x})=\alpha A\mathbf{x}=\emptyset$；列空间作为一批向量的生成空间，其子空间身份是已知事实。

列空间刻画了方程的可解性：$A\mathbf{x}=\mathbf{b}$ 有解当且仅当 $\mathbf{b}\in\operatorname{col}(A)$（§ 11.2）。对可逆矩阵有更锐利的说法：$A$ 非奇异当且仅当 $\operatorname{null}(A)=\{\emptyset\}$（§ 11.1），即零空间退化为零元时 $A$ 才可逆。

求基的做法分两步。先把 $A$ 化为 RREF $B$，把 $B$ 的主元列记为第 $\ell_1,\ldots,\ell_k$ 列。对列空间，$\{A$ 的第 $\ell_1,\ldots,\ell_k$ 列$\}$ 就是 $\operatorname{col}(A)$ 的一组基（§ 11.4）——注意取的是原矩阵的列，因为行变换会改变列空间。这一步合法的依据是：行等价保持同一批列号的线性无关性（§ 11.4）。对零空间，则把 $A\mathbf{x}=\emptyset$ 的解写成参数向量形式 $\mathbf{x}=\sum_i x_i\mathbf{v}_i$，其中 $\{\mathbf{v}_i\}$ 自动是 $\operatorname{null}(A)$ 的基（§ 11.3）。

## 例子

取

$$
A=\begin{bmatrix}1&2&0&1\\0&0&1&3\\1&2&1&4\end{bmatrix}.
$$

$R_3\to R_3-R_1$ 后与第 2 行相消，得 RREF

$$
B=\begin{bmatrix}1&2&0&1\\0&0&1&3\\0&0&0&0\end{bmatrix}.
$$

主元在第 1、3 列，故 $\operatorname{col}(A)$ 的基是 $\begin{bmatrix}1\\0\\1\end{bmatrix}$ 与 $\begin{bmatrix}0\\1\\1\end{bmatrix}$，维数 2。零空间中 $x_2,x_4$ 自由，令 $x_2=s$、$x_4=t$，则 $x_1=-2s-t$、$x_3=-3t$，即

$$
\mathbf{x}=s\begin{bmatrix}-2\\1\\0\\0\end{bmatrix}+t\begin{bmatrix}-1\\0\\-3\\1\end{bmatrix},
$$

这两个向量构成 $\operatorname{null}(A)$ 的基，维数 2。

## 相关

- [行空间与秩](rowspace-and-rank.md)
- [秩-零度定理](rank-nullity.md)
- [子空间的判定](subspaces.md)
