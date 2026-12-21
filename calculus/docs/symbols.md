# 数学符号表

本页汇集 MAT1011 Honors Calculus I 全课程使用的记号，按 OI-wiki 符号表的体例整理：编号 $n\,k.m$ 中 $k$ 为类别号，同一符号在不同上下文含义不同时分别列出。

## 1. 逻辑与集合

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n1.1 | $\in$ | 属于 | $x\in [a, b]$，$x\in \mathbb R$ |
| n1.2 | $\subset$ | 包含于（子集） | $\{x_n\}\subset I$，$I$ 为区间 |
| n1.3 | $\forall$ | 全称量词「对任意」 | $\forall \varepsilon > 0$，存在 $\delta > 0$$\cdots \cdots$ |
| n1.4 | $\exists$ | 存在量词「存在」 | $\exists \delta > 0$；$\exists !$ 表示「存在唯一」 |
| n1.5 | $\Rightarrow$、$\Longrightarrow$ | 蕴含（推出） | $f'(x)>0$ 在区间上成立 $\Rightarrow$ $f$ 单调递增 |
| n1.6 | $\Leftrightarrow$、$\iff$、$\Longleftrightarrow$ | 等价（当且仅当） | $f$ 可积 $\Leftrightarrow$ $\overline J=\underline J$ |
| n1.7 | $:=$ | 定义为 | $\int_a^\infty f:=\lim_{b\to\infty}\int_a^b f$ |
| n1.8 | $\ne$ | 不等于 | $g'(x)\ne 0$ |
| n1.9 | $\approx$ | 约等于 | $f(x)\approx f(a)+f'(a)(x - a)$ |
| n1.10 | $\sim$ | 渐近等价（等价无穷小） | $\sin x\sim x$（$x\to 0$）；$g\sim f$ 即 $g=f+o(f)$ |
| n1.11 | $\prec$ | 低阶 | $f\prec g\iff\lim f/g = 0$；$\ln x\prec x^\alpha\prec e^{bx}$ |
| n1.12 | $\to$ | 趋于 / 收敛于 | $x\to a$，$a_n\to L$，$x\to +\infty$ |
| n1.13 | $\mapsto$ | 映射到 | $n\mapsto a_n$（数列是定义在正整数上的函数） |
| n1.14 | $\circ$ | 复合 | $(g\circ f)(x) = g(f(x))$ |
| n1.15 | $\equiv$ | 恒等于 | $f'\equiv 0\Rightarrow f$ 为常数 |
| n1.16 | $\pm$ | 正负号（两种情形） | $x\to \pm \infty$；$x = \pm 1$ |
| n1.17 | $·$、$\times$ | 乘法 / 数乘 | $\Delta x_i·f(x_i^*)$；$\Omega = [a, b]\times \mathbb R$ |
| n1.18 | $!$ | 阶乘 | $n!=1·2·\cdots·n$，$0!=1$ |

## 2. 数集、区间与界

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n2.1 | $\mathbb R$ | 实数集 | $\ln x$ 的值域为 $\mathbb R$ |
| n2.2 | $\mathbb Q$ | 有理数集 | Dirichlet 函数 $\mathbf 1_{\mathbb Q}$ 见 n3.11 |
| n2.3 | $[a,b]$ | 闭区间 | $\{x\in \mathbb R:a\le x\le b\}$ |
| n2.4 | $(a,b)$ | 开区间 | $\{x\in \mathbb R:a < x < b\}$ |
| n2.5 | $[a,b)$、$(a,b]$ | 半开半闭区间 | 方括号含端点，圆括号不含 |
| n2.6 | $(a, +\infty)$、$(-\infty, b]$ | 无穷区间 | 端点写法同理 |
| n2.7 | $+\infty$、$- \infty$、$\infty$ | 无穷大（不是数） | $x\to +\infty$；$\lim_{x\to c}f(x) = +\infty$ |
| n2.8 | $\pm \infty$ | 正负无穷 | $x\to \pm \infty$ |
| n2.9 | $\vert x\vert$ | 绝对值 | $\vert x - a\vert < \delta$；$\vert f(x) - L\vert < \varepsilon$ |
| n2.10 | $\lfloor x\rfloor$ | 向下取整 | $\lfloor x\rfloor\le x < \lfloor x\rfloor+1$；例 $\lfloor2.4\rfloor=2$ |
| n2.11 | $\sup S$ | 上确界（最小上界） | $M=\sup S$；确界定理是完备性的根基 |
| n2.12 | $\inf S$ | 下确界（最大下界） | $\overline J=\inf_P S(P)$ |
| n2.13 | $\max$、$\min$ | 最大值、最小值 | $\max_{n\le j\le m}\vert a_j\vert$；$m_i=\inf_{[x_{i-1},x_i]}f$ |

## 3. 函数、映射与函数类

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n3.1 | $f(x)$ | 函数 $f$ 在 $x$ 处的值 | $y=f(x)$ |
| n3.2 | $f^{-1}$ | 反函数 | $(\sin^{-1}x)'=1/\sqrt{1-x^2}$；不是倒数 $1/f$ |
| n3.3 | $O(g)$ | 大 O（同阶或更低阶） | $f(x)=O(g(x))$：$\vert f\vert\le C\vert g\vert$（$x\to a$ 附近） |
| n3.4 | $o(g)$ | 小 o（严格低阶） | $f = o(g)\iff f/g\to 0$；$\sin x=x+o(x)$ |
| n3.5 | $\binom nk$ | 二项式系数 | $\binom nk=\frac{n!}{k!(n-k)!}$（Leibniz 公式用） |
| n3.6 | $\deg P$ | 多项式次数 | 部分分式要求 $\deg P<\deg Q$ |
| n3.7 | $\mathrm{av}(f)$ | 区间平均值 | $\mathrm{av}(f)=\frac1{b-a}\int_a^b f(x)\,dx$ |
| n3.8 | $\operatorname{supp}\rho$ | 支集（非零集的闭包） | $\operatorname{supp}\rho\subset [-1, 1]$ |
| n3.9 | $\omega_f(\varepsilon)$ | 连续模 | $\vert f(x') - f(x'')\vert\le \omega_f(\delta)$（$\vert x'-x''\vert < \delta$） |
| n3.10 | $\mathbf 1_A$ | 指示函数 | $\mathbf 1_{\mathbb Q}$ 是有理数集上的 Dirichlet 函数 |
| n3.11 | $C^1$、$C_c^\infty$ | 连续可微函数类；紧支集光滑函数类 | $f_y$ 连续（$C^1$）$\Rightarrow$ 局部 Lipschitz；测试函数属 $C_c^\infty$ |
| n3.12 | $\xi$ | 中值点 | $f'(\xi)=\frac{f(b)-f(a)}{b-a}$，$\xi\in (a, b)$（见 n5.6） |
| n3.13 | $L(x)$ | 线性化 | $L(x)=f(a)+f'(a)(x-a)$ |
| n3.14 | $x^*$ | Newton 迭代的极限（根） | $\vert x_{n+1} - x^*\vert\le C\vert x_n - x^*\vert^2$ |
| n3.15 | $\mathcal F$ | 曲线族 | 正交轨线族与 $\mathcal F$ 的每条曲线正交相交 |

## 4. 极限与连续

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n4.1 | $\lim_{x\to a}f(x)=L$ | 极限（$\varepsilon-\delta$ 定义） | $\forall \varepsilon > 0$，$\exists \delta > 0$，$0 < \vert x - a\vert < \delta\Rightarrow \vert f(x) - L\vert < \varepsilon$ |
| n4.2 | $\lim_{x\to a^+}f$、$\lim_{x\to a^-}f$ | 右极限、左极限 | 分别把 $0 < \vert x - a\vert < \delta$ 换成 $a < x < a+\delta$、$a - \delta < x < a$ |
| n4.3 | $\lim_{x\to c^\pm}f(x) = \pm \infty$ | 无穷极限 | 竖直渐近线；$x\to \pm\infty$ 时把 $\delta$ 换成 $M$ |
| n4.4 | $\lim_{x\to+\infty}f$、$\lim_{x\to-\infty}f$ | 无穷远处的极限 | 水平渐近线 |
| n4.5 | $\varepsilon$ | 任意给定的输出精度 | $\vert f(x) - L\vert < \varepsilon$ |
| n4.6 | $\delta$ | 由 $\varepsilon$ 决定的输入精度 | $\delta$ 可以依赖 $\varepsilon$ |
| n4.7 | $N$ | 数列的尾项阈值 | $n > N\Rightarrow \vert a_n - L\vert < \varepsilon$ |
| n4.8 | $\limsup$ | 上极限 | 级数判别的 Remark（series-tests）中用来控制尾和 |
| n4.9 | $M_i$、$m_i$ | 小区间上的上、下确界 | $M_i=\sup_{[x_{i-1},x_i]}f$，$m_i=\inf_{[x_{i-1},x_i]}f$ |
| n4.10 | $\omega_i$ | 小区间上的振幅 | $\omega_i = M_i - m_i$；可积准则 $\sum \omega_i\Delta x_i$ |

## 5. 导数、微分与泰勒

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n5.1 | $f'(x)$、$f''(x)$、$f^{(n)}(x)$ | 一、二、$n$ 阶导数 | $(fg)^{(n)}=\sum_{k=0}^n\binom nk f^{(k)}g^{(n-k)}$ |
| n5.2 | $\frac{dy}{dx}$、$\frac{df}{dx}$、$\frac{d}{dx}$ | 导数记号 | 也可写 $\frac{d}{dx}f(x)$ |
| n5.3 | $\frac{d^n y}{dx^n}$ | $n$ 阶导数 | |
| n5.4 | $\Delta x$、$\Delta y$ | 自变量、因变量的增量 | $\Delta y=f'(a)\Delta x+o(\Delta x)$ |
| n5.5 | $dx$、$dy$、$df$ | 微分 | $dy=f'(a)\,dx$，$dx=\Delta x$；$\Delta y\approx dy$ |
| n5.6 | $\xi$ | 中值定理中的中间点 | Rolle/Lagrange/Cauchy 中值定理与积分中值定理共用 |
| n5.7 | $R_n(x)$ | 泰勒余项 | $R_n(x)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k$ |
| n5.8 | $o((x-a)^n)$、$O((x-a)^{n+1})$ | Peano / 高阶泰勒余项 | 见 n3.3、n3.4 |
| n5.9 | $I_n$ | Wallis 积分 | $I_n=\int_0^{\pi/2}\sin^n x\,dx$，$I_n=\frac{n-1}{n}I_{n-2}$ |
| n5.10 | $\frac{d}{dx}$、$\frac{d^n}{dx^n}$ | 求导算子 | $\frac{d}{dx}$ 就是 $f\mapsto f'$ 的算子写法 |

## 6. 积分

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n6.1 | $\int f(x)\,dx$ | 不定积分（原函数族） | 结果带常数 $+C$ |
| n6.2 | $\int_a^b f(x)\,dx$ | 定积分（Riemann 积分） | $a$ 为下限，$b$ 为上限 |
| n6.3 | $F(x)=\int_a^x f(t)\,dt$ | 变上限积分 | 微积分基本定理（FTC）的主角 |
| n6.4 | $P:a=x_0<x_1<\cdots<x_n=b$ | 分割 | $\Delta x_i=x_i-x_{i-1}$ |
| n6.5 | $\Vert P\Vert$ | 分割的范数（最宽小区间） | $\Vert P\Vert=\max_i\Delta x_i$ |
| n6.6 | $x_i^*$ | 第 $i$ 个小区间上的样点 | $x_i^*\in [x_{i - 1}, x_i]$ |
| n6.7 | $R(P,f)$ | Riemann 和 | $R(P,f)=\sum_{i=1}^n f(x_i^*)\,\Delta x_i$ |
| n6.8 | $S(P)$、$s(P)$ | Darboux 上和、下和 | $S(P)=\sum M_i\Delta x_i$，$s(P)=\sum m_i\Delta x_i$ |
| n6.9 | $\overline J$、$\underline J$ | 上积分、下积分 | $\overline J=\inf_P S(P)$，$\underline J=\sup_P s(P)$ |
| n6.10 | $\mathrm{av}(f)$ | 积分平均值 | $\mathrm{av}(f)=\frac1{b-a}\int_a^b f$ |
| n6.11 | $\mathrm{PV}$ | Cauchy 主值 | $\mathrm{PV}\int_{-\infty}^{\infty}\sin x\,dx=0$（对称截断） |
| n6.12 | $\int_a^\infty f$、$\int_{-\infty}^b f$、$\int_{-\infty}^{\infty}f$ | 无穷区间反常积分 | 双侧定义为两半独立收敛再相加 |
| n6.13 | $\int_a^c f$（$c$ 为瑕点） | 无界被积函数的瑕积分 | $\int_a^c f=\lim_{t\to c^-}\int_a^t f$ |
| n6.14 | $\iint$ | 二重积分 | $\iint e^{-(x^2+y^2)}\,dx\,dy$ |
| n6.15 | $\int_a^b fg$ | 乘积的积分 | 第二中值公式的主角（n1.6 / dirichlet-abel） |

## 7. 数列与级数

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n7.1 | $\{a_n\}$ | 数列 | $n\mapsto a_n$，$n\in \mathbb N^+$ |
| n7.2 | $s_n=\sum_{k=1}^n a_k$ | 前 $n$ 项和（部分和） | 部分和数列的极限定义级数的和 |
| n7.3 | $\sum_{k=1}^\infty a_k=s$ | 无穷级数及其和 | 收敛 $\Leftrightarrow$ $s_n\to s$ |
| n7.4 | $\rho$ | 比值/根值判别法的极限 | $\lim\vert a_{k+1}/a_k\vert=\rho$；$\rho<1$ 收敛，$\rho>1$ 发散，$\rho=1$ 失效 |
| n7.5 | $\sigma_j$ | Abel 分部求和中的部分和 | $\sigma_j = \sum_{k\le j}b_k$ |
| n7.6 | $\sum_{k=1}^\infty\frac1{k^p}$ | $p$-级数 | 收敛 $\Leftrightarrow$ $p>1$（积分判别法） |
| n7.7 | $\gamma$ | Euler–Mascheroni 常数 | $\gamma = \lim_{n\to\infty}\big(\sum_{k = 1}^n\frac1k - \ln n\big)\approx 0.57721$ |
| n7.8 | $n!$ | 阶乘（比值判别常见） | $\sum\frac1{n!}$ 收敛 |

## 8. 指数、对数、三角与双曲函数

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n8.1 | $e$ | 自然对数的底 | $e = \lim_{n\to\infty}\big(1+\frac1n\big)^n\approx 2.71828$ |
| n8.2 | $e^x$ | 自然指数函数 | $\ln x$ 的反函数；$(e^x)'=e^x$ |
| n8.3 | $a^x$、$x^\alpha$ | 指数函数 / 幂函数 | 一般幂 $x^\alpha=e^{\alpha\ln x}$ |
| n8.4 | $\ln x$ | 自然对数 | $\ln x=\log_e x$；$(\ln x)'=1/x$ |
| n8.5 | $\pi$ | 圆周率 | $3.14159\cdots$ |
| n8.6 | $\sin x$、$\cos x$、$\tan x$、$\sec x$ | 正弦、余弦、正切、正割 | $\tan x=\sin x/\cos x$，$\sec x=1/\cos x$ |
| n8.7 | $\arcsin x$、$\arccos x$、$\arctan x$ | 反三角函数（主值） | $\arcsin x\in [-\pi/2, \pi/2]$ |
| n8.8 | $\operatorname{arccot}x$、$\operatorname{arcsec}x$、$\operatorname{arccsc}x$ | 其余反三角函数 | 也可写 $\cot^{-1}$、$\sec^{-1}$、$\csc^{-1}$ |
| n8.9 | $\sinh x$、$\cosh x$、$\tanh x$、$\coth x$ | 双曲函数 | $\sinh x=\frac{e^x-e^{-x}}2$，$\cosh x=\frac{e^x+e^{-x}}2$ |
| n8.10 | $\operatorname{arsinh}x$、$\sinh^{-1}x$ | 反双曲正弦 | $(\operatorname{arsinh}x)'=1/\sqrt{1+x^2}$ |
| n8.11 | $\sin^n x$ | $\sin x$ 的 $n$ 次幂 | $\sin^n x=(\sin x)^n$（$n\ge 2$ 时这样写） |
| n8.12 | $\theta$ | 角变量 | $\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$ |
| n8.13 | $\sqrt{a}$ | 平方根（$k$ 次根写作 $\sqrt[k]{a}$） | $\sqrt{1+x^2}$；$\sqrt[k]{\vert a_k\vert}$ |
| n8.14 | $\cos^2x$、$\sin^2x$ | 三角函数的幂（简写） | $\cos^2x+\sin^2x=1$ |

## 9. 复数、Fourier 与 $\delta$ 分布

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n9.1 | $i$ | 虚数单位 | $i^2=-1$；$e^{i\theta}=\cos\theta+i\sin\theta$ |
| n9.2 | $\bar z$ | 复共轭 | $\bar A$ 与 $A$ 共轭（部分分式证明）；$\bar x_0$ |
| n9.3 | $F[f](\xi)$ | Fourier 变换 | $F[f](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}f(x)\,dx$ |
| n9.4 | $F^{-1}[g](x)$ | Fourier 逆变换 | $F^{-1}[g](x)=\frac1{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}g(\xi)\,d\xi$ |
| n9.5 | $\hat f(\xi)$ | Fourier 变换的简写 | $\hat f=F[f]$，$\hat y=F[y]$ |
| n9.6 | $\delta(x)$ | Dirac $\delta$ 分布（广义函数） | $\int_{-\infty}^{\infty}f(y)\delta(x-y)\,dy=f(x)$ |
| n9.7 | $\delta_\varepsilon(u)$ | 近似恒等核（$\delta$ 的近似） | $\delta_\varepsilon(u)=\frac1\varepsilon\rho(u/\varepsilon)$，$\int\delta_\varepsilon=1$ |
| n9.8 | $\rho$ | 核函数（$\rho\ge 0$，$\int\rho=1$） | $\operatorname{supp}\rho\subset [-1, 1]$ |
| n9.9 | $\delta_{ij}$ | Kronecker 符号 | $i=j$ 时 $1$，否则 $0$；$\sum_j f_j\delta_{ij}=f_i$ |
| n9.10 | $*$ | 卷积 | $(f*g)(x)=\int f(y)g(x-y)\,dy$；$f*\delta=f$ |
| n9.11 | $\delta(x-y)$ | $\delta$ 核 | 用于表示卷积与筛选性质 |

## 10. 微分方程

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n10.1 | $y'=f(x,y)$ | 一阶正规形式 ODE | 方程的解是 $y=\varphi(x)$ |
| n10.2 | $y(x_0)=y_0$ | 初值条件（IVP） | 初值问题（Initial Value Problem） |
| n10.3 | $\varphi(x)$ | ODE 的解 | $\varphi'(x)=f(x,\varphi(x))$ 对 $x\in I$ 成立 |
| n10.4 | $I$ | 解的存在区间 | 解只在存在区间上有意义，可在端点爆破 |
| n10.5 | $\mu(x)$ | 一阶线性方程的积分因子 | $\mu(x)=e^{\tilde P(x)}$ |
| n10.6 | $\tilde P(x)$ | 系数 $P$ 的一个原函数 | $\tilde P(x)=\int_a^x P(s)\,ds$ |
| n10.7 | $\Omega = [a, b]\times \mathbb R$ | $f$ 的定义区域 | 全局存在唯一性定理（Thm 3.1.2）的定义域 |
| n10.8 | $\dot x$、$\dot y$ | 对时间 $t$ 的导数 | 自治系统 $\dot x=F(x,y)$，$\dot y=G(x,y)$ |
| n10.9 | $x_{k+1}=x_k+dx$、$y_{k+1}=y_k+f(x_k,y_k)dx$ | Euler 法迭代 | $dx$ 为步长；$k=0,1,2,\dots$ |
| n10.10 | $L$ | Lipschitz 常数 | $\vert f(x, y_1) - f(x, y_2)\vert\le L\vert y_1 - y_2\vert$ |
| n10.11 | $C$ | 积分常数 | 不定积分、解的一参数族 $y=Ce^{kx}$ 中的常数 |
| n10.12 | $F(x,y)$ | 曲线族 $y'=F(x,y)$ 的右端 | 正交轨线满足 $y'=-1/F(x,y)$ |

## 11. 其他记号与缩写

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| n11.1 | $\Gamma(s)$ | Gamma 函数 | $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx$（$s>0$） |
| n11.2 | $\mathrm B(p,q)$ | Beta 函数 | $\mathrm B(p,q)=\int_0^1 x^{p-1}(1-x)^{q-1}\,dx$ |
| n11.3 | $\zeta$ | Riemann 函数（Example 1.1.20 的记号） | 既约有理数 $p/q$ 处取 $1/q$，无理数处取 0；与 $\zeta$ 函数无关 |
| n11.4 | $\ell^2$ | 平方可和数列（$\ell^2$ 不等式） | 由积分 Cauchy–Schwarz 诱导 |
| n11.5 | $\blacksquare$ | 证毕 | 证明结尾 |
| n11.6 | IVT | 介值定理（Intermediate Value Theorem） | 连续函数取遍介于两端值之间的每个值 |
| n11.7 | EVT | 最值定理（Extreme Value Theorem） | 闭区间上连续函数取到最大值与最小值 |
| n11.8 | FTC | 微积分基本定理（Fundamental Theorem of Calculus） | $\frac{d}{dx}\int_a^x f=f(x)$ |
| n11.9 | MCT | 单调收敛定理（Monotone Convergence Theorem） | 单调有界必收敛 |
| n11.10 | PV | Cauchy 主值 | 同 n6.11 |
| n11.11 | IVP | 初值问题（Initial Value Problem） | 同 n10.2 |

## 12. 讲义与作业引用记号

| 编号 | 记号 | 含义 | 示例 |
|---|---|---|---|
| n12.1 | L15 | 第 15 讲（Lecture 15） | L47 §1.1 |
| n12.2 | §1.1 | 讲义的章节号 | 引用讲义小节 |
| n12.3 | Thm / Def / Prop / Lem / Cor / Ex | 定理 / 定义 / 命题 / 引理 / 推论 / 例题 | Thm 2.1.4，Ex 2.6.30 |
| n12.4 | Question | 讲义中的思考题 | Question 2.4.31 |
| n12.5 | HW5:Q3 | 作业 5 第 3 题 | 出现在知识点页下方的「例题与习题」 |
| n12.6 | Ch.2 | 讲义章节 | Ch.2 Def 1.2.1 |
