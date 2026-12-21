# Taylor's formula with Lagrange remainder

> Theme: L'Hôpital, Infinitesimals and Taylor · Taylor's formula

## Taylor's formula with Lagrange remainder

The Peano remainder $o(x^n)$ only tells us "the remainder is smaller than $x^n$" but **gives no concrete size**. For error estimates and numerical approximation we need a computable remainder.

**Theorem (Thm 2.4.6, Taylor–Lagrange)** If $f$ is $n+1$ times differentiable on an interval containing $a$ and $x$, then

$$f(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k+\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1},$$

where $\xi$ lies between $a$ and $x$, and can be written $\xi=a+\theta(x-a)$ ($0<\theta<1$).

The last term is the **Lagrange remainder**. It expresses the remainder as "the $(n+1)$-st derivative at some point $\times$ a power"; as long as $f^{(n+1)}$ can be bounded, the error can be bounded.

## Proof idea: Cauchy MVT repeatedly

The proof on p44–47 uses induction + Cauchy's mean value theorem: for $R_n(x)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k$ and $g(x)=(x-a)^{n+1}$, apply Cauchy MVT on $[a,x]$ (note $R_n^{(k)}(a)=0$ and $g^{(k)}(a)=0$ for $k\le n$), lowering the order step by step until $R_n(x)/g(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}$. This proof chain pushes the role of [Cauchy MVT](../derivative/mvt.md) to its limit.

## Common Lagrange expansions

They correspond one-to-one with the Peano expansions, but with a concrete remainder:

$$e^x=1+x+\frac{x^2}{2}+\cdots+\frac{x^n}{n!}+\frac{e^\xi}{(n+1)!}x^{n+1},$$

$$\sin x=x-\frac{x^3}{3!}+\cdots+\frac{\sin^{(n+1)}(\xi)}{(n+1)!}x^{n+1}\quad(\text{remainder analogous}).$$

Since $e^\xi$, $\sin\xi$, $\cos\xi$ are bounded (on a given interval), these remainders can be estimated directly.

## Comparing the forms of remainder

- **Peano remainder** $o((x-a)^n)$: suited to limits (only the fact that the remainder is higher-order is needed), with weak hypotheses (only $n$ derivatives);
- **Lagrange remainder** $\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}$: suited to error estimates and inequalities (gives a concrete bound), with strong hypotheses ($n+1$ derivatives).

The lecture also stresses: $\xi$ in the Lagrange remainder depends on $x$; it is "some point that exists", at an unknown location — enough to bound errors, but one cannot differentiate both sides of the identity to "prove" the formula (that would be circular).

!!! note "Lecture reference"
    L30 §4.3: Thm 2.4.6 (p42, proof by Cauchy MVT p44–47), Lagrange expansions (p48–50). Homework: HW8:Q8, HW9:Q1/Q2/Q7/Q8/Q9 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW8:Q8

#### Question 8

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

### HW9:Q1

##### Q1：Maclaurin 公式（Lagrange 余项，$\theta$ 显式）

###### (a) $e^x\cos x$，5 阶

高阶导数逐次求（乘积法则，两项错位相消是节奏）：

$$f' = e^x(\cos x - \sin x),\quad f'' = -2e^x\sin x,\quad f''' = -2e^x(\sin x + \cos x)$$

$$f^{(4)} = -4e^x\cos x,\quad f^{(5)} = -4e^x(\cos x - \sin x),\quad f^{(6)} = 8e^x\sin x$$

在 $0$ 处取值：$1,\ 1,\ 0,\ -2,\ -4,\ -4$。故

$$P_5(x) = 1 + x - \frac{2x^3}{3!} - \frac{4x^4}{4!} - \frac{4x^5}{5!} = 1 + x - \frac{x^3}{3} - \frac{x^4}{6} - \frac{x^5}{30}$$

$$R_5 = \frac{f^{(6)}(\theta x)}{6!}x^6 = \frac{8e^{\theta x}\sin(\theta x)}{720}x^6 = \boxed{\frac{e^{\theta x}\sin(\theta x)}{90}\,x^6}$$

（可写成 $R_5 = \frac{2^{3}e^{\theta x}\sin(\theta x)}{6!}x^6$；数值验证：$x=0.3$ 时残差 $/x^6 \approx 5.1\times10^{-4}$，落在 $(0,\ e^{0.3}\sin(0.3)/90 \approx 4.4\times10^{-3}]$ 内 ✓）

###### (b) $\ln(1+2x)$，4 阶（$x > -\frac12$）

$$f' = \frac{2}{1+2x},\quad f'' = \frac{-4}{(1+2x)^2},\quad f''' = \frac{16}{(1+2x)^3},\quad f^{(4)} = \frac{-96}{(1+2x)^4},\quad f^{(5)} = \frac{960}{(1+2x)^5}$$

$$P_4(x) = 2x - \frac{4}{2}x^2 + \frac{16}{6}x^3 - \frac{96}{24}x^4 = \boxed{2x - 2x^2 + \frac{8}{3}x^3 - 4x^4}$$

$$R_4 = \frac{f^{(5)}(\theta x)}{5!}x^5 = \boxed{\frac{8x^5}{(1+2\theta x)^5}}$$

###### (c) $(1-x)^{-1/2}$，4 阶（$x<1$）

$f^{(n)}(x) = \dfrac{(2n-1)!!}{2^n}(1-x)^{-\frac{2n+1}{2}}$（归纳可证：每求导一次，指数 $-\frac12\to-\frac32$ 且系数乘 $\frac12\cdot(2n-1)$）。取值 $f^{(n)}(0) = \frac{(2n-1)!!}{2^n}$：

$$P_4(x) = 1 + \frac x2 + \frac{3}{8}x^2 + \frac{5}{16}x^3 + \frac{35}{128}x^4$$

（验证：$\frac{3!!}{2^2\cdot 2!}$ 型组合即 $\frac{1\cdot3}{8},\ \frac{1\cdot3\cdot5}{16\cdot 6}\cdot\frac{1}{1}$$\cdots \cdots$直接按 $\frac{(2n-1)!!}{2^n n!}$ 系数核对：$\frac{3}{8},\ \frac{15}{48},\ \frac{105}{384}$ ✓）

$$R_4 = \frac{f^{(5)}(\theta x)}{5!}x^5 = \frac{1}{120}\cdot\frac{945}{32}(1-\theta x)^{-11/2}x^5 = \boxed{\frac{63}{256}\cdot\frac{x^5}{(1-\theta x)^{11/2}}}$$

###### (d) $\arctan x$，4 阶

$\arctan x$ 的偶数阶导数在 0 全为 0（奇函数），逐阶求导到 5 阶：

$$f''' = \frac{6x^2-2}{(1+x^2)^3},\qquad f^{(4)} = \frac{24x(1-x^2)}{(1+x^2)^4},\qquad f^{(5)} = \frac{24(1-10x^2+5x^4)}{(1+x^2)^5}$$

$f(0)=f''(0)=f^{(4)}(0)=0$，$f'(0)=1$，$f'''(0)=-2$：

$$P_4(x) = \boxed{x - \frac{x^3}{3}},\qquad R_4 = \frac{f^{(5)}(\theta x)}{5!}x^5 = \boxed{\frac{x^5\big(1-10\theta^2x^2+5\theta^4x^4\big)}{5(1+\theta^2x^2)^5}}$$

**另解（更省力，不用算 $f^{(5)}$）**：$f$ 是奇函数 $\Longrightarrow$ $f^{(4)}(0)=0$ $\Longrightarrow$ $P_4 = P_3$，于是 $R_4 = R_3$，可用 **3 阶 Lagrange 形式**（只需 $f^{(4)}$）：

$$R_4(x) = R_3(x) = \frac{f^{(4)}(\theta x)}{4!}x^4 = \frac{\theta\,x^5\,(1-\theta^2x^2)}{(1+\theta^2x^2)^4}$$

这是精确恒等式（两个 $\theta$ 可以不同），且误差界更好算：只需 max $\vert f^{(4)}\vert$。一般规律：**中间系数为零时降一阶用余项**——$\sin/\cos$ 的标准表（L30 p48–50）就是按这个原理写的。若作业严格要求 4 阶形式的 $f^{(5)}(\theta x)$，再回到上面的主解。

---

### HW9:Q2

##### Q2：Taylor 多项式（Peano 余项）

###### (a) $e^{\sin x}$，5 阶

嵌套展开：$u = \sin x = x - \frac{x^3}{6} + \frac{x^5}{120} + o(x^5)$，代入 $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + \frac{u^5}{120} + o(x^5)$（$u = O(x)$ 保证外层余项被压进 $o(x^5)$）：

$$u^2 = x^2 - \frac{x^4}{3} + o(x^5),\qquad u^3 = x^3 - \frac{x^5}{2} + o(x^5),\qquad u^4 = x^4 + o(x^5),\qquad u^5 = x^5 + o(x^5)$$

逐项合并：$x^3$：$-\frac16 + \frac16 = 0$；$x^4$：$-\frac16 + \frac{1}{24} = -\frac18$；$x^5$：$\frac{1}{120} - \frac{1}{12} + \frac{1}{120} = -\frac{1}{15}$。

$$\boxed{e^{\sin x} = 1 + x + \frac{x^2}{2} - \frac{x^4}{8} - \frac{x^5}{15} + o(x^5)}$$

###### (b) $\cos(e^x)$，4 阶

**关键坑**：$e^x \to 1 \ne 0$，不能把 $\cos$ 在 0 处展开套 $u = e^x$——必须按 $\cos(1 + w)$ 展开基点为 1，$w = e^x - 1$：

$$\cos(e^x) = \cos 1\cos w - \sin 1\sin w = \cos 1 - \sin 1\cdot w - \frac{\cos 1}{2}w^2 + \frac{\sin 1}{6}w^3 + \frac{\cos 1}{24}w^4 + o(x^4)$$

其中 $w = x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + o(x^4)$，$w^2 = x^2 + x^3 + \frac{7}{12}x^4 + o(x^4)$，$w^3 = x^3 + \frac32 x^4 + o(x^4)$，$w^4 = x^4 + o(x^4)$。

合并（$x^3$ 的 $\sin 1$ 项 $\mp\frac16\mp\frac16$ 恰好相消）：

$$\boxed{\cos(e^x) = \cos 1 - \sin 1\cdot x - \frac{\sin 1 + \cos 1}{2}x^2 - \frac{\cos 1}{2}x^3 + \frac{5\sin 1 - 6\cos 1}{24}x^4 + o(x^4)}$$

数值验证：$x = 0.2$ 时残差 $\approx 5.2\times 10^{-5}$，与 $x^5$ 同阶 ✓。（$\sin 1,\ \cos 1$ 保留原值即可，不必代数值。）

###### (c) $(\arcsin x)^2$，6 阶

$\arcsin x = x + \frac{x^3}{6} + \frac{3x^5}{40} + o(x^5)$（L26 的标准展开，或由 $(\arcsin x)' = (1-x^2)^{-1/2}$ 用 Q1(c) 逐项积分得到）。平方：

$$(\arcsin x)^2 = x^2 + 2\cdot x\cdot\frac{x^3}{6} + \frac{x^6}{36} + 2\cdot x\cdot\frac{3x^5}{40} + o(x^6) = x^2 + \frac{x^4}{3} + x^6\Big(\frac{1}{36} + \frac{3}{20}\Big) + o(x^6)$$

$$\boxed{(\arcsin x)^2 = x^2 + \frac{x^4}{3} + \frac{8x^6}{45} + o(x^6)}$$

###### (d) $x^x$（$x>0$）在 $x=1$ 的 4 阶 Taylor

写 $x^x = e^{x\ln x}$，令 $t = x - 1$：$x\ln x = (1+t)\ln(1+t) = (1+t)\big(t - \frac{t^2}{2} + \frac{t^3}{3} - \frac{t^4}{4}\big) + o(t^4) = t + \frac{t^2}{2} - \frac{t^3}{6} + \frac{t^4}{12} + o(t^4)$。

代入 $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + o(t^4)$，其中 $u^2 = t^2 + t^3 - \frac{t^4}{12} + o(t^4)$，$u^3 = t^3 + \frac32 t^4 + o(t^4)$，$u^4 = t^4 + o(t^4)$：

$$x^x = 1 + t + t^2 + t^3\Big(-\frac16 + \frac12 + \frac16\Big) + t^4\Big(\frac{1}{12} - \frac{1}{24} + \frac14 + \frac{1}{24}\Big) + o(t^4)$$

$$\boxed{x^x = 1 + (x-1) + (x-1)^2 + \frac{(x-1)^3}{2} + \frac{(x-1)^4}{3} + o\big((x-1)^4\big)}$$

---

### HW9:Q7

##### Q7：余项中 $\theta(h)$ 的唯一性与极限

设 $f\in C^{n+2}(I)$，$f^{(n+2)} > 0$，$x_0\in I$。

###### (a) 存在性与唯一性

**存在性**：这就是 $n$ 阶 Taylor–Lagrange 定理的直接结论（$f$ 有直到 $n+1$ 阶导数、$f^{(n+1)}$ 连续，L31 Thm 2.4.6）：对每个 $h \ne 0$，存在 $\theta\in(0,1)$ 使

$$f(x_0+h) - \sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}h^k = \frac{f^{(n+1)}(x_0+\theta h)}{(n+1)!}h^{n+1}$$

**唯一性**：记 $V(h) = \dfrac{(n+1)!}{h^{n+1}}\Big(f(x_0+h) - \sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}h^k\Big)$（$h$ 固定时是常数）。若 $\theta_1\ne\theta_2$ 都满足要求，则 $f^{(n+1)}(x_0+\theta_1h) = f^{(n+1)}(x_0+\theta_2h) = V$。

由 $f^{(n+2)} > 0$ 与 MVT（L14/Prop 1.2.x：导数恒正 $\Longrightarrow$ 严格增），$f^{(n+1)}$ 在 $I$ 上**严格递增**，故单射：$f^{(n+1)}(x_0+\theta_1h) = f^{(n+1)}(x_0+\theta_2h) \Rightarrow x_0+\theta_1h = x_0+\theta_2h \Rightarrow \theta_1 = \theta_2$（注意 $h<0$ 时 $x_0+\theta h$ 随 $\theta$ 递减，但仍是单射）。$\blacksquare$

###### (b) $\lim_{h\to0}\theta(h) = \frac{1}{n+2}$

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

### HW9:Q8

##### Q8：平坦函数 $e^{-1/x^2}$

###### (a) $f\in C^\infty$ 且所有 $P_n \equiv 0$

**第一步（$x\ne0$ 处的结构）**：归纳证明

$$f^{(k)}(x) = R_k\Big(\frac1x\Big)e^{-1/x^2}\qquad(x\ne0)$$

其中 $R_k$ 是多项式。基础：$f'(x) = \frac{2}{x^3}e^{-1/x^2}$，$R_1(u) = 2u^3$。归纳：$\frac{d}{dx}\big[R_k(\frac1x)e^{-1/x^2}\big] = \Big[-\frac{1}{x^2}R_k'(\frac1x) + \frac{2}{x^3}R_k(\frac1x)\Big]e^{-1/x^2} = R_{k+1}(\frac1x)e^{-1/x^2}$ ✓。

**第二步（关键极限）**：对任意 $m$，$\lim_{u\to\pm\infty}u^m e^{-u^2} = 0$。证明：由 $e^{v} = \sum\frac{v^k}{k!} \ge \frac{v^{m+1}}{(m+1)!}$（$v = u^2 > 0$）得 $u^{2m}e^{-u^2} \le \frac{(m+1)!}{u^2}\to 0$；奇数次幂取绝对值同理。（多项式 $\times$ 高斯衰减 $\Longrightarrow 0$。）

**第三步（$f^{(k)}(0) = 0$ 的归纳）**：$f(0) = 0$。设 $f^{(k-1)}(0) = 0$，则

$$f^{(k)}(0) = \lim_{x\to0}\frac{f^{(k-1)}(x) - f^{(k-1)}(0)}{x} = \lim_{x\to0}\frac{1}{x}R_{k-1}\Big(\frac1x\Big)e^{-1/x^2} = \lim_{u\to\pm\infty}u\,R_{k-1}(u)\,e^{-u^2} = 0$$

（第二步，$uR_{k-1}(u)$ 仍是多项式。）同时 $\lim_{x\to0}f^{(k)}(x) = \lim u\text{-型} = 0 = f^{(k)}(0)$，故每个 $f^{(k)}$ 在 0 连续。归纳完成：$f\in C^\infty(\mathbb{R})$。

**Taylor 多项式**：所有系数 $f^{(k)}(0) = 0$，故

$$\boxed{P_n(x) \equiv 0\qquad\text{对一切 } n \ge 0}$$

###### (b) $f = P_n + o(x^n)$ 成立，但 Taylor 级数不收敛到 $f$

对每个固定 $n$：$f(x) - P_n(x) = e^{-1/x^2}$，且

$$\frac{e^{-1/x^2}}{x^n} = u^n e^{-u^2}\Big(u = \tfrac1x\Big)\to 0 \quad(u\to\pm\infty)$$

（第二步）。故 $f(x) = P_n(x) + o(x^n)$ 对一切 $n$ 成立 ✓。

**但不存在这样的 $\delta$**：$P_n \equiv 0$，所以 $\lim_{n\to\infty}P_n(x) = 0$ 对每个 $x$ 成立。而对任何 $\delta > 0$，取 $x_0\in(0,\delta)$：$f(x_0) = e^{-1/x_0^2} > 0 \ne 0$。故

$$\boxed{\text{不存在 } \delta > 0 \text{ 使 } f = \lim_n P_n \text{ 在 } (-\delta, \delta)\setminus\{0\} \text{ 上成立}}$$

**概念点**：这是"光滑 $\ne$ 解析"的标准反例。Peano 余项 $o(x^n)$ 只对**每个固定的 $n$** 成立，对 $n$ 没有任何一致控制；Taylor 级数在这里每项都收（全为 0），但不收敛到函数本身。对比：HW8 Q1(c) 展示了"展开存在但 $f''(0)$ 不存在"；本题展示"任意阶展开存在但级数失效"——两个方向的"展开 $\ne$ 唯一确定性"。

---

### HW9:Q9

##### Q9（Extra）：二阶 Peano 展开是否强制 $f''(0) = 2a$？

**否**。反例：

$$f(x) = ax^2 + x^3\sin\frac1x\ (x\ne0),\qquad f(0) = 0$$

**验证 $f\in C^1(-1,1)$**：$f'(x) = 2ax + 3x^2\sin\frac1x - x\cos\frac1x\ (x\ne0)$；$f'(0) = \lim_{x\to0}\frac{f(x)}{x} = \lim\big(ax + x^2\sin\frac1x\big) = 0$。且 $\vert f'(x)\vert \le 2a\vert x\vert + 3x^2 + \vert x\vert \to 0 = f'(0)$，$f'$ 在 0 连续 ✓。

**验证展开**：$f(x) = 0 + 0\cdot x + ax^2 + x^3\sin\frac1x$，而 $\vert x^3\sin\frac1x\vert \le \vert x\vert^3 = o(x^2)$ ✓。所以 $f(x) = f(0) + f'(0)x + ax^2 + o(x^2)$ 成立，$a$ 就是那个系数。

**但 $f''(0)$ 不存在**：

$$\frac{f'(x) - f'(0)}{x} = 2a + 3x\sin\frac1x - \cos\frac1x$$

沿 $x_k = \frac{1}{2k\pi}$：$\cos\frac1{x_k} = 1$，极限 $2a - 1$；沿 $x_k' = \frac{1}{(2k+1)\pi}$：$\cos = -1$，极限 $2a + 1$。二阶差商极限不存在。$\blacksquare$

**评注**：(1) 这正是 HW8 Q1(c) 的现象——**二阶 Peano 导数**（展开系数）不必是经典二阶导数；展开的定义不要求可导性。(2) 反过来若**额外假设** $f''(0)$ 存在，则它必等于 $2a$：对 $f'$ 在 0 用一阶 Taylor（或对 $\frac{f(x)-f(0)-f'(0)x}{x^2}\to a$ 用 L'Hôpital 一次），得 $f''(0)/2 = a$。缺的永远只是存在性，不是值。

---
