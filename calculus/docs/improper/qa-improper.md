# 本主题答疑精选

> 主题：反常积分 · 本主题答疑精选

本页按时间顺序收录学习过程中在本主题下提出过的问题与回答整理；每条末尾给出对应的知识点页面。
<a id="qa-why-monotone-2515"></a>

## Q1. Ex 2.5.15 / 2.5.17 为什么非要单调？不是只需连续/可积吗？

单调性在两个地方被真用到了：

- **Ex 2.5.15**（单调 $\Rightarrow$ 可积）：对等距分割，振幅 $\omega_k=g(x_k)-g(x_{k-1})$，Darboux 差 $\sum\omega_k\Delta x=\frac{b-a}{n}\sum(g(x_k)-g(x_{k-1}))=\frac{b-a}{n}(g(b)-g(a))\to0$，用单调把和**望远镜**压成总变差。连续函数也可积但要靠一致连续，是另一套证明。
- **Ex 2.5.17（Bonnet）**：$g\ge0$ 单调时把 $g$ 写成下降的权重，用 Abel 求和（分部积分）得 $\int_a^b fg=g(a)\int_a^\xi f$；单调保证每项权重差 $g(x_{k-1})-g(x_k)\ge0$ 且总变差有界。可积但剧烈变号的 $g$ 推不出这个界。

> 相关知识点：[积分技术 · 第二中值公式与无理函数](../integral-tech/second-mvt.md) · 提问日期 2026-12-03

<a id="qa-2516-monotone-g"></a>

## Q2. Ex 2.5.16 里 $\sup fg\le\sup f\sup g$ 对可积 $g$ 也成立，为什么定理还要求 $g$ 单调？

关键在截图里用的不是“$\sup g$”而是**端点值**：$\sup_{I_k}fg\le g(x_k)\sup_{I_k}f$、$\inf_{I_k}fg\ge g(x_{k-1})\inf_{I_k}f$。把 $\sup_{I_k}g$ 换成 $g(x_k)$、$\inf_{I_k}g$ 换成 $g(x_{k-1})$，只有 $g$ 递增时才对；一般的 $g$ 只能给到 $(\sup_{I_k}g)(\sup_{I_k}f)$，而且 $f,g$ 变号时 $\sup fg\le\sup f\sup g$ 是**错的**（例：$f=-1,-2$ 与 $g=-2,-1$ 分段在 $[0,\frac12],(\frac12,1]$，则 $fg\equiv2$，但 $\sup f\sup g=1<2$）。

你的观察是对的：$g$ 只要可积，$fg$ 仍可积（振幅估计 $\omega(fg)\le\sup|f|\,\omega(g)+\sup|g|\,\omega(f)$）。定理写单调是为下一串结论（Ex 2.5.17、2.5.18、Dirichlet/Abel）铺路，并让证明里出现 $\sum(g(x_k)-g(x_{k-1}))=g(b)-g(a)$ 的望远镜结构。

> 相关知识点：[积分技术 · 第二中值公式与无理函数](../integral-tech/second-mvt.md) · 提问日期 2026-12-09

<a id="qa-integral-fg-visual"></a>

## Q3. $\int f(x)g(x)\,dx$ 视觉上怎么理解？

最直接：乘积曲线 $f(x)g(x)$ 在 $x$ 轴上的带符号面积。但更有用的直觉是把 $g$ 当**权重**：

- 若 $g\ge0$，则 $\dfrac{\int_a^b fg}{\int_a^b g}$ 是 $f$ 关于权重 $g$ 的加权平均，必介于 $\inf f$ 与 $\sup f$ 之间；正的部分权重大、负的部分权重小，积分就是带权求和。
- **Bonnet 的图景**：单调下降的 $g$ 像调光灯（dimmer），从 $x=a$ 的全亮度 $g(a)$ 一路调暗；$\int fg=g(a)\int_a^\xi f$ 说总效果等于把全亮度只留在初始段 $[a,\xi]$ 后关掉。
- 离散版就是 Abel 求和/错位相减的加权平均。

> 相关知识点：[积分技术 · 第二中值公式与无理函数](../integral-tech/second-mvt.md) · 提问日期 2026-12-09

<a id="qa-delta-g-P"></a>

## Q4. $\Delta(g,P)$ 是不是就是 $g(a)-g(b)$？

不是。这里的 $\Delta(g,P)=S(P)-s(P)=\sum_k \omega_k(g)\,\Delta x_k$ 是分割 $P$ 上的**Darboux 差**（上达布和减下达布和），每项都带子区间宽度 $\Delta x_k$，不是端点差 $g(a)-g(b)$。

它衡量的是 $g$ 在小区间上的振幅加权和。当 $g$ 单调且取等距分割时，$\omega_k=g(x_k)-g(x_{k-1})$，于是

$$\Delta(g,P)=\frac{b-a}{n}\sum_{k=1}^n\bigl(g(x_k)-g(x_{k-1})\bigr)=\frac{b-a}{n}\bigl(g(b)-g(a)\bigr)\to0,$$

这是望远镜求和，因子 $\frac{b-a}{n}$ 来自等距的 $\Delta x_k$；没有这个因子它才等于 $g(b)-g(a)$。$g$ 只是可积时 $\Delta(g,P)\to0$ 但仍不等于端点差。

> 相关知识点：[积分技术 · 第二中值公式与无理函数](../integral-tech/second-mvt.md) · 提问日期 2026-12-09

<a id="qa-abel-transform-origin"></a>

## Q5. Ex 2.5.17 的证明像错位相减，怎么会想到它？

因为它就是**求和分部（Abel 变换）**，是分部积分的离散版：

$$\sum_{k=1}^n a_k b_k=A_n b_n-\sum_{k=1}^{n-1}A_k(b_{k+1}-b_k),\qquad A_k=\sum_{j\le k}a_j.$$

动机：$f$ 只可积时，局部值 $f$ 难控制，但**部分和积分** $F(x)=\int_a^x f$ 有界且好估。把 $g$ 写成 $g(a)-\sum\Delta g$，于是

$$\int_a^b fg=g(a)\int_a^b f-\int_a^b F\,dg.$$

单调性给出 $\int_a^b F\,dg$ 可用 $|F|$ 的界乘总变差 $g(a)-g(b)$ 控制，得到 Bonnet/Dirichlet 判别。和级数里的错位相减、Dirichlet 判别完全同源——都是“把难控的因子换成部分和，把变差推给单调权重”。

> 相关知识点：[反常积分 · Dirichlet 与 Abel 判别法](dirichlet-abel.md) · 提问日期 2026-12-09

<a id="qa-euler-trick"></a>

## Q6. Ex 2.6.1 用 Euler 公式的 trick，以前讲义里出现过吗？

复指数写法 $e^{i\theta}=\cos\theta+i\sin\theta$ 在 L38 的 Fourier 小节（p5–6）才正式使用；此前讲义没有把“复指数积分”作为例题介绍过。这里 Ex 2.6.1 的用法是：

$$\int_0^b e^{-(a+ki)x}\,dx=\frac{1-e^{-(a+ki)b}}{a+ki}\xrightarrow{b\to\infty}\frac{1}{a+ki}\qquad(a>0),$$

再取实部/虚部，同时得到 $\int_0^\infty e^{-ax}\cos kx\,dx=\frac{a}{a^2+k^2}$ 与 $\int_0^\infty e^{-ax}\sin kx\,dx=\frac{k}{a^2+k^2}$。

不用复指数也能做：对 $\int e^{-ax}\cos kx$ 连用两次分部积分，解一个关于 $I,J$ 的 $2\times2$ 线性方程组，结果相同但式子更长；复指数把它变成一次指数积分。

> 相关知识点：[反常积分 · Fourier 变换与形式反演](fourier-transform.md) · 提问日期 2026-12-09

<a id="qa-principal-value"></a>

## Q7. 什么是 PV（Cauchy principal value）？

**PV** = *principal value*（Cauchy 主值）。它是给本来发散的积分**用对称截断强行赋值**的约定：

$$\mathrm{PV}\int_{-\infty}^{\infty}f(x)\,dx=\lim_{b\to\infty}\int_{-b}^{b}f(x)\,dx,$$

内部有瑕点 $c$ 时用 $\mathrm{PV}\int_a^b f=\lim_{\varepsilon\to0^+}\left(\int_a^{c-\varepsilon}f+\int_{c+\varepsilon}^b f\right)$，两边截去同样距离让无穷大对称抵消。

关键：它**不是**普通反常积分。普通定义要求两尾独立收敛；$\mathrm{PV}\int x=0$ 但 $\int_{-\infty}^\infty x\,dx$ 发散，因为换路径 $\int_{-b}^{2b}x\,dx=\frac32b^2\to\infty$ 答案不同。PV 依赖对称约定，使用时必须写 PV；在 Fourier 变换/物理里对称抵消才有意义。若普通积分收敛，则 PV 必存在且相等。

> 相关知识点：[反常积分 · 反常积分的定义与 Cauchy 准则](improper-def.md) · 提问日期 2026-12-09

<a id="qa-fourier-inverses"></a>

## Q8. $F$ 与 $F^{-1}$ 是互逆的吗？

在合适条件下是算子互逆。取讲义约定

$$\mathcal F[f](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}f(x)\,dx,\qquad \mathcal F^{-1}[g](x)=\frac1{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}g(\xi)\,d\xi,$$

则 $\mathcal F^{-1}\circ\mathcal F=\mathrm{id}$、$\mathcal F\circ\mathcal F^{-1}=\mathrm{id}$，这正是 **Fourier 反演定理**；因子 $\frac1{2\pi}$ 就是为互逆配的。

形式计算 $\mathcal F^{-1}[\mathcal F[f]](x)=\frac1{2\pi}\iint e^{i\xi(x-y)}f(y)\,dy\,d\xi=\int f(y)\delta(x-y)\,dy=f(x)$ 用到了 $\frac1{2\pi}\int e^{i\xi t}d\xi=\delta(t)$，但二重积分不绝对收敛，需要条件：如 $f,\hat f\in L^1$（逐点成立）或 $L^2$（Plancherel 意义）或 Schwartz 类（绝对收敛）。所以不是无条件成立；讲义只作形式使用（p18 “assume convergent”）。

注意记号：$F^{-1}$ 也可能是倒数 $1/F$ 或反函数，这里是算子逆。

> 相关知识点：[反常积分 · Fourier 变换与形式反演](fourier-transform.md) · 提问日期 2026-12-09

<a id="qa-delta-sifting"></a>

## Q9. 为什么 $\int f(y)\delta(x-y)\,dy=f(x)$？这个等式是条件成立还是一般成立？

$\delta$ 不是函数，不能按逐点乘积的积分理解；它是分布（广义函数）。用**近似恒等**定义：取 $\rho\ge0$、$\int\rho=1$、支撑在 $[-1,1]$，令 $\delta_\varepsilon(u)=\rho(u/\varepsilon)/\varepsilon$，则 $\int\delta_\varepsilon=1$，于是

$$\int f(y)\delta_\varepsilon(x-y)\,dy=\int f(x+\varepsilon s)\rho(-s)\,ds\xrightarrow{\varepsilon\to0}f(x)\int\rho(-s)\,ds=f(x)$$

（$f$ 在 $x$ 连续，核支撑固定有界，可一致估计）。所以 $\int f(y)\delta(x-y)dy$ 是这一极限的简写。

**成立范围**：作为分布配对 $\langle\delta_x,f\rangle=f(x)$，对定义域内的 $f$（连续/检验函数）是**精确恒等式**，与核 $\rho$ 无关。“条件”只在于 $f$ 的类别：跳跃点给 $(f(x^+)+f(x^-))/2$（依赖对称核），a.e. 函数无意义，$\delta\cdot\delta$ 未定义。它还对应卷积单位元与 $F[\delta]=1$。

> 相关知识点：[反常积分 · Dirac δ 分布与筛选性质](delta-distribution.md) · 提问日期 2026-12-09

<a id="qa-ex267"></a>

## Q10. Ex 2.6.7(b) 是否蕴含 (a) 的前提，能直接用 (a) 的结论吗？

能，而且 (b) 的证明就是 (a)+FTC。

- **(a)**：若 $\lim_{x\to\infty}f(x)=A$ 存在且 $\int_a^\infty f$ 收敛，则 $A=0$（否则 $f$ 最终远离 0，积分发散）。
- **(b)**：设 $f\in C^1$，且 $\int_a^\infty f$ 与 $\int_a^\infty f'$ 都收敛。由 FTC，对每个有限 $b$ 有 $\int_a^b f'=f(b)-f(a)$；令 $b\to\infty$ 得 $\lim_{b\to\infty}f(b)=f(a)+\int_a^\infty f'=:A$ 存在，于是 (a) 的前提满足，再用 (a) 得 $A=0$。

注意：仅 $\int f'$ 收敛不能得 $A=0$（$f\equiv1$ 时 $\int f'=0$ 但 $A=1$、$\int f$ 发散），(b) 还需要 $\int f$ 收敛。$C^1$ 保证 FTC 可用。

> 相关知识点：[反常积分 · 反常积分的性质](improper-props.md) · 提问日期 2026-12-09

<a id="qa-searrow-notation"></a>

## Q11. $\searrow$ 箭头是什么意思？

$b_n\searrow 0$ 读作“**单调下降趋于 0**”，一个记号包含两件事：$b_1>b_2>\cdots>0$ 且 $\lim b_n=0$。类似地 $a_n\nearrow L$ 表示单调上升趋于 $L$；$\uparrow,\downarrow$ 也常这样用。

在 Leibniz 判别里，$b_n\searrow0$ 正是交错级数 $\sum(-1)^{n-1}b_n$ 收敛所需的“正项、递减、趋于 0”三个条件。例如 $b_n=\ln(1+\frac1n)\searrow0$，于是 $\sum(-1)^{n-1}b_n$ 收敛，而 $\sum b_n$ 发散（$b_n\sim1/n$），故条件收敛。

> 相关知识点：[反常积分 · 级数判别法：Leibniz、重排、Dirichlet/Abel](series-tests.md) · 提问日期 2026-12-09

<a id="qa-f-vs-f2-exercise-265"></a>

## Q12. Exercise 2.6.5：设 $f$ 在 $[a,\infty)$ 上连续非负，(a) $\int_a^\infty f\,dx$ 收敛能否推出 $\int_a^\infty |f|^2\,dx$ 收敛？(b) 反过来呢？

**两问都是 No**（$f\ge0$ 时 $|f|=f$、$|f|^2=f^2$）。两种失效机制不同：(b) 是"摊得太薄"（衰减不够快），(a) 是"挤成尖峰"（面积有限但高度无界）。

**(a) No，反例是尖峰列。**在 $[2,\infty)$ 上，对每个整数 $n\ge2$ 在 $[n-\frac1{n^3},\,n+\frac1{n^3}]$ 上放一个高 $n$ 的三角形：

$$f(x)=n\bigl(1-n^3\vert x-n\vert\bigr)\ \ (\vert x-n\vert\le\tfrac1{n^3}),\qquad f(x)=0\ \text{其他}.$$

$f$ 连续、非负，各尖峰支撑互不相交（$n=2$ 的支撑右端 $1.875$，而 $n=3$ 左端约 $2.963$）。每个三角形面积 $\frac12\cdot\frac{2}{n^3}\cdot n=\frac1{n^2}$，故

$$\int_2^\infty f\,dx=\sum_{n\ge2}\frac1{n^2}<\infty,\qquad \int_2^\infty f^2\,dx=\sum_{n\ge2}\frac12\cdot\frac{2}{n^3}\cdot n^2=\sum_{n\ge2}\frac1n=+\infty.$$

根源：无穷区间上 $\int f<\infty$ **不迫使 $f$ 有界**。若补上"$f$ 有界（$f\le M$）"，则 $f^2\le Mf$，(a) 变成成立；闭区间上连续自动有界，所以 (a) 只在无穷区间会坏。

**(b) No，反例 $f(x)=\frac1x$ on $[1,\infty)$。**

$$\int_1^\infty\frac{dx}{x^2}=1<\infty,\qquad \int_1^\infty\frac{dx}{x}=\lim_{R\to\infty}\ln R=+\infty.$$

一般地 $f(x)=x^{-p}$：$\int f^2$ 收敛 $\iff 2p>1\iff p>\frac12$；$\int f$ 收敛 $\iff p>1$。凡是 $\frac12<p\le1$ 都分离两问。即 (b) 的前提只保证"比 $x^{-1/2}$ 快"，而 $\int f$ 需要"比 $x^{-1}$ 快"。有限区间 $[a,b]$ 上它不会坏：Cauchy–Schwarz 给 $\int_a^b f\le\bigl(\int_a^b f^2\bigr)^{1/2}(b-a)^{1/2}$。

**一句话区分**：(a) 失效靠集中（高度 $\to\infty$、宽度缩得更快）；(b) 失效靠摊薄（有界但衰减慢）。做卷面回答时给这两个显式反例并核对连续性即可，再补一句"finite interval 上两向都成立（有界性 / C–S），失效只来自无限测度"。

> 相关知识点：[反常积分 · 反常积分的定义与 Cauchy 准则](improper-def.md) · 提问日期 2026-12-20

<a id="qa-limit-zero-vs-integral-exercise-266"></a>

## Q13. Exercise 2.6.6：设 $f$ 在 $[a,\infty)$ 上连续非负。(a) $\int_a^\infty f$ 收敛能否推出 $\lim_{x\to\infty}f(x)=0$？(b) $\lim_{x\to\infty}f(x)=0$ 能否推出 $\int_a^\infty f$ 收敛？(c) 找一个 $[a,\infty)$ 上连续正值函数 $f$，使 $\int_a^\infty f$ 收敛，但对任意 $p>1$ 都有 $\lim_{x\to\infty}x^p f(x)=\infty$。

**(a) No，(b) No，(c) $f(x)=\dfrac1{x(\ln x)^2}$（$x\ge e$）。**

**(a) No：积分收敛只看面积，不迫使函数值趋零。**在 $[2,\infty)$ 上，对每个整数 $n\ge2$ 在 $[n-\frac1{n^2},n+\frac1{n^2}]$ 上放高 $1$ 的三角形

$$f(x)=\max\bigl(0,\;1-n^2\vert x-n\vert\bigr),$$

支撑互不相交，每块面积 $\frac12\cdot\frac{2}{n^2}\cdot1=\frac1{n^2}$，故 $\int_2^\infty f=\sum_{n\ge2}\frac1{n^2}<\infty$；但 $f(n)=1$ 对一切 $n$ 成立，$\lim_{x\to\infty}f(x)$ 不存在（更不等于 $0$）。（把高度换成 $n$、半宽换成 $1/n^3$ 即 2.6.5(a) 的反例，此时 $f(n)=n\to\infty$，同时否掉"$f$ 有界"。）对比：非负级数 $\sum a_n<\infty$ 一定 $a_n\to0$（$a_n=S_n-S_{n-1}$），连续版失效正是因为可积性不控制逐点值。

**(b) No：$f\to0$ 没给衰减速度。**$f(x)=\frac1x$ on $[1,\infty)$：$f\to0$，但 $\int_1^\infty\frac{dx}{x}=\infty$。更一般 $x^{-p}$ 凡 $0<p\le1$ 都发散。要保证收敛得脱"$0$"更快，如 $f\le Cx^{-q}$（$q>1$ 最终成立）。

**与 Ex 2.6.7(a) 合看**：若 $\lim_{x\to\infty}f$ 存在且 $\int f$ 收敛，则极限必为 $0$；2.6.6(a) 说明极限可以不存在，2.6.6(b) 说明极限为 $0$ 也不够——"$f\to0$"对收敛既非充分也非必要。

**(c) $f(x)=\dfrac1{x(\ln x)^2}$ on $[e,\infty)$。**
- 连续、正值（$x\ge e\Rightarrow\ln x\ge1$）。
- $\displaystyle\int_e^R\frac{dx}{x(\ln x)^2}=\left[-\frac1{\ln x}\right]_e^R=1-\frac1{\ln R}\to1<\infty$。
- 对任意 $p>1$：$\displaystyle x^p f(x)=\frac{x^{p-1}}{(\ln x)^2}\to+\infty$（$p-1>0$，幂压过对数）。
它落在 $p$-判别法的边界 $x^{-1}$ 上，靠 $(\ln x)^{-2}$ 多收一点面积；$\int x^{-1}(\ln x)^{-q}$ 当且仅当 $q>1$ 收敛，所以比任何 $x^{-p}\ (p>1)$ 都慢。

> 相关知识点：[反常积分 · 反常积分的定义与 Cauchy 准则](improper-def.md) · 提问日期 2026-12-20

<a id="qa-continuity-already-in-265-266"></a>

## Q14. 2.6.5 和 2.6.6 里"再加 $f$ 连续"，结论会变吗？

**不会——两题题干本来就写着 $f$ 在 $[a,\infty)$ 上 continuous and non-negative**（L39 p19–p20），而且所有反例都已经是连续（甚至正值）的：
- 2.6.5(a) 尖峰 $f(x)=n(1-n^3\vert x-n\vert)$ on $\vert x-n\vert\le n^{-3}$：分段线性、在支撑端点降为 $0$，连续非负；
- 2.6.5(b) $1/x$ on $[1,\infty)$、2.6.6(c) $1/(x\ln^2x)$ on $[e,\infty)$：连续正值；
- 2.6.6(a) 高 $1$ 宽 $2/n^2$ 的三角形尖峰：连续非负；2.6.6(b) 仍是 $1/x$。
所以答案仍全是 **No**。连续性是逐点的正则性，挡不住"面积集中成尖峰"或"整体衰减太慢"——障碍在**无限测度 + 可积性不控制逐点值/衰减速度**，不在连续性。

**真正能翻转结论的额外条件**：
- 2.6.5(a)：$f$ 有界（$f\le M\Rightarrow f^2\le Mf$）或 $f$ 单调递减（则 $xf(x)\to0\Rightarrow f^2\le\varepsilon f/a$）；$f$ 有界单调不必都加。
- 2.6.5(b)：把区间换为有限（C–S）；无穷区间上没有简单"有界型"修补（$1/x$ 已有界）。
- 2.6.6(a)：$\lim_{x\to\infty}f$ **存在** 即可（2.6.7(a)：收敛 + 极限存在 $\Rightarrow$ 极限为 $0$）；或 $f$ 单调（保证极限存在）。
- 2.6.6(b)：要定量衰减，如最终 $0\le f\le Cx^{-q}$（$q>1$）；仅"$f\to0$"或"$f$ 连续"都不够。

> 相关知识点：[反常积分 · 反常积分的定义与 Cauchy 准则](improper-def.md) · 提问日期 2026-12-20

<a id="qa-cs-b-implies-a-exercise-269"></a>

## Q15. Ex 2.6.9 里，能不能直接用 (b) 推出 (a)？

**能。** 已知 $\int_a^\infty\vert f\vert^2$、$\int_a^\infty\vert g\vert^2$ 收敛，记 $C=\int_a^\infty\vert f\vert^2\cdot\int_a^\infty\vert g\vert^2<\infty$。

1. 在有限区间 $[a,b]$ 上用 Cauchy–Schwarz（$f,g$ 连续故都是普通积分）：

$$\left(\int_a^b\vert fg\vert\right)^2\le\int_a^b\vert f\vert^2\int_a^b\vert g\vert^2\le\int_a^\infty\vert f\vert^2\int_a^\infty\vert g\vert^2=C.$$

2. 于是 $F(b)=\int_a^b\vert fg\vert$ 关于 $b$ 递增且 $F(b)\le\sqrt C$ 有上界，故 $\lim_{b\to\infty}F(b)$ 存在且 $\le\sqrt C$——这正是 (a) $\int_a^\infty\vert fg\vert$ 收敛（有界单调函数极限存在；也可引 Prop 2.6.6 / MCT）。
3. 对第 1 步令 $b\to\infty$（此时 (a) 已给出左端极限）即得 (b)：$\left(\int_a^\infty\vert fg\vert\right)^2\le\int_a^\infty\vert f\vert^2\int_a^\infty\vert g\vert^2$。

所以 (b) 的不等式就是 (a) 所需的**一致上界**：(b) $\Rightarrow$ (a)。若把 (b) 中的 $\int_a^\infty\vert fg\vert$ 理解为非负函数的广义积分（取值 $[0,+\infty]$），右边有限而左边 $=+\infty$ 不可能，更是一眼推出 (a)。注意 (b) 比 (a) 强：它是带精确常数界的 (a)。

**另证 (a) 更短**：逐点 $\vert fg\vert\le\frac12(\vert f\vert^2+\vert g\vert^2)$，比较判别立即得 $\int_a^\infty\vert fg\vert\le\frac12\left(\int\vert f\vert^2+\int\vert g\vert^2\right)<\infty$。但这给不出乘积型常数界 (b)，(b) 必须用 C–S。

**与 2.6.5(b) 不矛盾**：单个 $f\in L^2$ 未必 $L^1$（$1/x$，2.6.5(b) 反例），但**两个** $L^2$ 函数的乘积一定 $L^1$。

> 相关知识点：[反常积分 · 比较判别与 p 积分](comparison-tests.md) · 提问日期 2026-12-20

<a id="qa-minkowski-from-cs-exercise-269c"></a>

## Q16. 把 Ex 2.6.9(c) 两边平方再减去 $\int\vert f\vert^2+\int\vert g\vert^2$，得到 LHS $\le0$、RHS $\ge0$，是不是太容易了？

**平方+相减合法，但"减完 LHS $\le0$"不对。** 记 $\|h\|_2=\left(\int_a^\infty\vert h\vert^2\right)^{1/2}$。

两边非负，平方等价于

$$\|f-g\|_2^2\le\bigl(\|f\|_2+\|g\|_2\bigr)^2=\|f\|_2^2+\|g\|_2^2+2\|f\|_2\|g\|_2.$$

减去 $\|f\|_2^2+\|g\|_2^2$ 后

$$\text{LHS}=\|f-g\|_2^2-\|f\|_2^2-\|g\|_2^2=-2\int_a^\infty\mathrm{Re}(f\bar g)\,dx,\qquad \text{RHS}=2\|f\|_2\|g\|_2\ge0.$$

LHS 符号**不定**，等于 $-2\int\mathrm{Re}(f\bar g)$：只有 $\int\mathrm{Re}(f\bar g)\ge0$（例如 $f,g\ge0$）时才有 LHS $\le0$。反例：取 $g=-f$，则 $\|f-g\|_2^2=4\|f\|_2^2$，LHS $=+2\|f\|_2^2>0$，RHS $=2\|f\|_2^2$，恰好取等——不等式仍成立，但不是靠"LHS $\le0\le$ RHS"。

所以剩下要证的恰好是 C–S 的下半支：

$$\int_a^\infty\mathrm{Re}(f\bar g)\,dx\ge-\|f\|_2\|g\|_2.$$

它由 $\left\vert\int_a^\infty f\bar g\,dx\right\vert\le\int_a^\infty\vert f\vert\,\vert g\vert\,dx\le\|f\|_2\|g\|_2$ 得到，最后一步就是 (b)。故 **(b)（C–S）$\Rightarrow$ (c)（三角不等式）只需三行**——本来就该容易：这叫 Minkowski，是 C–S 的标准推论，三问的安排就是"可积 → C–S → 三角"。

**$f,g\ge0$ 时确实一步到位**：$\int\mathrm{Re}(f\bar g)\ge0\Rightarrow\|f-g\|_2^2\le\|f\|_2^2+\|g\|_2^2\le(\|f\|_2+\|g\|_2)^2$。一般情形 $f,g$ 可变号，交叉项可负，必须用 (b) 的绝对值控制。级数的 $\ell^2$ 版（p28）同理，用离散 C–S。

> 相关知识点：[反常积分 · 比较判别与 p 积分](comparison-tests.md) · 提问日期 2026-12-20
