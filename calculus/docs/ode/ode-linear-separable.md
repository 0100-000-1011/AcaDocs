# 一阶线性方程与可分离方程

> 主题：常微分方程 · 一阶线性方程与可分离方程

## 一阶线性方程

标准形

$$\frac{dy}{dx}+P(x)\,y=Q(x),$$

其中 $P,Q$ 在某个区间上连续。核心是**积分因子法**：取 $\mu(x)=e^{\tilde P(x)}$，$\tilde P(x)=\int_a^x P(s)\,ds$，则 $\mu'=P\mu$，方程两边乘 $\mu$ 后左边成为 $(\mu y)'$：

$$(\mu y)'=\mu Q\qquad\Longrightarrow\qquad \mu(x)y(x)=\int_a^x e^{\tilde P(t)}Q(t)\,dt+C .$$

于是通解

$$y(x)=e^{-\tilde P(x)}\left(C+\int_a^x e^{\tilde P(t)}Q(t)\,dt\right),$$

而初值问题 $y(x_0)=y_0$ 用定积分从 $x_0$ 积到 $x$ 直接得到：

$$y(x)=e^{-\tilde P(x)}\left(y_0+\int_{x_0}^{x}e^{\tilde P(t)}Q(t)\,dt\right),\qquad \tilde P(x)=\int_{x_0}^{x}P(s)\,ds .$$

**另一种写法**：把 $\mu$ 写成 $e^{\int P dx}$（不定积分，不带下限），$y=e^{-\int Pdx}\left(\int Q e^{\int Pdx}dx+C\right)$。两种写法只差把常数吸收进 $C$，考试中都可以用；定积分写法在求 IVP 时更不容易漏常数。

**Ex 3.1.6** $3xy'-y=\ln x+1$（$x>0$），$y(1)=1$：化成 $y'-\frac{1}{3x}y=\frac{\ln x+1}{3x}$，$P=-\frac{1}{3x}$，$\mu=x^{-1/3}$，$(\mu y)'=\frac13x^{-4/3}(\ln x+1)$，积分得 $y=-(\ln x+4)+Cx^{1/3}$，由 $y(1)=1$ 定出 $C=5$。

**Ex 3.1.7** $y'=(1-x)y+x^2$，$y(0)=1$：$P=x-1$，$\tilde P=\frac{x^2}{2}-x$，$\mu=e^{x^2/2-x}$；$(\mu y)'=\mu x^2$，从 0 积到 $x$ 得

$$y(x)=e^{-\frac{x^2}{2}+x}\left(1+\int_0^x t^2e^{\frac{t^2}{2}-t}\,dt\right).$$

这里积分不能用初等函数表达——一阶线性方程的**通解公式总是成立**，但积分可能落不到初等函数上，这在实际问题中是常态。

## 可分离变量方程

若方程可写成 $\dfrac{dy}{dx}=g(x)H(y)$（即右端是 $x$ 的函数与 $y$ 的函数的乘积），则当 $H(y)\neq0$ 时

$$\frac{dy}{H(y)}=g(x)\,dx\qquad\Longrightarrow\qquad \int\frac{dy}{H(y)}=\int g(x)\,dx+C .$$

这就是把 $y$ 与 $x$ 分开；第 2 步的严格依据是隐函数求导（链式法则），可反向求导验证。

**IVP 的定积分形式**：由 $y(x_0)=y_0$，

$$\int_{y_0}^{y}\frac{du}{H(u)}=\int_{x_0}^{x}g(t)\,dt .$$

**丢解检查**：分离时除以 $H(y)$，若 $H(y_0)=0$，则 $y\equiv y_0$ 也是解（常数解），要单独检查是否被通解包含。

![可分离方程](../assets/figs/ode-separable.svg)

**例** $y'=xy$：$\frac{dy}{y}=x\,dx\Rightarrow\ln|y|=\frac{x^2}{2}+C\Rightarrow y=Ce^{x^2/2}$；$y=0$ 单独是解（对应 $C=0$，已包含）。

**例** $y'=1+y^2$（HW12:Q8(c)）：分离 $\frac{dy}{1+y^2}=dx$ 得 $y=\tan(x+C)$，由 $y(0)=0$ 得 $y=\tan x$，存在区间 $(-\frac{\pi}{2},\frac{\pi}{2})$——两端爆破，说明"解只能在一个区间上存在"。

**Ex 3.1.9** $y(x+1)y'=x(y^2+1)$：分离得 $\frac{y\,dy}{y^2+1}=\frac{x\,dx}{x+1}$，积分 $\frac12\ln(y^2+1)=x-\ln|x+1|+C$，即

$$y^2+1=\frac{Ce^{2x}}{(x+1)^2}\qquad (C>0).$$

这个例子最值得看的是**解的定义区间**：令 $f(x)=(x+1)^2e^{-2x}$，则需 $C>f(x)$；分析 $f$ 在 $(-\infty,-1)$ 与 $(-1,\infty)$ 上的单调性、极值与 $x\to\pm\infty$ 的极限，把 $C$ 分四类（$C=1$、$C>1$、$0<C<1$、$x<-1$ 分支），确定每支解曲线的区间与凹凸；再由 $y(0)=1$ 与 $y(-2)=-1$ 分别选正负支（图 3.1.5–3.1.6）。

!!! note "讲义对应"
    L48 §1.2（"Solution methods for first order equations"，Thomas §9.1/§9.3）：§1.2.1 一阶线性（p3–20，Ex 3.1.6 p11–17、Ex 3.1.7 p18–20）、§1.2.2 可分离方程（p21–25，Ex 3.1.9 p26–38）。作业见下方 HW12:Q7（线性，三小题）、HW12:Q8（可分离，三小题）。

## 例题与习题

### HW12:Q7

##### Q7

###### (a) $y'-y=-x$

积分因子 $e^{-x}$：$(ye^{-x})'=-xe^{-x}$，右边积分 $=(x+1)e^{-x}+C$。故

$$\boxed{y=x+1+Ce^x}.$$

###### (b) $xy'+2y=4x^2,\ y(1)=2$

除以 $x$：$y'+\frac2x y=4x$，积分因子 $x^2$：

$$(x^2y)'=4x^3\Longrightarrow x^2y=x^4+C\Longrightarrow y=x^2+\frac C{x^2}.$$

由 $y(1)=2$ 得 $C=1$：$\boxed{y=x^2+\dfrac1{x^2}}$。

###### (c) $y'+2xy=2xe^{-x^2},\ y(0)=1$

积分因子 $e^{x^2}$：

$$(ye^{x^2})'=2x\Longrightarrow ye^{x^2}=x^2+C\Longrightarrow y=(x^2+C)e^{-x^2}.$$

由 $y(0)=1$ 得 $C=1$：$\boxed{y=(x^2+1)e^{-x^2}}$。

---

### HW12:Q8

##### Q8

###### (a) $\frac{dy}{dx}=\frac{x^2}{1+y^2}$

分离：$(1+y^2)dy=x^2dx$，故

$$\boxed{y+\frac{y^3}{3}=\frac{x^3}{3}+C}.$$

###### (b) $\frac{dy}{dx}=2xe^{-y},\ y(0)=\ln2$

$e^y\,dy=2x\,dx\Rightarrow e^y=x^2+C$。由 $y(0)=\ln2$ 得 $C=2$：

$$\boxed{y=\ln(x^2+2)}.$$

###### (c) $\frac{dy}{dx}=1+y^2,\ y(0)=0$

$\arctan y=x+C$，由 $y(0)=0$ 得 $C=0$：$\boxed{y=\tan x}$，最大存在区间 $\boxed{(-\frac\pi2,\frac\pi2)}$（解在端点爆破）。

---

