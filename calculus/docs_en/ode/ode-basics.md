# Basic concepts, direction fields and Euler's method

> Theme: Ordinary Differential Equations · Basic concepts, direction fields and Euler's method

## Basic concepts of first-order differential equations

**Equation and solution** A first-order equation is usually written

$$\frac{dy}{dx}=f(x,y)\qquad\text{or}\qquad M(x,y)\,dx+N(x,y)\,dy=0 .$$

A **solution** is a differentiable function $y=\varphi(x)$ on an interval $I$ such that $\varphi'(x)=f(x,\varphi(x))$ for all $x\in I$. $I$ is called the **interval of existence**; a solution is meaningful only on its own interval of existence — the biggest difference between ODEs and "finding antiderivatives".

- **General solution**: a family of solutions containing an arbitrary constant $C$ (one constant for a first-order equation); fixing $C$ gives a **particular solution**.
- **Initial value problem (IVP)**: $y'=f(x,y)$, $y(x_0)=y_0$. Geometrically, find in the direction field the solution curve through $(x_0,y_0)$.

**Ex 3.1.1** $\dfrac{dy}{dx}=\dfrac{2-y}{x}$: for any constant $C$, $y=Cx+2$ is a solution on $(-\infty,0)$ and on $(0,\infty)$ separately (Figure 3.1.1 is a family of lines through $(0,2)$, undefined at $x=0$). This shows that the constant in the general solution may take different values on different intervals.

**Ex 3.1.2** $\dfrac{dy}{dx}=y-x$, $y(0)=\tfrac23$: general solution $y=x+1+Ce^x$; the initial value gives $C=-\tfrac13$, so the solution is $y=x+1-\frac13e^x$.

**The interval of existence may be finite**: the solution of $y'=-y^2$ is $y=\dfrac{1}{x+C}$, blowing up at $x=-C$; one can only take a piece on $(-\infty,-C)$ or $(-C,\infty)$. Thus "a solution" always comes with an interval; speaking of "a solution on all of $\mathbb R$" needs extra conditions (see [existence and uniqueness](ode-theory.md)).

## Direction fields (slope fields)

Draw at each point $(x,y)$ of the plane a short segment of slope $f(x,y)$: the resulting picture is the **direction field** (slope field). Its use: without solving the equation one can see the overall behaviour of solution curves (where they rise, where they fall, whether there are horizontal asymptotes or equilibrium solutions).

![Direction field of y′ = y − x²](../assets/figs/ode-slope-field.svg)

**Ex 3.1.3** Three examples of verifying and drawing direction fields: (a) $y'=y-x^2$, solution family $y=x^2+2x+2+Ce^x$; (b) $y'=-\frac{2x}{1+x^2}y$, family $y=\frac{C}{1+x^2}$; (c) $y'=(1-x)y+x^2$, family of the form $y=\frac12+\frac12e^{-x^2/2}+e^{-x^2/2}\int_0^x e^{t^2/2}dt$ (Figures 3.1.2–3.1.4 overlay the direction field with this family).

## Euler's method

The direction field suggests a numerical method: "walk one step along the tangent". For the IVP $y'=f(x,y)$, $y(x_0)=y_0$, take step $dx$ and replace the solution curve by its linearization:

$$x_{k+1}=x_k+dx,\qquad y_{k+1}=y_k+f(x_k,y_k)\,dx\qquad(k=0,1,2,\dots).$$

The **basis** is [linearization](../derivative/linearization.md): $y(x_k+dx)\approx y(x_k)+y'(x_k)dx$. Each step re-evaluates the slope at $(x_k,y_k)$, so the polygonal line is tangent to the direction field on every piece; the (global) error is $O(dx)$ — halving the step roughly halves the error.

![Euler's method versus the exact solution](../assets/figs/ode-euler.svg)

**Ex 3.1.4** $y'=1+y$, $y(0)=1$, $dx=0.1$: $y_1=1.2$, $y_2=1.42$, $y_3=1.662$, $y_4=1.9282$, $y_5=2.22102$ (compare with the exact solution $y=2e^x-1$: at $x=0.5$ the exact value is $2.2974$, error about $0.076$).

!!! note "Lecture reference"
    L47 §1.1 (Ch.3 Chapter 1, "Basic concepts", Thomas §9.1): basic concepts and solutions (p3–6), Ex 3.1.1 (p7–8), initial value problems (p9), Ex 3.1.2 (p10–11), interval of existence and blow-up (p12–13), modelling background (p14–15), direction fields (p16–25), Ex 3.1.3 (p20–24), Euler's method (p26–30), Ex 3.1.4 (p31–34). No corresponding homework (the ODE homework is Q7/Q8, see [linear and separable equations](ode-linear-separable.md)).
