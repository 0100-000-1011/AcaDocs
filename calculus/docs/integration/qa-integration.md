# 本主题答疑精选

> 主题：积分学基础 · 本主题答疑精选

本页按时间顺序收录学习过程中在本主题下提出过的问题与回答整理；每条末尾给出对应的知识点页面。
<a id="qa-by-parts-definite"></a>

## Q1. 分部积分能写成定积分的形式吗？

能，而且定积分形式更干净：设 $f,g\in C^1[a,b]$，则

$$\int_a^b f(x)g'(x)\,dx=\Big[f(x)g(x)\Big]_a^b-\int_a^b f'(x)g(x)\,dx.$$

由乘积求导 $(fg)'=f'g+fg'$ 在 $[a,b]$ 上积分，再用 FTC 即得；$u,v$ 写法是 $\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du$。

不定积分版两边是原函数族（差常数意义下），定积分版两边是确定的数，边界项 $[fg]_a^b$ 必须显式计算——这也是不定积分“消常数出 0=1 悖论”的根源所在。

> 相关知识点：[积分学基础 · 分部积分法](by-parts.md) · 提问日期 2026-10-28

<a id="qa-ftc-two-parts"></a>

## Q2. FTC 的用处就是定积分求出原函数再代入端点吗？

不止——那只是 FTC 的**第二部分**：$\int_a^b F'(t)\,dt=F(b)-F(a)$。

**第一部分**（FTC1）：$\dfrac{d}{dx}\displaystyle\int_a^x f(t)\,dt=f(x)$（$f$ 连续）。它有三类用处：① 变上限积分求导及其复合形式 $\frac{d}{dx}\int_a^{u(x)}f=f(u)u'$，即便 $f$ 没有初等原函数（如 $\sin t^2$）也能用；② 保证每个连续函数都有原函数（变上限积分就是）；③ 用积分定义的函数的连续性/单调性/极限。

FTC2 是“积分撤销微分”，FTC1 是“微分撤销积分”，两者合起来才构成微积分基本定理。

> 相关知识点：[积分学基础 · 微积分基本定理 FTC](ftc.md) · 提问日期 2026-10-28

<a id="qa-variable-upper-integral"></a>

## Q3. 变限积分函数求导在哪里学过？

在 L18：Thm 2.1.12（L18 p11）给基础情形 $\frac{d}{dx}\int_a^x f(t)dt=f(x)$；Exercise 2.1.24（p30–32）给一般公式

$$\frac{d}{dx}\int_{v(x)}^{u(x)}f(t)\,dt=f(u(x))u'(x)-f(v(x))v'(x).$$

证明思路：令 $F(x)=\int_\alpha^x f$，原积分 $=F(u(x))-F(v(x))$，再用链式法则——没有新技巧，全是 FTC Part 1 + 复合求导。

> 相关知识点：[积分学基础 · 微积分基本定理 FTC](ftc.md) · 提问日期 2026-10-28

<a id="qa-darboux-sums"></a>

## Q4. 达布和是哪个？

指的是 L16 p25–26 的上、下达布和：对分割 $P$，令 $M_k=\sup_{I_k}f$、$m_k=\inf_{I_k}f$（$I_k$ 是第 $k$ 个子区间），则

$$S(P)=\sum_k M_k\Delta x_k,\qquad s(P)=\sum_k m_k\Delta x_k.$$

对应上、下达布积分 $\bar J=\inf_P S(P)$、$\underline J=\sup_P s(P)$。

可积 $\iff \underline J=\bar J$（Thm 2.1.3）$\iff \lim_{\|P\|\to0}(S-s)=0$（Thm 2.1.4–2.1.5）。达布和由分割唯一确定（不像 Riemann 和还依赖采样点），可用来取上/下确界，是证明可积性的工具。

> 相关知识点：[积分学基础 · 可积与不可积、Darboux 和](integrability.md) · 提问日期 2026-10-28

<a id="qa-discontinuous-integrable"></a>

## Q5. 但是断开的函数可以有积分是怎么回事？

求导是逐点极限，对间断零容忍；积分是累积平均，对“不够多”的间断很宽容。黎曼只要求有界且间断点足够少（有限个、可数个且不堆积成区间），因为含间断点的小段宽度 $\Delta x\to0$ 时，它对 Darboux 差 $S-s$ 的贡献被宽度压成 0，跳跃高度再大也无足轻重。

同一个阶梯函数 $f=\mathbf 1_{x>0}-\mathbf 1_{x<0}$：作为被积函数合法（$\int_{-1}^1 f=0$），却**不可能是任何函数的导数**（Darboux 介值性禁止跳跃）；它的变限积分 $F(x)=|x|-1$ 处处连续，但在 0 处是角点、$F'(0)$ 不存在。

> 相关知识点：[积分学基础 · 可积与不可积、Darboux 和](integrability.md) · 提问日期 2026-10-29

<a id="qa-antiderivative-set"></a>

## Q6. 不定积分是 antiderivative 的集合这句话是对的吗？

对。不定积分 $\int f(x)\,dx$ 表示 $f$ 在区间上的全体原函数 $F(x)+C$；若 $F_1,F_2$ 都是原函数，则 $(F_1-F_2)'=0$，由 Cor 1.2.8 它们相差常数。

需要区分：① 定积分是确定的数，不定积分是函数族；② 可积函数不一定有原函数（Darboux：$f$ 必须是导函数才有介值性，跳跃函数就没有）；③ 定义域不连通时，不同分支的常数可以不同。

> 相关知识点：[导数与微分 · 原函数与不定积分](../derivative/antiderivative.md) · 提问日期 2026-10-29

<a id="qa-integral-function-continuity"></a>

## Q7. 如果 $F$ 在 0 处不可导，它作为原函数是不是就不用要求在 0 处连续了？

不。概念上分两层：**原函数**（antiderivative）必须满足 $F'=f$，可导必连续；而**变上限积分** $F(x)=\int_a^x f(t)dt$ 只要 $f$ 可积、有界，就自动连续（甚至是 Lipschitz 的），即使 $f$ 在 0 处间断。

FTC 说的只是：在 $f$ 的**连续点**处 $F'=f$；在 $f$ 的间断点处 $F$ 仍存在且连续，只是可能不可导（或导数不等于 $f$）。所以“$F$ 在 0 不可导”不等于“$F$ 可以不连续”。

> 相关知识点：[积分学基础 · 微积分基本定理 FTC](ftc.md) · 提问日期 2026-10-15

<a id="qa-uniform-continuity-where"></a>

## Q8. 一致连续在哪里？和普通连续差在哪？

在讲义的 **L16 §1.2.3**：定义是 **Def 2.1.6**（p36，slide 45），三个反例（$1/x$、$x^2$、$\sin\frac1x$）在 p37–40，核心引理是 **Lemma 2.1.7**（p42）：闭区间上连续 ⇒ 一致连续，证明在 p42–46；随后用于 Thm 2.1.8（连续 ⇒ 可积，p47）。

**差在量词次序**：连续是 $\forall x_0\,\forall\varepsilon\,\exists\delta(\varepsilon,x_0)$，一致连续是 $\forall\varepsilon\,\exists\delta(\varepsilon)\,\forall x,y$——$\delta$ 不得依赖位置，同一宽度要对整个定义域同时有效。否定式最好用：找两列 $x_n,y_n$ 使 $|x_n-y_n|\to0$ 而 $|f(x_n)-f(y_n)|\ge\varepsilon_0$（如 $x_n=\frac1n,y_n=\frac1{n+1}$ 对 $f=\frac1x$）。

**为什么需要它**：可积性证明要让分割足够细后所有小区间的振幅同时受控，逐点连续只给各点自己的 $\delta(x_0)$；在有界闭区间上列紧性（Bolzano–Weierstrass 或有限覆盖）把这些 $\delta$ 压成有限的、取最小即可。所以 $\mathbb R$ 上"有界闭"不能省：有界不闭（$\sin\frac1x$ 于 $(0,1)$）、闭但无界（$x^2$ 于 $[1,\infty)$）都会失败。

与 Lipschitz 的关系：Lipschitz ⇒ 一致连续，反之不然（$\sqrt x$ 在 $[0,1]$）。

> 相关知识点：[积分学基础 · 一致连续与 Heine–Cantor 定理](uniform-continuity.md) · 提问日期 2026-12-20

<a id="qa-x2-not-counterexample"></a>

## Q9. $x^2$ 在 $[1,\infty)$ 上不是一致连续吗？它怎么会是反例？

你说得对：**$x^2$ 在 $[1,\infty)$ 上确实不一致连续**，所以它不能用来反驳"不一致连续就是无界或振荡"。页面原来那条写得不严谨，已改写。

**那条误区本来想说什么**：不能靠"图像无界/振荡"来判不一致连续。但举 $x^2$ 当反例是错的——它无界、光滑、且**确实**不一致连续，正好符合那句错误说法，构不成反例。它真正的角色是讲义 p37–40 的反例 (b)：说明 Lemma 2.1.7 的"**有界**闭区间"中"有界"不能省（$[1,\infty)$ 闭但不紧）。

**正确的正反例要分开看**
- *无界但一致连续*：$x$ 在 $\mathbb R$；$\sqrt x$ 在 $[0,\infty)$（$|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$，取 $\delta=\varepsilon^2$）。
- *有界振荡但一致连续*：$\sin x$ 在 $\mathbb R$（$|\sin x-\sin y|\le|x-y|$）。
- *有界却不一致连续*：$\frac1x$ 在 $(0,1]$（$x_n=\frac1n,y_n=\frac1{n+1}$）；$\sin\frac1x$ 在 $(0,1)$。
- *无界且不一致连续*：$x^2$ 在 $[1,\infty)$（$x_n=n,\ y_n=n+\frac1{2n}$，函数值差 $>1$）。

**可靠的判据**还是两列点：$\exists\varepsilon_0>0$ 与 $x_n,y_n$ 使 $|x_n-y_n|\to0$ 但 $|f(x_n)-f(y_n)|\ge\varepsilon_0$。导数只能作充分条件：$f'$ 有界 $\Rightarrow$ Lipschitz $\Rightarrow$ 一致连续；$f'$ 无界不能反推不一致连续（$\sqrt x$ 在 $0$ 处导数无界，却一致连续）。

> 相关知识点：[积分学基础 · 一致连续与 Heine–Cantor 定理](uniform-continuity.md) · 提问日期 2026-12-20

<a id="qa-derivative-unbounded-not-criterion"></a>

## Q10. 能不能说：一致连续 ⇔ 存在 $x_n$ 使 $f'(x_n)\to\infty$？

**不能。** 无论写成"一致连续 $\Leftrightarrow$ $\exists x_n,\ f'(x_n)\to\infty$"，还是想用它判"不一致连续"，都不对。

**反例（最直接）**：$f(x)=\sqrt x$ 在 $[0,1]$ 上一致连续（有界闭区间上连续，或直接 $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$），但

$$f'(x)=\frac1{2\sqrt x}\to+\infty\quad(x\to0^+).$$

所以"导数沿着某列点趋于 $+\infty$"与一致连续**可以同时成立**，"导数无界 $\Rightarrow$ 不一致连续"是错的。

**导数能说什么（在区间上、处处可导时）**：
- $f'$ 有界 $\Rightarrow$（中值定理）$f$ 在区间上 Lipschitz $\Rightarrow$ 一致连续。
- 取逆否：对区间上**处处可导**的 $f$，若不一致连续，则 $|f'|$ 无界，即 $\exists x_n,\ |f'(x_n)|\to+\infty$（注意要加绝对值；$f(x)=-x^2$ 在 $[1,\infty)$ 上 $f'=-2x\to-\infty$，谈不上 $+\infty$）。
- 但这只是"不一致连续 $\Rightarrow$ $|f'|$ 无界"，**不是等价**：反向箭头被 $\sqrt x$ 否定。并且"处处可导"不能省——连续但不可导的函数（例如用无处可导的周期函数复合 $1/x$）根本没有 $f'$ 可用，没有导数语言就无法表述这条判据，而它们仍可以不一致连续。

**根本原因**：一致连续讲的是"$|x-y|\to0$ 时 $|f(x)-f(y)|\to0$ 对全定义域同步"，关心的是函数值差，不是斜率。导数大只说明局部陡，但只要陡的程度可积/可控（$\sqrt x$ 在 $0$ 的竖直切线），总变化仍可一致地小；而 $\sin\frac1x$ 在 $(0,1)$ 上不一致连续是振荡造成的函数值差恒为 $1$，不是"导数 $\to\infty$"本身。要判定，仍用定义的两列点：$|x_n-y_n|\to0$ 而 $|f(x_n)-f(y_n)|\ge\varepsilon_0$。

> 相关知识点：[积分学基础 · 一致连续与 Heine–Cantor 定理](uniform-continuity.md) · 提问日期 2026-12-20
