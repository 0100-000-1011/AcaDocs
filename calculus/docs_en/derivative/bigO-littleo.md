# Big O and little o

> Theme: Derivatives and Differentials · Differentials, linearization and infinitesimals

## Big O and little o: describing "how fast"

In [linearization](linearization.md) we wrote $\Delta y=f'(a)\Delta x+o(\Delta x)$. The symbol $o$ describes a remainder that is much smaller than $\Delta x$. Introducing these symbols systematically makes "approximation" computable and comparable.

**Definition** Let $x\to a$ (or $x\to\infty$):

- $f(x)=O(g(x))$: there is a constant $C$ such that $\vert f(x)\vert\le C\vert g(x)\vert$ (near $a$). That is, $f$ grows no faster than a constant multiple of $g$.
- $f(x)=o(g(x))$: $\displaystyle\lim\frac{f(x)}{g(x)}=0$. That is, $f$ is much smaller than $g$.

Intuitively: big O means "at most the same order", little o means "strictly lower order". For example, as $x\to0$, $x^2=O(x)$ holds ($x^2\le x$ for $0<x<1$) and in fact $x^2=o(x)$; but $x=O(x^2)$ is **false** as $x\to0$.

## Standard expansions and substitutions

As $x\to0$ there is a stock of standard facts (full list in [Taylor's formula](../lhopital-taylor/taylor-peano.md)):

$$\sin x=x+O(x^3),\quad e^x=1+x+O(x^2),\quad \ln(1+x)=x+O(x^2),\quad (1+x)^\alpha=1+\alpha x+O(x^2).$$

$(1+x)^\alpha\approx1+\alpha x$ is the most-used linear approximation. These symbols respect addition and multiplication: if $f=O(x^m)$, $g=O(x^n)$, then $f+g=O(x^{\min(m,n)})$ and $fg=O(x^{m+n})$.

## A trap in two directions

Lecture 29 (see [infinitesimals and orders](../lhopital-taylor/orders.md)) stresses that integration and differentiation behave asymmetrically with respect to O/o.

- **Integration is "smoothing"**: $\int_0^x O(t^n)\,dt=O(x^{n+1})$, $\int_0^x o(t^n)\,dt=o(x^{n+1})$ — integration raises the order by one; this is valid.
- **Differentiation "lowers" the order but does not preserve it**: $f(x)=O(x^{n+1})$ does **not** imply $f'(x)=O(x^n)$. Counterexample: $f(x)=x^2\sin(1/x)$ satisfies $f=O(x^2)$, but $f'(x)=2x\sin(1/x)-\cos(1/x)$ does not tend to $0$ near $0$, and is not even $O(x)$.

Thus "differentiating both sides of an asymptotic identity" is dangerous: differentiability must be verified term by term, not assumed formally.

!!! note "Lecture reference"
    L10 p45–57 (first introduction of O/o); L29 §4.2 systematic development (see [infinitesimals and orders](../lhopital-taylor/orders.md)). Homework: HW8:Q1/Q5/Q6 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW8:Q1

#### Question 1

##### (a)  $1/(1+x) = 1 + a_{1}x + a_{2}x^{2} + O(x^{3})$

直接乘开验证：$(1+x)(1-x+x^2) = 1 + x^3$，所以

$$\frac{1}{1+x} = 1 - x + x^2 - \frac{x^3}{1+x}$$

当 $\vert x\vert \le \tfrac12$ 时 $\Big\vert\dfrac{x^3}{1+x}\Big\vert \le 2\vert x\vert^3$，故余项是 $O(x^3)$。

$$\boxed{a_1 = -1,\qquad a_2 = 1}$$

##### (b)  $\sqrt{1+x} = 1 + x/2 + b_{2}x^{2} + o(x^{2})$

有理化直接算系数：

$$\frac{\sqrt{1+x}-1-\dfrac{x}{2}}{x^2} = \frac{(1+x)-\Big(1+\dfrac{x}{2}\Big)^2}{x^2\Big(\sqrt{1+x}+1+\dfrac{x}{2}\Big)} = \frac{-\dfrac{x^2}{4}}{x^2\Big(\sqrt{1+x}+1+\dfrac{x}{2}\Big)} \longrightarrow \frac{-1/4}{2} = -\frac18$$

所以 $\sqrt{1+x} = 1 + \dfrac x2 - \dfrac{x^2}{8} + o(x^2)$。

$$\boxed{b_2 = -\frac18}$$

##### (c)  $\sin^{2}(x + x^{2}\sin(1/x)) = c_{2}x^{2} + c_{3}x^{3}\sin(1/x) + o(x^{3})$

**第一步：先展开内层 $u := x + x^2\sin\frac1x$。** $u = x + O(x^2)$，故 $u = O(x)$ 且 $u \to 0$。

**第二步：外层 $\sin^{2}$。** 由 $\sin t = t + O(t^3)$（L30），

$$\sin^2 u = \big(t + O(t^3)\big)^2\Big\vert_{t=u} = u^2 + O(u^4) = u^2 + O(x^4) = u^2 + o(x^3)$$

（$O(u^4) = O(x^4) = o(x^3)$ 这一步是关键——$u = O(x)$ 把外层余项压到 $o(x^3)$。）

**第三步：平方展开 $u^2$。**

$$u^2 = \Big(x + x^2\sin\tfrac1x\Big)^2 = x^2 + 2x^3\sin\tfrac1x + x^4\sin^2\tfrac1x$$

末项 $\vert x^4\sin^2(1/x)\vert \le x^4 = o(x^3)$。合并：

$$\sin^2\Big(x + x^2\sin\tfrac1x\Big) = \underbrace{x^2}_{c_2x^2} + \underbrace{2x^3\sin\tfrac1x}_{c_3x^3\sin(1/x)} + o(x^3)$$

$$\boxed{c_2 = 1,\qquad c_3 = 2}$$

**唯一性（写上更稳）。** 设 $(c_2,c_3)$ 与 $(c_2',c_3')$ 都可行，相减得

$$(c_2-c_2')x^2 + (c_3-c_3')x^3\sin\tfrac1x = o(x^3)$$

除以 $x^3$，沿 $x_k = \dfrac{1}{2k\pi+\pi/2}$（此处 $\sin(1/x_k)=1$）取极限：第一项 $(c_2-c_2')/x_k$ 发散，除非 $c_2 = c_2'$；随后 $(c_3-c_3')\cdot 1 \to 0$ 强迫 $c_3 = c_3'$。

**概念点（这题真正考的）**：$f(x)=\sin^2\big(x + x^2\sin(1/x)\big)$ 在 $0$ 处**一阶可导但二阶不可导**，展开照样存在：

- $f'(0)$ 存在：$\dfrac{f(x)}{x} = x\Big(1 + x\sin\tfrac1x\Big)^2\Big(\dfrac{\sin u}{u}\Big)^2 \to 0$，故 $f'(0) = 0$；
- $f''(0)$ **不存在**：对 $x \ne 0$，$f'(x) = \sin(2u)\cdot u'$，其中 $u' = 1 + 2x\sin\frac1x - \cos\frac1x$，而 $\sin(2u) = 2x + 2x^2\sin\frac1x + O(x^3)$，于是

$$\frac{f'(x)}{x} = 2 - 2\cos\tfrac1x + 4x\sin\tfrac1x - 2x\sin\tfrac1x\cos\tfrac1x + o(1)$$

沿 $x_k = \dfrac{1}{2k\pi}$（$\cos(1/x_k)=1$）趋于 $2$，沿 $x_k = \dfrac{1}{(2k+1)\pi}$（$\cos = -1$）趋于 $4$——极限不存在，$f''(0)$ 不存在。

但展开 $f(x) = x^2 + 2x^3\sin(1/x) + o(x^3)$ 照样成立——**展开的定义（L30 p3–16）不要求二阶可导**，系数靠余项定义逐个钉死，不必（也不能）靠求导。$x^2$ 的系数 $1$ 只是二阶 Peano 导数，不是 $f''(0)$。

---

### HW8:Q5

#### Question 5

设 $f$ 在包含 0 的开区间内可导，$a\in\mathbb R$。记

$$F(x) := f(x) - f(0) - ax, \qquad F(0) = 0,\quad F'(x) = f'(x) - a$$

##### (a)  $f'(x) = a + O(x^{2}) \Longrightarrow f(x) = f(0) + ax + O(x^{3})$

$O(x^2)$ 的定义：存在 $\delta, C > 0$ 使 $\vert f'(t) - a\vert = \vert F'(t)\vert \le Ct^2$ 对 $0 < \vert t\vert < \delta$ 成立。

对 $\vert x\vert < \delta$，$x \ne 0$，在 $[0,x]$（或 $[x,0]$）上用 **MVT**：存在 $\xi$ 严格介于 $0$ 与 $x$ 之间，使

$$F(x) = F(x) - F(0) = F'(\xi)\,x$$

于是

$$\vert F(x)\vert = \vert F'(\xi)\vert\,\vert x\vert \le C\xi^2\vert x\vert \le C x^2\vert x\vert = C\vert x\vert^3$$

（用 $\xi^2 \le x^2$。）即 $F(x) = O(x^3)$，故

$$f(x) = f(0) + ax + O(x^3)\qquad\blacksquare$$

##### (b)  $f'(x) = a + o(x^{2}) \Longrightarrow f(x) = f(0) + ax + o(x^{3})$

$o(x^2)$ 的定义：$\varphi(t) := \dfrac{F'(t)}{t^2} \to 0$（$t\to 0$，$t\ne 0$）。

同样由 MVT：$F(x) = F'(\xi_x)\,x$，$\xi_x$ 介于 $0$ 与 $x$ 之间。则

$$\Big\vert\frac{F(x)}{x^3}\Big\vert = \Big\vert\frac{F'(\xi_x)}{\xi_x^2}\Big\vert\cdot\Big(\frac{\xi_x}{x}\Big)^2 \le \Big\vert\varphi(\xi_x)\Big\vert$$

当 $x\to 0$ 时 $\xi_x \to 0$（且 $\xi_x \ne 0$），故 $\vert\varphi(\xi_x)\vert \to 0$，即 $F(x)/x^3 \to 0$：

$$f(x) = f(0) + ax + o(x^3)\qquad\blacksquare$$

**备注**：这题只假设 $f$ 可导（没说 $f'$ 连续），所以不能直接写 $\int_0^x(f'-a)$——FTC 未必适用；MVT 一行流不需要任何积分理论。若加设 $f'\in C^0$，也可以走 $\int_0^x O(t^2)dt = O(x^3)$（L29 p28–33 Ex 2.4.19），两条路都对，MVT 版假设最弱。

---

### HW8:Q6

#### Question 6

**证明**：对 $0 < x < \pi/2$，

$$\cos^2\frac x2 < \frac{\sin x}{x} < \frac{2+\cos x}{3}$$

注意 $\cos^2\frac x2 = \dfrac{1+\cos x}{2}$，两条不等式分别等价于

$$\text{(L)}\;\; 2\sin x > x(1+\cos x), \qquad \text{(R)}\;\; 3\sin x < x(2+\cos x)$$

**左式。** 令 $k(x) = 2\sin x - x(1+\cos x)$，则 $k(0) = 0$，

$$k'(x) = 2\cos x - (1+\cos x) + x\sin x = \cos x - 1 + x\sin x, \qquad k'(0) = 0$$

$$k''(x) = -\sin x + \sin x + x\cos x = x\cos x > 0 \quad (0 < x < \pi/2)$$

由 $k'' > 0$ 知 $k'$ 在 $[0,\pi/2]$ 严格增（Ex 1.2.42），故 $k'(x) > k'(0) = 0$；再由 Prop 1.2.9（$k' > 0$ $\Longrightarrow$ 严格增）得 $k(x) > k(0) = 0$。即 (L) 成立。

**右式。** 令 $h(x) = x(2+\cos x) - 3\sin x$，则 $h(0) = 0$，

$$h'(x) = 2 + \cos x - x\sin x - 3\cos x = 2 - 2\cos x - x\sin x, \qquad h'(0) = 0$$

$$h''(x) = 2\sin x - \sin x - x\cos x = \sin x - x\cos x, \qquad h''(0) = 0$$

$$h'''(x) = \cos x - \cos x + x\sin x = x\sin x > 0 \quad (0 < x < \pi/2)$$

链条：$h''' > 0$ $\Longrightarrow$ $h''$ 严格增 $\Longrightarrow$ $h''(x) > h''(0) = 0$ $\Longrightarrow$ $h'$ 严格增 $\Longrightarrow$ $h'(x) > 0$ $\Longrightarrow$ $h$ 严格增 $\Longrightarrow$ $h(x) > h(0) = 0$。即 (R) 成立。$\blacksquare$

（每一步"导函数 $> 0 \Longrightarrow$ 原函数严格增"都是 Prop 1.2.9；"二阶导 $> 0 \Longrightarrow$ 一阶导严格增"是 Ex 1.2.42 同款论证。）

---
