# Properties of improper integrals

> Theme: Improper Integrals · Definitions and criteria

## Properties of convergent improper integrals

**Proposition (Prop 2.6.3)** Suppose $\int_a^\infty f$ converges. Then:

- (a) convergence does not depend on the lower limit: $\int_a^\infty f=\int_a^c f+\int_c^\infty f$;
- (b) the tail tends to zero: $\int_c^\infty f\to0$ ($c\to\infty$);
- (c) **Cauchy criterion**: $\forall\varepsilon>0\ \exists M$ such that $b_1,b_2>M\Rightarrow\left|\int_{b_1}^{b_2}f\right|<\varepsilon$;
- (d) absolute convergence implies convergence, and $\left|\int_a^\infty f\right|\le\int_a^\infty|f|$;
- (e) linearity.

Here (c) is the main tool for deciding convergence: it replaces "the limit exists" by "tail integrals are arbitrarily small", without needing the limit value.

## Absolute and conditional convergence

- $\int|f|$ converges $\Rightarrow$ $\int f$ converges; then $\int f$ is **absolutely convergent**;
- $\int f$ converges but $\int|f|$ diverges: **conditionally convergent**.

For example $\int_1^\infty\frac{\sin x}{x}dx$ is conditionally convergent (see [Dirichlet's test](dirichlet-abel.md)), whereas $\int_1^\infty\frac{|\sin x|}{x}dx$ diverges.

## Several misconceptions to clear up

Examples 2.6.5–2.6.8 in the lecture clarify:

- $f\to0$ does **not** imply $\int f$ converges (e.g. $f=1/x$); convergence does **not** imply $\int f^2$ converges, nor conversely (explicit constructions needed);
- if $\lim_{x\to\infty}f(x)=A$ exists and $\int f$ converges, then $A=0$ (Ex 2.6.7) — otherwise $f$ stays away from $0$ eventually and the integral diverges. The $C^1$ version: if $\int f$ and $\int f'$ both converge, then $A=\lim f=0$ (use FTC: $f(b)-f(a)=\int_a^b f'$, so $\lim f$ exists; then the previous conclusion gives $0$).

## Cauchy–Schwarz and operations

Example 2.6.9 in the lecture extends C–S from bounded intervals to infinite ones:

$$\left|\int_a^\infty fg\right|\le\left(\int_a^\infty f^2\right)^{1/2}\left(\int_a^\infty g^2\right)^{1/2},$$

and there is a triangle inequality. These in turn yield $\ell^2$ inequalities for sequences (embedding sequences as step functions).

Examples 2.6.10, 2.6.11 show that improper integrals also support **substitution** ($g$ strictly increasing, $g(t)\to\infty$: $\int_a^\infty f=\int_\alpha^\omega f(g)g'$) and **integration by parts** (with a convergent boundary term), in the same form as on bounded intervals; one only needs to verify that the limits exist.

!!! note "Lecture reference"
    L39 §6.1.3: Prop 2.6.3 (p3–8), absolute/conditional convergence (p18), Ex 2.6.5–2.6.8 (p19–24), C–S (p25–28), substitution and integration by parts (p29–31). Homework: HW10:Q7/Q10, HW11:Q9 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW10:Q7

##### Q7

$g$ 连续于 $[0,\infty)$，$g(x)\to L$。对 $R>0$：

$$\int_0^R\big(g(x)-g(x+h)\big)dx = \int_0^R g - \int_h^{R+h} g = \int_0^h g\; -\; \underbrace{\int_R^{R+h} g}_{\text{尾部}}$$

**尾部趋于 $hL$**：给 $\varepsilon>0$，取 $R_0$ 使 $x\ge R_0$ 时 $\vert g(x)-L\vert<\varepsilon$。$R\ge R_0$ 时

$$\Big\vert\int_R^{R+h} g\,dx - hL\Big\vert \le \int_R^{R+h}\vert g(x)-L\vert\,dx \le h\varepsilon$$

所以 $\int_R^{R+h}g \to hL$，从而

$$\int_0^\infty\big(g(x)-g(x+h)\big)dx = \lim_{R\to\infty}\Big(\int_0^h g - \int_R^{R+h}g\Big) = \int_0^h g\,dx - hL\qquad\blacksquare$$

**收敛性自动成立**：部分积分收敛到上式，无需额外论证——这正是这道题漂亮的地方：被积函数虽然不绝对可积（$g$ 不趋于 0），差分却把尾部抵消了。

---

### HW10:Q10

##### Q10

$a>-1$。**证** $\displaystyle\int_0^\infty\frac{dx}{x^4+2ax^2+1} = \frac{\pi}{2\sqrt{2(a+1)}}$。

**收敛性**：分母 $\ge x^4 - 2\vert a\vert x^2 + 1 \sim x^4$（$x\to\infty$），被 $\frac{2}{x^4}$ 控制（$x$ 大时）；$x\to0^+$ 分母 $\to1$ 无奇点。收敛（$p$-判据）。

**倒数代换**：$x = \frac1u$，

$$I = \int_0^\infty\frac{u^2}{u^4+2au^2+1}\,du$$

相加：

$$2I = \int_0^\infty\frac{1+x^2}{x^4+2ax^2+1}\,dx$$

**关键化简**：分子分母同除 $x^2$，令 $t = x-\frac1x$（$dt = (1+\frac{1}{x^2})dx$，即 $\frac{1+x^2}{x^2}dx = dt$）：

$$\frac{(1+x^2)/x^2}{(x^4+2ax^2+1)/x^2}\,dx = \frac{dt}{(x-\frac1x)^2+2a+2} = \frac{dt}{t^2+2(a+1)}$$

$x: 0\to\infty$ 时 $t: -\infty\to\infty$（单调递增，值域全 $\mathbb R$）。**要求 $a+1>0$**（即 $a>-1$，正是题目条件——保证分母 $t^2+2(a+1)$ 无实零点）：

$$2I = \int_{-\infty}^{\infty}\frac{dt}{t^2+2(a+1)} = \frac{1}{\sqrt{2(a+1)}}\Big[\arctan\frac{t}{\sqrt{2(a+1)}}\Big]_{-\infty}^{\infty} = \frac{\pi}{\sqrt{2(a+1)}}$$

$$\boxed{I = \frac{\pi}{2\sqrt{2(a+1)}}}$$

**验证锚点**：$a=0$ 给 $\int_0^\infty\frac{dx}{x^4+1} = \frac{\pi}{2\sqrt2}$（经典值）；$a=1$ 给 $\int_0^\infty\frac{dx}{(x^2+1)^2} = \frac\pi4$ ✓。

---

### HW11:Q9

##### Q9

**$t>0$ 时收敛：** $\int_1^\infty f=I$ 收敛 $\Rightarrow$ $F(x)=\int_1^xf$ 在 $[1,\infty)$ 有界；$g(x)=e^{-tx}$ 单调下降趋于 0。由 **Abel/Dirichlet 判别**（Thm 2.6.10 / 2.6.9，L42）$\int_1^\infty e^{-tx}f(x)dx$ 收敛。

**$I(t)\to I$：** 给定 $\varepsilon>0$。由 $I$ 收敛的 Cauchy 准则，$\exists A>1$ 使对一切 $B>A$

$$\Big|\int_A^B f\Big|<\varepsilon\quad\Longrightarrow\quad \Big|\int_A^\infty f\Big|\le\varepsilon.$$

拆分：

$$I(t)-I=\underbrace{\int_1^A(e^{-tx}-1)f(x)dx}_{J_1(t)}+\underbrace{\int_A^\infty e^{-tx}f(x)dx}_{J_2(t)}-\underbrace{\int_A^\infty f(x)dx}_{J_3}.$$

- $J_1(t)$：在紧区间 $[1,A]$ 上 $e^{-tx}\to1$ 一致，$f$ 有界（连续），故 $J_1(t)\to0$。
- $J_2(t)$：记 $F_A(x)=\int_A^xf$，则 $|F_A(x)|\le\varepsilon$；用 Dirichlet 证明中的 Bonnet 估计（L42 p10–12），对任意 $B>A$：

$$\Big|\int_A^Be^{-tx}f(x)dx\Big|\le 2\,e^{-tA}\sup_{[A,B]}|F_A|\le2\varepsilon,$$

故 $|J_2(t)|\le2\varepsilon$。
- $|J_3|\le\varepsilon$。

于是 $\limsup_{t\to0^+}|I(t)-I|\le3\varepsilon$，$\varepsilon$  arbitrary $\Rightarrow$ $\boxed{\lim_{t\to0^+}I(t)=I}$。

---
