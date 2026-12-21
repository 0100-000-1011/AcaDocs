# 分部积分法

> 主题：积分学基础 · 积分方法

## 分部积分法

分部积分是乘积求导法则的逆用：$(uv)'=u'v+uv'$，移项积分得

$$\int u\,dv=uv-\int v\,du,\qquad\text{即}\qquad \int_a^b u\,v'\,dx=[uv]_a^b-\int_a^b u'v\,dx.$$

口诀"反对幂指三"（按此顺序选 $u$：反三角、对数、幂、指数、三角——越靠前越适合当 $u$，因为求导会简化它）。

## 典型用法

**第一类：多项式 $\times$ 三角/指数**。令 $u$ 为多项式（求导降次），如 $\int x e^x dx=xe^x-\int e^xdx=xe^x-e^x+C$。

**第二类：对数、反三角**。令 $u=\ln x$ 或 $\arctan x$（求导变有理函数），如 $\int\ln x\,dx=x\ln x-x+C$。

**第三类：循环型**——积分两次后回到自身。讲义 Example 2.5.1（L32）的 $\int e^{ax}\sin bx\,dx$：分部两次得到原积分的方程，解出

$$\int e^{ax}\sin bx\,dx=\frac{e^{ax}(a\sin bx-b\cos bx)}{a^2+b^2}+C.$$

## 降阶公式

对 $I_n=\int x^n e^x dx$ 或 $\int\sin^n x\,dx$ 等，分部可导出**降阶公式** $I_n=$（含 $I_{n-1}$ 或 $I_{n-2}$ 的表达式），反复用降到 $I_0$。讲义 L19 p27 和 L32 的 $I_n=\int_0^{\pi/2}\sin^nx\,dx$ 都是例子（后者见 [基本公式表与 Wallis](../integral-tech/basic-formulas.md)）。

## Fourier 系数例子

讲义 Example 2.1.35 用分部计算 $x^2$、$x^3$ 的 Fourier 系数 $\int_{-\pi}^{\pi}x^k\cos nx\,dx$ 等：多项式求导有限次后归零，分部让计算终止。

!!! note "讲义对应"
    L19 §1.6：分部公式（p20–21）、例（p23–28）、降阶（p27）、Fourier 系数（p32–33）；L32 Ex 2.5.1（p10–15）。作业见下方 HW7:Q6/Q11。

## 例题与习题

### HW7:Q6

#### Question 6

设 $f \in C^{1}[a, b]$，$M = \mid f(a)\mid + \mid f(b)\mid + \int_{a}^{b}\mid f'(x)\mid dx$。

##### (a) 两个估计

**余弦**：分部积分（L19 p31），取 $u = f$、$dv = \cos \lambda x dx \Longrightarrow v = \sin \lambda x/\lambda$：

$$\int_a^b f(x)\cos\lambda x\,dx = \Big[\frac{f(x)\sin\lambda x}{\lambda}\Big]_a^b - \frac1\lambda\int_a^b f'(x)\sin\lambda x\,dx$$

取绝对值，用 $\mid \sin\mid \le 1$ 与 $\mid \int g\mid \le \int \mid g\mid$（L17 p8）：

$$\Big \vert\int_a^b f\cos\lambda x\,dx\Big \vert \le \frac{\vert f(a)\vert+\vert f(b)\vert}{\lambda} + \frac1\lambda\int_a^b \vert f'(x)\vert dx = \frac{M}{\lambda}$$

**正弦**：同样分部，取 $dv = \sin \lambda x dx \Longrightarrow v = -\cos \lambda x/\lambda$：

$$\int_a^b f(x)\sin\lambda x\,dx = \Big[-\frac{f(x)\cos\lambda x}{\lambda}\Big]_a^b + \frac1\lambda\int_a^b f'(x)\cos\lambda x\,dx$$

$$\Big \vert\int_a^b f\sin\lambda x\,dx\Big \vert \le \frac{\vert f(a)\vert+\vert f(b)\vert}{\lambda} + \frac1\lambda\int_a^b \vert f'(x)\vert dx = \frac{M}{\lambda}$$

##### (b) 取极限

由 (a)，两个积分都被 $M/\lambda$ 夹在中间：

$$0 \le \Big \vert\int_a^b f\cos\lambda x\,dx\Big \vert \le \frac{M}{\lambda}\to 0\quad(\lambda\to+\infty)$$

由夹逼定理，两个极限都是 0。∎

---

### HW7:Q11

#### Question 11（Extra）

设 $f \in C^{1}[0, \pi]$，$f(0) = f(\pi) = 0$。证明 $\int_{0}^\pi f^{2} \le \int_{0}^\pi (f')^{2}$。

**关键构造**：考虑

$$0 \le \int_0^{\pi}\big(f'(x) - f(x)\cot x\big)^2dx = \int (f')^2 - 2\int ff'\cot x + \int f^2\cot^2x$$

**先说明可积性**：在 $x \to 0^{+}$ 时 $f(x)/x \to f'(0)$、$x \cot x \to 1$，故 $f(x)\cot x \to f'(0)$ 有界；$x \to \pi^{-}$ 同理（$f(x)/(\pi - x) \to f'(\pi)$）。所以被积函数在两端连续延拓，积分有限。

**中间项分部积分**（$u = f^{2}$，$d(\cot x) = -\csc^{2}x dx$）：

$$\int_0^{\pi}ff'\cot x\,dx = \frac12\int_0^{\pi}(f^2)'\cot x\,dx = \frac12\Big(\big[f^2\cot x\big]_0^{\pi} + \int_0^{\pi}f^2\csc^2x\,dx\Big)$$

边界项为 0（$f(0) = f(\pi) = 0$，而 $f^{2}\cot x$ 有界）。所以

$$\int_0^{\pi}ff'\cot x\,dx = \frac12\int_0^{\pi}f^2\csc^2x\,dx$$

代回并用 $\csc^{2}x - \cot^{2}x = 1$：

$$\int\big(f'-f\cot x\big)^2 = \int (f')^2 - \int f^2\csc^2x + \int f^2\cot^2x = \int (f')^2 - \int f^2 \ge 0$$

$$\boxed{\int_0^{\pi}f^2\,dx \le \int_0^{\pi}(f')^2dx}$$

**取等条件**：等号 $\Longleftrightarrow \int (f'-f \cot x)^{2} = 0 \Longleftrightarrow f'(x) = f(x)\cot x$（连续性保证被积函数恒为 0）。等价于

$$\Big(\frac{f}{\sin x}\Big)' = \frac{f'\sin x - f\cos x}{\sin^2x} = \frac{f'-f\cot x}{\sin x} = 0 \text{ 于 } (0,\pi)$$

故 $f/\sin x \equiv C$，即 **$f(x) = C \sin x$**。直接验证：$\int C^{2}\sin^{2} = C^{2}\pi/2 = \int C^{2}\cos^{2}$，确实取等。

**结论**：不等式成立，取等当且仅当 $f(x) = C \sin x$（$C \in \mathbb{R}$）。∎

（这是 Wirtinger 不等式的 $n = 1$ 情形。）

##### 另解：代换 f = g·sin x（更顺眼，等价于上面的配方）

令 $g = f/\sin x$（端点补定义 $g(0) = f'(0)$、$g(\pi) = -f'(\pi)$；$f \in C^{1}$ 保证 g 在 $[0, \pi]$ 连续）。则 $f' = g' \sin + g \cos$，且

$$f' - f\cot x = g'\sin x$$

（所以两个方法是同一个恒等式。）直接算：

$$\int_0^\pi (f')^2 = \int (g'\sin + g\cos)^2 = \int (g')^2\sin^2 + 2\int gg'\sin\cos + \int g^2\cos^2$$

中间项分部积分（$2gg' = (g^{2})'$，边界 $g^{2}\sin\cdot \cos \to 0$）：

$$2\int_0^\pi gg'\sin\cos\,dx = -\int_0^\pi g^2\cos 2x\,dx$$

代回，用 $\cos^{2} - \cos 2x = \sin^{2}$：

$$\int_0^\pi (f')^2 = \int_0^\pi \sin^2x\,(g')^2\,dx + \int_0^\pi f^2\,dx \;\ge\; \int_0^\pi f^2\,dx$$

取等 $\Longleftrightarrow g' \equiv 0 \Longleftrightarrow f = C \sin x$。∎

##### 为什么纯正的 Cauchy–Schwarz 拿不到最优常数

由 $\int_{0}^\pi f' = 0$ 可写 $f(x) = \int_{0}^\pi K(x, t)f'(t)dt$，$K = 1 - x/\pi$（$t \le x$）、$- x/\pi$（$t > x$）。逐点用 C–S：$f(x)^{2} \le (x(\pi - x)/\pi)\cdot \int f'^{2}$，积分得 $\int f^{2} \le (\pi^{2}/6)\int f'^{2} \approx 1.64\cdot \int f'^{2}$——真命题但不是要证的。朴素版 $f(x)^{2} \le x\int_{0}^{x}(f')^{2}$ 更差（$\pi^{2}/2$）。C–S 的取等条件（$f'$ 与核成比例）与 sin x 不匹配，原理上压不到常数 1；必须用上面的配平/代换（即"证柯西的手法"本身，L17 p13–14）。

---

