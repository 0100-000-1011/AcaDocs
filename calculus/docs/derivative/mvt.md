# Rolle、Lagrange 与 Cauchy 中值定理

> 主题：导数与微分 · 中值定理

## 中值定理三兄弟

中值定理把"导数的局部信息"与"函数值的整体变化"联系起来，是微积分理论的核心。

**Rolle 定理（Thm 1.2.6）** 若 $f$ 在 $[a,b]$ 连续、$(a,b)$ 可导、且 $f(a)=f(b)$，则存在 $\xi\in(a,b)$ 使 $f'(\xi)=0$。

几何上：两端等高的光滑曲线，中间必有一点切线水平。证明用 EVT：$f$ 在区间上取到最大最小；若两者相等则 $f$ 为常数（处处导数为 0）；否则某个最值在内部取得，由 Fermat 定理该点导数为 0。

![中值定理](../assets/figs/mvt.svg)

**Lagrange 中值定理（Thm 1.2.7）** 若 $f$ 在 $[a,b]$ 连续、$(a,b)$ 可导，则存在 $\xi\in(a,b)$ 使

$$f(b)-f(a)=f'(\xi)(b-a).$$

即"整段平均变化率 $\frac{f(b)-f(a)}{b-a}$ 等于某点的瞬时变化率"。证明是 Rolle 的巧妙应用：构造 $F(x)=f(x)-\frac{f(b)-f(a)}{b-a}(x-a)$，则 $F(a)=F(b)=0$，Rolle 给出 $F'(\xi)=0$，即结论。

**推论（Cor 1.2.8）** 若 $f'\equiv0$ 在区间上恒成立，则 $f$ 为常数。这是对 Lagrange 定理的直接应用，也是"由导数还原函数"唯一性的基础。

## Cauchy 中值定理

**定理（Thm 2.4.1）** 若 $f,g$ 在 $[a,b]$ 连续、$(a,b)$ 可导，且 $g'(x)\ne0$，则存在 $\xi\in(a,b)$ 使

$$\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(\xi)}{g'(\xi)}.$$

取 $g(x)=x$ 就退回 Lagrange。Cauchy 定理是 [洛必达法则](../lhopital-taylor/lhopital.md) 和 [泰勒 Lagrange 余项](../lhopital-taylor/taylor-lagrange.md) 的直接依据。证明同样用构造辅助函数 + Rolle：$F(x)=[f(b)-f(a)]g(x)-[g(b)-g(a)]f(x)$。

## 应用举例

讲义 Ex 1.2.29、1.2.31 用中值定理判断方程根的个数：$x^{100}=x+1$ 恰一根、$\sin x=x^2$ 恰两根。套路是"假设有两个根 $\to$ Rolle 给出中间导数为 0 $\to$ 但导数零点数不够 $\to$ 矛盾"。

!!! note "讲义对应"
    L11 §2.5：Rolle（p42）、Lagrange（p54）、Cor 1.2.8（p56）；L28 §4.1.1：Cauchy MVT Thm 2.4.1（p3）。
