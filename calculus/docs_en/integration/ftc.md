# The Fundamental Theorem of Calculus (FTC)

> Theme: Integration · Properties of the definite integral and the Fundamental Theorem

## The Fundamental Theorem of Calculus: a bridge between differentiation and integration

This is the most important theorem in all of calculus — it unifies two seemingly unrelated questions, "finding area" (integration) and "finding rates of change" (differentiation).

**Theorem (Thm 2.1.12, FTC, Part I)** If $f$ is continuous on $[a,b]$, define the area function $F(x)=\int_a^x f(t)\,dt$ ($x\in[a,b]$). Then

$$F'(x)=f(x).$$

That is: the rate of change of the area function is the integrand itself.

![FTC area function](../assets/figs/ftc.svg)

**Proof idea**: consider the difference quotient

$$\frac{F(x+h)-F(x)}h=\frac1h\int_x^{x+h}f(t)\,dt.$$

By the mean value theorem for integrals, the right-hand side is $=f(\xi_h)$ ($\xi_h$ between $x$ and $x+h$). As $h\to0$, $\xi_h\to x$, and continuity of $f$ gives $f(\xi_h)\to f(x)$. This relies on a basic estimate (Lemma 2.1.11): $\left|\int_x^{x+h}f\right|\le M|h|$ ($M=\sup|f|$).

**Theorem (Thm 2.1.13, FTC, Part II)** If $F$ is differentiable on $[a,b]$ and $F'=f$ is integrable, then

$$\int_a^b F'(x)\,dx=F(b)-F(a).$$

This theorem turns the computation of a definite integral into finding an antiderivative: to compute $\int_a^b f$, find an antiderivative $F$ of $f$ and evaluate $F(b)-F(a)$. This explains why [indefinite integrals](../derivative/antiderivative.md) matter so much.

## A technical warning

FTC Part II requires $F'=f$ to be **integrable**. Lecture p19, p26 stress that if $F$ is differentiable everywhere but $F'$ is not (Riemann) integrable, then $\int_a^bF'$ may be meaningless or the formula may fail. The lecture gives sign-function-type counterexamples (Examples 2.1.19–2.1.23) and cites Tao's *Analysis I*, Thm 11.9.4 for the details. For the smooth functions met in this course there is nothing to worry about, but one should know that "differentiable everywhere" does not automatically mean "the derivative is integrable".

!!! note "Lecture reference"
    L18 §1.4: Lemma 2.1.11 (p4), Thm 2.1.12 (p11), Thm 2.1.13 (p15), counterexamples and details (p19–28). Homework: HW6:Q4/Q5 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW6:Q4

##### Question 4 — 零点问题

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

### HW6:Q5

##### Question 5 — 变限积分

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
