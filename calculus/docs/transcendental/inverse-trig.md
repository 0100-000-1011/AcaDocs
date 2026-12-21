# 反三角函数

> 主题：超越函数 · 反三角与双曲

## 反三角函数的定义

三角函数在整个定义域上不是单射，所以要限制到**主值区间**才能定义反函数：

- $\arcsin x$：由 $\sin$ 限制在 $[-\pi/2,\pi/2]$ 得到，值域 $[-\pi/2,\pi/2]$；
- $\arccos x$：由 $\cos$ 限制在 $[0,\pi]$，值域 $[0,\pi]$；
- $\arctan x$：由 $\tan$ 限制在 $(-\pi/2,\pi/2)$，值域 $(-\pi/2,\pi/2)$；
- 另有 $\operatorname{arccot}$、$\operatorname{arcsec}$、$\operatorname{arccsc}$。

![反三角函数](../assets/figs/inverse-trig.svg)

## 常用恒等式

由主值区间的选择得：

$$\arccos(-x)=\pi-\arccos x,\qquad \arctan x+\operatorname{arccot}x=\frac\pi2,\qquad \arcsin x+\arccos x=\frac\pi2.$$

这些恒等式在化简表达式时有用。

## 六个反三角的导数

由 [反函数求导定理](inverse-function.md) 可求全部六个导数，最常用的三个：

$$(\arcsin x)'=\frac1{\sqrt{1-x^2}},\quad (\arccos x)'=-\frac1{\sqrt{1-x^2}},\quad (\arctan x)'=\frac1{1+x^2}.$$

以 $\arctan$ 为例：$y=\arctan x\Rightarrow x=\tan y$，两边求导 $1=\sec^2y\cdot y'$，故 $y'=\cos^2y=\frac1{1+\tan^2y}=\frac1{1+x^2}$。

$\operatorname{arccsc}$ 的导数带绝对值：$(\operatorname{arccsc}x)'=-\frac1{\vert x\vert\sqrt{x^2-1}}$（讲义 p22）。

## 由此得到的积分

把导数公式倒过来，得到一批重要积分：

$$\int\frac{dx}{\sqrt{1-x^2}}=\arcsin x+C,\qquad \int\frac{dx}{1+x^2}=\arctan x+C.$$

讲义 Example 2.3.25 演示更一般的"配方 + 拆分"：如 $\int\frac{dx}{\sqrt{4x-x^2}}$，先配方 $4x-x^2=4-(x-2)^2$，得 $\arcsin\frac{x-2}{2}+C$；$\int\frac{dx}{ax^2+bx+c}$ 配方后化为 $\arctan$ 型。

!!! note "讲义对应"
    L26 §3.4.1：定义与图像（p3–6）、恒等式（p8–10）、六个导数（p12–22）、Example 2.3.25（p25–30）。
