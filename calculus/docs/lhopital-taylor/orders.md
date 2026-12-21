# 无穷小与阶（大 O / 小 o）

> 主题：洛必达、无穷小与泰勒 · 无穷小与阶（大 O / 小 o）

## 增长的阶：谁更快

在 $x\to\infty$ 时，不同函数增长速度天差地别。讲义 Ex 2.4.14 的比较给出一条清晰的**层级**：

$$\ln x\ \prec\ x^\alpha\ (\alpha>0)\ \prec\ e^{bx}\ (b>0).$$

即对数最慢、幂居中、指数最快。形式化地，$f\prec g$（$f$ 比 $g$ 低阶）意味着 $\lim\frac{f}{g}=0$。

![增长阶](../assets/figs/growth-hierarchy.svg)

更精细：$x^\alpha\sin x$ 与 $x^\alpha$ 同阶但不趋于确定倍数（振荡）；$(\ln x)\sin x$ 比 $x^\varepsilon$ 低阶。判断增长阶用 $\ln$ 或洛必达：$\lim\frac{\ln f}{\ln x}$ 给出"幂次"。

## O 与 o 的运算

讲义 §4.2 把 [大 O 与小 o](../derivative/bigO-littleo.md) 系统化：

- $f=O(g)$、$f=o(g)$ 定义如前；
- **加减**：$O(x^m)\pm O(x^n)=O(x^{\min(m,n)})$；
- **乘法**：$O(x^m)\cdot O(x^n)=O(x^{m+n})$，$o$ 类似；
- **替换规则**（Ex 2.4.21）：若 $g\sim f$（即 $g=f+o(f)$），则在加减中可替换，但**在作为参数（如 $\sin g$ vs $\sin f$ 的高阶项）时需谨慎**。

一个标准结论（Ex 2.4.15）：若 $\lim_{x\to0}\frac{f(x)}{x^n}=a$，则 $f(x)=ax^n+o(x^n)$。这是把"极限值"翻译成"渐近展开"的桥梁。

## 两个经典的危险拆分

讲义 Question 2.4.31 列出两类常见错误，值得铭刻：

1. **在差中随意替换**：$\sin x-\tan x$ 若各自只取一阶 $\sin x\sim x$、$\tan x\sim x$，得 $x-x=0$，丢了真相。正确做法：取到足够高阶，$\sin x=x-\frac{x^3}{6}+o(x^3)$，$\tan x=x+\frac{x^3}{3}+o(x^3)$，差为 $-\frac{x^3}{2}+o(x^3)$。原则是"相减时阶要取到第一个不相等的项"。
2. **对渐近式求导**：由 $f=o(x)$ 不能推出 $f'=o(1)$（见 [大 O 与小 o](../derivative/bigO-littleo.md) 的 $x^2\sin(1/x)$ 反例）。

## 一个阶计算的范本

讲义 ∗Ex 2.4.4 计算

$$\int_0^{\sin x}\sqrt{\tan t}\,dt-\int_0^{\tan x}\sqrt{\sin t}\,dt$$

的阶：通过变量替换与展开可化为 $\frac1{\sqrt2}\int_{\sin x}^{\tan x}\frac{dt}{\sqrt t}+\cdots$，主项来自两上限之差 $\tan x-\sin x\sim\frac{x^3}{2}$，积分核在 $x$ 附近 $\sim\sqrt x$，故整体 $\sim x^{7/2}$，极限 $-\frac37$。这是"阶的计算"的集大成例子。

!!! note "讲义对应"
    L29 §4.2：增长阶（p3–10）、$Def O/o$（p6–14）、Ex 2.4.15（p15）、运算律（p24–35）、Question 2.4.31（p36–38）、∗Ex 2.4.4（p47–63）。
