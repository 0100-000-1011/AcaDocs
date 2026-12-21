# Autonomous equations, stability and the phase plane

> Theme: Ordinary Differential Equations · Theory and phase portraits

## Autonomous equations and phase lines

An equation without the independent variable $x$, $y'=f(y)$, is called **autonomous**. Its solutions can be sketched by sign analysis without solving: since $y'$ depends only on $y$, "where it increases and where it decreases" is determined entirely by the sign of $f$.

**Equilibrium points**: constants $y=a$ with $f(a)=0$ give the solutions $y\equiv a$ (horizontal solution curves).

**Four-step phase-line analysis** (Ex 3.1.19):

1. Find the roots of $f(y)=0$ and mark the equilibria on the $y$-axis;
2. Determine the sign of $f$ on each interval, hence the sign of $y'$ (arrows to the right/left);
3. Determine the sign of $y''=f'(y)f(y)$ and mark intervals of concavity and inflection points of solutions;
4. Sketch the solution curves in each band: within a band separated by equilibrium solutions, solutions are monotone and do not cross.

**Ex 3.1.19** $y'=(y+1)(y-2)(y-1/2)$: equilibria $y=-1,\frac12,2$; the sign of $y'$ is $-|+|-|+$ (left to right); $y''$ changes sign at $y=\frac12$ and $y=2$ (note $f'(-1)\neq0$, only $y'$ changes sign there); Figure 3.1.7 gives the shapes of the solution curves in the four bands.

![Phase line for y′=(y+1)(y−2)(y−1/2)](../assets/figs/ode-phase-line.svg)

## Stability of equilibria

**Definition** (fix $t_0$): let $y=a$ be an equilibrium solution.

- **Stable**: for every $\varepsilon>0$ there is $\delta>0$ such that every solution with $|y(t_0)-a|<\delta$ is defined for all $t>t_0$ and satisfies $|y(t)-a|<\varepsilon$;
- **Asymptotically stable**: stable, and moreover there is $\delta_0>0$ such that solutions with $|y(t_0)-a|<\delta_0$ satisfy $\lim_{t\to\infty}y(t)=a$;
- **Unstable**: not stable.

For autonomous equations, the graphical test for stability is simple: **arrows on both sides point towards $a$ $\Rightarrow$ asymptotically stable; arrows on both sides point away from $a$ $\Rightarrow$ unstable**. In the figure above $y=\frac12$ is asymptotically stable, $y=-1,2$ are unstable.

**Ex 3.1.21 (logistic population model)** $P'=r(M-P)P=rMP-rP^2$ ($M$ the carrying capacity). $P=0$ and $P=M$ are equilibria. $P''=r^2P(M-P)(M-2P)$:

- on $0<P<M/2$, $P''>0$ (convex, growth accelerating); on $M/2<P<M$, $P''<0$ (concave, decelerating);
- $P=0$: arrows on both sides point outward, **unstable** (solutions with $P>0$ leave $0$);
- $P=M$: arrows on both sides point inward, **asymptotically stable** ($M$ is the carrying limit).

$P=M/2$ is not an equilibrium, only the concavity boundary (where the inflection point lies); the $S$-shaped curve of $P(t)=\frac{MP_0e^{rt}}{M+P_0(e^{rt}-1)}$ comes from this (Figure 3.1.9).

## The phase plane of a first-order autonomous system

Section 1.4.2 extends the analysis to two-dimensional autonomous systems

$$\frac{dx}{dt}=F(x,y),\qquad \frac{dy}{dt}=G(x,y) .$$

Solutions are **trajectories** in the plane (a phase portrait); equilibria (singular points) satisfy $F=G=0$. When $F,G$ are continuously differentiable, solutions exist and are unique and trajectories do not cross (so the phase portrait is a family of disjoint curves). The method: find equilibria, partition regions to determine the signs of $\dot x,\dot y$, inspect the direction of trajectories and the local shape near equilibria.

**Ex 3.1.22 (competitive-hunter / predator–prey model)** Two fish populations $x,y$:

$$\frac{dx}{dt}=(a-by)x,\qquad \frac{dy}{dt}=(m-nx)y .$$

Equilibria: $(0,0)$ and $\left(\frac mn,\frac ab\right)$. The lines $x=\frac mn$ and $y=\frac ab$ divide the first quadrant into four regions A–D; in A, $\dot x<0,\dot y>0$; in B, $\dot x<0,\dot y<0$; in C, $\dot x>0,\dot y>0$; in D, $\dot x>0,\dot y<0$; trajectories wind around along these directions. Lecture p45–50 examines the local trajectories near both equilibria: a trajectory starting in B may move down into D or left into A, or head straight to the equilibrium; once in A or D it keeps moving away. Conclusion: **both equilibria are unstable**; populations do not settle at $(m/n,a/b)$ but cycle through the four regions (the typical picture of Volterra-type models).

**∗ Further topics** (lecture p51–58, survey only)

- **Classification of equilibria**: saddles (trajectories split hyperbolically into two families, one in one out), nodes, foci;
- **Limit cycles**: for the system $\dot x=y+x-x(x^2+y^2),\ \dot y=-x+y(x^2+y^2)$, the unit circle is an isolated closed orbit; trajectories inside run counterclockwise, those outside spiral inward (write in polar coordinates: $\dot r=r(1-r^2)$, $\dot\theta=1$);
- The **Lorenz equations** and their strange attractor (chaotic orbits at $r=28$); for this three-dimensional system only numerical pictures exist (Figure 3.1.14).

!!! note "Lecture reference"
    L51 §1.4 Analysis of first order equations (p3–58): §1.4.1 autonomous equations and phase lines (p3–16), Ex 3.1.19 (p7–16), definition of stability (p17–19), Ex 3.1.21 logistic (p21–30), §1.4.2 phase plane of first-order autonomous systems (p31–34), Ex 3.1.22 hunter model (p35–50), ∗classification of equilibria (p51–52), ∗limit cycles (p53–56), ∗Lorenz attractor (p57–58). No corresponding homework.
