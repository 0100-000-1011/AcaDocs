# Applications of Taylor: limits and approximation

> Theme: L'Hôpital, Infinitesimals and Taylor · Taylor's formula

## Computing limits with Taylor expansions

Taylor expansion is the most systematic method for $0/0$ limits: expand every function up to "the first term that does not cancel", then divide.

**Composite expansions** (Example 2.4.28 in the lecture) use "substitution + uniqueness of coefficients":

- $e^{\sin x}$: first $\sin x=x-\frac{x^3}{6}+o(x^3)$, substitute into $e^u=1+u+\frac{u^2}2+o(u^2)$ to get

$$e^{\sin x}=1+x+\frac{x^2}{2}+o(x^3).$$

- $\sin(e^x)$, $\cos(e^x)$: write $e^x=1+(e^x-1)$, then use $\sin(1+w)=\sin1\cos w+\cos1\sin w$ expanded at $w=0$. **Key trap**: $e^x\to1$ as $x\to0$, not $0$, so $\sin$ and $\cos$ must be expanded about $1$; one cannot use $\sin w\sim w$.

## Limits involving integrals

Example 2.4.33 in the lecture: when an integral contains a parameter $x$, expand the integrand and prove that the remainder is a **uniform** $O$ on $t\in[0,\vert x\vert]$, so that term-by-term integration is legitimate. For example

$$\frac{\int_0^x\sin(x^4+t^4)dt}{\int_0^x(\sqrt{\cos(xt)}-1)dt}$$

has numerator $\sim\int_0^x(x^4+t^4)dt=x^5+\frac{x^9}{5}\sim x^5$ and denominator $\sim\int_0^x(-\frac{(xt)^2}{4})dt=-\frac{x^3}{12}$; the ratio requires higher-order expansion and gives $-\frac{72}{5}$. Uniformity ensures the integrated remainder is still higher order.

## $1^\infty$ limits

For $f(x)^{g(x)}$ ($f\to1$, $g\to\infty$), take logarithms $g\ln f$ and expand using $\ln(1+u)=u-\frac{u^2}{2}+\cdots$. Example 2.4.34 in the lecture demonstrates this.

## Approximate computation and error budgeting

Example 2.4.35 in the lecture: approximate $\int_0^a e^{-x^2}dx$ by Taylor polynomials. Write $e^{-x^2}=\sum_{k=0}^n\frac{(-1)^k x^{2k}}{k!}+R_n$, integrate term by term, and the error satisfies

$$\left|\int_0^a R_n\right|\le\frac{a^{2n+3}}{(n+1)!(2n+3)}.$$

Given a required accuracy (say $10^{-6}$), solve for the needed $n$. This is a direct application of the Lagrange remainder — showing the value of "controllable error".

## Quadratic convergence of Newton's method

Example 2.4.36 in the lecture analyses the Newton error with Taylor expansions: let $x_n=x^*+e_n$; expand $f(x_n)=f'(x^*)e_n+\frac{f''(\xi)}{2}e_n^2$, substitute into $x_{n+1}=x_n-f(x_n)/f'(x_n)$ to get $e_{n+1}\approx\frac{f''}{2f'}e_n^2$, i.e. the error shrinks quadratically. See [Newton's method](../derivative/newton.md).

!!! note "Lecture reference"
    L31 §4.3 continued: composite expansions in Ex 2.4.28 (p4–11), limits with integrals (p17–22), $1^\infty$ (p23–31), error budgets (p32–35), Newton convergence (p36–41). Homework: HW9:Q3/Q4/Q5/Q6/Q11 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW9:Q3

##### Q3：极限（Taylor 展开）

###### (a) $\lim\limits_{x\to0}\dfrac{\arcsin x - \arctan x}{x^3}$

$\arcsin x = x + \frac{x^3}{6} + o(x^3)$，$\arctan x = x - \frac{x^3}{3} + o(x^3)$。差：$\frac{x^3}{6} + \frac{x^3}{3} = \frac{x^3}{2}$。

$$\boxed{\dfrac12}$$

###### (b) $\lim\limits_{x\to0}\dfrac{\tan x - \sin x - \frac{x^3}{2}}{x^5}$

$\tan x = x + \frac{x^3}{3} + \frac{2x^5}{15} + o(x^5)$，$\sin x = x - \frac{x^3}{6} + \frac{x^5}{120} + o(x^5)$。

$\tan x - \sin x = \frac{x^3}{2} + x^5\Big(\frac{2}{15} - \frac{1}{120}\Big) = \frac{x^3}{2} + \frac{15x^5}{120} = \frac{x^3}{2} + \frac{x^5}{8} + o(x^5)$。

减去 $\frac{x^3}{2}$ 后除以 $x^5$：

$$\boxed{\dfrac18}$$

###### (c) $\lim\limits_{x\to0}\dfrac{\big(\frac{e^x-1}{x}\big)^{1/x} - \sqrt e}{x}$

$\frac{e^x-1}{x} = 1 + \frac x2 + \frac{x^2}{6} + o(x^2)$。取对数（令 $u = \frac x2 + \frac{x^2}{6} + o(x^2)$）：

$$\frac1x\ln\Big(1 + u\Big) = \frac1x\Big(u - \frac{u^2}{2} + o(x^2)\Big) = \frac1x\Big(\frac x2 + \frac{x^2}{6} - \frac{x^2}{8} + o(x^2)\Big) = \frac12 + \frac{x}{24} + o(x)$$

故 $\big(\frac{e^x-1}{x}\big)^{1/x} = e^{1/2}\,e^{x/24 + o(x)} = \sqrt e\big(1 + \frac{x}{24} + o(x)\big)$，分子 $= \frac{\sqrt e}{24}x + o(x)$：

$$\boxed{\dfrac{\sqrt e}{24}}$$

###### (d) $\lim\limits_{x\to+\infty}x^2\Big[\big(1+\frac1x\big)^x - e + \frac{e}{2x}\Big]$

令 $\delta = \frac1x$。$\frac{\ln(1+\delta)}{\delta} = 1 - \frac{\delta}{2} + \frac{\delta^2}{3} - \frac{\delta^3}{4} + o(\delta^3)$，故 $s := x\ln(1+\frac1x) - 1 = -\frac{\delta}{2} + \frac{\delta^2}{3} - \frac{\delta^3}{4} + o(\delta^3)$。

$e^s = 1 + s + \frac{s^2}2 + \frac{s^3}6 + o(\delta^3)$，其中 $s^2 = \frac{\delta^2}{4} - \frac{\delta^3}{3} + o(\delta^3)$，$s^3 = -\frac{\delta^3}{8} + o(\delta^3)$：

$$\big(1+\tfrac1x\big)^x = e\Big(1 - \frac{\delta}{2} + \frac{11\delta^2}{24} - \frac{7\delta^3}{16} + o(\delta^3)\Big)$$

方括号内 $= \frac{11e}{24}\delta^2 + o(\delta^2)$，乘 $x^2 = \delta^{-2}$：

$$\boxed{\dfrac{11e}{24}}$$

---

### HW9:Q4

##### Q4：含变限积分的极限

###### (a) $\lim\limits_{x\to0}\dfrac1{x^5}\displaystyle\int_0^x\big(e^{xt} - 1 - xt\big)dt$

对固定的 $x\to0$，$t\in[0,x]$ 时 $xt\to0$，可展开（余项一致：$\big|e^{xt} - \sum_{k\le 3}\frac{(xt)^k}{k!}\big| \le \frac{(xt)^4}{24}e^{|xt|} \le \frac{x^8}{24}e^{x^2}$）：

$$e^{xt} - 1 - xt = \frac{x^2t^2}{2} + \frac{x^3t^3}{6} + \frac{x^4t^4}{24} + \frac{x^5t^5}{120} + \text{(高阶)}$$

逐项积分 $\int_0^x t^n dt = \frac{x^{n+1}}{n+1}$：

$$\int_0^x\big(e^{xt}-1-xt\big)dt = \frac{x^2}{2}\cdot\frac{x^3}{3} + \frac{x^3}{6}\cdot\frac{x^4}{4} + O(x^9)\cdot e^{x^2} = \frac{x^5}{6} + \frac{x^7}{24} + O(x^9)$$

除以 $x^5$：

$$\boxed{\dfrac16}$$

（换元 $s = xt$ 化成 $\frac1x\int_0^{x^2}(e^s - 1 - s)ds$ 亦可，结果一致。）

###### (b) $\lim\limits_{x\to0}\Big(\dfrac1x\displaystyle\int_0^x e^{-t^2}dt\Big)^{1/x^2}$

分子展开：$\int_0^x e^{-t^2}dt = x - \frac{x^3}{3} + \frac{x^5}{10} + o(x^5)$（$e^{-t^2} = 1 - t^2 + \frac{t^4}{2} + o(t^4)$ 逐项积分），故

$$A(x) := \frac1x\int_0^x e^{-t^2}dt = 1 - \frac{x^2}{3} + \frac{x^4}{10} + o(x^4)$$

取对数：$\ln A = \big(-\frac{x^2}{3} + \frac{x^4}{10}\big) - \frac12\big(-\frac{x^2}{3}\big)^2 + o(x^4) = -\frac{x^2}{3} + x^4\Big(\frac{1}{10} - \frac{1}{18}\Big) + o(x^4) = -\frac{x^2}{3} + \frac{2x^4}{45} + o(x^4)$。

$$\frac{\ln A(x)}{x^2} \to -\frac13 \qquad\Longrightarrow\qquad \boxed{e^{-1/3}}$$

---

### HW9:Q5

##### Q5：$\int_0^{1/2}\frac{1-\cos t}{t^2}dt$ 的有理逼近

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

### HW9:Q6

##### Q6：三个积分的有理逼近（$\vert I - A\vert < 10^{-6}$）

###### (a) $\displaystyle\int_0^{1/2} e^{-t^2}dt$

**先做预算再选阶**：$10^{-6}$ 只要 5 项（$k = 0..4$），第 6 项不必算。$e^{-u}$ 的 4 阶 Lagrange（$\varphi^{(5)}(u) = -e^{-u} < 0$）：

$$e^{-t^2} = 1 - t^2 + \frac{t^4}{2} - \frac{t^6}{6} + \frac{t^8}{24} \underbrace{-\ \frac{e^{-\eta(t)}\,t^{10}}{120}}_{\text{余项} < 0},\qquad \eta(t)\in(0,t^2)$$

逐项积分：

$$A = \frac12 - \frac{1}{24} + \frac{1}{320} - \frac{1}{5376} + \frac{1}{110592} = \boxed{\frac{1785491}{3870720}} \approx 0.4612814$$

$$|I - A| \le \frac{1}{120}\int_0^{1/2}t^{10}dt = \frac{(1/2)^{11}}{120\cdot 11} = \frac{1}{2703360} \approx 3.7\times10^{-7} < 10^{-6}\ \checkmark$$

余项 $<0$ $\Longrightarrow$ $I < A$：**A 是高估**。（数值：$I - A \approx -3.57\times10^{-7}$ ✓）

###### (b) $\displaystyle\int_0^{1/4}\ln(1+t^2)dt$

预算：$a = 1/4$ 很小，3 项就够。$\ln(1+u)$ 的 3 阶 Lagrange（$f^{(4)}(u) = -\frac{6}{(1+u)^4}$）：

$$\ln(1+t^2) = t^2 - \frac{t^4}{2} + \frac{t^6}{3} \underbrace{-\ \frac{t^8}{4(1+\eta(t))^4}}_{\text{余项} < 0},\qquad \eta(t)\in(0,t^2)$$

$$A = \int_0^{1/4}\Big(t^2 - \frac{t^4}{2} + \frac{t^6}{3}\Big)dt = \frac{1}{192} - \frac{1}{10240} + \frac{1}{344064} = \boxed{\frac{8797}{1720320}} \approx 0.0051136$$

$$|I - A| \le \frac14\int_0^{1/4}t^8dt = \frac{(1/4)^9}{36} = \frac{1}{9437184} \approx 1.1\times10^{-7} < 10^{-6}\ \checkmark$$

余项 $<0$ $\Longrightarrow$ **A 是高估**。（数值：$I - A \approx -1.02\times10^{-7}$ ✓）

###### (c) $\displaystyle\int_0^1 \sin(t^2)dt$

预算：3 项不够（第 4 项 $\frac{1}{7!\cdot 15} \approx 1.3\times10^{-5} > 10^{-6}$），4 项已是最小阶数。$\sin u$ 的 7 阶 Lagrange（$f^{(9)} = \cos$）：

$$\sin(t^2) = t^2 - \frac{t^6}{6} + \frac{t^{10}}{120} - \frac{t^{14}}{5040} + \frac{\cos(\eta(t))\,t^{18}}{362880},\qquad \eta(t)\in(0,t^2)\subseteq(0,1)$$

$$A = \frac13 - \frac{1}{42} + \frac{1}{1320} - \frac{1}{75600} = \boxed{\frac{258019}{831600}} \approx 0.310268158$$

$$|I - A| \le \frac{1}{362880}\int_0^1 t^{18}dt = \frac{1}{19\cdot 362880} = \frac{1}{6894720} \approx 1.5\times10^{-7} < 10^{-6}\ \checkmark$$

$\eta(t)\in(0,1)$ $\Longrightarrow$ $\cos(\eta) > 0$ $\Longrightarrow$ 余项 $>0$：**A 是低估**。（数值：$I - A \approx +1.44\times10^{-7}$ ✓）

---

### HW9:Q11

##### Q11（Extra）：$\vert f\vert\le1$ 于 $[-1,1]$ $\Longrightarrow$ 存在 $\xi$，$\vert f'''(\xi)\vert\le 24$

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
