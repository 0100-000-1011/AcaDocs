# MAT1011 HW8 解答（截止 11-12 18:00）

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

## 答案速查

| 题 | 答案 |
|---|---|
| Q1(a) | $a_{1} = -1$，$a_{2} = 1$ |
| Q1(b) | $b_{2} = -1/8$ |
| Q1(c) | $c_{2} = 1$，$c_{3} = 2$ |
| Q2(a) | $\pi/12 - 1/6 + (\ln2)/6$ |
| Q2(b) | $\pi/3 - \sqrt{3}/2$ |
| Q3(a) | $\pi/12 + \sqrt{3}/2 - 1$ |
| Q3(b) | $15/32 + (\ln2)/2$ |
| Q3(c) | $\pi/6$ |
| Q3(d) | $\ln[(2+\sqrt{5})/(1+\sqrt{2})]$ |
| Q4(a) | $2(\sqrt{2} - 1) - 2\ln[(1+\sqrt{2})/2]$ |
| Q4(b) | 2/35 |
| Q4(c) | $\pi^{3}/192$ |
| Q5 | 证明题（MVT 一行流，见正文） |
| Q6 | 证明题（两个辅助函数 + 导数链，见正文） |
| Q7 | 间断点 $= \{1/n : n \ge 2\}$（全是可去间断），可积，$\int_{0}^{x}f = x^{2}$ |
| Q8 | 证明题（中点 Taylor + 一致放界，误差 $\le M/(24n^{2})$） |
| Q9 | 界 $= 2\arctan(1/2) - \pi/4 = \arctan(1/7)$ |
| Q10 | 证明题（好分割开方 $+ [0, \delta]$ 单独处理） |

---

# Question 1

## (a)  $1/(1+x) = 1 + a_{1}x + a_{2}x^{2} + O(x^{3})$

直接乘开验证：$(1+x)(1-x+x^2) = 1 + x^3$，所以

$$\frac{1}{1+x} = 1 - x + x^2 - \frac{x^3}{1+x}$$

当 $\vert x\vert \le \tfrac12$ 时 $\Big\vert\dfrac{x^3}{1+x}\Big\vert \le 2\vert x\vert^3$，故余项是 $O(x^3)$。

$$\boxed{a_1 = -1,\qquad a_2 = 1}$$

## (b)  $\sqrt{1+x} = 1 + x/2 + b_{2}x^{2} + o(x^{2})$

有理化直接算系数：

$$\frac{\sqrt{1+x}-1-\dfrac{x}{2}}{x^2} = \frac{(1+x)-\Big(1+\dfrac{x}{2}\Big)^2}{x^2\Big(\sqrt{1+x}+1+\dfrac{x}{2}\Big)} = \frac{-\dfrac{x^2}{4}}{x^2\Big(\sqrt{1+x}+1+\dfrac{x}{2}\Big)} \longrightarrow \frac{-1/4}{2} = -\frac18$$

所以 $\sqrt{1+x} = 1 + \dfrac x2 - \dfrac{x^2}{8} + o(x^2)$。

$$\boxed{b_2 = -\frac18}$$

## (c)  $\sin^{2}(x + x^{2}\sin(1/x)) = c_{2}x^{2} + c_{3}x^{3}\sin(1/x) + o(x^{3})$

**第一步：先展开内层 $u := x + x^2\sin\frac1x$。** $u = x + O(x^2)$，故 $u = O(x)$ 且 $u \to 0$。

**第二步：外层 $\sin^{2}$。** 由 $\sin t = t + O(t^3)$（L30），

$$\sin^2 u = \big(t + O(t^3)\big)^2\Big\vert_{t=u} = u^2 + O(u^4) = u^2 + O(x^4) = u^2 + o(x^3)$$

（$O(u^4) = O(x^4) = o(x^3)$ 这一步是关键——$u = O(x)$ 把外层余项压到 $o(x^3)$。）

**第三步：平方展开 $u^2$。**

$$u^2 = \Big(x + x^2\sin\tfrac1x\Big)^2 = x^2 + 2x^3\sin\tfrac1x + x^4\sin^2\tfrac1x$$

末项 $\vert x^4\sin^2(1/x)\vert \le x^4 = o(x^3)$。合并：

$$\sin^2\Big(x + x^2\sin\tfrac1x\Big) = \underbrace{x^2}_{c_2x^2} + \underbrace{2x^3\sin\tfrac1x}_{c_3x^3\sin(1/x)} + o(x^3)$$

**$$\boxed{c_2 = 1,\qquad c_3 = 2}$$**

**唯一性（写上更稳）。** 设 $(c_2,c_3)$ 与 $(c_2',c_3')$ 都可行，相减得

$$(c_2-c_2')x^2 + (c_3-c_3')x^3\sin\tfrac1x = o(x^3)$$

除以 $x^3$，沿 $x_k = \dfrac{1}{2k\pi+\pi/2}$（此处 $\sin(1/x_k)=1$）取极限：第一项 $(c_2-c_2')/x_k$ 发散，除非 $c_2 = c_2'$；随后 $(c_3-c_3')\cdot 1 \to 0$ 强迫 $c_3 = c_3'$。

**概念点（这题真正考的）**：$f(x)=\sin^2\big(x + x^2\sin(1/x)\big)$ 在 $0$ 处**一阶可导但二阶不可导**，展开照样存在：

- $f'(0)$ 存在：$\dfrac{f(x)}{x} = x\Big(1 + x\sin\tfrac1x\Big)^2\Big(\dfrac{\sin u}{u}\Big)^2 \to 0$，故 $f'(0) = 0$；
- $f''(0)$ **不存在**：对 $x \ne 0$，$f'(x) = \sin(2u)\cdot u'$，其中 $u' = 1 + 2x\sin\frac1x - \cos\frac1x$，而 $\sin(2u) = 2x + 2x^2\sin\frac1x + O(x^3)$，于是

$$\frac{f'(x)}{x} = 2 - 2\cos\tfrac1x + 4x\sin\tfrac1x - 2x\sin\tfrac1x\cos\tfrac1x + o(1)$$

沿 $x_k = \dfrac{1}{2k\pi}$（$\cos(1/x_k)=1$）趋于 $2$，沿 $x_k = \dfrac{1}{(2k+1)\pi}$（$\cos = -1$）趋于 $4$——极限不存在，$f''(0)$ 不存在。

但展开 $f(x) = x^2 + 2x^3\sin(1/x) + o(x^3)$ 照样成立——**展开的定义（L30 p3–16）不要求二阶可导**，系数靠余项定义逐个钉死，不必（也不能）靠求导。$x^2$ 的系数 $1$ 只是二阶 Peano 导数，不是 $f''(0)$。

---

# Question 2

## (a)  $\int_{0}^{1} x^{2} \arctan x dx$

分部积分（$u = \arctan x$，$dv = x^2dx$，$v = x^3/3$）：

$$I = \Big[\frac{x^3}{3}\arctan x\Big]_0^1 - \frac13\int_0^1 \frac{x^3}{1+x^2}dx = \frac{\pi}{12} - \frac13\int_0^1\Big(x - \frac{x}{1+x^2}\Big)dx$$

$$\int_0^1\frac{x^3}{1+x^2}dx = \frac12 - \frac{\ln 2}{2} \;\Longrightarrow\; I = \frac{\pi}{12} - \frac16 + \frac{\ln 2}{6} \approx 0.210657$$

$$\boxed{\dfrac{\pi}{12} - \dfrac16 + \dfrac{\ln 2}{6}}$$

## (b)  $\int_{0}^{1} x^{2}/\sqrt{4 - x^{2}} dx$

三角代换（L33 p20–21 Ex 2.5.6(a) 同题）：$x = 2\sin t$，$t: 0 \to \pi/6$，$dx = 2\cos t\,dt$，$\sqrt{4-x^2} = 2\cos t$（$t\in[0,\pi/6]$ 上恒正）：

$$I = \int_0^{\pi/6} \frac{4\sin^2 t}{2\cos t}\cdot 2\cos t\,dt = 4\int_0^{\pi/6}\sin^2 t\,dt = 4\Big[\frac t2 - \frac{\sin 2t}{4}\Big]_0^{\pi/6} = \frac{\pi}{3} - \frac{\sqrt3}{2}$$

$$\boxed{\dfrac{\pi}{3} - \dfrac{\sqrt3}{2}} \approx 0.181172$$

---

# Question 3

## (a)  $\int_{0}^{1/2} \arcsin x dx$

分部（$u=\arcsin x$，$dv=dx$）：

$$I = \Big[x\arcsin x\Big]_0^{1/2} - \int_0^{1/2}\frac{x}{\sqrt{1-x^2}}dx = \frac{\pi}{12} + \Big[\sqrt{1-x^2}\Big]_0^{1/2} = \frac{\pi}{12} + \frac{\sqrt3}{2} - 1$$

$$\boxed{\dfrac{\pi}{12} + \dfrac{\sqrt3}{2} - 1} \approx 0.127825$$

## (b)  $\int_{0}^{\ln2} \cosh^{2}x dx$

倍角恒等式（L27 p7）：$\cosh^2 x = \dfrac{\cosh 2x + 1}{2}$：

$$I = \Big[\frac{\sinh 2x}{4} + \frac x2\Big]_0^{\ln 2} = \frac{\sinh(2\ln 2)}{4} + \frac{\ln 2}{2}$$

$\sinh(2\ln2) = \dfrac{4 - 1/4}{2} = \dfrac{15}{8}$，所以

$$\boxed{\dfrac{15}{32} + \dfrac{\ln 2}{2}} \approx 0.815324$$

## (c)  $\int_{0}^{1} dx/\sqrt{3+2x - x^{2}}$

**配方**：$3+2x-x^2 = 4-(x-1)^2$。令 $u = \dfrac{x-1}{2}$，$dx = 2\,du$：

$$I = \int_0^1 \frac{dx}{\sqrt{4-(x-1)^2}} = \Big[\arcsin\frac{x-1}{2}\Big]_0^1 = \arcsin 0 - \arcsin\Big(-\frac12\Big) = \boxed{\dfrac{\pi}{6}}$$

## (d)  $\int_{0}^{1} dx/\sqrt{x^{2}+2x+2}$

**配方**：$x^2+2x+2 = (x+1)^2 + 1$。这是 $\int \frac{du}{\sqrt{u^2+1}} = \ln\big(u+\sqrt{u^2+1}\big)$（L32 p7 公式 20）：

$$I = \Big[\ln\big(x+1+\sqrt{x^2+2x+2}\big)\Big]_0^1 = \ln(2+\sqrt5) - \ln(1+\sqrt2)$$

$$\boxed{\ln\dfrac{2+\sqrt5}{1+\sqrt2}} \approx 0.562262$$

**另解（双曲代换，更直接）**：令 $\sinh t = x+1$，则 $dx = \cosh t\,dt$ 且 $\sqrt{(x+1)^2+1} = \cosh t$，被积函数化成 $1$，$I = t\big\vert_{t_0}^{t_1}$。反解 $\sinh t = c$ 时注意两点：① $e^t - e^{-t} = 2c$（**别丢因子 2**），即 $e^{2t} - 2ce^t - 1 = 0$；② 解出的是 $e^t = c + \sqrt{c^2+1}$，还要取对数才得 $t = \ln(c+\sqrt{c^2+1})$。端点：$t_1 = \ln(2+\sqrt5)$，$t_0 = \ln(1+\sqrt2)$，答案相同。

---

# Question 4

## (a)  $\int_{0}^{1} dx/(1+\sqrt{1+x})$

有理化代换：$t = \sqrt{1+x}$，$x = t^2-1$，$dx = 2t\,dt$，$t: 1 \to \sqrt2$：

$$I = \int_1^{\sqrt2}\frac{2t}{1+t}dt = 2\int_1^{\sqrt2}\Big(1 - \frac{1}{1+t}\Big)dt = 2\Big[t - \ln(1+t)\Big]_1^{\sqrt2}$$

$$= 2(\sqrt2 - 1) - 2\ln\frac{1+\sqrt2}{2} \approx 0.451974$$

$$\boxed{2(\sqrt2-1) - 2\ln\dfrac{1+\sqrt2}{2}}$$

## (b)  $\int_{0}^{\pi/2} \sin^{3}x \cos^{4}x dx$

奇次幂技巧：$u = \cos x$，$du = -\sin x\,dx$，$\sin^2x = 1-u^2$：

$$I = \int_0^1 (1-u^2)u^4\,du = \frac15 - \frac17 = \boxed{\dfrac{2}{35}}$$

## (c)  $\int_{-1}^{1} (\arctan x)^{2} / [(1+x^{2})(1+e^{\arctan x})] dx$

**两步对称化。** 第一步 $t = \arctan x$（$dt = \frac{dx}{1+x^2}$，$t: -\frac\pi4 \to \frac\pi4$）：

$$I = \int_{-\pi/4}^{\pi/4} \frac{t^2}{1+e^t}\,dt$$

第二步用 $f(t) + f(-t)$（$f(t) = \frac{t^2}{1+e^t}$）：

$$\frac{1}{1+e^t} + \frac{1}{1+e^{-t}} = \frac{1}{1+e^t} + \frac{e^t}{1+e^t} = 1 \;\Longrightarrow\; f(t)+f(-t) = t^2$$

所以

$$I = \int_0^{\pi/4}\big[f(t)+f(-t)\big]dt = \int_0^{\pi/4} t^2\,dt = \frac{1}{3}\Big(\frac\pi4\Big)^3 = \boxed{\dfrac{\pi^3}{192}} \approx 0.161491$$

---

# Question 5

设 $f$ 在包含 0 的开区间内可导，$a\in\mathbb R$。记

$$F(x) := f(x) - f(0) - ax, \qquad F(0) = 0,\quad F'(x) = f'(x) - a$$

## (a)  $f'(x) = a + O(x^{2}) \Longrightarrow f(x) = f(0) + ax + O(x^{3})$

$O(x^2)$ 的定义：存在 $\delta, C > 0$ 使 $\vert f'(t) - a\vert = \vert F'(t)\vert \le Ct^2$ 对 $0 < \vert t\vert < \delta$ 成立。

对 $\vert x\vert < \delta$，$x \ne 0$，在 $[0,x]$（或 $[x,0]$）上用 **MVT**：存在 $\xi$ 严格介于 $0$ 与 $x$ 之间，使

$$F(x) = F(x) - F(0) = F'(\xi)\,x$$

于是

$$\vert F(x)\vert = \vert F'(\xi)\vert\,\vert x\vert \le C\xi^2\vert x\vert \le C x^2\vert x\vert = C\vert x\vert^3$$

（用 $\xi^2 \le x^2$。）即 $F(x) = O(x^3)$，故

$$f(x) = f(0) + ax + O(x^3)\qquad\blacksquare$$

## (b)  $f'(x) = a + o(x^{2}) \Longrightarrow f(x) = f(0) + ax + o(x^{3})$

$o(x^2)$ 的定义：$\varphi(t) := \dfrac{F'(t)}{t^2} \to 0$（$t\to 0$，$t\ne 0$）。

同样由 MVT：$F(x) = F'(\xi_x)\,x$，$\xi_x$ 介于 $0$ 与 $x$ 之间。则

$$\Big\vert\frac{F(x)}{x^3}\Big\vert = \Big\vert\frac{F'(\xi_x)}{\xi_x^2}\Big\vert\cdot\Big(\frac{\xi_x}{x}\Big)^2 \le \Big\vert\varphi(\xi_x)\Big\vert$$

当 $x\to 0$ 时 $\xi_x \to 0$（且 $\xi_x \ne 0$），故 $\vert\varphi(\xi_x)\vert \to 0$，即 $F(x)/x^3 \to 0$：

$$f(x) = f(0) + ax + o(x^3)\qquad\blacksquare$$

**备注**：这题只假设 $f$ 可导（没说 $f'$ 连续），所以不能直接写 $\int_0^x(f'-a)$——FTC 未必适用；MVT 一行流不需要任何积分理论。若加设 $f'\in C^0$，也可以走 $\int_0^x O(t^2)dt = O(x^3)$（L29 p28–33 Ex 2.4.19），两条路都对，MVT 版假设最弱。

---

# Question 6

**证明**：对 $0 < x < \pi/2$，

$$\cos^2\frac x2 < \frac{\sin x}{x} < \frac{2+\cos x}{3}$$

注意 $\cos^2\frac x2 = \dfrac{1+\cos x}{2}$，两条不等式分别等价于

$$\text{(L)}\;\; 2\sin x > x(1+\cos x), \qquad \text{(R)}\;\; 3\sin x < x(2+\cos x)$$

**左式。** 令 $k(x) = 2\sin x - x(1+\cos x)$，则 $k(0) = 0$，

$$k'(x) = 2\cos x - (1+\cos x) + x\sin x = \cos x - 1 + x\sin x, \qquad k'(0) = 0$$

$$k''(x) = -\sin x + \sin x + x\cos x = x\cos x > 0 \quad (0 < x < \pi/2)$$

由 $k'' > 0$ 知 $k'$ 在 $[0,\pi/2]$ 严格增（Ex 1.2.42），故 $k'(x) > k'(0) = 0$；再由 Prop 1.2.9（$k' > 0$ $\Longrightarrow$ 严格增）得 $k(x) > k(0) = 0$。即 (L) 成立。

**右式。** 令 $h(x) = x(2+\cos x) - 3\sin x$，则 $h(0) = 0$，

$$h'(x) = 2 + \cos x - x\sin x - 3\cos x = 2 - 2\cos x - x\sin x, \qquad h'(0) = 0$$

$$h''(x) = 2\sin x - \sin x - x\cos x = \sin x - x\cos x, \qquad h''(0) = 0$$

$$h'''(x) = \cos x - \cos x + x\sin x = x\sin x > 0 \quad (0 < x < \pi/2)$$

链条：$h''' > 0$ $\Longrightarrow$ $h''$ 严格增 $\Longrightarrow$ $h''(x) > h''(0) = 0$ $\Longrightarrow$ $h'$ 严格增 $\Longrightarrow$ $h'(x) > 0$ $\Longrightarrow$ $h$ 严格增 $\Longrightarrow$ $h(x) > h(0) = 0$。即 (R) 成立。$\blacksquare$

（每一步"导函数 $> 0 \Longrightarrow$ 原函数严格增"都是 Prop 1.2.9；"二阶导 $> 0 \Longrightarrow$ 一阶导严格增"是 Ex 1.2.42 同款论证。）

---

# Question 7

$f$ 定义在 $[0,1]$：$f(t) = 3t$（$t = 1/n$，$n\ge 2$），否则 $f(t) = 2t$。

## 第一步：间断点恰好是 $\{1/n : n \ge 2\}$，且都是可去间断

**在 $c = 1/n$（$n \ge 2$）处**：其他例外点 $1/m$ 到 $c$ 有正距离

$$\Big\vert\frac1m - \frac1n\Big\vert = \frac{\vert m - n\vert}{mn} \ge \frac{1}{n(n+1)} > 0 \quad (m \ne n)$$

故存在 $c$ 的去心邻域不含任何 $1/m$（$m\ne n$），在其上 $f(t) = 2t$，于是

$$\lim_{t\to c} f(t) = 2c \ne 3c = f(c)$$

**可去间断**（极限存在但不等于函数值）。

**在 $t = 0$**：$\vert f(t)\vert \le 3\vert t\vert \to 0 = f(0)$，**连续**（别把 0 算进去）。

**在其余点**：同样局部地 $f = 2t$，连续。

所以间断点集恰为 $\{1/n : n \ge 2\}$，全部可去。

## 第二步：f 在 [0,1] 上 Riemann 可积（$\varepsilon–$分割论证）

$f$ 有界：$0 \le f \le 3$。由 **Thm 2.1.5**（L16 p29：可积 $\Longleftrightarrow \forall \varepsilon > 0 \exists$分割 P 使 $\Delta(P) < \varepsilon$），给定 $\varepsilon > 0$：

1. **取 $\delta = \varepsilon/12$，先处理 $[0,\delta]$**：其上 $\sup f \le 3\delta$、$\inf f = 0$，振幅 $\le 3\delta$，对 $\Delta$ 的贡献 $\le 3\delta\cdot\delta \le 3\delta = \varepsilon/4$。

2. **再处理 $[\delta, 1]$**：例外集 $E = \{1/n \in [\delta,1]\}$ 只有**有限**个点，设 $\vert E\vert = N$。把每个 $p\in E$ 用总长 $< \varepsilon/(12)$ 的小区间盖住（每个长 $\varepsilon/(12N)$）；在剩下的有限个闭区间上 $f = 2t$ **恒等**（连续且振幅为 0）。

3. 取分割 $P$：$[0,\delta]$ 一段 + 覆盖区间的端点 + 剩余区间的端点。则

$$\Delta(P) \le \underbrace{3\delta^2}_{\le \varepsilon/4} + \underbrace{3\cdot\frac{\varepsilon}{12}}_{\text{被盖住的段}} + \underbrace{0}_{\text{其余段}} < \varepsilon$$

由 Thm 2.1.5，$f$ 可积。$\blacksquare$

（这正是 L16 p62 **Ex 2.1.6(a)** 的情形：有界函数除了一列趋于 c 的点外连续 $\Longrightarrow$ 可积。上面的论证就是它的证明骨架。）

## 第三步：$\int_{0}^{x} f(t)dt = x^{2}$

令 $h := f - 2t$（可积函数之差仍可积，L17 线性）。$h$ 只在 $\{1/n : 1/n \le x\}$ 上非零（$h(1/n) = 1/n$），其余处处为 0。只要证 $\int_0^x h = 0$：

给定 $\eta > 0$，用区间覆盖例外集：取 $K$ 使 $1/K < \eta/6$，前 $K$ 个点 $1/2, \dots, 1/K$ 各用长 $\eta/(6K)$ 的区间盖住（总长 $\eta/6$），尾部 $\{1/n : n > K\} \subseteq (0, 1/K]$ 用长 $1/K < \eta/6$ 的一段盖住；总覆盖长 $< \eta/3$。取分割 $P$ 使覆盖区间的端点都是分点，则

$$0 \le S(P; \vert h\vert) = \sum_j \sup_{I_j}\vert h\vert\,\Delta x_j \le 3\cdot(\text{覆盖总长}) < \eta$$

（不在覆盖内的 $I_j$ 不含任何 $1/n$，其上 $h \equiv 0$。）由 $\eta$ 任意与 $\vert h\vert$ 可积：

$$\int_0^x \vert h\vert\,dt = 0 \;\Longrightarrow\; \Big\vert\int_0^x h\Big\vert \le \int_0^x\vert h\vert = 0$$

于是

$$\int_0^x f(t)\,dt = \int_0^x 2t\,dt + \int_0^x h(t)\,dt = x^2 + 0 = x^2 \qquad\blacksquare$$

---

# Question 8

设 $f$ 在包含 $[0,1]$ 的开区间上二次可导，$\vert f''\vert \le M$。记 $I_k = \big[\frac{k-1}{n}, \frac kn\big]$，中点 $m_k = \frac{2k-1}{2n}$。

**对每个 $x \in I_k$ 用 Taylor（Lagrange 余项，Thm 2.4.6，L30 p42–47）在中点展开**：

$$f(x) = f(m_k) + f'(m_k)(x - m_k) + \frac{f''(\xi_x)}{2}(x - m_k)^2,\qquad \xi_x \text{ 介于 } x \text{ 与 } m_k$$

**在 $I_k$ 上积分**。线性项因对称性消失：$\int_{I_k}(x - m_k)dx = 0$。于是

$$\int_{I_k} f(x)\,dx - \frac1n f(m_k) = \int_{I_k}\frac{f''(\xi_x)}{2}(x-m_k)^2 dx$$

（$\xi_x$ 依赖于 $x$ 没关系——它始终落在 $[0,1]$ 内，处处有 $\vert f''(\xi_x)\vert \le M$。）用 $\vert\int\vert \le \int\vert\cdot\vert$（L17 p8）：

$$\Big\vert\int_{I_k} f\,dx - \frac{f(m_k)}{n}\Big\vert \le \frac{M}{2}\int_{(k-1)/n}^{k/n}(x - m_k)^2dx = \frac{M}{2}\cdot\frac{1}{12n^3} = \frac{M}{24n^3}$$

（$\int_{-h/2}^{h/2} t^2 dt = h^3/12$，$h = 1/n$。）

**求和**：$\displaystyle\int_0^1 f\,dx - \frac1n\sum_{k=1}^n f(m_k) = \sum_{k=1}^n\Big[\int_{I_k}f\,dx - \frac{f(m_k)}{n}\Big]$，故

$$\Big\vert\int_0^1 f\,dx - \frac1n\sum_{k=1}^n f\Big(\frac{2k-1}{2n}\Big)\Big\vert \le \sum_{k=1}^n \frac{M}{24n^3} = \frac{M}{24n^2} \qquad\blacksquare$$

**备注**：证明骨架与 L31 p42–45 的 Ex.1（$\int f(\lambda u)$ 的 Taylor 展开）完全同款——逐点展开 + 余项用 $\vert f''\vert \le M$ 一致放界 + 积分。误差常数 $1/24$ 来自 $\int(x-m)^2 = h^3/12$ 与系数 $1/2$ 的乘积。

---

# Question 9（附加）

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

# Question 10（附加）

设 $f$ 在 $[0,1]$ 可积。证 $g(x) := f(x^2)$ 在 $[0,1]$ 可积。

**第 0 步：预备。** $f$ 可积 $\Longrightarrow$ $f$ 有界（L16）：$\vert f\vert \le B$。固定 $\varepsilon > 0$，取

$$\delta = \frac{\varepsilon}{4(B+1)}$$

**第 1 步：$[0,\delta]$ 粗界。** $g$ 在 $[0,\delta]$ 上振幅 $\le 2B$，单个区间贡献 $\le 2B\delta \le \varepsilon/2$。

**第 2 步：$[\delta^2, 1]$ 上给 f 找好分割。** $f$ 在子区间 $[\delta^2, 1]$ 上可积（可积函数在子区间上可积，L16）。由 **Thm 2.1.5**，存在分割

$$\delta^2 = q_0 < q_1 < \cdots < q_m = 1 \quad\text{使}\quad \sum_{i=1}^m \omega_f([q_{i-1},q_i])\,(q_i - q_{i-1}) < \frac{\varepsilon\sqrt\delta}{2}$$

其中 $\omega_f(J) = \sup_J f - \inf_J f$。

**第 3 步：开方搬回 x 轴。** 令 $p_i = \sqrt{q_i}$，得 $[\delta, 1]$ 的分割 $\delta = p_0 < p_1 < \cdots < p_m = 1$。关键两点：

- **振幅不变**：$x \mapsto x^2$ 把 $[p_{i-1}, p_i]$ 连续双射地映到 $[q_{i-1}, q_i]$，故

$$\omega_g([p_{i-1},p_i]) = \sup_{x\in[p_{i-1},p_i]} f(x^2) - \inf_{x\in[p_{i-1},p_i]}f(x^2) = \omega_f([q_{i-1},q_i])$$

- **宽度可控**：$p_i - p_{i-1} = \dfrac{q_i - q_{i-1}}{p_i + p_{i-1}} \le \dfrac{q_i - q_{i-1}}{2\sqrt\delta}$（因 $p_{i-1} \ge \sqrt{\delta^2} = \delta$）。

于是

$$\sum_{i=1}^m \omega_g([p_{i-1},p_i])(p_i - p_{i-1}) \le \frac{1}{2\sqrt\delta}\sum_{i=1}^m \omega_f([q_{i-1},q_i])(q_i - q_{i-1}) < \frac{\varepsilon\sqrt\delta}{2}\cdot\frac{1}{2\sqrt\delta} = \frac\varepsilon4$$

**第 4 步：合并。** 取 $[0,1]$ 的分割 $P = \{0,\ \delta,\ p_1, \dots, p_m\}$：

$$\Delta(P) \le \underbrace{2B\delta}_{\le \varepsilon/2} + \underbrace{\sum_{[0,\delta]\text{内其余段}}}_{\le \varepsilon/4\ (\text{同第3步界})} + \frac\varepsilon4 < \varepsilon$$

更干净地写：$P$ 的子区间分两类——含于 $[0,\delta]$ 的（总贡献 $\le 2B\delta \le \varepsilon/2$）与含于 $[\delta,1]$ 的（第 3 步的界 $\varepsilon/4$，注意分割点 $\delta = p_0$ 保证两段拼接处不重复计账）。故 $\Delta(P) < \varepsilon$。

由 Thm 2.1.5，$g = f(x^2)$ 在 $[0,1]$ 可积。$\blacksquare$

**两个易漏点**：
1. **$f$ 只可积**（间断点可以很烂），所以不能走"间断点集"路线，必须用 Thm 2.1.5 的 $\varepsilon–P$ 判据本身；
2. **$[0,\delta]$ 必须单独拎出来**：第 3 步的宽度估计 $\frac{q_i - q_{i-1}}{p_i + p_{i-1}}$ 在 $p_{i-1} = 0$ 处失效（分母为 0），这正是把 0 附近裁掉的唯一原因。

---

# Thomas Textbook Exercises（答案与过程）

> 原题均按本地 SI Units 版教材提取件核对（`Extracts from Thomas Calculus/Ch.7、Ch.8`）：7.6 #80/#90/#114、7.7 #11/#76、8.1 #24/#34/#36/#48 全部确认原文。

## Exercises 7.6（反三角函数）

### 7.6 #80  $\displaystyle\int \frac{dx}{(x-2)\sqrt{x^2-4x+3}}$

**配方**：$x^2-4x+3 = (x-2)^2 - 1$。令 $u = x-2$（$du = dx$）：

$$\int \frac{du}{u\sqrt{u^2-1}} = \sec^{-1}\vert u\vert + C$$

（Thomas 积分表公式 $\displaystyle\int\frac{du}{u\sqrt{u^2-a^2}} = \frac1a\sec^{-1}\Big\vert\frac ua\Big\vert + C$，$a=1$。）

$$\boxed{\sec^{-1}\vert x-2\vert + C}$$

定义域 $x>3$ 或 $x<1$。已数值验证：$\frac{d}{dx}\sec^{-1}\vert x-2\vert = \frac{1}{(x-2)\sqrt{x^2-4x+3}}$ ✓。

### 7.6 #90  $\displaystyle\int \frac{e^x\sin^{-1}(e^x)}{\sqrt{1-e^{2x}}}\,dx$

**一眼看穿**：$\dfrac{d}{dx}\sin^{-1}(e^x) = \dfrac{e^x}{\sqrt{1-e^{2x}}}$——被积函数恰好是 $\sin^{-1}(e^x)$ 乘上它自己的导数。严格写：令 $u = \sin^{-1}(e^x)$，$du = \dfrac{e^x\,dx}{\sqrt{1-e^{2x}}}$：

$$\int u\,du = \frac{u^2}{2}+C \;\Longrightarrow\; \boxed{\frac12\big(\sin^{-1}(e^x)\big)^2 + C}$$

（定义域 $x\le 0$，因 $e^x \le 1$。）

### 7.6 #114  证明 $\tan^{-1}x + \tan^{-1}\frac1x$ 是常数

对 $x \ne 0$：

$$f'(x) = \frac{1}{1+x^2} + \frac{1}{1+(1/x)^2}\cdot\Big(-\frac{1}{x^2}\Big) = \frac{1}{1+x^2} - \frac{x^2}{x^2+1}\cdot\frac{1}{x^2} = \frac{1}{1+x^2}-\frac{1}{1+x^2} = 0$$

由"导数恒为 $0 \Longrightarrow$ 区间上为常数"（MVT 推论，Prop 1.2.9 同款）：

$$\boxed{\tan^{-1}x + \tan^{-1}\frac1x \equiv \text{常数}}$$

**细节（也是坑）**：定义域挖掉了 $x=0$，是两个不连通区间。$x>0$ 时取 $x=1$ 代入得常数 $\frac\pi2$；$x<0$ 时取 $x=-1$ 得 $-\frac\pi2$。**两个区间上常数不同**——"导数为零 $\Longrightarrow$ 常数"只在单个区间上成立，这正是 MVT 结论的区间性。

## Exercises 7.7（双曲函数）

### 7.7 #11  证明 $\sinh(x+y) = \sinh x\cosh y + \cosh x\sinh y$，$\cosh(x+y) = \cosh x\cosh y + \sinh x\sinh y$；进而推出双角公式

**加法公式**：全部按定义 $\sinh t = \frac{e^t-e^{-t}}{2}$、$\cosh t = \frac{e^t+e^{-t}}{2}$ 直接展开。

$\sinh x\cosh y = \dfrac{e^{x+y} + e^{x-y} - e^{y-x} - e^{-(x+y)}}{4}$，$\cosh x\sinh y = \dfrac{e^{x+y} - e^{x-y} + e^{y-x} - e^{-(x+y)}}{4}$。相加，中间两项 $\pm e^{x-y}$、$\pm e^{y-x}$ 对消：

$$\sinh x\cosh y + \cosh x\sinh y = \frac{2e^{x+y} - 2e^{-(x+y)}}{4} = \frac{e^{x+y}-e^{-(x+y)}}{2} = \sinh(x+y) \;\blacksquare$$

$\cosh x\cosh y = \dfrac{e^{x+y}+e^{x-y}+e^{y-x}+e^{-(x+y)}}{4}$，$\sinh x\sinh y = \dfrac{e^{x+y}-e^{x-y}-e^{y-x}+e^{-(x+y)}}{4}$。相加：

$$\cosh x\cosh y + \sinh x\sinh y = \frac{2e^{x+y}+2e^{-(x+y)}}{4} = \frac{e^{x+y}+e^{-(x+y)}}{2} = \cosh(x+y) \;\blacksquare$$

**双角公式**（取 $y = x$）：

**(a)** $\sinh 2x = \sinh x\cosh x + \cosh x\sinh x = 2\sinh x\cosh x$ ✓

**(b)** $\cosh 2x = \cosh^2 x + \sinh^2 x$；配合 $\cosh^2x - \sinh^2x = 1$ 还可写成 $\cosh 2x = 2\cosh^2x - 1 = 2\sinh^2x + 1$ ✓

（HW8 Q3(b) 积 $\cosh^2 x$ 用的恒等式 $\cosh^2x = \frac{\cosh 2x+1}{2}$ 就是 (b) 的变形。）

### 7.7 #76  推导 $\sinh^{-1}x = \ln(x+\sqrt{x^2+1})$

（已对照本地 SI Units 版教材原文核实：Derive the formula $\sinh^{-1}x = \ln(x+\sqrt{x^2+1})$ for all real $x$. Explain in your derivation why the plus sign is used with the square root instead of the minus sign.）

**推导**。设 $y = \sinh^{-1}x$，即 $\sinh y = x$。按定义展开：

$$\frac{e^y - e^{-y}}{2} = x \quad\Longrightarrow\quad e^{2y} - 2x\,e^y - 1 = 0$$

这是关于 $e^y$ 的一元二次方程，配方/求根公式：

$$e^y = \frac{2x \pm \sqrt{4x^2+4}}{2} = x \pm \sqrt{x^2+1}$$

两边取对数即得 $y = \ln\big(x \pm \sqrt{x^2+1}\big)$。**取号的关键**：因为 $y = \sinh^{-1}x$ 对全体实数有定义，$e^y > 0$ 必须恒成立。而 $\sqrt{x^2+1} > \sqrt{x^2} = \vert x\vert \ge -x$，即 $\sqrt{x^2+1} > -x$ 对所有 $x\in\mathbb{R}$ 成立，所以

$$x - \sqrt{x^2+1} < 0 \quad \text{恒成立}$$

减号根使 $e^y < 0$，矛盾，必须弃掉。故恒取正号：

$$\boxed{\sinh^{-1}x = \ln\big(x + \sqrt{x^2+1}\big), \qquad x \in \mathbb{R}}$$

**为什么这里可以随便取号、Q3(d) 不行**：本题是求原函数的显式表达，取对数前先验证真数为正就够了；而 Q3(d) 里是把端点值反解回 $t$，两端 $x$ 值不同，每端都要独立验证真数 $>0$——如果无脑套公式写 $e^t = (x+1) - \sqrt{(x+1)^2+1}$（对 $x\ge0$ 恒负），就解不出正确的 $t$。

## Exercises 8.1（基本积分公式综合运用）

### 8.1 #24  $\displaystyle\int (\sec t + \cot t)^2\,dt$

**展开**（与 #3 的 $(\sec x - \tan x)^2$ 成对出现）：

$$(\sec t + \cot t)^2 = \sec^2t + 2\underbrace{\sec t\cot t}_{=\,\csc t} + \cot^2t = \sec^2t + 2\csc t + \csc^2t - 1$$

逐项积分（$\int\csc t\,dt = \ln\Big\vert\tan\frac t2\Big\vert + C = -\ln\vert\csc t + \cot t\vert + C$）：

$$\boxed{\tan t - \cot t - t + 2\ln\Big\vert\tan\frac t2\Big\vert + C}$$

已数值验证：求导逐点等于被积函数 ✓。

### 8.1 #34  $\displaystyle\int e^{z+e^z}\,dz$

拆指数：$e^{z+e^z} = e^z\cdot e^{e^z}$。令 $u = e^z$，$du = e^z\,dz$：

$$\int e^{u}\,du = e^u + C \;\Longrightarrow\; \boxed{e^{e^z} + C}$$

验证：$\dfrac{d}{dz}e^{e^z} = e^z e^{e^z} = e^{z+e^z}$ ✓。

### 8.1 #36  $\displaystyle\int \frac{dx}{(2x+1)\sqrt{4x+4x^2}}$

**配方**：$4x+4x^2 = (2x+1)^2 - 1$。令 $u = 2x+1$，$du = 2\,dx$：

$$\int\frac{dx}{(2x+1)\sqrt{4x+4x^2}} = \frac12\int\frac{du}{u\sqrt{u^2-1}} = \frac12\sec^{-1}\vert u\vert + C$$

$$\boxed{\frac12\sec^{-1}\vert 2x+1\vert + C}$$

定义域 $x>0$ 或 $x<-1$。已数值验证 ✓。（与 7.6 #80 完全同型：配方后都是 $\int\frac{du}{u\sqrt{u^2-1}}$。）

### 8.1 #48  $\displaystyle\int \frac{dx}{1+\sin^2x}$

**凑 $\sec^2$**：分子分母同乘 $\sec^2x$（即除以 $\cos^2x$）：

$$\int\frac{\sec^2x\,dx}{\sec^2x + \tan^2x} = \int\frac{\sec^2x\,dx}{1 + 2\tan^2x}$$

令 $u = \tan x$，$du = \sec^2x\,dx$：

$$\int\frac{du}{1+2u^2} = \frac{1}{\sqrt2}\tan^{-1}(\sqrt2\,u) + C$$

$$\boxed{\frac{\sqrt2}{2}\tan^{-1}\big(\sqrt2\tan x\big) + C}$$

（另路：$1+\sin^2x = 2-\cos^2x$，令 $u=\tan x$ 同样到达。）

---

## 答案速查（Thomas 部分）

| 题号 | 答案 |
|---|---|
| 7.6 #80 | $\sec^{-1}\vert x - 2\vert + C$ |
| 7.6 #90 | $\tfrac{1}{2}(\sin^{-1}(e^{x}))^{2} + C$ |
| 7.6 #114 | 导数 $\equiv 0 \Longrightarrow$ 常数；$x > 0$ 时 $= \pi/2$，$x < 0$ 时 $= -\pi/2$ |
| 7.7 #11 | 定义展开证加法公式；sinh2x = 2sinhxcoshx，$\cosh2x = \cosh^{2}+\sinh^{2}$ |
| 7.7 #76 | 推导 $\sinh^{-1}x = \ln(x+\sqrt{x^2+1})$：$e^y$ 二次方程，正号因减号根恒负 |
| 8.1 #24 | $\tan t - \cot t - t + 2\ln\vert \tan(t/2)\vert + C$ |
| 8.1 #34 | $e^{e^z} + C$ |
| 8.1 #36 | $\tfrac{1}{2}\sec^{-1}\vert 2x+1\vert + C$ |
| 8.1 #48 | $(\sqrt{2}/2)\tan^{-1}(\sqrt{2} \tan x) + C$ |

---

## 与讲义的对应（写证明时可引用的条目）

| 题 | 引用 |
|---|---|
| Q5 | MVT（Thm 1.2.7，L11）；$O/o$ 定义（L29 p3–27）；对照 L29 p28–33 Ex 2.4.19 |
| Q6 | Prop 1.2.9（L12 p31）、Ex 1.2.42（$f''\ge 0 \Longrightarrow f'$ 增） |
| Q7 | Thm 2.1.5（L16 p29）、Ex 2.1.6（L16 p62）、L17 线性 |
| Q8 | Thm 2.4.6 Lagrange 余项（L30 p42–47）、$\vert \int f\vert \le \int \vert f\vert$（L17 p8）、骨架同 L31 Ex.1 |
| Q9 | L17 线性 $+ \vert \int f\vert \le \int \vert f\vert$；arctan 原函数（L32 p7 公式 19） |
| Q10 | Thm 2.1.5（L16 p29）、可积 $\Longrightarrow$ 有界、子区间可积 |
