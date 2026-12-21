# Existence and uniqueness, counterexamples and the brachistochrone

> Theme: Ordinary Differential Equations · Theory and phase portraits

## Existence and uniqueness: is the question well posed?

Before solving an equation, ask: does the IVP have a solution? Is it unique? How large is the interval of existence? L50 answers this (theorems around Thomas §9.3, numbered Thm 3.1.1/3.1.2 in the lecture), together with three counterexamples showing "the conditions cannot be dropped".

**Normal form** $y'=f(x,y)$, $y(x_0)=y_0$, where $f$ is defined on a rectangle $\Omega=[a,b]\times\mathbb R$ (or a plane region).

**Definition (locally Lipschitz in $y$)** If at every point there is a constant $L$ and a neighbourhood such that

$$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$$

for all $(x,y_1),(x,y_2)$ in the neighbourhood, then $f$ is locally Lipschitz in $y$. $f_y$ continuous ($C^1$) $\Rightarrow$ locally Lipschitz; this is the most common way to check it.

**Theorem 3.1.1 (local existence and uniqueness)** If $f$ is continuous in a neighbourhood of $(x_0,y_0)$ and locally Lipschitz in $y$, then the IVP has a unique solution on some interval $|x-x_0|<\delta$.

**Theorem 3.1.2 (global existence and uniqueness)** If $\Omega=[a,b]\times\mathbb R$, $f$ is continuous and globally Lipschitz in $y$, then the IVP has a unique solution on the **whole** of $[a,b]$.

Proof idea: rewrite the IVP as the integral equation $y(x)=y_0+\int_{x_0}^x f(t,y(t))dt$, then use Picard iteration (successive approximation) $y_{n+1}=y_0+\int_{x_0}^x f(t,y_n(t))dt$; the Lipschitz condition controls the difference between successive iterates by $\frac{(L|x-x_0|)^n}{n!}$, giving uniform convergence to the unique solution. The difference between the global and local theorems is "whether the iterates can be continued indefinitely without blowing up": the global condition rules out blow-up.

## Three counterexamples: no condition can be dropped

**Ex 3.1.15 (solutions blow up: global existence fails)** $y'=y^2$, $y(x_0)=y_0$.

- $y_0=0$: $y\equiv0$ is a solution (and unique);
- $y_0\neq0$: separating, $\int\frac{dy}{y^2}=x-x_0$, gives

$$y(x)=-\frac{1}{x-x_0-1/y_0},$$

whose denominator vanishes at $x=x_0+1/y_0$ and the solution blows up. So $f=y^2$ is not globally Lipschitz on $\mathbb R$ ($|y_1^2-y_2^2|=|y_1+y_2||y_1-y_2|$, $L$ grows with $|y|$), and existence–uniqueness can only be asserted on short intervals.

**Ex 3.1.16 (non-unique solution: Lipschitz fails)** $y'=2\sqrt{|y|}$, $y(0)=0$. $y\equiv0$ is a solution; but for any $c\ge0$,

$$y(x)=\begin{cases}0,&x\le c,\\ (x-c)^2,&x>c,\end{cases}$$

is also a solution (at the joining point both one-sided derivatives are $0$, satisfying the equation). Hence the IVP has infinitely many solutions. The reason is exactly that $f$ is not Lipschitz at $y=0$: $|2\sqrt{|y|}-0|\le L|y|$ fails for every $L$.

**Ex 3.1.17 (logistic equation: bounded growth)** $y'=ry\left(1-\frac{y}{K}\right)$, $y(0)=y_0$. Separating,

$$\int\left(\frac1y+\frac{1}{K-y}\right)dy=rx\ \Longrightarrow\ y(x)=\frac{Ky_0e^{rx}}{K+y_0(e^{rx}-1)} .$$

For $0<y_0<K$, $y$ increases monotonically to $K$; for $y_0>K$, it decreases to $K$; for $y_0=K$, it is identically $K$. $f=r y(1-y/K)$ is a quadratic, locally Lipschitz in $y$ but not globally Lipschitz ($|f_y|$ grows without bound with $|y|$); yet the solution exists for all $x$ (for $0<y_0<K$ it stays in $(0,K)$), showing that the global Lipschitz condition in Thm 3.1.2 is sufficient, not necessary.

**∗Ex 3.1.18 (the brachistochrone)** The curve along which a particle slides from $O(0,0)$ to $P(b,c)$ under gravity in the shortest time. Let $y$ point downwards, speed $v=\sqrt{2gy}$ (energy conservation), arc element $ds=\sqrt{1+y'^2}dx$, total time

$$T=\int_0^b\frac{\sqrt{1+y'^2}}{\sqrt{2gy}}\,dx .$$

Variation gives the Euler–Lagrange equation; a first integral gives $2yy''+(y')^2+1=0$; putting $p=y'$ gives $2yp\frac{dp}{dy}+p^2+1=0$, so $p=\sqrt{\frac{C-y}{y}}$; then the substitution $y=C\sin^2\frac\theta2$ gives

$$x=\frac C2(\theta-\sin\theta)+D,\qquad y=\frac C2(1-\cos\theta),$$

i.e. the **cycloid**. The curve is determined by the endpoint conditions and a root of $\theta_1-\sin\theta_1=\frac bc(1-\cos\theta_1)$ (lecture p26–28 discusses existence of a solution of this equation). Historically this is the starting point of the calculus of variations; here it serves as an exercise in "reducing a second-order equation to first order and separating variables".

!!! note "Lecture reference"
    L50 §1.3 Theory of first order equations (p3–28): normal form and definition of a solution (p3–4), definition of local Lipschitz (p5), Thm 3.1.1 (p6), Thm 3.1.2 (p7), Ex 3.1.15 (p8–11), Ex 3.1.16 (p10–11), Ex 3.1.17 (p12–14), ∗Ex 3.1.18 Brachistochrone (p15–28). No corresponding homework.
