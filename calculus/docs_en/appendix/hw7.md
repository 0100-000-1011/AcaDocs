# MAT1011 Homework 7 完整解答

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

> 全部数值答案已用 Simpson 积分 / 直接求积 / 符号求导验证。题号按 `26Fall_MAT1011_HW7.pdf`。
> 讲义引用页码与 `LectureN.pdf` 原始页序一致。

## 答案速查

| 题 | 答案 |
|---|---|
| Q1(a) | $((x^{3}+1)/3)\cdot \ln(1+x) - x^{3}/9 + x^{2}/6 - x/3 + C$ |
| Q1(b) | $-[(\ln x)^{2} + 2\ln x + 2]/x + C$ |
| Q1(c) | $(\ln 2)/4$ |
| Q1(d) | $[e^{2}(\cos 2 + \sin 2) - 1]/4$ |
| Q1(e) | $2\sqrt{x} - 3x^{1/3} + 6x^{1/6} - 6\ln(1 + x^{1/6}) + C$ |
| Q1(f) | $(1/2)[x\sqrt{1+x^{2}} - \ln(x + \sqrt{1+x^{2}})] + C$ |
| Q1(g) | $(1/2)[\sec x\cdot \tan x + \ln(abs(\sec x + \tan x))] + C$ |
| Q1(h) | $\pi/32$ |
| Q2(a) | f 严格增 $\Longrightarrow$ 单射；$\lim(x\to \pm \infty) f = \pm \infty + IVT \Longrightarrow$ 值域 $= \mathbb{R}$ |
| Q2(b) | g 在 $\mathbb{R}\setminus \{(2k+1)\pi \}$ 上可导，$g'(y) = 1/(1+\cos g(y))$；在 $y = (2k+1)\pi$ 处竖直切线、不可导 |
| Q3(a) | 8/3 |
| Q3(b) | $\pi$ |
| Q3(c) | $16\pi/15$ |
| Q4(a) | $3/2 + (\ln 2)/4$ |
| Q4(b) | $31\pi/6$ |
| Q5 | $16a^{3}/3$ |
| Q6 | 两式均 $\le M/\lambda$，取 $\lambda\to \infty$ 得极限为 0 |
| Q7 | (a) 换元 + 分部，和为 1；(b) 两边都化为 $\int f^{2} - 2\int xf + 1/3$ |
| Q8(a) | $P_{n} = A_{n} < \pi/2$，且 $A_{n} \to \pi/2$ |
| Q8(b) | $\lim n(\pi/2 - P_{n}) = \pi/8$ |
| Q9 | $(\pi \ln 2)/8$ |
| Q10 | $f(x) = c\cdot \ln x$，$c \in \mathbb{R}$ |
| Q11 | 不等式成立；取等当且仅当 $f(x) = C \sin x$ |

---

# Question 1

## (a) $\int x^{2}\ln(1+x)dx$

分部积分，取 $u = \ln(1+x)$、$dv = x^{2}dx$：

$$I = \frac{x^3}{3}\ln(1+x) - \frac13\int\frac{x^3}{1+x}dx$$

多项式除法：由 $(x^{2} - x+1)(1+x) = x^{3}+1$ 得

$$\frac{x^3}{1+x} = x^2 - x + 1 - \frac{1}{1+x}$$

$$\int\frac{x^3}{1+x}dx = \frac{x^3}{3} - \frac{x^2}{2} + x - \ln(1+x)$$

代回：

$$\boxed{I = \frac{x^3+1}{3}\ln(1+x) - \frac{x^3}{9} + \frac{x^2}{6} - \frac{x}{3} + C}$$

**验证**：$d/dx$ 第一项 $= x^{2}\ln(1+x) + (x^{3}+1)/(3(1+x)) = x^{2}\ln(1+x) + (x^{2} - x+1)/3$，后三项导数 $= -(x^{2} - x+1)/3$，相加恰为被积函数 ✓

## (b) $\int (\ln x)^{2}/x^{2} dx$

两次分部，每次让 ln 降一次幂：

$$u=(\ln x)^2,\ dv=\frac{dx}{x^2}\Rightarrow v=-\frac1x$$

$$I = -\frac{(\ln x)^2}{x} + 2\int\frac{\ln x}{x^2}dx$$

再对 $\int (\ln x)/x^{2}dx$ 用同样手法（$u = \ln x$，$dv = x^{-2}dx$）：

$$\int\frac{\ln x}{x^2}dx = -\frac{\ln x}{x} + \int\frac{dx}{x^2} = -\frac{\ln x}{x} - \frac1x$$

$$\boxed{I = -\frac{(\ln x)^2 + 2\ln x + 2}{x} + C}$$

**验证**：在 [1,e] 上数值积分 = 0.160603，公式给 $G(e) - G(1) = 2 - 5/e = 0.160603 ✓$

## (c) $\int_{0}^{1} \arctan x/(1+x)^{2} dx$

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

## (d) $\int_{1}^e x \cos(2\ln x)dx$

令 $t = \ln x$，则 $x = e^{t}$、$dx = e^{t}dt$，被积式 $x\cdot \cos(2\ln x)dx = e^{2t}\cos 2t dt$，t：$0 \to 1$。

用 $\int e^{at}\cos bt dt = e^{at}(a \cos bt + b \sin bt)/(a^{2}+b^{2})$，$a = b = 2$：

$$\int e^{2t}\cos 2t\,dt = \frac{e^{2t}(\cos 2t + \sin 2t)}{4}$$

$$\boxed{I = \frac{e^2(\cos 2 + \sin 2) - 1}{4}} \approx 0.660979$$

（对照 L32 p10–15 的 Ex 2.5.1，这是同一族积分的标准循环法。）

## (e) $\int dx/(\sqrt{x} + \sqrt[3]{x})$

令 $x = t^{6}$（$t > 0$），则 $\sqrt{x} = t^{3}$、$\sqrt{x} = t^{2}$、$dx = 6t^{5}dt$：

$$\int\frac{6t^5}{t^3+t^2}dt = 6\int\frac{t^3}{t+1}dt$$

由 $t^{3} = (t+1)(t^{2} - t+1) - 1$：

$$6\int\Big(t^2 - t + 1 - \frac{1}{t+1}\Big)dt = 6\Big[\frac{t^3}{3} - \frac{t^2}{2} + t - \ln(1+t)\Big] + C$$

回代 $t = x^{1/6}$：

$$\boxed{I = 2\sqrt{x} - 3x^{1/3} + 6x^{1/6} - 6\ln\big(1+x^{1/6}\big) + C}$$

**验证**：符号求导在 $x = 0.3, 1, 5$ 处与被积函数吻合（误差 $< 1e - 4$）✓

## (f) $\int x^{2}/\sqrt{1+x^{2}} dx$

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

## (g) $\int \sec^{3}x dx$

取 $u = \sec x$、$dv = \sec^{2}x dx \Longrightarrow du = \sec x \tan x dx$、$v = \tan x$：

$$I = \sec x\tan x - \int\sec x\tan^2x\,dx = \sec x\tan x - \int\sec x(\sec^2x-1)dx = \sec x\tan x - I + \int\sec x\,dx$$

移项（左边同一个不定积分，可合法合并，常数归入 C）：

$$2I = \sec x\tan x + \ln \vert\sec x+\tan x \vert$$

$$\boxed{I = \frac12\Big(\sec x\tan x + \ln \vert\sec x+\tan x \vert\Big) + C}$$

在 $-\pi/2 < x < \pi/2$ 上 $\sec x > 0$，绝对值可省。

## (h) $\int_{0}^{\pi/2} \sin^{4}x \cos^{2}x dx$

**路线一（最快）**：$\cos^{2} = 1 - \sin^{2}$，化成纯 sin 的幂：

$$\int_0^{\pi/2}\sin^4x\cos^2x\,dx = I_4 - I_6$$

Wallis 递推 $I_{n} = (n - 1)/n\cdot I_{n - 2}$，$I_{0} = \pi/2$：

$$I_4 = \frac34\cdot\frac12\cdot\frac{\pi}{2} = \frac{3\pi}{16},\qquad I_6 = \frac56\cdot\frac34\cdot\frac12\cdot\frac{\pi}{2} = \frac{5\pi}{32}$$

$$\boxed{I = \frac{6\pi}{32} - \frac{5\pi}{32} = \frac{\pi}{32}}$$

**路线二（倍角降次）**：$\sin^{4}x \cos^{2}x = (1 - \cos2x)^{2}(1+\cos2x)/8 = (1 - \cos2x - \cos^{2}2x + \cos^{3}2x)/8$。在 $[0, \pi/2]$ 上 cos2x 的奇次幂积分为 0，

$$I = \frac18\Big[\frac{\pi}{2} - \frac{\pi}{4}\Big] = \frac{\pi}{32}$$

**路线三（Beta 闭式）**：$\int \sin^m \cos^n = (m - 1)!!(n - 1)!!/(m+n)!!\cdot \pi/2$（m,n 均偶）$= (3!!\cdot 1!!)/6!!\cdot \pi/2 = \pi/32$。

---

# Question 2

设 $f(x) = x + \sin x$，$x \in \mathbb{R}$。

## (a) f 单射且值域为 $\mathbb{R}$

**$f' \ge 0$**：$f'(x) = 1 + \cos x \ge 0$，且 $f'(x) = 0$ 只在 $x = (2k+1)\pi$（$k \in \mathbb{Z}$）处成立——这些是**孤立点**。

**严格增**：设 $a < b$，由 MVT 存在 $c \in (a, b)$ 使 $f(b) - f(a) = f'(c)(b - a) \ge 0$。若等号成立，则 $f(a) = f(b)$；因 f 单调不减，对任意 $x \in [a, b]$ 有 $f(a) \le f(x) \le f(b) = f(a)$，故 f 在 [a,b] 上是常数，从而 $f' \equiv 0$ 于 (a,b)——这与 $f'$ 的零点只有孤立点矛盾。故 $f(a) < f(b)$，f 严格增。

严格增 $\Longrightarrow$ 单射。

**值域 $= \mathbb{R}$**：由 $\sin x \ge - 1$ 与 $\sin x \le 1$，

$$f(x) \ge x - 1,\qquad f(x) \le x + 1$$

故 $\lim(x\to +\infty) f(x) = +\infty$、$\lim(x\to - \infty) f(x) = -\infty$。f 连续，对任意 $y \in \mathbb{R}$ 取 $x_{1}$ 使 $f(x_{1}) > y$、$x_{2}$ 使 $f(x_{2}) < y$，由 IVT 存在 x 使 $f(x) = y$。故 f 的像为整个 $\mathbb{R}$。∎

## (b) $g = f^{-1}$ 的可导性与导数

$g: \mathbb{R} \to \mathbb{R}$ 存在、连续、严格增（$L22$ Lemma 2.3.1）。

**可导点**：在任一不含 $f'$ 零点的开区间上，Thm 2.3.2（L22 p23）给出 g 可导且

$$g'(y) = \frac{1}{f'(g(y))} = \frac{1}{1+\cos g(y)}$$

$f'(g(y)) \ne 0 \Longleftrightarrow g(y) \ne (2k+1)\pi \Longleftrightarrow y \ne f((2k+1)\pi) = (2k+1)\pi$。故 **g 在 $\mathbb{R} \setminus \{(2k+1)\pi : k \in \mathbb{Z} \}$ 上可导**，且上式成立。

**不可导点**：设 $y_{0} = (2k+1)\pi$，则 $g(y_{0}) = y_{0}$，$f'(y_{0}) = 0$。g 的差商可改写为 f 的差商的倒数（记 $y = f(t)$）：

$$\frac{g(y)-g(y_0)}{y-y_0} = \frac{t-y_0}{f(t)-f(y_0)} = \frac{1}{\dfrac{f(t)-f(y_0)}{t-y_0}} \longrightarrow +\infty$$

因为分母按导数定义趋于 $f'(y_{0}) = 0$，且 f 严格增保证分子分母同号。故 g 在 $y_{0}$ 处有**竖直切线**，导数不存在（不是有限数）。

**结论**：g 在 $\mathbb{R} \setminus \{(2k+1)\pi \}$ 上可导，$g'(y) = 1/(1 + \cos g(y))$；在 $y = (2k+1)\pi$ 处不可导。

---

# Question 3

R 由 $y = x^{2}$ 与 $y = 2 - x^{2}$ 围成。交点：$x^{2} = 2 - x^{2} \Longrightarrow x = \pm 1$，$y = 1$。

## (a) 面积

$$A = \int_{-1}^{1}\big[(2-x^2) - x^2\big]dx = \int_{-1}^{1}(2-2x^2)dx = \Big[2x - \frac{2x^3}{3}\Big]_{-1}^{1} = \frac{8}{3}$$

## (b) 绕 y 轴旋转的体积

**关键坑：R 关于 y 轴对称，区域横跨转轴。** 壳层公式 $\int 2\pi\cdot(\text{半径})\cdot(\text{高})\,dx$ 只对**位于轴一侧**的区域成立；跨轴区域两侧的竖条旋转后扫过**同一个环带**，直接写 $\int_{-1}^{1} 2\pi\mid x\mid (2 - 2x^{2})dx$ 会把体积算两遍（得 $2\pi$，错误）。

**做法一（圆盘法，对 y 积分，最稳）**：固定 $y \in [0, 2]$，水平截痕满足 $\mid x\mid \le \min(\sqrt{y}, \sqrt{2 - y})$，旋转出**实心圆盘**，半径 $r(y) = \min(\sqrt{y}, \sqrt{2 - y})$：

$$V = \pi\int_0^2 \min(y,\,2-y)\,dy = \pi\Big[\int_0^1 y\,dy + \int_1^2 (2-y)\,dy\Big] = \pi\Big[\frac12+\frac12\Big] = \pi$$

**做法二（壳层只用一侧）**：由对称性，整个 R 转出的立体 = 右半部分（$0 \le x \le 1$）转出的立体：

$$V = \int_0^1 2\pi x(2-2x^2)\,dx = 2\pi\Big[x^2-\frac{x^4}{2}\Big]_0^1 = \pi$$

（数值 $\pi \approx 3.1416$。）

**自查**：若直接对 $[-1, 1]$ 套壳层得 $2\pi$，就是“跨轴双侧重复计数”——同一个坑在 (c) 绕 $y = 1$ 时也会出现，那里我们用“只转上半”绕开了它。

## (c) 绕 y = 1 旋转的体积

**注意：$y = 1$ 恰是 R 的对称轴，R 跨在这条轴的两侧**，不能直接套 washer 公式（那会要求 R 全在轴一侧）。

正确做法：R 关于 $y = 1$ 对称（$(x, y) \in R \Longleftrightarrow (x, 2 - y) \in R$）。旋转整个 R 时，点 (x,y) 与它的镜像 $(x, 2 - y)$ 到轴的距离相同 $\mid y - 1\mid$，转出同一个圆；所以**整个 R 转出的立体 = 上半部分 $R^{+} = \{(x, y) : 1 \le y \le 2 - x^{2}\}$ 转出的立体**。

对固定 $x \in [-1, 1]$，$R^{+}$ 是一段从 $y = 1$ 到 $y = 2 - x^{2}$ 的竖段，到轴的距离从 0 到 $1 - x^{2}$，绕轴转出**半径 $1 - x^{2}$ 的圆盘**：

$$V = \int_{-1}^{1}\pi(1-x^2)^2dx = \pi\Big[x - \frac{2x^3}{3} + \frac{x^5}{5}\Big]_{-1}^{1} = \pi\cdot\frac{16}{15} = \frac{16\pi}{15}$$

（数值 3.3510。）

**自查**：若硬套 washer，外半径与内半径都写成 $1 - x^{2}$，会得 0——那就是漏掉了“区域跨轴”这件事。

---

# Question 4

$y = x^{2}/2 - (1/4)\ln x$，$1 \le x \le 2$。先算

$$y' = x - \frac{1}{4x},\qquad 1+(y')^2 = 1 + x^2 - \frac12 + \frac{1}{16x^2} = \Big(x + \frac{1}{4x}\Big)^2$$

## (a) 弧长

$$\sqrt{1+(y')^2} = x + \frac{1}{4x}\ (>0)$$

$$L = \int_1^2\Big(x+\frac{1}{4x}\Big)dx = \Big[\frac{x^2}{2} + \frac{\ln x}{4}\Big]_1^2 = \boxed{\frac32 + \frac{\ln 2}{4}} \approx 1.673287$$

## (b) 绕 y 轴的旋转面面积（不含两端圆盘）

绕 y 轴时半径是 x，故

$$S = \int_1^2 2\pi x\sqrt{1+(y')^2}\,dx = 2\pi\int_1^2 x\Big(x+\frac{1}{4x}\Big)dx = 2\pi\int_1^2\Big(x^2+\frac14\Big)dx$$

$$S = 2\pi\Big[\frac{x^3}{3} + \frac{x}{4}\Big]_1^2 = 2\pi\Big(\frac73 + \frac14\Big) = \boxed{\frac{31\pi}{6}} \approx 16.2316$$

---

# Question 5

区域：$x^{2} + z^{2} \le a^{2}$ 与 $y^{2} + z^{2} \le a^{2}$ 的交（Steinmetz 立体）。**不是旋转体**，回到切片法（L20 p26–33）。

固定 $z \in [-a, a]$，两条件给出

$$\vert x \vert \le \sqrt{a^2-z^2},\qquad \vert y \vert \le \sqrt{a^2-z^2}$$

截面是边长 $2\sqrt{a^{2} - z^{2}}$ 的正方形，面积 $A(z) = 4(a^{2} - z^{2})$。于是

$$V = \int_{-a}^{a}4(a^2-z^2)dz = 4\Big[a^2z - \frac{z^3}{3}\Big]_{-a}^{a} = 4\cdot\frac{4a^3}{3} = \boxed{\frac{16a^3}{3}}$$

（这正是祖暅原理的用法：等高处截面积相等 $\Longrightarrow$ 体积相等，L20 p31。）

---

# Question 6

设 $f \in C^{1}[a, b]$，$M = \mid f(a)\mid + \mid f(b)\mid + \int_{a}^{b}\mid f'(x)\mid dx$。

## (a) 两个估计

**余弦**：分部积分（L19 p31），取 $u = f$、$dv = \cos \lambda x dx \Longrightarrow v = \sin \lambda x/\lambda$：

$$\int_a^b f(x)\cos\lambda x\,dx = \Big[\frac{f(x)\sin\lambda x}{\lambda}\Big]_a^b - \frac1\lambda\int_a^b f'(x)\sin\lambda x\,dx$$

取绝对值，用 $\mid \sin\mid \le 1$ 与 $\mid \int g\mid \le \int \mid g\mid$（L17 p8）：

$$\Big \vert\int_a^b f\cos\lambda x\,dx\Big \vert \le \frac{\vert f(a)\vert+\vert f(b)\vert}{\lambda} + \frac1\lambda\int_a^b \vert f'(x)\vert dx = \frac{M}{\lambda}$$

**正弦**：同样分部，取 $dv = \sin \lambda x dx \Longrightarrow v = -\cos \lambda x/\lambda$：

$$\int_a^b f(x)\sin\lambda x\,dx = \Big[-\frac{f(x)\cos\lambda x}{\lambda}\Big]_a^b + \frac1\lambda\int_a^b f'(x)\cos\lambda x\,dx$$

$$\Big \vert\int_a^b f\sin\lambda x\,dx\Big \vert \le \frac{\vert f(a)\vert+\vert f(b)\vert}{\lambda} + \frac1\lambda\int_a^b \vert f'(x)\vert dx = \frac{M}{\lambda}$$

## (b) 取极限

由 (a)，两个积分都被 $M/\lambda$ 夹在中间：

$$0 \le \Big \vert\int_a^b f\cos\lambda x\,dx\Big \vert \le \frac{M}{\lambda}\to 0\quad(\lambda\to+\infty)$$

由夹逼定理，两个极限都是 0。∎

---

# Question 7

设 $f: [0, 1] \to [0, 1]$ 连续可导，$f(0) = 0$、$f(1) = 1$、$f' > 0$，$g = f^{-1}$（于是 $g: [0, 1]\to [0, 1]$，$g(0) = 0$、$g(1) = 1$，且 $g' = 1/f'(g) > 0$，见 Thm 2.3.2）。

## (a) $\int_{0}^{1}f + \int_{0}^{1}g = 1$

在 $\int_{0}^{1} g(x)dx$ 中作换元 $x = f(t)$（Thm 2.1.15，g 单调保证合法），$t: 0 \to 1$，$dx = f'(t)dt$：

$$\int_0^1 g(x)dx = \int_0^1 g(f(t))f'(t)dt = \int_0^1 t f'(t)dt$$

分部积分：

$$= \big[tf(t)\big]_0^1 - \int_0^1 f(t)dt = 1 - \int_0^1 f(t)dt$$

故两积分之和为 1。∎

（几何解释：曲线 $y = f(x)$ 下方面积 + 左方面积 = 单位正方形面积。）

## (b) $\int_{0}^{1}(f - x)^{2} = \int_{0}^{1}(g - x)^{2}$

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

# Question 8

记 $I_{n} = \int_{0}^{\pi/2} \sin^{n}x dx$。由分部积分得递推（L32 p16–19，Ex 2.5.3）

$$I_n = \frac{n-1}{n}I_{n-2},\qquad I_0 = \frac{\pi}{2},\ I_1 = 1$$

$$I_{2m} = \frac{(2m-1)!!}{(2m)!!}\cdot\frac{\pi}{2},\qquad I_{2m+1} = \frac{(2m)!!}{(2m+1)!!}$$

**先化简 $P_{n}$**：

$$P_n = \prod_{k=1}^{n}\frac{(2k)^2}{(2k-1)(2k+1)} = \frac{[(2n)!!]^2}{(2n-1)!!\,(2n+1)!!} = \frac{[(2n)!!]^2}{[(2n-1)!!]^2(2n+1)}$$

这正是 L32 p21 定义的 **$A_{n}$**。

## (a) $P_{n} < \pi/2$ 且 $P_{n} \to \pi/2$

在 $(0, \pi/2)$ 上 $\sin^{2n+1}x < \sin^{2n}x < \sin^{2n - 1}x$，积分得

$$I_{2n+1} < I_{2n} < I_{2n-1}$$

代入上面的闭式，第一个不等号乘开即

$$\frac{[(2n)!!]^2}{[(2n-1)!!]^2(2n+1)} < \frac{\pi}{2}\quad\Longleftrightarrow\quad P_n < \frac{\pi}{2}$$

第二个不等号给出 $\pi/2 < B_{n}$，其中 $B_{n} = [(2n)!!]^{2}/([(2n - 1)!!]^{2}\cdot 2n)$。两式相减：

$$0 < B_n - A_n = \frac{[(2n)!!]^2}{[(2n-1)!!]^2}\Big(\frac{1}{2n}-\frac{1}{2n+1}\Big) = \frac{A_n}{2n} < \frac{\pi}{4n}$$

（最后一步用 $A_{n} < \pi/2$。）于是 $A_{n} < \pi/2 < B_{n}$ 且 $B_{n} - A_{n} \to 0$，夹逼得

$$\lim_{n\to\infty}P_n = \lim A_n = \frac{\pi}{2}$$

∎

## (b) $\lim n(\pi/2 - P_{n}) = \pi/8$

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

# Question 9（Extra）$\int_{0}^{1} \ln(1+x)/(1+x^{2})dx$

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

# Question 10（Extra）

求所有连续 $f: (0, \infty) \to \mathbb{R}$ 满足 $f(xy) = f(x) + f(y)$。

**构造步骤**：

1. 取 $x = y = 1$：$f(1) = 2f(1) \Longrightarrow$ **$f(1) = 0$**。
2. 取 $y = 1/x$：$0 = f(1) = f(x) + f(1/x) \Longrightarrow$ **$f(1/x) = -f(x)$**。
3. 归纳：$f(x^{n}) = nf(x)$（$n \in \mathbb{N}$），再由 2 得对 $n \in \mathbb{Z}$ 成立。
4. 对 $m \in \mathbb{Z}$、$n \in \mathbb{N}$：$f(x^{m/n})\cdot n = f((x^{m/n})^n) = f(x^m) = mf(x)$，故 **$f(x^{m/n}) = (m/n)f(x)$**，即 $f(x^r) = rf(x)$ 对一切 $r \in \mathbb{Q}$。
5. 设 $r \in \mathbb{R}$，取有理数列 $r_{k} \to r$。由指数函数的连续性 $x^{r_{k}} \to x^r$，再用 f 的连续性：

$$f(x^r) = \lim_k f(x^{r_k}) = \lim_k r_k f(x) = r f(x)$$

6. 特取 $x = e$、$r = \ln u$（$u > 0$）：$u = e^{\ln u}$，故

$$f(u) = f\big(e^{\ln u}\big) = (\ln u)\,f(e)$$

**结论**：设 $c = f(e)$，则 **$f(x) = c\cdot \ln x$**，$c \in \mathbb{R}$ 任意。

**验证**：$c\cdot \ln(xy) = c(\ln x + \ln y)$，且连续，确实满足。∎

（连续性不可省：不连续时可用 Hamel 基构造病态解。本题的全部内容就是“ln 是唯一（相差常数倍的）连续对数型函数”，对应 L23 p9 Thm 2.3.4 的一套运算律。）

---

# Question 11（Extra）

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

## 另解：代换 f = g·sin x（更顺眼，等价于上面的配方）

令 $g = f/\sin x$（端点补定义 $g(0) = f'(0)$、$g(\pi) = -f'(\pi)$；$f \in C^{1}$ 保证 g 在 $[0, \pi]$ 连续）。则 $f' = g' \sin + g \cos$，且

$$f' - f\cot x = g'\sin x$$

（所以两个方法是同一个恒等式。）直接算：

$$\int_0^\pi (f')^2 = \int (g'\sin + g\cos)^2 = \int (g')^2\sin^2 + 2\int gg'\sin\cos + \int g^2\cos^2$$

中间项分部积分（$2gg' = (g^{2})'$，边界 $g^{2}\sin\cdot \cos \to 0$）：

$$2\int_0^\pi gg'\sin\cos\,dx = -\int_0^\pi g^2\cos 2x\,dx$$

代回，用 $\cos^{2} - \cos 2x = \sin^{2}$：

$$\int_0^\pi (f')^2 = \int_0^\pi \sin^2x\,(g')^2\,dx + \int_0^\pi f^2\,dx \;\ge\; \int_0^\pi f^2\,dx$$

取等 $\Longleftrightarrow g' \equiv 0 \Longleftrightarrow f = C \sin x$。∎

## 为什么纯正的 Cauchy–Schwarz 拿不到最优常数

由 $\int_{0}^\pi f' = 0$ 可写 $f(x) = \int_{0}^\pi K(x, t)f'(t)dt$，$K = 1 - x/\pi$（$t \le x$）、$- x/\pi$（$t > x$）。逐点用 C–S：$f(x)^{2} \le (x(\pi - x)/\pi)\cdot \int f'^{2}$，积分得 $\int f^{2} \le (\pi^{2}/6)\int f'^{2} \approx 1.64\cdot \int f'^{2}$——真命题但不是要证的。朴素版 $f(x)^{2} \le x\int_{0}^{x}(f')^{2}$ 更差（$\pi^{2}/2$）。C–S 的取等条件（$f'$ 与核成比例）与 sin x 不匹配，原理上压不到常数 1；必须用上面的配平/代换（即"证柯西的手法"本身，L17 p13–14）。

---

## 附：与讲义的对应

| 题 | 主讲义 |
|---|---|
| Q1(a)(b)(c)(e) | L19 p20–24、p31（分部）+ L34 p11–14、p20–54（部分分式） |
| Q1(d)(h) | L32 p10–15（e^{ax}cos bx）、p16–19（$I_{n}$ 递推） |
| Q1(f)(g) | L33 p3–5、p13–20（三角代换）+ L32 p6–9 |
| Q2 | L12 p5（Ex 1.2.34 单调性）、L22 p9–23（Lemma 2.3.1、Thm 2.3.2）、L5 p26–27（IVT） |
| Q3 | L20 p12–15（面积）、p39–45（垫圈）、p46–55（柱壳） |
| Q4 | L21 p7–13（弧长）、p20–36（旋转面） |
| Q5 | L20 p26–33（切片法）、p31（祖暅原理） |
| Q6 | L19 p31（定积分分部）、L17 p7–8（比较定理与 $abs(\int f) \le \int abs(f)$） |
| Q7 | L19 p10（换元）、p31（分部）、L22 p9（反函数） |
| Q8 | L32 p16–24（递推 + Wallis）、L17 p13（Cauchy 不等式） |
| Q9 | L19 p10（换元）、L22 p32（arctan）、L23 p9（对数律） |
| Q10 | L23 p3、p9（ln 的定义与运算律） |
| Q11 | L19 p20–31（分部）+ L17 p13–14（配方法） |

---

# Thomas Textbook Exercises（答案与过程）

## Exercises 5.5（换元法求不定积分）

### #22  $\int 2\sin x\cos^3 x\,dx$

令 $u=\cos x$，$du=-\sin x\,dx$：

$$\int 2\sin x\cos^3x\,dx = -2\int u^3\,du = -\frac{u^4}{2}+C = -\frac{\cos^4 x}{2}+C$$

（等价形式：令 $u=\sin x$，得 $\sin^2x-\dfrac{\sin^4x}{2}+C$，两者差常数。）

### #38  $\int\sqrt{\dfrac{x-1}{x^5}}\,dx$

被积函数 $=(x-1)^{1/2}x^{-5/2}$。令 $w=\dfrac{1}{x}$，$dx=-\dfrac{dw}{w^2}$：

$$(x-1)^{1/2}x^{-5/2}dx = \Big(\frac{1-w}{w}\Big)^{1/2}w^{5/2}\cdot\Big(-\frac{dw}{w^2}\Big) = -\sqrt{1-w}\,dw$$

$$\int\sqrt{\frac{x-1}{x^5}}\,dx = -\int(1-w)^{1/2}dw = \frac{2}{3}(1-w)^{3/2}+C = \boxed{\frac{2}{3}\Big(\frac{x-1}{x}\Big)^{3/2}+C}$$

（求导验证：$\dfrac{d}{dx}\Big[\dfrac23\big(\tfrac{x-1}{x}\big)^{3/2}\Big] = \big(\tfrac{x-1}{x}\big)^{1/2}\cdot\dfrac{1}{x^2} = \sqrt{\tfrac{x-1}{x^5}}$ ✓）

## Exercises 5.6（定积分换元与面积）

### #18  $\displaystyle\int_{\pi}^{3\pi/2}\cot^5\!\frac{u}{6}\,\sec^2\!\frac{u}{6}\,du$

令 $w=\tan(u/6)$，$dw=\frac16\sec^2(u/6)du$，$\cot^5=w^{-5}$：

$$6\int w^{-5}dw = -\frac{6}{4}w^{-4} = -\frac32\cot^4\frac{u}{6}$$

代限：$u=3\pi/2$ 时 $u/6=\pi/4$，$\cot^4=1$；$u=\pi$ 时 $u/6=\pi/6$，$\cot^4=(\sqrt3)^4=9$：

$$-\frac32\cdot 1-\Big(-\frac32\cdot 9\Big) = \boxed{12}$$

### #48  $y=x^2\sqrt{a^2-x^2}$（$a>0$）与 $y=0$ 围成区域的面积

曲线在 $[-a,a]$ 上非负，关于 $y$ 轴对称：

$$A = \int_{-a}^{a}x^2\sqrt{a^2-x^2}\,dx = 2\int_0^a x^2\sqrt{a^2-x^2}\,dx$$

令 $x=a\sin\theta$：$=2a^4\displaystyle\int_0^{\pi/2}\sin^2\theta\cos^2\theta\,d\theta = 2a^4\cdot\frac{\pi}{16} = \boxed{\dfrac{\pi a^4}{8}}$

（$\int_0^{\pi/2}\sin^2\cos^2 = \pi/16$ 即 HW7 Q1(h) 的同类 Wallis 结果。）

### #88  证明 $\displaystyle\int_x^{xy}\frac{dt}{t}=\int_1^y\frac{dt}{t}$（$x,y>0$）

左端令 $t=xu$，$dt=x\,du$：$t=x$ 时 $u=1$，$t=xy$ 时 $u=y$：

$$\int_x^{xy}\frac{dt}{t} = \int_1^y\frac{x\,du}{xu} = \int_1^y\frac{du}{u} = \int_1^y\frac{dt}{t} \qquad\blacksquare$$

（几何意义：$\ln$ 的加法性质 $\ln(xy)=\ln x+\ln y$ 的积分版。）

## Chapter 5 Practice Exercises

### #40  $\displaystyle\int\Big(\frac{2}{\sqrt[3]{3u+\pi}}-3\csc^2(3u+\pi)\Big)du$

$$\int 2(3u+\pi)^{-1/3}du = \frac{2\cdot(3u+\pi)^{2/3}}{2/3\cdot 3} = (3u+\pi)^{2/3},\qquad \int 3\csc^2(3u+\pi)du = -\cot(3u+\pi)$$

$$\boxed{(3u+\pi)^{2/3}+\cot(3u+\pi)+C}$$

### #52  $\displaystyle\int_0^2\frac{dr}{\sqrt[3]{(9+7r)^2}}$

$\displaystyle\int(9+7r)^{-2/3}dr = \frac{3}{7}(9+7r)^{1/3}$，代限：

$$\frac37\Big(\sqrt[3]{23}-\sqrt[3]{9}\Big) \approx 0.32734$$

## Chapter 5 Additional and Advanced Exercises

### #22  用 $\lim\limits_{n\to\infty}\frac1n\sum_{k=1}^n f\!\big(\frac kn\big)=\int_0^1 f(x)\,dx$ 求极限

- **(a)** $\dfrac{1}{n^2}(2+4+\cdots+2n) = \dfrac1n\displaystyle\sum_{k=1}^n\frac{2k}{n} \to \int_0^1 2x\,dx = \boxed{1}$
- **(b)** $\dfrac{1}{n^{16}}\displaystyle\sum_{k=1}^n k^{15} = \dfrac1n\sum_{k=1}^n\Big(\frac kn\Big)^{15} \to \int_0^1 x^{15}dx = \boxed{\dfrac{1}{16}}$
- **(c)** $\dfrac1n\displaystyle\sum_{k=1}^n\sin\frac{k\pi}{n} \to \int_0^1\sin(\pi x)\,dx = \Big[-\frac{\cos\pi x}{\pi}\Big]_0^1 = \boxed{\dfrac{2}{\pi}}$
- **(d)** $\dfrac{1}{n^{17}}\displaystyle\sum_{k=1}^n k^{15} = \dfrac{1}{n^2}\cdot\Big[\dfrac{1}{n^{16}}\sum k^{15}\Big] \to 0\cdot\dfrac{1}{16} = \boxed{0}$
- **(e)** $\dfrac{1}{n^{15}}\displaystyle\sum_{k=1}^n k^{15} = n\cdot\Big[\dfrac{1}{n^{16}}\sum k^{15}\Big] \to \infty\cdot\dfrac{1}{16} = \boxed{+\infty}$（发散）

## Exercises 6.1（截面/圆盘/垫圈体积）

### #18  区域 $y=\sin x\cos x$，$0\le x\le\pi/2$，绕 $x$ 轴

圆盘法：

$$V=\pi\int_0^{\pi/2}\sin^2x\cos^2x\,dx = \pi\cdot\frac{\pi}{16} = \boxed{\dfrac{\pi^2}{16}}$$

### #34  区域（$x=\tan y$ 与 $y$ 轴之间，$0\le y\le\pi/4$）绕 $y$ 轴

垫圈（实为圆盘，内半径 0）：

$$V=\pi\int_0^{\pi/4}\tan^2y\,dy = \pi\big[\tan y-y\big]_0^{\pi/4} = \pi\Big(1-\frac{\pi}{4}\Big) = \boxed{\pi-\dfrac{\pi^2}{4}}$$

## Exercises 6.2（柱壳体积）

### #14  $g(x)=\dfrac{\tan^2x}{x}$（$0<x\le\pi/4$，$g(0)=0$）

**(a)** 由定义，$0<x\le\pi/4$ 时 $x\,g(x)=\tan^2x$（$x=0$ 处两边同为 0）。

**(b)** 绕 $y$ 轴柱壳（半径 $x$、高 $g(x)$）：

$$V=2\pi\int_0^{\pi/4}x\cdot\frac{\tan^2x}{x}\,dx = 2\pi\int_0^{\pi/4}\tan^2x\,dx = 2\pi\big[\tan x-x\big]_0^{\pi/4} = \boxed{2\pi-\dfrac{\pi^2}{2}}$$

（要点：$xg(x)$ 恰好把讨厌的 $1/x$ 消掉——这正是题目定义 $g$ 时除以 $x$ 的用意。）

### #40  区域（$y=x^2$ 上方、$y=-x^4$ 下方，$-1\le x\le 1$，见图）绕 $y$ 轴

讨论题，答案是"哪些方法可行、各要几个积分"：

- **柱壳法：1 个积分。** 区域关于 $y$ 轴对称、横跨转轴——由对称性整个区域转出的立体等于右半（$0\le x\le1$）转出的立体（两侧竖条扫过同一环带，全区间积分会重复计数）：

$$V=2\pi\int_0^1 x\big(x^2-(-x^4)\big)dx = 2\pi\Big(\frac14+\frac16\Big) = \frac{5\pi}{6}$$

- **垫圈法：2 个积分。** 内半径公式在 $y=0$ 处换挡：$y\in[0,1]$ 时内半径 $\sqrt y$，$y\in[-1,0]$ 时内半径 $\sqrt{-y}$（来自 $y=-x^4$），外半径恒为 1：

$$V=\pi\int_{-1}^0\big(1-\sqrt{-y}\big)dy+\pi\int_0^1(1-y)\,dy = \frac{\pi}{3}+\frac{\pi}{2} = \frac{5\pi}{6}\ \checkmark$$

- **圆盘法：不可用**（区域不贴着转轴，截面是环不是盘）。

结论：两种方法都行，柱壳 1 个积分更省事；数值 $5\pi/6\approx2.618$。

## Exercises 6.3（弧长）

### #12  $y=\displaystyle\int_{-2}^{x}\sqrt{3t^4-1}\,dt$，$-2\le x\le-1$

由微积分基本定理 $y'=\sqrt{3x^4-1}$，于是

$$\sqrt{1+(y')^2} = \sqrt{1+3x^4-1} = \sqrt3\,x^2$$

（$x^2\ge0$，开方不带绝对值。）所以

$$L=\int_{-2}^{-1}\sqrt3\,x^2dx = \sqrt3\Big[\frac{x^3}{3}\Big]_{-2}^{-1} = \sqrt3\cdot\frac{-1+8}{3} = \boxed{\dfrac{7\sqrt3}{3}}$$

### #24  星形线 $x^{2/3}+y^{2/3}=1$ 的周长

第一象限部分 $y=(1-x^{2/3})^{3/2}$，$y' = -x^{-1/3}(1-x^{2/3})^{1/2}$：

$$1+(y')^2 = 1+\frac{1-x^{2/3}}{x^{2/3}} = \frac{1}{x^{2/3}} \;\Longrightarrow\; \sqrt{1+(y')^2} = x^{-1/3}$$

四分之一弧在 $x=\sqrt2/4$（即 $2^{-3/2}$，与直线 $y=x$ 的交点）处对称地分成两半，取右半：

$$\int_{\sqrt2/4}^{1}x^{-1/3}dx = \frac32\Big[x^{2/3}\Big]_{2^{-3/2}}^{1} = \frac32\Big(1-2^{-1}\Big) = \frac34$$

乘 8（每象限 2 半、共 4 象限）：

$$L = 8\cdot\frac34 = \boxed{6}$$

## Exercises 6.4（旋转曲面面积）

### #22  $y=\dfrac13(x^2+2)^{3/2}$，$0\le x\le\sqrt2$，绕 $y$ 轴

$y'=x\sqrt{x^2+2}$，关键完全平方：

$$1+(y')^2 = 1+x^2(x^2+2) = (x^2+1)^2 \;\Longrightarrow\; ds=(x^2+1)\,dx$$

绕 $y$ 轴：$S=\displaystyle\int 2\pi x\,ds = 2\pi\int_0^{\sqrt2}x(x^2+1)dx = 2\pi\Big[\frac{x^4}{4}+\frac{x^2}{2}\Big]_0^{\sqrt2} = 2\pi(1+1) = \boxed{4\pi}$

### #28  切面包：球面上的"皮"只依赖弧段宽度 $h$

半圆 $y=\sqrt{r^2-x^2}$，$y'=-x/\sqrt{r^2-x^2}$：

$$1+(y')^2 = \frac{r^2-x^2+x^2}{r^2-x^2} = \frac{r^2}{r^2-x^2},\qquad ds = \frac{r\,dx}{\sqrt{r^2-x^2}}$$

弧段在 $[a,a+h]$ 上方，绕 $x$ 轴扫出的面积：

$$S=\int_a^{a+h}2\pi y\,ds = \int_a^{a+h}2\pi\sqrt{r^2-x^2}\cdot\frac{r}{\sqrt{r^2-x^2}}\,dx = 2\pi r\int_a^{a+h}dx = \boxed{2\pi r h}$$

$a$ 消失了——面积只依赖 $h$，与弧段位置无关。这就是"等宽切片等量皮"的证明：整球 $4\pi r^2$ 均匀分配给每个宽度 $h$ 的切片（$\pi r^2$ 每单位宽度）。

---

## 答案速查（Thomas 部分）

| 题号 | 答案 |
|---|---|
| 5.5 #22 | $- \cos^{4}x/2 + C$（等价 $\sin^{2}x - \sin^{4}x/2 + C$） |
| 5.5 #38 | $(2/3)\cdot [(x - 1)/x]^{3/2} + C$ |
| 5.6 #18 | 12 |
| 5.6 #48 | $\pi a^{4}/8$ |
| 5.6 #88 | 换元 $t = xu$ 即得（证毕） |
| Practice #40 | $(3u+\pi)^{2/3} + \cot(3u+\pi) + C$ |
| Practice #52 | $(3/7)(\sqrt{23} - \sqrt{9}) \approx 0.3273$ |
| Additional #22 | $(a) 1 (b) 1/16 (c) 2/\pi (d) 0 (e)$ 发散到 $+\infty$ |
| 6.1 #18 | $\pi^{2}/16$ |
| 6.1 #34 | $\pi - \pi^{2}/4$ |
| 6.2 #14 | (a) 逐点定义；$(b) 2\pi - \pi^{2}/2$ |
| 6.2 #40 | 柱壳 1 个积分、垫圈 2 个、圆盘不可用；$V = 5\pi/6$ |
| 6.3 #12 | $7\sqrt{3}/3$ |
| 6.3 #24 | 6 |
| 6.4 #22 | $4\pi$ |
| 6.4 #28 | $2\pi rh$，与位置 a 无关（证毕） |
