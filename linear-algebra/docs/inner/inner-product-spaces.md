# 内积公理、范数与 Cauchy–Schwarz 不等式

> 正交性与内积空间 · 内积空间与标准正交基  
> 对应讲义：第 20 章 §1、§2  
> 原始讲义：[第 20 章 PDF](../assets/files/Lecture%20Notes/chapter%2020.pdf)

点积只是 $\mathbb{R}^n$ 上的一个特例。把点积满足的三条性质抽出来，就得到抽象的**内积**；由此诱导的长度、夹角、正交等概念，在函数空间里照样成立。

## 定义

设 $V$ 是实向量空间。映射 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}$ 若满足

1. $\langle x,x\rangle\ge 0$，且 $\langle x,x\rangle=0$ 仅当 $x=\vec 0$；
2. $\langle x,y\rangle=\langle y,x\rangle$（对称）；
3. $\langle \alpha_1x_1+\alpha_2x_2,y\rangle=\alpha_1\langle x_1,y\rangle+\alpha_2\langle x_2,y\rangle$（对第一变量线性），

则称它是 $V$ 上的**内积**，$V$ 连同这个内积称**内积空间**。

由此定义**范数**

\[
\lVert x\rVert=\sqrt{\langle x,x\rangle},
\]

以及距离 $\lVert x-y\rVert$。由对称性与线性可得对第二变量也线性，所以内积实际上是双线性的。

**$\mathbb{R}^n$ 上的标准内积**是 $\langle x,y\rangle=x^Ty$。**$C[a,b]$ 上的标准内积**是

\[
\langle f,g\rangle=\int_a^b f(x)g(x)\,dx,
\]

它把「函数」看成无穷维向量，积分充当求和。

## 要点与性质

**正交。** 在 $\mathbb{R}^n$ 中 $x\perp y\iff x^Ty=0$；在一般内积空间中 $x\perp y\iff\langle x,y\rangle=0$。正交的定义随内积而变，这是重要的区别。

**勾股定理在内积空间仍成立。** 若 $x\perp y$，则

\[
\lVert x+y\rVert^2=\lVert x\rVert^2+\lVert y\rVert^2 .
\]

展开 $\langle x+y,x+y\rangle$ 即得，交叉项 $\langle x,y\rangle+\langle y,x\rangle=2\langle x,y\rangle=0$。

**Cauchy–Schwarz 不等式。** 对一切 $x,y\in V$，

\[
-\lVert x\rVert\lVert y\rVert\le\langle x,y\rangle\le\lVert x\rVert\lVert y\rVert .
\]

它保证 $\langle x,y\rangle/(\lVert x\rVert\lVert y\rVert)$ 落在 $[-1,1]$，于是可以定义夹角 $\theta$ 为其余弦值等于该比值。等号成立当且仅当 $x,y$ 线性相关。

**由内积得到的范数满足三角不等式。** $\lVert x+y\rVert\le\lVert x\rVert+\lVert y\rVert$，这正是 Cauchy–Schwarz 的直接推论，也是「内积诱导的范数」够格称为范数的关键一步。

## 例子

在 $C[0,1]$ 上取 $f(x)=1$、$g(x)=x$。

\[
\langle f,f\rangle=\int_0^1 1\,dx=1,\qquad \langle g,g\rangle=\int_0^1 x^2\,dx=\frac13,\qquad \langle f,g\rangle=\int_0^1 x\,dx=\frac12 .
\]

于是 $\lVert f\rVert=1$，$\lVert g\rVert=1/\sqrt3$。检验 Cauchy–Schwarz：

\[
\frac12\le 1\cdot\frac{1}{\sqrt3}\approx 0.577,
\]

成立且不取等号，说明 $1$ 与 $x$ 在 $L^2$ 意义下不线性相关（当然）。

若改用内积 $\langle f,g\rangle=\int_0^1 f g\,dx$ 之外的权重，例如 $\int_0^1 x fg\,dx$，则「正交」的判断会变：$\langle 1,x\rangle=\int_0^1 x^2\,dx=1/3\ne0$，仍是同一结论；但若取 $\langle f,g\rangle=\int_{-1}^{1}fg\,dx$，则 $\langle 1,x\rangle=0$，$1\perp x$。同一个函数对，换内积就换了正交性。

## 相关

- [点积、范数与正交投影](dot-product-and-orthogonality.md)
- [正交集、标准正交集与标准正交基](orthonormal-sets-and-bases.md)
- [Gram–Schmidt 正交化](gram-schmidt.md)
