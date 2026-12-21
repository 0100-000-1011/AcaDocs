# 泰勒公式与 Peano 余项

> 主题：洛必达、无穷小与泰勒 · 泰勒公式

## 泰勒公式的想法

很多函数在定点 $a$ 附近可以用多项式很好地近似。目标：找系数 $a_k$ 使

$$f(x)=a_0+a_1(x-a)+a_2(x-a)^2+\cdots+a_n(x-a)^n+o\big((x-a)^n\big).$$

多项式好算、好求导、好积分，用它代替复杂函数是分析学的核心技术。

## 系数唯一性

讲义用一系列 progressively 严谨的讨论确定系数：

- Ex 2.4.22 说明：若只要求展开式成立（右边 $o((x-a)^n)$），**不要求 $f$ 光滑**，系数可以是任意的（如 $x^\alpha D(x)$，$\alpha>n$ 的 Dirichlet 型函数，展开式以全零系数成立但函数极不连续）。
- Ex 2.4.23：若 $n\ge1$ 且展开成立，则 $a_0=\lim f$；若 $f$ 连续则 $a_1=f'(a)$。
- Ex 2.4.25：反例 $x^{5/2}\sin(1/x^2)$ 在 $0$ 处展开到 $n=2$ 成立（全零系数），但 $f''(0)$ 不存在。

**定理（Ex 2.4.26）** 若 $f$ 在 $a$ 处有 $n$ 阶导数且展开式成立，则

$$a_k=\frac{f^{(k)}(a)}{k!}.$$

证明用洛必达 $k$ 次或归纳。这就是泰勒系数的来源。

## Peano 余项定理

**定理（Thm 2.4.4，Maclaurin–Peano）** 若 $f$ 在 $a=0$ 处有 $n$ 阶导数，则

$$f(x)=\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k+o(x^n).$$

（在一般点 $a$ 的版本是 Thm 2.4.5。）

证明对余项 $R(x)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k$ 反复用洛必达 $n-1$ 次，证 $\frac{R(x)}{x^n}\to0$。若 $f^{(n+1)}(0)$ 存在，余项还可升级为 $O(x^{n+1})$。

## 常用 Peano 展开

$$\begin{aligned}
e^x&=1+x+\frac{x^2}{2}+\frac{x^3}{6}+o(x^3),\\
\sin x&=x-\frac{x^3}{6}+o(x^3),\qquad \cos x=1-\frac{x^2}{2}+\frac{x^4}{24}+o(x^4),\\
\ln(1+x)&=x-\frac{x^2}{2}+\frac{x^3}{3}+o(x^3),\\
(1+x)^\alpha&=1+\alpha x+\frac{\alpha(\alpha-1)}{2}x^2+o(x^2).
\end{aligned}$$

最后一式涵盖 $\sqrt{1+x}$、$\frac1{\sqrt{1+x}}$ 等（讲义给出 $\alpha=\pm\frac12,\pm\frac13$ 的具体展开）。

![泰勒多项式逐阶逼近](../assets/figs/taylor-approx.svg)

这些展开是 [求极限](taylor-applications.md) 的主力工具。

!!! note "讲义对应"
    L30 §4.3：动机与系数唯一性（p3–26）、Thm 2.4.4（p28）、Peano 展开（p35–39）、Thm 2.4.5（p40）。作业见下方 HW8:Q8、HW9:Q1/Q2/Q7/Q8/Q9。
