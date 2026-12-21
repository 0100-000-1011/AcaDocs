# 级数的定义与正项级数判别

> 主题：反常积分 · 无穷级数

## 无穷级数的定义

把无穷多个数相加，严格含义是**部分和数列的极限**：

$$\sum_{k=1}^{\infty}a_k=s\quad\Longleftrightarrow\quad s_n=\sum_{k=1}^{n}a_k\ \text{收敛于}\ s .$$

若部分和数列发散，则级数发散（这包括 $s_n\to\pm\infty$ 以及像 $\sum(-1)^{k-1}$ 那样振荡的情形）。因此极限一章的全部工具——[Cauchy 准则](improper-def.md)、[单调收敛定理](mct.md)、夹逼——都直接适用于级数。级数与反常积分的关系由下面的积分判别法给出，这也是把两者放在同一主题的原因。

**必要条件（第 $n$ 项判别）** 若 $\sum a_k$ 收敛则 $a_k\to0$（因 $a_k=s_k-s_{k-1}\to s-s=0$）；逆命题不成立：$\sum 1/k$ 发散而 $1/k\to0$。所以 $a_k\not\to0$ 可直接判发散。

**几何级数** $\sum_{k=0}^\infty ar^k$：$|r|<1$ 时收敛到 $\dfrac{a}{1-r}$，$|r|\ge1$ 时发散（$|r|\ge1$ 时通项不趋于 0）。它是比较判别的基本参照物。

## 非负项级数的判别

以下设 $a_k\ge0$，此时部分和 $s_n$ 单调递增，"收敛 $\iff s_n$ 有界"（[MCT](mct.md)）。所以只需比较。

**积分判别法** 若 $f$ 在 $[1,\infty)$ 非负递减，则 $\sum_{k=1}^\infty f(k)$ 与 $\int_1^\infty f(x)\,dx$ 同收敛同发散。理由：$f(k)\ge\int_k^{k+1}f\ge f(k+1)$，把部分和与积分夹住。

**$p$ 级数**：$\sum\frac1{k^p}$ 收敛 $\iff p>1$（对应 $\int_1^\infty x^{-p}dx$，见 [p 积分](improper-def.md)）。这是所有比较的基准。

![p 级数](../assets/figs/series-ptest.svg)

**比较判别**：$0\le a_k\le b_k$，$\sum b_k$ 收敛 $\Rightarrow\sum a_k$ 收敛（等价地，$\sum a_k$ 发散 $\Rightarrow\sum b_k$ 发散）。

**极限比较判别**：若 $a_k,b_k>0$ 且 $a_k/b_k\to L\in(0,\infty)$，则同收敛同发散；$L=0$ 时 $\sum b_k$ 收敛 $\Rightarrow\sum a_k$ 收敛；$L=\infty$ 时 $\sum b_k$ 发散 $\Rightarrow\sum a_k$ 发散。这来自比较判别的 $\varepsilon$ 版本，判 $a_k$ 的"阶"。

**比值判别（d'Alembert）**：$\lim\left|\dfrac{a_{k+1}}{a_k}\right|=\rho<1$ 收敛，$\rho>1$ 发散，$\rho=1$ 失效。
**根值判别（Cauchy）**：$\lim\sqrt[k]{|a_k|}=\rho$ 同理。两者都由与几何级数比较得来；$\rho=1$ 时（如 $\sum 1/k$ 与 $\sum1/k^2$）必须回到比较或积分判别。比值/根值判别对含阶乘、$n$ 次幂的项最有效，对有理式通常失效。

!!! note "讲义对应"
    本页对应 §7.1–§7.3 的"正项级数"部分。注意 L43–L45 三个文件目前是 OneDrive 云占位（PDF 主体未落地），无法逐页核对；本页按 Thomas §10.1–§10.4 的通用内容与 L46 讲义的编号体系编写，L43–45 落地后需回来补页码。HW12:Q10（Cauchy 乘积）属 L46，见[级数判别法](series-tests.md)。
