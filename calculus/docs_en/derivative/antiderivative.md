# Antiderivatives and the indefinite integral

> Theme: Derivatives and Differentials · Antiderivatives and the indefinite integral

## Antiderivatives and the indefinite integral

So far we started from "given $f$, find $f'$". Now reverse the question: given the derivative $f'$, can we recover $f$?

**Definition (Def 1.2.13)** If $F'(x)=f(x)$, then $F$ is called an **antiderivative** of $f$.

**Theorem (Thm 1.2.14)** If $F$ is one antiderivative of $f$ on an interval, then all antiderivatives of $f$ have the form $F(x)+C$ ($C$ an arbitrary constant).

The proof uses the [corollary of Lagrange's mean value theorem](mvt.md): if $G'=F'$, then $(G-F)'=0$, so $G-F$ is constant. This theorem says antiderivatives differ only by a constant — the precise statement of the invertibility of differentiation.

## The indefinite integral

**Definition (Def 1.2.15)** The family $F(x)+C$ of all antiderivatives of $f$ is called the **indefinite integral** of $f$, written

$$\int f(x)\,dx=F(x)+C.$$

Here $\int$ is the integral sign, $f$ the integrand, and $C$ the constant of integration.

The indefinite integral is "the inverse operation of differentiation". Computing $\int f(x)dx$ means finding a function whose derivative is $f$. For example $\int x^2dx=\frac{x^3}{3}+C$ (since $(\frac{x^3}{3})'=x^2$).

## An easily overlooked detail: constants on separate intervals

Example 1.2.52 in the lecture stresses that if the domain is disconnected, the constants on different components may **differ**. For example

$$\int\frac{dx}{x^2}=\begin{cases}-\frac1x+C_1,&x>0\\-\frac1x+C_2,&x<0\end{cases}$$

The two constants are independent, because $(-\frac1x)'=\frac1{x^2}$ holds separately on $(-\infty,0)$ and on $(0,\infty)$, and the corollary of the mean value theorem cannot be applied across disconnected intervals. This is the correction to "differ by a constant" when the domain is disconnected.

Later, the [table of basic integrals](../integral-tech/basic-formulas.md) lists the antiderivatives of common functions systematically.

!!! note "Lecture reference"
    L14 §2.8: Def 1.2.13 (p3), Thm 1.2.14 (p6), Def 1.2.15 (p11), piecewise-constant example (p23–29). Homework: HW5:Q2 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW5:Q2

##### Question 2　不定积分（四小题）

**(a)** 令 $u = x^{2}+x+1$（$du = (2x+1)dx$；换元 Thm 2.1.14，L19 p4）：

$$\int\frac{2x+1}{(x^2+x+1)^{3/2}}dx=\int u^{-3/2}du=-\frac{2}{\sqrt{x^2+x+1}}+C$$

（$(x+\tfrac{1}{2})^{2}+\tfrac{3}{4} > 0$，根号处处有定义。）

**(b)** $\sin^{3}x \cos^{2}x = (1 - \cos^{2}x)\cos^{2}x$ sinx，令 $u = \cos x$：

$$\int(u^4-u^2)\,du=\frac{\cos^5x}{5}-\frac{\cos^3x}{3}+C$$

**(c)** $\tan^{4}x = (\sec^{2}x - 1)^{2} = \sec^{2}x\cdot \tan^{2}x - \sec^{2}x + 1$（$\int \sec^{2} = \tan$ 是 L14 p9 公式 4）：

$$\int\tan^4x\,dx=\frac{\tan^3x}{3}-\tan x+x+C,\qquad -\tfrac\pi2<x<\tfrac\pi2$$

**(d)** $u(x) = |x^{2} - 1|$：分段（$x > 1$、$- 1 < x < 1$、$x < -1$）+ **连续性定常数** + 接缝验可导（Ex 1.2.51/1.2.52(a)，L14 p19–27；可导性用 Ex 1.2.33，L11 p59）：

$$\int|x^2-1|\,dx=\begin{cases}\dfrac{x^3}{3}-x+C, & x\ge 1\\[4pt] x-\dfrac{x^3}{3}+C-\dfrac43, & -1\le x\le 1\\[4pt] \dfrac{x^3}{3}-x+C-\dfrac83, & x\le -1\end{cases}$$

四小题定义域连通 $\Longrightarrow$ 全体原函数 $= F + C$（Thm 1.2.14，L14 p6）。详细过程见 `MAT1011_HW5_Q2_solution.md`。

---

### HW5:Q2x

#### Homework 5 · Question 2 —— 求下列函数在给定区间上的全体原函数

**通用框架（两句话）**：
1. 求出一个原函数 F（换元或分段）；
2. 全体原函数 $= F(x) + C$，依据 **Thm 1.2.14（L14 p6）**；四个小题的定义域都是**连通区间**（$\mathbb{R}$ 或 $(-\pi/2, \pi/2)$），所以只有一个常数 C（对照 L14 p7：定义域不连通时各分支常数才独立）。

---

##### (a) $f(x) = (2x+1)/(x^{2}+x+1)^{3/2}$，$x \in \mathbb{R}$

**换元**（Thm 2.1.14，L19 p4）：令 $u = x^{2}+x+1$，则 $du = (2x+1)dx$。

$$\int \frac{2x+1}{(x^2+x+1)^{3/2}}dx = \int u^{-3/2}du = -2u^{-1/2}+C$$

$$\boxed{\,F(x) = -\frac{2}{\sqrt{x^2+x+1}} + C\,}$$

注意 $x^{2}+x+1 = (x+\tfrac{1}{2})^{2} + \tfrac{3}{4} > 0$ 恒成立，根号无定义问题；定义域确是 $\mathbb{R}$。

---

##### (b) $g(x) = \sin^{3}x \cos^{2}x$，$x \in \mathbb{R}$

**拆出 sin x dx 再换元**：$\sin^{3}x \cos^{2}x = (1 - \cos^{2}x)\cos^{2}x\cdot \sin x$。令 $u = \cos x$，$du = -\sin x dx$：

$$\int (1-u^2)u^2\,(-du)\cdot(-1) \;\longrightarrow\; \int (u^4-u^2)\,du = \frac{u^5}{5}-\frac{u^3}{3}+C$$

$$\boxed{\,F(x) = \frac{\cos^5 x}{5} - \frac{\cos^3 x}{3} + C\,}$$

验算：$F' = -\cos^{4}x\sin x + \cos^{2}x\sin x = \sin x\cos^{2}x(1-\cos^{2}x) = \sin^{3}x\cos^{2}x$ ✓

---

##### (c) $h(x) = \tan^{4}x$，$- \pi/2 < x < \pi/2$

**用恒等式降幂**：$\tan^{2}x = \sec^{2}x - 1$，故

$$\tan^4 x = (\sec^2 x - 1)^2 = \sec^2 x\,(1+\tan^2 x) - 2\sec^2 x + 1 = \sec^2 x\tan^2 x - \sec^2 x + 1$$

三项分别积分（$\int \sec^{2}x dx = \tan x + C$ 是 L14 p9 公式 4；第一项再换元 $u = \tan x$）：

$$\boxed{\,F(x) = \frac{\tan^3 x}{3} - \tan x + x + C\,}$$

验算：$F' = \tan^{2}x \sec^{2}x - \sec^{2}x + 1 = \tan^{2}x(1+\tan^{2}x) - (1+\tan^{2}x) + 1 = \tan^{4}x ✓$

---

##### (d) $u(x) = |x^{2} - 1|$，$x \in \mathbb{R}$ —— 本题正菜：L14 p19–p27 的分段缝合

**符号分析**：$x^{2} - 1 \ge 0 \Longleftrightarrow |x| \ge 1$。

| 区间 | u(x) | 原函数候选 |
|---|---|---|
| $x > 1$ | $x^{2} - 1$ | $x^{3}/3 - x + C_{1}$ |
| $- 1 < x < 1$ | $1 - x^{2}$ | $x - x^{3}/3 + C_{2}$ |
| $x < -1$ | $x^{2} - 1$ | $x^{3}/3 - x + C_{3}$ |

**Step 1：连续性定常数**（原函数必须连续，Thm 1.2.2 的推论；同 L14 p25 的手法）。

- 在 $x = 1$：右值 $C_{1} - 2/3$，左值 $C_{2} + 2/3 \Longrightarrow$ **$C_{2} = C_{1} - 4/3$**
- 在 $x = -1$：右值 $C_{2} - 2$，左值 $C_{3} + 2/3 \Longrightarrow$ **$C_{3} = C_{2} - 4/3 = C_{1} - 8/3$**

**Step 2：验接缝处可导**。两侧 $F'$ 的单侧极限：$F' = x^{2} - 1 \to 0$（$x\to \pm 1$ 外侧）、$F' = 1 - x^{2} \to 0$（内侧），都等于 $u(\pm 1) = 0$。由 **Ex 1.2.33（L11 p59–60）**（若 $F'$ 的单侧极限存在，则单侧导数等于它），F 在 $\pm 1$ 可导且 $F'(\pm 1) = 0 = u(\pm 1) ✓$

**Step 3：写成一个常数**（定义域 $\mathbb{R}$ 连通）：

$$\int u(x)\,dx = \begin{cases} \dfrac{x^3}{3} - x + C, & x \ge 1,\\[6pt] x - \dfrac{x^3}{3} + C - \dfrac{4}{3}, & -1 \le x \le 1,\\[6pt] \dfrac{x^3}{3} - x + C - \dfrac{8}{3}, & x \le -1. \end{cases}$$

**易错点**：
- 常数不是随便配的——三段常数**相差固定量**（4/3 与 8/3），只有 C 一个自由度。漏掉 $- 4/3$、$- 8/3$ 是最常见的丢分点（直接对照 L14 p26：那题的常数是 $- \tfrac{1}{2}$、0、$+\tfrac{1}{2}$，同一个道理）。
- 接缝处 $x = \pm 1$ 是 u 的**角点**（u 本身在 $\pm 1$ 不可导），但**原函数 F 在 $\pm 1$ 必须可导**——好在两侧斜率都是 0，自动匹配（这正是连续函数必有原函数的局部表现；本题只需按 Ex 1.2.33 验一句）。
- 分段端点的归属（$x \ge 1$ 还是 $x > 1$）不影响结果，F 在 $\pm 1$ 处的值由连续性唯一确定。

---

##### 用到的讲义条目汇总

| 工具 | 位置 |
|---|---|
| 原函数/不定积分定义、全体原函数 $= F + C$ | Thm 1.2.14，L14 p6；Def 1.2.13，L14 p3 |
| 基本积分表（$\int \sec^{2} = \tan$ 等 7 条） | L14 p8–p9 |
| 不定积分换元法则 | Thm 2.1.14，L19 p4 |
| 分段 + 连续性定常数 + 接缝验可导 | Ex 1.2.51（L14 p19–22）、Ex 1.2.52(a)（p24–27） |
| 单侧导数 $= F'$ 单侧极限 | Ex 1.2.33，L11 p59–60 |
| 连通域上常数唯一 / 不连通时各段独立 | L14 p6 vs p7 |

（a)(b)(c)(d) 全部经数值微分（中心差分）验证 $F' = f$ 成立。
