# Basic integral formulas and Wallis

> Theme: Integration Techniques · Basics and trigonometric substitution

## Table of basic integrals

The core of indefinite integration is to remember a stock of basic antiderivatives, then use substitution, integration by parts, partial fractions and other techniques to reduce complicated integrals to them. Commonly used ones:

- Powers: $\int x^n dx=\frac{x^{n+1}}{n+1}+C$ ($n\ne-1$), $\int\frac{dx}{x}=\ln\vert x\vert+C$;
- Exponential and logarithm: $\int e^x dx=e^x+C$, $\int a^x dx=\frac{a^x}{\ln a}+C$, $\int\ln x\,dx=x\ln x-x+C$;
- Trigonometric: $\int\sin x\,dx=-\cos x+C$, $\int\cos x\,dx=\sin x+C$, $\int\tan x\,dx=-\ln\vert\cos x\vert+C$, $\int\sec x\,dx=\ln\vert\sec x+\tan x\vert+C$;
- Inverse-trigonometric type: $\int\frac{dx}{\sqrt{1-x^2}}=\arcsin x+C$, $\int\frac{dx}{1+x^2}=\arctan x+C$;
- Hyperbolic: $\int\frac{dx}{\sqrt{x^2\pm a^2}}$, $\int\frac{dx}{a^2\pm x^2}$, etc. (see [trigonometric substitution](trig-sub.md)).

Lecture 32 p3–7 lists the full set of 22 formulas (including those involving sh/ch).

## Revisiting integration by parts

Lecture p8 uses $\int e^{ax}\sin bx\,dx$ (Ex 2.5.1) to show two solutions by parts: the standard one (integrate by parts twice and solve the resulting equation), and a one-step complex-exponential trick —

$$\int e^{(a+ib)x}dx=\frac{e^{(a+ib)x}}{a+ib},$$

whose real/imaginary parts give $\int e^{ax}\cos bx$ and $\int e^{ax}\sin bx$. The complex method is concise, but Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ is only introduced officially in L46; in L32 it is used as "assumed background".

## Wallis integrals and formula

Let $I_n=\int_0^{\pi/2}\sin^n x\,dx$. Integration by parts gives the **reduction formula**

$$I_n=\frac{n-1}{n}I_{n-2},$$

hence

$$I_{2m}=\frac{(2m-1)!!}{(2m)!!}\cdot\frac\pi2,\qquad I_{2m+1}=\frac{(2m)!!}{(2m+1)!!}.$$

**Wallis's formula** (lecture p20–24): squeezing with $I_{2m+1}<I_{2m}<I_{2m-1}$ gives

$$\frac\pi2=\lim_{m\to\infty}\frac{[(2m)!!]^2}{[(2m-1)!!]^2(2m+1)}=\lim_{m\to\infty}\left[\frac{(2m)!!}{(2m-1)!!}\right]^2\frac1{2m+1}.$$

It gives an infinite-product representation of $\pi$, with an error estimate.

## Prelude to Stirling's formula

Wallis's formula also gives the large-$n$ asymptotics of $I_n$: $I_n\sim\sqrt{\frac\pi{2n}}$. Lecture p25–32 uses it to cross-check [Stirling's formula](../improper/mct.md) $n!\sim\sqrt{2\pi n}(n/e)^n$ — Wallis and Stirling are essentially two formulations of the same fact. The complete proof of Stirling's formula is in L41 (an application of MCT).

!!! note "Lecture reference"
    L32 §5.1: the 22 basic formulas (p3–7), Ex 2.5.1 (p10–15), Ex 2.5.3 reduction (p16–19), Wallis (p20–24), prelude to Stirling (p25–32). Homework: HW7:Q1/Q8/Q9 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW7:Q1

#### Question 1

##### (a) $\int x^{2}\ln(1+x)dx$

分部积分，取 $u = \ln(1+x)$、$dv = x^{2}dx$：

$$I = \frac{x^3}{3}\ln(1+x) - \frac13\int\frac{x^3}{1+x}dx$$

多项式除法：由 $(x^{2} - x+1)(1+x) = x^{3}+1$ 得

$$\frac{x^3}{1+x} = x^2 - x + 1 - \frac{1}{1+x}$$

$$\int\frac{x^3}{1+x}dx = \frac{x^3}{3} - \frac{x^2}{2} + x - \ln(1+x)$$

代回：

$$\boxed{I = \frac{x^3+1}{3}\ln(1+x) - \frac{x^3}{9} + \frac{x^2}{6} - \frac{x}{3} + C}$$

**验证**：$d/dx$ 第一项 $= x^{2}\ln(1+x) + (x^{3}+1)/(3(1+x)) = x^{2}\ln(1+x) + (x^{2} - x+1)/3$，后三项导数 $= -(x^{2} - x+1)/3$，相加恰为被积函数 ✓

##### (b) $\int (\ln x)^{2}/x^{2} dx$

两次分部，每次让 ln 降一次幂：

$$u=(\ln x)^2,\ dv=\frac{dx}{x^2}\Rightarrow v=-\frac1x$$

$$I = -\frac{(\ln x)^2}{x} + 2\int\frac{\ln x}{x^2}dx$$

再对 $\int (\ln x)/x^{2}dx$ 用同样手法（$u = \ln x$，$dv = x^{-2}dx$）：

$$\int\frac{\ln x}{x^2}dx = -\frac{\ln x}{x} + \int\frac{dx}{x^2} = -\frac{\ln x}{x} - \frac1x$$

$$\boxed{I = -\frac{(\ln x)^2 + 2\ln x + 2}{x} + C}$$

**验证**：在 [1,e] 上数值积分 = 0.160603，公式给 $G(e) - G(1) = 2 - 5/e = 0.160603 ✓$

##### (c) $\int_{0}^{1} \arctan x/(1+x)^{2} dx$

取 $u = \arctan x$、$dv = (1+x)^{-2}dx \Longrightarrow du = dx/(1+x^{2})$、$v = -1/(1+x)$：

$$I = \Big[-\frac{\arctan x}{1+x}\Big]_0^1 + \int_0^1\frac{dx}{(1+x)(1+x^2)} = -\frac{\pi}{8} + J$$

部分分式：设

$$\frac{1}{(1+x)(1+x^2)} = \frac{A}{1+x} + \frac{Bx+C}{1+x^2}$$

比较分子 $1 = A(1+x^{2}) + (Bx+C)(1+x)$：

- $x = -1$：$1 = 2A \Longrightarrow A = 1/2$
- $x = 0$：$1 = A + C \Longrightarrow C = 1/2$
- $x = 1$：$1 = 2A + 2B + 2C \Longrightarrow B = -1/2$

$$J = \frac12\int_0^1\Big[\frac{1}{1+x} - \frac{x}{1+x^2} + \frac{1}{1+x^2}\Big]dx = \frac12\Big[\ln 2 - \frac{\ln 2}{2} + \frac{\pi}{4}\Big] = \frac{\ln 2}{4} + \frac{\pi}{8}$$

$$\boxed{I = -\frac{\pi}{8} + \frac{\ln 2}{4} + \frac{\pi}{8} = \frac{\ln 2}{4}}$$

##### (d) $\int_{1}^e x \cos(2\ln x)dx$

令 $t = \ln x$，则 $x = e^{t}$、$dx = e^{t}dt$，被积式 $x\cdot \cos(2\ln x)dx = e^{2t}\cos 2t dt$，t：$0 \to 1$。

用 $\int e^{at}\cos bt dt = e^{at}(a \cos bt + b \sin bt)/(a^{2}+b^{2})$，$a = b = 2$：

$$\int e^{2t}\cos 2t\,dt = \frac{e^{2t}(\cos 2t + \sin 2t)}{4}$$

$$\boxed{I = \frac{e^2(\cos 2 + \sin 2) - 1}{4}} \approx 0.660979$$

（对照 L32 p10–15 的 Ex 2.5.1，这是同一族积分的标准循环法。）

##### (e) $\int dx/(\sqrt{x} + \sqrt[3]{x})$

令 $x = t^{6}$（$t > 0$），则 $\sqrt{x} = t^{3}$、$\sqrt{x} = t^{2}$、$dx = 6t^{5}dt$：

$$\int\frac{6t^5}{t^3+t^2}dt = 6\int\frac{t^3}{t+1}dt$$

由 $t^{3} = (t+1)(t^{2} - t+1) - 1$：

$$6\int\Big(t^2 - t + 1 - \frac{1}{t+1}\Big)dt = 6\Big[\frac{t^3}{3} - \frac{t^2}{2} + t - \ln(1+t)\Big] + C$$

回代 $t = x^{1/6}$：

$$\boxed{I = 2\sqrt{x} - 3x^{1/3} + 6x^{1/6} - 6\ln\big(1+x^{1/6}\big) + C}$$

**验证**：符号求导在 $x = 0.3, 1, 5$ 处与被积函数吻合（误差 $< 1e - 4$）✓

##### (f) $\int x^{2}/\sqrt{1+x^{2}} dx$

**路线一（快）**：拆分子，$x^{2} = (1+x^{2}) - 1$：

$$\frac{x^2}{\sqrt{1+x^2}} = \sqrt{1+x^2} - \frac{1}{\sqrt{1+x^2}}$$

两项都是基本公式（$\sqrt{a^{2}+x^{2}}$ 见 L33 p13–17，$1/\sqrt{1+x^{2}}$ 见 L32 p7 公式 18）：

$$\int\sqrt{1+x^2}dx = \frac12\Big(x\sqrt{1+x^2} + \ln(x+\sqrt{1+x^2})\Big),\qquad \int\frac{dx}{\sqrt{1+x^2}} = \ln(x+\sqrt{1+x^2})$$

$$\boxed{\int\frac{x^2}{\sqrt{1+x^2}}dx = \frac12\Big(x\sqrt{1+x^2} - \ln(x+\sqrt{1+x^2})\Big) + C}$$

**路线二（讲义路线，也写一遍以防要过程）**：$x = \tan t$，$t \in (-\pi/2, \pi/2)$，$\sqrt{1+x^{2}} = \sec t$，$dx = \sec^{2}t dt$：

$$\int\tan^2t\sec t\,dt = \int(\sec^2t-1)\sec t\,dt = \int\sec^3t\,dt - \int\sec t\,dt$$

用 (g) 的结果与 $\int \sec = \ln\mid \sec+\tan\mid$：

$$= \frac12\sec t\tan t - \frac12\ln \vert\sec t+\tan t \vert + C$$

回代 $\tan t = x$、$\sec t = \sqrt{1+x^{2}}$ 即得同一结果。

##### (g) $\int \sec^{3}x dx$

取 $u = \sec x$、$dv = \sec^{2}x dx \Longrightarrow du = \sec x \tan x dx$、$v = \tan x$：

$$I = \sec x\tan x - \int\sec x\tan^2x\,dx = \sec x\tan x - \int\sec x(\sec^2x-1)dx = \sec x\tan x - I + \int\sec x\,dx$$

移项（左边同一个不定积分，可合法合并，常数归入 C）：

$$2I = \sec x\tan x + \ln \vert\sec x+\tan x \vert$$

$$\boxed{I = \frac12\Big(\sec x\tan x + \ln \vert\sec x+\tan x \vert\Big) + C}$$

在 $-\pi/2 < x < \pi/2$ 上 $\sec x > 0$，绝对值可省。

##### (h) $\int_{0}^{\pi/2} \sin^{4}x \cos^{2}x dx$

**路线一（最快）**：$\cos^{2} = 1 - \sin^{2}$，化成纯 sin 的幂：

$$\int_0^{\pi/2}\sin^4x\cos^2x\,dx = I_4 - I_6$$

Wallis 递推 $I_{n} = (n - 1)/n\cdot I_{n - 2}$，$I_{0} = \pi/2$：

$$I_4 = \frac34\cdot\frac12\cdot\frac{\pi}{2} = \frac{3\pi}{16},\qquad I_6 = \frac56\cdot\frac34\cdot\frac12\cdot\frac{\pi}{2} = \frac{5\pi}{32}$$

$$\boxed{I = \frac{6\pi}{32} - \frac{5\pi}{32} = \frac{\pi}{32}}$$

**路线二（倍角降次）**：$\sin^{4}x \cos^{2}x = (1 - \cos2x)^{2}(1+\cos2x)/8 = (1 - \cos2x - \cos^{2}2x + \cos^{3}2x)/8$。在 $[0, \pi/2]$ 上 cos2x 的奇次幂积分为 0，

$$I = \frac18\Big[\frac{\pi}{2} - \frac{\pi}{4}\Big] = \frac{\pi}{32}$$

**路线三（Beta 闭式）**：$\int \sin^m \cos^n = (m - 1)!!(n - 1)!!/(m+n)!!\cdot \pi/2$（m,n 均偶）$= (3!!\cdot 1!!)/6!!\cdot \pi/2 = \pi/32$。

---

### HW7:Q8

#### Question 8

记 $I_{n} = \int_{0}^{\pi/2} \sin^{n}x dx$。由分部积分得递推（L32 p16–19，Ex 2.5.3）

$$I_n = \frac{n-1}{n}I_{n-2},\qquad I_0 = \frac{\pi}{2},\ I_1 = 1$$

$$I_{2m} = \frac{(2m-1)!!}{(2m)!!}\cdot\frac{\pi}{2},\qquad I_{2m+1} = \frac{(2m)!!}{(2m+1)!!}$$

**先化简 $P_{n}$**：

$$P_n = \prod_{k=1}^{n}\frac{(2k)^2}{(2k-1)(2k+1)} = \frac{[(2n)!!]^2}{(2n-1)!!\,(2n+1)!!} = \frac{[(2n)!!]^2}{[(2n-1)!!]^2(2n+1)}$$

这正是 L32 p21 定义的 **$A_{n}$**。

##### (a) $P_{n} < \pi/2$ 且 $P_{n} \to \pi/2$

在 $(0, \pi/2)$ 上 $\sin^{2n+1}x < \sin^{2n}x < \sin^{2n - 1}x$，积分得

$$I_{2n+1} < I_{2n} < I_{2n-1}$$

代入上面的闭式，第一个不等号乘开即

$$\frac{[(2n)!!]^2}{[(2n-1)!!]^2(2n+1)} < \frac{\pi}{2}\quad\Longleftrightarrow\quad P_n < \frac{\pi}{2}$$

第二个不等号给出 $\pi/2 < B_{n}$，其中 $B_{n} = [(2n)!!]^{2}/([(2n - 1)!!]^{2}\cdot 2n)$。两式相减：

$$0 < B_n - A_n = \frac{[(2n)!!]^2}{[(2n-1)!!]^2}\Big(\frac{1}{2n}-\frac{1}{2n+1}\Big) = \frac{A_n}{2n} < \frac{\pi}{4n}$$

（最后一步用 $A_{n} < \pi/2$。）于是 $A_{n} < \pi/2 < B_{n}$ 且 $B_{n} - A_{n} \to 0$，夹逼得

$$\lim_{n\to\infty}P_n = \lim A_n = \frac{\pi}{2}$$

∎

##### (b) $\lim n(\pi/2 - P_{n}) = \pi/8$

**只需要 (a) 的两个结论**：$P_{n}$ 递增（每个因子 > 1）、$P_{n} \to \pi/2$。记 $d_{n} = \pi/2 - P_{n}$，则 $d_{n} \searrow 0$。

**第一步：相邻差有干净公式。** 由 $P_{n+1} = P_{n}\cdot 4(n+1)^{2}/((2n+1)(2n+3))$，分子差 $4(n+1)^{2} - (2n+1)(2n+3) = 1$：

$$d_n - d_{n+1} = P_{n+1} - P_n = \frac{P_n}{(2n+1)(2n+3)}$$

**第二步：望远镜拼级数。** $d_{k} \to 0$，故

$$d_n = \sum_{k=n}^{\infty}(d_k - d_{k+1}) = \sum_{k=n}^{\infty}\frac{P_k}{(2k+1)(2k+3)}$$

**第三步：权重和恰好裂项。** 由 $1/((2k+1)(2k+3)) = \tfrac{1}{2}[1/(2k+1) - 1/(2k+3)]$，求和塌缩：

$$\sum_{k=n}^{\infty}\frac{1}{(2k+1)(2k+3)} = \frac{1}{2(2n+1)}$$

**第四步：夹逼。** 对一切 $k \ge n$ 有 $P_{n} \le P_{k} \le \pi/2$，故

$$\frac{P_n}{2(2n+1)} \;\le\; d_n \;\le\; \frac{\pi/2}{2(2n+1)}$$

两边乘 n 取极限：左端 $nP_{n}/(2(2n+1)) \to (\pi/2)\cdot (1/4)$，右端 $\pi n/(4(2n+1)) \to \pi/8$，夹逼得

$$\lim_{n\to\infty}n\Big(\frac{\pi}{2}-P_n\Big) = \boxed{\frac{\pi}{8}}$$

∎

（另证走 $I_{n}^{2} \le I_{n - 1}I_{n+1}$（C–S，L17 p13）得 $r_{n} = I_{n}/I_{n - 1}$ 单调增，再用 $\sqrt{n/(n+1)} \le r_{n+1} \le \sqrt{(n+1)/(n+2)}$ 夹逼——也能到 $\pi/8$，但步骤长一倍，上面这条只用 (a)。）

**数值核对**：$n = 10^{4}$ 时 $n(\pi/2 - P_{n}) = 0.39267$，$\pi/8 = 0.39270$。

---

### HW7:Q9

#### Question 9（Extra）$\int_{0}^{1} \ln(1+x)/(1+x^{2})dx$

令 $x = \tan t$，$t: 0 \to \pi/4$，$dx = \sec^{2}t dt$，$1+x^{2} = \sec^{2}t$：

$$I = \int_0^{\pi/4}\ln(1+\tan t)\,dt$$

而

$$1+\tan t = \frac{\cos t+\sin t}{\cos t} = \frac{\sqrt2\cos(t-\pi/4)}{\cos t}$$

故

$$I = \int_0^{\pi/4}\Big[\ln\sqrt2 + \ln\cos\Big(t-\frac{\pi}{4}\Big) - \ln\cos t\Big]dt$$

**中间那项用对称性消掉**：令 $u = t - \pi/4$，

$$\int_0^{\pi/4}\ln\cos\Big(t-\frac{\pi}{4}\Big)dt = \int_{-\pi/4}^{0}\ln\cos u\,du = \int_0^{\pi/4}\ln\cos u\,du$$

（cos 是偶函数。）于是它与第三项完全抵消，只剩

$$I = \int_0^{\pi/4}\ln\sqrt2\,dt = \frac{\pi}{4}\cdot\frac{\ln 2}{2} = \boxed{\frac{\pi\ln 2}{8}} \approx 0.272198$$

---
