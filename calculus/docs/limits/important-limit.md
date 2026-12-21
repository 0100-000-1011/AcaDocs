# 重要极限 sinθ/θ

> 主题：极限与连续 · 极限的运算与存在性

## 核心极限 $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$

这是整个微分学的地基。它之所以关键，是因为 $\sin\theta\sim\theta$（$\theta\to0$ 时两者是等价无穷小），这个事实贯穿导数、泰勒展开、弧长等所有后续内容。

**定理（Thm 1.1.7）** $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$。

**几何证明（Lecture 3 p50–53）** 考虑单位圆中 $0<\theta<\pi/2$ 的扇形。比较三个图形的面积：
- 内接三角形面积 $=\frac12\sin\theta$；
- 扇形面积 $=\frac12\theta$；
- 外切三角形面积 $=\frac12\tan\theta$。

由包含关系得 $\frac12\sin\theta<\frac12\theta<\frac12\tan\theta$，即

$$\cos\theta<\frac{\sin\theta}{\theta}<1.$$

$\theta\to0^+$ 时 $\cos\theta\to1$，夹逼即得极限为 $1$。$\theta\to0^-$ 时利用 $\sin$ 是奇函数（$\frac{\sin(-\theta)}{-\theta}=\frac{\sin\theta}{\theta}$，比值是偶函数）同理。

![单位圆面积证明](../assets/figs/sin-theta-theta.svg)

## 常用推论

由基本极限可推出一批常用结论：

- $\displaystyle\lim_{\theta\to0}\frac{\sin k\theta}{\theta}=k$（令 $u=k\theta$）；
- $\displaystyle\lim_{\theta\to0}\frac{\tan\theta}{\theta}=1$（$\frac{\tan\theta}{\theta}=\frac{\sin\theta}{\theta}\cdot\frac1{\cos\theta}$）；
- **Ex 1.1.18**：$\displaystyle\lim_{\theta\to0}\frac{\cos\theta-1}{\theta^2}=-\frac12$。用 $1-\cos\theta=2\sin^2(\theta/2)$ 化为 $\frac{1-\cos\theta}{\theta^2}=\frac12\left(\frac{\sin(\theta/2)}{\theta/2}\right)^2\to\frac12$，故 $\frac{\cos\theta-1}{\theta^2}\to-\frac12$。

这些结果在 [洛必达法则](../lhopital-taylor/lhopital.md) 和 [泰勒展开](../lhopital-taylor/taylor-peano.md) 里会以更系统的形式重现。

!!! note "讲义对应"
    L3 §1.4：Thm 1.1.7（p48，面积证明 p50–53）、推论（p54）、Ex 1.1.18（p55）。
