# Newton 法

> 主题：导数与微分 · 导数的应用

## Newton 法：求方程根的迭代

Newton 法（牛顿切线法）是求 $f(x)=0$ 近似根的经典算法。思路：从猜测 $x_0$ 出发，在当前点作切线，用切线与 $x$ 轴的交点作为下一个猜测。

切线方程 $y=f(x_n)+f'(x_n)(x-x_n)$，令 $y=0$ 解出交点：

$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.$$

![Newton 迭代](../assets/figs/newton.svg)

## 收敛性

若 $f$ 光滑、$f'(x^*)\ne0$、初值 $x_0$ 足够靠近真根 $x^*$，则迭代二次收敛：

$$\vert x_{n+1}-x^*\vert\le C\vert x_n-x^*\vert^2.$$

即每迭代一次，有效位数大约翻倍。讲义 Example 2.4.36（L31）给出精确形式：若 $\vert f''\vert\le2b$、$\vert f'\vert\ge a>0$ 在根附近，则 $\vert x_{n+1}-x^*\vert\le\frac{b}{2a}\vert x_n-x^*\vert^2$，从而 $x_n$ 满足 $u_n\le C_0e^{-\alpha\cdot2^n}$（指数里的 $2^n$ 体现二次收敛）。

## 迭代的局限性

Newton 法不保证总是收敛，讲义给两类反例：

- **对 $e^x$**（无实根）：迭代会发散到 $-\infty$ 或 erratic 行为；
- **对 $\sqrt{\vert x\vert}$ 型**：在 $x=0$ 附近 $f'$ 无穷，迭代可能振荡，在两点间来回跳。

失败通常源于：初值离根太远、$f'$ 在迭代路径上接近零（切线近乎水平，交点跑很远）、或函数不满足光滑性假设。

## 用单调收敛定理保证收敛

另一种严谨路线（讲义 L41）是用单调收敛定理（MCT）：证明序列 $\{x_n\}$ 单调有界，从而收敛，再对递推式取极限得 $\lim x_n=\sqrt a$。例如求 $\sqrt2$ 的 Newton 迭代 $x_{n+1}=\frac12(x_n+\frac2{x_n})$，可证 $x_n\ge\sqrt2$ 且从 $n=1$ 起递减，故收敛到 $\sqrt2$。详见 [单调收敛定理](../improper/mct.md)。

!!! note "讲义对应"
    L13 §2.7：Newton 迭代（p31）、Example 1.2.47 反例（p36–40）；L31 Ex 2.4.36 二次收敛（p36–41）；L41 Ex 2.6.20（p29–33）。作业见下方 HW9:Q10。

## 例题与习题

### HW9:Q10

##### Q10（Extra）：Newton 迭代 $x_{n+1} = \frac12\big(x_n + \frac a{x_n}\big)$

###### (a) 良定义性与收敛到 $\sqrt a$

**良定义**：$x_0 > 0$；若 $x_n > 0$ 则 $x_{n+1} = \frac12(x_n + \frac a{x_n}) > 0$。归纳得一切 $x_n \in (0,\infty)$，除法永远合法。

**下界**（AM–GM，对每个 $n\ge0$）：

$$x_{n+1} = \frac12\Big(x_n + \frac a{x_n}\Big) \ge \sqrt{x_n\cdot\frac a{x_n}} = \sqrt a$$

**单调**：对 $n \ge 1$，$x_n \ge \sqrt a$ $\Longrightarrow$ $\frac a{x_n} \le x_n$ $\Longrightarrow$ $x_{n+1} = \frac{x_n + a/x_n}{2} \le x_n$。

故 $\{x_n\}_{n\ge1}$ 递减有下界 $\sqrt a$ $\Longrightarrow$ 收敛到某 $\ell \ge \sqrt a$。迭代式取极限（右边连续）：$\ell = \frac12(\ell + \frac a\ell)$ $\Longrightarrow$ $\ell^2 = a$ $\Longrightarrow$

$$\boxed{\lim x_n = \sqrt a}$$

###### (b) 显式公式

令 $y_n = \dfrac{x_n - \sqrt a}{x_n + \sqrt a}$。直接计算：

$$x_{n+1} - \sqrt a = \frac{x_n^2 - 2\sqrt a\,x_n + a}{2x_n} = \frac{(x_n - \sqrt a)^2}{2x_n},\qquad x_{n+1} + \sqrt a = \frac{(x_n + \sqrt a)^2}{2x_n}$$

相除：

$$y_{n+1} = \Big(\frac{x_n - \sqrt a}{x_n + \sqrt a}\Big)^2 = y_n^2 \quad\Longrightarrow\quad y_n = y_0^{\,2^n}$$

解出 $x_n$：由 $y_n = \frac{x_n - \sqrt a}{x_n + \sqrt a}$ 反解 $x_n = \sqrt a\,\frac{1+y_n}{1-y_n}$：

$$\boxed{x_n = \sqrt a\cdot\frac{1 + y_0^{2^n}}{1 - y_0^{2^n}}},\qquad y_0 = \frac{x_0 - \sqrt a}{x_0 + \sqrt a}\in(-1,1)$$

由于 $\vert y_0\vert < 1$，$y_0^{2^n}\to0$ **二阶指数速度**，$x_n\to\sqrt a$——(a) 的收敛性在这里是免费的副产品，而且精度是"位数翻倍"式的。（数值复核：三组随机 $(a,x_0)$ 迭代 10 步与公式完全一致 ✓。顺带：$x_n = \sqrt a\coth\big(2^n\,\operatorname{artanh}\frac{\sqrt a}{x_0}\big)$ 的等价形式，来自 $\coth$ 倍角公式。）

---

