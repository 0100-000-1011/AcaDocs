# 存在唯一性、反例与最速降线

> 主题：常微分方程 · 理论与相图

## 存在唯一性：问题提得对不对

解方程之前先问：IVP 的解存在吗？唯一吗？存在区间有多大？L50 给出回答（Thomas §9.3 一带的定理，讲义编号 Thm 3.1.1/3.1.2），以及三个说明"条件不能少"的反例。

**正规形式** $y'=f(x,y)$，$y(x_0)=y_0$，其中 $f$ 定义在矩形 $\Omega=[a,b]\times\mathbb R$（或平面区域）上。

**定义（对 $y$ 局部 Lipschitz）** 若对每点存在常数 $L$ 与邻域，使

$$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$$

对邻域内所有 $(x,y_1),(x,y_2)$ 成立，就称 $f$ 对 $y$ 局部满足 Lipschitz 条件。$f_y$ 连续（$C^1$）$\Rightarrow$ 局部 Lipschitz，这是最常用的判断方法。

**定理 3.1.1（局部存在唯一性）** 若 $f$ 在 $(x_0,y_0)$ 的邻域内连续且对 $y$ 局部 Lipschitz，则 IVP 在某个区间 $|x-x_0|<\delta$ 上有唯一解。

**定理 3.1.2（全局存在唯一性）** 若 $\Omega=[a,b]\times\mathbb R$，$f$ 连续且对 $y$ 满足全局 Lipschitz，则 IVP 在**整个** $[a,b]$ 上有唯一解。

证明思想：把 IVP 改写为积分方程 $y(x)=y_0+\int_{x_0}^x f(t,y(t))dt$，然后用 Picard 迭代（逐次逼近）$y_{n+1}=y_0+\int_{x_0}^x f(t,y_n(t))dt$；Lipschitz 条件保证相邻两次迭代的差按 $\frac{(L|x-x_0|)^n}{n!}$ 被控制，故一致收敛到唯一解。全局定理与局部定理的差别在于"迭代序列能否一直做下去而不爆破"：全局条件排除了爆破。

## 三个反例：条件缺一不可

**Ex 3.1.15（解会爆破：全局存在失效）** $y'=y^2$，$y(x_0)=y_0$。

- $y_0=0$：$y\equiv0$ 是解（且唯一）；
- $y_0\neq0$：分离变量 $\int\frac{dy}{y^2}=x-x_0$，得

$$y(x)=-\frac{1}{x-x_0-1/y_0},$$

在 $x=x_0+1/y_0$ 处分母为 0、解爆破。所以 $f=y^2$ 在 $\mathbb R$ 上不满足全局 Lipschitz（$|y_1^2-y_2^2|=|y_1+y_2||y_1-y_2|$，$L$ 随 $|y|$ 增长），只能在短区间上谈存在唯一。

**Ex 3.1.16（解不唯一：Lipschitz 失效）** $y'=2\sqrt{|y|}$，$y(0)=0$。$y\equiv0$ 是解；但取任意 $c\ge0$，

$$y(x)=\begin{cases}0,&x\le c,\\ (x-c)^2,&x>c,\end{cases}$$

也是解（拼接线处左右导数都是 0，满足方程）。故 IVP 有无穷多解。原因正是 $f$ 在 $y=0$ 不满足 Lipschitz：$|2\sqrt{|y|}-0|\le L|y|$ 对任意 $L$ 都不成立。

**Ex 3.1.17（Logistic 方程：有界增长）** $y'=ry\left(1-\frac{y}{K}\right)$，$y(0)=y_0$。分离变量

$$\int\left(\frac1y+\frac{1}{K-y}\right)dy=rx\ \Longrightarrow\ y(x)=\frac{Ky_0e^{rx}}{K+y_0(e^{rx}-1)} .$$

$0<y_0<K$ 时 $y$ 单调递增趋于 $K$；$y_0>K$ 时递减趋于 $K$；$y_0=K$ 时恒等于 $K$。$f=r y(1-y/K)$ 是二次多项式，对 $y$ 局部 Lipschitz 但不满足全局 Lipschitz（$|f_y|$ 随 $|y|$ 无界增长）；然而解对所有 $x$ 存在（$0<y_0<K$ 时恒在 $(0,K)$ 内），说明 Thm 3.1.2 的全局 Lipschitz 条件只是充分而非必要。

**∗Ex 3.1.18（最速降线 Brachistochrone）** 在重力作用下从 $O(0,0)$ 滑到 $P(b,c)$ 用时最短的曲线。设 $y$ 向下为正，速度 $v=\sqrt{2gy}$（能量守恒），弧元 $ds=\sqrt{1+y'^2}dx$，总时间

$$T=\int_0^b\frac{\sqrt{1+y'^2}}{\sqrt{2gy}}\,dx .$$

变分给出 Euler–Lagrange 方程，首次积分后得 $2yy''+(y')^2+1=0$；令 $p=y'$ 后 $2yp\frac{dp}{dy}+p^2+1=0$，解出 $p=\sqrt{\frac{C-y}{y}}$，再作代换 $y=C\sin^2\frac\theta2$ 得

$$x=\frac C2(\theta-\sin\theta)+D,\qquad y=\frac C2(1-\cos\theta),$$

即**旋轮线**（摆线）。曲线由端点条件与 $\theta_1-\sin\theta_1=\frac bc(1-\cos\theta_1)$ 的根确定（讲义 p26–28 讨论该方程解的存在性）。历史上这是变分法的起点；这里只作为"二阶方程化为一阶再用分离变量"的练习。

!!! note "讲义对应"
    $L50$ §1.3 Theory of first order equations（p3–28）：正规形式与解的定义（p3–4）、局部 Lipschitz 定义（p5）、Thm 3.1.1（p6）、Thm 3.1.2（p7）、Ex 3.1.15（p8–11）、Ex 3.1.16（p10–11）、Ex 3.1.17（p12–14）、∗Ex 3.1.18 Brachistochrone（p15–28）。无对应作业题。
