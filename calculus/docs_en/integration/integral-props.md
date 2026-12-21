# Properties and inequalities of definite integrals

> Theme: Integration · Properties of the definite integral and the Fundamental Theorem

## Operational properties of the definite integral

**Theorem (Thm 2.1.9)** The definite integral is linear in the function and additive in the interval:

$$\int_a^b(\alpha f+\beta g)=\alpha\int_a^b f+\beta\int_a^b g,\qquad \int_a^b f=\int_a^c f+\int_c^b f.$$

There is also order preservation: $f\le g\Rightarrow\int_a^b f\le\int_a^b g$; and $\left|\int_a^b f\right|\le\int_a^b|f|$.

The second identity (additivity in the interval) also holds when $c$ lies outside $[a,b]$ (with the oriented convention $\int_a^b=-\int_b^a$).

## The Cauchy–Schwarz inequality

Exercise 2.1.13 in the lecture: for integrable $f,g$ on $[a,b]$,

$$\left(\int_a^b fg\right)^2\le\left(\int_a^b f^2\right)\left(\int_a^b g^2\right).$$

The proof is completely analogous to finite-dimensional C–S: view $\int$ as a "continuous sum" and use that the discriminant of the quadratic $\int(\lambda f+g)^2\ge0$ is $\le0$. This inequality reappears in the [improper-integral version](../improper/improper-props.md) and in Fourier analysis.

## The mean value theorem for integrals

Define the average value $\mathrm{av}(f)=\frac1{b-a}\int_a^b f(x)\,dx$.

**Theorem (Thm 2.1.10, mean value theorem for integrals)** If $f$ is continuous on $[a,b]$, then there exists $\xi\in[a,b]$ such that

$$\int_a^b f(x)\,dx=f(\xi)(b-a),\quad\text{that is,}\quad f(\xi)=\mathrm{av}(f).$$

Geometrically: there is a height $f(\xi)$ such that the rectangle of width $b-a$ and height $f(\xi)$ has area exactly equal to the area under the curve. The proof uses EVT + IVT: $m(b-a)\le\int f\le M(b-a)$, so $\mathrm{av}(f)\in[m,M]$, and IVT attains the value.

Note that the theorem only requires $f$ continuous, and $\xi$ need not be unique. If one pairs $f$ with a non-sign-changing $g$, there is also the **second mean value formula** (see [the second mean value formula](../integral-tech/second-mvt.md)).

## An example on limits

Example 2.1.18 in the lecture uses the mean value theorem for integrals to handle limits of the form $\lim_{n\to\infty}\int_0^1\frac{x^n}{1+x}dx$: write the integral as $f(\xi_n)\cdot1$, then analyse $\xi_n$ or estimate directly. Such problems can also be treated by [dominated-type estimates](ftc.md).

!!! note "Lecture reference"
    L17 §1.3: Thm 2.1.9 (p5), C–S (p13–14), average value (p15), Thm 2.1.10 with figure and proof (p16–19). Homework: HW6:Q3, HW7:Q7/Q11, HW8:Q9 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW6:Q3

##### Question 3 — 不等式证明

**(a)** 核心恒等式：对 $x \in [0, 1]$，

$$(1+x^3)(1-x^3) = 1-x^6 \le 1 \;\Rightarrow\; \frac{1}{1+x^3} \ge 1-x^3$$

$$(1+x^3)(1-x^3+x^6) = 1+x^9 \ge 1 \;\Rightarrow\; \frac{1}{1+x^3} \le 1-x^3+x^6$$

乘 x 后在 [0,1] 积分（$x > 0$ 时严格，因为 $1-x^{6}<1$、$1+x^{9}>1$）：

$$\int_0^1 (x-x^4)dx = \frac12-\frac15 = \frac{3}{10} \;<\; \int_0^1 \frac{x}{1+x^3}dx \;<\; \frac12-\frac15+\frac18 = \frac{17}{40}$$

实际值 $\approx 0.3736$，确实夹在中间。

**(b)** 由 MVT：对 $x \in (0, \tfrac{1}{2}]$，$\mid f(x)\mid = \mid f(x) - f(0)\mid \le Mx$；对 $x \in [\tfrac{1}{2}, 1)$，$\mid f(x)\mid = \mid f(1) - f(x)\mid \cdots$ 即 $\mid f(x)\mid \le M(1 - x)$。合并为 $\mid f(x)\mid \le M\cdot \min(x, 1 - x)$，于是

$$\Big \vert\int_0^1 f\Big \vert \le \int_0^1 \vert f \vert \le M\Big(\int_0^{1/2} x\,dx + \int_{1/2}^1 (1-x)dx\Big) = M\Big(\frac18+\frac18\Big) = \frac{M}{4}$$

### HW7:Q7

#### Question 7

设 $f: [0, 1] \to [0, 1]$ 连续可导，$f(0) = 0$、$f(1) = 1$、$f' > 0$，$g = f^{-1}$（于是 $g: [0, 1]\to [0, 1]$，$g(0) = 0$、$g(1) = 1$，且 $g' = 1/f'(g) > 0$，见 Thm 2.3.2）。

##### (a) $\int_{0}^{1}f + \int_{0}^{1}g = 1$

在 $\int_{0}^{1} g(x)dx$ 中作换元 $x = f(t)$（Thm 2.1.15，g 单调保证合法），$t: 0 \to 1$，$dx = f'(t)dt$：

$$\int_0^1 g(x)dx = \int_0^1 g(f(t))f'(t)dt = \int_0^1 t f'(t)dt$$

分部积分：

$$= \big[tf(t)\big]_0^1 - \int_0^1 f(t)dt = 1 - \int_0^1 f(t)dt$$

故两积分之和为 1。∎

（几何解释：曲线 $y = f(x)$ 下方面积 + 左方面积 = 单位正方形面积。）

##### (b) $\int_{0}^{1}(f - x)^{2} = \int_{0}^{1}(g - x)^{2}$

**左边**：

$$L = \int_0^1 f^2 - 2\int_0^1 xf(x)dx + \frac13$$

**右边**逐项换成 f：

① 换元 $x = f(t)$：$\int_{0}^{1} g(x)^{2}dx = \int_{0}^{1} t^{2}f'(t)dt$，再分部

$$= \big[t^2f(t)\big]_0^1 - 2\int_0^1 tf(t)dt = 1 - 2\int_0^1 tf(t)dt$$

$② \int_{0}^{1} xg(x)dx = \int_{0}^{1} f(t)\cdot t\cdot f'(t)dt = (1/2)\int_{0}^{1} t\cdot (f^{2})' dt$，分部

$$= \frac12\Big(\big[tf^2\big]_0^1 - \int_0^1 f^2dt\Big) = \frac12\Big(1 - \int_0^1 f^2dt\Big)$$

于是

$$R = \Big(1 - 2\int_0^1 tf\Big) - 2\cdot\frac12\Big(1 - \int_0^1 f^2\Big) + \frac13 = \int_0^1 f^2 - 2\int_0^1 tf + \frac13 = L$$

∎

（自查：取 $f(x) = x^{2}$、$g = \sqrt{x}$，两边都等于 1/30。）

---

### HW7:Q11

#### Question 11（Extra）

设 $f \in C^{1}[0, \pi]$，$f(0) = f(\pi) = 0$。证明 $\int_{0}^\pi f^{2} \le \int_{0}^\pi (f')^{2}$。

**关键构造**：考虑

$$0 \le \int_0^{\pi}\big(f'(x) - f(x)\cot x\big)^2dx = \int (f')^2 - 2\int ff'\cot x + \int f^2\cot^2x$$

**先说明可积性**：在 $x \to 0^{+}$ 时 $f(x)/x \to f'(0)$、$x \cot x \to 1$，故 $f(x)\cot x \to f'(0)$ 有界；$x \to \pi^{-}$ 同理（$f(x)/(\pi - x) \to f'(\pi)$）。所以被积函数在两端连续延拓，积分有限。

**中间项分部积分**（$u = f^{2}$，$d(\cot x) = -\csc^{2}x dx$）：

$$\int_0^{\pi}ff'\cot x\,dx = \frac12\int_0^{\pi}(f^2)'\cot x\,dx = \frac12\Big(\big[f^2\cot x\big]_0^{\pi} + \int_0^{\pi}f^2\csc^2x\,dx\Big)$$

边界项为 0（$f(0) = f(\pi) = 0$，而 $f^{2}\cot x$ 有界）。所以

$$\int_0^{\pi}ff'\cot x\,dx = \frac12\int_0^{\pi}f^2\csc^2x\,dx$$

代回并用 $\csc^{2}x - \cot^{2}x = 1$：

$$\int\big(f'-f\cot x\big)^2 = \int (f')^2 - \int f^2\csc^2x + \int f^2\cot^2x = \int (f')^2 - \int f^2 \ge 0$$

$$\boxed{\int_0^{\pi}f^2\,dx \le \int_0^{\pi}(f')^2dx}$$

**取等条件**：等号 $\Longleftrightarrow \int (f'-f \cot x)^{2} = 0 \Longleftrightarrow f'(x) = f(x)\cot x$（连续性保证被积函数恒为 0）。等价于

$$\Big(\frac{f}{\sin x}\Big)' = \frac{f'\sin x - f\cos x}{\sin^2x} = \frac{f'-f\cot x}{\sin x} = 0 \text{ 于 } (0,\pi)$$

故 $f/\sin x \equiv C$，即 **$f(x) = C \sin x$**。直接验证：$\int C^{2}\sin^{2} = C^{2}\pi/2 = \int C^{2}\cos^{2}$，确实取等。

**结论**：不等式成立，取等当且仅当 $f(x) = C \sin x$（$C \in \mathbb{R}$）。∎

（这是 Wirtinger 不等式的 $n = 1$ 情形。）

##### 另解：代换 f = g·sin x（更顺眼，等价于上面的配方）

令 $g = f/\sin x$（端点补定义 $g(0) = f'(0)$、$g(\pi) = -f'(\pi)$；$f \in C^{1}$ 保证 g 在 $[0, \pi]$ 连续）。则 $f' = g' \sin + g \cos$，且

$$f' - f\cot x = g'\sin x$$

（所以两个方法是同一个恒等式。）直接算：

$$\int_0^\pi (f')^2 = \int (g'\sin + g\cos)^2 = \int (g')^2\sin^2 + 2\int gg'\sin\cos + \int g^2\cos^2$$

中间项分部积分（$2gg' = (g^{2})'$，边界 $g^{2}\sin\cdot \cos \to 0$）：

$$2\int_0^\pi gg'\sin\cos\,dx = -\int_0^\pi g^2\cos 2x\,dx$$

代回，用 $\cos^{2} - \cos 2x = \sin^{2}$：

$$\int_0^\pi (f')^2 = \int_0^\pi \sin^2x\,(g')^2\,dx + \int_0^\pi f^2\,dx \;\ge\; \int_0^\pi f^2\,dx$$

取等 $\Longleftrightarrow g' \equiv 0 \Longleftrightarrow f = C \sin x$。∎

##### 为什么纯正的 Cauchy–Schwarz 拿不到最优常数

由 $\int_{0}^\pi f' = 0$ 可写 $f(x) = \int_{0}^\pi K(x, t)f'(t)dt$，$K = 1 - x/\pi$（$t \le x$）、$- x/\pi$（$t > x$）。逐点用 C–S：$f(x)^{2} \le (x(\pi - x)/\pi)\cdot \int f'^{2}$，积分得 $\int f^{2} \le (\pi^{2}/6)\int f'^{2} \approx 1.64\cdot \int f'^{2}$——真命题但不是要证的。朴素版 $f(x)^{2} \le x\int_{0}^{x}(f')^{2}$ 更差（$\pi^{2}/2$）。C–S 的取等条件（$f'$ 与核成比例）与 sin x 不匹配，原理上压不到常数 1；必须用上面的配平/代换（即"证柯西的手法"本身，L17 p13–14）。

---

### HW8:Q9

#### Question 9（附加）

设 $f: [0,1]\to[-1,1]$ 可积，$\int_0^1 f = 0$。要证

$$\Big\vert\int_0^1 \frac{f(x)}{1+x^2}dx\Big\vert \le 2\arctan\frac12 - \frac\pi4$$

**常数技巧**：由 $\int_0^1 f = 0$，对任意常数 $c$ 有 $\int_0^1 f(x)\cdot c\,dx = 0$，故

$$\int_0^1 \frac{f(x)}{1+x^2}dx = \int_0^1 f(x)\Big(\frac{1}{1+x^2} - c\Big)dx$$

**取 $c = \dfrac{1}{1+(1/2)^2} = \dfrac45$**（即 $g(x) = \frac{1}{1+x^2}$ 在区间中点 $x = 1/2$ 的值——这让 $g - c$ 恰在 $x = 1/2$ 变号，使 $\int\vert g - c\vert$ 最小）。记 $g(x) = \frac{1}{1+x^2} - \frac45$。$g$ 在 $[0,1]$ 上严格递减（$g'(x) = -\frac{2x}{(1+x^2)^2} < 0$，$x > 0$），$g(1/2) = 0$，故 $g \ge 0$ 于 $[0,1/2]$、$g \le 0$ 于 $[1/2,1]$。于是

$$\int_0^1\vert g\vert = \int_0^{1/2}\Big(\frac{1}{1+x^2}-\frac45\Big)dx + \int_{1/2}^1\Big(\frac45 - \frac{1}{1+x^2}\Big)dx$$

$$= \Big[\arctan x - \frac{4x}{5}\Big]_0^{1/2} - \Big[\arctan x - \frac{4x}{5}\Big]_{1/2}^1 = 2\arctan\frac12 - \frac25 - \frac\pi4 + \frac45 = 2\arctan\frac12 - \frac\pi4$$

**收尾**（用 $\vert f\vert \le 1$）：

$$\Big\vert\int_0^1 f\,g\Big\vert \le \int_0^1 \vert f\vert\,\vert g\vert \le \int_0^1 \vert g\vert = 2\arctan\frac12 - \frac\pi4 \qquad\blacksquare$$

**化简**（可写可不写）：$\tan\big(2\arctan\frac12\big) = \frac{2\cdot\frac12}{1-\frac14} = \frac43$，故

$$\tan\Big(2\arctan\frac12 - \frac\pi4\Big) = \frac{\frac43 - 1}{1 + \frac43} = \frac17 \;\Longrightarrow\; 2\arctan\frac12 - \frac\pi4 = \arctan\frac17 \approx 0.1419$$

**备注**：如果没有 $\int f = 0$，只能得 $\vert\int f g\vert \le \int\vert g\vert$（更大）；减常数 $c$ 这一步把 $g$ 的"直流分量"去掉，是本题的核心。$c$ 取中点值时 $\int\vert g - c\vert$ 达到最小（对递减的 $g$，$\int\vert g-c\vert$ 在 $c$ 等于中位数即 $g(1/2)$ 时最小）。

---
