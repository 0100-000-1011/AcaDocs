# Derivative limits and MVT proof problems

> Theme: Derivatives and Differentials · Derivatives and rules

## Combined proof problems on derivatives and mean value theorems

This page collects the homework problems that combine **limits of derivatives, mean value theorems and auxiliary functions**. They mark the divide between "being able to compute" and "being able to prove" in this course. The core technique: construct a suitable auxiliary function and open a gap with Rolle / Lagrange / Cauchy MVT or with EVT/Fermat's theorem.

!!! example "HW4:Q7"
    (The original problem and full solution are in the "Examples and Exercises" block below; idea: rearrange the identity to be proved by constructing an auxiliary function $F$, check that its endpoint values agree, then use Rolle's theorem to find a point where the derivative is zero — which is the desired conclusion.)

!!! example "HW4:Q8"
    (Idea: for expressions involving parameters or integrals, first convert the integral into a function using the [FTC](../integration/ftc.md), then study its monotonicity or apply Lagrange's mean value theorem.)

!!! example "HW4:Q11"
    (Idea: apply Cauchy's mean value theorem repeatedly, or construct a "layered" auxiliary function, to pass information about higher derivatives to relations among function values.)

## Summary of general strategies

- **Prove that some point satisfies an identity** $\to$ construct an auxiliary function $F$ such that $F'=0$ is equivalent to the identity, then use Rolle;
- **Prove an inequality** $\to$ examine monotonicity of an auxiliary function, or apply Cauchy MVT to $f$ and $g$;
- **Deduce bounds on $f$ from bounds on $f'$** $\to$ Lagrange MVT: $f(b)-f(a)=f'(\xi)(b-a)$;
- **Higher-order information** $\to$ use Rolle repeatedly or Taylor's formula (see [Taylor's formula](../lhopital-taylor/taylor-lagrange.md)).

Complete derivations for each problem are expanded below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW4:Q7

#### HW4 Question 7 — 完整解答

**题目（Homework4.pdf, $Q7$）**

> Suppose $f:(1,+\infty)\to\mathbb R$ is differentiable and $\lim_{x\to+\infty}f'(x)=L\in\mathbb R$. Prove that  
> $\lim_{x\to+\infty}\frac{f(x)}{x}=L.$

**所用讲义工具**

| 工具                                          |   | 位置                               |
| ------------------------------------------- | - | -------------------------------- |
| 可导 $\Longrightarrow$ 连续（Thm 1.2.2）                          |   | L8 p19                           |
| **中值定理 MVT（Thm 1.2.7）**                     |   | **L11 p54**                      |
| $x\to+\infty$ 的 $\varepsilon$–$M$ 定义        |   | L6 **p3**                        |
| 极限四则运算对 $\lim_{x\to\infty}$ 同样成立（Ex 1.1.28） |   | L6 **p5**                        |
| 同型手法（差商换成 $f'(c_x)$ 再取极限）                   |   | **$L11$ p59–p60, Exercise 1.2.33** |

---

##### 证明

**第 1 步：把 $L$ 剥掉，化为常数 1 的情形。**  
令  
$g(x):=f(x)-Lx,\qquad x>1 .$  
$g$ 在 $(1,+\infty)$ 上可导且  
$g'(x)=f'(x)-L\ \xrightarrow[x\to+\infty]{}\ 0 .$  
又  
$\frac{f(x)}{x}=\frac{g(x)}{x}+L,$  
所以**只要证 $\lim_{x\to+\infty}\dfrac{g(x)}{x}=0$** 即可。

**第 2 步：用 $g'\to0$ 选“锚点” $M$，把 $g'$ 在整个 $(M,\infty)$ 上压住。**  
任给 $\varepsilon>0$。因为 $g'(t)\to0\ (t\to+\infty)$，按 $x\to+\infty$ 的 $\varepsilon$–$M$ 定义（L6 p3），存在 $M_0>1$，使得  
$t>M_0\ \Longrightarrow\ |g'(t)|<\frac\varepsilon2 .$  
固定 $M:=M_0$（这就是关键：**锚点一旦固定，后面所有 MVT 得到的点 $c$ 都强制落在 $M$ 的右侧**）。

**第 3 步：对 $g$ 在 $[M,x]$ 上用中值定理。**  
$g$ 在 $(1,\infty)$ 上可导 $\Longrightarrow$ $g$ 在 $(1,\infty)$ 上连续（Thm 1.2.2，L8 p19）。故对任意 $x>M$，$g$ 在 $[M,x]$ 上连续、在 $(M,x)$ 内可导，由 **MVT（Thm 1.2.7，L11 p54）** 存在 $c\in(M,x)$ 使  
$g(x)-g(M)=g'(c)\,(x-M).$  
因为 $c>M>M_0$，由第 2 步有 $|g'(c)|<\dfrac\varepsilon2$，于是  
$|g(x)-g(M)|\le \frac\varepsilon2\,(x-M)<\frac\varepsilon2\,x .$

**第 4 步：除以 $x$，收尾。**  
记 $C:=|g(M)|$（固定常数）。对任意 $x>\max\left\{M,\ \dfrac{2C}{\varepsilon}\right\}$，  
$\left|\frac{g(x)}{x}\right|\le\frac{|g(x)-g(M)|}{x}+\frac{|g(M)|}{x}<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .$  
故 $\displaystyle\lim_{x\to+\infty}\frac{g(x)}{x}=0$，从而  
$\lim_{x\to+\infty}\frac{f(x)}{x}=\lim_{x\to+\infty}\left(\frac{g(x)}{x}+L\right)=0+L=\boxed{L}. \qquad\blacksquare$

---

##### 为什么不直接照抄 Ex 1.2.33 的套路？

讲义 **L11 p60** 的证明写的是：取 $c_x\in(a,x)$ 使 $\dfrac{f(x)-f(a)}{x-a}=f'(c_x)$，然后

> Let $x$ decrease to $a$, then $c_x\to a^+$.

那里 $c_x\to a$ 之所以成立，靠的是**夹逼**：$a<c_x<x$ 且 $x\to a$，两端都跑到 $a$，中间的 $c_x$ 被夹住。

**换到 $x\to+\infty$ 就失效了**：$1<c_x<x$ 这个夹逼只能告诉你 $c_x>x$ 的左端自由，$x\to\infty$ **推不出** $c_x\to\infty$——$c_x$ 完全可以一直待在某个有界区间里。例如取 $f$ 满足 $f'(t)=L\ (t\ge2)$、而在 $[1,2)$ 上 $f'$ 乱来：则对 $x>2$，  
$\frac{f(x)-f(1)}{x-1}=L+\frac{K}{x-1}\quad (K=f(2)-f(1)-L),$  
$f'(c_x)=L+\dfrac{K}{x-1}\ne L$（只要 $K\ne0$），所以这些 $c_x$ **只能落在 $[1,2)$ 内**，绝不趋于无穷。

所以正确做法不是“让 $c_x$ 跑向无穷”，而是**先把锚点 $M$ 定死**，再在 $[M,x]$ 上用 MVT——这样 $c\in(M,x)$ 自动满足 $c>M$，$f'(c)$ 天然落在“$f'$ 已经靠近 $L$”的区域里，不需要任何关于 $c$ 如何随 $x$ 变化的断言。

---

##### 快速自检（两例）

| $f(x)$        | $f'(x)$                | $L$ | $f(x)/x$                       |
| ------------- | ---------------------- | --- | ------------------------------ |
| $\arctan x$   | $\dfrac1{1+x^2}\to0$   | 0   | $\dfrac{\arctan x}{x}\to0$ ✓   |
| $x+\arctan x$ | $1+\dfrac1{1+x^2}\to1$ | 1   | $1+\dfrac{\arctan x}{x}\to1$ ✓ |

---

##### 答题要点（阅卷关注的三处）

1. **辅助函数 $g=f-Lx$**——把“极限等于 $L$”变成“极限等于 0”，与讲义 MVT 证明里造 $h=f-g$ 是同一套辅助函数思路（L11 p55）。
2. **$M$ 必须先取定**，再对 $[M,x]$ 用 MVT；不能对 $[1,x]$ 用然后声称 $c_x\to\infty$。
3. 最后一步是**拆成两项分别估**：$\dfrac{|g(x)-g(M)|}{x}\le\varepsilon/2$（靠 MVT + $c>M$）与 $\dfrac{|g(M)|}{x}<\varepsilon/2$（靠 $x$ 足够大）。

### HW4:Q8

#### HW4 Question 8 — 完整解答

**题目（Homework4.pdf, $Q8$）**

> Let $f:[0,1]\to\mathbb R$ be continuous on $[0,1]$, differentiable on $(0,1)$, and satisfy $f(0)=0$. Suppose that for some constant $C>0$,

$$|f'(x)|\le C|f(x)|\qquad(0<x<1).$$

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

##### 主证明（Route A：切格 + 归纳）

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

##### 备选路线（Route B：零集的上确界 / 反证）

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

##### 为什么不能在 $[0,1]$ 上直接来一次 MVT

直接对 $[0,1]$ 用 MVT 得

$$|f(1)|=|f(1)-f(0)|=|f'(c)|\le C|f(c)|\cdot 1,$$

右端仍含**未知量** $|f(c)|$，式子自我指涉（circular），什么也得不到。

**关键在于"把区间切短"**：MVT 给出的系数是 $C\cdot(\text{区间长})$。一旦区间长 $h<1/C$，系数 $Ch<1$，不等式就从"无用"变成"**收缩**"：

$$m\le (Ch)\,m,\quad Ch<1\ \Longrightarrow\ m=0 .$$

再把这种局部收缩沿区间逐格传递（Route A 的归纳 / Route B 的上确界），就传遍整个 $[0,1]$。这也是"题设要求 $C$ 是**常数**、且**必须 $f(0)=0$**"的原因。

---

##### 四点注解

1. **$f(0)=0$ 不可去。** $f\equiv1$ 满足 $|f'|=0\le C|f|=C$，但 $f\not\equiv0$。所有"力气"都来自 $f(0)=0$ 这个起点。
2. **$C$ 必须有限且与 $x$ 无关。** 若只给 $|f'|\le C(x)|f|$ 而 $C$ 无界，命题失效：$f(x)=x$（$f(0)=0$）在 $|f'|=1\le C(x)\cdot x$ 下取 $C(x)=1/x\to\infty$，但 $f\not\equiv0$。
3. **结论其实更强。** 同样的论证在任何 $[0,\delta]$ 上逐字成立（只需多切几格），格长只影响"要切多少刀"，不影响结论。真正的机制是 **MVT 的系数与区间长度成正比**。
4. **连续性用在两处**：(a) EVT 要 $|f|$ 在**闭**区间连续——对最后一段 $[x_{n-1},1]$ 用到 $f$ 在 $x=1$ 的连续性（这个假设不能省）；(b) 归纳是"闭区间上的等式"，$x_k$ 处 $f(x_k)=0$ 由归纳假设直接给出，无需额外取极限。

---

##### 与其他题的关系

- 与 **Q7**（$\lim f'=L\Rightarrow\lim f/x=L$）同一套路：都是"**先把 $M$ / 网格固定下来，再在固定的小区间上用 MVT**，最后把局部估计拼成整体结论"。
- 与 **Cor 1.2.8（L11 p56，$f'\equiv0\Rightarrow$ 常数）** 的关系：本证明**不需要**它——每一格直接证得 $f\equiv0$。若想用它收尾，也可在第 1 步证明 $[x_k,x_{k+1}]$ 上 $f'\equiv0$ 后再引 Cor 1.2.8 说该段为常数、由端点取值 0 得常数 0，但那样绕远。

### HW4:Q11

#### HW4 Question 11 — 完整解答

**题目（Homework4.pdf, $Q11$，Extra Exercise）**

> Let $f$ be differentiable on an open interval containing $[a,b]$, where $a<b$, and suppose $f'(a)=f'(b)$.
> Prove that there exists $c\in(a,b)$ such that

$$f'(c)=\frac{f(c)-f(a)}{c-a}.$$

**这是 Flett 中值定理（Flett's Mean Value Theorem, 1958）**——$f'(a)=f'(b)$ 的中值定理版本。

**几何含义**：右端是割线 $P(a,f(a))\to Q(c,f(c))$ 的斜率，等式说曲线在 $c$ 处的**切线经过点 $(a,f(a))$**。

**所用讲义工具**

| 工具 | 位置 |
|---|---|
| 中值定理 MVT（Thm 1.2.7） | L11 **p54** |
| 罗尔定理（Thm 1.2.6） | L11 **p42** |
| 最值定理 EVT（Thm 1.2.4） | L11 p11 |
| 费马引理（Thm 1.2.5） | L11 p26 |
| 介值定理 IVT（Thm 1.1.11） | L5 p26 |
| 可导 $\Longrightarrow$ 连续（Thm 1.2.2 模式）与商的连续性 | L8 p19 / L5 p3–p4 |

**不需要达布定理**（讲义未收录，见"未覆盖清单"）。

---

##### Step 0｜先化简：把 $f'(a)=f'(b)$ 变成 $0$

注意目标等式两边在"给 $f$ 加一个仿射函数"下**同时平移相同的量**：

$$\text{若 } g=f-\alpha x-\beta,\quad\text{则 } g'(c)=f'(c)-\alpha,\qquad \frac{g(c)-g(a)}{c-a}=\frac{f(c)-f(a)}{c-a}-\alpha .$$

所以取

$$g(x):=f(x)-f(a)-f'(a)\,(x-a),$$

则 $g(a)=0$，$g'(x)=f'(x)-f'(a)$，于是

$$g'(a)=0,\qquad g'(b)=f'(b)-f'(a)=0 .$$

且"对 $f$ 的结论"与"对 $g$ 的结论"**等价**。故以下 WLOG 设

$$g(a)=0,\qquad g'(a)=g'(b)=0,\qquad\text{目标：}\ \exists c\in(a,b),\ g'(c)=\frac{g(c)}{c-a}. \tag{\star}$$

##### Step 1｜关键辅助函数：割线斜率

对 $x\in(a,b]$ 令

$$F(x):=\frac{g(x)-g(a)}{x-a}=\frac{g(x)}{x-a},\qquad F(a):=0 .$$

- **连续性**：$x>a$ 时由商的连续性（L5 p3–p4）得；在 $x=a$ 处，

$$\lim_{x\to a^+}\frac{g(x)-g(a)}{x-a}=g'(a)=0=F(a),$$

  正是导数的定义。
- **可导性**：$(a,b)$ 上 $F$ 可导（$g$ 可导、分母非零），且

$$F'(x)=\frac{g'(x)(x-a)-g(x)}{(x-a)^2}.$$

- **核心等价**：

$$F'(c)=0\iff g'(c)\,(c-a)=g(c)\iff g'(c)=\frac{g(c)-g(a)}{c-a},$$

  即 $F'(c)=0$ **恰好就是** $(\star)$。

所以问题化为：**证明 $F$ 在 $(a,b)$ 内有临界点。**

> 直接对 $F$ 用 Rolle 需要 $F(a)=F(b)$，而这通常不成立（$F(a)=f'(a)$，$F(b)=\dfrac{f(b)-f(a)}{b-a}$ 是一般位置的数），因此必须用第二个条件 $g'(b)=0$ 做反证——这就是下面 Step 3 的作用。

##### Step 2｜情形一：$F(b)=0$

此时 $F(a)=F(b)=0$，$F$ 在 $[a,b]$ 连续、$(a,b)$ 可导，由 **Rolle（Thm 1.2.6，L11 p42）** 存在 $c\in(a,b)$ 使 $F'(c)=0$，即 $(\star)$ 成立。$\blacksquare$

##### Step 3｜情形二：$F(b)\neq 0$

**反设 $F'(x)\neq 0$ 对一切 $x\in(a,b)$。**

**(3.1) $F$ 在 $(a,b)$ 上严格单调。**
先证单射：若 $a<u<v<b$ 且 $F(u)=F(v)$，对 $F$ 在 $[u,v]$ 用 Rolle 得某点 $F'=0$，矛盾；故 $F$ 单射。连续 + 单射 $\Longrightarrow$ 严格单调（标准论证用 **IVT**，Thm 1.1.11，L5 p26：若 $F(s)<F(t)$，对 $s<z<t$ 必有 $F(s)<F(z)<F(t)$，否则与单射矛盾）。

**(3.2) 于是 $F'$ 在整个 $(a,b)$ 上恒号。**
单调 $\Longrightarrow$ $F'\ge0$ 或 $F'\le0$ 于 $(a,b)$（差商定号）；结合 $F'\neq0$ 得

$$F'>0\ \text{处处}\quad\text{或}\quad F'<0\ \text{处处}.$$

**(3.3) 若 $F'>0$ 处处。**
则对每个 $x\in(a,b)$，

$$F'(x)>0\iff g'(x)(x-a)>g(x)\iff g'(x)>F(x). \tag{1}$$

由 $F$ 在 $b$ 连续（Step 1），$F(x)\to F(b)>0$。取 $\delta:=\dfrac{F(b)}2>0$，则存在 $\eta\in(a,b)$ 使

$$x\in(\eta,b)\Longrightarrow F(x)>\delta\ \overset{(1)}{\Longrightarrow}\ g'(x)>\delta . \tag{2}$$

现在对 $x\in(\eta,b)$ 在 $[x,b]$ 上用 **MVT（Thm 1.2.7，L11 p54）**：存在 $\xi\in(x,b)\subset(\eta,b)$ 使

$$\frac{g(b)-g(x)}{b-x}=g'(\xi)\ \overset{(2)}{>}\ \delta .$$

但 $g'(b)=0$ 意味着

$$\lim_{x\to b^-}\frac{g(b)-g(x)}{b-x}=g'(b)=0,$$

故当 $x$ 充分接近 $b$ 时该比值 $<\delta/2$，与 $>\delta$ 矛盾。

**(3.4) 若 $F'<0$ 处处。**
完全对称：$F(x)\to F(b)<0$，取 $\delta:=-F(b)/2>0$，得 $x$ 接近 $b$ 时

$$g'(x)<F(x)<-\delta,$$

再由 MVT 于 $[x,b]$ 得 $\dfrac{g(b)-g(x)}{b-x}=g'(\xi)<-\delta$，而它趋于 $g'(b)=0$，同样矛盾。

故反设不成立：**存在 $c\in(a,b)$ 使 $F'(c)=0$**，即 $(\star)$ 成立。$\blacksquare$

##### Step 4｜回到 $f$

由 Step 0 的等价性，该 $c$ 满足

$$f'(c)=\frac{f(c)-f(a)}{c-a}. \qquad\blacksquare$$

---

##### 数值验证（与图同一例）

取 $f(x)=x^3-3x^2+x$ 在 $[0,2]$ 上：$f'(x)=3x^2-6x+1$，故 $f'(0)=1=f'(2)$ ✓。
$g(x)=x^3-3x^2$，$F(x)=g(x)/x=x^2-3x$，$F'(x)=2x-3=0\Rightarrow c=\tfrac32$。代回：

$$f\!\left(\tfrac32\right)=-\frac{15}{8},\quad f'(x)\big|_{x=3/2}=\frac{27}{4}-9+1=-\frac54,\quad \frac{f(3/2)-f(0)}{3/2-0}=\frac{-15/8}{3/2}=-\frac54\ \checkmark$$

##### 三点备注

1. **"从 $b$ 出发"的版本也成立**：对 $x\mapsto a+b-x$ 做镜像（令 $\tilde f(x)=-f(a+b-x)$，则 $\tilde f'(a)=\tilde f'(b)$），Flett 定理给出 $\exists d\in(a,b)$ 使

$$f'(d)=\frac{f(d)-f(b)}{d-b}.$$

   所以"从 $a$"和"从 $b$"两个版本是同一件事的两面。
2. **别指望"Rolle + 权重"**：若考虑 $g(x)w(x)$，为让 Rolle 可用需 $w(b)=0$，则 Rolle 方程变成 $g'(c)=-g(c)w'(c)/w(c)$；要它等于 $g(c)/(c-a)$ 就必须 $w(x)(x-a)=$ 常数，与 $w(b)=0$ 冲突——**任何这种权重方案都只能退化成普通 MVT**。结论必须靠 $g'(b)=0$ 的极限论证。
3. **$f$ 在 $a,b$ 处的可导性**（题设"在包含 $[a,b]$ 的开区间上可导"）在两处被用到：Step 0 里 $f'(a)$ 的**双边**导数存在；Step 3 里 $g'(b)=0$ 与 $F$ 在 $b$ 的连续性。
