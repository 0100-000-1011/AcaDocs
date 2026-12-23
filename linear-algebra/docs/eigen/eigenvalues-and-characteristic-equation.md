# 特征值、特征向量与特征方程

> 特征值与二次型 · 特征值与特征向量  
> 对应讲义：第 22 章 §1、§2  
> 原始讲义：[第 22 章 PDF](../assets/files/Lecture%20Notes/chapter%2022.pdf)

乘法 $Ax$ 一般既改长度又改方向。但对某些特殊的 $x$，乘法只改长度、不改方向——这样的方向叫特征向量，缩放倍数叫特征值。它们刻画了一个线性变换的「主轴」。

## 定义

设 $A\in\mathbb{R}^{n\times n}$。若存在**非零**向量 $x\in\mathbb{R}^n$ 与实数 $\lambda$ 使

\[
Ax=\lambda x,
\]

则称 $\lambda$ 是 $A$ 的**特征值**，$x$ 是 $A$ 对应于 $\lambda$ 的**特征向量**。

把等式移项：$(A-\lambda I)x=0$，即 $x\in\operatorname{Null}(A-\lambda I)$。要它有非零解，等价于 $A-\lambda I$ 奇异：

\[
\det(A-\lambda I)=0 .
\]

这叫 $A$ 的**特征方程**，左端的 $\det(A-\lambda I)$ 是 $A$ 的**特征多项式** $p_A(\lambda)$，它是 $\lambda$ 的 $n$ 次多项式。

## 要点与性质

**特征值与特征方程等价。** $\lambda$ 是特征值 $\iff$ $\det(A-\lambda I)=0$。证明只是把上面两步倒过来：$A-\lambda I$ 奇异 $\iff$ 存在非零 $x$ 使 $(A-\lambda I)x=0$ $\iff$ $Ax=\lambda x$。这条定理把求特征值变成解方程。

**求法两步走。** 先解 $p_A(\lambda)=0$ 得所有特征值（含重数）；再对每个 $\lambda$ 解齐次方程组 $(A-\lambda I)x=0$，取非零解即特征向量。第二步永远要解方程组，因此特征向量必然是一个子空间（去掉零）而非单个向量。

**特征向量不唯一。** 若 $x$ 是特征向量，则对任意 $\alpha\ne0$，$A(\alpha x)=\alpha Ax=\alpha\lambda x=\lambda(\alpha x)$，故 $\alpha x$ 也是。更一般地，$\operatorname{Null}(A-\lambda I)$ 中每个非零向量都是，这个子空间叫 $\lambda$ 的**特征空间**。所以「求特征向量」实际是求特征空间的一组基。

**重数与几何重数。** 若 $\lambda_0$ 在 $p_A$ 中是 $k$ 重根，称其**代数重数**为 $k$；$\dim\operatorname{Null}(A-\lambda_0 I)$ 叫**几何重数**。总有 $1\le$ 几何重数 $\le$ 代数重数，两者不等时 $A$ 不可对角化——这正是后面「可对角化」一节的核心判据。

**迹与行列式可以先做验算。** 对 $2\times2$ 的 $A=\begin{bmatrix}a&b\\ c&d\end{bmatrix}$，$p_A(\lambda)=\lambda^2-(a+d)\lambda+(ad-bc)$。所以两个特征值之和等于迹、之积等于行列式。算出特征值后回头核对这两条，是廉价的自检。

## 例子

取

\[
A=\begin{bmatrix}3&1\\ 0&2\end{bmatrix}.
\]

上三角矩阵的特征值就是对角元：$\lambda_1=3$、$\lambda_2=2$。用特征方程验证：$\det(A-\lambda I)=(3-\lambda)(2-\lambda)$，根正是 $3,2$；迹 $5=3+2$，行列式 $6=3\cdot2$，两条都对。

对 $\lambda=3$：$A-3I=\begin{bmatrix}0&1\\ 0&-1\end{bmatrix}$，方程组 $x_2=0$，特征向量取 $(1,0)^T$。

对 $\lambda=2$：$A-2I=\begin{bmatrix}1&1\\ 0&0\end{bmatrix}$，方程 $x_1+x_2=0$，特征向量取 $(1,-1)^T$。

注意到对 $\lambda=3$ 的解空间是 $x$ 轴，对 $\lambda=2$ 的是直线 $x_1+x_2=0$，几何重数都是 $1$，加起来正好 $2$，所以 $A$ 可对角化。

再看一个反例：

\[
B=\begin{bmatrix}1&1\\ 0&1\end{bmatrix}.
\]

$p_B(\lambda)=(1-\lambda)^2$，$\lambda=1$ 是二重根。但 $B-I=\begin{bmatrix}0&1\\ 0&0\end{bmatrix}$ 的零空间只有 $\operatorname{span}\{(1,0)^T\}$，几何重数 $1<2$。两个特征向量凑不出来，$B$ 不可对角化。

## 相关

- [特征值的运算性质、迹与行列式](eigenvalue-properties.md)
- [可对角化条件与特征向量基](diagonalization.md)
- [相似与矩阵表示](../lt/similarity.md)
