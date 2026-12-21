# The Intermediate Value Theorem (IVT)

> Theme: Limits and Continuity · Continuity

## The Intermediate Value Theorem (IVT)

**Theorem (Thm 1.1.11, Intermediate Value Theorem)** Let $f$ be continuous on the closed interval $[a,b]$ and let $y_0$ lie between $f(a)$ and $f(b)$ (that is, $f(a)\le y_0\le f(b)$ or the reverse). Then there exists $c\in[a,b]$ with $f(c)=y_0$.

Intuitively: the graph of a continuous function can be drawn in one stroke; going from height $f(a)$ to height $f(b)$, it must pass through every intermediate height.

![Intermediate Value Theorem](../assets/figs/ivt.svg)

## Why "closed interval + continuous" is needed

Neither condition can be dropped:

- On an open interval, or with a discontinuity, a function can "jump over" values. For example $f(x)=1/x$ goes from negative to positive on $[-1,1]\setminus\{0\}$ yet never takes the value $0$ (it breaks at $0$).
- Continuity guarantees that the function values change "continuously" and cannot teleport.

The rigorous proof of IVT relies on the completeness of the reals (the supremum theorem, see [sequences and suprema](sequence-limit.md)) — morally it is a corollary of completeness.

## A typical application: existence of a root

Example 1.1.25 of the lecture: prove that $x^{100}=x+1$ has a root in $(1,\frac{100}{99})$. Put $f(x)=x^{100}-x-1$; $f$ is continuous, $f(1)=-1<0$, and

$$f\!\left(\tfrac{100}{99}\right)=\left(1+\tfrac1{99}\right)^{100}-\tfrac{100}{99}-1>1+100\cdot\tfrac1{99}-\tfrac{100}{99}-1=0,$$

(using Bernoulli's inequality $(1+t)^n\ge1+nt$). One negative and one positive value, so IVT guarantees a zero in between. This is the paradigm of an existence proof: build a continuous function $\to$ find two points with opposite signs $\to$ apply IVT.

!!! note "Lecture reference"
    L5: Thm 1.1.11 (p26, figure p27, proof p36), Ex 1.1.25 (p28–30).

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW4:Q2

#### MAT1011 — Question 2 完整解答（不用达布定理，只用讲义覆盖的工具）

**题目.** 设 f 在 [0,1] 上连续、(0,1) 内可导，且 $f(0) = 0$，$f(1) = 1$。
(a) 证明存在 $\xi < \eta \in (0, 1)$，使 $1/f'(\xi) + 1/f'(\eta) = 2$。
(b) 证明存在 $c \in (0, 1)$，使 $(1 - c)f'(c) = f(c)$。

**用到的工具（全部出自讲义）**：最值定理 EVT — L11 p11（Thm 1.2.4）；费马引理 — L11 p26（Thm 1.2.5）；罗尔定理 — L11 p42（Thm 1.2.6）；拉格朗日中值定理 MVT — L11 p54（Thm 1.2.7）；介值定理 IVT — L5 p26（Thm 1.1.11）。
（Cor 1.2.8「$f'\equiv 0 \Rightarrow f$ 为常数」L11 p56 备而不用——本题退化情形中 $g \equiv 0$ 时 $f' \equiv 1$ 是直接求导得到的。）
**不需要达布定理**（讲义里也没有，见"未覆盖清单"；L16 的 Darboux 是上下积分，概念不同）。

---

##### (b) — 一行，用罗尔定理

在 [0,1] 上令 $F(x) = (1 - x)f(x)$。则 $F(0) = f(0) = 0$，$F(1) = 0\cdot f(1) = 0$。
F 在 [0,1] 连续、(0,1) 可导，且

$F'(x) = (1 - x)f'(x) - f(x)$。

由罗尔定理（Thm 1.2.6），存在 $c \in (0, 1)$ 使 $F'(c) = 0$，即 $(1 - c)f'(c) = f(c)$。∎

---

##### (a) — 辅助函数 $g(x) = f(x) - x$

全程记

$g(x) = f(x) - x$，  $g(0) = g(1) = 0$，  $g'(x) = f'(x) - 1$。

###### Step 0 — 退化情形

若 $g \equiv 0$，则 $g' \equiv 0$，故 $f' = g' + 1 \equiv 1$ 对一切 $x \in (0, 1)$ 成立（这是直接求导，不需引推论）。
任取两点，如 $\xi = 1/4$、$\eta = 1/2$，则 $1/f'(\xi) + 1/f'(\eta) = 1 + 1 = 2$，完成。

以下设 $g \not\equiv 0$。此时要么 $\max g > 0$，要么 $\min g < 0$。第二种情形可通过镜像化归到第一种
（镜像变换见 Step 4 末尾），所以只需处理 **$M : = \max_{[0, 1]} g > 0$**。

###### Step 1 — 取内点最大值点 c，得 $f'(c) = 1$

g 在紧区间 [0,1] 上连续，故 M 可取到（最值定理，Thm 1.2.4）。
取 **$c = g$ 的最右最大值点**，即 $c = \max\{x \in [0, 1] : g(x) = M\}$。
因 $g(0) = g(1) = 0 < M$，故 $c \in (0, 1)$，是内点。
g 在 c 处可导且 c 为内部最大值点，由费马引理（Thm 1.2.5）得

$g'(c) = 0 \Longrightarrow$  **$f'(c) = 1$**。

又由 c 的最大性：对任意 $u \in (c, 1]$ 有 $g(u) < M$。

###### Step 2 — 两族割线斜率

对 $t \in [0, c)$、$u \in (c, 1]$ 定义

$A(t) = (f(c) - f(t)) / (c - t)$，  $B(u) = (f(u) - f(c)) / (u - c)$，

并按连续性在 c 处补充定义 $A(c) = B(c) = f'(c) = 1$（这正是 $f'(c)$ 的定义）。于是 A 在 [0,c]、B 在 [c,1] 上连续。

因为处处 $g(t) \le M$，而对 $u > c$ 有 $g(u) < M$：

$A(t) = 1 + (M - g(t))/(c - t) \ge 1 \Longrightarrow 1/A(t) \le 1$，
$B(u) = 1 + (g(u) - M)/(u - c) \le 1 \Longrightarrow 1/B(u) \ge 1$。

把两个倒数与 1 的偏差记出来：

$\alpha(t) : = 1 - 1/A(t) = (M - g(t)) / ( (c - t) + (M - g(t))) \ge 0$，  $\alpha(c) = 0$，  $\alpha(0) = M/(M + c) > 0$，
$\beta(u) : = 1/B(u) - 1 = (M - g(u)) / ( (u - c)\cdot B(u)) \ge 0$，  $\beta(c) = 0$，

且对某个小 $\varepsilon > 0$，在 $u \in (c, c + \varepsilon)$ 上有 $\beta(u) > 0$（因为那里 $B(u) > 0$，而 $B(c) = f'(c) = 1 > 0$）。

###### Step 3 — 用介值定理把两个偏差配平

$\alpha$ 在 [0, c] 上连续，$\alpha(0) > 0$，$\alpha(c) = 0$，由 IVT（Thm 1.1.11），$\alpha$ 取遍 $[0, \alpha(0)]$ 中**每一个**值。
$\beta$ 在 $[c, c + \varepsilon]$ 上连续，$\beta(c) = 0$，在 $(c, c + \varepsilon]$ 上 $\beta > 0$，故 $\beta$ 取遍 $[0, \max_{[c, c+\varepsilon]} \beta]$ 中每一个值。
取

$\gamma : = \tfrac{1}{2} \cdot \min\{ \alpha(0), \max_{[c, c+\varepsilon]} \beta \} > 0$。

则存在 $t \in (0, c)$ 与 $u \in (c, c + \varepsilon)$ 使

**$\alpha(t) = \gamma = \beta(u)$。**

###### Step 4 — 在 [t, c] 与 [c, u] 上各用一次 MVT

对 [t, c] 用 MVT（Thm 1.2.7），得 $\xi \in (t, c)$ 使 $f'(\xi) = A(t)$；
对 [c, u] 用 MVT，得 $\eta \in (c, u)$ 使 $f'(\eta) = B(u)$。

于是 $\xi < c < \eta$，且

$1/f'(\xi) + 1/f'(\eta) = 1/A(t) + 1/B(u) = (1 - \alpha(t)) + (1 + \beta(u)) = 2 - \gamma + \gamma =$ **2**。∎（$M > 0$ 情形）

**$\min g < 0$ 的镜像处理.** 令 $h(x) = 1 - f(1 - x)$。则 $h(0) = 1 - f(1) = 0$，$h(1) = 1 - f(0) = 1$，
h 在 [0,1] 连续、(0,1) 可导，且 $h'(x) = f'(1 - x)$，并且

$h(x) - x = 1 - x - f(1 - x) = g(1 - x)$，

故 $\max (h - x) = -\min g > 0$，上面的情形可对 h 使用。得到 $\xi' < \eta'$ 且 $1/h'(\xi') + 1/h'(\eta') = 2$。
取 $\xi = 1 - \eta' < 1 - \xi' = \eta$。则 $\xi < \eta$ 且

$1/f'(\xi) + 1/f'(\eta) = 1/f'(1 - \eta') + 1/f'(1 - \xi') = 1/h'(\eta') + 1/h'(\xi') = 2$。∎

---

##### 用 $f(x) = x^{2}$ 做数值验证（属最小值情形）

$f(0) = 0$，$f(1) = 1 ✓$。$g(x) = x^{2} - x \le 0$，最小值 $- 1/4$ 在 $c = 1/2$ 取到，且 $f'(c) = 1 ✓$。
此时（最小值情形，$A(t) \le 1 \le B(u)$）：

$A(t) = (f(c) - f(t))/(c - t) = (1/4 - t^{2})/(1/2 - t) = 1/2 + t$，  $B(u) = (u^{2} - 1/4)/(u - 1/2) = u + 1/2$。

解 $1/A(t) + 1/B(u) = 2$，例如取 $t = 0.3$：$A(0.3) = 0.8$，$1/A = 1.25$，故需 $1/B = 0.75$，
即 $B = 4/3$，$u = 5/6 \in (1/2, 1) ✓$。
再由 MVT 得 $\xi \in (0.3, 0.5)$ 使 $f'(\xi) = 0.8$，即 $\xi = 0.4$；$\eta \in (0.5, 5/6)$ 使 $f'(\eta) = 4/3$，即 $\eta = 2/3$。验算：

1/0.8 + 1/(4/3) = 1.25 + 0.75 = **2** ✓，且 $\xi = 0.4 < \eta = 2/3 ✓$。

---

##### 为什么"标准做法"用的是另一个工具

教科书里 (a) 的一行版写法是：先找到一个 $f'<1$ 的点和一个 $f'>1$ 的点，再引
**达布定理**（导函数具有介值性）把两个值调成 $1/u + 1/v = 2$。这行得通，但**达布定理不在这套讲义里**
（该文件夹里唯一的 "Darboux" 是上/下 Darboux **积分**，L16 p25–27）。上面的证明用下面这些替代达布：

- 一次 **EVT + 费马引理**，钉出一个满足 $f'(c) = 1$ 的内点 c；
- 构造**连续的割线斜率族** A(t)、B(u)（连续性由 $f'(c)$ 的定义提供）；
- 一次 **IVT**，把两个偏差 $\alpha$ 与 $\beta$ 配平；
- 两次 **MVT**。

全部落在课程工具范围内。
