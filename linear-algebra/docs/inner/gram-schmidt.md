# Gram–Schmidt 正交化

> 正交性与内积空间 · Gram-Schmidt 与 QR 分解  
> 对应讲义：第 21 章 §1  
> 原始讲义：[第 21 章 PDF](../assets/files/Lecture%20Notes/chapter%2021.pdf)

标准正交基好用，但我们手上的基通常不是标准正交的。Gram–Schmidt 的算法作用是：给它一组任意基，还你一组标准正交基，并且逐项保持张成空间不变。

## 定义

设 $\{u_1,\dots,u_n\}$ 是内积空间 $V$ 的一组基。按下列递推构造：

\[
v_1=\frac{u_1}{\lVert u_1\rVert},
\]

对 $i=2,\dots,n$，

\[
r_i=u_i-\sum_{j=1}^{i-1}\langle u_i,v_j\rangle\,v_j,\qquad v_i=\frac{r_i}{\lVert r_i\rVert}.
\]

得到的 $\{v_1,\dots,v_n\}$ 是标准正交集。之所以要 $\lVert r_i\rVert\ne0$，是因为 $u_i$ 不在 $u_1,\dots,u_{i-1}$ 的张成里——这正是「原组是基」所保证的。

## 要点与性质

**逐项保持张成。** 关键不变式是

\[
\operatorname{span}(u_1,\dots,u_i)=\operatorname{span}(v_1,\dots,v_i),\quad i=1,\dots,n.
\]

归纳看得最清楚：$r_i$ 与 $u_i$ 只差一个落在 $\operatorname{span}(v_1,\dots,v_{i-1})$ 里的向量，所以把 $u_i$ 换进来或换出去，张成不变；$v_i$ 与 $r_i$ 只差一个非零倍数，同样不影响张成。

**为什么要减掉全部旧方向。** 只减去 $\langle u_2,v_1\rangle v_1$ 时，$r_2$ 已与 $v_1$ 正交；处理 $u_3$ 时要同时减去在 $v_1$ 和 $v_2$ 两个方向上的分量，否则 $r_3$ 会与 $v_2$ 不正交。递推里那个求和就是「一次性把前面所有方向都投影掉」。

**与投影定理的关系。** $\sum_{j<i}\langle u_i,v_j\rangle v_j$ 正是 $u_i$ 在子空间 $W_{i-1}=\operatorname{span}(v_1,\dots,v_{i-1})$ 上的正交投影：因为 $\{v_j\}$ 是 $W_{i-1}$ 的标准正交基，投影公式就退化成这个和。于是 $r_i$ 是残差，$r_i\perp W_{i-1}$。Gram–Schmidt 每步都在做一次投影，只是做得很便宜。

**数值上并不理想。** 这个「经典」形式在浮点下会丢失正交性（新向量与旧向量出现非零内积）。实际计算用 Modified Gram–Schmidt（每次减去后立即更新后续向量）或 Householder 变换，后者更稳定。但理论上它给出干净的构造性证明：**每个有限维内积空间都有标准正交基**。

## 例子

在 $\mathbb{R}^3$ 中取 $u_1=(1,1,0)^T$，$u_2=(1,0,1)^T$，$u_3=(0,1,1)^T$。先看是否线性无关：行列式为 $-2\ne0$，是基。

第一步：$\lVert u_1\rVert=\sqrt2$，$v_1=\frac{1}{\sqrt2}(1,1,0)^T$。

第二步：$\langle u_2,v_1\rangle=\frac{1}{\sqrt2}(1+0+0)=\frac{1}{\sqrt2}$，于是

\[
r_2=(1,0,1)^T-\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}(1,1,0)^T=(1,0,1)^T-\tfrac12(1,1,0)^T=\left(\tfrac12,-\tfrac12,1\right)^T .
\]

$\lVert r_2\rVert=\sqrt{\tfrac14+\tfrac14+1}=\sqrt{\tfrac32}$，故

\[
v_2=\sqrt{\tfrac23}\left(\tfrac12,-\tfrac12,1\right)^T=\frac{1}{\sqrt6}(1,-1,2)^T .
\]

第三步：$\langle u_3,v_1\rangle=\frac{1}{\sqrt2}(0+1+0)=\frac{1}{\sqrt2}$，$\langle u_3,v_2\rangle=\frac{1}{\sqrt6}(0-1+2)=\frac{1}{\sqrt6}$，于是

\[
r_3=(0,1,1)^T-\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}(1,1,0)^T-\frac{1}{\sqrt6}\cdot\frac{1}{\sqrt6}(1,-1,2)^T .
\]

第一项减去 $\tfrac12(1,1,0)^T$，第二项减去 $\tfrac16(1,-1,2)^T$：

\[
r_3=\left(0-\tfrac12-\tfrac16,\ 1-\tfrac12+\tfrac16,\ 1-0-\tfrac13\right)^T=\left(-\tfrac23,\ \tfrac23,\ \tfrac23\right)^T .
\]

$\lVert r_3\rVert=\sqrt{\tfrac49\cdot3}=\sqrt{\tfrac43}=\tfrac{2}{\sqrt3}$，所以 $v_3=\frac{\sqrt3}{2}\cdot\frac23(-1,1,1)^T=\frac{1}{\sqrt3}(-1,1,1)^T$。

三个向量两两内积为零、长度为一，验证通过；顺带得到一个有用的副产品：$v_1,v_2,v_3$ 的公共方向组合出的矩阵是正交矩阵。

## 相关

- [正交集、标准正交集与标准正交基](orthonormal-sets-and-bases.md)
- [QR 分解与窄 QR 分解](qr-decomposition.md)
- [内积公理、范数与 Cauchy–Schwarz 不等式](inner-product-spaces.md)
