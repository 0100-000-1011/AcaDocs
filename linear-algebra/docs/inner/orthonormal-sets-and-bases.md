# 正交集、标准正交集与标准正交基

> 正交性与内积空间 · 内积空间与标准正交基  
> 对应讲义：第 20 章 §3、§4  
> 原始讲义：[第 20 章 PDF](../assets/files/Lecture%20Notes/chapter%2020.pdf)

在一般基下求坐标要解线性方程组；在标准正交基下，坐标只是一个内积。这就是标准正交基值得花力气去构造的原因。

## 定义

设 $S=\{v_1,\dots,v_k\}$ 是内积空间中的非零向量组。

- 若对一切 $i\ne j$ 有 $\langle v_i,v_j\rangle=0$，称 $S$ 为**正交集**；
- 若正交集还满足 $\lVert v_i\rVert=1$（对每个 $i$），称 $S$ 为**标准正交集**；
- 若标准正交集同时是子空间 $W$ 的基，称它为 $W$ 的**标准正交基**。

把正交集单位化即得标准正交集：$\{v_1/\lVert v_1\rVert,\dots,v_k/\lVert v_k\rVert\}$。所以这两个概念只差一个缩放，本质上是同一件事。

## 要点与性质

**正交集必线性无关。** 设 $\alpha_1v_1+\cdots+\alpha_kv_k=\vec 0$，与 $v_i$ 取内积：

\[
\alpha_i\langle v_i,v_i\rangle=0 ,
\]

而 $\langle v_i,v_i\rangle=\lVert v_i\rVert^2>0$（这正是定义里要求 $v_i\ne\vec 0$ 的原因），故 $\alpha_i=0$ 对每个 $i$ 成立。由此，$n$ 维空间中 $n$ 个非零正交向量自动构成一组基。

反过来不成立：线性无关推不出正交，正交也推不出标准正交。取 $(1,0)^T,(1,1)^T$，线性无关但不正交；它们的长度也不都是 $1$。正交集只是一类特殊的线性无关组。

**标准正交基下的坐标就是内积。** 若 $\{u_1,\dots,u_n\}$ 是 $W$ 的标准正交基，$x\in W$ 写成 $x=x_1u_1+\cdots+x_nu_n$，则与 $u_i$ 取内积立刻消去其余项：

\[
x_i=\langle x,u_i\rangle .
\]

于是

\[
[x]_U=\begin{bmatrix}\langle x,u_1\rangle\\ \vdots\\ \langle x,u_n\rangle\end{bmatrix}.
\]

这是整个正交理论的计算引擎：投影、最小二乘、傅里叶系数，全是这个公式的变体。

**Fourier 展开视角。** 上式可写成 $x=\sum_i \langle x,u_i\rangle u_i$。每个 $\langle x,u_i\rangle u_i$ 就是 $x$ 在一条坐标轴上的分量，$\langle x,u_i\rangle$ 是「振幅」。对 $C[-\pi,\pi]$ 取标准正交系 $\{1/\sqrt{2\pi},\cos nx/\sqrt\pi,\sin nx/\sqrt\pi\}$，这些内积正是经典 Fourier 系数。

## 例子

在 $\mathbb{R}^3$ 中取

\[
u_1=\frac{1}{\sqrt2}(1,1,0)^T,\quad u_2=\frac{1}{\sqrt2}(1,-1,0)^T,\quad u_3=(0,0,1)^T .
\]

逐对检验：$\langle u_1,u_2\rangle=\frac12(1-1+0)=0$，$\langle u_1,u_3\rangle=0$，$\langle u_2,u_3\rangle=0$，各向量长度均为 $1$，所以这是 $\mathbb{R}^3$ 的标准正交基。

取 $x=(3,1,4)^T$，则

\[
\langle x,u_1\rangle=\frac{4}{\sqrt2}=2\sqrt2,\qquad \langle x,u_2\rangle=\frac{2}{\sqrt2}=\sqrt2,\qquad \langle x,u_3\rangle=4 .
\]

坐标为 $(2\sqrt2,\sqrt2,4)^T$。验算：$2\sqrt2u_1+\sqrt2u_2+4u_3=(2,2,0)+(1,-1,0)+(0,0,4)=(3,1,4)$，正确。若用原始基 $(1,0,0)^T,(1,1,0)^T,(0,0,1)^T$，则要解一个三元方程组——差别就在这里。

## 相关

- [内积公理、范数与 Cauchy–Schwarz 不等式](inner-product-spaces.md)
- [正交矩阵](orthogonal-matrices.md)
- [Gram–Schmidt 正交化](gram-schmidt.md)
