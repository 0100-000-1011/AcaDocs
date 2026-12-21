# 本主题答疑精选

> 主题：极限与连续 · 本主题答疑精选

本页按时间顺序收录学习过程中在本主题下提出过的问题与回答整理；每条末尾给出对应的知识点页面。
<a id="qa-nohopital-trig"></a>

## Q1. 不用洛必达，只用 $|\sin x|\le|x|$ 怎么算 $\lim_{x\to0}\dfrac{\cos2x-4\cos x+3}{x^4}$？

分子恰是完全平方：$\cos2x-4\cos x+3=2(\cos x-1)^2=2(1-\cos x)^2$，所以原式 $=2\left[\dfrac{1-\cos x}{x^2}\right]^2$。

再用 $1-\cos x=2\sin^2\frac x2$：$\dfrac{1-\cos x}{x^2}=\dfrac12\left(\dfrac{\sin(x/2)}{x/2}\right)^2\to\dfrac12$。其中 $\frac{\sin t}{t}\to1$ 由夹逼 $1-\frac{t^2}{2}\le\cos t\le\frac{\sin t}{t}\le1$ 得到（$1-\cos t=2\sin^2\frac t2\le \frac{t^2}{2}$），全程只用 $|\sin t|\le|t|$。

答案：$2\cdot(\frac12)^2=\dfrac12$。

> 相关知识点：[极限与连续 · 重要极限 sinθ/θ](important-limit.md) · 提问日期 2026-10-07

<a id="qa-infinite-limit"></a>

## Q2. $\lim f=\infty$ 算不算“有极限”？能直接写 $\lim_{x\to0^+}\frac1x=\infty$ 吗？

按这门课的口径，**不算**。“极限存在”始终指极限是某个有限实数 $L$；$\lim f=+\infty$ 是描述发散趋势的**记法**，有独立定义：对任意 $M>0$ 存在 $\delta>0$，使 $0<|x-c|<\delta\Rightarrow f(x)>M$（L6）。

因此可以合法地写 $\lim_{x\to0^+}\frac1x=+\infty$，但若题目问“does the limit exist?”，答案是 **No**（讲义 L1 p36 明说 $1/x$ 在 0 处 has no limit，L2 p39–45 更用反证法严格证明）。类似地 $f'(0)=\infty$ 也写作“导数不存在”。

> 相关知识点：[极限与连续 · 无穷极限与渐近线](infinity-asymptote.md) · 提问日期 2026-10-07

<a id="qa-limit-everywhere-discontinuous"></a>

## Q3. 是否存在每个点处都有极限、却不连续的函数？

有。最简单的可去间断点：$f(0)=1$，而 $x\neq0$ 时 $f(x)=0$。每个点的极限都存在（$x=0$ 处 $\lim_{x\to0}f(x)=0$，其余点极限就是函数值），但 $f$ 在 $0$ 处不连续，因为极限值 $0\neq f(0)$。

更一般地，只要间断全是可去间断就满足。若还要求“极限值等于函数值”，那恰好就是连续的定义，不能再有例外。

> 相关知识点：[极限与连续 · 连续的定义与间断点](continuity-def.md) · 提问日期 2026-10-26

<a id="qa-sequential-continuity"></a>

## Q4. “由数列极限与连续性”是什么意思？

指 **Heine 数列准则**：$\lim_{x\to a}f(x)=L$ 当且仅当对任意满足 $x_n\to a$、$x_n\neq a$ 的数列都有 $f(x_n)\to L$。$f$ 在 $a$ 连续当且仅当对任意 $x_n\to a$ 有 $f(x_n)\to f(a)$。

它的作用：① 要证极限不存在，找两条数列给出不同极限即可；② 把函数极限/连续性问题化归为数列极限，用数列的运算法则和确界定理（单调有界）去处理。

> 相关知识点：[极限与连续 · 数列极限与确界定理](sequence-limit.md) · 提问日期 2026-10-08
