# 点积、范数与正交投影

> 正交性与内积空间 · 点积、正交与投影  
> 对应讲义：第 18 章 §1、§2  
> 原始讲义：[第 18 章 PDF](../assets/files/Lecture%20Notes/chapter%2018.pdf)

$\mathbb{R}^n$ 上最有用的一个运算是点积。它同时给出长度、距离与夹角，从而把几何直觉（垂直、投影、最近点）引进线性代数。

## 定义

对 $x=(x_1,\dots,x_n)^T$、$y=(y_1,\dots,y_n)^T$，点积定义为

\[
x\cdot y = x^Ty = x_1y_1+\cdots+x_ny_n.
\]

它显然对称：$x\cdot y = y\cdot x$。由点积得到两个派生量：

- **欧氏长度** $\lVert x\rVert=\sqrt{x\cdot x}=\sqrt{x_1^2+\cdots+x_n^2}$；
- **欧氏距离** $\lVert x-y\rVert=\sqrt{(x-y)\cdot(x-y)}$。

长度满足 $\lVert \alpha x\rVert = \vert\alpha\vert\,\lVert x\rVert$，且 $\lVert x\rVert=0$ 只在 $x=0$ 时成立。

## 要点与性质

**点积与夹角。** 若 $x,y$ 的夹角为 $\theta$，则

\[
x\cdot y = \lVert x\rVert\lVert y\rVert\cos\theta .
\]

这条公式是点积的几何内容：点积的符号告诉你两向量是锐角、直角还是钝角，大小则同时含了长度信息。

**Cauchy–Schwarz 不等式。** 对一切 $x,y\in\mathbb{R}^n$，

\[
\vert x\cdot y\vert \le \lVert x\rVert\lVert y\rVert .
\]

等价地 $(x\cdot y)^2\le \lVert x\rVert^2\lVert y\rVert^2$。它保证 $\cos\theta$ 的绝对值不超过 $1$，因此夹角的存在性不成问题；它也是后面证明三角不等式与「内积诱导范数」的工具。

**正交。** 若 $x\cdot y=0$，即 $\theta=90^\circ$，称 $x$ 与 $y$ **正交**，记 $x\perp y$。由此得到**勾股定理**：$x\perp y$ 时

\[
\lVert x-y\rVert^2=\lVert x\rVert^2+\lVert y\rVert^2 .
\]

注意 $x\perp y$ 与 $\lVert x+y\rVert=\lVert x-y\rVert$ 等价（平行四边形两对角线相等）。

**向 $y$ 的投影。** 在 $y$ 方向的所有向量中，最接近 $x$ 的那个称为 $x$ 在 $y$ 上的**投影** $w_p$：要求 $w_p$ 与 $y$ 同向，且 $\lVert w_p-x\rVert$ 取最小。其公式为

\[
w_p=\frac{x\cdot y}{\lVert y\rVert^2}\,y .
\]

验证思路：把 $w_p$ 写成 $ty$，最小化 $\lVert ty-x\rVert^2 = t^2\lVert y\rVert^2-2t(x\cdot y)+\lVert x\rVert^2$，这是关于 $t$ 的二次函数，顶点在 $t=\dfrac{x\cdot y}{\lVert y\rVert^2}$。投影的残差 $x-w_p$ 与 $y$ 正交，这是「最小」的几何原因。

## 例子

取 $x=(3,4)^T$，$y=(1,0)^T$。则 $\lVert x\rVert=5$，$x\cdot y=3$，投影

\[
w_p=\frac{3}{1}(1,0)^T=(3,0)^T,
\]

残差 $x-w_p=(0,4)^T$ 与 $y=(1,0)^T$ 正交，符合预期。再取 $y=(1,1)^T$：$\lVert y\rVert^2=2$，$x\cdot y=7$，故 $w_p=\frac72(1,1)^T=(3.5,3.5)^T$，残差 $(-0.5,0.5)^T$ 与 $y$ 的点积为 $0$。

## 相关

- [正交子空间与正交补](orthogonal-subspaces.md)
- [最小二乘与正规方程](least-squares.md)
- [内积公理、范数与 Cauchy–Schwarz 不等式](inner-product-spaces.md)
