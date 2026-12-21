# 一致连续与 Heine–Cantor 定理

> 主题：积分学基础 · 定积分的定义与可积性

# 一致连续：为什么闭区间上"连续 $\Rightarrow$ 可积"

## 从可积性来的动机

用 Darboux 和证 Thm 2.1.8（连续 $\Rightarrow$ 可积）时，需要让分割足够细后**每一个**小区间上的振幅 $\omega_i=M_i-m_i$ 同时小于同一个 $\varepsilon/(b-a)$。逐点连续只给出：对每个 $x_0$ 各自存在一个 $\delta(x_0)$。若这些 $\delta(x_0)$ 在区间上能缩到 $0$（像 $1/x$ 在 $0$ 附近那样），就找不到一个统一的网格宽度 $P$ 管住所有区间。

**一致连续**（Def 2.1.6）正是保证"一个 $\delta$ 对全部点通用"的条件。闭区间上的连续函数恰好自动具备它（Lemma 2.1.7，Heine–Cantor）。

## 定义：量词次序的区别

**连续（逐点）** 在每点 $x_0\in D$：

$$\forall x_0\in D,\ \forall \varepsilon>0,\ \exists \delta=\delta(\varepsilon,x_0)>0:\quad |x-x_0|<\delta\ \Rightarrow\ |f(x)-f(x_0)|<\varepsilon .$$

**一致连续** 在整个 $D$ 上：

$$\forall \varepsilon>0,\ \exists \delta=\delta(\varepsilon)>0,\ \forall x,y\in D:\quad |x-y|<\delta\ \Rightarrow\ |f(x)-f(y)|<\varepsilon .$$

差别全在 $\forall x_0$ 与 $\exists\delta$ 的先后：一致连续里 $x_0$ 被移到 $\exists\delta$ 之后，并且可以直接拿两个任意点 $x,y$ 检验。$\delta$ 只依赖 $\varepsilon$ 和整个集合 $D$，不依赖位置。直观上：$y=f(x)$ 的图像在任意高度、任意位置，宽度为 $\delta$ 的竖直条带对应的 $y$ 变化都小于 $\varepsilon$（见下图）。

![逐点连续与一致连续的对比](../assets/figs/uniform-continuity.svg)

## 否定式：怎样证明"不一致连续"

把定义取非，得到一个可以直接照着构造的判别：

$$\exists\varepsilon_0>0,\ \forall\delta>0,\ \exists x,y\in D:\quad |x-y|<\delta\ \text{且}\ |f(x)-f(y)|\ge\varepsilon_0 .$$

实际操作就是**找两列点** $x_n,y_n\in D$：$|x_n-y_n|\to0$，但 $|f(x_n)-f(y_n)|$ 始终 $\ge\varepsilon_0$。讲义 p37–40 的三个标准反例：

- **(a) $f(x)=1/x$ 在 $(0,1]$**：固定 $x_0>0$，要 $|1/x-1/x_0|<\varepsilon$ 必须 $|x-x_0|<\delta<x_0^2\varepsilon$。当 $x_0\to0^+$ 时任何 $\delta$ 都失效。取 $x_n=\frac1n,\ y_n=\frac1{n+1}$：$|x_n-y_n|\to0$ 而 $|f(x_n)-f(y_n)|=1$。
- **(b) $f(x)=x^2$ 在 $[1,\infty)$**：在 $x_0$ 处需 $\delta<\varepsilon/(2x_0)$，$x_0\to\infty$ 时失效。取 $x_n=n,\ y_n=n+\frac1{2n}$：距离 $\to0$，而 $y_n^2-x_n^2=1+\frac1{4n^2}>1$。
- **(c) $f(x)=\sin\frac1x$ 在 $(0,\pi)$**：讲义取 $x_0=\frac1{2n\pi}$（$f=0$）与 $x_1=\frac1{(2n+\frac12)\pi}$（$f=1$）；距离 $\approx\frac1{4n\pi}\to0$，函数值差恒为 $1$。

注意 (a)(c) 的区间都不是闭区间（$0$ 被挖掉），(b) 的区间无界——这三个反例刚好说明 Lemma 2.1.7 里"有界闭"两个词都不能省。

## 主要定理：Heine–Cantor（Lemma 2.1.7）

**若 $f$ 在有界闭区间 $I=[a,b]$ 上连续，则 $f$ 在 $I$ 上一致连续。**

证明（讲义 p42–46，用反证 + 列紧性）：假设不一致连续，则存在 $\varepsilon_0>0$ 及 $x_n,y_n\in I$ 使

$$|x_n-y_n|<\frac1n,\qquad |f(x_n)-f(y_n)|\ge\varepsilon_0 .$$

$\{x_n\}\subset I$ 有界，由 Bolzano–Weierstrass 取收敛子列 $x_{n_j}\to x_0$，且 $I$ 闭保证 $x_0\in I$。由 $|x_{n_j}-y_{n_j}|<\frac1{n_j}$ 得 $y_{n_j}\to x_0$。$f$ 在 $x_0$ 连续，于是

$$|f(x_{n_j})-f(y_{n_j})|\le|f(x_{n_j})-f(x_0)|+|f(x_0)-f(y_{n_j})|<\varepsilon_0,$$

与 $|f(x_{n_j})-f(y_{n_j})|\ge\varepsilon_0$ 矛盾。

**为什么"闭"和"有界"都必须**：
- 有界但不闭：$(0,1]$ 上的 $1/x$，$0$ 是"逃逸点"；$\sin(1/x)$ 在 $(0,1)$ 连有界都拦不住。
- 闭但无界：$[1,\infty)$ 上的 $x^2$。
- 本质是紧性：要么用**有限覆盖**（每点取一个局部 $\delta$，紧性给出有限个，取最小的 $\delta$），要么像上面用**列紧**；两种说法是同一个紧性。

## 在可积性证明里的用处（Thm 2.1.8）

对 $\varepsilon>0$，取一致连续的 $\delta$ 使 $|x-y|<\delta\Rightarrow|f(x)-f(y)|<\frac{\varepsilon}{b-a}$，再取分割 $P$ 使 $P<\delta$。于是每个子区间 $I_k$ 上

$$\omega_k=\sup_{I_k}f-\inf_{I_k}f\le\frac{\varepsilon}{b-a},$$

从而

$$S(P)-s(P)=\sum_k\omega_k\Delta x_k\le\frac{\varepsilon}{b-a}\sum_k\Delta x_k=\varepsilon .$$

由 Thm 2.1.4，$f$ 可积。这里也看清了逐点连续为何不够：逐点只给 $\delta(\varepsilon,x_0)$，紧性把它降到有限个取 $\min$，才能给出统一的 $\delta(\varepsilon)$。

## 与 Lipschitz、可导的关系

- **Lipschitz $\Rightarrow$ 一致连续**：$|f(x)-f(y)|\le L|x-y|$ 时取 $\delta=\varepsilon/L$。特别地，$f'$ 有界 $\Rightarrow$ Lipschitz $\Rightarrow$ 一致连续。
- **反过来不成立**：$\sqrt x$ 在 $[0,1]$ 上一致连续（紧区间 + 连续），但 $\frac{\sqrt x-0}{x-0}=\frac1{\sqrt x}$ 无界，不是 Lipschitz。一致连续只要求 $|f(x)-f(y)|\to0$ 当 $|x-y|\to0$，不要求线性速度。
- **导数判据的正确范围**："$\exists x_n$ 使 $f'(x_n)\to+\infty$（或 $|f'(x_n)|\to+\infty$）"**不是**一致连续的判据，更不是它的否定。$\sqrt x$ 在 $[0,1]$ 上一致连续，可 $f'(x)=\frac1{2\sqrt x}\to+\infty$（$x\to0^+$）——导数无界与一致连续可以同时成立。只有当 $f$ 在区间上**处处可导**时，反过来才有：$f'$ 有界 $\Rightarrow$（中值定理）Lipschitz $\Rightarrow$ 一致连续，取逆否即"不一致连续 $\Rightarrow$ $|f'|$ 无界"。这一步依赖"处处可导 + 定义域是区间"，对不可导的函数不能谈 $f'$，判定仍回到两列点。
- **一致连续是集合 $D$ 上的整体性质**：$1/x$ 在 $(0,1]$ 上不一致连续，在 $[1,\infty)$ 上却一致连续（$|1/x-1/y|=\frac{|x-y|}{xy}\le|x-y|$）。同一个公式，定义域一换结论就变。

## 常见误区

- **"连续 + 有界 $\Rightarrow$ 一致连续"**：错。$\sin(1/x)$ 在 $(0,1)$ 上连续有界却不一致连续；必须有有界闭（紧）才成立。
- **"一致连续是某点附近的性质"**：错，它是 $D$ 上的整体性质，不能对单个点谈。
- **"不一致连续 $\Leftrightarrow$ 无界或振荡"（或"无界/振荡就判定不一致连续"）**：两个方向都不对。无界的 $x$、$\sqrt x$ 在 $[0,\infty)$ 上仍一致连续（$|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$）；有界振荡的 $\sin x$ 在 $\mathbb R$ 上也一致连续（$|\sin x-\sin y|\le|x-y|$）。反过来，有界的 $\frac1x$ 在 $(0,1]$ 上却不一致连续。$x^2$ 在 $[1,\infty)$ 上**确实**不一致连续，但它是用来否定 Lemma 2.1.7 中"有界"条件（上节 (b)，闭但无界），不是"看图像判一致连续"的例子——光滑、无界只是提示，判定仍要回到两列点。
- 证明中 $x_n,y_n$ 的选取**不用**知道 $f$ 的具体表达式，只要是"同一 $\varepsilon_0$ 下距离趋 0 而值差不见小"就足够。

!!! note "讲义对应"
    L16 §1.2.3：**Def 2.1.6** 一致连续（p36，slide 45）· 三个反例 (a)(b)(c)（p37–40，slides 46–50）· **Lemma 2.1.7** 闭区间连续 $\Rightarrow$ 一致连续（p42，slide 51；证明 p42–46，slides 52–55）· **Thm 2.1.8** 的可积性证明（p47 起，slides 56–58）。本页与 [可积与不可积、Darboux 和](integrability.md) 配套阅读。
