# 极限运算法则与夹逼定理

> 主题：极限与连续 · 极限的运算与存在性

## 极限的四则运算

逐点验证 $\varepsilon$–$\delta$ 很繁琐，但极限有一套**代数封闭性**，让我们能像代数值一样计算极限。

**定理（Thm 1.1.3，极限法则）** 若 $\lim_{x\to a}f(x)=A$、$\lim_{x\to a}g(x)=B$，则

$$\lim(f\pm g)=A\pm B,\qquad \lim(fg)=AB,\qquad \lim\frac{f}{g}=\frac AB\ (B\ne0).$$

乘除法稍要小心：$\lim fg=AB$ 的证明用 $fg-AB=(f-A)g+A(g-B)$，再加绝对值用三角不等式；除法先证 $1/g\to1/B$（利用 $B\ne0$ 时 $g$ 在 $a$ 附近远离 $0$）。

由此立刻得到：多项式在任意点连续（$\lim_{x\to a}P(x)=P(a)$），有理函数在分母不为零处 $\lim\frac{P(x)}{Q(x)}=\frac{P(a)}{Q(a)}$。讲义 Ex 1.1.9、1.1.10 就是这两个结论。

还有一条**保序性**（Ex 1.1.13）：若 $f\le g$ 在 $a$ 附近成立且两极限存在，则 $\lim f\le\lim g$。特别地，若 $f\ge0$ 则 $\lim f\ge0$——注意严格不等号在取极限后可能变成非严格（$f>0$ 只能推出 $\lim f\ge0$）。

## 夹逼定理

**定理（Thm 1.1.4，Sandwich / Squeeze）** 若在 $a$ 的去心邻域内 $g(x)\le f(x)\le h(x)$，且 $\lim g=\lim h=L$，则 $\lim f=L$。

证明就是三明治式的估计：给定 $\varepsilon$，$g,h$ 最终都落在 $(L-\varepsilon,L+\varepsilon)$ 内，夹在中间的 $f$ 被迫也落进去。

![夹逼定理](../assets/figs/sandwich.svg)

夹逼的典型用法是处理"有界因子 $\times$ 趋于 0 的因子"：若 $\vert g(x)\vert\le M$ 且 $h(x)\to0$，则 $-M\vert h\vert\le gh\le M\vert h\vert$，两端趋于 $0$，故 $gh\to0$。后面判定 $\frac{\sin x}{x}$ 型极限、可积性、泰勒余项时反复用到。

## 一个基础引理

**引理（Lemma 1.1.5）** 对所有实数 $\theta$，$-\vert\theta\vert\le\sin\theta\le\vert\theta\vert$，且 $-\vert\theta\vert\le1-\cos\theta\le\vert\theta\vert$。

第一条可由单位圆几何直接看出（对 $\theta>0$ 用 $\sin\theta\le\theta$）；第二条用 $1-\cos\theta=2\sin^2(\theta/2)\le2(\theta/2)^2=\theta^2/2$，在 $\vert\theta\vert\le\sqrt2$ 时不超过 $\vert\theta\vert$，更大时 $1-\cos\theta\le2$ 也够用。这个引理是证明 $\lim\sin\theta=0$（Ex 1.1.15）和重要极限 $\frac{\sin\theta}{\theta}\to1$ 的基石。

!!! note "讲义对应"
    L3 §1.3：Thm 1.1.3（p3）、Thm 1.1.4 配图（p13–14）、Ex 1.1.13 保序（p23）、Lemma 1.1.5（p27）。
