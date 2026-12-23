# 相似矩阵与基变换

> 线性变换 · 矩阵表示与相似  
> 对应讲义：第 17 章 §3  
> 原始讲义：[第 17 章 PDF](../assets/files/Lecture%20Notes/chapter%2017.pdf)

同一个线性变换换成另一组基来描述，矩阵就随之改变。这些看似不同的矩阵描述同一个对象，理应共享一切与变换本身有关的量：秩、行列式、迹、特征值。把它们归为一类就是相似矩阵；连接它们的可逆矩阵，本质上是坐标换算的账本。

## 定义

设 $L:V\to V$，$V$ 有两组基 $P=\{\gamma_1,\ldots,\gamma_n\}$ 与 $Q=\{\delta_1,\ldots,\delta_n\}$。若在 $P$ 下 $[L(v)]_P=A[v]_P$，在 $Q$ 下 $[L(v)]_Q=B[v]_Q$，并设 $S$ 是把 $P$-坐标换成 $Q$-坐标的矩阵，即对一切 $v$ 有

\[
[v]_Q=S\,[v]_P,
\]

则两组矩阵满足（§ 17.3）

\[
B=S\,A\,S^{-1}.
\]

若存在可逆矩阵 $S$ 使 $B=SAS^{-1}$，则称 $A$ 与 $B$ **相似**，记作 $A\sim B$（§ 17.3）。

上文用的是 $B=SAS^{-1}$ 这一写法，其中 $S$ 把 $P$-坐标送到 $Q$-坐标。有些教材把方向反过来，令 $S$ 把 $Q$-坐标送到 $P$-坐标，此时结论写成 $B=S^{-1}AS$。两种写法差一个取逆，说的是同一件事；本页统一采用 $B=SAS^{-1}$，并始终按"$S$：$P$-坐标 $\to$ $Q$-坐标"理解。

## 要点与性质

推导只有三行，但三行都要说清方向。由 $[v]_Q=S[v]_P$ 与 $[L(v)]_Q=S[L(v)]_P$（同一个 $S$，因为换算只依赖向量，不依赖它是 $v$ 还是 $L(v)$），代入 $Q$ 下的关系得

\[
B\,S\,[v]_P=[L(v)]_Q=S\,[L(v)]_P=S\,A\,[v]_P.
\]

对一切 $[v]_P$ 成立，故 $BS=SA$。$S$ 可逆（两组基都线性无关，换算矩阵必可逆），两边右乘 $S^{-1}$ 即得 $B=SAS^{-1}$。

相似是等价关系：自反（取 $S=I$）、对称（$B=SAS^{-1}$ 给出 $A=S^{-1}BS$）、传递（$B=S_1AS_1^{-1}$、$C=S_2BS_2^{-1}$ 给出 $C=(S_2S_1)A(S_2S_1)^{-1}$）。这保证"按相似分类"合法。

最实用的一点是相似不变性。由 $B=SAS^{-1}$ 与行列式的乘性，

\[
\det B=\det S\cdot\det A\cdot\det S^{-1}=\det A.
\]

同理 $B^k=SA^kS^{-1}$，故迹、秩、特征多项式都相同——后者因 $\det(\lambda I-B)=\det(S(\lambda I-A)S^{-1})=\det(\lambda I-A)$。反过来，行列式或迹不同就足以断定两矩阵不相似。

## 例子

取矩阵 $A=\begin{bmatrix}2&1\\1&-1\end{bmatrix}$，它对应变换 $L(x,y)=(2x+y,\ x-y)$。令 $P$ 为标准基，$Q=\left\{v_1=\begin{bmatrix}1\\1\end{bmatrix},\ v_2=\begin{bmatrix}1\\-1\end{bmatrix}\right\}$。$P$-坐标到 $Q$-坐标的换算矩阵满足 $[v]_Q=S[v]_P$；由于 $[v]_P$ 就是 $v$ 本身、而 $v=[v]_Q$ 的系数需解方程，可得

\[
S=\begin{bmatrix}0.5&0.5\\0.5&-0.5\end{bmatrix},\qquad S^{-1}=\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
\]

直接计算

\[
SAS^{-1}=\begin{bmatrix}0.5&0.5\\0.5&-0.5\end{bmatrix}\begin{bmatrix}2&1\\1&-1\end{bmatrix}\begin{bmatrix}1&1\\1&-1\end{bmatrix}=\begin{bmatrix}1.5&1.5\\1.5&-0.5\end{bmatrix}=B.
\]

两矩阵行列式均为 $-3$，迹均为 $1$，与相似不变性吻合；而 $\begin{bmatrix}1&0\\0&-3\end{bmatrix}$ 与 $A$ 不相似，因为它的迹是 $-2\ne 1$。

## 相关

- [线性变换的矩阵表示](matrix-representation.md)
- [坐标向量与过渡矩阵](../spaces/coordinates-and-transition.md)
- [特征值与特征方程](../eigen/eigenvalues-and-characteristic-equation.md)
