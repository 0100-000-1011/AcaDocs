# 第二中值公式与无理函数

> 主题：积分技术 · 其他技巧

## 单调函数与可积性

讲义 L37 先补两个基础结论，为第二中值公式铺路：

**Ex 2.5.15** 单调函数在 $[a,b]$ 上可积。证明用 Darboux 准则：对等距分割，$S(P)-s(P)=\frac{b-a}{n}\sum_{k=1}^n[f(x_k)-f(x_{k-1})]=\frac{b-a}{n}(f(b)-f(a))\to0$（裂项相消）。注意单调函数可有可数多个间断点，[Thm 2.1.8](../integration/integrability.md) 的"有限间断点"不覆盖它，这条是必要的补充。

**Ex 2.5.16** $f$ 可积、$g$ 单调 $\Rightarrow fg$ 可积。

## Bonnet 公式（第二中值的一种形式）

**Ex 2.5.17** 设 $f$ 可积、$g\ge0$ 单调：

- (a) $g$ 递减：$\displaystyle\int_a^b fg=g(a)\int_a^\xi f$（存在 $\xi\in[a,b]$）；
- (b) $g$ 递增：$\displaystyle\int_a^b fg=g(b)\int_\xi^b f$。

**证明思路**：令 $F(x)=\int_a^x f$，用分部/Abel 变换

$$\int_a^b f\,g=g(b)F(b)+\int_a^b F\,d(-g),$$

（$g$ 递减时 $d(-g)\ge0$ 是正质量）。因为 $F$ 连续，其最小值 $m$、最大值 $M$ 满足 $m\,g(a)\le\int fg\le M\,g(a)$（权重和为 $g(a)$），由 IVT 存在 $\xi$ 使 $\int fg=g(a)F(\xi)=g(a)\int_a^\xi f$。

直观上：递减的 $g$ 像"渐暗的调光器"，公式说总效果等价于用满亮度 $g(a)$ 只照前一段 $[a,\xi]$。

## 第二中值公式（一般形式）

**Ex 2.5.18** 若 $g$ 单调（不必非负），则存在 $\xi\in[a,b]$ 使

$$\int_a^b fg=g(a)\int_a^\xi f+g(b)\int_\xi^b f.$$

证明把 $g$ 减去 $g(b)$ 或 $g(a)$ 化为 Bonnet 情形。

## 无理函数的代换

L37 后半给出两类特殊代换：

- **Type 2**：对 $\sqrt[n]{\frac{ax+b}{cx+b}}$ 型，令 $t=\sqrt[n]{\frac{ax+b}{cx+d}}$，化为有理函数（Ex 2.5.13）；
- **Type 3（Euler 代换）**：对 $\sqrt{ax^2+bx+c}$，令 $\sqrt{ax^2+bx+c}=\sqrt a\,x\pm t$（$a>0$）或 $=xt\pm\sqrt c$（$c>0$），可有理化。

这些是处理含根式积分的最后一类技巧，与第二中值公式一起收尾"积分技术"主题。

!!! note "讲义对应"
    L37 §5.3.5：Ex 2.5.15/2.5.16（p3–8）、Bonnet Ex 2.5.17（p9–19）、第二中值 Ex 2.5.18（p20–25）、Type 2（p27–35）、Euler 代换（p36–38）。作业见下方 HW11:Q8。

## 例题与习题

### HW11:Q8

##### Q8

分部积分，对 $B>x$：

$$\int_x^B\frac{\sin t}{t^p}dt=\Big[-\frac{\cos t}{t^p}\Big]_x^B-p\int_x^B\frac{\cos t}{t^{p+1}}dt=\frac{\cos x}{x^p}-\frac{\cos B}{B^p}-p\int_x^B\frac{\cos t}{t^{p+1}}dt.$$

$B\to\infty$ 时 $\frac{\cos B}{B^p}\to0$，且 $\int_x^\infty\frac{\cos t}{t^{p+1}}dt$ 绝对收敛，故

$$R_p(x)=\frac{\cos x}{x^p}-p\int_x^\infty\frac{\cos t}{t^{p+1}}dt.$$

对余项用 **Bonnet 第二中值定理**（Ex 2.5.17，L37 p9）：$g(t)=t^{-p-1}$ 正递减，故存在 $\xi\in[x,B]$ 使

$$\int_x^B\frac{\cos t}{t^{p+1}}dt=g(x)\int_x^\xi\cos t\,dt=\frac{\sin\xi-\sin x}{x^{p+1}},$$

从而 $\Big|\int_x^B\frac{\cos t}{t^{p+1}}dt\Big|\le\frac{2}{x^{p+1}}$，令 $B\to\infty$ 仍成立。于是

$$\boxed{\Big|R_p(x)-\frac{\cos x}{x^p}\Big|\le p\cdot\frac{2}{x^{p+1}}=\frac{2p}{x^{p+1}}}.$$

---

