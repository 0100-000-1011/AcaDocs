# Homework 5 —— 全部题目解答

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

约束回顾：**FTC 禁用**；所有定积分按 Riemann 积分定义处理。$N = \{1, 2, 3, \cdots \}$。

---

## Question 1　$f(x) = x/(1+x^{2})$，$x \in \mathbb{R}$

**(a) 单调性与局部极值**

$$f'(x)=\frac{(1+x^2)-x\cdot 2x}{(1+x^2)^2}=\frac{1-x^2}{(1+x^2)^2}$$

$f' = 0$ 仅在 $x = \pm 1$；$(1+x^{2})^{2} > 0$ 恒成立，符号由 $1 - x^{2}$ 决定：

- $f' > 0$ 于 $(-1, 1) \Longrightarrow$ **严格递增于 $[-1, 1]$**（Ex 1.2.34，L12 p5）
- $f' < 0$ 于 $(-\infty, -1) \cup (1, \infty) \Longrightarrow$ **严格递减于 $(-\infty, -1]$ 与 $[1, \infty)$**
- $x = -1$：$f'$ 由 $-$ 变 $+ \Longrightarrow$ **局部最小值 $f(-1) = -1/2$**（Prop 1.2.9，L12 p7）
- $x = 1$：$f'$ 由 + 变 $- \Longrightarrow$ **局部最大值 $f(1) = 1/2$**

（也可用 Thm 1.2.10：$f''(\pm 1) = \mp 1/2$。）

**(b) 凹凸与拐点**

$$f''(x)=\frac{2x(x^2-3)}{(1+x^2)^3}$$

分母恒正，符号由 $2x(x^{2} - 3)$ 决定，零点 $x = 0, \pm \sqrt{3}$：

| 区间 | $(-\infty, -\sqrt{3})$ | $(-\sqrt{3}, 0)$ | $(0, \sqrt{3})$ | $(\sqrt{3}, \infty)$ |
|---|---|---|---|---|
| $f''$ | $-$ | + | $-$ | + |
| 形状 | 严格凹 | 严格凸 | 严格凹 | 严格凸 |

$f''$ 在 $x = 0, \pm \sqrt{3}$ 三点处都**变号**，故三个都是拐点（定义 L13 p3）：

$$\boxed{(0,\,0),\quad \left(-\sqrt3,\,-\tfrac{\sqrt3}{4}\right),\quad \left(\sqrt3,\,\tfrac{\sqrt3}{4}\right)}$$

---

## Question 2　不定积分（四小题）

**(a)** 令 $u = x^{2}+x+1$（$du = (2x+1)dx$；换元 Thm 2.1.14，L19 p4）：

$$\int\frac{2x+1}{(x^2+x+1)^{3/2}}dx=\int u^{-3/2}du=-\frac{2}{\sqrt{x^2+x+1}}+C$$

（$(x+\tfrac{1}{2})^{2}+\tfrac{3}{4} > 0$，根号处处有定义。）

**(b)** $\sin^{3}x \cos^{2}x = (1 - \cos^{2}x)\cos^{2}x$ sinx，令 $u = \cos x$：

$$\int(u^4-u^2)\,du=\frac{\cos^5x}{5}-\frac{\cos^3x}{3}+C$$

**(c)** $\tan^{4}x = (\sec^{2}x - 1)^{2} = \sec^{2}x\cdot \tan^{2}x - \sec^{2}x + 1$（$\int \sec^{2} = \tan$ 是 L14 p9 公式 4）：

$$\int\tan^4x\,dx=\frac{\tan^3x}{3}-\tan x+x+C,\qquad -\tfrac\pi2<x<\tfrac\pi2$$

**(d)** $u(x) = |x^{2} - 1|$：分段（$x > 1$、$- 1 < x < 1$、$x < -1$）+ **连续性定常数** + 接缝验可导（Ex 1.2.51/1.2.52(a)，L14 p19–27；可导性用 Ex 1.2.33，L11 p59）：

$$\int|x^2-1|\,dx=\begin{cases}\dfrac{x^3}{3}-x+C, & x\ge 1\\[4pt] x-\dfrac{x^3}{3}+C-\dfrac43, & -1\le x\le 1\\[4pt] \dfrac{x^3}{3}-x+C-\dfrac83, & x\le -1\end{cases}$$

四小题定义域连通 $\Longrightarrow$ 全体原函数 $= F + C$（Thm 1.2.14，L14 p6）。详细过程见 `MAT1011_HW5_Q2_solution.md`。

---

## Question 3　分割 $x_k = k^{2}/n^{2}$ 与 $\int_{0}^{1}\sqrt{x}$

**(a)** $\Delta x_k = x_k - x_{k - 1} = (2k - 1)/n^{2}$，随 k 递增，故

$$P_n=\max_k\Delta x_k=\frac{2n-1}{n^2}$$

取样本点 $c_k = x_k$（右端点，合法）：

$$R_n=\sum_{k=1}^{n}\sqrt{x_k}\,\Delta x_k=\sum_{k=1}^n \frac{k}{n}\cdot\frac{2k-1}{n^2}=\frac{1}{n^3}\sum_{k=1}^n(2k^2-k)=\frac{1}{n^3}\left(\frac{2n(n+1)(2n+1)}{6}-\frac{n(n+1)}{2}\right)=\frac{(n+1)(4n-1)}{6n^2}$$

（自检：$n = 1$ 时 $R_{1} = 1 ✓$。）由平方和/求和公式：

$$\lim_{n\to\infty}R_n=\lim_{n\to\infty}\frac{4n^2+3n-1}{6n^2}=\frac{2}{3}$$

**(b)** **为什么极限 = 积分**：$\sqrt{x}$ 在 [0,1] 连续 $\Longrightarrow$ 由 Lemma 2.1.7（L16 p42）一致连续 $\Longrightarrow$ 由 Thm 2.1.8（L16 p47）**Riemann 可积**。由定积分定义（Def 1.2.1，L15 p16–19）：可积意味着**任意**样本点选取下，只要 $\Vert P\Vert \to 0$ 就有 Riemann 和 $\to \int_{0}^{1}\sqrt{x}$。我们的 P_n 满足 $\Vert P_n\Vert = (2n - 1)/n^{2} \to 0$，$c_k = x_k$ 是合法选点，故

$$\int_0^1\sqrt{x}\,dx=\lim_{n\to\infty}R_n=\boxed{\frac23}$$

（全程没有用 FTC——只用了"连续 $\Longrightarrow$ 可积"和定义。）

---

## Question 4

**(a) 单调函数的可积性**

设 f 在 [a,b] 非降（nondecreasing），$P: a = x_{0} < \cdots < x_{n} = b$。在每个 $I_k = [x_{k - 1}, x_k]$ 上：$\sup f = f(x_k)$、$\inf f = f(x_{k - 1})$（单调性直接给出），故 $\omega(I_k) = f(x_k) - f(x_{k - 1})$。于是

$$S(P)-s(P)=\sum_{k=1}^n \omega(I_k)\,\Delta x_k\le P\sum_{k=1}^n\bigl(f(x_k)-f(x_{k-1})\bigr)=P\,(f(b)-f(a))$$

（望远镜求和）。**可积性**：f 介于 f(a)、f(b) 之间，有界。若 $f(b) = f(a)$ 则 f 为常函数，显然可积。否则任给 $\varepsilon > 0$，取分割使 $\Vert P\Vert < \varepsilon/(f(b) - f(a))$，则 $\Delta(P) = S(P) - s(P) < \varepsilon$；由 **Thm 2.1.5（L16 p29）**，f 在 [a,b] 可积。∎

**$(b) \int_{0}^{2}[x^{2}]dx$**（$[t] =$ 不超过 t 的最大整数）

分段点：$x^{2} = 1, 2, 3$ 分别在 $x = 1, \sqrt{2}, \sqrt{3}$（$x = 2$ 处 $[x^{2}] = 4$ 只是单点，不影响积分）。函数分段常值、只有有限个间断点，由 **Thm 2.1.8（L16 p47）**可积；再用区间可加性（**Thm 2.1.9(5)，L17 p6**）与常函数积分：

$$\int_0^2[x^2]\,dx=0\cdot(1-0)+1\cdot(\sqrt2-1)+2\cdot(\sqrt3-\sqrt2)+3\cdot(2-\sqrt3)=\boxed{5-\sqrt2-\sqrt3}\approx 1.8537$$

---

## Question 5　一致连续性

**$(a) f(x) = \sqrt{x}$ 在 $[0, \infty)$ 上一致连续。**

关键不等式：对 $x, y \ge 0$，

$$|\sqrt x-\sqrt y|^2\le |\sqrt x-\sqrt y|(\sqrt x+\sqrt y)=|x-y|$$

（第一处因为 $|\sqrt{x} - \sqrt{y}| \le \sqrt{x}+\sqrt{y}$。）给定 $\varepsilon > 0$，取 **$\delta = \varepsilon^{2}$**：$|x - y| < \delta \Longrightarrow |\sqrt{x} - \sqrt{y}| \le |x - y| < \varepsilon$。$\delta$ 只依赖 $\varepsilon$，故一致连续。∎

（注意 $[0, \infty)$ 不是紧区间，Lemma 2.1.7 用不上——必须直接估，这正是本题的考点。）

**$(b) g(x) = \sin(x^{2})$ 在 $\mathbb{R}$ 上不一致连续。**

取 $x_{n} = \sqrt{2n\pi}$，$y_{n} = \sqrt{2n\pi + \pi/2}$。则

$$|x_n-y_n|=\frac{\pi/2}{\sqrt{2n\pi+\pi/2}+\sqrt{2n\pi}}\xrightarrow[n\to\infty]{}0,\qquad |g(x_n)-g(y_n)|=|0-1|=1$$

反证：若一致连续，取 $\varepsilon = 1/2$，存在 $\delta > 0$ 使 $|x - y| < \delta \Longrightarrow |g(x) - g(y)| < 1/2$；取 n 充分大使 $|x_{n} - y_{n}| < \delta$，得 1 < 1/2，矛盾。∎

（与 L16 p37 的三个反例 1/x、$x^{2}$、sin(1/x) 同型：$x_{n}$、$y_{n}$ 互相逼近但函数值不靠近。）

---

## Question 6

**(a) f 可积 $\Longrightarrow |f|$ 与 $f^{2}$ 可积。**

设 $|f| \le M$ 于 [a,b]。

**$|f|$**：对任意子区间 I 与 $x, y \in I$，$||f(x)|-|f(y)|| \le |f(x) - f(y)| \le \omega(f, I)$，两边对 I 取 $\sup/\inf$ 得 $\omega(|f|, I) \le \omega(f, I)$（这正是 **Ex 2.1.10，L17 p8–10** 的证明）。故 $\Delta(|f|, P) \le \Delta(f, P)$；f 可积 $\Longrightarrow \Delta(f, P) \to 0$（Thm 2.1.4）$\Longrightarrow \Delta(|f|, P) \to 0 \Longrightarrow |f|$ 可积。

**$f^{2}$**：对 $x, y \in I$，

$$|f^2(x)-f^2(y)|=|f(x)+f(y)|\,|f(x)-f(y)|\le 2M\,|f(x)-f(y)|$$

同理 $\omega(f^{2}, I) \le 2M\cdot \omega(f, I)$，故 $\Delta(f^{2}, P) \le 2M\cdot \Delta(f, P) \to 0$，$f^{2}$ 可积。∎

**(b) 逆命题不成立。** 反例：$f = 2D - 1$ 于 [0,1]，其中 D 为 Dirichlet 函数（$D = 1$ 于 $\mathbb{Q}$，0 于无理点）。则 $|f| \equiv 1$、$f^{2} \equiv 1$ 都可积；但 f 在任何子区间上 $\sup = 1$、$\inf = -1$，$\omega \equiv 2$，故对**一切**分割 $\Delta(f, P) = 2(b - a) \nrightarrow 0$，由 Thm 2.1.4 不可积。（等价说法：若 f 可积，则 $D = (f+1)/2$ 由线性性 Thm 2.1.9 也该可积，与 L16 p12–15 矛盾。）

---

## Question 7

$w(0) = 0$，$w(x) = (-1)^{n}$ 于 $(2^{-(n+1)}, 2^{-n}]$。

**(a) 估计 $\Delta(P) \le 2^{1 - N} + 4N\Vert P\Vert$。**

固定 $N \ge 1$，把 [0,1] 分成 $[0, 2^{-N}]$ 与 $[2^{-N}, 1]$ 两块处理（分割点不必对齐：P 的子区间或整个落在某块内，或跨越 $2^{-N}$——统一放进下面的两笔账）。

- **靠近 0 的一块**：$|w| \le 1 \Longrightarrow$ 每个子区间 $\omega \le 2$，而落在 $[0, 2^{-N}]$ 内的子区间总长 $\le 2^{-N}$，贡献 $\le 2\cdot 2^{-N} =$ **$2^{1 - N}$**（跨界的那个子区间也以 $\le \Vert P\Vert$ 的长度计入，见下）。
- **$[2^{-N}, 1]$ 一块**：w 的间断点只有 $2^{-0} = 1, 2^{-1}, \cdots, 2^{-(N - 1)}$，共 **N 个**。若某个间断点恰好是 P 的分割点，则相邻两个子区间上 w 各自恒定（$\omega = 0$，因为 $w(2^{-n}) = (-1)^{n}$ 与左侧一致）；否则 $\omega \le 2$ 仅发生在**严格包含某个间断点**的子区间上，这样的子区间至多 N 个，每个长 $\le \Vert P\Vert$，贡献 $\le 2N\Vert P\Vert$。

两类合计：$\Delta(P) = S(P) - s(P) \le 2^{1 - N} + 2N\Vert P\Vert \le$ **$2^{1 - N} + 4N\Vert P\Vert$**。∎

**可积性**：w 有界（$|w| \le 1$）。任给 $\varepsilon > 0$：先取 $N$ 使 $2^{1-N} < \varepsilon/2$（如 $N > 1 + \log_{2}(2/\varepsilon)$），再取分割 $\Vert P\Vert < \varepsilon/(8N)$，则 $\Delta(P) < \varepsilon$。由 **Thm 2.1.5（L16 p29）**，w 在 [0,1] 可积。∎

（手法即 L16 p75 总结的"第三类：覆盖大幅振荡"，同型题 Ex 2.1.7 Riemann 函数 p64–70、Ex 2.1.8(b) p73。）

**(b) 计算积分。** 由可加性（Thm 2.1.9(5)）与 $|\int_{0}^c w| \le \int_{0}^c |w| \le c$：

$$\int_0^1 w\,dx=\lim_{N\to\infty}\left[\sum_{n=0}^{N-1}(-1)^n\bigl(2^{-n}-2^{-(n+1)}\bigr)+O(2^{-N})\right]=\sum_{n=0}^{\infty}\frac{(-1)^n}{2^{n+1}}=\frac{1/2}{1+1/2}=\boxed{\frac13}$$

（几何级数，绝对收敛；$O(2^{-N}) \to 0$。）

---

## Question 8

f 处处可导，$f'(x) \ge m > 0$。

**(a) 对每个 $t \in \mathbb{R}$，$f(x) = t$ 恰有一解。**

**严格单调**：任取 $x < y$，由 **MVT（Thm 1.2.7，L11 p54）**存在 $\xi \in (x,y)$：$f(y)-f(x) = f'(\xi)(y-x) \ge m(y-x) > 0$。故 f 严格递增 $\Longrightarrow$ 至多一解。

**存在性**：对 $x > 0$，$f(x) - f(0) = f'(\xi)x \ge mx \Longrightarrow f(x) \to +\infty$（$x\to +\infty$）；对 $x < 0$，$f(x)-f(0) = f'(\xi)x \le mx \to -\infty$。给定 $t$，取 $x_{1} > 0$ 使 $f(x_{1}) > t$、$x_{2} < 0$ 使 $f(x_{2}) < t$；f 可导 $\Longrightarrow$ 连续（Thm 1.2.2，L8 p19），由 **IVT（Thm 1.1.11，L5 p26）**存在 $c \in (x_{2}, x_{1})$ 使 $f(c) = t$。∎

**(b) g 的 Lipschitz 估计、一致连续、可导。**

设 $x = g(s)$、$y = g(t)$，不妨 $s > t \Longrightarrow x > y$（g 继承严格递增）。在 [y,x] 上用 MVT：

$$s-t=f(x)-f(y)=f'(\xi)(x-y)\ \ge\ m(x-y)\ \Longrightarrow\ |g(s)-g(t)|\le\frac{1}{m}|s-t|$$

**一致连续**：g 是 Lipschitz 常数 1/m 的函数；任给 $\varepsilon > 0$ 取 $\delta = m\varepsilon$ 即可（Def 2.1.6，L16 p36）。

**可导**：记 $y = g(t)$，$h \ne 0$，$k : = g(t+h) - g(t)$。由 Lipschitz 估计 $|k| \le |h|/m \Longrightarrow k \to 0$（$h\to 0$）且 $k \ne 0$。由 $t + h = f(g(t+h)) = f(y+k)$：

$$h=f(y+k)-f(y)=k\cdot\frac{f(y+k)-f(y)}{k} \ \Longrightarrow\ \frac{g(t+h)-g(t)}{h}=\bigg[\frac{f(y+k)-f(y)}{k}\bigg]^{-1}$$

$h \to 0$ 时 $k \to 0$，右端分母 $\to f'(y) \ne 0$，故

$$g'(t)=\frac{1}{f'(g(t))}\qquad(t\in\mathbb R)\qquad\blacksquare$$

（这正是反函数求导定理 **Thm 2.3.2（L22 p23）**的特例；上面是按定义的自足证明，两条路线任写一条。）

---

## Question 9（附加）　$h = u$ 于 $\mathbb{Q}$、v 于无理点

**（$\Longleftarrow$）** 若 $u \equiv v$，则 $h = u$ 在 [a,b] 连续，由 Thm 2.1.8 可积。

**（$\Longrightarrow$）** 反设 h 可积但存在 $x_{0}$ 使 $u(x_{0}) \ne v(x_{0})$。不妨 $u(x_{0}) > v(x_{0})$，记 $\delta_{0} = u(x_{0}) - v(x_{0}) > 0$。由 u、v 在 $x_{0}$ 连续，取 $r > 0$ 使 $|x - x_{0}| < r$ 时

$$u(x)>u(x_0)-\tfrac{\delta_0}{4},\qquad v(x)<v(x_0)+\tfrac{\delta_0}{4}=u(x_0)-\tfrac{3\delta_0}{4}$$

于是在开区间 $(x_{0} - r, x_{0}+r)$ 内：有理点处 $h > u(x_{0}) - \delta_{0}/4$，无理点处 $h < u(x_{0}) - 3\delta_{0}/4$。故对任何含于该邻域的非退化子区间 I：

$$\omega(h,I)\ \ge\ \Bigl(u(x_0)-\tfrac{\delta_0}{4}\Bigr)-\Bigl(u(x_0)-\tfrac{3\delta_0}{4}\Bigr)=\tfrac{\delta_0}{2}$$

现在任取分割 P，向其中加入点 $x_{0} - r$ 与 $x_{0}+r$ 得加细 $P'$（加细使 S 不增、s 不降，故 $\Delta(P') \le \Delta(P)$）。$P'$ 覆盖 $[x_{0} - r, x_{0}+r]$ 的是若干完整子区间，总长恰为 2r，每个都有 $\omega \ge \delta_{0}/2$，故

$$\Delta(P)\ \ge\ \Delta(P')\ \ge\ \frac{\delta_0}{2}\cdot 2r=\delta_0 r>0$$

对**一切**分割成立，与可积性（Thm 2.1.4：$\Delta(P) \to 0$）矛盾。故 $u(x) = v(x)$ 处处成立。∎

---

## Question 10（附加）　(0,1) 上一致连续 $\Longrightarrow$ 唯一连续延拓

**存在性。** 由一致连续（Def 2.1.6）：任给 $\varepsilon > 0$ 存在 $\delta > 0$ 使 $x, y \in (0, 1)$、$|x - y| < \delta \Longrightarrow |f(x) - f(y)| < \varepsilon$。

**端点极限存在**：设 $x_{n} \in (0, 1)$、$x_{n} \to 0$。则 $\{f(x_{n})\}$ 是 Cauchy 列：n, m 充分大时 $|x_{n} - x_m| < \delta \Longrightarrow |f(x_{n}) - f(x_m)| < \varepsilon$。实数完备性 $\Longrightarrow$ Cauchy 列收敛（L7）。且极限与序列无关：若 $x_{n} \to 0$、$y_{n} \to 0$，交错排列成新序列，其像 Cauchy 且收敛，两个子列极限相同（也可直接估 $|f(x_{n}) - f(y_{n})| < \varepsilon$ 对充分大的 n）。记

$$F(0):=\lim_{x\to0^+}f(x),\qquad F(1):=\lim_{x\to1^-}f(x),\qquad F(x):=f(x)\ (0<x<1)$$

**F 连续**：在 (0,1) 内 $F = f$ 连续。在 0 处：给定 $\varepsilon$ 取上述 $\delta$，对 $0 < x < \delta$ 有 $|f(x) - F(0)| \le \varepsilon$（沿序列取极限），即 $\lim_{x\to 0^{+}} F(x) = F(0)$。同理在 1 处。故 $F: [0, 1] \to \mathbb{R}$ 连续且限制在 (0,1) 上等于 f。

**唯一性。** 若 $F_{1}$、$F_{2}$ 都连续且在 (0,1) 上等于 f，则对 $c \in \{0, 1\}$：

$$F_1(c)=\lim_{x\to c}F_1(x)=\lim_{x\to c}f(x)=\lim_{x\to c}F_2(x)=F_2(c)$$

（极限唯一；F 在端点的极限已被 f 唯一决定）。故 $F_{1} = F_{2}$。∎

---

## Question 11（附加）　$\varphi\circ f$ 可积

$\varphi$ 在有界闭区间 $[-M, M]$ 上连续，由 **Lemma 2.1.7（L16 p42）一致连续**；且 $\varphi$ 有界，记 $B = \sup_{[-M, M]}|\varphi| < \infty$（连续函数于紧区间取到最值）。

给定 $\varepsilon > 0$，取一致连续的 $\delta > 0$：$u, v \in [-M, M]$、$|u - v| < \delta \Longrightarrow |\varphi(u) - \varphi(v)| < \varepsilon$。

由 f 可积与 **Thm 2.1.5（L16 p29）**，取分割 P 使 **$\Delta(f, P) < \varepsilon \delta$**。对每个子区间 I_k：

- 若 $\omega(f, I_k) < \delta$：则 I_k 内任意 x,y 有 $|f(x) - f(y)| < \delta \Longrightarrow |\varphi(f(x)) - \varphi(f(y))| < \varepsilon \Longrightarrow$ **$\omega(\varphi\circ f, I_k) \le \varepsilon$**；
- 若 $\omega(f, I_k) \ge \delta$：则 **$\omega(\varphi\circ f, I_k) \le 2B$**，且此时 $\Delta x_k \le \omega(f, I_k)\Delta x_k/\delta$。

于是

$$\Delta(\varphi\circ f,P)=\sum_{\text{小}}\omega(\varphi\circ f,I_k)\Delta x_k+\sum_{\text{大}}\omega(\varphi\circ f,I_k)\Delta x_k\le \varepsilon\sum_{\text{小}}\Delta x_k+\frac{2B}{\delta}\sum_{\text{大}}\omega(f,I_k)\Delta x_k$$

$$\le\ \varepsilon(b-a)+\frac{2B}{\delta}\,\Delta(f,P)\ <\ \varepsilon\bigl[(b-a)+2B\bigr]$$

$\varepsilon$ 任意，由 Thm 2.1.5，$\varphi\circ f$ 在 [a,b] 可积。∎

---

## Thomas Textbook Exercises

### §4.6 Newton's method

**#8（Estimating $\pi/2$）**：解 $\cos x = 0$，$x_{0} = 1.5$。牛顿迭代 $x_{n+1} = x_{n} - \cos x_{n}/(-\sin x_{n}) = x_{n} + \cot x_{n}$：

| n | $x_{n}$ |
|---|---|
| 0 | 1.5 |
| 1 | 1.570915 |
| 2 | 1.570796 |
| 3 | 1.5707963 |

**$\pi/2 \approx 1.57080$**（5 位小数，迭代 2 步即稳定）。

**起始值有影响吗？有。** ① 若 $x_{0}$ 是 $\pi$ 的整数倍，则 $f'(x_{0}) = -\sin x_{0} = 0$，迭代公式分母为零，方法直接失效；② 若 $x_{0}$ 离别的根更近（如 $x_{0} = 3$ 收敛到 $- \pi/2 \approx - 4.71239$，$x_{0} = 4.7$ 收敛到 $3\pi/2 \approx 4.71239$），牛顿法会收敛到**不同的根**。只有当 $x_{0}$ 足够靠近 $\pi/2$ 时才收敛到 $\pi/2$。

**#24（Factoring a quartic）**：$f(x) = 8x^{4} - 14x^{3} - 9x^{2} + 11x - 1$，$f'(x) = 32x^{3} - 42x^{2} - 18x + 11$。由图选四个初值分别迭代：

| 初值 $x_{0}$ | 收敛到 |
|---|---|
| $- 1$ | **$r_{1} \approx - 0.97682$** |
| 0 | **$r_{2} \approx 0.10036$** |
| 0.5 | **$r_{3} \approx 0.64275$** |
| 2 | **$r_{4} \approx 1.98371$** |

自检：和 = 1.75000 = 14/8 = 7/4 ✓，积 $= -0.12500 = -1/8 ✓$（与 Vieta 公式吻合）。

### §4.7 Antiderivatives

**#56**　$\int \csc\theta/(\cos\theta - \sin\theta) d\theta$。分子分母同除 $\sin\theta \cos\theta$ 的策略：写成

$$\frac{\csc\theta}{\cos\theta-\sin\theta}=\frac{\sec^2\theta}{\tan\theta-\tan^2\theta}=\frac{\sec^2\theta}{\tan\theta(1-\tan\theta)}$$

令 $u = \tan\theta$（$du = \sec^{2}\theta d\theta$）：$\int du/(u(1 - u)) = \int [1/u + 1/(1 - u)]du$：

$$\boxed{\int\frac{\csc\theta}{\cos\theta-\sin\theta}d\theta=\ln\left|\frac{\tan\theta}{1-\tan\theta}\right|+C}$$

（已数值验证 $F' =$ 被积函数。）

**#68（Right, or wrong?）**　$\int [x \cos(x^{2}) - \sin(x^{2})]/x^{2} dx = \sin(x^{2})/x + C$？

**Wrong.** 对右边求导：

$$\frac{d}{dx}\Bigl[\frac{\sin(x^2)}{x}\Bigr]=\frac{2x^2\cos(x^2)-\sin(x^2)}{x^2}\ne\frac{x\cos(x^2)-\sin(x^2)}{x^2}$$

系数 $2x^{2}$ 对不上 x，相差因子（数值验证：$x = 1.3$ 处左 $= -0.825$，右 $= -0.679$）。

**#88**　$\theta''(t) = 0$；$\theta''(0) = -2$，$\theta'(0) = -1/2$，$\theta(0) = \sqrt{2}$。

积分三次：
- $\theta'' \equiv 0$? 不——$\theta'' = 0$ 是方程？不对：题设 $d^{2}\theta/dt^{2} = 0$ 且 $\theta''(0) = -2$ 矛盾？细看原题：**$d^{2}\theta/dt^{2} = 0$** 是习题 88 的微分方程，而初值 $\theta''(0) = -2$、$\theta'(0) = -1/2$、$\theta(0) = \sqrt{2}$。等等，方程与初值矛盾？重读：原书 88 题是 $"d^{2}\theta/dt^{2} = 0; \theta''(0) = -2?"$ 不可能。实际上原书是 **$d^{3}\theta/dt^{3} = 0$**（第三次导数为零）——文本抽取显示 $"d3 u dt3 = 0"$（88 题原文里 u 的三阶导）。对照渲染图：第 88 题是 $"d^{2}\theta/dt^{2} = 0"$？

  渲染图里 88 题写作 "**$d^{2}\theta/dt^{2} = 0; \theta''(0) = -2, \theta'(0) = -1/2, \theta(0) = \sqrt{2}$**" —— 有冲突。查原书（Thomas 12/13th, §4.7 #88）： "**$d^{3}u/dt^{3} = 0; u''(0) = -2, u'(0) = -1/2, u(0) = \sqrt{2}$**"？渲染图显示的是 $\theta$ 版本且为二阶导。注意图中 86 题是 $d^{3}s/dt^{3}$（s 三阶），87 题 $d^{3}y/dx^{3} = 6$，88 题按模式应为 **$d^{3}\theta/dt^{2} = 0$ 的三阶版**。从版面看 88 是 $"d^{3}\theta/dt^{3} = 0"$ 的话与 $\theta''(0) = -2$ 完全自洽。PDF 文本抽取也显示 $"d3 u dt3 = 0"$（三阶）。故按 **$\theta'''(t) = 0$** 求解：

  - $\theta'' = -2$（常数，满足 $\theta''(0) = -2 ✓$）
  - $\theta' = -2t + C_{1}$，$\theta'(0) = -1/2 \Longrightarrow C_{1} = -1/2$
  - $\theta = -t^{2} - t/2 + C_{2}$，$\theta(0) = \sqrt{2} \Longrightarrow C_{2} = \sqrt{2}$

$$\boxed{\theta(t)=-t^2-\frac t2+\sqrt2}$$

**#90**　$y⁽^{4}⁾ = -\cos x + 8 \sin 2x$；$y'''(0) = 0$，$y''(0) = y'(0) = 1$，$y(0) = 3$。

逐次积分、逐次定常数：
- $y''' = -\sin x - 4\cos 2x + C_{1}$，$y'''(0) = -4 + C_{1} = 0 \Longrightarrow C_{1} = 4$
- $y'' = \cos x - 2\sin 2x + 4x + C_{2}$，$y''(0) = 1 + C_{2} = 1 \Longrightarrow C_{2} = 0$
- $y' = \sin x + \cos 2x + 2x^{2} + C_{3}$，$y'(0) = 1 + C_{3} = 1 \Longrightarrow C_{3} = 0$
- $y = -\cos x + \tfrac{1}{2}\sin 2x + (2/3)x^{3} + C_{4}$，$y(0) = -1 + C_{4} = 3 \Longrightarrow C_{4} = 4$

$$\boxed{y(x)=-\cos x+\tfrac12\sin 2x+\tfrac23 x^3+4}$$

（数值验证：$y(0) = 3 ✓$，$y⁽^{4}⁾$ 与目标一致 ✓。）

---

## 讲义依据速查

| 工具 | 位置 |
|---|---|
| $MVT / IVT /$ 可导$\Longrightarrow$连续 | L11 p54 / L5 p26 / L8 p19 |
| 单调、凹凸、极值判定 | L12 p5/p7/p9/p31/p57，L13 p3 |
| 定积分定义、Riemann 和 | L15 p9–p19 |
| 上下和与可积判据 | L16 p25/p27/p28/p29 |
| 一致连续定义与紧区间定理 | L16 p36/p42/p47 |
| 积分性质（线性、可加、$\vert \int \vert \le \int \vert \vert$） | L17 p5–p8 |
| 不定积分与分段缝合 | L14 p3–p30 |
| 换元法 | L19 p4 |
| 反函数求导 | L22 p23 |
