# Monotonicity: first and second derivative tests

> Theme: Derivatives and Differentials · Applications of derivatives

## Testing monotonicity with the first derivative

**Proposition (Prop 1.2.9)** If $f$ is differentiable on an interval and $f'>0$, then $f$ is strictly increasing; if $f'<0$, strictly decreasing.

The proof uses Lagrange's mean value theorem directly: for $x_1<x_2$, $f(x_2)-f(x_1)=f'(\xi)(x_2-x_1)$, whose sign is that of $f'(\xi)$. Note that $f'\ge0$ only gives **non-decreasing** (flat segments allowed); $f'>0$ guarantees strict monotonicity.

Conversely, a monotone differentiable function only yields $f'\ge0$, not $f'>0$ (e.g. $x^3$ is strictly increasing but $f'(0)=0$).

## The first-derivative test for extrema

If $f'$ changes sign at $c$, then $c$ is an extremum:
- $f'$ changes from positive to negative $\Rightarrow$ local maximum;
- $f'$ changes from negative to positive $\Rightarrow$ local minimum;
- no sign change $\Rightarrow$ not an extremum.

This is stronger than Fermat's necessary condition (it decides whether an extremum actually occurs) and also covers points where $f'$ does not exist (such as $\vert x\vert$ at $0$).

## The second-derivative test

**Theorem (Thm 1.2.10)** If $f'(c)=0$ and $f''(c)>0$, then $c$ is a local minimum; if $f''(c)<0$, a local maximum.

The proof uses the second-order Taylor expansion $f(x)-f(c)\approx\frac{f''(c)}2(x-c)^2$, whose sign is that of $f''(c)$. Limitation: if $f''(c)=0$ the test is inconclusive (it may or may not be an extremum, as $x^4$ and $x^3$ at $0$ show).

## Combined examples

Examples 1.2.36 and 1.2.37 in the lecture demonstrate the complete procedure: compute $f'$, find critical points ($f'=0$ or $f'$ undefined), make a sign chart for $f'$, and determine intervals of monotonicity and extrema. To find extrema on a closed interval, also compare the values at critical points with the endpoint values.

For example $f(x)=\frac{x}{1+x^2}$: $f'=\frac{1-x^2}{(1+x^2)^2}$ changes sign at $x=\pm1$, giving a maximum at $x=1$ and a minimum at $x=-1$.

!!! note "Lecture reference"
    L12 §2.6.1–§2.6.2: monotonicity (p3), Prop 1.2.9 (p7), Thm 1.2.10 (p9), examples on finding extrema (p14–22). Homework: HW5:Q1 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW5:Q1

##### Question 1　$f(x) = x/(1+x^{2})$，$x \in \mathbb{R}$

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
