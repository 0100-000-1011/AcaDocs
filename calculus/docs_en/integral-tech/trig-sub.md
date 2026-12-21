# Trigonometric substitution

> Theme: Integration Techniques · Basics and trigonometric substitution

## The idea of trigonometric substitution

When the integrand contains $\sqrt{a^2-x^2}$, $\sqrt{x^2-a^2}$ or $\sqrt{a^2+x^2}$, trigonometric identities "remove the square root": let $x$ be a trigonometric function, the radical simplifies, and $dx$ brings a new trigonometric factor.

![Three trigonometric substitutions](../assets/figs/trig-sub.svg)

## The three standard substitutions

| Radical | Substitution | Simplified | Range |
|---|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin t$ | $=a\cos t$ | $\vert x\vert<a$, $t\in[-\pi/2,\pi/2]$ |
| $\sqrt{x^2-a^2}$ | $x=a\sec t$ | $=a\tan t$ | $\vert x\vert>a$ |
| $\sqrt{a^2+x^2}$ | $x=a\tan t$ | $=a\sec t$ | all $x$ |

For the third there is also the hyperbolic alternative $x=a\sinh t$ ($\sqrt{a^2+x^2}=a\cosh t$), sometimes cleaner (see [hyperbolic functions](../transcendental/hyperbolic.md)).

## Worked examples

Example 2.5.5 in the lecture gives complete derivations of the three major integrals:

- $\displaystyle\int\sqrt{a^2-x^2}\,dx=\frac{a^2}{2}\arcsin\frac xa+\frac x2\sqrt{a^2-x^2}+C$ ($x=a\sin t$, giving $\frac{a^2}{2}\int(1+\cos2t)dt$);
- $\displaystyle\int\sqrt{x^2-a^2}\,dx=\frac x2\sqrt{x^2-a^2}-\frac{a^2}{2}\ln\left|x+\sqrt{x^2-a^2}\right|+C$ ($x=a\sec t$, needing integration by parts for $\sec^3t$);
- $\displaystyle\int\sqrt{a^2+x^2}\,dx$ via $x=a\sinh t$ or $x=a\tan t$ + partial fractions, giving $\frac x2\sqrt{a^2+x^2}+\frac{a^2}{2}\ln(x+\sqrt{a^2+x^2})+C$.

## A technique-dense example

Ex.1 in the lecture computes $\int\frac{dx}{x^k\sqrt{x^2-1}}$ ($k=1,2,3$) and offers several routes: look up a formula; $x=\cosh t$ reducing to $2\arctan(e^t)$; $x=\sec t$; $u=1/x$. This shows that the same integral often has several paths; choose whichever is handiest.

!!! note "Lecture reference"
    L33 §5.2: the three substitutions (p4–6), Ex 2.5.5 the three major integrals (p7–19), Ex.1 (p22–32). Homework: HW8:Q2/Q3/Q4, HW10:Q1/Q6 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW8:Q2

#### Question 2

##### (a)  $\int_{0}^{1} x^{2} \arctan x dx$

分部积分（$u = \arctan x$，$dv = x^2dx$，$v = x^3/3$）：

$$I = \Big[\frac{x^3}{3}\arctan x\Big]_0^1 - \frac13\int_0^1 \frac{x^3}{1+x^2}dx = \frac{\pi}{12} - \frac13\int_0^1\Big(x - \frac{x}{1+x^2}\Big)dx$$

$$\int_0^1\frac{x^3}{1+x^2}dx = \frac12 - \frac{\ln 2}{2} \;\Longrightarrow\; I = \frac{\pi}{12} - \frac16 + \frac{\ln 2}{6} \approx 0.210657$$

$$\boxed{\dfrac{\pi}{12} - \dfrac16 + \dfrac{\ln 2}{6}}$$

##### (b)  $\int_{0}^{1} x^{2}/\sqrt{4 - x^{2}} dx$

三角代换（L33 p20–21 Ex 2.5.6(a) 同题）：$x = 2\sin t$，$t: 0 \to \pi/6$，$dx = 2\cos t\,dt$，$\sqrt{4-x^2} = 2\cos t$（$t\in[0,\pi/6]$ 上恒正）：

$$I = \int_0^{\pi/6} \frac{4\sin^2 t}{2\cos t}\cdot 2\cos t\,dt = 4\int_0^{\pi/6}\sin^2 t\,dt = 4\Big[\frac t2 - \frac{\sin 2t}{4}\Big]_0^{\pi/6} = \frac{\pi}{3} - \frac{\sqrt3}{2}$$

$$\boxed{\dfrac{\pi}{3} - \dfrac{\sqrt3}{2}} \approx 0.181172$$

---

### HW8:Q3

#### Question 3

##### (a)  $\int_{0}^{1/2} \arcsin x dx$

分部（$u=\arcsin x$，$dv=dx$）：

$$I = \Big[x\arcsin x\Big]_0^{1/2} - \int_0^{1/2}\frac{x}{\sqrt{1-x^2}}dx = \frac{\pi}{12} + \Big[\sqrt{1-x^2}\Big]_0^{1/2} = \frac{\pi}{12} + \frac{\sqrt3}{2} - 1$$

$$\boxed{\dfrac{\pi}{12} + \dfrac{\sqrt3}{2} - 1} \approx 0.127825$$

##### (b)  $\int_{0}^{\ln2} \cosh^{2}x dx$

倍角恒等式（L27 p7）：$\cosh^2 x = \dfrac{\cosh 2x + 1}{2}$：

$$I = \Big[\frac{\sinh 2x}{4} + \frac x2\Big]_0^{\ln 2} = \frac{\sinh(2\ln 2)}{4} + \frac{\ln 2}{2}$$

$\sinh(2\ln2) = \dfrac{4 - 1/4}{2} = \dfrac{15}{8}$，所以

$$\boxed{\dfrac{15}{32} + \dfrac{\ln 2}{2}} \approx 0.815324$$

##### (c)  $\int_{0}^{1} dx/\sqrt{3+2x - x^{2}}$

**配方**：$3+2x-x^2 = 4-(x-1)^2$。令 $u = \dfrac{x-1}{2}$，$dx = 2\,du$：

$$I = \int_0^1 \frac{dx}{\sqrt{4-(x-1)^2}} = \Big[\arcsin\frac{x-1}{2}\Big]_0^1 = \arcsin 0 - \arcsin\Big(-\frac12\Big) = \boxed{\dfrac{\pi}{6}}$$

##### (d)  $\int_{0}^{1} dx/\sqrt{x^{2}+2x+2}$

**配方**：$x^2+2x+2 = (x+1)^2 + 1$。这是 $\int \frac{du}{\sqrt{u^2+1}} = \ln\big(u+\sqrt{u^2+1}\big)$（L32 p7 公式 20）：

$$I = \Big[\ln\big(x+1+\sqrt{x^2+2x+2}\big)\Big]_0^1 = \ln(2+\sqrt5) - \ln(1+\sqrt2)$$

$$\boxed{\ln\dfrac{2+\sqrt5}{1+\sqrt2}} \approx 0.562262$$

**另解（双曲代换，更直接）**：令 $\sinh t = x+1$，则 $dx = \cosh t\,dt$ 且 $\sqrt{(x+1)^2+1} = \cosh t$，被积函数化成 $1$，$I = t\big\vert_{t_0}^{t_1}$。反解 $\sinh t = c$ 时注意两点：① $e^t - e^{-t} = 2c$（**别丢因子 2**），即 $e^{2t} - 2ce^t - 1 = 0$；② 解出的是 $e^t = c + \sqrt{c^2+1}$，还要取对数才得 $t = \ln(c+\sqrt{c^2+1})$。端点：$t_1 = \ln(2+\sqrt5)$，$t_0 = \ln(1+\sqrt2)$，答案相同。

---

### HW8:Q4

#### Question 4

##### (a)  $\int_{0}^{1} dx/(1+\sqrt{1+x})$

有理化代换：$t = \sqrt{1+x}$，$x = t^2-1$，$dx = 2t\,dt$，$t: 1 \to \sqrt2$：

$$I = \int_1^{\sqrt2}\frac{2t}{1+t}dt = 2\int_1^{\sqrt2}\Big(1 - \frac{1}{1+t}\Big)dt = 2\Big[t - \ln(1+t)\Big]_1^{\sqrt2}$$

$$= 2(\sqrt2 - 1) - 2\ln\frac{1+\sqrt2}{2} \approx 0.451974$$

$$\boxed{2(\sqrt2-1) - 2\ln\dfrac{1+\sqrt2}{2}}$$

##### (b)  $\int_{0}^{\pi/2} \sin^{3}x \cos^{4}x dx$

奇次幂技巧：$u = \cos x$，$du = -\sin x\,dx$，$\sin^2x = 1-u^2$：

$$I = \int_0^1 (1-u^2)u^4\,du = \frac15 - \frac17 = \boxed{\dfrac{2}{35}}$$

##### (c)  $\int_{-1}^{1} (\arctan x)^{2} / [(1+x^{2})(1+e^{\arctan x})] dx$

**两步对称化。** 第一步 $t = \arctan x$（$dt = \frac{dx}{1+x^2}$，$t: -\frac\pi4 \to \frac\pi4$）：

$$I = \int_{-\pi/4}^{\pi/4} \frac{t^2}{1+e^t}\,dt$$

第二步用 $f(t) + f(-t)$（$f(t) = \frac{t^2}{1+e^t}$）：

$$\frac{1}{1+e^t} + \frac{1}{1+e^{-t}} = \frac{1}{1+e^t} + \frac{e^t}{1+e^t} = 1 \;\Longrightarrow\; f(t)+f(-t) = t^2$$

所以

$$I = \int_0^{\pi/4}\big[f(t)+f(-t)\big]dt = \int_0^{\pi/4} t^2\,dt = \frac{1}{3}\Big(\frac\pi4\Big)^3 = \boxed{\dfrac{\pi^3}{192}} \approx 0.161491$$

---

### HW10:Q1

##### Q1

###### (a) $\displaystyle\int_2^3 x\sqrt{4x-x^2}\,dx$

配方 $4x-x^2 = 4-(x-2)^2$，令 $u = x-2$（$u: 0\to1$）：

$$\int_0^1 (u+2)\sqrt{4-u^2}\,du = \underbrace{\int_0^1 u\sqrt{4-u^2}\,du}_{\text{凑微分}} + \underbrace{2\int_0^1\sqrt{4-u^2}\,du}_{\text{面积/公式 18 系}}$$

- 第一块：$\int u\sqrt{4-u^2}\,du$，令 $v = 4-u^2$：$= \Big[-\frac{(4-u^2)^{3/2}}{3}\Big]_0^1 = \frac{8-3\sqrt3}{3}$
- 第二块（$\int\sqrt{a^2-u^2}du = \frac{u}{2}\sqrt{a^2-u^2}+\frac{a^2}{2}\arcsin\frac ua$）：$2\Big[\frac{u\sqrt{4-u^2}}{2}+2\arcsin\frac u2\Big]_0^1 = \sqrt3+\frac{2\pi}{3}$

合并：$\frac{8-3\sqrt3}{3}+\sqrt3+\frac{2\pi}{3}$，$\sqrt3$ 项恰好消掉：

$$\boxed{\frac{8+2\pi}{3}}$$

###### (b) $\displaystyle\int_0^{\sqrt3-1}\frac{dx}{(x+1)\sqrt{x^2+2x+2}}$

令 $u = x+1$（$u: 1\to\sqrt3$）：$\int_1^{\sqrt3}\frac{du}{u\sqrt{u^2+1}}$。

令 $u = \tan t$（L33 p5 第 3 类）：$\sqrt{u^2+1} = \sec t$，$du = \sec^2t\,dt$，被积函数 $= \frac{\sec^2t}{\tan t\sec t} = \frac{\sec t}{\tan t} = \csc t$。

$$\int\csc t\,dt = -\ln\vert\csc t+\cot t\vert + C \quad\text{（L32 p6 公式 15）}$$

回到 $u$：$\csc t = \frac{\sqrt{u^2+1}}{u}$，$\cot t = \frac1u$，故原函数 $= -\ln\frac{\sqrt{u^2+1}+1}{u} = \ln u - \ln(1+\sqrt{u^2+1})$。

$$\Big[\ln u - \ln(1+\sqrt{u^2+1})\Big]_1^{\sqrt3} = \Big(\tfrac12\ln 3 - \ln 3\Big) - \big(0 - \ln(1+\sqrt2)\big) = \boxed{\ln(1+\sqrt2) - \frac{\ln 3}{2}}$$

###### (c) $\displaystyle\int_2^3\frac{\sqrt{x^2-2x}}{x-1}\,dx$

令 $u = x-1$（$u: 1\to 2$）：$\int_1^2\frac{\sqrt{u^2-1}}{u}\,du$。

$x^2-1$ 型 $\to \sec$ 代换（L33 p4 第 2 类）：$u = \sec t$，$t: 0\to\frac\pi3$（$\sec\frac\pi3 = 2$）。$\sqrt{u^2-1} = \tan t$，$du = \sec t\tan t\,dt$：

$$\int_0^{\pi/3}\frac{\tan t\cdot\sec t\tan t}{\sec t}\,dt = \int_0^{\pi/3}\tan^2t\,dt = \int_0^{\pi/3}(\sec^2t-1)\,dt = \Big[\tan t - t\Big]_0^{\pi/3}$$

$$= \boxed{\sqrt3 - \frac{\pi}{3}}$$

###### (d) $\displaystyle\int\sqrt{x^2+a^2}\,dx\quad(a>0)$

双曲代换（L33 p6）：$x = a\sinh t$，$dx = a\cosh t\,dt$，$\sqrt{x^2+a^2} = a\cosh t$：

$$a^2\int\cosh^2t\,dt = \frac{a^2}{2}\int(1+\cosh 2t)\,dt = \frac{a^2t}{2}+\frac{a^2\sinh 2t}{4}$$

$\sinh 2t = 2\sinh t\cosh t$（Thomas 7.7 #11 的双角公式），$\sinh t = \frac xa$，$\cosh t = \frac{\sqrt{x^2+a^2}}{a}$，$t = \operatorname{sh}^{-1}\frac xa = \ln(x+\sqrt{x^2+a^2}) - \ln a$：

$$\boxed{\frac{x}{2}\sqrt{x^2+a^2} + \frac{a^2}{2}\ln\big(x+\sqrt{x^2+a^2}\big) + C}$$

（备选：分部 $u = \sqrt{x^2+a^2}, dv = dx$，移项解出同样结果。）

###### (e) $\displaystyle\int\frac{dx}{\sqrt{x^2-a^2}}\quad(a>0,\ \vert x\vert>a)$

$x>a$：$x = a\cosh t$ $\to$ $\int dt = \ln(x+\sqrt{x^2-a^2})+C$（L32 p7 公式 22）。

$x < -a$：$x = -a\cosh t$ 同理，或注意 $\frac{d}{dx}\ln\vert x+\sqrt{x^2-a^2}\vert$ 在两个分支上都等于 $\frac{1}{\sqrt{x^2-a^2}}$（$\vert x+\sqrt{x^2-a^2}\vert$ 处理负号）。

$$\boxed{\ln\big\vert x+\sqrt{x^2-a^2}\big\vert + C}$$

**两种写法都合法**：公式 22 的 $\operatorname{ch}^{-1}\frac xa$ 只对 $x>a$ 有定义，加绝对值才覆盖 $\vert x\vert>a$ 全域——题目给的就是 $\vert x\vert>a$。

---

### HW10:Q6

##### Q6

**证**：$x = \dfrac{a+b}{2}+\dfrac{b-a}{2}\sin t$，$t: -\frac\pi2\to\frac\pi2$。则

- $(x-a)(b-x) = \big(\frac{b-a}{2}(1+\sin t)\big)\big(\frac{b-a}{2}(1-\sin t)\big) = \frac{(b-a)^2}{4}\cos^2t$，开方 $= \frac{b-a}{2}\cos t$（$t\in[-\frac\pi2,\frac\pi2]$ 上 $\cos t\ge0$）
- $dx = \frac{b-a}{2}\cos t\,dt$
- $x = \frac{a+b}{2}+\frac{b-a}{2}\sin t$

$$\int_a^b x\sqrt{(x-a)(b-x)}\,dx = \int_{-\pi/2}^{\pi/2}\Big(\frac{a+b}{2}+\frac{b-a}{2}\sin t\Big)\frac{(b-a)^2}{4}\cos^2t\,dt$$

奇函数项 $\sin t\cos^2t$ 在对称区间上积分为 0，剩

$$= \frac{(a+b)(b-a)^2}{8}\int_{-\pi/2}^{\pi/2}\cos^2t\,dt = \frac{(a+b)(b-a)^2}{8}\cdot\frac{\pi}{2} = \boxed{\frac{\pi}{16}(a+b)(b-a)^2}\qquad\blacksquare$$

（$\int_{-\pi/2}^{\pi/2}\cos^2t\,dt = \frac\pi2$：Wallis 或 $\cos^2$ 的对称性。）

---
