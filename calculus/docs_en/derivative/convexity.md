# Convexity, concavity and inflection points

> Theme: Derivatives and Differentials · Applications of derivatives

## Convex functions: the chord lies above the graph

**Definition** $f$ is **convex** on an interval if for all $x_1,x_2$ and $t\in[0,1]$,

$$f\big(tx_1+(1-t)x_2\big)\le t f(x_1)+(1-t)f(x_2).$$

Geometrically: the chord joining two points always lies on or above the graph. If the inequality is strict ($x_1\ne x_2$, $t\in(0,1)$), $f$ is **strictly convex**. Reversing the inequality defines a **concave** function.

![Convex and concave](../assets/figs/convexity.svg)

## Testing convexity

**Proposition (Prop 1.2.11)** If $f''\ge0$ then $f$ is convex; if $f''>0$ (almost everywhere) then strictly convex. Conversely $f''\le0$ gives concavity.

**Another characterisation (Exercise 1.2.41/1.2.42)** A differentiable $f$ is convex iff $f'$ is non-decreasing; strictly convex iff $f'$ is strictly increasing. This reads convexity as "the slope increases along the curve" and is often easier to use than the definition.

**The second-derivative test (Prop 1.2.12)** If $f'(c)=0$ and $f''(c)>0$, then $c$ is a local minimum — a convex function must have its minimum where the derivative vanishes.

## The Hermite–Hadamard inequality

Convex functions enjoy a lovely integral inequality: if $f$ is convex on $[a,b]$, then

$$f\!\left(\frac{a+b}{2}\right)\le\frac1{b-a}\int_a^b f(x)\,dx\le\frac{f(a)+f(b)}2.$$

The value at the midpoint $\le$ the average value $\le$ the average of the endpoint values. It ties convexity, integration and Jensen's inequality together; it is the subject of homework HW6:Q7.

## Inflection points

A point where convexity changes is an **inflection point**. If $f''$ changes sign at $c$, then $c$ is an inflection point (e.g. $x^3$ at $0$). Note that $f''(c)=0$ is only a candidate: a sign change must be confirmed (see [curve sketching](curve-sketching.md)).

!!! note "Lecture reference"
    L12 §2.6.3: definition and geometry of convexity (p23–25), Prop 1.2.11 (p31), three-point slope characterisation (p39–44), Prop 1.2.12 (p57); L13 §2.6.4 inflection points (p3). Homework: HW6:Q7 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW6:Q7

##### Question 7（附加）— Hermite–Hadamard 不等式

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
