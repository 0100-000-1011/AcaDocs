# Improper integrals: definition and Cauchy criterion

> Theme: Improper Integrals · Definitions and criteria

## Improper integrals: two kinds

The Riemann integral requires a bounded interval and a bounded integrand. When either fails, we need **improper integrals** (generalised integrals).

**Case 1: unbounded interval**

$$\int_a^\infty f(x)\,dx:=\lim_{b\to\infty}\int_a^b f(x)\,dx,$$

$$\int_{-\infty}^b f(x)\,dx:=\lim_{a\to-\infty}\int_a^b f(x)\,dx.$$

The two-sided $\int_{-\infty}^{\infty}f$ is defined by **both half-lines converging separately and then being added**: $\int_{-\infty}^c f+\int_c^\infty f$, with the two halves taking limits **independently**.

**Case 2: unbounded integrand** (integral with a singularity) If $f$ is unbounded near $c$ ($c$ the singular point, usually an endpoint), e.g. $\int_a^c f=\lim_{t\to c^-}\int_a^t f$.

If the limit exists and is finite, the integral **converges**; otherwise it **diverges**.

## Symmetric truncation is not the definition

Question (p14) in the lecture stresses: $\lim_{b\to\infty}\int_{-b}^b f(x)\,dx$ (symmetric truncation) is **not** the definition of $\int_{-\infty}^\infty f$. It is a weaker object — the **Cauchy principal value** (PV).

Counterexample: $f(x)=x$. The symmetric truncation $\int_{-b}^b x\,dx=0$ for every $b$, with limit $0$; but $\int_0^\infty x\,dx$ diverges, so the genuine improper integral diverges. Taking another path, $\int_{-b}^{2b}x\,dx=\frac32b^2\to\infty$ gives another answer — different paths give different values; there is no definite value at all.

Another example: $\int_{-\infty}^{\infty}\sin x\,dx$ diverges ($\int_0^b\sin x=1-\cos b$ oscillates on each half-line), but the symmetric truncation is $0$ by oddness, i.e. $\mathrm{PV}\int\sin x=0$. The principal value exists while the integral diverges. Only when the improper integral genuinely converges does the principal value equal it.

## A few basic examples

Example 2.6.1 in the lecture:

- $\int_0^b e^{-x}dx\to1$ converges;
- $\int_0^\infty e^{-ax}\cos kx\,dx$, $\int e^{-ax}\sin kx\,dx$: compute in one stroke via the complex exponential $\int e^{-(a+ki)x}dx=\frac1{a+ki}$ ($a>0$); real/imaginary parts give the two integrals;
- $\int_0^\infty\sin^2x\,dx$ diverges ($\sin^2x=\frac{1-\cos2x}{2}$, the constant term diverges);
- $\int_0^\infty\sin x\,dx$ diverges (oscillation);
- $\int_0^\infty e^{-x^2}dx$ converges (bounded and increasing, guaranteed by MCT, see [the monotone convergence theorem](mct.md)).

**The $p$-integral**: $\int_1^\infty\frac{dx}{x^p}$ converges iff $p>1$ (Ex 2.6.2) — the benchmark for all comparison tests below.

## The Cauchy criterion

One can decide convergence without knowing the limit value:

**Theorem (Thm 2.6.1/2.6.2)** A function limit exists iff the Cauchy criterion holds: for every $\varepsilon>0$ there is $M$ such that $x_1,x_2>M\Rightarrow\vert f(x_1)-f(x_2)\vert<\varepsilon$. The sequence version is analogous.

Applied to improper integrals: $\int_a^\infty f$ converges iff for every $\varepsilon>0$ there is $M$ such that $b_1,b_2>M\Rightarrow\left|\int_{b_1}^{b_2}f\right|<\varepsilon$ (see [properties of improper integrals](improper-props.md)). The value of the Cauchy criterion is that it needs no "candidate limit".

Example: $\cos(1/x)$ has no limit as $x\to0^+$; by the Cauchy criterion take $x_n=1/(2n\pi)$ (value $1$) and $x_n'=1/((2n+1)\pi)$ (value $-1$); the two points can be arbitrarily close yet the values differ by $2>\varepsilon_0$, so the Cauchy criterion fails.

!!! note "Lecture reference"
    L38 §6.1: five probes in Ex 2.6.1 (p3–9), definition and the symmetric-truncation trap (p10–14), Fourier transform (p16–24), p-integrals (p25–26), Cauchy criterion (p27–36). Homework: HW10:Q3/Q4/Q5/Q8, HW12:Q1/Q4 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW10:Q3

##### Q3

$f_a(x) = \dfrac{ax+1}{x^2+2x+5} = \dfrac{ax+1}{(x+1)^2+4}$。

###### (a) 收敛性

拆分子：$ax+1 = \frac a2(2x+2) + (1-a)$，

$$f_a(x) = \frac{a}{2}\cdot\frac{2x+2}{x^2+2x+5} + (1-a)\cdot\frac{1}{(x+1)^2+4}$$

- 第二项在 $\mathbb R$ 上可积（arctan 型，L38）。
- 第一项的原函数是 $\frac a2\ln(x^2+2x+5)$，$\pm\infty$ 处发散如 $\pm\infty$——当 $a\neq0$ 时两个单侧反常积分分别发散到 $\pm\infty$（$a>0$）或 $\mp\infty$（$a<0$），**不收敛**。
- $a = 0$：$\int_{-\infty}^{\infty}\frac{dx}{(x+1)^2+4} = \Big[\frac12\arctan\frac{x+1}{2}\Big]_{-\infty}^{\infty} = \frac12\Big(\frac\pi2-(-\frac\pi2)\Big) = \dfrac{\pi}{2}$。

$$\boxed{\text{收敛} \iff a=0,\qquad \int_{-\infty}^{\infty} f_0 = \frac{\pi}{2}}$$

###### (b) 对称截断极限

原函数 $F(x) = \frac a2\ln(x^2+2x+5) + \frac{1-a}{2}\arctan\frac{x+1}{2}$。

$$\int_{-R}^{R} f_a = \frac a2\ln\frac{R^2+2R+5}{R^2-2R+5} + \frac{1-a}{2}\Big(\arctan\frac{R+1}{2}-\arctan\frac{1-R}{2}\Big)$$

- $\ln$ 项：比值 $\to 1$，$\to 0$（对每个 $a$，包括 $a\neq0$——这就是 $\ln$ 发散被对称截断抵消的地方）。
- $\arctan$ 项：$\to \frac{1-a}{2}\cdot\pi$。

$$\boxed{\lim_{R\to\infty}\int_{-R}^{R} f_a = \frac{\pi(1-a)}{2}}$$

**概念点**：$a\neq0$ 时这个极限存在但**不是**反常积分的值（(a) 已证发散）——对称截断是主值意义下的量，与收敛性定义（两个单侧独立取极限）不同。这正是 Thomas 8.8 #66 的现象。

---

### HW10:Q4

##### Q4

$f$ 在 $(-1,0)\cup(0,1)$ 可导，$\vert f'\vert\le2$。

###### (a)

**右极限存在**：对 $0<x<y<1$，$f$ 在 $[x,y]$ 上连续、$(x,y)$ 内可导（$[x,y]\subset(0,1)$），MVT 给

$$\vert f(x)-f(y)\vert \le 2\vert x-y\vert$$

对任意 $\varepsilon>0$ 取 $\delta = \varepsilon/2$：$0<x<y<\delta$ 时 $\vert f(x)-f(y)\vert\le 2(y-x) < \varepsilon$。$(f(x))_{x\to0^+}$ 满足 Cauchy 准则 $\Longrightarrow$ $\lim_{x\to0^+}f(x) = L^+$ 存在。同理 $\lim_{x\to0^-}f(x) = L^-$ 存在。

**两个极限相等**：令 $x\to0^+$，条件 $\vert f(x)-f(-x)\vert\le x\to0$ 给 $L^+ = L^-$。

由单侧极限存在且相等，$\lim_{x\to0}f(x)$ 存在。$\blacksquare$

**实质**：$\vert f'\vert\le2$ 单独就保证了两个单侧极限都存在（Lipschitz $\Longrightarrow$ Cauchy）；条件 $\vert f(x)-f(-x)\vert\le x$ 只负责把两侧"焊"到一起。

###### (b)

$$f(x) = \begin{cases} 1, & x\in(0,1)\\ -1, & x\in(-1,0)\end{cases}$$

$f' \equiv 0$，满足 $\vert f'\vert\le2$；但 $f(x)\to1$、$f(x)\to-1$，极限不存在。（它违反的恰是 (a) 的条件：$\vert f(x)-f(-x)\vert = 2 > x$ 当 $x<2$。）

---

### HW10:Q5

##### Q5

###### $(s_n)$ 收敛

 telescope：$\displaystyle\sum_{k=1}^m\frac{1}{k(k+1)} = \sum\Big(\frac1k-\frac{1}{k+1}\Big) = 1-\frac{1}{m+1} \to 1$。

对 $m>n$：

$$\vert s_m - s_n\vert \le \sum_{k=n+1}^{m}\frac{\vert b_k\vert}{k(k+1)} \le \sum_{k=n+1}^{m}\frac{1}{k(k+1)} = \frac{1}{n+1}-\frac{1}{m+1} < \frac{1}{n+1}$$

给 $\varepsilon>0$ 取 $N = \lceil 1/\varepsilon\rceil$：$n>N$ 时 $\vert s_m-s_n\vert<\varepsilon$。$(s_n)$ 是 Cauchy 序列，由实数完备性收敛。$\blacksquare$

（注意不能证"单调"——$b_k$ 可正可负；必须走 Cauchy。这与 Q9(a) 是同一个模式。）

###### $(t_n)$ 发散

$k\ge1$ 时 $k+\sqrt k\le 2k$，故

$$\frac{1}{k+\sqrt k} \ge \frac{1}{2k} \implies t_n \ge \frac12\sum_{k=1}^n\frac1k$$

调和级数发散（L40 的 $p$-判据 $p=1$，或老式的 $\sum\frac1k > \int$ 论证），故 $t_n\to+\infty$。$\blacksquare$

---

### HW10:Q8

##### Q8

$f$ 在 $(0,\infty)$ 可导，$\vert f'\vert\le1\ (x\ge1)$，$\int_1^\infty f$ 收敛。**证** $f\to0$。

**Cauchy 准则**（L39）：$\int_1^\infty f$ 收敛 $\Longrightarrow$ $\forall\varepsilon>0\ \exists R_0$，$R_2>R_1>R_0$ 时 $\big\vert\int_{R_1}^{R_2}f\big\vert<\varepsilon$。

反证：设 $f\not\to0$，则 $\exists\varepsilon_0>0$ 与 $x_n\to\infty$ 使 $\vert f(x_n)\vert\ge\varepsilon_0$。取子列使 $x_{n+1}>x_n+2$，且不妨设 $f(x_n)\ge\varepsilon_0$（否则对 $-f$ 论证，或按符号拆子列）。

**MVT 造下界**：$x\in[x_n, x_n+\frac{\varepsilon_0}{2}]$ 时

$$f(x) \ge f(x_n) - \vert f(x)-f(x_n)\vert \ge \varepsilon_0 - \vert x - x_n\vert \ge \frac{\varepsilon_0}{2}$$

（用了 $\vert f(x)-f(x_n)\vert\le\vert f'(\xi)\vert\le\vert x-x_n\vert$。）区间长度 $\frac{\varepsilon_0}{2}$，互不相交，故

$$\int_{x_n}^{x_n+\varepsilon_0/2} f \ge \frac{\varepsilon_0^2}{4}$$

但 Cauchy 准则取 $\varepsilon = \frac{\varepsilon_0^2}{8}$、$R_0$ 相应：$n$ 大时 $x_n>R_0$，得 $\int_{x_n}^{x_n+\varepsilon_0/2}f < \frac{\varepsilon_0^2}{8}$——矛盾。$\blacksquare$

**注意**：没有 $\vert f'\vert$ 的控制这题是假的（$f$ 可以在尖峰上瘦到积分小但峰值不减）——导数界把尖峰的**宽度**锁死了，峰值 $\varepsilon_0$ 强制宽度 $\ge\varepsilon_0/2$ 的"肥尾巴"，与积分收敛矛盾。

---

### HW12:Q1

##### Q1

###### (a) $\int_0^1\frac{\ln x}{\sqrt x}dx=-4$

令 $x=t^2$，$dx=2t\,dt$：

$$\int_0^1\frac{2\ln t}{t}\cdot2t\,dt=4\int_0^1\ln t\,dt=4\Big[t\ln t-t\Big]_0^1=\boxed{-4}.$$

（收敛端点：$t\ln t\to0$。）

###### (b) $\int_0^1\frac{dx}{(1+x)\sqrt{x(1-x)}}=\dfrac{\pi}{\sqrt2}$

令 $x=\sin^2\theta$，$\sqrt{x(1-x)}=\sin\theta\cos\theta$，$dx=2\sin\theta\cos\theta\,d\theta$：

$$I=\int_0^{\pi/2}\frac{2\,d\theta}{1+\sin^2\theta}.$$

再令 $t=\tan\theta$，$d\theta=\frac{dt}{1+t^2}$，$1+\sin^2\theta=\frac{1+2t^2}{1+t^2}$：

$$I=2\int_0^\infty\frac{dt}{1+2t^2}=2\cdot\frac1{\sqrt2}\Big[\arctan(\sqrt2\,t)\Big]_0^\infty=\sqrt2\cdot\frac\pi2=\boxed{\frac\pi{\sqrt2}}.$$

###### (c) $\int_0^\infty\big(\frac1{x+1}-\frac1{x+3}\big)dx=\ln3$

部分分式已拆好，直接积：

$$I=\Big[\ln\frac{x+1}{x+3}\Big]_0^\infty=\ln1-\ln\frac13=\boxed{\ln3}.$$

注意：不能拆成两个发散积分再相减；必须先在有限区间上合并，再取极限（这正是 L38 p14 的陷阱）。

---

### HW12:Q4

##### Q4

###### (a) $\int_1^\infty|ff'|<\infty$

逐点 AM–GM：

$$|f(x)f'(x)|\le\frac12\big(f(x)^2+f'(x)^2\big).$$

两边在 $[1,\infty)$ 上积分，右端有限，故 $\int_1^\infty|ff'|$ 收敛。

###### (b) $\lim_{x\to\infty}f(x)=0$

由 (a)，$g=f^2$ 满足 $g'=2ff'\in L^1(1,\infty)$，故

$$f(x)^2=f(1)^2+2\int_1^x ff'$$

当 $x\to\infty$ 有有限极限 $L\ge0$。若 $L>0$，则 $f(x)^2\ge L/2$ 对所有充分大的 $x$ 成立，从而 $\int^\infty f^2=\infty$，矛盾。故 $L=0$，即 $f(x)^2\to0$，

$$\boxed{\lim_{x\to\infty}f(x)=0}.$$

（关键：$(f^2)'\in L^1$ 保证 $f^2$ 有极限；再用 $\int f^2<\infty$ 排除非零极限。）

---
