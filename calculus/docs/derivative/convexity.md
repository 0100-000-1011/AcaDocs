# 凸性、凹凸与拐点

> 主题：导数与微分 · 导数的应用

## 凸函数：弦在图像之上

**定义** 称 $f$ 在区间上是**凸的**（convex，或"下凸"），若对任意 $x_1,x_2$ 和 $t\in[0,1]$，

$$f\big(tx_1+(1-t)x_2\big)\le t f(x_1)+(1-t)f(x_2).$$

几何上：连接两点的弦总在图像**上方或之上**。若不等号严格（$x_1\ne x_2$、$t\in(0,1)$），称**严格凸**。反向不等式定义**凹函数**（concave，上凸）。

![凸与凹](../assets/figs/convexity.svg)

## 凸性的判别

**命题（Prop 1.2.11）** 若 $f''\ge0$ 则 $f$ 凸；若 $f''>0$（几乎处处）则严格凸。反之 $f''\le0$ 给出凹。

**另一刻画（Exercise 1.2.41/1.2.42）** 可导 $f$ 凸当且仅当 $f'$ 单调不减；严格凸当且仅当 $f'$ 严格递增。这从"斜率沿曲线递增"的角度理解凸性，常比定义更好用。

**二阶判别法（Prop 1.2.12）** 若 $f'(c)=0$ 且 $f''(c)>0$，则 $c$ 是极小值——这正是凸函数在导数为零处必取最小值的体现。

## Hermite–Hadamard 不等式

凸函数有一个 lovely 的积分不等式：若 $f$ 在 $[a,b]$ 凸，则

$$f\!\left(\frac{a+b}{2}\right)\le\frac1{b-a}\int_a^b f(x)\,dx\le\frac{f(a)+f(b)}2.$$

中点函数值 $\le$ 平均值 $\le$ 端点平均值。它把凸性、积分、Jensen 不等式串在一起，是作业 HW6:Q7 的主题。

## 拐点

凸性改变的点称**拐点**（inflection point）。若 $f''$ 在 $c$ 两侧变号，则 $c$ 是拐点（如 $x^3$ 在 0）。注意 $f''(c)=0$ 只是候选，需确认为变号（见 [函数作图](curve-sketching.md)）。

!!! note "讲义对应"
    L12 §2.6.3：凸性定义与几何（p23–25）、Prop 1.2.11（p31）、三点斜率刻画（p39–44）、Prop 1.2.12（p57）；L13 §2.6.4 拐点（p3）。作业见下方 HW6:Q7。

## 例题与习题

### HW6:Q7

##### Question 7（附加）— Hermite–Hadamard 不等式

**(a) 左半：** 对 $x \in [a, b]$，由凸性（x 与 $a+b - x$ 的中点是 $(a+b)/2$）：

$$f\Big(\frac{a+b}{2}\Big) \le \frac{f(x)+f(a+b-x)}{2}$$

两边在 [a,b] 积分（$\int f(a+b - x)dx = \int f(x)dx$）：

$$f\Big(\frac{a+b}{2}\Big) \le \frac{1}{b-a}\int_a^b f$$

**右半：** $x = ((b - x)a + (x - a)b)/(b - a)$，由凸性：

$$f(x) \le \frac{b-x}{b-a}f(a) + \frac{x-a}{b-a}f(b)$$

积分：$\int_{a}^{b}(b - x)dx = \int_{a}^{b}(x - a)dx = (b - a)^{2}/2$，故

$$\int_a^b f \le (b-a)\cdot\frac{f(a)+f(b)}{2} \;\Rightarrow\; \frac{1}{b-a}\int_a^b f \le \frac{f(a)+f(b)}{2}$$

**(b) 严格性与取等：**

- **严格凸 $\Longrightarrow$ 严格不等式。** 左：令 $g(x) = [f(x)+f(a+b - x)]/2 - f((a+b)/2) \ge 0$ 连续，且严格凸时 $g(x) > 0$ 对一切 $x \ne (a+b)/2$ 成立；g 在某点 $> 0 \Longrightarrow$ 在一个小区间上 $> 0 \Longrightarrow \int g > 0$，故左不等式严格。右：严格凸时 $x \in (a, b)$ 内不等式 $f(x) < ((b - x)f(a)+(x - a)f(b))/(b - a)$ 严格（严格凸函数在弦内部严格低于弦），(a,b) 上严格正值连续 $\Longrightarrow$ 积分严格。
- **仿射函数取等。** $f(x) = ux+v$ 时三个量全相等：

$$f\Big(\frac{a+b}{2}\Big) = \frac{u(a+b)}{2}+v,\quad \frac{1}{b-a}\int_a^b f = \frac{u(a+b)}{2}+v,\quad \frac{f(a)+f(b)}{2} = \frac{u(a+b)}{2}+v$$

故两个不等式均取等。

> 注：此不等式即 **Hermite–Hadamard 不等式**——中点函数值 $\le$ 平均值 $\le$ 端点平均，是凸性与积分结合的经典结果。

