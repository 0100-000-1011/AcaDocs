# MAT1011 — Where the theorems come from (Lecture PPTs)

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

Course: MAT1011 (Ch.1 Limits and Differentiation / Ch.2 Derivatives), lecturer **Xing-Bin PAN**.
Reference text: **Thomas' Calculus** (each section lists corresponding Thomas sections).
Locations below = `Lecture X.pdf`, slide number printed on the slide (= PDF page number).

---

## Q1. $\lim_{x\to 0}\,[\cos 2x - 4\cos x + 3]/x^{4}$ without L'Hôpital (only $\vert\sin x\vert \le \vert x\vert$)

All ingredients are in **Lecture 3 (Limits and continuity)**.

| What you need | Where | Slide |
|---|---|---|
| $-\vert\theta\vert\le\sin\theta\le\vert\theta\vert$ and $-\vert\theta\vert\le 1-\cos\theta\le\vert\theta\vert$ (the $\vert\sin x\vert\le\vert x\vert$ bound) | Lecture3 | **p27 — Lemma 1.1.5** |
| Sandwich (Squeeze) Theorem | Lecture3 | **p13 — Theorem 1.1.4** (figure p14; used again p19, p31) |
| lim $\theta\to 0 \sin\theta/\theta =$ 1, proved by sandwiching with cos $\theta$ and 1 | Lecture3 | **p48 — Theorem 1.1.7**; proof p50–p53 (area-comparison: $\sin\theta < \theta < \tan\theta \Rightarrow \cos\theta < \sin\theta/\theta <$ 1) |
| $\lim \theta\to 0 (\cos \theta - 1)/\theta^{2} = -1/2 via \cos \theta = 1 - 2\sin^{2}(\theta/2)$ — the exact 1 $-$ cos x ~ $x^{2}/2$ step | Lecture3 | **p55 — Exercise 1.1.18** |
| lim $\theta\to 0$ sin $\theta =$ 0 / cos $\theta =$ 1 (for continuity of cos x) | Lecture3 | p30 — Exercise 1.1.15, proof $p31$ |

Note: **L'Hôpital is nowhere in the slides** — search over all 19 lectures returns zero hits, so the $\mid \sin x\mid \le \mid x\mid$ sandwich route is the intended one.
Your factorization `cos2x − 4cos x + 3 = 2(1 − cos x)²` is pure algebra: it turns the limit into `2·[(1−cos x)/x²]² = 2·(1/2)² = 1/2`.

---

## Q2. f continuous on [0,1], differentiable on (0,1), f(0)=0, f(1)=1

Everything lives in **Lecture 11 (Ch.2, §2.4 Extreme values, §2.5 The mean value theorem)**.

| Theorem used | Where | Slide |
|---|---|---|
| Extreme Value Theorem (Weierstrass) — needed to get an interior extremum | Lecture11 | **p11 — Theorem 1.2.4** |
| Fermat's Lemma / First Derivative Theorem for interior local extrema | Lecture11 | **p26 — Theorem 1.2.5** ("also called Fermat theorem") |
| Rolle's Theorem | Lecture11 | **p42 — Theorem 1.2.6** (figure p43, remarks p44, proof p46) |
| Lagrange Mean Value Theorem | Lecture11 | **p54 — Theorem 1.2.7** (proof from Rolle p55) |
| Corollary: $f' \equiv$ 0 $\Rightarrow$ f constant | Lecture11 | p56 — Corollary 1.2.8 |
| IVT (used in the worked examples, e.g. $x^{100} =$ x + 1) | Lecture5 | p26–p27 (figure), proof $p36$ |
| MVT applied downstream (monotonicity, convexity) | Lecture12 | p5 (Ex 1.2.34), p45–p49 |

**Gap: Darboux's Theorem (the intermediate value property of derivatives) is NOT in the lecture slides.**
The only "Darboux" hit in the whole folder is *upper/lower Darboux integrals* in **Lecture16 p25–p27** — a different concept from calculus integrals (Riemann sums), unrelated to derivatives.
Also absent: **Cauchy's Mean Value Theorem** (Lecture17 $p13$ "Cauchy inequality" is the Cauchy–Schwarz integral inequality, unrelated) and **Taylor's Theorem**.

Consequence for part (a): since the slides don't give Darboux, the intended in-course route must avoid needing intermediate values of $f'.$ Slide-based substitutes:
- Lecture11 **p59 — Exercise 1.2.33**: if $\lim_{x\to a+} f'(x)$ exists then $f'_{+}(a)$ equals that limit — this is the "derivative limit" tool allowed in this course.
- So either show $f'$ has the required values by this limit/Fermat argument, or state Darboux explicitly as an outside theorem. If the assignment is graded against the slides, safest is to cite Exercise 1.2.33 instead of Darboux.

---

## Cheat sheet

- $Q1$ (trig limit, no L'Hôpital): **Lecture3 p27, p13/p14, p48/p50–53, $p55$**
- Q2 (a): **Lecture11 $p11$ (EVT) $+ p26$ (Fermat) $+ p54$ (Lagrange MVT)** $\to$ plus IVT (Lecture5 p26) as needed
- Q2 (b): **Lecture11 $p42$ (Rolle)** with F(x) = (1 $-$ x)f(x)
- Not covered anywhere: L'Hôpital, Darboux's theorem, Cauchy MVT, Taylor

---

## Q3. If lim f $= \infty,$ does f have a limit?

**Short answer (course convention): NO — the limit does not exist.** "lim f $= \infty "$ is a legal *notation*, but it describes divergence, not the existence of a limit. "The limit exists" in this course always means: there is a **real number** L.

| Evidence | Where | Slide |
|---|---|---|
| Intuitive case study g(x) = 1/x: values grow arbitrarily large, "do not stay close to any fixed real number L" $\Rightarrow$ "**has no limit** $as x\to 0"$ | Lecture1 | **p36** (§1.1, case (b); figures p34–35) |
| Same function made a formal exercise: "**prove the functions have no limit as $x\to 0$**", case (b) is exactly g(x)=1/x — proof by contradiction with $\varepsilon = 1$ forces $\vert g(x)-L\vert < 1,$ contradiction | Lecture2 | **$p39$ (statement), p43–p45 (proof)** |
| Separate *definition* of infinite limits: $\lim_{x\to c} f(x) = \infty$ if $\forall B > 0 \exists \delta > 0$ s.t. $0 < \vert x-c\vert < \delta \Rightarrow f(x)>B$; likewise $- \infty,$ one-sided, and $\lim_{x\to \infty} f = \infty$ | Lecture6 | **p6–p8** (§1.6, Thomas §2.6) |
| Definition of $\lim_{x\to \infty} f(x) = L$ only for a real $L$ ($\varepsilon$-$M$ language); Limit Laws carry over | Lecture6 | p3–p5 |
| Sequences: "the sequence **diverges to infinity**" and we *write* lim $a_{n} = \infty;$ convergence requires a real L, otherwise "diverges" | Lecture7 | p3 (Def 1.1.12), p13–p14 |
| Decisive analogue on derivatives: for $f(x) = \vert x\vert, f'_{+}(0) = \infty$ and $f'_{-}(0) = -\infty,$ conclusion "**So $f'(0)$ does not exist**" | Lecture8 | **p24** (Ex 1.2.3(b)) |

So the course's taxonomy is:

- `lim f = L` with L $\in \mathbb{R} \to$ **limit exists** (converges)
- `lim f = ∞` or `−∞` $\to$ **limit does not exist**, f diverges / is unbounded (notation allowed: Lecture6 p6–p8, Lecture7 p13)
- oscillation (e.g. sin(1/x)) $\to$ limit does not exist
- one-sided limits differ (e.g. U(x)) $\to$ limit does not exist

Exam-safe phrasing: "lim f $= \infty$ **does not mean the limit exists**; it means f diverges to $+\infty .$ The limit fails to exist because there is no real number L that f approaches."

### $Q3$ add-on: can you write `lim_{x→0+} 1/x = ∞` directly?

**Yes** — this exact one-sided infinite limit is covered by the slides:

- Definition of one-sided infinite limits is given explicitly: Lecture6 **p8** ("Similarly we define one-sided infinite limits $\lim_{x\to c+}$ f(x) $= \infty,$ and $\lim_{x\to \infty}$ f(x) $= \infty,$ etc."), built on the definition on **p6–p7** $(\forall B > 0 \exists \delta > 0 ...)$.
- A nearly identical worked example: Lecture6 **p9–p10**, Example 1.1.30(a) "Show that $\lim_{x\to 0+} 1/\sqrt{x} = \infty$", proved by: for any $N>0$ take $\delta = 1/N^{3}$; if $0<x<\delta$ then $1/\sqrt[3]{x} > N$.
- So for 1/x the same one line works: given $B>0$ take $\delta = 1/B$; if $0 < x < \delta$ then $1/x > B$. Hence $\lim_{x\to 0+} 1/x = \infty$.

Two caveats:
1. Writing "= $\infty "$ is asserting divergence, **not** that the limit exists (see $Q3$ main answer; cf. Lecture8 p24).
2. The **two-sided** $\lim_{x\to 0}$ 1/x still does **not** exist — Lecture2 **p39** (Example 1.1.5(b) "prove the functions have no limit as x$\to$0") and its proof **p43–p45**.

---

## Q4. 讲义里怎么证明一个点是 local extremum？可以用二阶导吗？

**可以，讲义里有一整套，共四条路径（按"该用哪条"排序）：**

| # | 工具 | 位置 | 用法 / 限制 |
|---|---|---|---|
| 1 | **定义**（局部极值定义） | L11 **p16** | 找开区间 I 使 $f(x) \le f(c)$（或 $\ge$）对 $\forall x \in D\cap I$ 成立。最根本，但最难写；用在二阶导与一阶符号都不好使的场合 |
| 2 | **一阶导数判定** Prop 1.2.9 | L12 **p7–p8**（图 p15） | $f'$ 由 $-$ 变 $+ \Rightarrow$ 局部最小；由 + 变 $- \Rightarrow$ 局部最大；**不变号 $\Rightarrow$ 没有极值**。只要求 c 附近（c 点本身可除外）可导，所以**拐角点也能用**；还能直接判"非极值" |
| 3 | **二阶导数判定** Thm 1.2.10 | L12 **p9–p10** | 需 $f''$ 在含 c 的**开区间上连续**且 **$f'(c) = 0$**：$f''(c)<0 \Rightarrow$ 局部最大；$f''(c)>0 \Rightarrow$ 局部最小；**$f''(c) = 0 \Rightarrow$ 判定失效**，退回 #1 或 #2 |
| 4 | **必要条件的定位工具** | L11 p26（费马 Thm 1.2.5）+ p31（critical point 定义） | 内点极值必是临界点（$f' = 0$ 或 $f'$ 不存在）；但临界点未必是极值点（例 $f = x^{3}$ 在 0，L11 p32） |

**关键限制（考试最容易踩的坑）：**

- **二阶导判定只处理 $f'(c) = 0$ 的驻点**。若 c 处 $f'$ 不存在（角点、尖点、垂直切线），Thm 1.2.10 **完全不适用**，只能用一阶符号或定义。
- **$f''(c) = 0$ 时判定失败**（原文："the test fails. The function f may have a local maximum, a local minimum, or neither."）。典型：$x^{3}$（非极值）、$x^{4}$（极小）、$- x^{4}$（极大）在 0。
- 三个反例对照（L11 p32–34）：$f = x^{3}$ 在 0 是驻点但非极值；$f = \mid x\mid$ 在 0 有极小但 $f'$ 不存在；边界点极值不受费马定理约束。
- 讲义也示范了**绕过 Thm 1.2.10** 的做法：L13 **p27–p28**（Jordan 不等式 $\sin x > 2x/\pi$）先用 $f'' < 0$ 推出 $f'$ 严格递减，再用 $f'$ 的符号 —— 本质是走一阶路径。

**例题示范（照抄格式即可）：** L13 **p17** 的曲线作图例（$f(x) = (x+1)^{2}/(1+x^{2})$）就是标准写法："The critical points: x $= \pm 1.$ **$f''(-1) = 1 > 0$**, x $= -1$ is a local minimal point. **$f''(1) = -1 < 0$**, x = 1 is a local maximum point."

### 回到 Question 8（$f(x) = x^{3}\mid x - 1\mid$）——三条路径各只能管一个点

| 点 | 能用二阶导吗 | 正确做法 |
|---|---|---|
| $x = 3/4$ | **能**。$x < 1$ 时 $f = x^{3} - x^{4}$，$f'' = 6x - 12x^{2}$，$f'(3/4) = 0$ 且 $f''(3/4) = 9/2 - 27/4 =$ **$- 9/4 < 0$** $\Rightarrow$ 局部最大（值 27/256） | Thm 1.2.10（L12 p9） |
| $x = 1$ | **不能**。f 在 1 处不可导，Thm 1.2.10 的前提 $f'(c) = 0$ 不满足 | 定义（L11 p16）或一阶符号（L12 p7）：左侧 $f'<0$，右侧 $f'>0 \Rightarrow$ 局部最小 |
| $x = 0$ | **用不了**。$f'(0) = 0$ 但 $f''(0) = 0$，**判定失效** | 一阶符号：$f' = x^{2}(3 - 4x)$ 不变号 $\Rightarrow$ **不是极值点**（Prop 1.2.9(c)） |

所以标准答案的写法就是：**先用费马/定义筛出临界点 {0, 3/4, 1}，能求二阶导的驻点用 Thm 1.2.10，不能用的一律退回一阶导数符号表。**

---

## Q5. $f'(x) = 0$ 能否直接说 f(x) 是常函数？

**可以，讲义里就是一条推论：Corollary 1.2.8（L11 p56）。**

> If $f'(x) =$ 0 at each point x of an open interval (a, b), then f(x) = C for all x $\in$ (a, b), where C is a constant.

证明（L11 p56，用 MVT）：反设不然，则存在 $a < a_{1} < b_{1} < b$ 使 $f(a_{1}) \ne f(b_{1})$；对 $[a_{1}, b_{1}]$ 用 MVT 得 $c \in (a_{1}, b_{1})$ 使 $f'(c) = (f(b_{1}) - f(a_{1}))/(b_{1} - a_{1}) \ne 0$，矛盾。∎

所以答题时直接写"由 Cor 1.2.8 得 f 为常函数"即可，**不必额外声明 f 连续**——在开区间上可导蕴含连续（Thm 1.2.2，L8 p19），MVT 所需的连续性自动成立。

**但三个前提不能漏：**

| 前提 | 说明 | 反例 / 依据 |
|---|---|---|
| 1. 定义域必须是**一个区间**（连通） | 在区间上 $f'\equiv 0 \Rightarrow$ 该区间上 f 为常数；若定义域是若干不相交区间的并，则**每一段各自为常数，各段常数可以不同** | L14 **p7** 明写："If the domain of f is not connected, then the constant C may be different in each component of the domain."，例：$f(x) = x$ 在 $D = (-2, -1)\cup (1, 2)$ 上。经典反例：f(x)=0 (x<0)、f(x)=1 (x>0)，在 $\mathbb{R}\setminus \{0\}$ 上 $f'\equiv 0$ 却非常数 —— Cor 1.2.8 特意写成"开区间"就是为了避开它 |
| 2. 必须是**每一点**都 $f' = 0$ | 只在个别点 $f' = 0$ 推不出常函数 | $f(x) = x^{3}$：$f'(0) = 0$ 但非常函数（L11 p32） |
| 3. 结论**只在该区间内** | 原文是 $"f(x) = C for all x \in (a, b)"$，不能越过区间端点外推 | 若还想包含端点，需用 f 在端点连续把 C 传过去 |

**本课程的相关条目：**

- **Thm 1.2.14（L14 p6）**：若 F 是 f 在区间 I 上的一个原函数，则 f 在 I 上的一般原函数为 $F(x) + C$。其内核正是 Cor 1.2.8：若 G 也是原函数，则 $(G - F)' = 0 \Rightarrow G - F$ 为常数。
- **L14 p7 的 remark**：定义域不连通时，C 在每个连通分支上可以不同（Exercise 1.2.53 求 $\int \mid \sin x\mid dx$ 就是这个现象的具体演示：$Cn = C + 4n$）。

**注意 Cor 1.2.8 的方向**：它是 `f′ ≡ 0 ⇒ f 为常数`。反过来"f 为常数 $\Rightarrow f' \equiv 0"$当然也对，但那是平凡的逐点求导，不需要引这条推论。

---

## Q6. "由数列极限与连续性"的依据：连续函数与 lim 可交换

写下 $f(c) = f(\lim_{n\to \infty} x_{n}) = \lim_{n\to \infty} f(x_{n})$ 时，合法依据是讲义里的两条：

| 用途 | 条目 | 位置 |
|---|---|---|
| **连续 + 数列 $\to$ 可以交换 lim** | **Exercise 1.1.44**："If $a_{n} \to$ L and if f is a function that is continuous at L and defined at all $a_{n},$ then $f(a_{n}) \to$ f(L)." | **L7 p23**（证明 p24） |
| **函数极限存在 $\Longleftrightarrow$ 沿任意数列的极限存在**（用于把差商沿 $x_{n} / \xi_{n}$ 代入） | **Proposition 1.1.13**：$"\lim_{x\to x_{0}}$ f(x) exists **iff** for any sequence $\{a_{n}\} \subset I\setminus \{x_{0}\}$ with $a_{n} \to x_{0}$ the limit $\lim_{n} f(a_{n})$ exists." | **L7 p25**（Step 1 证明 p26–p27） |

**Ex 1.1.44 的两行证明（L7 p24，纯 $\varepsilon-\delta$，可直接照抄）**：任给 $\varepsilon > 0$，f 在 L 连续给出 $\delta > 0$ 使 $\vert x-L\vert < \delta \Rightarrow \vert f(x)-f(L)\vert < \varepsilon$；$a_{n}\to L$ 给出 $N$ 使 $n>N$ 时 $\mid a_{n} - L\mid < \delta$，于是 $\mid f(a_{n}) - f(L)\mid < \varepsilon$。

**Prop 1.1.13 的关键一步（L7 p27）**：若 $A = \lim_{x\to x_{0}} f(x)$，任给 $\varepsilon > 0$ 取相应的 $\delta$；$a_{n}\to x_{0}$ 给出 N 使 $n > N$ 时 $0 < \mid a_{n} - x_{0}\mid < \delta$，故 $\mid f(a_{n}) - A\mid < \varepsilon$，即 $\lim f(a_{n}) = A$。

**讲义自己的用法**：EVT 的证明（L11 **p15**）原文就是 "**By the continuity of f** we have $f(x_{0}) = \lim_{x\to x_{0}}$ f(x) = **$\lim_{j\to \infty} f(x_{n_j})$** = M" —— 和题目里 $f(c) = \lim f(x_{n})$ 是同一个动作。

**不用引任何定理的自足写法**（考试保险版）：f 在 c 可导 $\Longrightarrow$ 连续（Thm 1.2.2，L8 p19），于是 $\forall \varepsilon > 0 \exists \delta > 0$：$\vert x-c\vert < \delta \Rightarrow \vert f(x)-f(c)\vert < \varepsilon$；$x_{n}\to c$ 给出 $N$，$n>N$ 时 $\mid x_{n} - c\mid < \delta$，故 $\mid 0 - f(c)\mid = \mid f(x_{n}) - f(c)\mid < \varepsilon$。$\varepsilon$ 任意 $\Rightarrow f(c) = 0$。

---

## Q7. 导数振荡 $\Longrightarrow$ 原函数一定振荡吗？（Prop 1.2.9 逆命题失败的原因）

**判据不是"振荡"，而是"是否变号"。**

| $f'$ 的表现 | 原函数 | 依据 |
|---|---|---|
| **变号振荡**（在正负之间来回） | **一定不单调**，无穷次升降（即"振荡"） | **Exercise 1.2.34（L12 p5）**：$f' > 0$ 每点成立 $\Rightarrow f$ 严格递增；逆否即"f 单调 $\Rightarrow f'$ 不可能取到相反符号"。所以 $f'$ 一旦取负值，f 就在下降 |
| **无极限/振荡但不越零**（如 $2 + \sin(1/x) \ge 1$） | **不必振荡**，可以严格单调 | 反例见下 |

**反例一（变号振荡 $\to$ 原函数确实振荡）**：Example 1.2.36（L12 p12），讲义自己写明 "**f is not monotone in either side of 0**"。$f' = -\cos(1/x) + 2x(2+\sin(1/x))$ 在 0 附近无限次穿零，所以 f 上下起伏无穷次。

**反例二（导数振荡、函数却严格单调）**：
- 最简洁：**$f'(x) = 2 + \sin(1/x) \ge 1$**，在 $x\to 0$ 时**无极限**（无限振荡），但恒正 $\Longrightarrow$ 对应的 f 严格递增。可由 $f(x) = 2x + \int_{0}^{x} \sin(1/t)dt$ 具体给出（FTC 见 L18）。
- 初等显式版：$f(x) = x(2 + \sin \ln\mid x\mid)$，$f(0) = 0$。则
  $f'(x) = 2 + \sin \ln\mid x\mid + \cos \ln\mid x\mid \in [2 - \sqrt{2}, 2+\sqrt{2}] \subset (0, \infty)$，
  恒正却在 0 附近无限振荡；f 在 $(-\delta, \delta)$ 上严格递增。（代价：$f'(0)$ 不存在，因为 $(f(x) - f(0))/x = 2 + \sin \ln\mid x\mid$ 无极限。）

**等价说法**：原函数振荡（非单调）$\Longleftrightarrow f'$ 必须变号。所以"导数振荡会不会传染给原函数"的答案是——**只有当振荡越过零线时才传染**。

**与 1.2.9 的关系**：Ex 1.2.36 之所以能当逆命题的反例，不是因为它$"f'$ 不变号"（它变得太频繁），而是因为**不存在"左邻域全负、右邻域全正"的稳定模式**——这正是变号振荡的极端形态。这也是为什么$"f'$ 在 c 连续"救不了（见上文）：逐点连续挡不住邻域内振荡。

---

## Q7 add-on. Prop 1.2.9 逆命题的反例清单（除"导数变号振荡"外还有哪些）

先把"逆命题"拆成两个版本：

- **(A) 单调性版**（正是 L12 **p11** 的那个 Question）：f 在 c 严格极小 $\Longrightarrow \exists \delta$ 使 f 在 $(c - \delta, c)$ 递减、$(c, c+\delta)$ 递增？
- **(B) 符号版**：f 在 c 严格极小 $\Longrightarrow f'$ 在 c 左侧为负、右侧为正？

**结构性结论（先把范围锁死）**：若 c 是内点、f 在 c 连续、$f'$ 在 c 的去心邻域内存在且**处处不为 0**，则 (A)(B) 同时成立。

> 证明：在左侧若 $f'$ 取到正、负两种值，由**达布定理**（导函数的介值性）必取到 0，矛盾 $\Longrightarrow f'$ 在左侧**恒号**；若恒正，由 **Exercise 1.2.34（L12 p5）** f 在左侧严格递增，得 $f(x) < f(c)$，与"极小"矛盾 $\Longrightarrow$ 只能恒负。右侧同理。∎
>
> （达布定理讲义未覆盖，见前文"未覆盖清单"；L16 的 Darboux 是上下和，概念不同。）

**推论**：反例只能来自下面四种"前提失效"之一 ——

1. **$f'$ 在 c 附近有零点、且这些零点堆积于 c**（否则 $f'$ 恒号，结论直接成立）；
2. **$f'$ 在 c 的去心邻域内不存在**；
3. **c 不是内点**（端点）；
4. **f 在 c 处不连续**。

**清单**：

| # | 机制 | 显式例子 | c 处严格极小 | 两侧单调 | $f'$ 两侧符号 | 失效的前提 |
|---|---|---|---|---|---|---|
| ① | 零点**穿越**零线（变号振荡） | Ex 1.2.36：$f = x^{2}(2+\sin(1/x))$（L12 p12） | ✓ | ✗ 两侧都不单调 | 无穷次 $\pm$ | (A)(B) 全失败 |
| ② | 零点**触碰**零线（不变号振荡） | $f' = \operatorname{sgn}(x)\cdot x^{2}\sin^{2}(1/x)$，$f(x) = \int_{0}^{x} f'$（$C^{1}$，原函数见 add-on 2） | ✓ 严格 | ✓ 两侧**严格**单调 | 左 $\le 0$、右 $\ge 0$，但无穷次 = 0 | 仅 (B) 失败 |
| ③ | 单侧恒 0（② 的极限情形） | $f(x) = 0 (x \le 0)$，$f(x) = x^{2} (x > 0)$ | ✓ 但**非严格**（左侧 $f \equiv f(0)$） | 左常值、右严格增 | 左 $\equiv 0$、右 > 0 | 主要是 1.2.9 措辞缝隙 |
| ④ | 非内点（端点） | $f(x) = x, D = [0, 1]$（L11 **p34** 讲义原例） | ✓ 于 $x = 0$ | — | $f'_{+}(0) = 1 > 0$ | 前提 3 |
| ⑤ | f 在 c 不连续 | $f(x) = x (x \ne 0)$，$f(0) = -5$ | ✓ | ✓ | 两侧都 $\equiv 1 > 0$ | 前提 4（否则 1.2.9(c) 会误判"无极值"） |
| ⑥ | $f'$ 在去心邻域不存在 | $f(x) = x^{2} (x \in \mathbb{Q})$，$x^{4} (x \notin \mathbb{Q})$ | ✓ | — | 未定义 | 前提 2 |

**② 的自检**：$f'(x) = \operatorname{sgn}(x)\cdot x^{2}\sin^{2}(1/x)$ 连续（值为 0 于 $x = 0$）$\Longrightarrow f$ 是 $C^{1}$；对 $x \ne 0$ 有 $f(x) > 0$（被积函数非负且除可数点外为正），故 $f(0) = 0$ 是**严格**极小。**注意**：f 本身在 0 的两侧是**严格**单调的（证明见 add-on 2）——"弱"只体现在 **$f'$ 的符号**上：$f'$ 在 $x = \pm 1/(k\pi)$ 处取 0、零点堆积于 0，所以任何左邻域上$"f' < 0"$都不成立，(a) 的字面前提落空。也就是说 ② 只破坏 **(B) 符号版**，不破坏 (A) 单调性版。

**回答"这种情况之外还有反例吗"**：

- 对 **(A) 单调性版**：**基本没有本质不同的反例**。不"最终单调"就意味着 f 在 c 附近无穷次上下（振荡），所以 ① 是唯一机制；唯一的变体是"振荡到连 $f'$ 都不存在"的锯齿函数（f 由高 $1/n^{2}$ 的三角尖峰拼成，峰点不可导，但振荡机制照旧）。
- 对 **(B) 符号版**：**有，而且正是 Q7 分的两类**——
  - **变号振荡（①）**：同时毁掉单调性，是"严重"反例；
  - **不变号振荡 / 触零（②③）**：f 依旧单调，只是让$"f'$ 严格为负"落空。这是最温和的一类反例，也提醒 1.2.9 的措辞要小心：③ 里"左 0、右正"既不属于 (a) 的"由负变正"，也不属于 (c) 的"两侧同号"，正好掉进裂缝。
- **④⑤⑥** 与振荡无关，属于**其他前提失效**：端点、不连续、去心邻域不可导。

**若把"严格"放宽**：把 1.2.9(a) 的$"f'$ 由负变正"理解为允许零点，则 ②③ 不再算反例，只剩 **①（真·变号振荡）** 这一类——这也正是正文说的"逆命题失败的真实机制是 $f'$ 的零点/变号振荡"。

---

## Q7 add-on 2. 触零型例子 ② 的原函数是多少，怎么知道它（严格）单调

**原函数**：取 $f'(x) = \operatorname{sgn}(x)\cdot x^{2}\cdot \sin^{2}(1/x)$（$x \ne 0$），$f'(0) = 0$。$f'$ 连续，直接取变上限积分即可：

$$\boxed{\,f(x)=\int_0^x \operatorname{sgn}(t)\,t^2\sin^2\frac1t\,dt\;=\;G(\vert x \vert),\qquad G(s)=\int_0^s t^2\sin^2\frac1t\,dt\ \ (s\ge 0)\,}$$

- f 是**偶函数**，$f(x) \ge 0$ 且 $f(x) = 0 \Longleftrightarrow x = 0 \Longrightarrow$ **0 是严格（且全局）极小点**；
- $f \in C^{1}$，且 $f'(0) = 0$（因为 $\mid f(x)\mid \le \mid x\mid^{3}/3$，故 $f(x)/x = O(x^{2})$）。

**闭形式（非初等，含正弦积分 Si）**：记 $Si(u) = \int_{0}ᵘ (\sin t)/t dt$，则对 $s > 0$

$$G(s)=\frac{s^3}{6}-\frac{\pi}{3}-\frac{s^3}{6}\cos\frac2s+\frac{s^2}{6}\sin\frac2s+\frac{s}{3}\cos\frac2s+\frac23\,\mathrm{Si}\!\left(\frac2s\right)$$

数值核对：$G(0) = 0$，$G(0.5) = 0.018914742$，$G(1) = 0.271936198$，且 $G(s) ~ s^{3}/6 (s\to 0^{+})$。
**为什么必然非初等**：$u = 1/x$ 把 $\int x^{2}\sin^{2}(1/x)dx$ 化为 $\int \sin^{2}u/u^{4} du$，这类积分只能化到 Si、Ci，没有初等原函数。（所以考卷上不要试图写初等原函数。）

**怎么知道它在两侧单调（只用 L12 之前有的工具）**：

1. **读符号**：$x > 0$ 时 $f'(x) = x^{2}\sin^{2}(1/x) \ge 0$；$x < 0$ 时 $f'(x) = -x^{2}\sin^{2}(1/x) \le 0$。
2. **Exercise 1.2.34 的 MVT 证明（L12 p5）**把前提 $f' > 0$ 换成 $f' \ge 0$ 照样成立：对 $0 \le x_{1} < x_{2}$，MVT 给 $f(x_{2}) - f(x_{1}) = f'(\xi)(x_{2} - x_{1}) \ge 0 \Longrightarrow f$ 在 [0, b] **不降**、在 [a, 0] **不增**。
3. **升级到严格**（这是本题的关键一步）：设 $0 < x_{1} < x_{2}$ 且 $f(x_{1}) = f(x_{2})$，由第 2 步的不降性 f 在 $[x_{1}, x_{2}]$ 上是常数；由 **Cor 1.2.8（L11 p56）** 得 $f' \equiv 0$ 于 $(x_{1}, x_{2})$；但 $f'$ 的零点只有可数集 $\{0\} \cup \{\pm 1/(k\pi)\}$，不可能覆盖整个区间，矛盾。故 $f(x_{1}) < f(x_{2})$ —— **右侧严格递增**；左侧镜像 **严格递减**。
4. （学过 L18 后的等价说法：$f(x_{2}) - f(x_{1}) = \int_{x_{1}}^{x_{2}} t^{2}\sin^{2}(1/t)dt > 0$，因为被积函数非负且在任意子区间上不恒为 0。）

**结论**：② 的 **f 在两侧是严格单调的**；"弱"只体现在 **$f'$ 的符号**上（$f' \le 0 / \ge 0$，且零点 $\pm 1/(k\pi)$ 堆积于 0）。所以 1.2.9 的逆命题在这里失效的原因是"**$f'$ 没有整段严格取负/取正**"——变号失败的是导数，不是函数。

**顺带**：L12 阶段还没有积分（FTC 在 L18），若只是要在卷面上写一个具体反例，用 ③ 更省事：$f(x) = 0 (x \le 0)$、$f(x) = x^{2} (x > 0)$ 就是 $C^{1}$；代价是极小只是**非严格**的（左侧 $f \equiv f(0)$），所以它更适合用来指出 1.2.9 的**措辞缝隙**，而不是当作 (B) 的反例。

---

## Q7 add-on 3. 零点堆积会不会是"$f'$ 在无穷多点不连续"造成的（而不是振荡）？

**先分清两件事**——它们说的是不同层面的东西：

| 说法 | 说的是什么 |
|---|---|
| **零点堆积** | $f'$ 的**取值**：在 c 附近反复取 0 |
| **$f'$ 在无穷多点不连续** | $f'$ 的**正则性** |

两者互不产生，各举一例：

- ② 的 $f'(x) = \operatorname{sgn}(x)\cdot x^{2}\sin^{2}(1/x)$ **处处连续**，零点照样堆积于 $0 \Longrightarrow$ 零点堆积**不需要**不连续；
- $f(x) = \int_{0}^{x}(2 + \sin(1/t))dt$ 的 $f'(x) = 2 + \sin(1/x) \ge 1$（**一个零点都没有**），却在 $x = 0$ 处不连续 $\Longrightarrow$ 不连续**不产生**零点。

**硬约束（本课就能引）**：**导函数不可能有跳跃间断，也不可能有可去间断。**

> **Exercise 1.2.33（L11 p59，证明 p60）**：设 f 在 [a,b] 连续、(a,b) 可导；若 **$\lim_{x\to a^{+}} f'(x)$ 存在**，则 f 在 a 有右导数且 **$f'_{+}(a) = \lim_{x\to a^{+}} f'(x)$**。

对 $f(-x)$ 用同一条即得左版本。于是：若 $f'$ 在 a 处不连续，则**至少有一侧的单侧极限不存在**——即必然是"振荡型"或"无界型"的间断。再叠加导函数的介值性（Darboux），结论是：

> **$"f'$ 不连续"这件事本身就已经意味着$"f'$ 在那个点附近乱跳"**，它不是振荡之外的第三种机制。
> 但要区分：**符号不变号 $\ne$ 没有振荡**——间断点处 $f'$ 在振荡，只是振荡的取值始终 $\ge 0$。

**那"零点是背景给的、间断点另外堆积"的例子造得出来吗？造得出来**（构造思路，考卷不必写）：

1. **背景**：取 ② 的函数 $f_{0}(x) = G(\mid x\mid)$，$f_{0}'(x) = \operatorname{sgn}(x)\cdot x^{2}\sin^{2}(1/x)$；
2. **选位置**：取 $q_n \to 0$，且让 $\sin(1/q_n) = \pm 1$（这样背景在 q_n 处 $\approx \mid q_n\mid^{2} > 0$，不被零吞掉）；
3. **叠块**：在每个 q_n 放一个局部块 $A_n\cdot \chi((x - q_n)/h_n)$，其中 $\chi(u) = u^{2}\sin(1/u)\cdot \beta(u)$（$\beta$ 是"0 附近 $\equiv 1$、外面为 0"的光滑 bump）、$C : = \sup\mid \chi'\mid$，并取半宽 $h_n \ll q_n^{2}$、振幅 $A_n\cdot C/h_n \ll q_n^{2}/2$。取 $h_n \ll q_n^{2}$ 的作用：块落在"离 sin(1/x) 的零点还有 $\gg h_n$ 距离"的地方，于是块内背景 $x^{2}\sin^{2}(1/x) \ge q_n^{2}/2$，扰动压不住才怪；
4. **定 f**：$f = f_{0} + \Sigma A_n \chi((x - q_n)/h_n)$。局部有限和 $\Longrightarrow$ 可逐项求导，
   $f'(x) = f_{0}'(x) + \Sigma (A_n/h_n)\chi'((x - q_n)/h_n)$，扰动被背景 $\mid f_{0}'\mid \approx x^{2}$ 压住（第 3 步的不等式保证）$\Longrightarrow$ **$f'$ 除 $f_{0}$ 的零点外恒 > 0，符号从不变化**；但每个 q_n 都是 $f'$ 的间断点，而 $q_n \to 0$。

**结果**：$f'$ 的零点堆积于 0、$f'$ 在**无穷多点**（且这些点也堆积于 0）不连续、**符号始终不变**、f 在两侧仍严格单调、0 仍是严格极小。
$\Longrightarrow$ 它落在 **② 那一格**（只毁符号版 (B)），而不是 ① 那一格。**所以分类不变，只是"触零"这一格里可以装很脏的函数。**

**分类为何不变**：

| 想推翻的是 | 必要条件 | 能否不靠"变号" |
|---|---|---|
| **(A) 单调性版**（L12 p11 的 Question） | $f'$ 在 c 的任意附近都取到正、负两种值（否则由 Exercise 1.2.34，某一侧已经（弱）单调，与严格极小矛盾）；再由 Darboux 得零点堆积 | **不能**。此处"变号"与"零点堆积"是同一件事 |
| **(B) 符号版**（$f'$ 左负右正） | 在 $f'$ 于去心邻域处处存在的前提下，**充要条件**就是$"f'$ 的零点堆积于 c" | **能**：触零型已经够了；再叠无穷多间断点，还是这一类 |

**一句话**：判据始终只有 **$"f'$ 在 c 的去心邻域内是否还取 0"**。不连续既不制造零点，也不能替代振荡；它只是让$"f'$ 连续 $\Longrightarrow$ 把 $x\to c$ 直接代进去"这类写法失效（这也正是 ② 与 ① 的区别之一）。

---

## Q8：$g''(\alpha) \ge 0$ 怎么推出 $g'$ 单调增？（L12 p33–34，$f'' \ge 0 \Longrightarrow$ 凸 的证明）

**位置**：Lecture12 **p33–p34**。$g(\alpha) = f(\alpha x_{1} + (1 - \alpha)x_{2}) - \alpha f(x_{1}) - (1 - \alpha)f(x_{2})$，反设 g 有正的最大值点 $\alpha_{0}$；p33 算出 $g''(\alpha) = f''(\alpha x_{1}+(1 - \alpha)x_{2})(x_{1} - x_{2})^{2} \ge 0$，p34 接 "Hence $g'(\alpha)$ is increasing in (0,1)"。

**推理依据：对 $g'$ 用一次 MVT**。$g''$ 在 (0,1) 处处存在 $\Longrightarrow g'$ 在 (0,1) 可导（导数 $= g''$）$\Longrightarrow g'$ 在任意 $[\alpha, \beta] \subset (0, 1)$ 上连续、$(\alpha, \beta)$ 内可导。由 **MVT（Thm 1.2.7，L11 p54）**：

  $g'(\beta) - g'(\alpha) = g''(\xi)(\beta - \alpha) \ge 0$，某 $\xi \in (\alpha, \beta)$。

$\alpha < \beta$ 任意 $\Longrightarrow g'$ 在 $(0,1)$ 上（弱）递增。这正是 **Exercise 1.2.34（L12 p5）** 的证明模式——原题是 "$f'>0 \Longrightarrow$ 严格递增，Proof: Using the mean value theorem"，把 $>$ 换成 $\ge$、strictly 去掉，逐字照抄即得弱版："$h' \ge 0$ 于区间 $\Longrightarrow h$ 递增"。

**注意两点**：
1. 这里 $g'' \ge 0$ 是**处处**成立（前提 $f'' \ge 0$ 于 I 全区间），所以 MVT 直接可用；p36 的严格版写 "possibly except for a finite number of points"，那里用的是 $\varepsilon -$扰动技巧 $g_\varepsilon(x) = f(x) + \varepsilon x^{2}$（L12 p51）绕开例外点。
2. MVT 用在 **$g'$** 而不是 g 上——别写$"g'' \ge 0$ 所以 g 递减/递增"，那是两步：$g'' \ge 0 \to g'$ 增 $\to$ 结合 $g'(\alpha_{0}) = 0$ 得符号分布 $\to g$ 在 $(0, \alpha_{0})$ 降、$(\alpha_{0}, 1)$ 增（每步各用一次 1.2.34 模式）。

**Q8 add-on：讲义里的 "increasing" 到底是严格还是非严格？**

- **定义页**：L12 **p3** 只定义了 "**strictly** increasing / **strictly** decreasing"（用严格不等号 $f(x_{1}) < f(x_{2})$）；L12 **p4** 补一句：'In Thomas' Calculus, "increasing" means "strictly increasing", "decreasing" means "strictly decreasing".'
- **实际用法**：p34（弱版证明）写 $"g'(\alpha)$ is increasing in (0,1)"，随后给的符号分布是 **$\le 0 / = 0 / \ge 0$**（允许取等）——即实际表达的是**非严格**单增；p36（严格版证明）则写 $"g'(\alpha) is$ **strictly** increasing"，符号用 **< 0 / > 0**。两页对照可知：讲义在需要严格时不吝啬加 "strictly"，在只证到弱单调时用不带修饰的 "increasing"。
- **结论**：现代数学英语里 "increasing" = **non-decreasing（弱）**，严格必须显式写 "strictly increasing"（"non-decreasing" 更无歧义）；Thomas 那套是少数派约定。中文同理：**单调递增 = 弱**，严格单调递增 = 严格。
- **考试保险写法**：不写形容词，直接写要用的不等式 —— "for any $\alpha < \beta$ in (0,1), $g'(\beta) - g'(\alpha) = g''(\xi)(\beta - \alpha) \ge$ 0, so $g'$ is non-decreasing on (0,1)"。

**Q8 add-on 2：Prop 1.2.11 证明里 $"f'' > 0$（除有限点）$+ f'$ 连续 $\Longrightarrow f'$ 严格增" 怎么来的（L12 p50，讲义跳步）**

**第 0 步（$f'$ 为什么连续）**：命题前提是 $f''$ 在 I 存在（$f'' \ge 0$，只是允许在有限点取 0）$\Longrightarrow f'$ 在 I 可导 $\Longrightarrow f'$ 在 I 连续（可导$\Longrightarrow$连续，Thm 1.2.2 的模式用在 $f'$ 上）。

**第 1 步（无例外点的区间上：MVT 给严格增）**：设 E = 例外点集（有限）。若 $[a, b] \cap E = \varnothing$，对 **$f'$** 在 [a,b] 用 MVT：$f'(b) - f'(a) = f''(\xi)(b - a) > 0$。$\Longrightarrow f'$ 在 E 的相邻两点之间的每段开区间上严格增。

**第 2 步（跨例外点：靠连续性缝合）**：对例外点 e 与 $x < e < y$，在第 1 步的弱化版（$f'' \ge 0 \Longrightarrow f'(b) \ge f'(a)$）下，$f'$ 在 e 左、右两段上都（弱）单调；再由**连续性** $f'(e) = \lim_{t\to e^{-}} f'(t) = \lim_{t\to e^{+}} f'(t)$，于是 $f'(x) \le f'(t) \le f'(e) \le f'(s) \le f'(y)$（$t \in (x, e), s \in (e, y)$）。$\Longrightarrow f'$ 在整个 I 上（弱）递增。**连续性正是在这一步用**：没有它，$f'(e)$ 可以低于两侧极限，单调性跨不过去。

**第 3 步（升级为严格）**：给定 $x_{1} < x_{2}$，在 $(x_{1}, x_{2})$ 内取 $u < v$ 避开有限集 E（有限点盖不住区间）。则 $f'(x_{1}) \le f'(u)$ **<** $f'(v) \le f'(x_{2})$（中间严格由第 1 步），故 $f'(x_{1}) < f'(x_{2})$。∎

**为什么不能一步 MVT 到底**：若 $[x_{1}, x_{2}]$ 内含例外点，对 $f'$ 用 MVT 得到的 $\xi$ 可能恰好落在例外点上（$f''(\xi) = 0$），只能得 $f'(x_{2}) \ge f'(x_{1})$，严格性丢失——所以必须"分段严格 + 连续性缝合 + 取干净子区间"。

**后续使用**：p51–p53 用它 $+ \varepsilon -$扰动 $g_\varepsilon = f + \varepsilon x^{2}$（把 $f'' \ge 0$ 抬成 $f'' + 2\varepsilon > 0$）证 $f'' \ge 0 \Longrightarrow$ 凸；p36 的严格凸证明同款。

**Q8 add-on 2 的细节澄清：$f'(t) \le f'(e)$ 这一步怎么来的**

第 2 步里 $"f'$ 在 (x,e) 上弱增" 只对**开区间内部的点**排序，e 不在里面，所以不能直接比。正确推导是"固定 t、让 s 逼近 e、取极限"：

1. 对任意 $s \in (t, e)$：由 (x,e) 上的弱单调性，$f'(t) \le f'(s)$。
2. 令 $s \to e^{-}$：由 **$f'$ 在 e 连续**，$f'(s) \to f'(e)$。
3. 不等式取极限：$f'(t) \le f'(e)$。（左侧 $s\to e^{-}$ 的极限对单调函数总存在，但**等于 $f'(e)$ 这一件**必须靠连续性。）

**连续性不可省**：若 $f'$ 在 e 处向下跳（$f'(s) = 0$ 于 $s < e$，$f'(e) = -1$），则开区间上单调、$f'(t) > f'(e)$ 照样发生——单侧极限 $\ne$ 函数值，缝合失败。（当然这种 $f'$ 不是导函数，但逻辑上这一步靠的就是连续性，不是单调性。）

---

## Q9：$f'(x) > 0$ 时，怎么证存在 $c > x$ 使 $f(x) < f(c)$？

**钥匙不是中值定理，而是"极限的保号性"。** 一点处 $f' > 0$ 只能给出"附近差商为正"；MVT（Thm 1.2.7，L11 p54）的结论 $f(c) - f(x_{0}) = f'(\xi)(c - x_{0})$ 要定号，得先知道 $f'$ 在整段 $(x_{0}, c)$ 上为正——那是另一条题（Ex 1.2.34，L12 p5：**处处** $f' > 0 \Longrightarrow$ 严格递增），本题用不上。

**现成工具（讲义写成了"反方向"，取逆否即可）**：Exercise 1.1.12（L3 **p20**，证明 **p21–p22**）
> Assume I is an open interval, c $\in$ I, f(x) $\le$ b for all x $\in I\setminus \{c\}.$ Then $\lim_{x\to c}$ f(x) $\le$ b, provided the limit exists.

p22 的证明就是取 $\varepsilon = L - b$。它的逆否命题正是我们要的**保号性**：

> 若 $\lim_{x\to c} f(x) = L > b$，则存在 $\delta > 0$，使 $0 < \vert x-c\vert < \delta$ 时 $f(x) > b$。

（数列版同一件事：Exercise 1.1.43(b)（L7 **p18**）$"a_{n} \to a > 0 \Longrightarrow$ 存在 N 使 $n > N$ 时 $a_{n} > 0"$；顺着 1.1.43(c)(d) 也是"极限保序"。）

**证明**：设已知点为 $x_{0}$，$L = f'(x_{0}) > 0$。$x_{0}$ 是定义域内点（否则双边极限不存在），取开区间 I 含 0 使 $x_{0} + h \in dom f$ 对 $h \in I$ 成立，令

  $Q(h) = (f(x_{0} + h) - f(x_{0})) / h$，$(h \in I\setminus \{0\})$。

由 **Def 1.2.1（L8 p9）**，$\lim_{h\to 0} Q(h) = L > 0$。对 Q 用保号性（取 $c = 0$、$b = 0$）：存在 $\delta > 0$ 使

  $0 < \vert h\vert < \delta \Longrightarrow Q(h) > 0$。

取 $h \in (0, \delta)$（例如 $h = \delta/2$），令 $c = x_{0} + h > x_{0}$。于是 $Q(h) > 0$ 且 $h > 0$，乘开得

  $f(c) - f(x_{0}) = Q(h)\cdot h > 0$，即 $f(x_{0}) < f(c)$。∎

**另一侧顺手写全**：$h \in (-\delta, 0)$ 时 $Q(h) > 0$ 而 $h < 0 \Longrightarrow f(x_{0}+h) < f(x_{0})$。所以 $f'>0$ 的点在两侧都是"穿过式上升"——左低右高。

**显式 $\varepsilon-\delta$ 版（不引 Ex 1.1.12 也能写，讲义 L3 p22 用的就是这一招）**：取 $\varepsilon = L/2 > 0$，存在 $\delta > 0$ 使 $0 < \vert h\vert < \delta$ 时 $\vert Q(h)-L\vert < L/2$，即 $Q(h) > L/2 > 0$；其余同上。

**两个必须注意的点**

1. **别用 MVT**：MVT 需要 $f'$ 在区间上处处为正；本题只给一点。本结论其实是 MVT 类结果的"微观版"——先有局部保号，再靠 Ex 1.2.34 的 MVT 把它积成整体单调。
2. **$f'(x_{0}) > 0$ 绝不等于"f 在 $x_{0}$ 附近递增"**。反例（比讲义 Ex 1.2.36 更极端）：

   $f(x) = x/2 + x^{2} \sin(1/x)$（$x \ne 0$），$f(0) = 0$。
   - $f'(0) = \lim_{h\to 0} [1/2 + h \sin(1/h)] =$ **1/2 > 0**；
   - 但 $f'(x) = 1/2 + 2x \sin(1/x) - \cos(1/x)$ 在 0 附近振荡于 $[-1/2, 3/2]$（数值：$x = 0.02$ 处 $f' \approx - 0.475$），取负值点任意接近 $0 \Longrightarrow f$ 在 0 的**任何**邻域上都不是递增；
   - 而定理的结论照旧成立：$f(x) - f(0) = x(1/2 + x \sin(1/x)) \ge x(1/2 - x) > 0$（$0 < x < 1/2$）。

   即"单点 > 0"只保证**穿过式上升**，不保证局部单调。

**讲义依据汇总**：保号性 = Ex 1.1.12（L3 p20–22，逆否形式）；导数定义 = Def 1.2.1（L8 p9）；$\varepsilon-\delta$ 极限定义 = Def 1.1.1（L2 p13）；数列版保号 = Ex 1.1.43(b)（L7 p18）；对照用 "处处 $> 0 \Longrightarrow$ 严格增" = Ex 1.2.34（L12 p5）；"导数振荡"警示例 = Ex 1.2.36（L12 p12）。**全程不需要 MVT、不需要达布。**
