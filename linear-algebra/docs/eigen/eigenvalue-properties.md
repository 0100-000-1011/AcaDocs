# 特征值的运算性质、迹与行列式

> 特征值与二次型 · 特征值与特征向量  
> 对应讲义：第 22 章 §3、§4  
> 原始讲义：[第 22 章 PDF](../assets/files/Lecture%20Notes/chapter%2022.pdf)

特征值把矩阵的乘法变成一个数，于是关于 $A$ 的运算几乎都能翻译成关于 $\lambda$ 的运算。这一页汇总几条常用的翻译表，以及两个便于验算的守恒量。

## 定义

设 $A\in\mathbb{R}^{n\times n}$。

- $A$ 的**迹**定义为对角元之和：$\operatorname{tr}(A)=\sum_{i=1}^n a_{ii}$。
- 把 $p_A(\lambda)$ 的 $n$ 个根（按代数重数计）记为 $\lambda_1,\dots,\lambda_n$，它们是 $A$ 的全部特征值。

## 要点与性质

**幂：$A^kx=\lambda^k x$。** 由 $Ax=\lambda x$ 反复左乘 $A$ 即得，对 $k=1,2,3,\dots$ 都成立。这意味着 $A^k$ 的特征值是 $\lambda^k$，特征向量不变。指数的「爆炸」行为正是差分方程与马尔可夫链收敛性分析的出发点。

**数乘与多项式。** $\alpha x$ 仍是 $\lambda$ 的特征向量，$(\alpha A)$ 的特征值是 $\alpha\lambda$。更一般地，对任何多项式 $q$，$q(A)$ 的特征值是 $q(\lambda)$，特征向量仍是 $x$——因为 $q(A)x=q(\lambda)x$ 逐项成立。

**逆：$1/\lambda$。** 设 $A$ 非奇异、$Ax=\lambda x$。若 $\lambda=0$ 则 $Ax=0$ 有非零解，与可逆矛盾，故 $\lambda\ne0$。于是

\[
A^{-1}x=\frac{1}{\lambda}x,
\]

即 $A^{-1}$ 的特征值为 $1/\lambda$，特征向量相同。这也说明「$0$ 是特征值 $\iff$ $A$ 奇异」，是同一件事的两种说法。

**转置：特征值不变。** $\det(A^T-\lambda I)=\det((A-\lambda I)^T)=\det(A-\lambda I)$，故 $p_{A^T}=p_A$，特征值（含重数）完全相同。但**特征向量一般会变**，这是常见的错误来源。

**相似：特征多项式不变。** 若 $B=S^{-1}AS$，则

\[
p_B(\lambda)=\det(S^{-1}AS-\lambda I)=\det\big(S^{-1}(A-\lambda I)S\big)=\det(S^{-1})\det(A-\lambda I)\det(S)=\det(A-\lambda I)=p_A(\lambda).
\]

所以相似矩阵有相同特征值、相同迹、相同行列式。反向不成立：特征多项式相同并不表示相似。

**互异特征值的特征向量线性无关。** 若 $x_1,\dots,x_k$ 分别对应互不相同的 $\lambda_1,\dots,\lambda_k$，则它们线性无关。证明用归纳：设 $\sum\alpha_ix_i=0$，左乘 $(A-\lambda_kI)$ 可把最后一项消掉，得 $\sum_{i<k}\alpha_i(\lambda_i-\lambda_k)x_i=0$，由归纳假设各 $\alpha_i=0$，最后一个也随之为 $0$。这条定理是可对角化的充分条件。

**和与积：$\sum\lambda_i=\operatorname{tr}(A)$，$\prod\lambda_i=\det(A)$。** 比较 $p_A(\lambda)=\det(A-\lambda I)$ 的展开式中 $\lambda^{n-1}$ 与常数项即可。这是最实用的两个验算公式：算完特征值立刻核对，能挡掉大量算术错误。

## 例子

取

\[
A=\begin{bmatrix}4&1\\ 2&3\end{bmatrix}.
\]

$p_A(\lambda)=\lambda^2-7\lambda+10$，根为 $\lambda_1=5$、$\lambda_2=2$。核对：$5+2=7=\operatorname{tr}A$，$5\cdot2=10=\det A=12-2$。

于是：$A^{-1}$ 的特征值是 $1/5,1/2$；$A^3$ 的特征值是 $125,8$；$A^2-3A+2I$ 的特征值是 $25-15+2=12$ 与 $4-6+2=0$。最后一个结果值得注意：$\lambda=2$ 使该多项式为零，意味着 $(A^2-3A+2I)$ 奇异。

换个角度验证转置的陷阱：$A^T=\begin{bmatrix}4&2\\ 1&3\end{bmatrix}$ 的特征值仍是 $5,2$，但 $A$ 对 $\lambda=5$ 的特征向量是 $(1,1)^T$，而 $A^T$ 对 $\lambda=5$ 的是 $(2,1)^T$——不同。

## 相关

- [特征值、特征向量与特征方程](eigenvalues-and-characteristic-equation.md)
- [可对角化条件与特征向量基](diagonalization.md)
- [相似与矩阵表示](../lt/similarity.md)
