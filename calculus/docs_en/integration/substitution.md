# Integration by substitution

> Theme: Integration · Techniques of integration

## Integration by substitution

Substitution is the chain rule in reverse. If $g$ is differentiable, $(f\circ g)'=(f'\circ g)g'$, which in integral form reads:

**Theorem (Thm 2.1.14, substitution for indefinite integrals)** If $F$ is an antiderivative of $f$, then

$$\int f(g(x))\,g'(x)\,dx=F(g(x))+C.$$

**Theorem (Thm 2.1.15, substitution for definite integrals)** If $g'$ is continuous and $f$ is continuous on the range of $g$, then

$$\int_a^b f(g(x))\,g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du.$$

## How to use it

When the integrand can be written as a product "$f(g(x))\cdot g'(x)$", set $u=g(x)$, $du=g'(x)dx$, and reduce to $\int f(u)du$.

For example $\int 2x\cos(x^2)dx$: set $u=x^2$, $du=2x\,dx$, giving $\int\cos u\,du=\sin u+C=\sin(x^2)+C$.

Again the key is "recognising $g'$ inside the product". For a definite integral, **change the limits simultaneously**: $x=a\to u=g(a)$, $x=b\to u=g(b)$.

## Symmetry and applications

Exercise 2.1.30 in the lecture uses substitution to prove symmetry identities:

$$\int_0^{\pi/2}f(\sin x)dx=\int_0^{\pi/2}f(\cos x)dx\quad(\text{let }u=\tfrac\pi2-x).$$

Also $\int_{-a}^a f(x)dx=0$ for odd $f$, and $=2\int_0^a f$ for even $f$ — these symmetry tricks are used repeatedly in [applications of the definite integral](area-volume.md) and in homework.

Example 2.1.29 uses substitution to discuss the convergence of $\int_0^1\frac{\sin x}{x}dx$ (the integrand is undefined at $0$ but extends continuously).

!!! note "Lecture reference"
    L19 §1.5: Thm 2.1.14 (p4), Thm 2.1.15 (p10), symmetry (p17), examples (p7–19). Homework: HW6:Q1/Q6 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW6:Q1

##### Question 1 — 定积分

**(a)** 分子恰是分母的导数：$d(x^{3}+2x+2) = (3x^{2}+2)dx$。

$$\int_0^1 \frac{3x^2+2}{x^3+2x+2}dx = \ln(x^3+2x+2)\Big \vert_0^1 = \ln\frac{5}{2}$$

**(b)** 拆成两项：

$$\int_0^1 \frac{1-x}{1+x^2}dx = \arctan x\Big \vert_0^1 - \frac12\ln(1+x^2)\Big \vert_0^1 = \frac{\pi}{4} - \frac{\ln 2}{2}$$

**(c)** 令 $u = e^{x}$（$du = e^{x}dx$，限 $1\to 2$）：

$$\int_1^2 \frac{du}{1+u^2} = \arctan 2 - \frac{\pi}{4}$$

**(d)** 令 $u = 2+\cos x$（$du = -\sin x dx$）：

$$-\ln(2+\cos x)\Big \vert_0^{\pi/2} = -\ln 2 + \ln 3 = \ln\frac{3}{2}$$

**(e)** 令 $t = x^{2}$（$dt = 2x dx$，限 $0\to 1$）：

$$\frac12\int_0^1 (1-t)^3 dt = \frac12\cdot\frac14 = \frac18$$

（或令 $u = 1 - x^{2}$，$du = -2x dx$，限 $1\to 0$：$\int_1^0 u^3\cdot(-\frac{du}{2}) = \frac12\int_0^1 u^3 du = \frac18$，结果相同。）

**(f)** 令 $t = \sqrt{x}$（$x = t^{2}$，$dx = 2t dt$，限 $0\to 1$）：

$$\int_0^1 \frac{2t^2}{1+t}dt = 2\int_0^1 \Big(t - 1 + \frac{1}{1+t}\Big)dt = 2\Big(\frac12 - 1 + \ln 2\Big) = 2\ln 2 - 1$$

### HW6:Q6

##### Question 6 — 两个积分

**(a)** 关键恒等式（在 $\sin x \ne 0$ 处，对 x 逐次用 $\cos A - \cos B = 2\sin((A+B)/2)\sin((A - B)/2)$）：

$$1-\cos 2nx = \sum_{k=1}^n\big[\cos 2(k-1)x - \cos 2kx\big] = 2\sin x\sum_{k=1}^n \sin(2k-1)x$$

两端除以 2 sin x 得

$$\frac{\sin^2 nx}{\sin x} = \sum_{k=1}^n \sin(2k-1)x$$

（$x\to 0, \pi$ 时左端 $\to 0$，右端也 $\to 0$，恒等式按连续性延拓到 $[0, \pi]$。）于是

$$I_n = \sum_{k=1}^n \int_0^\pi \sin(2k-1)x\,dx = \sum_{k=1}^n \frac{1-\cos(2k-1)\pi}{2k-1} = \sum_{k=1}^n \frac{2}{2k-1}$$

$$\boxed{I_n = 2\Big(1+\frac13+\frac15+\cdots+\frac{1}{2n-1}\Big)}$$

验证：$n = 1$ 得 2（$= \int \sin x dx ✓$），$n = 2$ 得 8/3 ✓，$n = 3$ 得 $46/15 \approx 3.0667 ✓$。

**(b)** 对称性：被积函数的分母在 $x \leftrightarrow \pi/2 - x$ 下不变（$\sin\leftrightarrow \cos$），故

$$J = \int_0^{\pi/2}\frac{\frac{\pi}{2}-x}{\sin^4x+\cos^4x}dx \;\Rightarrow\; 2J = \frac{\pi}{2}\int_0^{\pi/2}\frac{dx}{\sin^4x+\cos^4x}$$

记 $K = \int_{0}^{\pi/2} dx/(\sin^{4}+\cos^{4})$。由 $\sin^{4}+\cos^{4} = 1 - \tfrac{1}{2}\sin^{2}2x$，令 $u = 2x$ 再用对称性：

$$K = \frac12\int_0^\pi \frac{du}{1-\frac12\sin^2 u} = \int_0^{\pi/2}\frac{du}{1-\frac12\sin^2 u} = \int_0^{\pi/2}\frac{2\sec^2 u}{2+\tan^2 u}du$$

令 $v = \tan u$（$0\to \infty$）：

$$K = \int_0^\infty \frac{2\,dv}{v^2+2} = \sqrt2\arctan\frac{v}{\sqrt2}\Big \vert_0^\infty = \frac{\pi}{\sqrt2}$$

所以

$$\boxed{J = \frac{\pi}{4}\cdot\frac{\pi}{\sqrt2} = \frac{\pi^2\sqrt2}{8} \approx 1.7447}$$


