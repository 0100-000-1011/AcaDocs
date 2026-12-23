# 秩-零度定理

> 向量空间 · 四个基本子空间与秩  
> 对应讲义：第 12 章 §4  
> 原始讲义：[第 12 章 PDF](../assets/files/Lecture%20Notes/chapter%2012.pdf)

一个 $m\times n$ 矩阵的列只有 $n$ 个，行变换能压缩掉的只是它们的冗余。压缩得越狠（秩越小），被压到零的输入就越多（零度越大）。秩-零度定理把这种此消彼长的关系写成一个精确的等式，它是全书中最常用的一句"守恒律"。

## 定义

设 $A \in \mathbb{R}^{m\times n}$。零空间 $\operatorname{null}(A)$ 的维数称为 $A$ 的**零度**，记作 $n(A)$，即 $n(A)=\dim(\operatorname{null}(A))$（§ 12.4）。秩 $\operatorname{rank}(A)$ 则是列空间（等价地行空间）的维数（§ 12.3）。

## 要点与性质

核心结论：若 $A \in \mathbb{R}^{m\times n}$，则

\[
n(A)+\operatorname{rank}(A)=n .
\]

注意等式右边是**列数** $n$，与行数 $m$ 无关（§ 12.4）。这与直觉相符：零空间落在 $\mathbb{R}^n$ 里，列空间虽然落在 $\mathbb{R}^m$ 里，其维数却仍被 $n$ 个列向量的"有效个数"限制。

证明只需数 RREF 里的两类列。设 RREF 有 $r$ 个主元，则主元列恰好 $r$ 个，且它们构成 $\operatorname{col}(A)$ 的基，故 $\operatorname{rank}(A)=r$。其余 $n-r$ 列是自由列，每个自由变量对应解空间的一个参数、一个基向量，故 $n(A)=n-r$。两式相加即得结论。这也说明秩与零度都是行化简的副产品，无需另外计算。

几条常用推论值得记下。若 $A$ 为 $n\times n$，则 $A$ 非奇异当且仅当 $n(A)=0$，即零空间只有零元，此时 $\operatorname{rank}(A)=n$。若 $m<n$，则 $n-r\ge n-m>0$，齐次方程必有非零解；若 $m>n$，则列向量不可能张成整个 $\mathbb{R}^m$。

## 例子

取

\[
A=\begin{bmatrix}1&2&1&0\\2&4&0&2\\3&6&1&2\end{bmatrix}\in\mathbb{R}^{3\times 4}.
\]

行化简：$R_2\to R_2-2R_1$ 得 $(0,0,-2,2)$，$R_3\to R_3-3R_1$ 得 $(0,0,-2,2)$，两者相消；再把第 2 行乘 $-\frac12$ 并消去第 1 行的对应项，得 RREF

\[
\begin{bmatrix}1&2&0&1\\0&0&1&-1\\0&0&0&0\end{bmatrix}.
\]

主元 2 个，故 $\operatorname{rank}(A)=2$；列数 $n=4$，故 $n(A)=4-2=2$。直接验证：自由变量 $x_2=s$、$x_4=t$ 给出

\[
\mathbf{x}=s\begin{bmatrix}-2\\1\\0\\0\end{bmatrix}+t\begin{bmatrix}-1\\0\\1\\1\end{bmatrix},
\]

两个基向量线性无关，零度确为 2。由于 $n=4>m=3$，齐次方程必然有非零解，这里也确实如此。

## 相关

- [零空间、列空间与基的求法](nullspace-and-columnspace.md)
- [行空间与秩](rowspace-and-rank.md)
- [核、像与单射满射](../lt/kernel-and-image.md)
