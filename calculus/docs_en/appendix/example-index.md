# 例题与习题补编（逐页核对后新增）

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

本页收录此前**未在正文中按编号出现**的讲义编号条目：全部是 Example / Exercise（以及少量 Question / Proposition），覆盖 L4–L46 共 28 讲，共 **87 条**（含 3 条跨讲复犯编号与 2 条 L46 的跨书引用笔误，下方已逐一注明）。至此讲义中可读部分的 **362/362** 个编号条目均可在站点检索到。

阅读方式：每条给出编号、slide 位置、题面要点与结论/方法，并链到正文中对应方法的知识点页。正文的概念与证明在对应主题页；本页只做例题层面的补全。讲授日期见各讲目录（`appendix/lecture-toc`）。

---

## L4 §1.5 连续（[连续的定义](../limits/continuity-def.md)）

- **Example 1.1.19**（slide 4）分段函数 $f(x)=x\,(x<0)$、$1\,(0\le x<1)$、$2\,(x=1)$、$x\,(x>1)$ 的连续性：$x=0$ 处左右极限 $0,1$ 不等；$x=1$ 处 $\lim_{x\to1}f=1\ne f(1)=2$ 但左连续，故只在 $x=1$ 左连续、$x=0$ 与 $x=1$ 为间断点。

## L5 §1.5 连续函数的运算与复合（[连续的运算性质](../limits/continuity-props.md)、[介值定理](../limits/ivt.md)）

- **Exercise 1.1.22**（slide 18）复合函数的连续性：(a) $f$ 在 $c$ 连续、$g$ 在 $f(c)$ 连续 $\Rightarrow g\circ f$ 在 $c$ 连续；(b) $f$ 在开区间 $I$ 连续、$g$ 在 $\mathbb R$ 连续 $\Rightarrow g\circ f$ 在 $I$ 连续。
- **Example 1.1.23**（slide 19）$f(x)=x$，$g(y)=1\,(y\ne0)$、$g(0)=0$：$g\circ f$ 在 $c$ 处极限为 $1$ 而 $g(f(c))=0$。说明外函数 $g$ 在该点**不连续**时，$\lim g(f(x))\ne g(\lim f(x))$。
- **Exercise 1.1.24**（slide 21）若 $\lim_{y\to b}g(y)=L$、$\lim_{x\to c}f(x)=b$，且 $0<|x-c|<\delta_0$ 时 $f(x)\ne b$，则 $\lim_{x\to c}g(f(x))=L$——复合极限定理中"$f(x)$ 避开 $b$"的假设。
- **Exercise 1.1.26**（slide 31）实系数奇次多项式至少有一个实根：$x\to\pm\infty$ 时两端异号，用 IVT。

## L6 §1.6 无穷极限与渐近线（[无穷与渐近线](../limits/infinity-asymptote.md)）

- **Example 1.1.32**（slide 15）水平渐近线：(1) $f(x)=\dfrac{\sin x+\cos x}{1+x^2}\to0$，故 $y=0$ 是 $x\to\pm\infty$ 的水平渐近线；(2) $g(x)=\sqrt{1-\dfrac1{x^2}}\to1\ (|x|\ge1)$，故 $y=1$ 是两侧水平渐近线。
- **Example 1.1.33**（slide 19）$h(x)=\sqrt{\dfrac{1-\sin x}{x^2}}$，区域 $(-\infty,0)\cup[a,\infty)$（$a$ 为 $x^2=\sin x$ 的唯一正根）：$x\to0^-$ 时分子趋于 $1$、分母趋于 $0^+$，$h\to+\infty$，故 $x=0$ 是垂直渐近线（$a$ 只决定右段定义域起点）。
- **Example 1.1.34**（slide 24）斜渐近线：$\dfrac{x^2-3}{2x-4}=\dfrac{x+2}{2}+\dfrac{1}{2(x-2)}$，故当 $x\to\pm\infty$ 时 $y=\dfrac{x+2}{2}$ 为斜渐近线。
- **Example 1.1.35**（slide 27）$f(x)=\dfrac{x^3}{(x+2)(x-1)}$：(a) 垂直渐近线 $x=-2,1$；(b) 斜渐近线 $y=x-1$（$x\to\pm\infty$ 同一支）。
- **Exercise 1.1.36**（slide 30）$f(x)=\dfrac1x\sin\dfrac1x$ 在 $x=0$ 附近振幅 $\dfrac1x\to\infty$ 且上下振荡，$|f|$ 不趋于 $+\infty$，**没有**垂直渐近线。

## L7 §1.7 数列极限（[数列极限与确界](../limits/sequence-limit.md)）

- **Exercise 1.1.39**（slide 4）收敛数列的极限唯一：若 $a_n\to L,M$，取 $\varepsilon=|L-M|/3$ 导出矛盾。
- **Example 1.1.40**（slide 5）判别收敛并证明：(a) $(-1)^n$ 发散（两子列极限不同）；(b) $\dfrac{\sin n-n^2}{n^3+1}\to0$；(c) $\dfrac{(-1)^{\lfloor\sqrt n\rfloor}}{n}\to0$（夹逼）。
- **Example 1.1.41**（slide 14）(a) $(-1)^n n$ 无极限且非 $\pm\infty$；(b) $\dfrac{a^n}{n!}\to0\ (a>0)$；(c) $\dfrac{n^n}{n!}\to+\infty$（比值 $n+1\to\infty$）。
- **Exercise 1.1.42**（slide 15）数列极限的四则法则：和、差、积、商（分母极限非零）以及根式法则。
- **Exercise 1.1.43**（slide 17）(a) 收敛数列必有界（取 $\varepsilon=1$）；(b) 若 $a_n\to a>0$，则 $n>N$ 后 $a_n>0$。
- **Exercise 1.1.44**（slide 22）$f$ 在 $L$ 连续且各 $a_n$ 在定义域内、$a_n\to L$，则 $f(a_n)\to f(L)$（用数列准则或连续定义）。
- **Exercise 1.1.45**（slide 33）$f$ 在 $[M,\infty)$ 上：$\lim_{x\to\infty}f(x)=L$ 当且仅当对任意 $a_n\to+\infty$ 有 $f(a_n)\to L$；$\lim_{x\to\infty}f(x)=+\infty$ 当且仅当对任意 $a_n\to+\infty$ 有 $f(a_n)\to+\infty$。
- **Example 1.1.47**（slide 41）求上下确界：(a) $\frac{(-1)^n}{n}$：$\inf=-1$、$\sup=\frac12$；(b) $(-1)^n n$ 上下都无界；(c) $n^{(-1)^n}$（写成 $n(-1)^n$ 的幂式）：偶数项 $n$、奇数项 $1/n$，$\sup=+\infty$、$\inf=0$；(e) $a_1=\sqrt2,\ a_{n+1}=\sqrt{2+a_n}$：单调增有上界，$\inf=\sqrt2$、$\sup=2$。

## L10 微分与线性化（[线性化与微分](../derivative/linearization.md)、[导数定义](../derivative/derivative-def.md)）

- **Example 1.2.17**（slide 28）$f(x)=\sqrt{1+x}$ 在 $x=0$：$\mathrm dy=\frac12\mathrm dx$；并在 $|x|<\frac12$ 上估计 $\Delta y-\mathrm dy$（用二阶导控制，误差 $O(\mathrm dx^2)$）。
- **Example 1.2.18**（slide 32）在 $x=0$ 处求微分：(a) $g(x)=x^2\sin\frac1x$；(b) $h(x)=x^2D(x)$（Dirichlet 函数）；(c) 分段取有理/无理情形不同的函数——只有 $g$ 在 0 可微，$h,u$ 只能用定义验证不可微。
- **Exercise 1.2.19**（slide 34）$\Delta y=A\Delta x+\eta(x)\Delta x$ 且 $\Delta x\to0$ 时 $\eta\to0$，则 $f$ 在 $x_0$ 可微且 $A=f'(x_0)$——微分的等价刻画。
- **Exercise 1.2.20**（slide 36）证明"线性化解 $+o(\Delta x)$"与"$\Delta y/\Delta x$ 有极限"两种可微定义等价。
- **Example 1.2.21**（slide 42）考察连续、可微、连续可微三层次：(a) $x^2\sin\frac1x$（在 0 可微且导函数连续？导函数在 0 极限存在）；(b) $x\sin\frac1x$（连续不可微）；(c) 第三个变体用于区分"导数存在但不连续"。

## L11–L12 §2.1–§2.2 极值、单调、凸性（[极值与 Fermat](../derivative/extremum-fermat.md)、[单调性](../derivative/monotonicity.md)、[凸性](../derivative/convexity.md)）

- **Example 1.2.22**（slide 4）在给定定义域 $D$ 上求整体最大/最小值：(a) 分段 $|x|$（在 $x=\pm1$ 修补为 $\frac12$）$D=[-1,1]$；(b) $g(x)=\arctan x$，$D=\mathbb R$（无最值，有上下确界 $\pm\pi/2$）。强调定义域与最值可达性。
- **Example 1.2.23**（slide 20）局部极值：(a) $\sin x$（无穷多极大/小）；(b) $x\sin x$；(c) $\sin\frac1x$（振荡无局部极值结构）；(d) $x\sin\frac1x$。
- **Example 1.2.24**（slide 23；$L12$ slide 16 复看）$f(x)=(x-1)x^{2/3}$：$f'(x)=\frac13(5x-2)x^{-1/3}\ (x\ne0)$，在 $x=0$ 不可导，但 $f$ 在 $x=0$ 取局部极大 $0$；L12 用符号表 $( - \infty,0):+,(0,\frac25):-,\frac25:0,(\frac25,\infty):+$ 说明。
- **Example 1.2.25**（slide 25）边界点最值：$D=[-1,1]$，$y=x^{1/99},x^{1/3},x,x^3,x^{99}$ 都在 $x=-1$ 取最小、$x=1$ 取最大，而端点处导数不消失——Fermat 定理要求内点。
- **Exercise 1.2.32**（slide 58）$f\in C^2[a-\delta,a+\delta]$，微分 $\mathrm dy$，则 $|\Delta x|<\delta$ 时 $|\Delta y-\mathrm dy|\le\frac12\max_{|x-a|\le\delta}|f''(x)|\Delta x^2$。
- **Exercise 1.2.33**（slide 60）$f$ 在 $[a,b]$ 连续、$(a,b)$ 可微，若 $\lim_{x\to a^+}f'(x)$ 存在，则 $f'_+(a)$ 存在且等于该极限（用 MVT）。
- **Example 1.2.39**（slide 26）严格凸性：(a) $x^2$ 在 $\mathbb R$；(b) $x^n$（$n>1$）在 $(0,\infty)$；(c) $x^{2n}$ 在 $\mathbb R$——由定义或 $f''$ 判别。
- **Example 1.2.43**（slide 54）用 Prop 1.2.11 证：(a) $y=x^{2n}$ 严格凸；(b) $y=\frac1x$ 在 $(0,\infty)$ 严格凸；(c) $y=\sin x$ 在 $[0,\pi]$ 严格凹。
- **Example 1.2.44**（slide 58）$f(x)=x^{4/3}$：$f'(x)=\frac43x^{1/3}$、$f''(x)=\frac49x^{-2/3}\ (x\ne0)$，$f'$ 在 $\mathbb R$ 上严格增，故曲线严格凹向上，尽管 $f''(0)$ 不存在——与"$f''=0$ 个别点无妨"对照。

## L13 §2.2 拐点与作图（[曲线作图与 Newton 法](../derivative/curve-sketching.md)）

- **Example 1.2.45**（slide 6）求拐点：(a) $x^{5/3}$；(b) $x^{1/3}$；(c) $x^4$；(d) $x^{2/3}$。要点：$f''$ 变号处才是拐点；$f''(0)$ 不存在的点需检查两侧凹凸是否改变（$x^{2/3}$ 在 0 是尖点、$x^4$ 处 $f''=12x^2$ 不变号无拐点）。

## L14 §2.3 不定积分（[原函数与不定积分](../derivative/antiderivative.md)）

- **Example 1.2.48**（slide 10）求原函数：(a) $\frac1{x^2}$（$-\frac1x+C$）；(b) $\sqrt[3]{x}$（$\frac34x^{4/3}+C$）；(c) $\sum a_k(x+b_k)^k$；(d) $\sum a_kx(x^2+b_k)^k$；(e) $\sum[a_k\cos kx+b_k\sin kx]$。
- **Exercise 1.2.49**（slide 13）若 $F'=f$，则 $\int f\,dx=F(x)+C$。页面给出"天真证明"的漏洞：两边都是原函数不能直接相减，须用"同一区间上原函数相差常数"（Cor 1.2.8）。
- **Example 1.2.50**（slide 18）直接积：(a) $\int\cos x\,dx=\sin x+C$；(b) $\int\sum a_kx^k\,dx$；(c) $\int(k\sqrt{x}+a_k)\,dx$；(d) $\int\frac{dx}{(x+b_k)^k}$。
- **Example 1.2.51**（slide 19）$a>0$：$\int|x-a|\,dx=\frac12(x-a)|x-a|+C$（分段求原函数并拼接常数）。
- **Exercise 1.2.53**（slide 30）$\int|\sin x|\,dx$：按 $(2n\pi,(2n+1)\pi]$ 与 $((2n+1)\pi,2(n+1)\pi)$ 分段写 $f$，逐段求原函数再拼成连续可导的整体。

## L17 定积分性质（[定积分的性质](../integration/integral-props.md)）

- **Exercise 2.1.17**（slide 20）$f$ 在 $[a,b]$ 连续、$\int_a^b f=0$，则存在 $c$ 使 $f(c)=0$：由积分中值定理（或最值 + 介值）；$a\ne b$ 保证区间不退化。

## L18 微积分基本定理（[FTC](../integration/ftc.md)）

- **Example 2.1.20**（slide 22）Riemann 函数 $\zeta$ 可积但不连续，$\dfrac{d}{dx}\int_a^x\zeta(t)dt=0\ \forall x$，故变上限积分是常数而非 $\zeta$ 的原函数——区分"变上限积分"与"原函数"。
- **Example 2.1.21**（slide 23）(a) $f(x)=-\cos\frac1x+2x\sin\frac1x$（$x\ne0$）、$f(0)=0$ 有原函数 $F(x)=x^2\sin\frac1x$，但 $f$ 在 0 不连续；(b) 另一例说明 f 有原函数但 ftc（$F'=f$ 连续条件下）的假设不能乱用。
- **Example 2.1.22**（slide 27）求导：(a) $\frac{d}{dx}\int_a^b\sin(x^2)dx=0$；(b) $\frac{d}{db}\int_a^b\sin(x^2)dx=\sin(b^2)$；(c) $\frac{d}{da}\int_a^b\sin(x^2)dx=-\sin(a^2)$——看清自变量落在上限、下限还是被积函数里。

## L19 换元与分部积分（[换元法](../integration/substitution.md)、[分部积分](../integration/by-parts.md)）

- **Example 2.1.27**（slide 7）(a) $\int\sqrt{1+x}\,dx$；(b) $\int\sin(x^2+x)(2x+1)\,dx$；(c) $\int\sin^2x\cos x\,dx$；(d) $\int\frac{x\,dx}{\sqrt{2x+1}}$；(e) $\int\frac{2z\,dz}{\sqrt[3]{z^2+1}}$。
- **Example 2.1.28**（slide 13）$\int_0^1\frac{4x^3}{\sqrt[5]{x^4+1}}dx$：令 $u=x^4+1$，$du=4x^3dx$，上下限 $1\to2$，得 $\frac56(2^{6/5}-1)$。
- **Example 2.1.31**（slide 19）对称区间：(a) $\int_{-1}^1x^{2n+1}dx=0$；(b) $\int_{-\pi/2}^{\pi/2}\sin x\,dx=0$；(c) $\int_{-\pi/2}^{\pi/2}\cos x\,dx=2\int_0^{\pi/2}\cos x\,dx=2$。
- **Example 2.1.32**（slide 23）(a) $\int x\cos x\,dx=x\sin x+\cos x+C$；(b) $\int x^n\cos x\,dx$（分部递推降幂）。
- **Example 2.1.33**（slide 25）$\int\cos^n x\,dx$、$\int\sin^n x\,dx$ 的递推公式（分部积分后回代解出）。
- **Example 2.1.34**（slide 28）$\int\sin^{2p+1}x\cos^n x\,dx$、$\int\sin^m x\cos^{2q+1}x\,dx$、$\int\cos^{2p}x\sin^{2q}x\,dx$：奇次幂拆一个凑微分，或偶次用倍角降幂。

## L20 面积与体积（[面积与体积](../integration/area-volume.md)）

- **Example 2.2.3**（slide 17）由直线 $y=2-x$ 与曲线 $y=\sqrt{2x-x^2}$ 围成的区域面积（$2x-x^2=1-(x-1)^2$，取上方函数减下方函数积分）。
- **Example 2.2.4**（slide 24）椭圆 $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ 的面积：切片 $y=\pm b\sqrt{1-x^2/a^2}$，积分得 $\pi ab$。
- **Example 2.2.5**（slide 31）椭球体积：按 $x$ 切片，截面 $\frac{y^2}{b^2}+\frac{z^2}{c^2}\le1-\frac{x^2}{a^2}$ 是椭圆，面积 $\pi bc(1-x^2/a^2)$，积分得 $\frac43\pi abc$。
- **Example 2.2.6**（slide 36）椭圆绕 $x$ 轴旋转成旋转椭球，用圆盘法求体积。
- **Example 2.2.7**（slide 41）抛物线 $y=x^2$ 与直线 $y=2x$ 第一象限区域绕 **$y$ 轴**旋转：对 $y$ 积分（垫圈法，内外半径 $x=\sqrt y$ 与 $x=y/2$）。

## L21 弧长、旋转面（[弧长、旋转面与物理应用](../integration/arc-surface-physics.md)）

- **Example 2.2.9**（slide 13）$y=\frac{x^3}{12}+\frac1x,\ 1\le x\le4$ 的弧长：$y'=\frac{x^2}{4}-\frac1{x^2}$，$1+(y')^2=(\frac{x^2}{4}+\frac1{x^2})^2$，弧长 $\int_1^4(\frac{x^2}{4}+\frac1{x^2})dx$。
- **Example 2.2.10**（slide 14）半径 $a$ 的圆周长：上半圆 $y=\sqrt{a^2-x^2}$ 的弧长乘 2，得 $2\pi a$。
- **Example 2.2.11**（slide 19）同 Example 2.2.9 的曲线，写出弧微分 $\mathrm ds=(\frac{x^2}{4}+\frac1{x^2})dx$（被积式恰为完全平方，平方根可去）。
- **Example 2.2.12**（slide 33）$y=2\sqrt x,\ 1\le x\le2$ 绕 $x$ 轴旋转的曲面面积：$\int 2\pi y\sqrt{1+(y')^2}\,dx$。

## L23–L25 对数与指数（[对数](../transcendental/logarithm.md)、[指数](../transcendental/exponential.md)）

- **Exercise 2.3.10**（$L23$ slide 48）(a) $\lim_{x\to0}\frac{\ln(1+x)}{x}=1$；(b) $\lim_{x\to0}\frac{\ln(1+x)-x}{x}=0$（L'Hôpital 或 Taylor）。
- **Proposition 2.3.11**（$L25$ slide 4）$a>0,a\ne1$：$\log_a x=\frac{\ln x}{\ln a}$；$(\log_a u)'=\frac1{\ln a}\cdot\frac{u'}u$。
- **Example 2.3.16**（$L24$ slide 15）(a) $\int\frac{dx}{1+e^{2x}}$（凑 $u=e^x$ 或拆 $1-\frac{e^{2x}}{1+e^{2x}}$）；(b) $\int\frac{dx}{\sqrt{1+e^x}}$（令 $u=\sqrt{1+e^x}$ 有理化）。
- **Exercise 2.3.18**（$L24$ slide 20）(a) $\int e^x\sin x\,dx$；(b) $\int e^x\cos x\,dx$（两次分部回代得 $\frac12e^x(\sin x-\cos x)+C$ 等）；(c) $\int x^ne^xdx$ 递推。
- **Exercise 2.3.20**（$L24$ slide 37）$u(x)^{v(x)}=e^{v\ln u}$，两边求导得幂指函数求导公式 $(u^v)'=u^v(v'\ln u+v\frac{u'}u)$。
- **Exercise 2.3.21**（$L25$ slide 8）(a) $\lim_{x\to0}(x+e^x)^{1/x}$；(b) $\lim_{x\to0^+}(\cos\sqrt x)^{1/x}$；(c) $\lim_{x\to\infty}(\sin\frac1x+\cos\frac1x)^x$（化 $e^{\frac{\ln(\cdot)}{1/x}}$）。
- **Exercise 2.3.22**（$L25$ slide 19）求导：(a) $e^{e^{e^x}}$；(b) $x^x$；(c) $x^{x^x}$；(d) $x^{x^a}+x^{a^x}+a^{x^x}$——全用对数求导。
- **Exercise 2.3.23**（$L25$ slide 22）(a) $\lim_{x\to a}\frac{a^x-x^a}{x-a}\ (a>0)$；(b) $\lim_{x\to0}\frac{(1+x)^{1/x}-e}{x}$；(c) $\lim_{x\to0}(1+x)^{1/x^2}e^{-1/x}$。
- **Exercise 2.3.24**（$L25$ slide 29）(a) $\lim_{x\to0}\left(\frac{1+\tan x}{1+\sin x}\right)^{1/\sin^3x}$；(b) $\lim_{x\to a}\left(\frac{\sin x}{\sin a}\right)^{1/(x-a)},\ 0<a<\pi$。

## L28–L30 L'Hôpital 与阶（[L'Hôpital 法则](../lhopital-taylor/lhopital.md)、[无穷小的阶](../lhopital-taylor/orders.md)）

- **Exercise 2.4.7**（$L28$ slide 29）先化简再用 L'Hôpital：(a) $\lim_{x\to0^+}\frac{np\ln(1+x)}{e^{n\sqrt\ln(1+x)}-1}$；(b) $\lim_{x\to0}\frac{a^x-a^{\sin x}}{x^3}$；(c) $\lim_{x\to0}\frac{\cos(\sin x)-\cos x}{x^4}$。
- **Exercise 2.4.8**（$L28$ slide 44）(a) $\lim_{x\to\infty}\frac{\ln x}{x^p}=0$；(b) $\lim_{x\to\infty}\frac{x^p}{e^x}=0$；(c) $\lim_{x\to\infty}\frac{x^p}{e^{ax}}=0$；(d) $\lim_{x\to0^+}\frac{\ln\sin ax}{\ln\sin bx}$；(e) $\lim_{x\to\infty}\frac{(\int_0^xe^{t^2}dt)^2}{\int_0^xe^{2t^2}dt}$。
- **Exercise 2.4.9**（$L28$ slide 47）(a) $\lim_{x\to0^+}x\ln x=0$；(b) $\lim_{x\to0}(\cot x-\frac1x)$；(c) $\lim_{x\to0}\left[\frac1{\ln(x+\sqrt{1+x^2})}-\frac1{\ln(1+x)}\right]$。
- **Exercise 2.4.10**（$L28$ slide 53；$L29$ slide 42 复看）$f(x)=\frac1{x^\alpha}-\frac1{e^x-1}$，问 $\alpha$ 取何值 $x\to0^+$ 极限存在；复看版改写为 $\frac{e^x-1-x^\alpha}{x^\alpha(e^x-1)}$，用 $e^x=1+x+o(x)$ 比较 $x^\alpha$ 与 $x^2$ 的阶分类。
- **Example 2.4.16**（$L29$ slide 23）比较 $x\to 0$ 时各无穷小的阶：$x^\alpha$、$\sin kx\sim kx$、$1-\cos kx\sim\frac{k^2x^2}2$、$\ln(1+ax)\sim ax$、$\sqrt[n]{1+x}-1\sim\frac xn$、$e^{bx}-1\sim bx$。
- **Exercise 2.4.17**（$L29$ slide 24）$O$ 的运算：$\frac{O(x^n)}{x^n}=O(1)$，$O(x^n)+O(x^n)=O(x^n)$，$kO(x^n)=O(x^n)$；高次项可吸收低阶（$O(x^n)+x^m$ 等）。
- **Exercise 2.4.18**（$L29$ slide 26）$o$ 的运算：$\frac{o(x^n)}{x^n}=o(1)$，$o(x^n)+o(x^n)=o(x^n)$，$o(x^n)+O(x^n)=O(x^n)$，$k\,o(x^n)=o(x^n)$。
- **Exercise 2.4.19**（$L29$ slide 28）(a) $\int_0^xO(t^n)dt=O(x^{n+1})$、$\int_0^xo(t^n)dt=o(x^{n+1})$；(b) 反过来 $\frac{d}{dx}O(x^{n+1})\stackrel{?}{=}O(x^n)$、$\frac{d}{dx}o(x^{n+1})\stackrel{?}{=}o(x^n)$——求导会丢失一阶信息，一般不成立（反例 $x^{n+1}\sin x^{-(n+2)}$ 类）。
- **Question 2.4.24**（$L30$ slide 9）$f$ 可微且对 $n=2$ 成立 $f(x)=f(0)+f'(0)x+a_2x^2+o(x^2)$，能否通过"两边除以 $x^2$ 再求导"证 $a_2=\frac{f''(0)}2$？——不能，正是"直接求导不算证明"的起点，须用 Peano 定理/两次应用导数定义（见 [Taylor 与 Peano 余项](../lhopital-taylor/taylor-peano.md)）。

## L31 Taylor 的应用（[Taylor 的应用](../lhopital-taylor/taylor-applications.md)）

- **Exercise 2.4.27**（slide 3）用 Lagrange 余项估计 $e$ 的误差：$\left|e-\sum_{k=0}^n\frac1{k!}\right|=\frac{e^\theta}{(n+1)!}\le\frac3{(n+1)!}\ (\theta\in(0,1))$。
- **Exercise 2.4.29**（slide 12）求 $n$ 阶 Maclaurin 多项式：(a) $f(x)=e^{-1/x^2}\ (x\ne0)$、$f(0)=0$；(b) $g(x)=e^{-1/x^2}\ (x>0)$、$g(x)=0\ (x\le0)$——$f$ 各阶导在 0 全为 0，故 Maclaurin 多项式恒为 0；$g$ 在 0 不是 $C^\infty$ 情形（单侧光滑），不能直接套。
- **Exercise 2.4.30**（slide 13）用展开求极限：(a) $\lim_{x\to\infty}[x-x^2\ln(1+\frac1x)]$；(b) $\lim_{x\to\infty}x^{3/2}(\sqrt{x+1}+\sqrt{x-1}-2\sqrt x)$；(c) $\lim_{x\to0}\frac{\cos x-e^{-x^2/2}}{x^4}$；(d) $\lim_{x\to0}\frac{e^x\sin x-x(1+x)}{x^3}$。

## L33 三角代换（[三角代换](../integral-tech/trig-sub.md)）

- **Exercise 2.5.6**（slide 20）(a) $\int x^2\sqrt{4-x^2}\,dx$（$x=2\sin\theta$）；(b) $\int\frac{\sqrt{1+x^2}+\sqrt{1-x^2}}{\sqrt{1-x^4}}dx$（拆成两个弧长/反三角型）；(c) $\int\frac{dx}{\sqrt{2-3x^2}}$（反正弦型）。

## L40–L41 反常积分判别（[比较判别法](../improper/comparison-tests.md)、[单调收敛定理](../improper/mct.md)）

- **Exercise 2.6.13**（$L40$ slide 8）$f,g>0$ 且任意 $[a,b]$ 上可积：(a) 若 $\int_a^\infty g$ 收敛且 $\lim_{x\to\infty}\frac{f(x)}{g(x)}=0$，则 $\int_a^\infty f$ 收敛；(b) 若 $\int_a^\infty g$ 发散且 $\lim\frac fg=\infty$，则 $\int_a^\infty f$ 发散。
- **Exercise 2.6.18**（$L41$ slide 21）MCT 在**有界区间**上的版本：(a) $f$ 在 $[a,b)$ 上有界单调，则 $\lim_{x\to b^-}\int_a^xf$ 存在（收敛）；并讨论相应比较判别。

## L46 两条跨书引用（非独立条目）

- `Corollary 2.7.4`（slide 43）与 `Theorem 4.2.12`（slide 17）是讲义行文引用他处编号（Thomas 教本），不是 L46 新定理；L46 的实质内容在 [级数判别法](../improper/series-tests.md)。
