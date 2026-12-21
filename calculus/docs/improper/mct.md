# 单调收敛定理与应用

> 主题：反常积分 · 单调收敛定理与应用

## 单调收敛定理（MCT）

**定理（Thm 2.6.7）**

- (a) 单调有界数列必收敛；
- (b) 单调有界函数（在 $[a,\infty)$ 上单调且有界）当 $x\to\infty$ 时极限存在。

证明用确界定理：递增有界数列的上确界就是极限（$\forall\varepsilon$，$L-\varepsilon$ 不是上界，故某项 $>L-\varepsilon$，之后都在 $(L-\varepsilon,L]$ 内）。这条定理把"单调 + 有界"变成"收敛"，是 [Cauchy 准则](improper-def.md) 之外的另一条收敛判定路线。

**前置命题（Prop 2.6.6）** 若 $f\ge0$ 且 $\int_a^b f\le C$ 对所有 $b$ 成立，则 $\int_a^\infty f$ 收敛。证明：令 $F(b)=\int_a^b f$，$F$ 递增有界，由 MCT 有极限，即积分收敛。

## 非负级数收敛

Ex 2.6.17：非负项级数部分和单调递增，有界则收敛（两种证法：积分比较 / 直接 Cauchy）。这是 MCT 在离散情形的应用。

## 迭代序列的收敛

MCT 是分析迭代序列极限的利器：证明单调有界 $\to$ 极限存在 $\to$ 对递推式取极限求极限值。

- **Ex 2.6.19**：$a_n=\sqrt{2+a_{n-1}}\to2$；$x_{n+1}=\frac12(x_n+\frac1{x_n})\to1$。
- **Ex 2.6.20（Newton 求 $\sqrt2$）**：$x_{n+1}=\frac12(x_n+\frac2{x_n})$，证 $x_n\ge\sqrt2$ 且从 $n=1$ 起递减，故收敛到 $\sqrt2$（见 [Newton 法](../derivative/newton.md)）。
- **Ex 2.6.21（Newton 求 $e$）**：$x_{n+1}=x_n(2-\ln x_n)$，对 $0<x_0<e^2$ 有 $x_n\uparrow e$。

## $e$ 的两个夹逼序列

**Ex 2.6.22**：$x_n=(1+\frac1n)^n$ 递增、$y_n=(1+\frac1n)^{n+1}$ 递减，且 $x_n\le y_n$、$y_n-x_n\to0$，故二者同极限 $e$。两种证法：用 $(1+x)^{1/x}$ 的单调性，或用 $\ln(1+x)$ 的 Lagrange 余项展开。这与 [Thm 2.3.12](../transcendental/exponential.md) $e=\lim(1+x)^{1/x}$ 呼应。

## 两个恒星结果

- **Euler 常数**（Ex 2.6.25）：$\gamma=\lim_{n\to\infty}\left(\sum_{k=1}^n\frac1k-\ln n\right)$ 存在（调和和与对数之差），$\gamma=\int_1^\infty\left(\frac1{\lfloor x\rfloor}-\frac1x\right)dx\approx0.57721$。其无理性至今是开放问题。
- **Stirling 公式**（Ex 2.6.26）：令 $u_n=\sum_{k=1}^n\ln k-(n+\frac12)\ln n+n$，证 $u_n$ 递减有界 $\to$ 收敛，得 $n!\sim Ce^{-n}n^{n+1/2}$；再用 [Wallis 公式](../integral-tech/basic-formulas.md) 定出 $C=\sqrt{2\pi}$，即

$$n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.$$

!!! note "讲义对应"
    L41 §6.1.5：Prop 2.6.6（p3–7）、MCT Thm 2.6.7（p15–25）、迭代例（p26–49）、Euler 常数（p50–58）、Stirling（p59–66）。作业见下方 HW10:Q9、HW11:Q4、HW12:Q9。

## 例题与习题

### HW10:Q9

##### Q9

$f$ 连续于 $[1,\infty)$，$a_n = \int_1^{2^n}f\,dx$，$n = 0,1,2,\dots$

###### (a) $f\ge0$：$\int_1^\infty f$ 收敛 $\iff (a_n)$ Cauchy

关键：$f\ge0$ 使部分积分**单调递增**。对 $m>n$：

$$\vert a_m - a_n\vert = a_m - a_n = \int_{2^n}^{2^m} f$$

($\Rightarrow$) 收敛 $\Longrightarrow$ Cauchy：$\int_1^\infty f$ 收敛时由 Cauchy 准则，$\vert\int_{2^n}^{2^m}f\vert<\varepsilon$ 只要 $2^n$ 足够大，即 $(a_n)$ Cauchy。

($\Leftarrow$) Cauchy $\Longrightarrow$ 收敛：$(a_n)$ Cauchy $\Longrightarrow$ 有界（Cauchy 序列必有界）；部分积分 $I(R) = \int_1^R f$ 关于 $R$ 单调递增（$f\ge0$），而 $a_n = I(2^n)$ 有界 + 单调 $\Longrightarrow$ 对**所有** $R$：取 $n$ 使 $2^n\le R<2^{n+1}$，$I(R)\le I(2^{n+1}) = a_{n+1}\le M$。单调有界的 $I(R)$ 当 $R\to\infty$ 有极限，即积分收敛。$\blacksquare$

**结构**：单调性是桥——"Cauchy = 收敛"对序列免费（完备性），对反常积分要先经单调把离散的 $a_n$ 控制延伸到连续的 $I(R)$。

###### (b) 构造

$$f(x) = \frac{\sin(2\pi\log_2 x)}{x}$$

- **连续**于 $[1,\infty)$（$x\ge1$ 无奇点），$\vert f(x)\vert\le\frac1x$ ✓
- **$a_n = 0$**：令 $u = \log_2 x$，$du = \frac{dx}{x\ln 2}$：

$$a_n = \int_1^{2^n}\frac{\sin(2\pi\log_2x)}{x}dx = \ln2\int_0^n\sin(2\pi u)\,du = \ln2\Big[-\frac{\cos 2\pi u}{2\pi}\Big]_0^n = 0\quad\forall n$$

- **积分发散**：部分积分 $I(R) = \ln2\cdot\frac{1-\cos(2\pi\log_2R)}{2\pi}$ 随 $R$ 在 $[0, \frac{\ln2}{\pi}]$ 之间永久振荡，极限不存在。$\blacksquare$

**概念点**：$\vert f\vert\le\frac1x$ 说明"被 $\frac1x$ 控制且 $\frac1x$ 发散"时什么都不保证——$\int f$ 条件收敛/发散都有可能。这与 Q5 互为镜像：Q5 里 $\frac{1}{k(k+1)}$ 这个**可和**的控制序列救了 $(s_n)$，这里 $\frac1x$ 这个**不可和**的控制序列救不了 $f$。

---

### HW11:Q4

##### Q4

###### (a) 收敛到同一正极限

由 AM–GM 及 $a_0>b_0>0$，归纳得 $a_n>b_n>0$，且

$$b_{n+1}=\sqrt{a_nb_n}>b_n,\qquad a_{n+1}=\frac{a_n+b_n}{2}<a_n,\qquad b_{n+1}<a_{n+1}.$$

故 $(a_n)$ 递减有下界 $b_0$，$(b_n)$ 递增有上界 $a_0$，各自收敛（Thm 2.6.7，L41 p15），设极限为 $a,b$，则 $a\ge b\ge b_0>0$。在递推式取极限：

$$a=\frac{a+b}{2}\ \Longrightarrow\ a=b,\qquad b=\sqrt{ab}\ \text{（同一结论）}.$$

记公共极限为 $L>0$。

###### (b) 平方收敛率

$$a_{n+1}-b_{n+1}=\frac{a_n+b_n}{2}-\sqrt{a_nb_n}=\frac{(\sqrt{a_n}-\sqrt{b_n})^2}{2}=\frac{(a_n-b_n)^2}{2(\sqrt{a_n}+\sqrt{b_n})^2}.$$

因此

$$\frac{a_{n+1}-b_{n+1}}{(a_n-b_n)^2}=\frac{1}{2(\sqrt{a_n}+\sqrt{b_n})^2}\longrightarrow\frac{1}{2(2\sqrt L)^2}=\boxed{\frac{1}{8L}}.$$

（关键是有理化，分子是 $(a_n-b_n)^2$ 而非 $(a_n-b_n)$，不能直接取商的极限 0/0 用 L'Hôpital——这是离散序列。）

---

### HW12:Q9

##### Q9

###### (a) $\lim x_n/\sqrt n=\sqrt2$

平方递推：$x_{n+1}^2=x_n^2+2+\frac1{x_n^2}$，求和得

$$x_n^2=x_1^2+2(n-1)+\sum_{k=1}^{n-1}\frac1{x_k^2}=2n+\sum_{k=1}^{n-1}\frac1{x_k^2}.$$

由 $x_k^2\ge2k$（归纳立得），$\sum_{k=1}^{n-1}\frac1{x_k^2}\le\frac12\sum_{k=1}^{n-1}\frac1k=O(\ln n)=o(n)$。故

$$\frac{x_n^2}{n}\to2\Longrightarrow\boxed{\frac{x_n}{\sqrt n}\to\sqrt2}.$$

###### (b) $c=\frac12$

记 $S_n=\sum_{k=1}^{n-1}\frac1{x_k^2}=x_n^2-2n$。需 $S_n-c\ln n$ 收敛。由 $x_k^2=2k+S_k$ 且 $S_k=O(\ln k)$，

$$\frac1{x_k^2}=\frac1{2k+S_k}=\frac1{2k}\Big(1-\frac{S_k}{2k}+O\big((\tfrac{\ln k}k)^2\big)\Big)=\frac1{2k}-\frac{S_k}{4k^2}+O\Big(\frac{(\ln k)^2}{k^3}\Big).$$

求和：$\sum\frac1{2k}=\frac12\ln n+O(1)$，而 $\sum\frac{S_k}{4k^2}=O\big(\sum\frac{\ln k}{k^2}\big)$ 收敛，尾项亦收敛。故

$$S_n=\frac12\ln n+\text{（收敛到有限值的项）},$$

从而

$$\boxed{c=\frac12}.$$

数值验证：$n=5\times10^5$ 时 $x_n^2-2n-\frac12\ln n\approx0.15574$，稳定；而 $c=0$ 时该量 $\approx6.72\to\infty$。唯一性显然：若 $c\ne\frac12$，差中残留 $(\frac12-c)\ln n$ 发散。

---

