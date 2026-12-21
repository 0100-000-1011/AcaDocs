# 本主题答疑精选

> 主题：常微分方程 · 本主题答疑精选

本页按时间顺序收录学习过程中在本主题下提出过的问题与回答整理；每条末尾给出对应的知识点页面。
<a id="qa-lipschitz-where"></a>

## Q1. Lipschitz 在哪里？定义是什么、为什么重要？

**讲义位置：L50 §1.3 Theory of first order equations**
- p5：定义（**locally / globally Lipschitzian with respect to $y$**）
- p6：**Thm 3.1.1**（局部存在唯一性）
- p7：**Thm 3.1.2**（全局存在唯一性）
- p8–14：条件失效的反例——Ex 3.1.15（$y'=y^2$ 有限时爆破）、Ex 3.1.16（$y'=2\sqrt{|y|}$ 解不唯一）、Ex 3.1.17（Logistic，说明全局条件只是充分）

**网站位置**
- `ode/ode-theory`：第 1 节「存在唯一性：问题提得对不对」给出定义与两个定理，第 2 节「三个反例」逐个说明 Lipschitz 条件为何不能丢。
- `integration/uniform-continuity`：末节「与 Lipschitz、可导的关系」，讲它与一致连续的联系：Lipschitz ⇒ 一致连续（取 $\delta=\varepsilon/L$），反过来不成立（$\sqrt x$ 在 $[0,1]$ 上一致连续但不 Lipschitz）；$f'$ 有界 ⇒ Lipschitz ⇒ 一致连续。

**定义本身**：对 $y$ 局部 Lipschitz 指在 $(x_0,y_0)$ 附近存在常数 $L$ 与 $a,b>0$，使

$$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$$

对所有 $|x-x_0|<a,\ |y_i-y_0|<b$ 成立；全局则要求同一个 $L$ 在整个 $\Omega$ 上有效。$f_y$ 连续（$C^1$）⇒ 局部 Lipschitz，这是最常用的判别法。

**为什么重要**：Lipschitz 是“对 $y$ 的变化率有统一上界”。$y^2$ 在 $\mathbb R$ 上不全局 Lipschitz（$|y_1+y_2|$ 无界）→ 解可能在有限 $x$ 爆破；$2\sqrt{|y|}$ 在 $y=0$ 连局部 Lipschitz 都不满足 → IVP 有无穷多解。注意这里的 Lipschitz 是二元函数 $f(x,y)$ 对 $y$ 而言，和「一元函数 $f$ 在区间上 Lipschitz」是同一个不等式的两种场景。

> 相关知识点：[常微分方程 · 存在唯一性、反例与最速降线](ode-theory.md) · 提问日期 2026-12-20
