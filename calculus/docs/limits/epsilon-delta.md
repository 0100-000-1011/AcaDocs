# 极限的 ε–δ 定义

> 主题：极限与连续 · 极限的直观与定义

## 把"无限接近"写成不等式

直观说法" $x$ 趋于 $a$ 时 $f(x)$ 趋于 $L$"必须精确化才能用来证明。方法是把"接近"翻译成**任意给定的误差容限**。

**定义（Def 1.1.1，$\varepsilon$–$\delta$ 极限）** 设 $f$ 在 $a$ 的某个去心邻域内有定义。称

$$\lim_{x\to a}f(x)=L$$

如果对**任意** $\varepsilon>0$，存在 $\delta>0$，使得当 $0<\vert x-a\vert<\delta$ 时，有 $\vert f(x)-L\vert<\varepsilon$。

读法：你（对手）给我任何输出精度 $\varepsilon$（想把 $f(x)$ 压进 $L$ 的 $\varepsilon$ 邻域），我都能找到输入精度 $\delta$（只要 $x$ 落在 $a$ 的 $\delta$ 邻域内），保证输出满足要求。$\varepsilon$ 在前、$\delta$ 在后，$\delta$ 可以依赖 $\varepsilon$——这个量词顺序是定义的灵魂。

![epsilon-delta 定义](../assets/figs/epsilon-delta.svg)

条件 $0<\vert x-a\vert$（即 $x\ne a$）再次强调：极限不看 $a$ 点本身。

## 用定义证明"极限不存在"

定义不仅是正向工具，也是否定工具。要否定 $\lim_{x\to a}f(x)=L$，只需找到**某个** $\varepsilon_0>0$，使得对**任何** $\delta>0$，都能找到满足 $0<\vert x-a\vert<\delta$ 但 $\vert f(x)-L\vert\ge\varepsilon_0$ 的 $x$。

讲义 L2 的 Example 1.1.5 重访用这招严格处理 $1/x$：假设 $\lim_{x\to0}\frac1x=L$ 存在，取 $\varepsilon=1$，则存在 $\delta>0$ 使 $0<\vert x\vert<\delta\Rightarrow\vert 1/x-L\vert<1$。但取 $x$ 足够小（如 $0<x<\min(\delta,\,1/(\vert L\vert+2))$），则 $\vert1/x-L\vert\ge 1/x-\vert L\vert> \vert L\vert+2-\vert L\vert=2>1$，矛盾。于是极限不存在。

对 $\sin(1/x)$ 则取两个特殊点列（见 [上一页](three-failures.md)）：无论 $L$ 是什么，总能让 $f$ 远离它。

## 一个最常用的简单情形

若 $f$ 在 $a$ 附近满足 $\vert f(x)-L\vert\le C\vert x-a\vert$（$C$ 为常数），那么给定 $\varepsilon$，取 $\delta=\varepsilon/C$ 即可。这类"线性控制"的估计在后面的夹逼定理、导数、连续性证明里反复出现——本质都是把输出误差用输入误差控制住。

!!! note "讲义对应"
    L2 §1.2：Informal definition（p3）、Def 1.1.1（p13）、Remark 1.1.2（p19）、Example 1.1.5 重访（p39–45）。
