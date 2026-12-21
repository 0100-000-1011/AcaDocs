# Area, partitions and Riemann sums

> Theme: Integration · Definition of the definite integral and integrability

## From area to the definite integral

The prototype of the definite integral is the area bounded by the curve $y=f(x)$ ($f\ge0$) and the $x$-axis on $[a,b]$. The method: chop the interval into pieces, approximate by rectangles, then take a limit.

## Partitions and Riemann sums

Give $[a,b]$ a **partition** $P:a=x_0<x_1<\cdots<x_n=b$; each subinterval has length $\Delta x_i=x_i-x_{i-1}$, and the **norm** of the partition is $\Vert P\Vert=\max_i\Delta x_i$ (the widest piece). Pick a **sample point** $x_i^*\in[x_{i-1},x_i]$ in each subinterval and form

$$R(P,f)=\sum_{i=1}^n f(x_i^*)\,\Delta x_i,$$

called a **Riemann sum** — a sum of "height $\times$ width" rectangle areas.

![Riemann sum](../assets/figs/riemann-sum.svg)

Intuition: the finer the partition ($\Vert P\Vert\to0$), the better the rectangles fit the true area, and the closer the Riemann sums approach some definite value.

## Definition of the definite integral

**Definition (Def 1.2.1, Ch.2)** $f$ is **integrable** on $[a,b]$ if there is a number $J$ such that: for every $\varepsilon>0$ there exists $\delta>0$ such that whenever a partition has norm $\Vert P\Vert<\delta$, **no matter how the sample points are chosen**, $\vert R(P,f)-J\vert<\varepsilon$. We then write

$$J=\int_a^b f(x)\,dx,$$

the **definite integral** of $f$ on $[a,b]$.

The two "arbitraries" are the heart of the definition: $\varepsilon$ is arbitrary (any accuracy demanded), and the sample points are arbitrary (one cannot rely on a lucky choice). "Converges for every choice of sample points" is the strict requirement of integrability; on the next page, [integrable and non-integrable functions](integrability.md), we meet functions that fail exactly here.

## A concrete computation

Example 2.1.1 in the lecture uses $\int_0^1x^2dx$: equal subintervals $x_i=i/n$, sample points $x_i^*=i/n$, Riemann sum $\sum(i/n)^2\cdot\frac1n=\frac{(n+1)(2n+1)}{6n^3}\to\frac13$. This agrees with the value $\int_0^1x^2dx=\frac13$ computed by the [FTC](ftc.md).

!!! note "Lecture reference"
    L15 §1.1: area as a limit of finite sums (p3–8), Riemann sums and partitions (p9–15), Def 1.2.1 (p16–17). Homework: HW5:Q3, HW6:Q2 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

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
