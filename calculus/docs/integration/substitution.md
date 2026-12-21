# 换元积分法

> 主题：积分学基础 · 积分方法

## 换元积分法

换元是链式法则的逆用。若 $g$ 可导，则 $(f\circ g)'=(f'\circ g)g'$，积分形式为：

**定理（Thm 2.1.14，不定积分换元）** 若 $F$ 是 $f$ 的原函数，则

$$\int f(g(x))\,g'(x)\,dx=F(g(x))+C.$$

**定理（Thm 2.1.15，定积分换元）** 若 $g'$ 连续、$f$ 在 $g$ 的值域上连续，则

$$\int_a^b f(g(x))\,g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du.$$

## 如何使用

看到被积函数能写成"$f(g(x))\cdot g'(x)$"的乘积形式，就令 $u=g(x)$、$du=g'(x)dx$，化为 $\int f(u)du$。

例如 $\int 2x\cos(x^2)dx$：令 $u=x^2$、$du=2x\,dx$，得 $\int\cos u\,du=\sin u+C=\sin(x^2)+C$。

换元的关键又是"识别 $g'$ 在乘积里"。定积分换元要**同步改积分限**：$x=a\to u=g(a)$，$x=b\to u=g(b)$。

## 对称性与应用

讲义 Exercise 2.1.30 用换元证对称积分公式：

$$\int_0^{\pi/2}f(\sin x)dx=\int_0^{\pi/2}f(\cos x)dx\quad(\text{令 }u=\tfrac\pi2-x).$$

还有 $\int_{-a}^a f(x)dx$ 对奇函数 $=0$、对偶函数 $=2\int_0^a f$——这些对称技巧在 [定积分应用](area-volume.md) 和作业里反复使用。

Example 2.1.29 用换元处理 $\int_0^1\frac{\sin x}{x}dx$（被积函数在 0 无定义但可补连续）的收敛性问题。

!!! note "讲义对应"
    L19 §1.5：Thm 2.1.14（p4）、Thm 2.1.15（p10）、对称性（p17）、例（p7–19）。作业见下方 HW6:Q1/Q6。

## 例题与习题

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


