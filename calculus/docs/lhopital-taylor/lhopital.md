# 洛必达法则与不定式

> 主题：洛必达、无穷小与泰勒 · 洛必达法则与不定式

## 不定式与洛必达法则

当 $x\to a$ 时若 $f\to0$、$g\to0$，比值 $\frac{f(x)}{g(x)}$ 的极限不能直接用商的法则（分母趋于 0），称为 $0/0$ 型**不定式**。类似还有 $\infty/\infty$、$\infty\cdot0$、$\infty-\infty$、$1^\infty$、$0^0$、$\infty^0$。

**定理（Thm 2.4.2，L'Hôpital 0/0）** 若 $f,g\to0$（$x\to a$）、在 $a$ 附近可导且 $g'\ne0$，且 $\lim\frac{f'(x)}{g'(x)}=L$（有限或 $\pm\infty$），则

$$\lim_{x\to a}\frac{f(x)}{g(x)}=L.$$

**定理（Thm 2.4.3，$\infty /\infty$）** 把条件换成 $f,g\to\infty$，结论同样成立。还有 $x\to\pm\infty$、单侧版本。

## 为什么成立

证明用 [Cauchy 中值定理](../derivative/mvt.md)：在 $a$ 与 $x$ 之间，

$$\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(\xi)}{g'(\xi)}$$

（$f(a)=g(a)=0$），$x\to a$ 时 $\xi\to a$，故右端 $\to L$。$\infty/\infty$ 情形稍复杂（需先固定一个端点再取极限），但同样基于 Cauchy MVT。

## 重要的方法论提醒

洛必达法则**有严格前提**，滥用会出错。两个最典型的坑：

1. **必须先确认是不定式**才能用。若 $\frac{f}{g}\to\frac{\text{非零}}{0}$ 或 $\frac{\text{有限}}{\text{非零}}$，直接算，不要洛必达。
2. **"导数比的极限存在"是使用前提，不是结论**。如果 $\lim\frac{f'}{g'}$ 不存在（且非振荡有界情形），法则不适用——这不代表 $\lim\frac fg$ 不存在。例如 $\frac{x+\sin x}{x}$，$f'/g'=1+\cos x$ 振荡无极限，但原式 $\to1$（直接拆开即可）。

讲义与课程中关于"$\infty/\infty$ 情形能否用 $L=\lim f/g$ 反推"的辨析强调：把"存在性"当输入是循环论证。正确做法始终是先验证 $\lim f'/g'$ 存在，再得结论。

## 其他不定式的转化

- $\infty\cdot0$：写成 $\frac{f}{1/g}$ 化为 $0/0$ 或 $\infty/\infty$；
- $\infty-\infty$：通分或取倒数合并；
- $1^\infty,0^0,\infty^0$：取对数，$f^g=e^{g\ln f}$，转化为研究 $g\ln f$ 的极限（讲义 Ex 2.4.11、2.4.12）。

例如 $\lim_{x\to\infty}(1+\frac1x)^x$：取对数 $x\ln(1+\frac1x)\to1$，故极限 $=e$（与 [Thm 2.3.12](../transcendental/exponential.md) 一致）。

!!! note "讲义对应"
    L28 §4.1：Cauchy MVT（p3）、Thm 2.4.2（p16）、Thm 2.4.3（p34）、不定式幂（p62–64）。
