# Area and volume

> Theme: Integration · Applications of the definite integral

## Area between curves

If $f\ge g$ on $[a,b]$, the area enclosed by the curves $y=f(x)$ and $y=g(x)$ is

$$A=\int_a^b\big(f(x)-g(x)\big)\,dx.$$

The key is to match the integration variable with "top minus bottom": integrating in $x$ uses vertical strips (height $=f-g$); integrating in $y$ requires $x_{\text{right}}-x_{\text{left}}$.

![Area between curves](../assets/figs/area-between.svg)

Finding the intersection points to determine the limits is the first step. If the curves cross several times, integrate piecewise.

## Volumes by cross-sections

The general idea for volume: if the cross-sectional area $A(x)$ perpendicular to some axis is known, then

$$V=\int_a^b A(x)\,dx.$$

Slice the solid into thin slabs, each of volume $\approx A(x)\Delta x$, sum and take the limit.

**Disk method**: rotating $y=f(x)$ about the $x$-axis gives cross-sections that are disks of radius $f(x)$, $A(x)=\pi f(x)^2$, hence $V=\pi\int_a^b f(x)^2dx$.

**Washer method**: if the region lies between $y=g(x)$ and $y=f(x)$ ($f\ge g\ge0$) and rotates about the $x$-axis, the cross-section is an annulus, $A(x)=\pi\big(f(x)^2-g(x)^2\big)$.

![Washer method](../assets/figs/volume-washer.svg)

**Shell method**: rotating about the $y$-axis, take vertical shells of radius $x$, height $f(x)$, thickness $dx$, volume $2\pi x f(x)dx$, hence $V=2\pi\int_a^b x f(x)dx$.

## Choosing a method

Rule of thumb: if cross-sections perpendicular to the axis of rotation give simple shapes (disks/washers), use the disk/washer method; otherwise consider shells. Examples 2.2.2–2.2.8 in the lecture demonstrate these methods one by one, including the application of Cavalieri's principle (solids with equal cross-sectional areas at equal heights have equal volumes).

!!! note "Lecture reference"
    L20 §2.1–§2.2: area between curves (p3–25), disks/washers (p26–45), shells (p46–55). Homework: HW7:Q3/Q5 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW7:Q3

#### Question 3

R 由 $y = x^{2}$ 与 $y = 2 - x^{2}$ 围成。交点：$x^{2} = 2 - x^{2} \Longrightarrow x = \pm 1$，$y = 1$。

##### (a) 面积

$$A = \int_{-1}^{1}\big[(2-x^2) - x^2\big]dx = \int_{-1}^{1}(2-2x^2)dx = \Big[2x - \frac{2x^3}{3}\Big]_{-1}^{1} = \frac{8}{3}$$

##### (b) 绕 y 轴旋转的体积

**关键坑：R 关于 y 轴对称，区域横跨转轴。** 壳层公式 $\int 2\pi\cdot(\text{半径})\cdot(\text{高})\,dx$ 只对**位于轴一侧**的区域成立；跨轴区域两侧的竖条旋转后扫过**同一个环带**，直接写 $\int_{-1}^{1} 2\pi\mid x\mid (2 - 2x^{2})dx$ 会把体积算两遍（得 $2\pi$，错误）。

**做法一（圆盘法，对 y 积分，最稳）**：固定 $y \in [0, 2]$，水平截痕满足 $\mid x\mid \le \min(\sqrt{y}, \sqrt{2 - y})$，旋转出**实心圆盘**，半径 $r(y) = \min(\sqrt{y}, \sqrt{2 - y})$：

$$V = \pi\int_0^2 \min(y,\,2-y)\,dy = \pi\Big[\int_0^1 y\,dy + \int_1^2 (2-y)\,dy\Big] = \pi\Big[\frac12+\frac12\Big] = \pi$$

**做法二（壳层只用一侧）**：由对称性，整个 R 转出的立体 = 右半部分（$0 \le x \le 1$）转出的立体：

$$V = \int_0^1 2\pi x(2-2x^2)\,dx = 2\pi\Big[x^2-\frac{x^4}{2}\Big]_0^1 = \pi$$

（数值 $\pi \approx 3.1416$。）

**自查**：若直接对 $[-1, 1]$ 套壳层得 $2\pi$，就是“跨轴双侧重复计数”——同一个坑在 (c) 绕 $y = 1$ 时也会出现，那里我们用“只转上半”绕开了它。

##### (c) 绕 y = 1 旋转的体积

**注意：$y = 1$ 恰是 R 的对称轴，R 跨在这条轴的两侧**，不能直接套 washer 公式（那会要求 R 全在轴一侧）。

正确做法：R 关于 $y = 1$ 对称（$(x, y) \in R \Longleftrightarrow (x, 2 - y) \in R$）。旋转整个 R 时，点 (x,y) 与它的镜像 $(x, 2 - y)$ 到轴的距离相同 $\mid y - 1\mid$，转出同一个圆；所以**整个 R 转出的立体 = 上半部分 $R^{+} = \{(x, y) : 1 \le y \le 2 - x^{2}\}$ 转出的立体**。

对固定 $x \in [-1, 1]$，$R^{+}$ 是一段从 $y = 1$ 到 $y = 2 - x^{2}$ 的竖段，到轴的距离从 0 到 $1 - x^{2}$，绕轴转出**半径 $1 - x^{2}$ 的圆盘**：

$$V = \int_{-1}^{1}\pi(1-x^2)^2dx = \pi\Big[x - \frac{2x^3}{3} + \frac{x^5}{5}\Big]_{-1}^{1} = \pi\cdot\frac{16}{15} = \frac{16\pi}{15}$$

（数值 3.3510。）

**自查**：若硬套 washer，外半径与内半径都写成 $1 - x^{2}$，会得 0——那就是漏掉了“区域跨轴”这件事。

---

### HW7:Q5

#### Question 5

区域：$x^{2} + z^{2} \le a^{2}$ 与 $y^{2} + z^{2} \le a^{2}$ 的交（Steinmetz 立体）。**不是旋转体**，回到切片法（L20 p26–33）。

固定 $z \in [-a, a]$，两条件给出

$$\vert x \vert \le \sqrt{a^2-z^2},\qquad \vert y \vert \le \sqrt{a^2-z^2}$$

截面是边长 $2\sqrt{a^{2} - z^{2}}$ 的正方形，面积 $A(z) = 4(a^{2} - z^{2})$。于是

$$V = \int_{-a}^{a}4(a^2-z^2)dz = 4\Big[a^2z - \frac{z^3}{3}\Big]_{-a}^{a} = 4\cdot\frac{4a^3}{3} = \boxed{\frac{16a^3}{3}}$$

（这正是祖暅原理的用法：等高处截面积相等 $\Longrightarrow$ 体积相等，L20 p31。）

---
