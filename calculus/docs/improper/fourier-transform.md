# Fourier 变换与形式反演

> 主题：反常积分 · Fourier 变换与 δ 分布

## 为什么反常积分里会出现 Fourier 变换

讲义 L38 §6.1.1 的 ∗ 小节（p16–24）从应用侧给出动机：科学与工程中要算的两类积分

$$F[f](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}f(x)\,dx,\qquad F^{-1}[g](x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}g(\xi)\,d\xi,$$

都是**无界区间上的反常积分**，分别称为 $f$ 的 Fourier 变换与 $g$ 的 Fourier 逆变换。所以本课程在反常积分这一章引入它：只有当 $\int_{-\infty}^\infty|e^{-i\xi x}f(x)|dx=\int|f|$ 收敛（或按 [Cauchy 主值](improper-def.md) 有定义）时，这个记号才有意义。

**约定**：这一小节的全部计算都是*形式*（formal）的——默认所有出现的 Fourier 变换都收敛，并且允许在积分号下求导、交换积分次序。严格化属于偏微分方程的后续课程；这里只建立"变换把微分方程变成代数方程"的操作流程。

## 基本性质

由 [分部积分法](../integration/by-parts.md)，若 $y(\pm\infty)=0$：

$$F[y'](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}y'(x)\,dx=\Big[e^{-i\xi x}y(x)\Big]_{-\infty}^{\infty}+i\xi\int_{-\infty}^{\infty}e^{-i\xi x}y(x)\,dx=i\xi\,F[y](\xi),$$

边界项因 $y$ 在无穷远趋于 $0$ 而消失。再来一次：$F[y'']=(i\xi)^2F[y]=-\xi^2F[y]$。这条"求导 $\leftrightarrow$ 乘 $i\xi$"的对应是 Fourier 方法的核心。

另外（可由定义直接验证）：线性；$F[f*g]=F[f]\cdot F[g]$，其中卷积 $(f*g)(x)=\int f(y)g(x-y)\,dy$——卷积中的单位元正是 [Dirac $\delta$](delta-distribution.md)：$f*\delta=f$。

## 形式解题：常系数方程与热传导方程

**(a) $-y''+y=f(x)$，$y(\pm\infty)=0$**（讲义 p18–21）。记 $\hat y=F[y]$、$\hat f=F[f]$，两边作变换：

$$-\big(-\xi^2\hat y\big)+\hat y=\hat f\ \Longrightarrow\ \hat y=\frac{\hat f(\xi)}{1+\xi^2}\ \Longrightarrow\ y(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{e^{ix\xi}\hat f(\xi)}{1+\xi^2}\,d\xi .$$

一个二阶微分方程，被变换成 $\xi$ 的**代数**方程，解出 $\hat y$ 再逆变换。因子 $1/(1+\xi^2)$ 起的就是 Green 函数（卷积核）的作用。

**(b) $u_t-u_{xx}=f(t,x)$，$u(0,x)=\varphi(x)$，$|x|\to\infty$ 时衰减**（p22–24）。对 $x$ 作变换得

$$\frac{d}{dt}\hat u+\xi^2\hat u=\hat f(t,\xi),\qquad \hat u(0,\xi)=\hat\varphi(\xi).$$

这是 $\xi$ 视为参数的一阶线性方程，乘积分因子 $e^{\xi^2t}$ 得 $e^{\xi^2t}\hat u=\hat\varphi+\int_0^t e^{\xi^2s}\hat f(s,\xi)ds$，于是

$$\hat u(t,\xi)=e^{-\xi^2t}\hat\varphi(\xi)+\int_0^t e^{-(t-s)\xi^2}\hat f(s,\xi)\,ds,$$

再对 $\xi$ 作逆变换即得 $u(t,x)$。注意这里**每一步都在处理反常积分**：$e^{-\xi^2t}\hat\varphi$ 要在全 $\xi$ 轴上积分，$t\downarrow0$ 时 $e^{-\xi^2t}$ 变窄变高但积分为常数——这正是 [$\delta$ 分布的近似恒等](delta-distribution.md) 的同一现象。

## Ex 2.6.1(b)：用一个复积分同时处理 cos 与 sin

L38 p5–6 的解法是欧拉公式 $e^{i\theta}=\cos\theta+i\sin\theta$（形式背景，L46 才正式引入，见[基本积分公式表](../integral-tech/basic-formulas.md)）的直接应用：把 $\int_0^b e^{-ax}\cos kx\,dx$ 与 $\int_0^b e^{-ax}\sin kx\,dx$ 合成一个复积分

$$\int_0^b e^{-(a+ki)x}\,dx=\left[\frac{e^{-(a+ki)x}}{-(a+ki)}\right]_0^b=\frac{1-e^{-(a+ki)b}}{a+ki}.$$

因为 $|e^{-(a+ki)b}|=e^{-ab}\to0$（$a>0$），上限项消失，极限为 $\dfrac{1}{a+ki}=\dfrac{a-ki}{a^2+k^2}$。取实部与虚部：

$$\int_0^\infty e^{-ax}\cos kx\,dx=\frac{a}{a^2+k^2},\qquad \int_0^\infty e^{-ax}\sin kx\,dx=\frac{k}{a^2+k^2}.$$

这与先用分部积分做第二次还原（$I=\frac{1}{k}-\frac{a^2}{k^2}I$）得到的结果一致，但一步到位；关键是 $|e^{-(a+ki)b}|$ 只由实部 $-ab$ 控制，振荡的虚部不影响衰减。

## $F$ 与 $F^{-1}$ 是互逆的吗

记号上写作互逆，严格说"$F^{-1}[F[f]]=f$"是**反演定理**（要求 $f$ 足够光滑、可积且 $\hat f$ 绝对可积），并不是把两个公式代进去就能算出来的恒等式。在形式计算中把它当作恒真使用；一旦进入需要"从 $\hat f$ 还原 $f$"的证明（例如上面的热方程解），真正用到的其实是反演公式的核：

$$\frac{1}{2\pi}\int_{-R}^{R}e^{i\xi(x-y)}\,d\xi=\frac{\sin R(x-y)}{\pi(x-y)}\ \longrightarrow\ \delta(x-y),$$

即"Fourier 积分在 $y=x$ 处收成一个面积为 1 的尖峰"。把它代回去就回到 $f(x)=\int f(y)\delta(x-y)\,dy$，见 [Dirac $\delta$ 分布与筛选性质](delta-distribution.md)。这也解释了为什么 $f$ 只条件收敛时还必须在 $\xi$ 上取对称截断（[主值](improper-def.md)）：$\sin R(x-y)/\pi(x-y)$ 的极限只在对称截断下成立。

!!! note "讲义对应"
    L38 p16–24（Fourier 变换定义、两个形式解法）、p5–6（Ex 2.6.1(b) 的复指数做法）；L19 p32–33（Ex 2.1.35 用分部积分算 $x^2,x^3$ 的 Fourier 系数，见[分部积分法](../integration/by-parts.md)）。本页属 ∗ 内容，无对应作业题。
