# 反常积分的性质

> 主题：反常积分 · 定义与准则

## 收敛反常积分的性质

**命题（Prop 2.6.3）** 设 $\int_a^\infty f$ 收敛，则：

- (a) 收敛性与下限无关：$\int_a^\infty f=\int_a^c f+\int_c^\infty f$；
- (b) 尾部趋于零：$\int_c^\infty f\to0$（$c\to\infty$）；
- (c) **Cauchy 准则**：$\forall\varepsilon>0\ \exists M$，使 $b_1,b_2>M\Rightarrow\left|\int_{b_1}^{b_2}f\right|<\varepsilon$；
- (d) 绝对收敛若成立则收敛，且 $\left|\int_a^\infty f\right|\le\int_a^\infty|f|$；
- (e) 线性性。

其中 (c) 是判定收敛的主力工具：它把"极限存在"换成"尾部积分可任意小"，不需要知道极限值。

## 绝对收敛与条件收敛

- $\int|f|$ 收敛 $\Rightarrow$ $\int f$ 收敛，称 $\int f$ **绝对收敛**；
- $\int f$ 收敛但 $\int|f|$ 发散，称**条件收敛**。

例如 $\int_1^\infty\frac{\sin x}{x}dx$ 条件收敛（见 [Dirichlet 判别](dirichlet-abel.md)），但 $\int_1^\infty\frac{|\sin x|}{x}dx$ 发散。

## 几个必须澄清的误区

讲义 Ex 2.6.5–2.6.8 澄清：

- $f\to0$ **推不出** $\int f$ 收敛（如 $f=1/x$）；收敛也**推不出** $\int f^2$ 收敛或反之（需具体构造）；
- 若 $\lim_{x\to\infty}f(x)=A$ 存在且 $\int f$ 收敛，则 $A=0$（Ex 2.6.7）——否则 $f$ 最终远离 0，积分发散。$C^1$ 版本：若 $\int f$ 与 $\int f'$ 都收敛，则 $A=\lim f=0$（用 FTC：$f(b)-f(a)=\int_a^b f'$，故 $\lim f$ 存在；再由前结论得 0）。

## Cauchy–Schwarz 与运算

讲义 Ex 2.6.9 把有限区间上的 C–S 推广到无穷区间：

$$\left|\int_a^\infty fg\right|\le\left(\int_a^\infty f^2\right)^{1/2}\left(\int_a^\infty g^2\right)^{1/2},$$

还有三角不等式。这些进而诱导出数列的 $\ell^2$ 不等式（把数列嵌入阶梯函数）。

Ex 2.6.10、2.6.11 说明反常积分也支持**换元**（$g$ 严格增、$g(t)\to\infty$：$\int_a^\infty f=\int_\alpha^\omega f(g)g'$）和**分部积分**（边界项收敛），与有限区间形式相同，只需验证极限存在。

!!! note "讲义对应"
    L39 §6.1.3：Prop 2.6.3（p3–8）、绝对/条件收敛（p18）、Ex 2.6.5–2.6.8（p19–24）、C–S（p25–28）、换元与分部（p29–31）。作业见下方 HW10:Q7/Q10、HW11:Q9。

## 例题与习题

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

