# Homework 5 —— 逐题 $\to$ 讲义页码对照

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

源文件：`.../MAT1011/Homework assignments/Homework5.pdf`（3 页，11 题 + Thomas 指定题）
**硬约束**：`The Fundamental Theorem of Calculus may not be used.` $\Longrightarrow$ **L18 整讲禁用**；所有定积分必须走 Riemann 和 / Darboux 上下和。

---

## 总览：用到哪几讲

| 讲 | 主题 | 在 HW5 中承担 |
|---|---|---|
| **L11** §2.4–2.5 | 极值、中值定理 | Q1、Q8（MVT 是 Q8 的核心工具） |
| **L12** §2.6.1–2.6.3 | 单调性、凹凸 | Q1、Q8 |
| **L13** §2.6.4–2.6.5, §2.7 | 拐点、作图、**牛顿法** | Q1(b)、Thomas 4.6 |
| **L14** §2.8 | 不定积分 | Q2（全部）、Thomas 4.7 |
| **L15** §1.1 | 定积分定义、Riemann 和 | Q3 |
| **L16** §1.2 | 可积性、上下和、**一致连续** | Q4、Q5、Q6、Q7、Q10、Q11 |
| **L17** §1.3 | 定积分性质 | Q4(b)、Q6(a)（Ex 2.1.10） |
| **L19** §1.5 | 换元积分法 | Q2(a)(b)(c) |
| **L22** §3.1.2 | 反函数求导 | Q8(c) |

背景（不直接考但要用）：L4 p34（连续延拓）、L5 p26（IVT）、L6（$x\to \pm \infty$ 极限）、L7 p25/p41（数列刻画、上确界）。
**完全用不上**：L18（FTC，明令禁用）、L20–L21（几何/物理应用）、L23–L28。

---

## 逐题

| 题 | 内容 | 主要讲义 | 关键条目 / 同型范例 |
|---|---|---|---|
| **Q1** | $f = x/(1+x^{2})$：单调区间、极值、凹凸、拐点 | **L12**、**L13**、L11 | 单调性 = **Ex 1.2.34、Prop 1.2.9（L12 p5–p8）**；二阶判定 **Thm 1.2.10（L12 p9）**；凹凸 **Prop 1.2.11（p31）/ 1.2.12（p57）**；拐点 **L13 §2.6.4 p3–p12**（p9 有 $"f'' = 0$ 但非拐点" 的反例） |
| **Q2(a)(b)(c)** | 不定积分：有理根式、$\sin^{3}\cos^{2}$、$\tan^{4}$ | **L14 + L19** | 原函数表 **L14 p8–p9**（含 $\int \sec^{2} = \tan$）；幂函数公式 p8 #1；**不定积分换元 Thm 2.1.14（L19 p4）**；(c) 用 $\tan^{4} = (\sec^{2} - 1)^{2}$ 拆开 |
| **Q2(d)** | $\int \vert x^{2} - 1\vert dx$ | **L14** | **Ex 1.2.51（p19–p22）** 是 $\vert x - a\vert$ 的同型范例：分段求、用**连续性**定常数、再验接缝处可导；**Ex 1.2.52(a)（p24–p27）** 同款四段缝合法 |
| **Q3** | 变步长分割 $x_k = k^{2}/n^{2}$，求 $\Vert P_{n}\Vert$、$R_{n}$、$\int_{0}^{1}\sqrt{x}$ | **L15**（+L16） | 分割/norm 定义 **L15 p9–p10**；Riemann 和与定积分定义 **p16–p19（Def 1.2.1）**；同型算例 **Ex 2.1.1（p14）**；"极限=积分"的理由要靠 $\int \sqrt{x}$ 存在（**$L16$ Thm 2.1.8 $p47 +$ Lemma 2.1.7 $p42$**） |
| **Q4(a)** | 单调 f：$S(P) - s(P) \le (f(b) - f(a))\Vert P\Vert \Longrightarrow$ 可积 | **L16** | 上下和定义 **p25**；可积判据 **Thm 2.1.3/2.1.4/2.1.5（p27–p29）**；关键技术 $\omega(I_{k}) \le f(x_{k}) - f(x_{k - 1})$ 后**望远镜求和**（同型：p48、p72 的证明） |
| **Q4(b)** | $\int_{0}^{2}[x^{2}]dx$ | **L17 + L16** | 区间可加性 **Thm 2.1.9(5)（L17 p6）**；每段是常数，用定义/上和处理。答案 $5 - \sqrt{2} - \sqrt{3}$ |
| **Q5** | 一致连续：$\sqrt{x}$ 于 $[0, \infty)$、$\sin(x^{2})$ 于 $\mathbb{R}$ | **L16** | **Def 2.1.6（p36）**；反例模板 **p37**（1/x、$x^{2}$、sin(1/x)）。(a) 用 $\vert \sqrt{x} - \sqrt{y}\vert^{2} \le \vert x - y\vert$；(b) 取 $x_{n} = \sqrt{2n\pi}$、$y_{n} = \sqrt{2n\pi+\pi}$ |
| **Q6** | f 可积 $\Longrightarrow \vert f\vert$、$f^{2}$ 可积；逆命题？ | **L17 + L16** | **Ex 2.1.10（L17 p8–p10）**：$\omega(\vert f\vert) \le \omega(f)$、$\Delta(\vert f\vert, P) \le \Delta(f, P)$，照抄把它换成 $\omega(f^{2}) \le 2M\omega(f)$；判据 **L16 Thm 2.1.5 p29**。逆命题：Dirichlet 型反例见 **L16 p12–p15** |
| **Q7** | 振荡函数 w：$S - s \le 2^{1 - N}+4N\Vert P\Vert$；求 $\int_{0}^{1}w$ | **L16** | 上下和 **p25**；判据 **Thm 2.1.4/2.1.5（p28–p29）**；**"第三类：覆盖大幅振荡"（p75 总结）**，同型 **Ex 2.1.7（$\zeta$ 函数，p64–p70）** 与 **Ex 2.1.8(b)（p73）**。答案 1/3 |
| **Q8** | $f' \ge m > 0$：$f(x) = t$ 唯一解；g 的 Lipschitz/一致连续/可导 | **L12 + L11 + L22** | 严格增 **Ex 1.2.34（L12 p5）**（MVT 版）；存在性 **IVT（L5 p26）+ 两端极限（L6）**；唯一性靠严格单调；$\vert g(s) - g(t)\vert \le \vert s - t\vert /m$ 用 **MVT（L11 p54）**；**$g' = 1/f'(g(t)) = L22 §3.1.2 p23$ 定理**（若尚未讲到，用链式法则 Thm 1.2.3（L9 p9）自行推） |
| **Q9**(附加) | $h = u on \mathbb{Q}, v$ 于无理点，可积 $\Longleftrightarrow u\equiv v$ | **L16** | Dirichlet 函数不可积 **p12–p15**；判据 **Thm 2.1.5 p29**；$u(x_{0})\ne v(x_{0})$ 时含 $x_{0}$ 的每个子区间 $\omega \ge \vert u - v\vert /2$ |
| **Q10**(附加) | (0,1) 上一致连续 $\Longrightarrow$ 唯一连续延拓到 [0,1] | **L16 + L7 + L4** | **Def 2.1.6 p36**；Cauchy 列收敛 = 完备性（**L7 Thm 1.1.15 p41**）；极限存在性的数列刻画 **Prop 1.1.13（L7 p25）**；延拓概念 **L4 p34**。唯一性靠连续函数的极限唯一 |
| **Q11**(附加) | $\varphi\circ f$ 可积（$\varphi$ 连续、$\vert f\vert \le M$） | **L16** | $\varphi$ 在 $[-M, M]$ 上**一致连续**（**Lemma 2.1.7 $p42$**）；再估 $\omega(\varphi\circ f, I_{k}) \le \omega_\varphi(\omega(f, I_{k}))$，用 **Thm 2.1.5 p29** |

---

## Thomas 指定题

| 章节 | 题号 | 对应讲义 |
|---|---|---|
| **4.6 Newton's method** | 8, 24 | **L13 §2.7 p31–p40**（迭代式 p31；算例 p36–p39；练习 p35） |
| **4.7 Antiderivatives** | 56, 68, 88, 90 | **L14 全讲**（p3 定义、p8–p9 公式表、p18–p22 分段例） |

---

## 三个提醒

1. **L18（FTC）是禁区**——Q3、Q4(b)、Q7(b) 都不能写 "先求原函数再代端点"。Q3 必须真的算 Riemann 和；Q4(b)、Q7(b) 用区间可加性 + 上下和夹逼。
2. **Q6 的 $f^{2}$ 在讲义里没有现成结论**，只有 Ex 2.1.10 的 \|f\| 版。$f^{2}$ 要自己补一步：$\vert f^{2}(x) - f^{2}(y)\vert = \vert f(x)+f(y)\vert \cdot \vert f(x) - f(y)\vert \le 2M\cdot \omega(f, I_{k})$。
3. **Q8(c) 的反函数求导定理在 L22 p23**，如果课上还没讲到这里，就用链式法则对 $f(g(t)) = t$ 两边求导：$f'(g(t))g'(t) = 1$。
