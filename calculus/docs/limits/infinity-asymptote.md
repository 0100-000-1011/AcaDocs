# 无穷极限与渐近线

> 主题：极限与连续 · 无穷极限与渐近线

## 自变量趋于无穷

前面讨论 $x\to a$（$a$ 有限）。现在让 $x$ 自己跑向无穷。

**定义** $\lim_{x\to+\infty}f(x)=L$ 表示：对任意 $\varepsilon>0$，存在 $M>0$，使 $x>M\Rightarrow\vert f(x)-L\vert<\varepsilon$。即" $x$ 足够大时 $f(x)$ 落在 $L$ 的 $\varepsilon$ 邻域内"。负数方向 $\lim_{x\to-\infty}$ 用 $x<-M$；双侧 $\lim_{x\to\infty}$ 要求正负两个方向都趋于同一 $L$。

讲义 Ex 1.1.28 指出：前面所有的极限法则（加减乘除、夹逼）对 $x\to\pm\infty$ 照样成立，只需把 $\delta$ 换成 $M$。

## 函数值趋于无穷

另一类极限的"极限值"是无穷——这**不是**普通极限存在，而是描述发散方式。

**定义** $\lim_{x\to c}f(x)=+\infty$ 表示：对任意 $N>0$，存在 $\delta>0$，使 $0<\vert x-c\vert<\delta\Rightarrow f(x)>N$。直观是"$x$ 越靠近 $c$，$f$ 越大、无上界"。$-\infty$ 类似；$x\to\pm\infty$ 时 $f\to\pm\infty$ 的定义把邻域换成 $M$。

例如 $\lim_{x\to0^+}\frac1{x^{1/3}}=+\infty$（Ex 1.1.30(a)）。要注意区分"无界"和"趋于无穷"：$\sin(1/x)$ 在 $0$ 附近有界（$\le1$）但无极限；$1/x$ 在 $0$ 附近无界且（单侧）趋于无穷。

## 渐近线

渐近线是"曲线在无穷远处贴近的直线"，分三类：

- **水平渐近线** $y=L$：若 $\lim_{x\to+\infty}f(x)=L$（或 $x\to-\infty$）。例如 $f(x)=\frac1x$ 有水平渐近线 $y=0$。
- **竖直渐近线** $x=c$：若 $\lim_{x\to c^\pm}f(x)=\pm\infty$。例如 $\frac1x$ 在 $x=0$。
- **斜渐近线** $y=mx+b$（$m\ne0$）：若 $\lim_{x\to\infty}\big(f(x)-(mx+b)\big)=0$。其中 $m=\lim\frac{f(x)}x$，$b=\lim\big(f(x)-mx\big)$。

![渐近线](../assets/figs/asymptote.svg)

求斜渐近线的标准流程：先算 $m=\lim_{x\to\infty}f(x)/x$，若存在且非零，再算 $b=\lim(f(x)-mx)$。例如 $f(x)=\frac{x^2+1}{x}=x+\frac1x$，得 $m=1$、$b=0$，斜渐近线 $y=x$。

!!! note "讲义对应"
    L6 §1.6：无穷极限定义（p3–8）、Ex 1.1.30（p9–12）、三类渐近线（p13–24）。
