# Dirac δ 分布与筛选性质

> 主题：反常积分 · Fourier 变换与 δ 分布

## $\delta$ 不是函数

想把 $\delta(x)$ 当成一个普通函数是行不通的：若 $\delta(x)=0$（$x\neq0$）且 $\int_{\mathbb R}\delta=1$，那么它的支撑是单点集 $\{0\}$——零测集，Lebesgue 积分必为 $0$，与 $\int\delta=1$ 矛盾。所以 $\delta$ 不是"某个高瘦函数"，而是一个**广义函数**（distribution）：它通过"作用在函数上取什么值"来定义。

标准的定义方式是取一列**近似恒等核**（approximate identity）：取 $\rho\ge0$ 满足 $\int\rho=1$、$\operatorname{supp}\rho\subset[-1,1]$（三角形、抛物线、钟形都可以），令

$$\delta_\varepsilon(u)=\frac{1}{\varepsilon}\,\rho\!\left(\frac{u}{\varepsilon}\right),\qquad \int_{-\infty}^{\infty}\delta_\varepsilon(u)\,du=1 .$$

宽度 $\varepsilon$、高度 $1/\varepsilon$、面积恒为 $1$。$\varepsilon\to0$ 时"高度 $\to\infty$、宽度 $\to0$、面积不变"，这个极限对象就是 $\delta$。对适当的 $f$，定义

$$\int_{-\infty}^{\infty}f(y)\,\delta(x-y)\,dy:=\lim_{\varepsilon\to0}\int_{-\infty}^{\infty}f(y)\,\delta_\varepsilon(x-y)\,dy .$$

注意：这里的记号 $\int\cdots dy$ 是一个**配对**（$\delta$ 作用在 $f$ 上），不是逐点乘积的通常积分。

## 筛选性质（sifting property）

![尖峰扫过 f，读出 f(x)](../assets/figs/delta-sift.svg)

**命题** 设 $f$ 在 $x$ 处连续，则对任何对称（或至少单边满足 $\int\rho=1$）的核，

$$\int_{-\infty}^{\infty}f(y)\,\delta(x-y)\,dy=f(x).$$

**证明** 作代换 $y=x+\varepsilon s$：

$$\int_{-\infty}^{\infty}f(y)\,\delta_\varepsilon(x-y)\,dy=\int_{-\infty}^{\infty}f(x+\varepsilon s)\,\rho(-s)\,ds .$$

因为 $\rho$ 的支集在 $[-1,1]$ 内，$s$ 的积分区间是固定的有限区间；在其上 $|f(x+\varepsilon s)-f(x)|\le\omega_f(\varepsilon)\to0$（$f$ 在 $x$ 连续，$\omega_f$ 是连续模），故

$$\lim_{\varepsilon\to0}\int f(x+\varepsilon s)\rho(-s)\,ds=f(x)\int\rho(-s)\,ds=f(x)\cdot1 .\qquad\blacksquare$$

**直观**：$\delta_\varepsilon$ 是以 $x$ 为中心、总权重为 $1$ 的概率密度，所以积分就是 $f$ 在宽度 $\sim\varepsilon$ 的小窗口里的加权平均；连续函数的窗口平均收敛到中心点的值。**面积必须恰好为 $1$**：若面积为 $c$，结果就是 $c\,f(x)$。高度并不重要，所以图中"高 $1/\varepsilon$、宽 $\varepsilon$"的设计只是为了在变窄时保持面积。

**为什么条件在 $f$ 而不在 $x$**：证明里只用到"$f$ 在 $x$ 点连续"。极限的值与核 $\rho$ 无关（对连续 $f$，任何近似恒等都给同一答案）——这才使 $\delta$ 的定义自洽。下表说明边界在哪里：

| $f$ 在 $x$ 附近的情况 | 结果 |
|---|---|
| 连续 | $f(x)$，与核无关 |
| 有跳跃 $f(x^\pm)$ | 对称核给 $\frac{f(x^+)+f(x^-)}{2}$；单边核给 $f(x^+)$ 或 $f(x^-)$——依赖核，故不能记为 $f(x)$ |
| 只几乎处处有定义 | 无意义（点的函数值不被 $a.e.$ 类决定） |
| 增长太快 / 局部不可积 | 配对可能不存在 |

也就是说：在定义域内（连续函数，或更严格的测试函数 $C_c^\infty$）这个等式是**精确的恒等式**，不是近似；出了定义域记号就失去意义，而不是变成"有时成立的等式"。端点处会出现半权重：$\int_{-\infty}^{a}\delta(x-y)\,dy=\tfrac12$（$x=a$），因为对称尖峰的中心恰在积分区间的边界上，只拿到一半面积。

## 离散类比与形式代数

$\delta$ 之于连续指标，正如 Kronecker 符号 $\delta_{ij}$ 之于整数指标：

$$\sum_j f_j\,\delta_{ij}=f_i\quad\longleftrightarrow\quad\int f(y)\,\delta(x-y)\,dy=f(x).$$

所以 $\delta$ 是卷积的单位元：$f*\delta=f$；$f$ 乘 $\delta$ 时形式上可把 $f$ 换成 $f(x)$：

$$f(y)\,\delta(x-y)=f(x)\,\delta(x-y)\quad(\text{形式}),\qquad \delta(x-y)=\delta(y-x)\ (\text{偶}),\qquad \int\delta=1 .$$

带导数的版本靠一次分部积分（边界项因 $\delta$ 只在 $y=x$ 处有贡献而消失）：

$$\int_{-\infty}^{\infty}f(y)\,\delta'(x-y)\,dy=-f'(x).$$

这类"对 $\delta$ 求导、乘以光滑函数、作分部积分"的运算，正是 Fourier 变换与偏微分方程形式计算中反复出现的操作；只要 $f$ 属于测试函数类，它们都有严格意义。

## 与 Fourier 变换的关系

把反演公式的核写成 $y$ 的倍数，会看到

$$f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}\int_{-\infty}^{\infty}e^{-i\xi y}f(y)\,dy\,d\xi\ \ \xrightarrow{\text{形式}}\ \ \int f(y)\,\delta(x-y)\,dy ,$$

其中形式地写作 $\delta(x-y)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{i\xi(x-y)}\,d\xi$——这个积分本身不收敛，它的严格含义是近似恒等极限：

$$\frac{1}{2\pi}\int_{-R}^{R}e^{i\xi(x-y)}\,d\xi=\frac{\sin R(x-y)}{\pi(x-y)}\ \longrightarrow\ \delta(x-y)\qquad(R\to\infty),$$

即 [Fourier 变换](fourier-transform.md) 页里的 Dirichlet 核。对偶地，$F[\delta]=\int e^{-i\xi x}\delta(x)\,dx=1$，正是"卷积单位元 $\leftrightarrow$ 乘积 $1$"的对应。$R$ 必须先对称截断再令 $R\to\infty$，这与反常积分必须按 [定义](improper-def.md) 取极限、而不能随意对称截断是两件不同的事：前者是核的对称截断（收敛到 $\delta$），后者是积分值的对称截断（只给 [Cauchy 主值](improper-def.md)）。

!!! note "讲义对应"
    课堂补充内容，源自 L38 p16–24 的形式 Fourier 反演与 p14 关于对称截断的讨论；讲义正文未单独列出 $\delta$ 的定义与命题，本页按课堂讲法整理。无对应作业题。
