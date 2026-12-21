# HW4 Question 8 — 完整解答

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

**题目（Homework4.pdf, $Q8$）**

> Let $f:[0,1]\to\mathbb R$ be continuous on $[0,1]$, differentiable on $(0,1)$, and satisfy $f(0)=0$. Suppose that for some constant $C>0$,
> $$|f'(x)|\le C|f(x)|\qquad(0<x<1).$$
> Prove that $f\equiv0$ on $[0,1]$.

**一句话思路**：把 $[0,1]$ 切成 $n$ 段小格，**让格宽 $h=1/n<1/C$**；在每一格上用 MVT 得 $m\le C\,h\,m$，而 $C h<1$ 逼出 $m=0$，于是"$f\equiv0$"从左端一格一格推到右端。

**所用讲义工具**

| 工具 | 位置 |
|---|---|
| $f$ 可导 $\Longrightarrow$ $f$ 连续（Thm 1.2.2 模式） | L8 p19 |
| $\lvert f\rvert$ 的连续性（Powers $f^n$、Roots $\sqrt[n]{f}$：$\lvert f\rvert=\sqrt{f^2}$） | L5 **p3–p4**（Thm 1.1.9） |
| **最值定理 EVT（Thm 1.2.4）** | **L11 p11**（证明 p13–p15） |
| **中值定理 MVT（Thm 1.2.7）** | **L11 p54** |
| 同型手法（差商 $\to$ $f'(c)$ $\to$ 取极限） | L11 p59–p60（Ex 1.2.33） |
| （备选路线用）上确界存在定理 Thm 1.1.15 | L7 **p41**；$\sup$ 定义 p40 |

---

## 主证明（Route A：切格 + 归纳）

**Step 0｜切格。** 取整数 $n>C$（例如 $n=\lfloor C\rfloor+1$），把 $[0,1]$ 分成 $n$ 等份：
$$0=x_0<x_1<\cdots<x_n=1,\qquad x_k=\frac kn,\qquad h:=\frac1n<\frac1C .$$

**Step 1｜归纳：证明 $f\equiv0$ 于 $[0,x_k]$（对 $k=0,1,\dots,n$）。**

*基始* $k=0$：$[0,x_0]=\{0\}$，而 $f(0)=0$，成立。

*归纳步* 设 $f\equiv0$ 于 $[0,x_k]$，要证 $f\equiv0$ 于 $[0,x_{k+1}]$。只需在 $[x_k,x_{k+1}]$ 上证。

由 $f$ 连续知 $|f|$ 也连续（Thm 1.1.9(f)(g)，L5 p3–p4），故由 **EVT（Thm 1.2.4，L11 p11）**，$|f|$ 在紧区间 $[x_k,x_{k+1}]$ 上取到最大值：存在 $t\in[x_k,x_{k+1}]$ 使
$$m:=|f(t)|=\max_{[x_k,x_{k+1}]}|f| .$$

- **情形 1：$t=x_k$。** 则 $m=|f(x_k)|=0$（归纳假设）。
- **情形 2：$t>x_k$。** $f$ 在 $[x_k,t]\subset(0,1)$ 上（或 $x_k=0$ 时在 $[0,t]$ 上）连续、内部可导，由 **MVT（Thm 1.2.7，L11 p54）** 存在 $c\in(x_k,t)$ 使
$$f(t)-f(x_k)=f'(c)\,(t-x_k).$$
  用 $f(x_k)=0$、$|f(c)|\le m$、$t-x_k\le h$ 以及题设 $|f'|\le C|f|$：
$$m=|f(t)|=|f'(c)|\,(t-x_k)\le C\,|f(c)|\,h\le C\,h\,m .$$
  若 $m>0$，两边除以 $m$ 得 $1\le C h<1$，矛盾。故 $m=0$。

两种情形都得 $m=0$，即 $f\equiv0$ 于 $[x_k,x_{k+1}]$。连同 $[0,x_k]$ 得 $f\equiv0$ 于 $[0,x_{k+1}]$。归纳完成。

**Step 2｜收尾。** 取 $k=n$：$[0,x_n]=[0,1]$ 上 $f\equiv0$。$\blacksquare$

---

## 备选路线（Route B：零集的上确界 / 反证）

令
$$A:=\{x\in[0,1]:\ f\equiv0\text{ 于 }[0,x]\}.$$
则 $0\in A$（$f(0)=0$），且 $A$ 有上界 $1$，由**上确界存在定理（Thm 1.1.15，L7 p41）**，$x_0:=\sup A$ 存在。

**(i) $f\equiv0$ 于 $[0,x_0]$。** 若 $z<x_0$，由 $\sup$ 的定义存在 $x\in A$ 使 $x>z$，故 $f(z)=0$；再由 $f$ 连续得 $f(x_0)=\lim_{x\to x_0^-}f(x)=0$。

**(ii) 反设 $x_0<1$。** 取 $y\in(x_0,1]$ 使 $y-x_0<\dfrac1C$ —— 存在，例如取
$$y=x_0+\min\Big\{1-x_0,\ \frac1{2C}\Big\}.$$
仿 Step 1 的论证（此处 $|f|$ 在 $[x_0,y]$ 上由 EVT 取最大值 $m=|f(t)|$）：若 $t=x_0$ 则 $m=0$；若 $t>x_0$，由 MVT 于 $[x_0,t]$ 及 $f(x_0)=0$ 得
$$m\le C\,|f(c)|\,(t-x_0)\le C\,m\,(y-x_0)<m,$$
$m>0$ 时矛盾，故 $m=0$。总之 $f\equiv0$ 于 $[0,y]$，即 $y\in A$，于是 $\sup A\ge y>x_0$，与 $x_0=\sup A$ 矛盾。

故 $x_0=1$，即 $f\equiv0$ 于 $[0,1]$。$\blacksquare$

---

## 为什么不能在 $[0,1]$ 上直接来一次 MVT

直接对 $[0,1]$ 用 MVT 得
$$|f(1)|=|f(1)-f(0)|=|f'(c)|\le C|f(c)|\cdot 1,$$
右端仍含**未知量** $|f(c)|$，式子自我指涉（circular），什么也得不到。

**关键在于"把区间切短"**：MVT 给出的系数是 $C\cdot(\text{区间长})$。一旦区间长 $h<1/C$，系数 $Ch<1$，不等式就从"无用"变成"**收缩**"：
$$m\le (Ch)\,m,\quad Ch<1\ \Longrightarrow\ m=0 .$$
再把这种局部收缩沿区间逐格传递（Route A 的归纳 / Route B 的上确界），就传遍整个 $[0,1]$。这也是"题设要求 $C$ 是**常数**、且**必须 $f(0)=0$**"的原因。

---

## 四点注解

1. **$f(0)=0$ 不可去。** $f\equiv1$ 满足 $|f'|=0\le C|f|=C$，但 $f\not\equiv0$。所有"力气"都来自 $f(0)=0$ 这个起点。
2. **$C$ 必须有限且与 $x$ 无关。** 若只给 $|f'|\le C(x)|f|$ 而 $C$ 无界，命题失效：$f(x)=x$（$f(0)=0$）在 $|f'|=1\le C(x)\cdot x$ 下取 $C(x)=1/x\to\infty$，但 $f\not\equiv0$。
3. **结论其实更强。** 同样的论证在任何 $[0,\delta]$ 上逐字成立（只需多切几格），格长只影响"要切多少刀"，不影响结论。真正的机制是 **MVT 的系数与区间长度成正比**。
4. **连续性用在两处**：(a) EVT 要 $|f|$ 在**闭**区间连续——对最后一段 $[x_{n-1},1]$ 用到 $f$ 在 $x=1$ 的连续性（这个假设不能省）；(b) 归纳是"闭区间上的等式"，$x_k$ 处 $f(x_k)=0$ 由归纳假设直接给出，无需额外取极限。

---

## 与其他题的关系

- 与 **Q7**（$\lim f'=L\Rightarrow\lim f/x=L$）同一套路：都是"**先把 $M$ / 网格固定下来，再在固定的小区间上用 MVT**，最后把局部估计拼成整体结论"。
- 与 **Cor 1.2.8（L11 p56，$f'\equiv0\Rightarrow$ 常数）** 的关系：本证明**不需要**它——每一格直接证得 $f\equiv0$。若想用它收尾，也可在第 1 步证明 $[x_k,x_{k+1}]$ 上 $f'\equiv0$ 后再引 Cor 1.2.8 说该段为常数、由端点取值 0 得常数 0，但那样绕远。
