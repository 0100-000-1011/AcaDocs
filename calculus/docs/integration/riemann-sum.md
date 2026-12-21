# 面积、分割与 Riemann 和

> 主题：积分学基础 · 定积分的定义与可积性

## 从面积到定积分

定积分的原型是求曲线 $y=f(x)$（$f\ge0$）与 $x$ 轴在 $[a,b]$ 上围成的面积。做法：把区间切碎，用矩形近似，再取极限。

## 分割与 Riemann 和

把 $[a,b]$ 作**分割** $P:a=x_0<x_1<\cdots<x_n=b$，每个小区间长度 $\Delta x_i=x_i-x_{i-1}$，分割的**范数** $\Vert P\Vert=\max_i\Delta x_i$（最宽的一块）。在每个小区间里取一个**样点** $x_i^*\in[x_{i-1},x_i]$，作和

$$R(P,f)=\sum_{i=1}^n f(x_i^*)\,\Delta x_i,$$

称为 **Riemann 和**——它就是一堆"高 $\times$ 宽"的矩形面积之和。

![Riemann 和](../assets/figs/riemann-sum.svg)

直觉：分割越细（$\Vert P\Vert\to0$），矩形越贴合真实面积，Riemann 和越接近某个确定值。

## 定积分定义

**定义（Def 1.2.1，Ch.2）** 称 $f$ 在 $[a,b]$ 上**可积**，若存在数 $J$ 使得：对任意 $\varepsilon>0$，存在 $\delta>0$，只要分割的范数 $\Vert P\Vert<\delta$，则**无论样点怎么选**，都有 $\vert R(P,f)-J\vert<\varepsilon$。此时记

$$J=\int_a^b f(x)\,dx,$$

称为 $f$ 在 $[a,b]$ 上的**定积分**。

两个"任意"是定义的要害：$\varepsilon$ 任意（要任意精度），样点任意选（不能靠挑样点碰运气）。"样点任意选仍收敛"正是可积性的严格要求，后面 [可积与不可积](integrability.md) 会看到有些函数因这一点而不可积。

## 一个具体计算

讲义 Example 2.1.1 用 $\int_0^1x^2dx$ 演示：取等分 $x_i=i/n$、样点 $x_i^*=i/n$，Riemann 和 $\sum(i/n)^2\cdot\frac1n=\frac{(n+1)(2n+1)}{6n^3}\to\frac13$。这与 [FTC](ftc.md) 算出的 $\int_0^1x^2dx=\frac13$ 一致。

!!! note "讲义对应"
    L15 §1.1：面积有限和逼近（p3–8）、Riemann 和与分割（p9–15）、Def 1.2.1（p16–17）。作业见下方 HW5:Q3、HW6:Q2。

## 例题与习题

### HW5:Q3

##### Question 3　分割 $x_k = k^{2}/n^{2}$ 与 $\int_{0}^{1}\sqrt{x}$

**(a)** $\Delta x_k = x_k - x_{k - 1} = (2k - 1)/n^{2}$，随 k 递增，故

$$P_n=\max_k\Delta x_k=\frac{2n-1}{n^2}$$

取样本点 $c_k = x_k$（右端点，合法）：

$$R_n=\sum_{k=1}^{n}\sqrt{x_k}\,\Delta x_k=\sum_{k=1}^n \frac{k}{n}\cdot\frac{2k-1}{n^2}=\frac{1}{n^3}\sum_{k=1}^n(2k^2-k)=\frac{1}{n^3}\left(\frac{2n(n+1)(2n+1)}{6}-\frac{n(n+1)}{2}\right)=\frac{(n+1)(4n-1)}{6n^2}$$

（自检：$n = 1$ 时 $R_{1} = 1 ✓$。）由平方和/求和公式：

$$\lim_{n\to\infty}R_n=\lim_{n\to\infty}\frac{4n^2+3n-1}{6n^2}=\frac{2}{3}$$

**(b)** **为什么极限 = 积分**：$\sqrt{x}$ 在 [0,1] 连续 $\Longrightarrow$ 由 Lemma 2.1.7（L16 p42）一致连续 $\Longrightarrow$ 由 Thm 2.1.8（L16 p47）**Riemann 可积**。由定积分定义（Def 1.2.1，L15 p16–19）：可积意味着**任意**样本点选取下，只要 $\Vert P\Vert \to 0$ 就有 Riemann 和 $\to \int_{0}^{1}\sqrt{x}$。我们的 P_n 满足 $\Vert P_n\Vert = (2n - 1)/n^{2} \to 0$，$c_k = x_k$ 是合法选点，故

$$\int_0^1\sqrt{x}\,dx=\lim_{n\to\infty}R_n=\boxed{\frac23}$$

（全程没有用 FTC——只用了"连续 $\Longrightarrow$ 可积"和定义。）

---

### HW6:Q2

##### Question 2 — 黎曼和极限（L15/L16 框架）

**(a)** 提出 1/n：

$$\frac{k}{n^2+k^2} = \frac1n\cdot\frac{k/n}{1+(k/n)^2} \longrightarrow \int_0^1 \frac{x}{1+x^2}dx = \frac{\ln 2}{2}$$

**(b)** 提出 1/n（分子分母各除 $n^{2}$）：

$$\frac{n}{(n+k)(2n+k)} = \frac1n\cdot\frac{1}{(1+k/n)(2+k/n)} \longrightarrow \int_0^1 \frac{dx}{(1+x)(2+x)}$$

部分分式：$\frac{1}{(1+x)(2+x)} = \frac{1}{1+x} - \frac{1}{2+x}$，故

$$= \ln\frac{1+x}{2+x}\Big \vert_0^1 = \ln\frac23 - \ln\frac12 = \ln\frac{4}{3}$$

**(c)** 步长 $h = \pi/(2n)$，点 $(k - \tfrac{1}{2})h$ 恰是 $[0, \pi/2]$ 上 n 等分的**中点**。

$$\frac1n\sum_{k=1}^n \cos^2\frac{(k-\frac12)\pi}{2n} = \frac{2}{\pi}\cdot h\sum_{k=1}^n \cos^2(\text{中点}) \longrightarrow \frac{2}{\pi}\int_0^{\pi/2}\cos^2 x\,dx = \frac{2}{\pi}\cdot\frac{\pi}{4} = \frac12$$

数值验证：该和对 $n = 10, 100, 1000, 10000$ 全部恰等于 0.5（$\cos^{2}x = (1+\cos 2x)/2$，中点和对 cos 2x 项精确为零）。

