# 本主题答疑精选

> 主题：导数与微分 · 本主题答疑精选

本页按时间顺序收录学习过程中在本主题下提出过的问题与回答整理；每条末尾给出对应的知识点页面。
<a id="qa-local-extremum-tests"></a>

## Q1. 讲义里怎样证明一个点是 local extremum？可以直接求二阶导吗？

可以，但二阶导判别不是万能的。四条路径：

1. **定义**：找开区间 $I$ 使 $f(x)\le f(c)$（或 $\ge$）对 $I$ 内全部 $x$ 成立。
2. **一阶导数变号**（Prop 1.2.9）：$f'$ 由 $-$ 变 $+$ 为极小，由 $+$ 变 $-$ 为极大；不变号则不是极值。只要求 $c$ 附近可导，**角点也适用**。
3. **二阶导数判别**（Thm 1.2.10）：需 $f''$ 在含 $c$ 的开区间连续**且 $f'(c)=0$**；$f''(c)>0\Rightarrow$ 极小，$f''(c)<0\Rightarrow$ 极大，$f''(c)=0$ 时**失效**（$x^3,x^4,-x^4$ 在 0 分别为非极值、极小、极大）。
4. **先定位候选点**（Fermat）：内点极值必是临界点（$f'(c)=0$ 或不存在）。

注意：$c$ 处 $f'$ 不存在时二阶导判别根本用不上，只能走定义或一阶变号。

> 相关知识点：[导数与微分 · 单调性与一阶/二阶判别](monotonicity.md) · 提问日期 2026-10-08

<a id="qa-constant-derivative"></a>

## Q2. $f'(x)=0$ 能否直接说 $f(x)$ 为常函数？

在**一个区间**上且**每一点**都有 $f'(x)=0$ 时可以——这就是 Corollary 1.2.8，证明用 MVT 反证：若 $f(a_1)\neq f(b_1)$，MVT 给 $f'(\xi)=\frac{f(b_1)-f(a_1)}{b_1-a_1}\neq0$，矛盾。

三个前提：① 定义域必须连通（区间）；在 $\mathbb R\setminus\{0\}$ 上 $f=0\,(x<0)$、$f=1\,(x>0)$ 有 $f'\equiv0$ 却非常数，各分支可差不同常数；② 必须每点为零，只在个别点 $f'=0$ 不行（$x^3$ 在 0）；③ 结论只在该区间内成立。

> 相关知识点：[导数与微分 · Rolle、Lagrange 与 Cauchy 中值定理](mvt.md) · 提问日期 2026-10-08

<a id="qa-fpp-nonneg-monotone"></a>

## Q3. 二阶导 $f''\ge0$ 怎么推出一阶导 $f'$ 单增？

对 $f'$ 用一次 MVT：任取 $\alpha<\beta$，在 $[\alpha,\beta]$ 上 $f'$ 连续、内部可导，故

$$f'(\beta)-f'(\alpha)=f''(\xi)(\beta-\alpha)\ge0,\qquad \xi\in(\alpha,\beta).$$

于是 $f'(\alpha)\le f'(\beta)$。

注意是**对 $f'$ 用 MVT**，不是对 $f$。严格版 $f''>0$（除有限个点外）不能直接这样用，因为 $\xi$ 可能落到例外点；讲义改用 $\varepsilon$-扰动 $g_\varepsilon(x)=f(x)+\varepsilon x^2$（L12 p51）使 $g_\varepsilon''>0$ 处处成立再取极限。

> 相关知识点：[导数与微分 · 凸性、凹凸与拐点](convexity.md) · 提问日期 2026-10-14

<a id="qa-increasing-terminology"></a>

## Q4. 所以 increasing 默认是非严格单增？

在本讲义的实际用法与现代主流约定下：**是**。`increasing` / `non-decreasing` 指 $x_1<x_2\Rightarrow f(x_1)\le f(x_2)$（弱），严格时写 `strictly increasing`（$<$）。

不过 L12 p3–p4 也注明 Thomas 教材里 “increasing” 指严格递增，所以术语有两套。考试书写时最保险的做法是直接写不等式，不用形容词：要证 $f(x_1)\le f(x_2)$ 还是 $<$，写清楚。

> 相关知识点：[导数与微分 · 单调性与一阶/二阶判别](monotonicity.md) · 提问日期 2026-10-14

<a id="qa-derivative-oscillation"></a>

## Q5. 导数震荡，原函数一定也震荡吗？

要看 $f'$ 是否**变号**。判据不是“震荡”本身，而是有没有越过零线：

- **变号震荡**（正负来回）$\Rightarrow$ $f$ 一定不单调，无穷次升降。依据是 Exercise 1.2.34（$f'>0\Rightarrow$ 严格增）的逆否。
- **不变号但无极限**（如 $f'(x)=2+\sin(1/x)\ge1$）$\Rightarrow$ 原函数可以严格单调。显式例子 $f(x)=x(2+\sin\ln|x|)$，$f'(x)=2+\sin\ln|x|+\cos\ln|x|\in[2-\sqrt2,2+\sqrt2]\subset(0,\infty)$，但 $f'$ 在 0 附近无限震荡。

另外导数具有 Darboux 介值性，不可能有跳跃间断；所以“不连续”只能以震荡方式出现。

> 相关知识点：[导数与微分 · 导数极限与中值定理证明题](derivative-mvt-ex.md) · 提问日期 2026-10-14

<a id="qa-inverse-zero-derivative"></a>

## Q6. 如果 $f$ 某处导数为 0，那么 $f$ 的反函数在此处不就不可导了吗？

是。反函数求导公式 $(f^{-1})'(y)=\dfrac1{f'(x)}$（$y=f(x)$）要求 $f'(x)\neq0$。例如 $f(x)=x^3$ 在 0 处 $f'(0)=0$，反函数 $x^{1/3}$ 在 0 处竖直切线、不可导；$f(x)=x^2$ 在 0 附近还不一一，反函数都谈不上。

只有当 $f'(a)\neq0$ 且 $f'$ 在附近连续时，才有反函数定理的局部保证。

> 相关知识点：[超越函数 · 反函数及其导数](../transcendental/inverse-function.md) · 提问日期 2026-11-05

<a id="qa-critical-point"></a>

## Q7. critical point 是导数为 0 或不存在的点吗？

是。定义域的内点 $c$ 若满足 $f'(c)=0$ 或 $f'(c)$ 不存在，就称为 critical point（临界点）。

两点补充：区间端点不算临界点，但求最值时要单独作为候选；临界点只是“可能取极值”的必要条件，不是充分条件（$f(x)=x^3$ 在 0 处 $f'=0$ 却不是极值）。

> 相关知识点：[导数与微分 · 极值与 Fermat 定理](extremum-fermat.md) · 提问日期 2026-10-26

<a id="qa-strict-convex-zero"></a>

## Q8. strictly convex 是否允许有限个点二阶导为 0？

允许。Prop 1.2.11：若 $f''(x)>0$ 在区间内**除有限个点外**处处成立，则 $f$ 严格凸。标准例子 $f(x)=x^4$：$f''=12x^2$ 在 0 处为 0，但 $x^4$ 严格凸。

机制：$f''\ge0\Rightarrow f'$ 增；若 $f''$ 只在有限个点为 0，则对 $a<b$，$f'(b)-f'(a)=\int_a^b f''>0$（否则 $f''$ 在 $(a,b)$ 上恒为 0，与只有有限个零点矛盾），故 $f'$ 严格增，从而 $f$ 严格凸。边界是 $f''=0$ 不能占满一整段子区间（否则那段是直线）；这个条件只是充分而非必要。

> 相关知识点：[导数与微分 · 凸性、凹凸与拐点](convexity.md) · 提问日期 2026-10-29

<a id="qa-strict-increasing-finite-zero"></a>

## Q9. 有限个 $f'(x)=0$ 算 strict increasing 吗？怎么用 MVT 证这种情况下零点唯一？

算：若 $f'\ge0$ 且 $f'$ 只在有限个点为 0，则 $f$ 严格递增。

**不能**直接对 $[a,b]$ 用一次 MVT 就完事——中值点 $\xi$ 可能恰好落在那几个零点上，只能得到 $f(b)\ge f(a)$。正确两步：① 由 MVT（或 $f'\ge0$ 的单调判别）得 $f$ 非严格增；② 反证：若某 $a<b$ 有 $f(a)=f(b)$，则对 $x\in[a,b]$ 有 $f(a)\le f(x)\le f(b)=f(a)$，故 $f$ 在 $[a,b]$ 恒为常数，于是 $f'\equiv0$ 于 $(a,b)$（无穷多个零点），矛盾。故 $f$ 严格增。

严格增 $\Rightarrow$ 单射 $\Rightarrow$ 零点至多一个（配合 IVT 若存在则恰好一个）。

> 相关知识点：[导数与微分 · 单调性与一阶/二阶判别](monotonicity.md) · 提问日期 2026-10-29
