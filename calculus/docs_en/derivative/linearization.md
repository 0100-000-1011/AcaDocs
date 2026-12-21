# Linearization and differentials

> Theme: Derivatives and Differentials · Differentials, linearization and infinitesimals

## Linearization: approximating a function by its tangent

The essence of differentiability is local linearizability. Near $a$,

$$f(x)\approx f(a)+f'(a)(x-a),$$

whose right-hand side is the tangent line, called the **linearization** $L(x)$ of $f$ at $a$. When $x$ is very close to $a$ the curve and the tangent almost coincide: the idea of "replacing a curve by a straight line".

For example, near $x=0$, $\sqrt{1+x}\approx1+\frac x2$, so $\sqrt{1.01}\approx1.005$ — a mental calculation.

The lecture explains in two ways that "the tangent is the limit of secants" (p15–22): first fix $a$ and let $x\to a$ so the secant slope tends to $f'(a)$; second, a geometric animation-style approximation. Both say the same thing: the derivative is the coefficient of the best local linear approximation.

## Differentials

Write the increment $\Delta x=x-a$ as the **differential** of the variable $dx=\Delta x$, and define the differential of the dependent variable by

$$dy=f'(a)\,dx.$$

Then linear approximation reads $\Delta y\approx dy$ (the increment of the function is approximately its differential). The difference is of higher order than $dx$:

$$\Delta y=f'(a)\Delta x+o(\Delta x)\quad(\Delta x\to0).$$

This gives the standard recipe for approximate computation: replace $\Delta y$ by $dy$. For example, with $f(x)=x^2$ and $f(10)=100$, we get $f(10.01)\approx100+2\cdot10\cdot0.01=100.2$, with error $o(0.01)$.

## Connection with infinitesimals

The symbol $o(\Delta x)$ is the language of [big O and little o](bigO-littleo.md). The differential $dy=f'(a)dx$ is the **principal linear part** of $\Delta y$ — the part that dominates the increment as $\Delta x\to0$. This viewpoint unifies derivatives, differentials and Taylor expansions: the first-order approximation is $f(a)+f'(a)(x-a)$, and second- and third-order approximations are Taylor polynomials.

!!! note "Lecture reference"
    L10 §2.3: linearization (p3–22), the differential $dy=f'(a)dx$ (p24–44), introduction of O/o notation (p45–57). Corresponds to the Thomas exercises on differentials and linearization (see HW4:Thomas below).

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW4:Thomas

#### HW4 · Thomas Textbook Exercises 参考答案（按题号）

对应 HW4 第 3 部分指定题号；题面均已从 `Extracts from Thomas Calculus/` 对应 PDF 核对。

---

##### §1.2.3 Differentials — Exercises 3.9

###### 3.9 #14(f)
$f(x) = \sqrt[3]{(1 - x/(2+x))^{2}}$

**化简是关键**：$1 - x/(2+x) = (2+x - x)/(2+x) = 2/(2+x) = (1 + x/2)^{-1}$，于是

  $f(x) = (1 + x/2)^{-2/3}$

用 $(1+u)^k \approx 1 + ku$，取 $u = x/2$、$k = -2/3$：

  **$f(x) \approx 1 - x/3$（$x \to 0$）**

###### 3.9 #38（圆锥侧面积的微分估计）
$S = \pi r\sqrt{r^{2} + h^{2}}$，h 固定，$r: r_{0} \to r_{0} + dr$。

  $dS = S'(r) dr = \pi[\sqrt{r^{2}+h^{2}} + r\cdot r/\sqrt{r^{2}+h^{2}}] dr =$ **$\pi\cdot (2r^{2} + h^{2})/\sqrt{r^{2} + h^{2}} \cdot dr$**

在 $r_{0}$ 处：$dS = \pi(2r_{0}^{2} + h^{2})/\sqrt{r_{0}^{2} + h^{2}} \cdot dr$。

###### 3.9 #56（线性化是"唯一"最佳线性逼近）
设 $g(x) = m(x - a) + c$，$E(x) = f(x) - g(x)$，条件：$E(a) = 0$ 且 $\lim_{x\to a} E(x)/(x - a) = 0$。

1. $E(a) = f(a) - c = 0 \Longrightarrow$ **$c = f(a)$**。
2. $E(x)/(x - a) = (f(x) - f(a))/(x - a) - m$。因 f 在 a 可导，$x\to a$ 时趋于 $f'(a) - m$；条件 2 说该极限为 0，故 **$m = f'(a)$**。

所以 $g(x) = f(a) + f'(a)(x - a) = L(x)$。∎

---

##### Chapter 3 Practice Exercises

###### #13（顺带）$s = \cos^{4}(1 - 2t)$
$ds/dt = 4\cos^{3}(1 - 2t)\cdot (-\sin(1 - 2t))\cdot (-2) =$ **$8\cos^{3}(1 - 2t)\cdot \sin(1 - 2t)$**

###### #14  $s = \cot^{3}(2/t)$
链式：$ds/dt = 3\cot^{2}(2/t) \cdot (-\csc^{2}(2/t)) \cdot d(2/t)/dt$，而 $d(2/t)/dt = -2/t^{2}$：

  **$ds/dt = (6/t^{2})\cdot \cot^{2}(2/t)\cdot \csc^{2}(2/t)$**

###### #36  $r = ((1 + \sin\theta)/(1 - \cos\theta))^{2}$
令 $u = (1+\sin\theta)/(1 - \cos\theta)$，$r = u^{2}$，$dr/d\theta = 2u\cdot u'$。

分子（商法则）：$\cos\theta(1 - \cos\theta) - (1+\sin\theta)\sin\theta = \cos\theta - \sin\theta - (\cos^{2}\theta+\sin^{2}\theta) =$ **$\cos\theta - \sin\theta - 1$**

  **$dr/d\theta = 2(1 + \sin\theta)(\cos\theta - \sin\theta - 1) / (1 - \cos\theta)^{3}$**

###### #40  $y = (3 + \cos^{3}3x)^{-1/3}$
$d(\cos^{3}3x)/dx = 3\cos^{2}(3x)\cdot (-\sin3x)\cdot 3 = -9\cos^{2}(3x)\sin(3x)$

  $y' = -(1/3)(3+\cos^{3}3x)^{-4/3}\cdot (-9\cos^{2}3x \sin3x) =$ **$3\cos^{2}(3x)\sin(3x) / (3 + \cos^{3}3x)^{4/3}$**

###### #118  $1/(1+\tan x) \approx 1 - x$ 是标准线性化
$f(x) = 1/(1+\tan x)$：$f(0) = 1$；$f'(x) = -\sec^{2}x/(1+\tan x)^{2}$，$f'(0) = -1$。

标准线性化 $L(x) = f(0) + f'(0)\cdot x =$ **$1 - x$**，与$"1/(1+x) \approx 1 - x$ 与 $\tan x \approx x$ 组合"的结果完全一致。∎

---

##### Chapter 3 Additional and Advanced Exercises

###### #4（微分方程的解）
$(a) y = \sin x$：$y'' = -\sin x \Longrightarrow y''+y = 0$；$y = \cos x$ 同理；线性组合 $y = a \cos x + b \sin x$ 由线性性也为 0。

(b) 把 x 换成 2x：$y = \sin 2x$ 时 $y'' = -4\sin 2x \Longrightarrow y''+4y = 0$；即 $y = a \cos 2x + b \sin 2x$。

**推广**：$y'' + \omega^{2}y = 0$ 的解为 $y = a \cos \omega x + b \sin \omega x$（把 sin x, cos x 换成 $\sin \omega x, \cos \omega x$）。

###### #20（偶函数的导数）
**偶函数的导数是奇函数。** 对 $f(-x) = f(x)$ 两边关于 x 求导（左边用链式）：$- f'(-x) = f'(x)$，即

  $f'(-x) = -f'(x) \Longrightarrow f'$ 是奇函数。

（同理：奇函数的导数是偶函数。）

###### #21（可导 $\times$ 连续 = 可导）
$(fg$ 在 $x_{0}$ 的差商$) = [f(x)g(x) - f(x_{0})g(x_{0})]/(x - x_{0}) = [f(x) - f(x_{0})]/(x - x_{0}) \cdot g(x)$　（用 $f(x_{0}) = 0$）

$x \to x_{0}$ 时第一个因子 $\to f'(x_{0})$（可导），第二个因子 $\to g(x_{0})$（连续），故

  **$(fg)'(x_{0}) = f'(x_{0})\cdot g(x_{0})$**。∎

例：$|x|$ 在 0 不可导，但 $x\cdot |x|$ 在 0 可导（取 $f = x, g = |x|$，导数 = 1·0 = 0）。

###### #24（函数方程 $\Longrightarrow f' = f$）
先求 f(0)：(ii) 取 $x = 0$ 得 $f(0) = 1 + 0\cdot g(0) =$ **1**。

对固定 x，用 (i) 与 (ii)：

  $[f(x+h) - f(x)]/h = f(x)\cdot [f(h) - 1]/h = f(x)\cdot [h\cdot g(h)]/h = f(x)\cdot g(h)$

$h \to 0$ 时 $g(h) \to 1$，故极限存在且

  **$f'(x) = f(x)\cdot 1 = f(x)$**，对一切 x。∎

---

##### Exercises 4.1（Extreme values）

###### #56  $y = \sqrt{3 + 2x - x^{2}}$
定义域：$3+2x - x^{2} \ge 0 \Longleftrightarrow (x - 3)(x+1) \le 0 \Longleftrightarrow$ **$[-1, 3]$**。配方 $y = \sqrt{4 - (x - 1)^{2}}$：圆心 (1,0)、半径 2 的**上半圆**。

- **绝对最大值 2，在 $x = 1$**（也是局部最大，圆顶）
- **绝对最小值 0，在 $x = -1$ 与 $x = 3$**（定义域端点）

###### #62  $y = x^{2}\sqrt{3 - x}$
定义域 $(-\infty, 3]$。求导（先通分）：

  $y' = 2x\sqrt{3 - x} - x^{2}/(2\sqrt{3 - x}) =$ **$x(12 - 5x) / (2\sqrt{3 - x})$**

临界点：$x = 0$、$x = 12/5$（$y' = 0$）；$x = 3$ 为定义域端点（$y'$ 在 3 不存在）。

| 点 | 值 | 结论 |
|---|---|---|
| $x = 0$ | 0 | 局部最小（$y'$ 由 $-$ 变 +） |
| $x = 12/5$ | $(144/25)\sqrt{3/5} =$ **$144\sqrt{15}/125 \approx 4.46$** | 局部最大，且为**绝对最大值** |
| $x = 3$（端点） | 0 | 绝对最小值（与 $x = 0$ 并列） |

**绝对最大 $144\sqrt{15}/125 @ x = 12/5$；绝对最小 $0 @ x = 0$ 和 $x = 3$。**

###### #68  $f(x) = |x^{3} - 9x| = |x|\cdot |x^{2} - 9|$
零点：$x = -3, 0, 3$。

- **$(a) f'(0)$ 不存在**：$|x| < 3$ 时 $|x^{2} - 9| = 9 - x^{2}$，$f = |x|\cdot (9 - x^{2})$，$x = 0$ 是 $|x|$ 的尖点——左导数 $- 9$、右导数 +9，不相等。
- **$(b) f'(3)$ 不存在**：3 附近 $x(x+3) \approx 18 > 0$，$f \approx 18|x - 3|$——左导数 $- 18$、右导数 +18，不相等。
- **$(c) f'(-3)$ 不存在**：$- 3$ 附近 $x(x - 3) \approx 18 > 0$，$f \approx 18|x+3|$——左导数 $- 18$、右导数 +18，不相等。
- **(d) 极值**：$f \ge 0$ 且在 $x = -3, 0, 3$ 处为 $0 \Longrightarrow$ **绝对最小值 0，在 $x = -3, 0, 3$**。
  - $(-3, 0)$ 内 $f = x^{3} - 9x$，$f' = 3x^{2} - 9$ 在 $x = -\sqrt{3}$ 为零：$f'$ 由 + 变 $- \Longrightarrow$ **局部最大 $6\sqrt{3} \approx 10.39 @ x = -\sqrt{3}$**
  - (0, 3) 内 $f = 9x - x^{3}$，同理 $\Longrightarrow$ **局部最大 $6\sqrt{3} @ x = \sqrt{3}$**
  - $x \to \pm \infty$ 时 $f \to \infty \Longrightarrow$ **无绝对最大值**

---

##### Exercises 4.2（Mean Value Theorem）

###### #16（f 有三个零点 $\Longrightarrow f''$ 有零点）
设 $x_{1} < x_{2} < x_{3}$ 是 f 在 [a,b] 内的三个零点。$f''$ 连续 $\Longrightarrow f, f'$ 连续、可导条件齐备。

1. 对 $[x_{1}, x_{2}]$、$[x_{2}, x_{3}]$ 用 **Rolle**：存在 $c_{1} \in (x_{1}, x_{2})$、$c_{2} \in (x_{2}, x_{3})$ 使 $f'(c_{1}) = f'(c_{2}) = 0$。
2. 对 $[c_{1}, c_{2}]$ 上的 $f'$ 再用 **Rolle**：存在 $d \in (c_{1}, c_{2}) \subset (a, b)$ 使 $f''(d) = 0$。∎

**推广**：若 f 在 [a,b] 上有 $n+1$ 个零点（且各阶导数所需条件满足），则 $f⁽^{n}⁾$ 在 (a,b) 内至少有一个零点。（每次求导用 Rolle 一次，零点数至少减 1。）

###### #56（算术平均）
MVT：存在 c 使 $f'(c) = [f(b) - f(a)]/(b - a) = (b^{2} - a^{2})/(b - a) = a+b$。
$f'(c) = 2c \Longrightarrow 2c = a+b \Longrightarrow$ **$c = (a+b)/2$**。∎

###### #66（$|f(w) - f(x)| \le |w - x| \Longrightarrow |f'| \le 1$）
固定 x，对任意 $w \ne x$：$|(f(w) - f(x))/(w - x)| \le 1$。令 $w \to x$，由 f 可导左端 $\to |f'(x)|$，而 |·| 连续保不等号：

  **$|f'(x)| \le 1$，即 $- 1 \le f'(x) \le 1$**，对一切 x。∎

###### #72（二次函数的 MVT 点唯一）
$f(x) = px^{2} + qx + r$（$p \ne 0$），[a,b]。

差商 $= [p(b^{2} - a^{2}) + q(b - a)]/(b - a) = p(a+b) + q$；$f'(c) = 2pc + q$。

MVT 结论要求 $2pc + q = p(a+b) + q \Longrightarrow$ **$c = (a+b)/2$**，唯一；且 $a < (a+b)/2 < b$，确在 (a,b) 内。∎

---

##### Exercises 4.5（Applied optimization）

###### #28（直线 x/a + y/b = 1 上离原点最近的点）
$y = b(1 - x/a)$，距离平方 $D(x) = x^{2} + b^{2}(1 - x/a)^{2}$（用距离平方代替距离，免去根号）。

$D'(x) = 2x - (2b^{2}/a)(1 - x/a) = 0 \Longrightarrow x(a^{2} + b^{2}) = ab^{2} \Longrightarrow$

  **$x = ab^{2}/(a^{2} + b^{2})$，$y = a^{2}b/(a^{2} + b^{2})$**

理由：$D \to \infty$（$x \to \pm \infty$），$D'' > 0$，唯一临界点即最小值。最短距离 $= |ab|/\sqrt{a^{2}+b^{2}}$（即原点到直线的垂线长，可作验算：该点正是垂足）。

验算 $a = b$：直线 $x+y = a$，最近点 $(a/2, a/2) ✓$。
