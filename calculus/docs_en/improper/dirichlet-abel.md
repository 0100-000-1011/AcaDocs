# Dirichlet's and Abel's tests

> Theme: Improper Integrals · Dirichlet's and Abel's tests

## Tests for sign-changing functions

The [comparison tests](comparison-tests.md) above require $f\ge0$. When $f$ changes sign (e.g. $\sin x$), new tools are needed; the core idea is "bounded oscillatory part $\times$ monotone part tending to zero".

## The second mean value formula (recap)

**Lemma 2.6.8** If $g$ is monotone and $f$ integrable, then

$$\int_a^b fg=g(a)\int_a^\xi f+g(b)\int_\xi^b f\quad(\exists\xi\in[a,b]).$$

This restates [the second mean value formula of L37](../integral-tech/second-mvt.md) and is the engine of the Dirichlet/Abel proofs.

## Dirichlet's test

**Theorem (Thm 2.6.9)** If

- $f$ is integrable on every finite interval $[a,u]$, and its primitive $F(u)=\int_a^u f$ is **bounded**: $\vert F(u)\vert\le M$;
- $g$ is monotone and $\lim_{x\to\infty}g(x)=0$,

then $\int_a^\infty f\,g$ converges.

**Proof** (second mean value + Cauchy criterion): for $u_1<u_2$, $\int_{u_1}^{u_2}fg=g(u_1)\int_{u_1}^\xi f+g(u_2)\int_\xi^{u_2}f$. Since $\int_{u_1}^t f=F(t)-F(u_1)$ is bounded ($\le2M$), and $g(u_1),g(u_2)\to0$ as $u_1,u_2$ grow, $\vert\int_{u_1}^{u_2}fg\vert\le 4M\max(\vert g(u_1)\vert,\vert g(u_2)\vert)<\varepsilon$. The Cauchy criterion holds, so the integral converges.

![Dirichlet's test](../assets/figs/dirichlet.svg)

## Typical applications

**Ex 2.6.30(a)**: $\int_1^\infty\frac{\sin x}{x^\alpha}dx$ converges for $0<\alpha\le1$. Take $f=\sin x$ ($F(u)=-\cos u$ bounded), $g=1/x^\alpha\downarrow0$; Dirichlet applies. But it is **not absolutely convergent**: $\sin^2x=\frac{1-\cos2x}{2}$, so $\int\frac{\sin^2x}{x^\alpha}dx$ diverges because $\int\frac{dx}{x^\alpha}$ diverges, hence $\int\frac{|\sin x|}{x^\alpha}$ diverges (using $\vert\sin x\vert\ge\sin^2x$). More generally $\int\frac{|\sin x|^\beta}{x^\alpha}dx$ diverges for every $\beta>0$ and $0<\alpha\le1$.

(b) $\int\frac{\sin x}{\ln x}$, $\int\frac{\cos x}{\ln x}$ converge ($g=1/\ln x\downarrow0$).

(c) $\int\sin(x^2)dx$ (put $t=x^2$, giving $\frac12\int\frac{\sin t}{\sqrt t}dt$, Dirichlet), $\int x\sin(x^4)dx$, etc., reduced to standard form by substitution.

## Abel's test

**Theorem (Thm 2.6.10)** If $\int_a^\infty f$ converges and $g$ is monotone and bounded, then $\int_a^\infty fg$ converges.

Two proofs: (1) Cauchy + second mean value; (2) let $g\to c$, write $g=(g-c)+c$; $g-c\to0$ monotonically, so Dirichlet handles $(g-c)f$ ($F(u)=\int_a^u f$ converges hence is bounded), and add $c\int f$.

Difference between Abel and Dirichlet: Dirichlet requires the primitive of $f$ to be bounded ($f$ itself may diverge, as $\sin x$), with $g\to0$; Abel requires $f$ to converge (stronger), with $g$ only monotone and bounded (need not tend to $0$).

## Monotonicity cannot be dropped

Ex 2.6.31 gives counterexamples showing that without monotonicity of $g$ both tests fail — one can construct examples where destroying monotonicity makes the integral diverge. Monotonicity is the hypothesis of the second mean value formula, hence the foundation of the whole chain of tests.

!!! note "Lecture reference"
    L42 §6.1.5 continued: definition (p3–5), Lemma 2.6.8 (p6), Thm 2.6.9 Dirichlet (p7–12), Ex 2.6.30 (p13–18), Thm 2.6.10 Abel (p19–24), Ex 2.6.31 (p25–26). Homework: HW11:Q6/Q7/Q10, HW12:Q5/Q6 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW11:Q6

##### Q6

令 $t=x^2$，则 $dx=\frac{dt}{2\sqrt t}$，$x^p=t^{p/2}$：

$$\int_1^\infty\frac{\sin(x^2)}{x^p}dx=\frac12\int_1^\infty\frac{\sin t}{t^{\alpha}}dt,\qquad \alpha=\frac{p+1}{2}.$$

**绝对收敛：** $\int_1^\infty\frac{|\sin t|}{t^\alpha}dt$ 收敛当且仅当 $\alpha>1$（L42 p14–17 的周期块估计：$\int_{k\pi}^{(k+1)\pi}\frac{|\sin t|}{t^\alpha}dt\asymp k^{-\alpha}$，$\sum k^{-\alpha}$ 收敛当且仅当 $\alpha>1$），即 $p>1$。

**条件收敛：** Dirichlet 判别（Thm 2.6.9，L42 p7）给 $0<\alpha\le1$ 时 $\int\frac{\sin t}{t^\alpha}$ 收敛；但不绝对（上段），故为条件收敛，即 $-1<p\le1$。

**发散：** $\alpha\le0$（$p\le-1$）时，$t^{-\alpha}\ge1$ 且不减，取区间 $[2k\pi+\frac\pi4,2k\pi+\frac{3\pi}4]$：

$$\Big|\int_{2k\pi+\pi/4}^{2k\pi+3\pi/4}\frac{\sin t}{t^\alpha}dt\Big|\ \ge\ (2k\pi)^{-\alpha}\int_{\pi/4}^{3\pi/4}\sin u\,du\ \ge\ c>0,$$

部分积分列不满足 Cauchy 准则（Thm 2.6.1，L38 p27），发散。

$$\boxed{p>1\ \text{绝对};\quad -1<p\le1\ \text{条件};\quad p\le-1\ \text{发散}.}$$

---

### HW11:Q7

##### Q7

###### (a) $\displaystyle\int_1^\infty(\arctan x)\sin(x^2)\,dx$

$g(x)=\arctan x$ 递增且 $0<g<\frac\pi2$（有界），$\int_1^\infty\sin(x^2)dx$ 收敛（Q6 $p=0$ 情形）。由 **Abel 判别**（Thm 2.6.10，L42 p19）积分收敛。

不绝对：$x\ge1$ 时 $\arctan x\ge\frac\pi4$，故

$$\int_1^\infty|(\arctan x)\sin(x^2)|dx\ \ge\ \frac\pi4\int_1^\infty|\sin(x^2)|dx=\frac{\pi}{8}\int_1^\infty\frac{|\sin t|}{\sqrt t}dt=\infty.$$

故为 $\boxed{\text{条件收敛}}$。

###### (b) $\displaystyle\int_1^\infty(\arctan x)\sin x\,dx$

分部积分（$u=\arctan x,\ dv=\sin x\,dx$）：

$$\int_1^R(\arctan x)\sin x\,dx=\Big[-\arctan x\cos x\Big]_1^R+\int_1^R\frac{\cos x}{1+x^2}dx.$$

$\int_1^\infty\frac{\cos x}{1+x^2}dx$ 绝对收敛，但边界项 $-\arctan R\cos R+\frac\pi4\cos1$：沿 $R=2n\pi$ 趋于 $-(\pi/2)+\frac\pi4\cos1$，沿 $R=(2n+1)\pi$ 趋于 $\frac\pi2+\frac\pi4\cos1$，两子列极限不同。部分积分无极限，由 Cauchy 准则（Thm 2.6.1）积分 $\boxed{\text{发散}}$。

（注意：这里不能用 Abel 判别，因为 $\int\sin x$ 不收敛；全部发散来自分部后的边界项。）

---

### HW11:Q10

##### Q10

对 $x\ge2,\ p>0$ 有 $x^p\ge2^p>1\ge|\sin x|$，故分母恒正，积分有意义。用恒等式

$$\frac{\sin x}{x^p+\sin x}=\frac{\sin x}{x^p}-\frac{\sin^2x}{x^p(x^p+\sin x)}.$$

**第一项：** $\int_2^\infty\frac{\sin x}{x^p}dx$ 由 Dirichlet 判别收敛（$p>0$），当 $p>1$ 时绝对收敛。

**绝对收敛：** 当 $x\ge2$ 时 $x^p+\sin x\le x^p+1\le2x^p$ 且 $x^p+\sin x\ge x^p-1\ge \tfrac12x^p$（$x$ 充分大），故

$$\frac{|\sin x|}{x^p+\sin x}\asymp\frac{|\sin x|}{x^p},$$

而 $\int|\sin x|/x^p$ 收敛当且仅当 $p>1$。故 $p>1$ 时原积分绝对收敛。

**第二项的积分判别：** 因 $x^p+\sin x\le2x^p$，

$$\int_2^\infty\frac{\sin^2x}{x^p(x^p+\sin x)}dx\ \ge\ \frac12\int_2^\infty\frac{\sin^2x}{x^{2p}}dx.$$

而 $\sin^2x=\frac{1-\cos2x}{2}$，$\int\frac{\cos2x}{x^{2p}}$ 对 $p>0$ 收敛（Dirichlet），故 $\int\frac{\sin^2x}{x^{2p}}$ 与 $\int\frac{dx}{x^{2p}}$ 同敛散，即 $2p>1 \iff p>\frac12$ 时收敛。

- $\frac12<p\le1$：两项都收敛，但上段说明不绝对 $\Rightarrow$ **条件收敛**。
- $0<p\le\frac12$：第二项积分发散到 $+\infty$，第一项收敛 $\Rightarrow$ 原积分发散到 $-\infty$。

$$\boxed{p>1\ \text{绝对};\quad \frac12<p\le1\ \text{条件};\quad p\le\frac12\ \text{发散}.}$$

### HW12:Q5

##### Q5

###### (a) 条件收敛；$S_{20}<S<S_{21}$

$b_n=\ln(1+\frac1n)\searrow0$，交错判别给收敛；但 $\ln(1+\frac1n)\sim\frac1n$，$\sum b_n$ 发散，故**条件收敛**。

余项估计：交错级数余项 $|R_N|\le b_{N+1}$，且符号与首项同号。取 $N=20$：

$$b_{21}=\ln\frac{22}{21}\approx0.04652<\frac1{20}=0.05,$$

故

$$\boxed{S_{20}<S<S_{21}},\qquad \text{长度 }b_{21}<\frac1{20}.$$

###### (b) 绝对收敛

$$\Big|\frac{(-1)^n\sin(1/n)}{n+1}\Big|\sim\frac1{n^2},$$

由比较判别 $\sum|\cdot|$ 收敛：$\boxed{\text{绝对收敛}}$。

###### (c) 发散

把相邻两项配对（$n=2k,2k+1$）：

$$a_{2k}+a_{2k+1}=\frac1{\sqrt{2k}+1}-\frac1{\sqrt{2k+1}-1}.$$

数值验证 $k\big[-(a_{2k}+a_{2k+1})\big]\to1$，即

$$a_{2k}+a_{2k+1}\sim-\frac1k.$$

严格地：有理化后

$$-\big(a_{2k}+a_{2k+1}\big)=\frac{\sqrt{2k+1}+1}{2k}-\frac{\sqrt{2k}-1}{2k-1},$$

直接展开 $\frac1{\sqrt n\pm1}=\frac1{\sqrt n}\mp\frac1n+O(n^{-3/2})$ 得

$$a_{2k}+a_{2k+1}=\Big(\frac1{\sqrt{2k}}-\frac1{2k}\Big)-\Big(\frac1{\sqrt{2k+1}}+\frac1{2k+1}\Big)+O(k^{-3/2})=-\frac1k+O(k^{-3/2}).$$

配对和 $\sim-\sum\frac1k\to-\infty$，故原级数**发散**（尽管通项 $\to0$）。

---

### HW12:Q6

##### Q6

###### (a) 分类

令 $t=1/x$，$dx=-dt/t^2$，$x^{-p}=t^p$：

$$\int_0^1\frac{\sin(1/x)}{x^p}dx=\int_1^\infty\frac{\sin t}{t^{2-p}}dt.$$

这是标准 Dirichlet 型积分（L42 Thm 2.6.9）：记 $q=2-p$。

- $q>1$ 即 $p<1$：$\int_1^\infty\frac{|\sin t|}{t^q}dt<\infty$，**绝对收敛**。
- $0<q\le1$ 即 $1\le p<2$：$t^{-q}\searrow0$，$\int\sin t$ 有界，Dirichlet 给收敛；而 $\int\frac{|\sin t|}{t^q}=\infty$，故**条件收敛**。
- $q\le0$ 即 $p\ge2$：分部积分后边界项 $\frac{\cos t}{t^q}$ 不趋零，积分**发散**。

$$\boxed{p<1\ \text{绝对};\quad 1\le p<2\ \text{条件};\quad p\ge2\ \text{发散}}.$$

###### (b) 加正数单调因子 $h$ 不改变分类

由 $h$ 在 $(0,1]$ 上正、连续、单调且 $\lim_{x\downarrow0}h=L>0$ 有限，$h$ 有界且存在 $m,M>0$ 使 $m\le h(x)\le M$；$h(1/t)$ 在 $[1,\infty)$ 上单调且 $\to L$。

同样代换 $t=1/x$：

$$J=\int_1^\infty\frac{h(1/t)\sin t}{t^{2-p}}dt.$$

- $p<1$：$\vert h(1/t)\sin t/t^{2-p}\vert\le M/t^{2-p}$，$2-p>1$，绝对收敛。
- $p\ge2$：取 $T$ 大使 $h(1/t)\ge L/2>0$（$t>T$）。此时 $\frac{h(1/t)}{t^{2-p}}\ge\frac{L}{2}t^{p-2}$，在 $\sin t\ge\frac12$ 的区间上积分块不趋零，Cauchy 准则失败，发散。
- $1\le p<2$：写 $h(1/t)=L+\big(h(1/t)-L\big)$。常数部分 $L\int_1^\infty\frac{\sin t}{t^{2-p}}dt$ 由 Dirichlet 收敛。余项 $r(t)=h(1/t)-L\to0$ 且单调，$\frac{r(t)}{t^{2-p}}$ 是两个趋于零的单调函数之积，仍单调趋于零，再由 Dirichlet（Thm 2.6.9）收敛。故 $J$ 收敛；而 $\frac{h(1/t)}{t^{2-p}}\ge\frac{m}{t^{2-p}}$ 且 $\int\frac{|\sin t|}{t^{2-p}}=\infty$，故非绝对收敛。分类与 (a) 完全相同。

---
