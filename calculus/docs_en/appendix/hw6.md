# MAT1011 HW6 解答（2026 Fall）

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

> 所有数值结果均经 Simpson 数值积分 / 直接求和验证。

## Question 1 — 定积分

**(a)** 分子恰是分母的导数：$d(x^{3}+2x+2) = (3x^{2}+2)dx$。

$$\int_0^1 \frac{3x^2+2}{x^3+2x+2}dx = \ln(x^3+2x+2)\Big \vert_0^1 = \ln\frac{5}{2}$$

**(b)** 拆成两项：

$$\int_0^1 \frac{1-x}{1+x^2}dx = \arctan x\Big \vert_0^1 - \frac12\ln(1+x^2)\Big \vert_0^1 = \frac{\pi}{4} - \frac{\ln 2}{2}$$

**(c)** 令 $u = e^{x}$（$du = e^{x}dx$，限 $1\to 2$）：

$$\int_1^2 \frac{du}{1+u^2} = \arctan 2 - \frac{\pi}{4}$$

**(d)** 令 $u = 2+\cos x$（$du = -\sin x dx$）：

$$-\ln(2+\cos x)\Big \vert_0^{\pi/2} = -\ln 2 + \ln 3 = \ln\frac{3}{2}$$

**(e)** 令 $t = x^{2}$（$dt = 2x dx$，限 $0\to 1$）：

$$\frac12\int_0^1 (1-t)^3 dt = \frac12\cdot\frac14 = \frac18$$

（或令 $u = 1 - x^{2}$，$du = -2x dx$，限 $1\to 0$：$\int_1^0 u^3\cdot(-\frac{du}{2}) = \frac12\int_0^1 u^3 du = \frac18$，结果相同。）

**(f)** 令 $t = \sqrt{x}$（$x = t^{2}$，$dx = 2t dt$，限 $0\to 1$）：

$$\int_0^1 \frac{2t^2}{1+t}dt = 2\int_0^1 \Big(t - 1 + \frac{1}{1+t}\Big)dt = 2\Big(\frac12 - 1 + \ln 2\Big) = 2\ln 2 - 1$$

## Question 2 — 黎曼和极限（L15/L16 框架）

**(a)** 提出 1/n：

$$\frac{k}{n^2+k^2} = \frac1n\cdot\frac{k/n}{1+(k/n)^2} \longrightarrow \int_0^1 \frac{x}{1+x^2}dx = \frac{\ln 2}{2}$$

**(b)** 提出 1/n（分子分母各除 $n^{2}$）：

$$\frac{n}{(n+k)(2n+k)} = \frac1n\cdot\frac{1}{(1+k/n)(2+k/n)} \longrightarrow \int_0^1 \frac{dx}{(1+x)(2+x)}$$

部分分式：$\frac{1}{(1+x)(2+x)} = \frac{1}{1+x} - \frac{1}{2+x}$，故

$$= \ln\frac{1+x}{2+x}\Big \vert_0^1 = \ln\frac23 - \ln\frac12 = \ln\frac{4}{3}$$

**(c)** 步长 $h = \pi/(2n)$，点 $(k - \tfrac{1}{2})h$ 恰是 $[0, \pi/2]$ 上 n 等分的**中点**。

$$\frac1n\sum_{k=1}^n \cos^2\frac{(k-\frac12)\pi}{2n} = \frac{2}{\pi}\cdot h\sum_{k=1}^n \cos^2(\text{中点}) \longrightarrow \frac{2}{\pi}\int_0^{\pi/2}\cos^2 x\,dx = \frac{2}{\pi}\cdot\frac{\pi}{4} = \frac12$$

数值验证：该和对 $n = 10, 100, 1000, 10000$ 全部恰等于 0.5（$\cos^{2}x = (1+\cos 2x)/2$，中点和对 cos 2x 项精确为零）。

## Question 3 — 不等式证明

**(a)** 核心恒等式：对 $x \in [0, 1]$，

$$(1+x^3)(1-x^3) = 1-x^6 \le 1 \;\Rightarrow\; \frac{1}{1+x^3} \ge 1-x^3$$
$$(1+x^3)(1-x^3+x^6) = 1+x^9 \ge 1 \;\Rightarrow\; \frac{1}{1+x^3} \le 1-x^3+x^6$$

乘 x 后在 [0,1] 积分（$x > 0$ 时严格，因为 $1-x^{6}<1$、$1+x^{9}>1$）：

$$\int_0^1 (x-x^4)dx = \frac12-\frac15 = \frac{3}{10} \;<\; \int_0^1 \frac{x}{1+x^3}dx \;<\; \frac12-\frac15+\frac18 = \frac{17}{40}$$

实际值 $\approx 0.3736$，确实夹在中间。

**(b)** 由 MVT：对 $x \in (0, \tfrac{1}{2}]$，$\mid f(x)\mid = \mid f(x) - f(0)\mid \le Mx$；对 $x \in [\tfrac{1}{2}, 1)$，$\mid f(x)\mid = \mid f(1) - f(x)\mid \cdots$ 即 $\mid f(x)\mid \le M(1 - x)$。合并为 $\mid f(x)\mid \le M\cdot \min(x, 1 - x)$，于是

$$\Big \vert\int_0^1 f\Big \vert \le \int_0^1 \vert f \vert \le M\Big(\int_0^{1/2} x\,dx + \int_{1/2}^1 (1-x)dx\Big) = M\Big(\frac18+\frac18\Big) = \frac{M}{4}$$

## Question 4 — 零点问题

**(a)** 设 $F(x) = \int_{-1}^{x} f(t)dt$，则 $F(-1) = F(1) = 0$，$F \in C^{1}$ 且 $F' = f$。

**第一步：f 变号。** 若 f 不变号，不妨 $f \ge 0$；由 $\int_{-1}^{1} f = 0$ 及连续性得 $f \equiv 0$，此时处处为零，结论平凡。设 $f \not\equiv 0$，则 f 既取正值也取负值，由 IVT 存在变号点，且变号点必是 $(-1, 1)$ 中的零点。

**第二步：反证只有一个零点。** 设 f 在 $(-1, 1)$ 内仅有一个零点 c。则 f 在 $(-1, c)$ 与 (c,1) 上各自不变号（否则 IVT 产生第二个零点），且两侧符号相反。不妨 $f > 0$ 于 $(-1, c)$、$f < 0$ 于 (c,1)（另一情形对称）。于是 F 在 $[-1, c]$ 严格增、在 [c,1] 严格减，结合 $F(-1) = F(1) = 0$ 得

$$F(x) > 0,\quad \forall x\in(-1,1)$$

**第三步：分部积分导出矛盾。**

$$\int_{-1}^1 x f(x)dx = \big[xF(x)\big]_{-1}^1 - \int_{-1}^1 F(x)dx = 0 - \int_{-1}^1 F(x)dx < 0$$

与条件 $\int_{-1}^{1} x f = 0$ 矛盾。故 f 在 $(-1, 1)$ 内至少有两个不同零点。

**(b)** 取 **$f(x) = x^{2} - 1/3$**：

- $\int_{-1}^{1} (x^{2} - 1/3)dx = [x^{3}/3 - x/3]_{-1}^{1} = 0 ✓$
- $\int_{-1}^{1} x(x^{2} - 1/3)dx = 0$（奇函数在对称区间上）✓
- 零点 $x = \pm 1/\sqrt{3} \in (-1, 1)$，恰两个 ✓

## Question 5 — 变限积分

h 连续（$h(0) = 1$ 补上了 $\sin t/t$ 的可去间断），$F(x) = \int_{x}^{2x} h(t)dt$。

**(a)** 由 L18 Ex 2.1.24（变限求导公式）：

$$F'(x) = h(2x)\cdot 2 - h(x)\cdot 1 = \frac{2\sin 2x}{2x} - \frac{\sin x}{x} = \frac{\sin 2x - \sin x}{x},\quad 0<x<\frac{\pi}{2}$$

**(b)** 因式分解：$\sin 2x - \sin x = 2\cos(3x/2)\sin(x/2)$。当 $0 < x < \pi/2$ 时 $\sin(x/2) > 0$，故 $F'$ 的符号由 $\cos(3x/2)$ 决定：

- $0 < x < \pi/3 \Longrightarrow 3x/2 < \pi/2 \Longrightarrow F' > 0$
- $\pi/3 < x < \pi/2 \Longrightarrow F' < 0$

所以 **F 在 $[0, \pi/3]$ 严格增、在 $[\pi/3, \pi/2]$ 严格减，绝对最大值点为 $x = \pi/3$**（$F(\pi/3) = \int_{\pi/3}^{2\pi/3} \sin t/t dt \approx 0.661$）。

**(c)** $F(0) = 0$，右导数

$$F'_+(0) = \lim_{x\to 0^+}\frac1x\int_x^{2x} h(t)dt$$

对任意 $\varepsilon > 0$，由 $\lim_{t\to 0^{+}} h(t) = 1$，存在 $\delta$ 使 $0 < t < \delta$ 时 $1 - \varepsilon \le h(t) \le 1+\varepsilon$。取 $0 < x < \delta$，则 [x,2x] 上同成立，积分得

$$x(1-\varepsilon) \le \int_x^{2x} h(t)dt \le x(1+\varepsilon) \;\Rightarrow\; 1-\varepsilon \le \frac{F(x)-F(0)}{x} \le 1+\varepsilon$$

由 $\varepsilon$ 任意性，$F'_{+}(0) = 1$。

（一致性检验：$\lim_{x\to 0^{+}} F'(x) = \lim (\sin 2x - \sin x)/x = 2 - 1 = 1$，与 (c) 吻合。）

## Question 6 — 两个积分

**(a)** 关键恒等式（在 $\sin x \ne 0$ 处，对 x 逐次用 $\cos A - \cos B = 2\sin((A+B)/2)\sin((A - B)/2)$）：

$$1-\cos 2nx = \sum_{k=1}^n\big[\cos 2(k-1)x - \cos 2kx\big] = 2\sin x\sum_{k=1}^n \sin(2k-1)x$$

两端除以 2 sin x 得

$$\frac{\sin^2 nx}{\sin x} = \sum_{k=1}^n \sin(2k-1)x$$

（$x\to 0, \pi$ 时左端 $\to 0$，右端也 $\to 0$，恒等式按连续性延拓到 $[0, \pi]$。）于是

$$I_n = \sum_{k=1}^n \int_0^\pi \sin(2k-1)x\,dx = \sum_{k=1}^n \frac{1-\cos(2k-1)\pi}{2k-1} = \sum_{k=1}^n \frac{2}{2k-1}$$

$$\boxed{I_n = 2\Big(1+\frac13+\frac15+\cdots+\frac{1}{2n-1}\Big)}$$

验证：$n = 1$ 得 2（$= \int \sin x dx ✓$），$n = 2$ 得 8/3 ✓，$n = 3$ 得 $46/15 \approx 3.0667 ✓$。

**(b)** 对称性：被积函数的分母在 $x \leftrightarrow \pi/2 - x$ 下不变（$\sin\leftrightarrow \cos$），故

$$J = \int_0^{\pi/2}\frac{\frac{\pi}{2}-x}{\sin^4x+\cos^4x}dx \;\Rightarrow\; 2J = \frac{\pi}{2}\int_0^{\pi/2}\frac{dx}{\sin^4x+\cos^4x}$$

记 $K = \int_{0}^{\pi/2} dx/(\sin^{4}+\cos^{4})$。由 $\sin^{4}+\cos^{4} = 1 - \tfrac{1}{2}\sin^{2}2x$，令 $u = 2x$ 再用对称性：

$$K = \frac12\int_0^\pi \frac{du}{1-\frac12\sin^2 u} = \int_0^{\pi/2}\frac{du}{1-\frac12\sin^2 u} = \int_0^{\pi/2}\frac{2\sec^2 u}{2+\tan^2 u}du$$

令 $v = \tan u$（$0\to \infty$）：

$$K = \int_0^\infty \frac{2\,dv}{v^2+2} = \sqrt2\arctan\frac{v}{\sqrt2}\Big \vert_0^\infty = \frac{\pi}{\sqrt2}$$

所以

$$\boxed{J = \frac{\pi}{4}\cdot\frac{\pi}{\sqrt2} = \frac{\pi^2\sqrt2}{8} \approx 1.7447}$$

## Question 7（附加）— Hermite–Hadamard 不等式

**(a) 左半：** 对 $x \in [a, b]$，由凸性（x 与 $a+b - x$ 的中点是 $(a+b)/2$）：

$$f\Big(\frac{a+b}{2}\Big) \le \frac{f(x)+f(a+b-x)}{2}$$

两边在 [a,b] 积分（$\int f(a+b - x)dx = \int f(x)dx$）：

$$f\Big(\frac{a+b}{2}\Big) \le \frac{1}{b-a}\int_a^b f$$

**右半：** $x = ((b - x)a + (x - a)b)/(b - a)$，由凸性：

$$f(x) \le \frac{b-x}{b-a}f(a) + \frac{x-a}{b-a}f(b)$$

积分：$\int_{a}^{b}(b - x)dx = \int_{a}^{b}(x - a)dx = (b - a)^{2}/2$，故

$$\int_a^b f \le (b-a)\cdot\frac{f(a)+f(b)}{2} \;\Rightarrow\; \frac{1}{b-a}\int_a^b f \le \frac{f(a)+f(b)}{2}$$

**(b) 严格性与取等：**

- **严格凸 $\Longrightarrow$ 严格不等式。** 左：令 $g(x) = [f(x)+f(a+b - x)]/2 - f((a+b)/2) \ge 0$ 连续，且严格凸时 $g(x) > 0$ 对一切 $x \ne (a+b)/2$ 成立；g 在某点 $> 0 \Longrightarrow$ 在一个小区间上 $> 0 \Longrightarrow \int g > 0$，故左不等式严格。右：严格凸时 $x \in (a, b)$ 内不等式 $f(x) < ((b - x)f(a)+(x - a)f(b))/(b - a)$ 严格（严格凸函数在弦内部严格低于弦），(a,b) 上严格正值连续 $\Longrightarrow$ 积分严格。
- **仿射函数取等。** $f(x) = ux+v$ 时三个量全相等：

$$f\Big(\frac{a+b}{2}\Big) = \frac{u(a+b)}{2}+v,\quad \frac{1}{b-a}\int_a^b f = \frac{u(a+b)}{2}+v,\quad \frac{f(a)+f(b)}{2} = \frac{u(a+b)}{2}+v$$

故两个不等式均取等。

> 注：此不等式即 **Hermite–Hadamard 不等式**——中点函数值 $\le$ 平均值 $\le$ 端点平均，是凸性与积分结合的经典结果。

## 答案速查表

| 题 | 答案 |
|---|---|
| Q1(a) | ln(5/2) |
| Q1(b) | $\pi/4 - (\ln2)/2$ |
| Q1(c) | $\arctan 2 - \pi/4$ |
| Q1(d) | ln(3/2) |
| Q1(e) | 1/8 |
| Q1(f) | $2\ln2 - 1$ |
| Q2(a) | $(\ln2)/2$ |
| Q2(b) | ln(4/3) |
| Q2(c) | 1/2 |
| Q3(a) | 夹逼：$3/10 < I < 17/40$（证毕） |
| Q3(b) | $\int f$ 的绝对值 $\le M/4$（证毕） |
| Q4(a) | 至少两零点（证毕） |
| Q4(b) | $f(x) = x^{2} - 1/3$ |
| Q5(a) | $F'(x) = (\sin 2x - \sin x)/x$ |
| Q5(b) | $[0, \pi/3]$ 严格增、$[\pi/3, \pi/2]$ 严格减；绝对最大在 $x = \pi/3$ |
| Q5(c) | $F'_{+}(0) = 1$（证毕） |
| Q6(a) | $I_{n} = 2(1 + 1/3 + 1/5 + \cdots + 1/(2n - 1))$ |
| Q6(b) | $J = \pi^{2}\sqrt{2}/8$ |
| Q7 | Hermite–Hadamard：$f((a+b)/2) \le$ 均值 $\le (f(a)+f(b))/2$，严格凸严格、仿射取等（证毕） |
