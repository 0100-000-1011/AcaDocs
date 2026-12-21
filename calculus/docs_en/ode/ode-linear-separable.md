# First-order linear equations and separable equations

> Theme: Ordinary Differential Equations · First-order linear equations and separable equations

## First-order linear equations

Standard form

$$\frac{dy}{dx}+P(x)\,y=Q(x),$$

with $P,Q$ continuous on some interval. The core is the **integrating factor method**: take $\mu(x)=e^{\tilde P(x)}$, $\tilde P(x)=\int_a^x P(s)\,ds$; then $\mu'=P\mu$, and multiplying both sides by $\mu$ makes the left side $(\mu y)'$:

$$(\mu y)'=\mu Q\qquad\Longrightarrow\qquad \mu(x)y(x)=\int_a^x e^{\tilde P(t)}Q(t)\,dt+C .$$

Thus the general solution

$$y(x)=e^{-\tilde P(x)}\left(C+\int_a^x e^{\tilde P(t)}Q(t)\,dt\right),$$

while the IVP $y(x_0)=y_0$ is obtained directly by integrating from $x_0$ to $x$:

$$y(x)=e^{-\tilde P(x)}\left(y_0+\int_{x_0}^{x}e^{\tilde P(t)}Q(t)\,dt\right),\qquad \tilde P(x)=\int_{x_0}^{x}P(s)\,ds .$$

**Another way of writing it**: write $\mu=e^{\int P dx}$ (indefinite, no lower limit), giving $y=e^{-\int Pdx}\left(\int Q e^{\int Pdx}dx+C\right)$. The two differ only by absorbing a constant into $C$, and both are acceptable in exams; the definite-integral form is less likely to lose constants when solving IVPs.

**Ex 3.1.6** $3xy'-y=\ln x+1$ ($x>0$), $y(1)=1$: rewrite $y'-\frac{1}{3x}y=\frac{\ln x+1}{3x}$, $P=-\frac{1}{3x}$, $\mu=x^{-1/3}$; $(\mu y)'=\frac13x^{-4/3}(\ln x+1)$, integrating gives $y=-(\ln x+4)+Cx^{1/3}$; $y(1)=1$ fixes $C=5$.

**Ex 3.1.7** $y'=(1-x)y+x^2$, $y(0)=1$: $P=x-1$, $\tilde P=\frac{x^2}{2}-x$, $\mu=e^{x^2/2-x}$; $(\mu y)'=\mu x^2$; integrating from 0 to $x$ gives

$$y(x)=e^{-\frac{x^2}{2}+x}\left(1+\int_0^x t^2e^{\frac{t^2}{2}-t}\,dt\right).$$

The integral here cannot be expressed in elementary functions — the **general-solution formula for a first-order linear equation always holds**, but the integral may not reduce to elementary functions; in practice this is the norm.

## Separable equations

If the equation can be written $\dfrac{dy}{dx}=g(x)H(y)$ (the right-hand side is a product of a function of $x$ and a function of $y$), then when $H(y)\neq0$

$$\frac{dy}{H(y)}=g(x)\,dx\qquad\Longrightarrow\qquad \int\frac{dy}{H(y)}=\int g(x)\,dx+C .$$

This separates $y$ from $x$; the rigorous justification of step 2 is implicit differentiation (chain rule); one can verify by differentiating backwards.

**Definite-integral form of the IVP**: with $y(x_0)=y_0$,

$$\int_{y_0}^{y}\frac{du}{H(u)}=\int_{x_0}^{x}g(t)\,dt .$$

**Checking for lost solutions**: when separating we divide by $H(y)$; if $H(y_0)=0$, then $y\equiv y_0$ is also a solution (constant solution), and one must check separately whether the general solution includes it.

![Separable equation](../assets/figs/ode-separable.svg)

**Example** $y'=xy$: $\frac{dy}{y}=x\,dx\Rightarrow\ln|y|=\frac{x^2}{2}+C\Rightarrow y=Ce^{x^2/2}$; $y=0$ is separately a solution (corresponding to $C=0$, already included).

**Example** $y'=1+y^2$ (HW12:Q8(c)): separating $\frac{dy}{1+y^2}=dx$ gives $y=\tan(x+C)$; $y(0)=0$ gives $y=\tan x$, on the interval $(-\frac{\pi}{2},\frac{\pi}{2})$ — blow-up at both ends, showing that "a solution can exist only on an interval".

**Ex 3.1.9** $y(x+1)y'=x(y^2+1)$: separating gives $\frac{y\,dy}{y^2+1}=\frac{x\,dx}{x+1}$; integrate $\frac12\ln(y^2+1)=x-\ln|x+1|+C$, i.e.

$$y^2+1=\frac{Ce^{2x}}{(x+1)^2}\qquad (C>0).$$

The most instructive part of this example is the **interval of definition of the solution**: let $f(x)=(x+1)^2e^{-2x}$; one needs $C>f(x)$. Analyse the monotonicity, extrema and limits as $x\to\pm\infty$ of $f$ on $(-\infty,-1)$ and $(-1,\infty)$, split $C$ into four cases ($C=1$, $C>1$, $0<C<1$, and the $x<-1$ branch), and determine the interval and concavity of each branch; then $y(0)=1$ and $y(-2)=-1$ select the positive/negative branches (Figures 3.1.5–3.1.6).

!!! note "Lecture reference"
    L48 §1.2 ("Solution methods for first order equations", Thomas §9.1/§9.3): §1.2.1 first-order linear (p3–20, Ex 3.1.6 p11–17, Ex 3.1.7 p18–20), §1.2.2 separable equations (p21–25, Ex 3.1.9 p26–38). Homework: HW12:Q7 (linear, three parts), HW12:Q8 (separable, three parts) below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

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
