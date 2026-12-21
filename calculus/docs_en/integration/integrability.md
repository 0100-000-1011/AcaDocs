# Integrable and non-integrable functions, Darboux sums

> Theme: Integration · Definition of the definite integral and integrability

## Which functions are integrable?

Having defined Riemann sums, the first question is: which functions are integrable?

## Two ways to fail

**Unbounded functions are not integrable**: if $f$ is unbounded on $[a,b]$, then however fine the partition, some subinterval lets $f$ take arbitrarily large values, so the Riemann sum cannot converge. Proposition 2.1.2 in the lecture gives a strong version. Hence **integrability requires boundedness first**.

**Bounded but not integrable**: boundedness alone is not enough. The Dirichlet function $\mathbf 1_{\mathbb Q}$ (value $1$ at rationals, $0$ at irrationals) has both rationals and irrationals in every subinterval, so choosing sample points at rationals or at irrationals gives completely different Riemann sums ($1$ or $0$), with difference always $1$; it is not integrable. This is the typical failure of "sample points arbitrary".

## Darboux sums and the integrability criterion

To get a clean criterion, introduce **Darboux upper and lower sums**: for a partition $P$, let

$$M_i=\sup_{[x_{i-1},x_i]}f,\quad m_i=\inf_{[x_{i-1},x_i]}f,$$

$$S(P)=\sum M_i\Delta x_i\ (\text{upper sum}),\qquad s(P)=\sum m_i\Delta x_i\ (\text{lower sum}).$$

The upper sum is the supremum of Riemann sums over all choices of sample points, the lower sum the infimum. Define the **upper integral** $\overline J=\inf_P S(P)$ and the **lower integral** $\underline J=\sup_P s(P)$.

**Theorem (Thm 2.1.3)** $f$ is integrable iff $\overline J=\underline J$.

**Theorem (Thm 2.1.4)** $f$ is integrable iff $\lim_{\Vert P\Vert\to0}\big(S(P)-s(P)\big)=0$, where $S(P)-s(P)=\sum\omega_i\Delta x_i$ ($\omega_i=M_i-m_i$ is the oscillation).

![Darboux upper and lower sums](../assets/figs/darboux.svg)

The latter criterion is the most practical: to make $S-s$ small one must control the total width of the subintervals with large oscillation.

## The main classes of integrable functions

**Theorem (Thm 2.1.8)** If $f$ is continuous on $[a,b]$, or bounded with only finitely many discontinuities, then $f$ is integrable.

The key tool in the proof is **uniform continuity** (Def 2.1.6): a continuous function on a closed interval is uniformly continuous (Lemma 2.1.7, see [uniform continuity and the Heine–Cantor theorem](uniform-continuity.md)), so when the partition is fine enough every subinterval has oscillation $\omega_i<\varepsilon/(b-a)$, giving $S-s<\varepsilon$.

For bounded functions with finitely many discontinuities: use a fine partition to enclose the discontinuities in subintervals of small total width, and control the remaining continuous part as above. For instance $\sin(1/x)$ (oscillates at $0$ but is bounded after a value is assigned there, with a single discontinuity) is still integrable (Example 2.1.4), whereas the Dirichlet function is discontinuous everywhere and not integrable.

In summary: the key to integrability is not "continuity" but "few enough discontinuities" (more precisely, a set of measure zero — this course does not develop measure theory and handles only finitely many discontinuities).

!!! note "Lecture reference"
    L16 §1.2: unbounded non-integrability (p3–11), Darboux sums (p25–26), Thm 2.1.3/2.1.4/2.1.5 (p27–30), uniform continuity (p36), Lemma 2.1.7 (p42), Thm 2.1.8 (p47). Homework: HW5:Q4–Q11, HW8:Q7/Q10 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW5:Q4

##### Question 4

**(a) 单调函数的可积性**

设 f 在 [a,b] 非降（nondecreasing），$P: a = x_{0} < \cdots < x_{n} = b$。在每个 $I_k = [x_{k - 1}, x_k]$ 上：$\sup f = f(x_k)$、$\inf f = f(x_{k - 1})$（单调性直接给出），故 $\omega(I_k) = f(x_k) - f(x_{k - 1})$。于是

$$S(P)-s(P)=\sum_{k=1}^n \omega(I_k)\,\Delta x_k\le P\sum_{k=1}^n\bigl(f(x_k)-f(x_{k-1})\bigr)=P\,(f(b)-f(a))$$

（望远镜求和）。**可积性**：f 介于 f(a)、f(b) 之间，有界。若 $f(b) = f(a)$ 则 f 为常函数，显然可积。否则任给 $\varepsilon > 0$，取分割使 $\Vert P\Vert < \varepsilon/(f(b) - f(a))$，则 $\Delta(P) = S(P) - s(P) < \varepsilon$；由 **Thm 2.1.5（L16 p29）**，f 在 [a,b] 可积。∎

**$(b) \int_{0}^{2}[x^{2}]dx$**（$[t] =$ 不超过 t 的最大整数）

分段点：$x^{2} = 1, 2, 3$ 分别在 $x = 1, \sqrt{2}, \sqrt{3}$（$x = 2$ 处 $[x^{2}] = 4$ 只是单点，不影响积分）。函数分段常值、只有有限个间断点，由 **Thm 2.1.8（L16 p47）**可积；再用区间可加性（**Thm 2.1.9(5)，L17 p6**）与常函数积分：

$$\int_0^2[x^2]\,dx=0\cdot(1-0)+1\cdot(\sqrt2-1)+2\cdot(\sqrt3-\sqrt2)+3\cdot(2-\sqrt3)=\boxed{5-\sqrt2-\sqrt3}\approx 1.8537$$

---

### HW5:Q5

##### Question 5　一致连续性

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

### HW5:Q6

##### Question 6

**(a) f 可积 $\Longrightarrow |f|$ 与 $f^{2}$ 可积。**

设 $|f| \le M$ 于 [a,b]。

**$|f|$**：对任意子区间 I 与 $x, y \in I$，$||f(x)|-|f(y)|| \le |f(x) - f(y)| \le \omega(f, I)$，两边对 I 取 $\sup/\inf$ 得 $\omega(|f|, I) \le \omega(f, I)$（这正是 **Ex 2.1.10，L17 p8–10** 的证明）。故 $\Delta(|f|, P) \le \Delta(f, P)$；f 可积 $\Longrightarrow \Delta(f, P) \to 0$（Thm 2.1.4）$\Longrightarrow \Delta(|f|, P) \to 0 \Longrightarrow |f|$ 可积。

**$f^{2}$**：对 $x, y \in I$，

$$|f^2(x)-f^2(y)|=|f(x)+f(y)|\,|f(x)-f(y)|\le 2M\,|f(x)-f(y)|$$

同理 $\omega(f^{2}, I) \le 2M\cdot \omega(f, I)$，故 $\Delta(f^{2}, P) \le 2M\cdot \Delta(f, P) \to 0$，$f^{2}$ 可积。∎

**(b) 逆命题不成立。** 反例：$f = 2D - 1$ 于 [0,1]，其中 D 为 Dirichlet 函数（$D = 1$ 于 $\mathbb{Q}$，0 于无理点）。则 $|f| \equiv 1$、$f^{2} \equiv 1$ 都可积；但 f 在任何子区间上 $\sup = 1$、$\inf = -1$，$\omega \equiv 2$，故对**一切**分割 $\Delta(f, P) = 2(b - a) \nrightarrow 0$，由 Thm 2.1.4 不可积。（等价说法：若 f 可积，则 $D = (f+1)/2$ 由线性性 Thm 2.1.9 也该可积，与 L16 p12–15 矛盾。）

---

### HW5:Q7

##### Question 7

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

### HW5:Q8

##### Question 8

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

### HW5:Q9

##### Question 9（附加）　$h = u$ 于 $\mathbb{Q}$、v 于无理点

**（$\Longleftarrow$）** 若 $u \equiv v$，则 $h = u$ 在 [a,b] 连续，由 Thm 2.1.8 可积。

**（$\Longrightarrow$）** 反设 h 可积但存在 $x_{0}$ 使 $u(x_{0}) \ne v(x_{0})$。不妨 $u(x_{0}) > v(x_{0})$，记 $\delta_{0} = u(x_{0}) - v(x_{0}) > 0$。由 u、v 在 $x_{0}$ 连续，取 $r > 0$ 使 $|x - x_{0}| < r$ 时

$$u(x)>u(x_0)-\tfrac{\delta_0}{4},\qquad v(x)<v(x_0)+\tfrac{\delta_0}{4}=u(x_0)-\tfrac{3\delta_0}{4}$$

于是在开区间 $(x_{0} - r, x_{0}+r)$ 内：有理点处 $h > u(x_{0}) - \delta_{0}/4$，无理点处 $h < u(x_{0}) - 3\delta_{0}/4$。故对任何含于该邻域的非退化子区间 I：

$$\omega(h,I)\ \ge\ \Bigl(u(x_0)-\tfrac{\delta_0}{4}\Bigr)-\Bigl(u(x_0)-\tfrac{3\delta_0}{4}\Bigr)=\tfrac{\delta_0}{2}$$

现在任取分割 P，向其中加入点 $x_{0} - r$ 与 $x_{0}+r$ 得加细 $P'$（加细使 S 不增、s 不降，故 $\Delta(P') \le \Delta(P)$）。$P'$ 覆盖 $[x_{0} - r, x_{0}+r]$ 的是若干完整子区间，总长恰为 2r，每个都有 $\omega \ge \delta_{0}/2$，故

$$\Delta(P)\ \ge\ \Delta(P')\ \ge\ \frac{\delta_0}{2}\cdot 2r=\delta_0 r>0$$

对**一切**分割成立，与可积性（Thm 2.1.4：$\Delta(P) \to 0$）矛盾。故 $u(x) = v(x)$ 处处成立。∎

---

### HW5:Q10

##### Question 10（附加）　(0,1) 上一致连续 $\Longrightarrow$ 唯一连续延拓

**存在性。** 由一致连续（Def 2.1.6）：任给 $\varepsilon > 0$ 存在 $\delta > 0$ 使 $x, y \in (0, 1)$、$|x - y| < \delta \Longrightarrow |f(x) - f(y)| < \varepsilon$。

**端点极限存在**：设 $x_{n} \in (0, 1)$、$x_{n} \to 0$。则 $\{f(x_{n})\}$ 是 Cauchy 列：n, m 充分大时 $|x_{n} - x_m| < \delta \Longrightarrow |f(x_{n}) - f(x_m)| < \varepsilon$。实数完备性 $\Longrightarrow$ Cauchy 列收敛（L7）。且极限与序列无关：若 $x_{n} \to 0$、$y_{n} \to 0$，交错排列成新序列，其像 Cauchy 且收敛，两个子列极限相同（也可直接估 $|f(x_{n}) - f(y_{n})| < \varepsilon$ 对充分大的 n）。记

$$F(0):=\lim_{x\to0^+}f(x),\qquad F(1):=\lim_{x\to1^-}f(x),\qquad F(x):=f(x)\ (0<x<1)$$

**F 连续**：在 (0,1) 内 $F = f$ 连续。在 0 处：给定 $\varepsilon$ 取上述 $\delta$，对 $0 < x < \delta$ 有 $|f(x) - F(0)| \le \varepsilon$（沿序列取极限），即 $\lim_{x\to 0^{+}} F(x) = F(0)$。同理在 1 处。故 $F: [0, 1] \to \mathbb{R}$ 连续且限制在 (0,1) 上等于 f。

**唯一性。** 若 $F_{1}$、$F_{2}$ 都连续且在 (0,1) 上等于 f，则对 $c \in \{0, 1\}$：

$$F_1(c)=\lim_{x\to c}F_1(x)=\lim_{x\to c}f(x)=\lim_{x\to c}F_2(x)=F_2(c)$$

（极限唯一；F 在端点的极限已被 f 唯一决定）。故 $F_{1} = F_{2}$。∎

---

### HW5:Q11

##### Question 11（附加）　$\varphi\circ f$ 可积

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

### HW8:Q7

#### Question 7

$f$ 定义在 $[0,1]$：$f(t) = 3t$（$t = 1/n$，$n\ge 2$），否则 $f(t) = 2t$。

##### 第一步：间断点恰好是 $\{1/n : n \ge 2\}$，且都是可去间断

**在 $c = 1/n$（$n \ge 2$）处**：其他例外点 $1/m$ 到 $c$ 有正距离

$$\Big\vert\frac1m - \frac1n\Big\vert = \frac{\vert m - n\vert}{mn} \ge \frac{1}{n(n+1)} > 0 \quad (m \ne n)$$

故存在 $c$ 的去心邻域不含任何 $1/m$（$m\ne n$），在其上 $f(t) = 2t$，于是

$$\lim_{t\to c} f(t) = 2c \ne 3c = f(c)$$

**可去间断**（极限存在但不等于函数值）。

**在 $t = 0$**：$\vert f(t)\vert \le 3\vert t\vert \to 0 = f(0)$，**连续**（别把 0 算进去）。

**在其余点**：同样局部地 $f = 2t$，连续。

所以间断点集恰为 $\{1/n : n \ge 2\}$，全部可去。

##### 第二步：f 在 [0,1] 上 Riemann 可积（$\varepsilon–$分割论证）

$f$ 有界：$0 \le f \le 3$。由 **Thm 2.1.5**（L16 p29：可积 $\Longleftrightarrow \forall \varepsilon > 0 \exists$分割 P 使 $\Delta(P) < \varepsilon$），给定 $\varepsilon > 0$：

1. **取 $\delta = \varepsilon/12$，先处理 $[0,\delta]$**：其上 $\sup f \le 3\delta$、$\inf f = 0$，振幅 $\le 3\delta$，对 $\Delta$ 的贡献 $\le 3\delta\cdot\delta \le 3\delta = \varepsilon/4$。

2. **再处理 $[\delta, 1]$**：例外集 $E = \{1/n \in [\delta,1]\}$ 只有**有限**个点，设 $\vert E\vert = N$。把每个 $p\in E$ 用总长 $< \varepsilon/(12)$ 的小区间盖住（每个长 $\varepsilon/(12N)$）；在剩下的有限个闭区间上 $f = 2t$ **恒等**（连续且振幅为 0）。

3. 取分割 $P$：$[0,\delta]$ 一段 + 覆盖区间的端点 + 剩余区间的端点。则

$$\Delta(P) \le \underbrace{3\delta^2}_{\le \varepsilon/4} + \underbrace{3\cdot\frac{\varepsilon}{12}}_{\text{被盖住的段}} + \underbrace{0}_{\text{其余段}} < \varepsilon$$

由 Thm 2.1.5，$f$ 可积。$\blacksquare$

（这正是 L16 p62 **Ex 2.1.6(a)** 的情形：有界函数除了一列趋于 c 的点外连续 $\Longrightarrow$ 可积。上面的论证就是它的证明骨架。）

##### 第三步：$\int_{0}^{x} f(t)dt = x^{2}$

令 $h := f - 2t$（可积函数之差仍可积，L17 线性）。$h$ 只在 $\{1/n : 1/n \le x\}$ 上非零（$h(1/n) = 1/n$），其余处处为 0。只要证 $\int_0^x h = 0$：

给定 $\eta > 0$，用区间覆盖例外集：取 $K$ 使 $1/K < \eta/6$，前 $K$ 个点 $1/2, \dots, 1/K$ 各用长 $\eta/(6K)$ 的区间盖住（总长 $\eta/6$），尾部 $\{1/n : n > K\} \subseteq (0, 1/K]$ 用长 $1/K < \eta/6$ 的一段盖住；总覆盖长 $< \eta/3$。取分割 $P$ 使覆盖区间的端点都是分点，则

$$0 \le S(P; \vert h\vert) = \sum_j \sup_{I_j}\vert h\vert\,\Delta x_j \le 3\cdot(\text{覆盖总长}) < \eta$$

（不在覆盖内的 $I_j$ 不含任何 $1/n$，其上 $h \equiv 0$。）由 $\eta$ 任意与 $\vert h\vert$ 可积：

$$\int_0^x \vert h\vert\,dt = 0 \;\Longrightarrow\; \Big\vert\int_0^x h\Big\vert \le \int_0^x\vert h\vert = 0$$

于是

$$\int_0^x f(t)\,dt = \int_0^x 2t\,dt + \int_0^x h(t)\,dt = x^2 + 0 = x^2 \qquad\blacksquare$$

---

### HW8:Q10

#### Question 10（附加）

设 $f$ 在 $[0,1]$ 可积。证 $g(x) := f(x^2)$ 在 $[0,1]$ 可积。

**第 0 步：预备。** $f$ 可积 $\Longrightarrow$ $f$ 有界（L16）：$\vert f\vert \le B$。固定 $\varepsilon > 0$，取

$$\delta = \frac{\varepsilon}{4(B+1)}$$

**第 1 步：$[0,\delta]$ 粗界。** $g$ 在 $[0,\delta]$ 上振幅 $\le 2B$，单个区间贡献 $\le 2B\delta \le \varepsilon/2$。

**第 2 步：$[\delta^2, 1]$ 上给 f 找好分割。** $f$ 在子区间 $[\delta^2, 1]$ 上可积（可积函数在子区间上可积，L16）。由 **Thm 2.1.5**，存在分割

$$\delta^2 = q_0 < q_1 < \cdots < q_m = 1 \quad\text{使}\quad \sum_{i=1}^m \omega_f([q_{i-1},q_i])\,(q_i - q_{i-1}) < \frac{\varepsilon\sqrt\delta}{2}$$

其中 $\omega_f(J) = \sup_J f - \inf_J f$。

**第 3 步：开方搬回 x 轴。** 令 $p_i = \sqrt{q_i}$，得 $[\delta, 1]$ 的分割 $\delta = p_0 < p_1 < \cdots < p_m = 1$。关键两点：

- **振幅不变**：$x \mapsto x^2$ 把 $[p_{i-1}, p_i]$ 连续双射地映到 $[q_{i-1}, q_i]$，故

$$\omega_g([p_{i-1},p_i]) = \sup_{x\in[p_{i-1},p_i]} f(x^2) - \inf_{x\in[p_{i-1},p_i]}f(x^2) = \omega_f([q_{i-1},q_i])$$

- **宽度可控**：$p_i - p_{i-1} = \dfrac{q_i - q_{i-1}}{p_i + p_{i-1}} \le \dfrac{q_i - q_{i-1}}{2\sqrt\delta}$（因 $p_{i-1} \ge \sqrt{\delta^2} = \delta$）。

于是

$$\sum_{i=1}^m \omega_g([p_{i-1},p_i])(p_i - p_{i-1}) \le \frac{1}{2\sqrt\delta}\sum_{i=1}^m \omega_f([q_{i-1},q_i])(q_i - q_{i-1}) < \frac{\varepsilon\sqrt\delta}{2}\cdot\frac{1}{2\sqrt\delta} = \frac\varepsilon4$$

**第 4 步：合并。** 取 $[0,1]$ 的分割 $P = \{0,\ \delta,\ p_1, \dots, p_m\}$：

$$\Delta(P) \le \underbrace{2B\delta}_{\le \varepsilon/2} + \underbrace{\sum_{[0,\delta]\text{内其余段}}}_{\le \varepsilon/4\ (\text{同第3步界})} + \frac\varepsilon4 < \varepsilon$$

更干净地写：$P$ 的子区间分两类——含于 $[0,\delta]$ 的（总贡献 $\le 2B\delta \le \varepsilon/2$）与含于 $[\delta,1]$ 的（第 3 步的界 $\varepsilon/4$，注意分割点 $\delta = p_0$ 保证两段拼接处不重复计账）。故 $\Delta(P) < \varepsilon$。

由 Thm 2.1.5，$g = f(x^2)$ 在 $[0,1]$ 可积。$\blacksquare$

**两个易漏点**：
1. **$f$ 只可积**（间断点可以很烂），所以不能走"间断点集"路线，必须用 Thm 2.1.5 的 $\varepsilon–P$ 判据本身；
2. **$[0,\delta]$ 必须单独拎出来**：第 3 步的宽度估计 $\frac{q_i - q_{i-1}}{p_i + p_{i-1}}$ 在 $p_{i-1} = 0$ 处失效（分母为 0），这正是把 0 附近裁掉的唯一原因。

---
