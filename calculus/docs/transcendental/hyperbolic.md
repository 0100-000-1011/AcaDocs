# 双曲函数

> 主题：超越函数 · 反三角与双曲

## 双曲函数

双曲函数是用指数函数定义的，与三角函数有惊人的平行关系：

$$\sinh x=\frac{e^x-e^{-x}}2,\qquad \cosh x=\frac{e^x+e^{-x}}2,$$

$$\tanh x=\frac{\sinh x}{\cosh x},\qquad \coth x=\frac{\cosh x}{\sinh x}.$$

![双曲函数](../assets/figs/hyperbolic.svg)

$\cosh$ 是偶函数、$\sinh$ 是奇函数；$\cosh x\ge1$ 恒成立。

## 恒等式

双曲函数满足与三角恒等式平行但符号有别的公式：

$$\cosh^2x-\sinh^2x=1,\qquad (\cosh x)^2-1=(\sinh x)^2.$$

（对比三角的 $\cos^2+\sin^2=1$——双曲是"减号"，因为参数化的是双曲线 $u^2-v^2=1$ 而非圆。）

加法公式、倍角公式也一一对应，如 $\sinh(x+y)=\sinh x\cosh y+\cosh x\sinh y$。

## 导数

$$(\sinh x)'=\cosh x,\qquad (\cosh x)'=\sinh x.$$

（注意与三角的 $(\sin)'=\cos$、$(\cos)'=-\sin$ 相比，双曲这里没有负号。）

## 反双曲函数与积分

$\sinh$ 严格递增、值域 $\mathbb R$，其反函数 $\operatorname{arsinh}$（记作 $\sinh^{-1}$）的导数为

$$(\sinh^{-1}x)'=\frac1{\sqrt{1+x^2}}\quad(\text{讲义 p20}).$$

证明：设 $y=\sinh^{-1}x$，则 $x=\sinh y$，两边求导 $1=\cosh y\cdot y'$，故 $y'=\frac1{\cosh y}=\frac1{\sqrt{1+\sinh^2y}}=\frac1{\sqrt{1+x^2}}$。

由此得到 $\int\frac{dx}{\sqrt{1+x^2}}=\sinh^{-1}x+C=\ln(x+\sqrt{1+x^2})+C$。这与 [三角代换](../integral-tech/trig-sub.md) 里 $\int\frac{dx}{\sqrt{a^2+x^2}}$ 的双曲解法一致。

!!! note "讲义对应"
    L27 §3.4.2：定义（p3）、恒等式与导数、反双曲导数（p20）、Example 2.3.26（p34）。
