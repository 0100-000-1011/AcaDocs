# HW11 知识点对照（Lecture Map）

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

**主题：反常积分收敛性专题**（Q1–Q10 全部属于 Ch.2 §6 Improper Integrals + 一题序列题）

**学习边界：读到 L42 为止。**
- L38（§6.1.1–6.1.2 定义 + Cauchy 判别）与 L40（比较判别）大半在 HW10 已用过，快速复习即可；
- 真正的新内容是 **L41（§6.1.5 单调收敛定理 + 积分判别）** 和 **L42（Dirichlet / Abel 判别）**——Q5–Q10 的全部证明题都压在这两讲上；
- L46（级数 §7.3）、L48（微分方程）与本次作业无关，不用看。

## 逐题对照

| 题号 | 考什么 | 讲义定位 |
|---|---|---|
| **Q1(a)** | $\ln(1+x^{-p})\sim x^{-p}$ + 极限比较 $\Longrightarrow$ **仅 $p>1$ 收敛**（$0<p\le1$ 发散） | Thm 2.6.5 极限比较判别：L40 p5；$1/x^p$ 基准：L38 p25–26（Ex 2.6.2） |
| **Q1(b)** | 分部积分算 $I_2=\frac\pi2-\ln 2$ | 分部积分对反常积分的合法性：L39（§6.1.3 收敛积分的性质） |
| **Q2(a)** | $\ln f/\ln x\to-\lambda$ 的极限比较：$\lambda>1$ 收敛、$\lambda<1$ 发散（取 $\varepsilon$ 夹进 $x^{-(1+\delta)}$ / $x^{-1+\delta}$） | Thm 2.6.5 极限比较判别：L40 p5；Ex 2.6.15（$\ln x/x^p$ 型对数修正）：L40 p12–13 |
| **Q2(b)** | $\lambda=1$ 临界：收敛例 $f=\frac{1}{x(\ln x)^2}$，发散例 $f=\frac1x$ | $\frac{1}{x(\ln x)^p}$ 的积分：L40 p15（Ex 2.6.15(b) 正是它） |
| **Q3** | $C–S \Longrightarrow$ $p>\frac12$ 充分；反例 $f=x^{-1/2}(1+\ln x)^{-3/4}$ 覆盖全部 $p\le\frac12$ | C–S 不等式：L17/HW7；积分判别 $\int\frac{dx}{x(\ln x)^q}$：L40 p15 |
| **Q4** | AGM 迭代：单调有界 + 间隙 $\to0$；速率 $\dfrac{a_{n+1}-b_{n+1}}{(a_n-b_n)^2}\to\dfrac{1}{8L}$ | 有界单调序列定理 + 确界：L7 §1.7–1.8（Thm 1.1.15）；纯代数题，不需新讲义 |
| **Q5** | 积分判别证 $\{s_n\}$ 收敛；尾巴夹逼 $\int_n^\infty\leftrightarrow t_n$ 给 $\lim(\ln n)^{p-1}(s-s_n)=\frac{1}{p-1}$ | 积分判别（级数 vs 积分）：L41 p15–21（Thm 2.6.7 MCT、$\sum 1/k^p$ = Ex 2.6.16 L40 p19、Euler 常数 $\gamma$ 的同款尾巴 L41 p53） |
| **Q6** | $t=x^2$ 化成 $\frac12\int\frac{\sin t}{t^{(p+1)/2}}dt$：$p>1$ 绝对收敛、$-1<p\le1$ 条件收敛、$p\le-1$ 发散 | **Ex 2.6.30(c) 原型**：L42 p18（$\int\sin(x^2)dx=\frac12\int\frac{\sin t}{\sqrt t}dt$）；Dirichlet 判别 Thm 2.6.9：L42 p7–12；$\vert\sin t\vert/t^\alpha$ 发散（$\alpha\le1$）：L42 p14–15 |
| **Q7(a)** | $\arctan x$ 单调 $\to\frac\pi2$ 有界 + $\int\sin(x^2)$ 收敛 $\Longrightarrow$ **Abel 判别** $\Longrightarrow$ 条件收敛 | Thm 2.6.10 Abel 判别：L42 p19–24；$\int\vert\sin(x^2)\vert$ 发散：L42 p18 同款 |
| **Q7(b)** | 分部：$-\arctan R\cos R$ 振荡不收敛 $\Longrightarrow$ 发散（注意 $\int\frac{\cos x}{1+x^2}$ 绝对收敛，全部发散来自边界项） | 分部对反常积分：L39；Cauchy 判据（部分积分不收敛 $\Longrightarrow$ 发散）：L38 p27–29（Thm 2.6.1） |
| **Q8** | 一次分部得 $R_p=\frac{\cos x}{x^p}-p\int_x^\infty\frac{\cos t}{t^{p+1}}dt$；再对剩余积分用**第二积分中值定理**（Bonnet）得 $\le\frac{2}{x^{p+1}}$ | 分部：L39；**第二积分中值公式：L37 §5.3.5（p2 起，整讲）**；Dirichlet 式估计同款：L42 p10–12 |
| **Q9** | $F(x)=\int_1^x f$ 有界 + $e^{-tx}\searrow0$ $\Longrightarrow$ Dirichlet 型分部证 $I(t)$ 收敛；拆区间 + 控制收敛证 $I(t)\to I$ | Dirichlet 证明模板：L42 p7–12；$\int_1^\infty e^{-tx}dx$ 基准：L38 p5（Ex 2.6.1(a)） |
| **Q10** | 恒等式 $\frac{\sin x}{x^p+\sin x}=\frac{\sin x}{x^p}-\frac{\sin^2 x}{x^p(x^p+\sin x)}$：$p>1$ 绝对、$\frac12<p\le1$ 条件、$p\le\frac12$ 发散 | 拆项技巧同款：L42 p15（$\int\frac{\cos 2x}{x^\alpha}$ 的正负抵消分析，Ex 2.6.30(b)） |

## 答案速查（写完整解答时可对照）

| 题 | 答案 |
|---|---|
| Q1(a) | 当且仅当 $p>1$ 收敛（已修正：原先误写全部 $p>0$） |
| Q1(b) | $I_2=\dfrac\pi2-\ln 2$ |
| Q2(a) | $\lambda>1$ 收敛，$\lambda<1$ 发散 |
| Q2(b) | 收敛：$f=\frac{1}{x(\ln x)^2}$；发散：$f=\frac1x$ |
| Q3 | 当且仅当 $p>\dfrac12$ |
| Q4(a) | $a_n\searrow L$，$b_n\nearrow L$，$L>0$ |
| Q4(b) | $\dfrac{1}{8L}$（数值验证 $\to0.067074=\frac{1}{8\times1.864}$ ✓） |
| Q5 | $\dfrac{1}{p-1}$ |
| Q6 | $p>1$ 绝对；$-1<p\le1$ 条件；$p\le-1$ 发散 |
| Q7(a) | 条件收敛 |
| Q7(b) | 发散 |
| Q8 | 分部 + 第二中值，$\vert R_p-\frac{\cos x}{x^p}\vert\le\frac{2p}{x^{p+1}}$ |
| Q9 | 对每个 $t>0$ 收敛，且 $I(t)\to I$ |
| Q10 | $p>1$ 绝对；$\frac12<p\le1$ 条件；$p\le\frac12$ 发散 |

## 复习优先级（时间紧按此序）

1. **L42 全讲**（Dirichlet p7–12、Ex 2.6.30 p13–18、Abel p19–24）——Q6/Q7/Q9/Q10 四道大题的判别工具全在这；Ex 2.6.30(c) 与 Q6 几乎同题。
2. **L41 p15–21**（积分判别 + MCT）——Q5 的骨架，L40 p19 Ex 2.6.16 是它的离散版。
3. **L37 §5.3.5**（第二积分中值公式）——Q8 唯一用到的新工具，只需 Bonnet 定理陈述 + 证明思路。
4. L38–L40 快速过（定义、Cauchy 判据、两个比较判别）——HW10 已用过，激活记忆即可。

## 陷阱提示

- **Q3 反例的构造**：$f=x^{-1/2}(1+\ln x)^{-3/4}$ 一个函数同时否决所有 $p\le\frac12$——$\int f^2<\infty$ 但 $\int f/x^p=\infty$（指数 $\frac12+p\le1$）。别试图对每个 $p$ 单独造反例。
- **Q4(b) 是平方收敛率**：分母是 $(a_n-b_n)^2$ 不是 $(a_n-b_n)$，有理化 $a_{n+1}-b_{n+1}=\frac{(\sqrt{a_n}-\sqrt{b_n})^2}{2}$ 是全部关键；分母 $(\sqrt{a_n}+\sqrt{b_n})^2\to4L$ 给 $\frac{1}{8L}$。
- **Q6 别忘了 $dx$ 里的 $\frac{1}{2\sqrt t}$**：换元后幂是 $\frac{p+1}{2}$ 不是 $\frac p2$——这是本题最容易错的一步。
- **Q7(b) 与 Q7(a) 的分水岭**：Abel 判别要求 $\int\sin x$ 收敛（它不收敛），所以 Q7(b) 不能用 Abel；正确路线是分部后看边界项 $\arctan R\cos R$ 无极限。
- **Q10 拆项的第二项是负的且非绝对可积**（当 $2p\le1$）：必须论证它 $\ge\frac{\sin^2 x}{2x^{2p}}$（分母 $\le2x^p$）从而把积分拖到 $-\infty$；只说"近似 $\sin^2/x^{2p}$"不给下界估计会丢分。
- **绝对/条件发散三分类要逐段验证**：绝对收敛用上界比较，"不绝对收敛"要证 $\int\vert\cdot\vert$ 发散（周期块估计），发散要证部分积分违 Cauchy 判据——三条证据链各不相同。

**答案已全部数值验证**（$Q1b/Q4b/Q5$ 尾巴/Q10 临界/Q7b 振荡）。完整解答要的话说一声，按 HW10 格式出。
