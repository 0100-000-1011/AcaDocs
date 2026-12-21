# 本主题答疑精选

> 主题：积分技术 · 本主题答疑精选

本页按时间顺序收录学习过程中在本主题下提出过的问题与回答整理；每条末尾给出对应的知识点页面。
<a id="qa-sinh-sub"></a>

## Q1. HW10 Q1b 里能把 $x+1$ 换成 $\sinh t$ 吗？

可以。令 $u=x+1=\sinh t$，则 $du=\cosh t\,dt$，$\sqrt{u^2+1}=\cosh t$（恒正，无需讨论符号），被积式化为

$$\int \frac{\cosh t\,dt}{\sinh t\cosh t}=\int\operatorname{csch}t\,dt=\ln\left|\tanh\frac t2\right|+C.$$

注意讲义 L32 基本公式表只有 $\csc$ 没有 $\operatorname{csch}$，这一步需要现场由 $\frac{d}{dt}\ln\tanh\frac t2=\operatorname{csch}t$ 推出（或改走双曲/正切代换）。上下限也相应换成 $t=\operatorname{arsinh}u=\ln(u+\sqrt{u^2+1})$。

> 相关知识点：[积分技术 · 三角代换](trig-sub.md) · 提问日期 2026-11-26

<a id="qa-quadratic-denominators"></a>

## Q2. $\int\frac{dx}{x^2+1}$ 与 $\int\frac{dx}{x^2-1}$ 怎么算？

前者直接是基本公式：$\displaystyle\int\frac{dx}{x^2+1}=\arctan x+C$。

后者部分分式分解：$\dfrac1{x^2-1}=\dfrac12\left(\dfrac1{x-1}-\dfrac1{x+1}\right)$，积分得

$$\int\frac{dx}{x^2-1}=\frac12\ln\left|\frac{x-1}{x+1}\right|+C,$$

在 $|x|<1$ 上也可写成 $-\operatorname{artanh}x+C$。

（顺带：若碰到 $\int\frac{dx}{(x^2+1)^2}$，拆分子 $1=(x^2+1)-x^2$ 得递推 $J_2=\frac12\arctan x+\frac{x}{2(x^2+1)}+C$。）

> 相关知识点：[积分技术 · 基本积分公式表与 Wallis](basic-formulas.md) · 提问日期 2026-11-26

<a id="qa-substitution-bounds"></a>

## Q3. 换元后积分上下限跟着谁？能写 $\int_{x=a}^b$ 吗？

规则一句话：**微分是变量名签，上下限属于微分里的那个变量**。任何换元后，微分与上下限必须同时换成新变量，或者同时保留旧变量，不能混搭。

- 若 $u=g(x)$：$\displaystyle\int_{x=a}^{b}f(g(x))g'(x)\,dx=\int_{u=g(a)}^{g(b)}f(u)\,du$（上下限换成 $u$ 值，一步到位不用回代）。
- 若 $x=\varphi(t)$：上下限换成对应的 $t$ 值；单调性破坏时要分段。
- $\int_{x=a}^{b}$ 只是备忘记号，不是标准写法；规范写法是 $\int_a^b\cdots dx$，或者指明变量对应关系。

> 相关知识点：[积分学基础 · 换元积分法](../integration/substitution.md) · 提问日期 2026-11-26

<a id="qa-tangent-half-angle"></a>

## Q4. 万能代换 $t=\tan(x/2)$ 什么时候用？有什么坑？

用于 $\sin x,\cos x$ 的**有理函数**：令 $t=\tan\frac x2$，则

$$\sin x=\frac{2t}{1+t^2},\quad \cos x=\frac{1-t^2}{1+t^2},\quad dx=\frac{2\,dt}{1+t^2},$$

积分化为 $t$ 的有理函数，再用部分分式。

坑：① $x$ 跨过 $(2k+1)\pi$ 时 $\tan(x/2)$ 无定义，区间必须在这样的点拆开，并把 $t\to\pm\infty$ 作为反常限处理；② 被积函数若只含偶次 $\cos x$ 或 $\sin x\cos x$，用 $t=\tan x$ 或凑微分更省事；③ 完成积分后常需用 $x=2\arctan t$ 回代，注意分支。

> 相关知识点：[积分技术 · 三角函数有理化](trig-rational.md) · 提问日期 2026-11-26
