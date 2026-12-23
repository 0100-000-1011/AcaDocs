# 二次型及其对称矩阵

> 特征值与二次型 · 二次型与正定矩阵  
> 对应讲义：第 24 章 §1  
> 原始讲义：[第 24 章 PDF](../assets/files/Lecture%20Notes/chapter%2024.pdf)

二次型是「只含二次项」的多项式函数。它在优化、几何（二次曲线分类）、统计（二次损失）里反复出现。核心事实只有一条：每个二次型都可以写成 $x^TAx$，且 $A$ 能取成对称的。

## 定义

设 $x_1,\dots,x_n\in\mathbb{R}$，形如

\[
f(x_1,\dots,x_n)=\sum_{i=1}^{n}\sum_{j=1}^{n}c_{ij}x_ix_j,\qquad c_{ij}\in\mathbb{R}
\]

的函数称为**二次型**。它每一项都是某个 $x_ix_j$ 的常数倍，没有一次项也没有常数项。

任给二次型，都可以写成矩阵形式

\[
f(x)=x^TAx,\qquad x=\begin{bmatrix}x_1\\ \vdots\\ x_n\end{bmatrix},
\]

只要取

\[
a_{ij}=a_{ji}=\frac{1}{2}(c_{ij}+c_{ji}).
\]

这样的 $A$ 是**对称矩阵**，称为该二次型的（对称）矩阵。

## 要点与性质

**为什么可以强制对称。** $x^TAx$ 只依赖 $A$ 的对称部分。事实上把 $A$ 拆成 $A=\frac{A+A^T}{2}+\frac{A-A^T}{2}$，对任何 $x$，

\[
x^T\frac{A-A^T}{2}x=\frac{1}{2}\big(x^TAx-x^TA^Tx\big)=\frac{1}{2}\big(x^TAx-x^TAx\big)=0,
\]

因为 $x^TAx$ 是标量、等于自己的转置。所以反对称部分对二次型的值毫无贡献。这就是定义里那个 $\frac12(c_{ij}+c_{ji})$ 的来源：把 $c_{ij}$ 与 $c_{ji}$ 平均，二者对 $x_ix_j$ 的系数贡献正好合成原来的和。

**交叉项系数要除以 2。** 这是最常见的出错点。以 $f=2x_1x_2$ 为例，它在定义式中对应 $c_{12}=c_{21}=1$。于是

\[
a_{12}=a_{21}=\frac12(1+1)=1,\qquad A=\begin{bmatrix}0&1\\ 1&0\end{bmatrix},
\]

而不是 $\begin{bmatrix}0&2\\ 2&0\end{bmatrix}$。原因是 $x^TAx$ 展开时 $a_{12}x_1x_2$ 与 $a_{21}x_2x_1$ 各出现一次，合计 $2a_{12}x_1x_2$，所以系数被「算了两次」。检验的办法永远是回到 $x^TAx$ 的展开式逐项核对，别凭记忆套公式。

**对称性让谱定理可用，这是全部威力的来源。** 因为 $A$ 对称，存在正交 $Q$ 与对角 $D$ 使 $A=QDQ^T$。作变量替换 $x=Qy$（正交变换，长度不变），则

\[
f=x^TAx=y^TQ^TAQy=y^TDy=\lambda_1y_1^2+\cdots+\lambda_ny_n^2 .
\]

于是每个二次型都能通过一次旋转变成「平方和」——没有交叉项。这正是二次曲线/二次曲面分类的做法：看 $\lambda_i$ 的符号。

**标准形与惯性。** 上式里的 $\lambda_i$ 就是 $A$ 的特征值，因此正项个数 = 正特征值个数，负项个数 = 负特征值个数。这些个数（在非零项中）不随正交变换改变，称为二次型的**惯性指数**（Sylvester 惯性定律）。

**二次型的值域由特征值夹住。** 由 $f(x)=\sum\lambda_iy_i^2$ 与 $\lVert y\rVert=\lVert x\rVert$ 得

\[
\lambda_{\min}\lVert x\rVert^2\le f(x)\le\lambda_{\max}\lVert x\rVert^2 .
\]

这是 Rayleigh 商估计，也是正定性的定量版本。

## 例子

取 $f(x_1,x_2)=3x_1^2+4x_1x_2+x_2^2$。这里 $c_{11}=3$，$c_{22}=1$，$c_{12}=c_{21}=2$，故

\[
A=\begin{bmatrix}3&2\\ 2&1\end{bmatrix}.
\]

验算：$x^TAx=3x_1^2+2x_1x_2+2x_2x_1+x_2^2=3x_1^2+4x_1x_2+x_2^2$，正确。

求 $A$ 的特征值：$p_A(\lambda)=(3-\lambda)(1-\lambda)-4=\lambda^2-4\lambda-1$，根为 $\lambda=2\pm\sqrt5$，一正一负，故该二次型**不定**。取正根对应特征向量：由 $2x_1-(1+\sqrt5)x_2=0$ 得 $x=(1+\sqrt5,\,2)^T$。沿这个方向 $f$ 增长，沿另一特征方向下降，所以原点是个鞍点。

再取一个可手算的例子：$g(x_1,x_2)=x_1^2+2x_1x_2+x_2^2$。$A=\begin{bmatrix}1&1\\ 1&1\end{bmatrix}$，特征值 $2,0$，于是 $g=2y_1^2$——它其实只是 $(x_1+x_2)^2$ 的另一种写法。验证：$x^TAx=x_1^2+2x_1x_2+x_2^2$，确实是完全平方。这个例子说明二次型可能「退化」（有零特征值），此时它的图像是一条抛物柱面而非椭圆或双曲。

## 相关

- [Schur 分解与对称矩阵谱定理](schur-and-spectral-theorem.md)
- [正定矩阵与主子矩阵判别](positive-definite-matrices.md)
- [内积公理、范数与 Cauchy–Schwarz 不等式](../inner/inner-product-spaces.md)
