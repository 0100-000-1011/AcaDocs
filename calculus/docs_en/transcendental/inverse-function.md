# Inverse functions and their derivatives

> Theme: Transcendental Functions · Inverse functions, logarithms and exponentials

## Inverse functions

If $f: D\to E$ is a **bijection** (injective and onto $E$), there is an **inverse function** $f^{-1}:E\to D$ satisfying $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$. Graphically, $f^{-1}$ is the reflection of $f$ in the line $y=x$.

**Lemma (Lemma 2.3.1)** If $f$ is continuous and **strictly monotone** on an interval, then it is a bijection, and the inverse $f^{-1}$ exists, is continuous, strictly monotone (in the same direction as $f$).

"Strictly monotone $\Rightarrow$ injective" is obvious; continuity of the inverse follows from continuity and strict monotonicity of $f$ (the lecture proves it using the topology of intervals).

![Inverse function symmetric about y=x](../assets/figs/inverse-function.svg)

## The derivative of an inverse function

**Theorem (Thm 2.3.2)** If $f$ is differentiable at $a$ and $f'(a)\ne0$, then $f^{-1}$ is differentiable at $b=f(a)$, and

$$(f^{-1})'(b)=\frac1{f'(a)}=\frac1{f'\big(f^{-1}(b)\big)}.$$

**Geometric proof**: the tangent to $y=f(x)$ at $a$ has slope $f'(a)$; reflecting the graph reflects the tangent, whose slope becomes the reciprocal $1/f'(a)$.

**Analytic proof**: multiply $f^{-1}(y)-f^{-1}(b)$ by $\frac{f(x)-f(a)}{f(x)-f(a)}$ (with $x=f^{-1}(y)$) and take the limit.

## Application: derivatives of inverse trigonometric functions

From $y=\arcsin x$, i.e. $x=\sin y$ ($y\in(-\pi/2,\pi/2)$), the theorem gives

$$(\arcsin x)'=\frac1{\cos y}=\frac1{\sqrt{1-x^2}}$$

(positive root because $\cos y>0$ for $y\in(-\pi/2,\pi/2)$). See [inverse trigonometric functions](inverse-trig.md).

!!! note "Lecture reference"
    L22 §3.1: Lemma 2.3.1 (p9), Thm 2.3.2 (p23), Example 2.3.2 (p30). Homework: HW7:Q2 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW7:Q2

#### Question 2

设 $f(x) = x + \sin x$，$x \in \mathbb{R}$。

##### (a) f 单射且值域为 $\mathbb{R}$

**$f' \ge 0$**：$f'(x) = 1 + \cos x \ge 0$，且 $f'(x) = 0$ 只在 $x = (2k+1)\pi$（$k \in \mathbb{Z}$）处成立——这些是**孤立点**。

**严格增**：设 $a < b$，由 MVT 存在 $c \in (a, b)$ 使 $f(b) - f(a) = f'(c)(b - a) \ge 0$。若等号成立，则 $f(a) = f(b)$；因 f 单调不减，对任意 $x \in [a, b]$ 有 $f(a) \le f(x) \le f(b) = f(a)$，故 f 在 [a,b] 上是常数，从而 $f' \equiv 0$ 于 (a,b)——这与 $f'$ 的零点只有孤立点矛盾。故 $f(a) < f(b)$，f 严格增。

严格增 $\Longrightarrow$ 单射。

**值域 $= \mathbb{R}$**：由 $\sin x \ge - 1$ 与 $\sin x \le 1$，

$$f(x) \ge x - 1,\qquad f(x) \le x + 1$$

故 $\lim(x\to +\infty) f(x) = +\infty$、$\lim(x\to - \infty) f(x) = -\infty$。f 连续，对任意 $y \in \mathbb{R}$ 取 $x_{1}$ 使 $f(x_{1}) > y$、$x_{2}$ 使 $f(x_{2}) < y$，由 IVT 存在 x 使 $f(x) = y$。故 f 的像为整个 $\mathbb{R}$。∎

##### (b) $g = f^{-1}$ 的可导性与导数

$g: \mathbb{R} \to \mathbb{R}$ 存在、连续、严格增（$L22$ Lemma 2.3.1）。

**可导点**：在任一不含 $f'$ 零点的开区间上，Thm 2.3.2（L22 p23）给出 g 可导且

$$g'(y) = \frac{1}{f'(g(y))} = \frac{1}{1+\cos g(y)}$$

$f'(g(y)) \ne 0 \Longleftrightarrow g(y) \ne (2k+1)\pi \Longleftrightarrow y \ne f((2k+1)\pi) = (2k+1)\pi$。故 **g 在 $\mathbb{R} \setminus \{(2k+1)\pi : k \in \mathbb{Z} \}$ 上可导**，且上式成立。

**不可导点**：设 $y_{0} = (2k+1)\pi$，则 $g(y_{0}) = y_{0}$，$f'(y_{0}) = 0$。g 的差商可改写为 f 的差商的倒数（记 $y = f(t)$）：

$$\frac{g(y)-g(y_0)}{y-y_0} = \frac{t-y_0}{f(t)-f(y_0)} = \frac{1}{\dfrac{f(t)-f(y_0)}{t-y_0}} \longrightarrow +\infty$$

因为分母按导数定义趋于 $f'(y_{0}) = 0$，且 f 严格增保证分子分母同号。故 g 在 $y_{0}$ 处有**竖直切线**，导数不存在（不是有限数）。

**结论**：g 在 $\mathbb{R} \setminus \{(2k+1)\pi \}$ 上可导，$g'(y) = 1/(1 + \cos g(y))$；在 $y = (2k+1)\pi$ 处不可导。

---
