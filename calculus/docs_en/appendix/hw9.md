# MAT1011 HW9 全解答（2026 Fall）

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

**主题**：Taylor 公式（Lagrange 余项 / Peano 余项）与极限计算。知识边界：**L30（Taylor + Peano 余项、o 记号）、L31（Lagrange 余项与一致估计）、L29（$O/o$ 运算）**，计算工具回用 L26（反三角导数）与 L32（基本公式表）。Q5/Q6 的写法是 HW8 Q8 的放大版；Q9 正是 HW8 Q1(c) 的概念延伸。

**截止后核对用速查表**：

| 题 | 答案 |
|---|---|
| Q1(a) | $P_5 = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} - \frac{x^5}{30}$，$R_5 = \frac{8e^{\theta x}\sin(\theta x)}{720}x^6$ |
| Q1(b) | $P_4 = 2x - 2x^2 + \frac{8}{3}x^3 - 4x^4$，$R_4 = \frac{8x^5}{(1+2\theta x)^5}$ |
| Q1(c) | $P_4 = 1 + \frac x2 + \frac{3x^2}{8} + \frac{5x^3}{16} + \frac{35x^4}{128}$，$R_4 = \frac{63}{256}\cdot\frac{x^5}{(1-\theta x)^{11/2}}$ |
| Q1(d) | $P_4 = x - \frac{x^3}{3}$，$R_4 = \frac{x^5(1-10\theta^2x^2+5\theta^4x^4)}{5(1+\theta^2x^2)^5}$ |
| Q2(a) | $1 + x + \frac{x^2}{2} - \frac{x^4}{8} - \frac{x^5}{15} + o(x^5)$ |
| Q2(b) | $\cos 1 - \sin 1\,x - \frac{\sin 1+\cos 1}{2}x^2 - \frac{\cos 1}{2}x^3 + \frac{5\sin 1 - 6\cos 1}{24}x^4 + o(x^4)$ |
| Q2(c) | $x^2 + \frac{x^4}{3} + \frac{8x^6}{45} + o(x^6)$ |
| Q2(d) | $1 + t + t^2 + \frac{t^3}{2} + \frac{t^4}{3} + o(t^4)$，$t = x-1$ |
| Q3 | (a) $\frac12$ (b) $\frac18$ (c) $\frac{\sqrt e}{24}$ (d) $\frac{11e}{24}$ |
| Q4 | (a) $\frac16$ (b) $e^{-1/3}$ |
| Q5 | $A = \frac{28601}{115200}$，**高估**，$\vert I - A\vert \le \frac{1}{36126720} \approx 2.8\times 10^{-8}$ |
| Q6(a) | $A = \frac12 - \frac{1}{24} + \frac{1}{320} - \frac{1}{5376} + \frac{1}{110592}$（5 项），**高估**，误差 $\le \frac{1}{2703360} \approx 3.7\times 10^{-7}$ |
| Q6(b) | $A = \frac{1}{192} - \frac{1}{10240} + \frac{1}{344064}$（3 项），**高估**，误差 $\le \frac{1}{9437184} \approx 1.1\times 10^{-7}$ |
| Q6(c) | $A = \frac{258019}{831600}$，**低估**，误差 $\le \frac{1}{6894720} \approx 1.5\times 10^{-7}$ |
| Q7(b) | $\lim\limits_{h\to 0}\theta(h) = \dfrac{1}{n+2}$ |
| Q8 | $P_n \equiv 0\ \forall n$；不存在这样的 $\delta$ |
| Q9 | **否**（反例 $f(x) = ax^2 + x^3\sin\frac1x$） |
| Q10(b) | $x_n = \sqrt a\,\dfrac{1+y_0^{2^n}}{1-y_0^{2^n}}$，$y_0 = \dfrac{x_0-\sqrt a}{x_0+\sqrt a}$ |
| Q11 | 插值三次多项式 + Rolle $\times 3$；常数 24 由 $T_3(x)=4x^3-3x$ 证最优 |

---

## Q1：Maclaurin 公式（Lagrange 余项，$\theta$ 显式）

### (a) $e^x\cos x$，5 阶

高阶导数逐次求（乘积法则，两项错位相消是节奏）：

$$f' = e^x(\cos x - \sin x),\quad f'' = -2e^x\sin x,\quad f''' = -2e^x(\sin x + \cos x)$$
$$f^{(4)} = -4e^x\cos x,\quad f^{(5)} = -4e^x(\cos x - \sin x),\quad f^{(6)} = 8e^x\sin x$$

在 $0$ 处取值：$1,\ 1,\ 0,\ -2,\ -4,\ -4$。故

$$P_5(x) = 1 + x - \frac{2x^3}{3!} - \frac{4x^4}{4!} - \frac{4x^5}{5!} = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} - \frac{x^5}{30}$$

$$R_5 = \frac{f^{(6)}(\theta x)}{6!}x^6 = \frac{8e^{\theta x}\sin(\theta x)}{720}x^6 = \boxed{\frac{e^{\theta x}\sin(\theta x)}{90}\,x^6}$$

（可写成 $R_5 = \frac{2^{3}e^{\theta x}\sin(\theta x)}{6!}x^6$；数值验证：$x=0.3$ 时残差 $/x^6 \approx 5.1\times10^{-4}$，落在 $(0,\ e^{0.3}\sin(0.3)/90 \approx 4.4\times10^{-3}]$ 内 ✓）

### (b) $\ln(1+2x)$，4 阶（$x > -\frac12$）

$$f' = \frac{2}{1+2x},\quad f'' = \frac{-4}{(1+2x)^2},\quad f''' = \frac{16}{(1+2x)^3},\quad f^{(4)} = \frac{-96}{(1+2x)^4},\quad f^{(5)} = \frac{960}{(1+2x)^5}$$

$$P_4(x) = 2x - \frac{4}{2}x^2 + \frac{16}{6}x^3 - \frac{96}{24}x^4 = \boxed{2x - 2x^2 + \frac{8}{3}x^3 - 4x^4}$$

$$R_4 = \frac{f^{(5)}(\theta x)}{5!}x^5 = \boxed{\frac{8x^5}{(1+2\theta x)^5}}$$

### (c) $(1-x)^{-1/2}$，4 阶（$x<1$）

$f^{(n)}(x) = \dfrac{(2n-1)!!}{2^n}(1-x)^{-\frac{2n+1}{2}}$（归纳可证：每求导一次，指数 $-\frac12\to-\frac32$ 且系数乘 $\frac12\cdot(2n-1)$）。取值 $f^{(n)}(0) = \frac{(2n-1)!!}{2^n}$：

$$P_4(x) = 1 + \frac x2 + \frac{3}{8}x^2 + \frac{5}{16}x^3 + \frac{35}{128}x^4$$

（验证：$\frac{3!!}{2^2\cdot 2!}$ 型组合即 $\frac{1\cdot3}{8},\ \frac{1\cdot3\cdot5}{16\cdot 6}\cdot\frac{1}{1}$$\cdots \cdots$直接按 $\frac{(2n-1)!!}{2^n n!}$ 系数核对：$\frac{3}{8},\ \frac{15}{48},\ \frac{105}{384}$ ✓）

$$R_4 = \frac{f^{(5)}(\theta x)}{5!}x^5 = \frac{1}{120}\cdot\frac{945}{32}(1-\theta x)^{-11/2}x^5 = \boxed{\frac{63}{256}\cdot\frac{x^5}{(1-\theta x)^{11/2}}}$$

### (d) $\arctan x$，4 阶

$\arctan x$ 的偶数阶导数在 0 全为 0（奇函数），逐阶求导到 5 阶：

$$f''' = \frac{6x^2-2}{(1+x^2)^3},\qquad f^{(4)} = \frac{24x(1-x^2)}{(1+x^2)^4},\qquad f^{(5)} = \frac{24(1-10x^2+5x^4)}{(1+x^2)^5}$$

$f(0)=f''(0)=f^{(4)}(0)=0$，$f'(0)=1$，$f'''(0)=-2$：

$$P_4(x) = \boxed{x - \frac{x^3}{3}},\qquad R_4 = \frac{f^{(5)}(\theta x)}{5!}x^5 = \boxed{\frac{x^5\big(1-10\theta^2x^2+5\theta^4x^4\big)}{5(1+\theta^2x^2)^5}}$$

**另解（更省力，不用算 $f^{(5)}$）**：$f$ 是奇函数 $\Longrightarrow$ $f^{(4)}(0)=0$ $\Longrightarrow$ $P_4 = P_3$，于是 $R_4 = R_3$，可用 **3 阶 Lagrange 形式**（只需 $f^{(4)}$）：

$$R_4(x) = R_3(x) = \frac{f^{(4)}(\theta x)}{4!}x^4 = \frac{\theta\,x^5\,(1-\theta^2x^2)}{(1+\theta^2x^2)^4}$$

这是精确恒等式（两个 $\theta$ 可以不同），且误差界更好算：只需 max $\vert f^{(4)}\vert$。一般规律：**中间系数为零时降一阶用余项**——$\sin/\cos$ 的标准表（L30 p48–50）就是按这个原理写的。若作业严格要求 4 阶形式的 $f^{(5)}(\theta x)$，再回到上面的主解。

---

## Q2：Taylor 多项式（Peano 余项）

### (a) $e^{\sin x}$，5 阶

嵌套展开：$u = \sin x = x - \frac{x^3}{6} + \frac{x^5}{120} + o(x^5)$，代入 $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + \frac{u^5}{120} + o(x^5)$（$u = O(x)$ 保证外层余项被压进 $o(x^5)$）：

$$u^2 = x^2 - \frac{x^4}{3} + o(x^5),\qquad u^3 = x^3 - \frac{x^5}{2} + o(x^5),\qquad u^4 = x^4 + o(x^5),\qquad u^5 = x^5 + o(x^5)$$

逐项合并：$x^3$：$-\frac16 + \frac16 = 0$；$x^4$：$-\frac16 + \frac{1}{24} = -\frac18$；$x^5$：$\frac{1}{120} - \frac{1}{12} + \frac{1}{120} = -\frac{1}{15}$。

$$\boxed{e^{\sin x} = 1 + x + \frac{x^2}{2} - \frac{x^4}{8} - \frac{x^5}{15} + o(x^5)}$$

### (b) $\cos(e^x)$，4 阶

**关键坑**：$e^x \to 1 \ne 0$，不能把 $\cos$ 在 0 处展开套 $u = e^x$——必须按 $\cos(1 + w)$ 展开基点为 1，$w = e^x - 1$：

$$\cos(e^x) = \cos 1\cos w - \sin 1\sin w = \cos 1 - \sin 1\cdot w - \frac{\cos 1}{2}w^2 + \frac{\sin 1}{6}w^3 + \frac{\cos 1}{24}w^4 + o(x^4)$$

其中 $w = x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + o(x^4)$，$w^2 = x^2 + x^3 + \frac{7}{12}x^4 + o(x^4)$，$w^3 = x^3 + \frac32 x^4 + o(x^4)$，$w^4 = x^4 + o(x^4)$。

合并（$x^3$ 的 $\sin 1$ 项 $\mp\frac16\mp\frac16$ 恰好相消）：

$$\boxed{\cos(e^x) = \cos 1 - \sin 1\cdot x - \frac{\sin 1 + \cos 1}{2}x^2 - \frac{\cos 1}{2}x^3 + \frac{5\sin 1 - 6\cos 1}{24}x^4 + o(x^4)}$$

数值验证：$x = 0.2$ 时残差 $\approx 5.2\times 10^{-5}$，与 $x^5$ 同阶 ✓。（$\sin 1,\ \cos 1$ 保留原值即可，不必代数值。）

### (c) $(\arcsin x)^2$，6 阶

$\arcsin x = x + \frac{x^3}{6} + \frac{3x^5}{40} + o(x^5)$（L26 的标准展开，或由 $(\arcsin x)' = (1-x^2)^{-1/2}$ 用 Q1(c) 逐项积分得到）。平方：

$$(\arcsin x)^2 = x^2 + 2\cdot x\cdot\frac{x^3}{6} + \frac{x^6}{36} + 2\cdot x\cdot\frac{3x^5}{40} + o(x^6) = x^2 + \frac{x^4}{3} + x^6\Big(\frac{1}{36} + \frac{3}{20}\Big) + o(x^6)$$

$$\boxed{(\arcsin x)^2 = x^2 + \frac{x^4}{3} + \frac{8x^6}{45} + o(x^6)}$$

### (d) $x^x$（$x>0$）在 $x=1$ 的 4 阶 Taylor

写 $x^x = e^{x\ln x}$，令 $t = x - 1$：$x\ln x = (1+t)\ln(1+t) = (1+t)\big(t - \frac{t^2}{2} + \frac{t^3}{3} - \frac{t^4}{4}\big) + o(t^4) = t + \frac{t^2}{2} - \frac{t^3}{6} + \frac{t^4}{12} + o(t^4)$。

代入 $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + o(t^4)$，其中 $u^2 = t^2 + t^3 - \frac{t^4}{12} + o(t^4)$，$u^3 = t^3 + \frac32 t^4 + o(t^4)$，$u^4 = t^4 + o(t^4)$：

$$x^x = 1 + t + t^2 + t^3\Big(-\frac16 + \frac12 + \frac16\Big) + t^4\Big(\frac{1}{12} - \frac{1}{24} + \frac14 + \frac{1}{24}\Big) + o(t^4)$$

$$\boxed{x^x = 1 + (x-1) + (x-1)^2 + \frac{(x-1)^3}{2} + \frac{(x-1)^4}{3} + o\big((x-1)^4\big)}$$

---

## Q3：极限（Taylor 展开）

### (a) $\lim\limits_{x\to0}\dfrac{\arcsin x - \arctan x}{x^3}$

$\arcsin x = x + \frac{x^3}{6} + o(x^3)$，$\arctan x = x - \frac{x^3}{3} + o(x^3)$。差：$\frac{x^3}{6} + \frac{x^3}{3} = \frac{x^3}{2}$。

$$\boxed{\dfrac12}$$

### (b) $\lim\limits_{x\to0}\dfrac{\tan x - \sin x - \frac{x^3}{2}}{x^5}$

$\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^5)$，$\sin x = x - \frac{x^3}{6} + \frac{x^5}{120} + o(x^5)$。

$\tan x - \sin x = \frac{x^3}{2} + x^5\Big(\frac{2}{15} - \frac{1}{120}\Big) = \frac{x^3}{2} + \frac{15x^5}{120} = \frac{x^3}{2} + \frac{x^5}{8} + o(x^5)$。

减去 $\frac{x^3}{2}$ 后除以 $x^5$：

$$\boxed{\dfrac18}$$

### (c) $\lim\limits_{x\to0}\dfrac{\big(\frac{e^x-1}{x}\big)^{1/x} - \sqrt e}{x}$

$\frac{e^x-1}{x} = 1 + \frac x2 + \frac{x^2}{6} + o(x^2)$。取对数（令 $u = \frac x2 + \frac{x^2}{6} + o(x^2)$）：

$$\frac1x\ln\Big(1 + u\Big) = \frac1x\Big(u - \frac{u^2}{2} + o(x^2)\Big) = \frac1x\Big(\frac x2 + \frac{x^2}{6} - \frac{x^2}{8} + o(x^2)\Big) = \frac12 + \frac{x}{24} + o(x)$$

故 $\big(\frac{e^x-1}{x}\big)^{1/x} = e^{1/2}\,e^{x/24 + o(x)} = \sqrt e\big(1 + \frac{x}{24} + o(x)\big)$，分子 $= \frac{\sqrt e}{24}x + o(x)$：

$$\boxed{\dfrac{\sqrt e}{24}}$$

### (d) $\lim\limits_{x\to+\infty}x^2\Big[\big(1+\frac1x\big)^x - e + \frac{e}{2x}\Big]$

令 $\delta = \frac1x$。$\frac{\ln(1+\delta)}{\delta} = 1 - \frac{\delta}{2} + \frac{\delta^2}{3} - \frac{\delta^3}{4} + o(\delta^3)$，故 $s := x\ln(1+\frac1x) - 1 = -\frac{\delta}{2} + \frac{\delta^2}{3} - \frac{\delta^3}{4} + o(\delta^3)$。

$e^s = 1 + s + \frac{s^2}2 + \frac{s^3}6 + o(\delta^3)$，其中 $s^2 = \frac{\delta^2}{4} - \frac{\delta^3}{3} + o(\delta^3)$，$s^3 = -\frac{\delta^3}{8} + o(\delta^3)$：

$$\big(1+\tfrac1x\big)^x = e\Big(1 - \frac{\delta}{2} + \frac{11\delta^2}{24} - \frac{7\delta^3}{16} + o(\delta^3)\Big)$$

方括号内 $= \frac{11e}{24}\delta^2 + o(\delta^2)$，乘 $x^2 = \delta^{-2}$：

$$\boxed{\dfrac{11e}{24}}$$

---

## Q4：含变限积分的极限

### (a) $\lim\limits_{x\to0}\dfrac1{x^5}\displaystyle\int_0^x\big(e^{xt} - 1 - xt\big)dt$

对固定的 $x\to0$，$t\in[0,x]$ 时 $xt\to0$，可展开（余项一致：$\big|e^{xt} - \sum_{k\le 3}\frac{(xt)^k}{k!}\big| \le \frac{(xt)^4}{24}e^{|xt|} \le \frac{x^8}{24}e^{x^2}$）：

$$e^{xt} - 1 - xt = \frac{x^2t^2}{2} + \frac{x^3t^3}{6} + \frac{x^4t^4}{24} + \frac{x^5t^5}{120} + \text{(高阶)}$$

逐项积分 $\int_0^x t^n dt = \frac{x^{n+1}}{n+1}$：

$$\int_0^x\big(e^{xt}-1-xt\big)dt = \frac{x^2}{2}\cdot\frac{x^3}{3} + \frac{x^3}{6}\cdot\frac{x^4}{4} + O(x^9)\cdot e^{x^2} = \frac{x^5}{6} + \frac{x^7}{24} + O(x^9)$$

除以 $x^5$：

$$\boxed{\dfrac16}$$

（换元 $s = xt$ 化成 $\frac1x\int_0^{x^2}(e^s - 1 - s)ds$ 亦可，结果一致。）

### (b) $\lim\limits_{x\to0}\Big(\dfrac1x\displaystyle\int_0^x e^{-t^2}dt\Big)^{1/x^2}$

分子展开：$\int_0^x e^{-t^2}dt = x - \frac{x^3}{3} + \frac{x^5}{10} + o(x^5)$（$e^{-t^2} = 1 - t^2 + \frac{t^4}{2} + o(t^4)$ 逐项积分），故

$$A(x) := \frac1x\int_0^x e^{-t^2}dt = 1 - \frac{x^2}{3} + \frac{x^4}{10} + o(x^4)$$

取对数：$\ln A = \big(-\frac{x^2}{3} + \frac{x^4}{10}\big) - \frac12\big(-\frac{x^2}{3}\big)^2 + o(x^4) = -\frac{x^2}{3} + x^4\Big(\frac{1}{10} - \frac{1}{18}\Big) + o(x^4) = -\frac{x^2}{3} + \frac{2x^4}{45} + o(x^4)$。

$$\frac{\ln A(x)}{x^2} \to -\frac13 \qquad\Longrightarrow\qquad \boxed{e^{-1/3}}$$

---

## Q5：$\int_0^{1/2}\frac{1-\cos t}{t^2}dt$ 的有理逼近

**展开**。对 $\cos t$ 用 7 阶 Lagrange（$f^{(8)} = \cos$）：

$$\cos t = 1 - \frac{t^2}{2} + \frac{t^4}{24} - \frac{t^6}{720} + \frac{\cos(\xi)}{8!}t^8,\qquad \xi\in(0,t)$$

（若只展到 $t^4$，余项 $\frac{\cos\xi}{720}t^6$ 积分后 $\approx 8.7\times10^{-6} > 10^{-7}$，**精度不够**——必须多展一项。）于是

$$h(t) = \frac{1-\cos t}{t^2} = \frac12 - \frac{t^2}{24} + \frac{t^4}{720} - \frac{\cos(\xi(t))}{40320}\,t^6$$

**积分**：

$$\int_0^{1/2}h\,dt = \underbrace{\frac14 - \frac{1}{24}\cdot\frac{(1/2)^3}{3} + \frac{1}{720}\cdot\frac{(1/2)^5}{5}}_{A} \;-\; \underbrace{\frac{1}{40320}\int_0^{1/2}\cos(\xi(t))\,t^6\,dt}_{E}$$

$$A = \frac14 - \frac{1}{576} + \frac{1}{115200} = \boxed{\frac{28601}{115200}} \approx 0.248272569$$

**误差估计**：$\xi(t)\in(0,t)\subseteq(0,\frac12)$，故 $0 < \cos(\xi(t)) \le 1$，

$$0 < E \le \frac{1}{40320}\int_0^{1/2}t^6 dt = \frac{1}{40320}\cdot\frac{(1/2)^7}{7} = \frac{1}{36126720} \approx 2.8\times10^{-8} < 10^{-7}\ \checkmark$$

**高低估计**：$E > 0$ 且被减去，故 $I = A - E < A$：**A 是高估**。（数值复核：$I - A \approx -2.76\times10^{-8}$ ✓）

---

## Q6：三个积分的有理逼近（$\vert I - A\vert < 10^{-6}$）

### (a) $\displaystyle\int_0^{1/2} e^{-t^2}dt$

**先做预算再选阶**：$10^{-6}$ 只要 5 项（$k = 0..4$），第 6 项不必算。$e^{-u}$ 的 4 阶 Lagrange（$\varphi^{(5)}(u) = -e^{-u} < 0$）：

$$e^{-t^2} = 1 - t^2 + \frac{t^4}{2} - \frac{t^6}{6} + \frac{t^8}{24} \underbrace{-\ \frac{e^{-\eta(t)}\,t^{10}}{120}}_{\text{余项} < 0},\qquad \eta(t)\in(0,t^2)$$

逐项积分：

$$A = \frac12 - \frac{1}{24} + \frac{1}{320} - \frac{1}{5376} + \frac{1}{110592} = \boxed{\frac{1785491}{3870720}} \approx 0.4612814$$

$$|I - A| \le \frac{1}{120}\int_0^{1/2}t^{10}dt = \frac{(1/2)^{11}}{120\cdot 11} = \frac{1}{2703360} \approx 3.7\times10^{-7} < 10^{-6}\ \checkmark$$

余项 $<0$ $\Longrightarrow$ $I < A$：**A 是高估**。（数值：$I - A \approx -3.57\times10^{-7}$ ✓）

### (b) $\displaystyle\int_0^{1/4}\ln(1+t^2)dt$

预算：$a = 1/4$ 很小，3 项就够。$\ln(1+u)$ 的 3 阶 Lagrange（$f^{(4)}(u) = -\frac{6}{(1+u)^4}$）：

$$\ln(1+t^2) = t^2 - \frac{t^4}{2} + \frac{t^6}{3} \underbrace{-\ \frac{t^8}{4(1+\eta(t))^4}}_{\text{余项} < 0},\qquad \eta(t)\in(0,t^2)$$

$$A = \int_0^{1/4}\Big(t^2 - \frac{t^4}{2} + \frac{t^6}{3}\Big)dt = \frac{1}{192} - \frac{1}{10240} + \frac{1}{344064} = \boxed{\frac{8797}{1720320}} \approx 0.0051136$$

$$|I - A| \le \frac14\int_0^{1/4}t^8dt = \frac{(1/4)^9}{36} = \frac{1}{9437184} \approx 1.1\times10^{-7} < 10^{-6}\ \checkmark$$

余项 $<0$ $\Longrightarrow$ **A 是高估**。（数值：$I - A \approx -1.02\times10^{-7}$ ✓）

### (c) $\displaystyle\int_0^1 \sin(t^2)dt$

预算：3 项不够（第 4 项 $\frac{1}{7!\cdot 15} \approx 1.3\times10^{-5} > 10^{-6}$），4 项已是最小阶数。$\sin u$ 的 7 阶 Lagrange（$f^{(9)} = \cos$）：

$$\sin(t^2) = t^2 - \frac{t^6}{6} + \frac{t^{10}}{120} - \frac{t^{14}}{5040} + \frac{\cos(\eta(t))\,t^{18}}{362880},\qquad \eta(t)\in(0,t^2)\subseteq(0,1)$$

$$A = \frac13 - \frac{1}{42} + \frac{1}{1320} - \frac{1}{75600} = \boxed{\frac{258019}{831600}} \approx 0.310268158$$

$$|I - A| \le \frac{1}{362880}\int_0^1 t^{18}dt = \frac{1}{19\cdot 362880} = \frac{1}{6894720} \approx 1.5\times10^{-7} < 10^{-6}\ \checkmark$$

$\eta(t)\in(0,1)$ $\Longrightarrow$ $\cos(\eta) > 0$ $\Longrightarrow$ 余项 $>0$：**A 是低估**。（数值：$I - A \approx +1.44\times10^{-7}$ ✓）

---

## Q7：余项中 $\theta(h)$ 的唯一性与极限

设 $f\in C^{n+2}(I)$，$f^{(n+2)} > 0$，$x_0\in I$。

### (a) 存在性与唯一性

**存在性**：这就是 $n$ 阶 Taylor–Lagrange 定理的直接结论（$f$ 有直到 $n+1$ 阶导数、$f^{(n+1)}$ 连续，L31 Thm 2.4.6）：对每个 $h \ne 0$，存在 $\theta\in(0,1)$ 使

$$f(x_0+h) - \sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}h^k = \frac{f^{(n+1)}(x_0+\theta h)}{(n+1)!}h^{n+1}$$

**唯一性**：记 $V(h) = \dfrac{(n+1)!}{h^{n+1}}\Big(f(x_0+h) - \sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}h^k\Big)$（$h$ 固定时是常数）。若 $\theta_1\ne\theta_2$ 都满足要求，则 $f^{(n+1)}(x_0+\theta_1h) = f^{(n+1)}(x_0+\theta_2h) = V$。

由 $f^{(n+2)} > 0$ 与 MVT（L14/Prop 1.2.x：导数恒正 $\Longrightarrow$ 严格增），$f^{(n+1)}$ 在 $I$ 上**严格递增**，故单射：$f^{(n+1)}(x_0+\theta_1h) = f^{(n+1)}(x_0+\theta_2h) \Rightarrow x_0+\theta_1h = x_0+\theta_2h \Rightarrow \theta_1 = \theta_2$（注意 $h<0$ 时 $x_0+\theta h$ 随 $\theta$ 递减，但仍是单射）。$\blacksquare$

### (b) $\lim_{h\to0}\theta(h) = \frac{1}{n+2}$

两端同时 Taylor 到 $n+2$ 阶（$f\in C^{n+2}$ 保证 Peano 余项）：

**左**（用余项的定义式，再展开 $f^{(n+1)}$；$f^{(n+1)}\in C^1$ 故 $f^{(n+1)}(x_0+s) = f^{(n+1)}(x_0) + f^{(n+2)}(x_0)s + o(s)$，$s = \theta h\to0$ 关于 $\theta\in(0,1)$ 一致）：

$$f^{(n+1)}(x_0+\theta h)\frac{h^{n+1}}{(n+1)!} = \frac{f^{(n+1)}(x_0)}{(n+1)!}h^{n+1} + \frac{f^{(n+2)}(x_0)}{(n+1)!}\,\theta(h)\,h^{n+2} + o(h^{n+2})$$

**右**（直接对 $f$ 用 $n+2$ 阶 Peano）：

$$f(x_0+h) - \sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}h^k = \frac{f^{(n+1)}(x_0)}{(n+1)!}h^{n+1} + \frac{f^{(n+2)}(x_0)}{(n+2)!}h^{n+2} + o(h^{n+2})$$

两式相等，消去首项，除以 $h^{n+2}$：

$$\frac{f^{(n+2)}(x_0)}{(n+1)!}\,\theta(h) = \frac{f^{(n+2)}(x_0)}{(n+2)!} + o(1)$$

$f^{(n+2)}(x_0) > 0$ 可除：

$$\boxed{\lim_{h\to0}\theta(h) = \frac{(n+1)!}{(n+2)!} = \frac{1}{n+2}}$$

（几何直觉：$f^{(n+2)} > 0$ 使 $f^{(n+1)}$ 增，余项积分 $\int_0^1 f^{(n+1)}(x_0+th)h^{n+1}\frac{(1-t)^{?}}{?}$——$\theta$ 落在使"加权平均"成立的位置，靠近 $\frac{1}{n+2}$ 而非 $\frac12$。$n=0$ 时退化为熟悉的事实：$f(x_0+h) = f(x_0) + f'(x_0+\theta h)h$ 的 $\theta\to\frac12$。）

---

## Q8：平坦函数 $e^{-1/x^2}$

### (a) $f\in C^\infty$ 且所有 $P_n \equiv 0$

**第一步（$x\ne0$ 处的结构）**：归纳证明

$$f^{(k)}(x) = R_k\Big(\frac1x\Big)e^{-1/x^2}\qquad(x\ne0)$$

其中 $R_k$ 是多项式。基础：$f'(x) = \frac{2}{x^3}e^{-1/x^2}$，$R_1(u) = 2u^3$。归纳：$\frac{d}{dx}\big[R_k(\frac1x)e^{-1/x^2}\big] = \Big[-\frac{1}{x^2}R_k'(\frac1x) + \frac{2}{x^3}R_k(\frac1x)\Big]e^{-1/x^2} = R_{k+1}(\frac1x)e^{-1/x^2}$ ✓。

**第二步（关键极限）**：对任意 $m$，$\lim_{u\to\pm\infty}u^m e^{-u^2} = 0$。证明：由 $e^{v} = \sum\frac{v^k}{k!} \ge \frac{v^{m+1}}{(m+1)!}$（$v = u^2 > 0$）得 $u^{2m}e^{-u^2} \le \frac{(m+1)!}{u^2}\to 0$；奇数次幂取绝对值同理。（多项式 $\times$ 高斯衰减 $\Longrightarrow 0$。）

**第三步（$f^{(k)}(0) = 0$ 的归纳）**：$f(0) = 0$。设 $f^{(k-1)}(0) = 0$，则

$$f^{(k)}(0) = \lim_{x\to0}\frac{f^{(k-1)}(x) - f^{(k-1)}(0)}{x} = \lim_{x\to0}\frac{1}{x}R_{k-1}\Big(\frac1x\Big)e^{-1/x^2} = \lim_{u\to\pm\infty}u\,R_{k-1}(u)\,e^{-u^2} = 0$$

（第二步，$uR_{k-1}(u)$ 仍是多项式。）同时 $\lim_{x\to0}f^{(k)}(x) = \lim u\text{-型} = 0 = f^{(k)}(0)$，故每个 $f^{(k)}$ 在 0 连续。归纳完成：$f\in C^\infty(\mathbb{R})$。

**Taylor 多项式**：所有系数 $f^{(k)}(0) = 0$，故

$$\boxed{P_n(x) \equiv 0\qquad\text{对一切 } n \ge 0}$$

### (b) $f = P_n + o(x^n)$ 成立，但 Taylor 级数不收敛到 $f$

对每个固定 $n$：$f(x) - P_n(x) = e^{-1/x^2}$，且

$$\frac{e^{-1/x^2}}{x^n} = u^n e^{-u^2}\Big(u = \tfrac1x\Big)\to 0 \quad(u\to\pm\infty)$$

（第二步）。故 $f(x) = P_n(x) + o(x^n)$ 对一切 $n$ 成立 ✓。

**但不存在这样的 $\delta$**：$P_n \equiv 0$，所以 $\lim_{n\to\infty}P_n(x) = 0$ 对每个 $x$ 成立。而对任何 $\delta > 0$，取 $x_0\in(0,\delta)$：$f(x_0) = e^{-1/x_0^2} > 0 \ne 0$。故

$$\boxed{\text{不存在 } \delta > 0 \text{ 使 } f = \lim_n P_n \text{ 在 } (-\delta, \delta)\setminus\{0\} \text{ 上成立}}$$

**概念点**：这是"光滑 $\ne$ 解析"的标准反例。Peano 余项 $o(x^n)$ 只对**每个固定的 $n$** 成立，对 $n$ 没有任何一致控制；Taylor 级数在这里每项都收（全为 0），但不收敛到函数本身。对比：HW8 Q1(c) 展示了"展开存在但 $f''(0)$ 不存在"；本题展示"任意阶展开存在但级数失效"——两个方向的"展开 $\ne$ 唯一确定性"。

---

## Q9（Extra）：二阶 Peano 展开是否强制 $f''(0) = 2a$？

**否**。反例：

$$f(x) = ax^2 + x^3\sin\frac1x\ (x\ne0),\qquad f(0) = 0$$

**验证 $f\in C^1(-1,1)$**：$f'(x) = 2ax + 3x^2\sin\frac1x - x\cos\frac1x\ (x\ne0)$；$f'(0) = \lim_{x\to0}\frac{f(x)}{x} = \lim\big(ax + x^2\sin\frac1x\big) = 0$。且 $\vert f'(x)\vert \le 2a\vert x\vert + 3x^2 + \vert x\vert \to 0 = f'(0)$，$f'$ 在 0 连续 ✓。

**验证展开**：$f(x) = 0 + 0\cdot x + ax^2 + x^3\sin\frac1x$，而 $\vert x^3\sin\frac1x\vert \le \vert x\vert^3 = o(x^2)$ ✓。所以 $f(x) = f(0) + f'(0)x + ax^2 + o(x^2)$ 成立，$a$ 就是那个系数。

**但 $f''(0)$ 不存在**：

$$\frac{f'(x) - f'(0)}{x} = 2a + 3x\sin\frac1x - \cos\frac1x$$

沿 $x_k = \frac{1}{2k\pi}$：$\cos\frac1{x_k} = 1$，极限 $2a - 1$；沿 $x_k' = \frac{1}{(2k+1)\pi}$：$\cos = -1$，极限 $2a + 1$。二阶差商极限不存在。$\blacksquare$

**评注**：(1) 这正是 HW8 Q1(c) 的现象——**二阶 Peano 导数**（展开系数）不必是经典二阶导数；展开的定义不要求可导性。(2) 反过来若**额外假设** $f''(0)$ 存在，则它必等于 $2a$：对 $f'$ 在 0 用一阶 Taylor（或对 $\frac{f(x)-f(0)-f'(0)x}{x^2}\to a$ 用 L'Hôpital 一次），得 $f''(0)/2 = a$。缺的永远只是存在性，不是值。

---

## Q10（Extra）：Newton 迭代 $x_{n+1} = \frac12\big(x_n + \frac a{x_n}\big)$

### (a) 良定义性与收敛到 $\sqrt a$

**良定义**：$x_0 > 0$；若 $x_n > 0$ 则 $x_{n+1} = \frac12(x_n + \frac a{x_n}) > 0$。归纳得一切 $x_n \in (0,\infty)$，除法永远合法。

**下界**（AM–GM，对每个 $n\ge0$）：

$$x_{n+1} = \frac12\Big(x_n + \frac a{x_n}\Big) \ge \sqrt{x_n\cdot\frac a{x_n}} = \sqrt a$$

**单调**：对 $n \ge 1$，$x_n \ge \sqrt a$ $\Longrightarrow$ $\frac a{x_n} \le x_n$ $\Longrightarrow$ $x_{n+1} = \frac{x_n + a/x_n}{2} \le x_n$。

故 $\{x_n\}_{n\ge1}$ 递减有下界 $\sqrt a$ $\Longrightarrow$ 收敛到某 $\ell \ge \sqrt a$。迭代式取极限（右边连续）：$\ell = \frac12(\ell + \frac a\ell)$ $\Longrightarrow$ $\ell^2 = a$ $\Longrightarrow$

$$\boxed{\lim x_n = \sqrt a}$$

### (b) 显式公式

令 $y_n = \dfrac{x_n - \sqrt a}{x_n + \sqrt a}$。直接计算：

$$x_{n+1} - \sqrt a = \frac{x_n^2 - 2\sqrt a\,x_n + a}{2x_n} = \frac{(x_n - \sqrt a)^2}{2x_n},\qquad x_{n+1} + \sqrt a = \frac{(x_n + \sqrt a)^2}{2x_n}$$

相除：

$$y_{n+1} = \Big(\frac{x_n - \sqrt a}{x_n + \sqrt a}\Big)^2 = y_n^2 \quad\Longrightarrow\quad y_n = y_0^{\,2^n}$$

解出 $x_n$：由 $y_n = \frac{x_n - \sqrt a}{x_n + \sqrt a}$ 反解 $x_n = \sqrt a\,\frac{1+y_n}{1-y_n}$：

$$\boxed{x_n = \sqrt a\cdot\frac{1 + y_0^{2^n}}{1 - y_0^{2^n}}},\qquad y_0 = \frac{x_0 - \sqrt a}{x_0 + \sqrt a}\in(-1,1)$$

由于 $\vert y_0\vert < 1$，$y_0^{2^n}\to0$ **二阶指数速度**，$x_n\to\sqrt a$——(a) 的收敛性在这里是免费的副产品，而且精度是"位数翻倍"式的。（数值复核：三组随机 $(a,x_0)$ 迭代 10 步与公式完全一致 ✓。顺带：$x_n = \sqrt a\coth\big(2^n\,\operatorname{artanh}\frac{\sqrt a}{x_0}\big)$ 的等价形式，来自 $\coth$ 倍角公式。）

---

## Q11（Extra）：$\vert f\vert\le1$ 于 $[-1,1]$ $\Longrightarrow$ 存在 $\xi$，$\vert f'''(\xi)\vert\le 24$

**构造**。设 $Q$ 为满足插值条件的三次多项式：

$$Q(\pm1) = f(\pm1),\qquad Q\Big(\pm\frac12\Big) = f\Big(\pm\frac12\Big)$$

令 $g = f - Q$。则 $g$ 在 $[-1,1]$ 内有 4 个零点 $-1 < -\frac12 < \frac12 < 1$。 Rolle 定理连用三次：$g'$ 在 $(-1,1)$ 内有至少 3 个零点，$g''$ 至少 2 个，$g'''$ 至少 1 个 $\xi\in(-1,1)$：

$$f'''(\xi) = g'''(\xi) + Q'''(\xi)\cdot 0\ \text{——即}\quad f'''(\xi) = Q'''(\xi) = 6A$$

其中 $A$ 是 $Q$ 的三次项系数。**求 $A$**（利用节点对称性，不必解全方程组）：$Q(x) = Ax^3 + Bx^2 + Cx + D$，

$$Q(1) - Q(-1) = 2A + 2C = f(1) - f(-1) =: S_1,\qquad Q\Big(\frac12\Big) - Q\Big(-\frac12\Big) = \frac A4 + C = f\Big(\frac12\Big) - f\Big(-\frac12\Big) =: S_2$$

（$B, D$ 在奇差中自动消去。）第二式乘 2 后与第一式相减：$\frac32 A = S_1 - 2S_2$，故

$$A = \frac23\big(f(1) - f(-1)\big) - \frac43\Big(f\big(\tfrac12\big) - f\big(-\tfrac12\big)\Big)$$

**放缩**：$\vert f\vert \le 1$ 给 $\vert f(1) - f(-1)\vert \le 2$、$\vert f(\frac12) - f(-\frac12)\vert \le 2$：

$$\vert A\vert \le \frac23\cdot 2 + \frac43\cdot 2 = 4 \quad\Longrightarrow\quad \vert f'''(\xi)\vert = 6\vert A\vert \le \boxed{24}$$

（用插值多项式语言：$A$ 恰为三阶差商 $f[-1, -\frac12, \frac12, 1]$，且 $f^{(3)}(\xi)/3! =$ 该差商——Rolle $\times 3$ 的系统化版本。）

**24 不能改进**。取 Chebyshev 多项式 $f(x) = T_3(x) = 4x^3 - 3x$：在 $[-1,1]$ 上 $\vert T_3\vert \le 1$ ✓，而 $f''' \equiv 24$ 处处。若把 24 换成任何 $c < 24$，这个 $f$ 在**每一点**都有 $\vert f'''(\xi)\vert = 24 > c$——不存在满足 $\vert f'''(\xi)\vert \le c$ 的 $\xi$。故 24 是最优常数。$\blacksquare$

---

## Thomas Exercises（原题已对照本地 SI 版提取件）

### 7.5 #58　$\lim\limits_{x\to0}(e^x + x)^{1/x}$

指数型：$\ln L = \lim\dfrac{\ln(e^x + x)}{x}$，$\frac00$ 型 L'Hôpital：

$$\ln L = \lim\frac{e^x + 1}{e^x + x} = \frac{2}{1} = 2 \qquad\Longrightarrow\qquad \boxed{L = e^2}$$

（数值：$x = 0.001$ 时值 $\approx 7.378$，$e^2 \approx 7.389$，收敛中 ✓。）

### 7.5 #62　$\lim\limits_{x\to\infty}\Big(\dfrac{x^2+1}{x+2}\Big)^{1/x}$

$$\ln L = \lim_{x\to\infty}\frac{\ln(x^2+1) - \ln(x+2)}{x}\quad\Big(\frac\infty\infty\Big) \overset{L'H}{=} \lim\Big(\frac{2x}{x^2+1} - \frac{1}{x+2}\Big) = 0$$

$$\boxed{L = e^0 = 1}$$

（另一算法：$\frac{x^2+1}{x+2} \sim x$，$\frac{\ln x}{x}\to0$。）

### Practice Exercises #72　$\displaystyle\int_{-2/\sqrt5}^{-\sqrt{6/5}}\frac{dy}{\vert y\vert\sqrt{5y^2 - 3}}$

换元 $u = \sqrt5\,y$（$du = \sqrt5\,dy$）：$y\in[-\frac2{\sqrt5}, -\frac{\sqrt6}{\sqrt5}] \mapsto u\in[-2, -\sqrt6]$，$\sqrt{5y^2-3} = \sqrt{u^2-3}$，$\vert y\vert = \frac{\vert u\vert}{\sqrt5}$：

$$I = \int_{-2}^{-\sqrt6}\frac{du}{\vert u\vert\sqrt{u^2-3}}$$

**符号细节**：$u < 0$ 时 $\dfrac{1}{\vert u\vert} = -\dfrac1u$，故用 Thomas 公式 $\int\frac{du}{u\sqrt{u^2-a^2}} = \frac1a\sec^{-1}\big\vert\frac ua\big\vert + C$ 时要多一个负号：

$$I = \Big[-\frac{1}{\sqrt3}\sec^{-1}\frac{\vert u\vert}{\sqrt3}\Big]_{-2}^{-\sqrt6} = -\frac{1}{\sqrt3}\Big(\sec^{-1}\sqrt2 - \sec^{-1}\frac2{\sqrt3}\Big) = -\frac{1}{\sqrt3}\Big(\frac\pi4 - \frac\pi6\Big) = \boxed{-\frac{\pi}{12\sqrt3}}$$

（$\sec^{-1}\sqrt2 = \arccos\frac1{\sqrt2} = \frac\pi4$；$\sec^{-1}\frac2{\sqrt3} = \arccos\frac{\sqrt3}2 = \frac\pi6$。数值复核：Simpson 积分 $= -0.15114994702$，目标 $-\frac{\pi}{12\sqrt3} = -0.15114994702$ ✓。若漏掉 $\vert y\vert$ 引入的负号，会错成 $+\frac{\pi}{12\sqrt3}$。）

### Practice Exercises #96　$\lim\limits_{x\to\infty}\Big(\dfrac{x^3}{x^2-1} - \dfrac{x^3}{x^2+1}\Big)$

通分比逐个 L'Hôpital 快：

$$\frac{x^3(x^2+1) - x^3(x^2-1)}{(x^2-1)(x^2+1)} = \frac{2x^3}{x^4-1} \longrightarrow \boxed{0}$$

（$\frac{x^4}{x^4}$ 型比较：分子 3 阶、分母 4 阶。数值：$x = 1000$ 时 $0.002$ ✓。）

### Additional & Advanced #5　$\lim\limits_{n\to\infty}\Big(\dfrac{1}{n+1} + \dfrac{1}{n+2} + \cdots + \dfrac{1}{2n}\Big)$

Riemann 和：提因子 $\frac1n$：

$$\sum_{k=1}^n\frac{1}{n+k} = \frac1n\sum_{k=1}^n\frac{1}{1 + k/n} \longrightarrow \int_0^1\frac{dx}{1+x} = \ln 2$$

（函数 $g(x) = \frac1{1+x}$ 在 $[0,1]$ 连续，右端点取样 $x_k = \frac kn$；L17/L20 的可积性保证 Riemann 和收敛。）$\boxed{\ln 2}$

（数值：$n = 10^5$ 时和 $\approx 0.69314468$，$\ln2 \approx 0.69314718$ ✓。）

### Additional & Advanced #16　由函数方程构造 $\tan$

$g$ 可微、含原点的开区间内，满足：i) $g(x+y) = \dfrac{g(x)+g(y)}{1 - g(x)g(y)}$；ii) $\lim_{h\to0}g(h) = 0$；iii) $\lim_{h\to0}\frac{g(h)}{h} = 1$。

**(a) $g(0) = 0$**：由 ii) 直接取 $x = y = 0$：$g(0) = \frac{2g(0)}{1 - g(0)^2}$，即 $g(0)\big(1 - g(0)^2\big) = 2g(0)$，$g(0)\big(1 + g(0)^2\big) = 0$，而 $1 + g(0)^2 > 0$，故 $g(0) = 0$。

**(b) $g'(x) = 1 + g(x)^2$**：按定义，用 i) 展开 $g(x+h)$：

$$\frac{g(x+h) - g(x)}{h} = \frac{1}{h}\cdot\frac{g(x) + g(h) - g(x)\big(1 - g(x)g(h)\big)}{1 - g(x)g(h)} = \frac{g(h)}{h}\cdot\frac{1 + g(x)^2}{1 - g(x)g(h)}$$

$h\to0$：第一个因子 $\to1$（iii），分母 $\to1$（ii，$g(h)\to0$）。故 $g'(x) = 1 + g(x)^2$。

**(c) 解方程**：$g' = 1 + g^2$，$g(0) = 0$。分离变量：$\frac{dg}{1+g^2} = dx$，即 $\arctan g = x + C$；$g(0) = 0$ 给 $C = 0$：

$$\boxed{g(x) = \tan x}$$

（在包含原点的整个区间上成立；性质 i) 正是正切的和角公式，iii) 说 $g'(0) = \sec^2 0 = 1$——题目就是在"从公理重建正切"。）

---

## 写题提醒

1. **Q2(b) 是全卷最大的坑**：$e^x\to1$，任何"把 $\cos$ 在 0 展开、代 $u = e^x$"的做法都是错的——基点必须是 1。
2. **Q5/Q6 先做精度预算再选阶数**：余项 $\approx \frac{(\text{端点})^{\text{阶}}}{\text{阶}! \times (\text{新幂次})}$，先估再展，免得像 Q5 那样展到 4 阶才发现 $8.7\times10^{-6} > 10^{-7}$。
3. **Q6 高估还是低估取决于余项符号**：方向由"截断项之后第一个余项的符号"决定——(a) 展到 $+t^8/24$ 后余项 $<0$ $\Longrightarrow$ 高估；(b) 展到 $+t^6/3$ 后余项 $<0$ $\Longrightarrow$ 高估；(c) 展到 $-t^{14}/5040$ 后余项 $>0$ $\Longrightarrow$ 低估。（若像旧版那样多展一项，符号跟着翻转——所以**结论必须与你实际保留的项数配套**。）Q5 的余项带负号（$-\cos\xi\cdot t^6$ 系），高估。答题时这句话必须写。
4. **Q11 的 24 来自插值节点 $\pm1, \pm\frac12$**：想改常数先问"节点能不能挪"——差商系数和 $\sum\frac{1}{\vert\prod(x_i - x_j)\vert}$ 在 $a = \frac12, b = 1$ 时取最小值 4（乘 6 得 24），这是 Chebyshev 节点的雏形。
