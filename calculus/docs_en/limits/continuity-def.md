# Definition of continuity and discontinuity points

> Theme: Limits and Continuity · Continuity

## Continuity: the limit equals the function value

A limit describes the behaviour "near" a point; continuity stitches "near" together with "at the point".

**Definition (Def 1.1.8, continuity at a point)** We say $f$ is continuous at $a$ if

$$\lim_{x\to a}f(x)=f(a).$$

Written out in $\varepsilon$–$\delta$: for every $\varepsilon>0$ there exists $\delta>0$ such that $\vert x-a\vert<\delta\Rightarrow\vert f(x)-f(a)\vert<\varepsilon$ (note there is **no** deleted-neighbourhood restriction $0<\vert x-a\vert$ here, because for $x=a$ the inequality $0<\varepsilon$ holds automatically).

This definition hides three requirements: $f(a)$ is defined, $\lim_{x\to a}f(x)$ exists, and the two are equal. Failure of any one of them means a discontinuity.

The equivalent **increment language**: put $\Delta x=x-a$, $\Delta y=f(x)-f(a)$; continuity says $\Delta x\to0\Rightarrow\Delta y\to0$.

## Types of discontinuity

- **Removable discontinuity**: $\lim_{x\to a}f(x)$ exists but does not equal $f(a)$ (or $f(a)$ is undefined). Filling in one point repairs it, hence "removable".
- **Jump discontinuity**: both one-sided limits exist but are unequal. No value of $f(a)$ can repair it.
- **Infinite / oscillatory discontinuity**: the limit does not exist and is not a jump (e.g. $1/x^2$ at $0$, or $\sin(1/x)$ at $0$).

![Removable discontinuity](../assets/figs/continuity-removable.svg)
![Jump discontinuity](../assets/figs/continuity-jump.svg)

## A counter-intuitive example: the Riemann function

The Riemann function $\zeta$ in Example 1.1.20 of the lecture is defined roughly as follows: at a rational $p/q$ (in lowest terms) set $\zeta(p/q)=1/q$, and at irrationals set $0$. Its properties are surprising:

- it is **continuous at every irrational point**: only rationals with large denominators can be near an irrational point, and there $\zeta=1/q$ is tiny;
- it is **discontinuous at every rational point**: irrationals, where the value is $0$, lie arbitrarily close, so the function values cannot tend to $1/q$.

This example shows that the sets of continuity and discontinuity can both be dense — far more complicated than a "piecewise function". It also anticipates the fine result in [integrability](../integration/integrability.md): bounded plus discontinuities of measure zero $\Rightarrow$ integrable.

## Continuous extension

If $f$ has a removable discontinuity at $a$, define $g(a)=\lim_{x\to a}f(x)$ and $g=f$ elsewhere; then $g$ is continuous at $a$, and is called the **continuous extension** of $f$ (L4 p34). For instance $\frac{\sin x}{x}$ is undefined at $0$ but has limit $1$; setting $g(0)=1$ makes it continuous.

!!! note "Lecture reference"
    L4 §1.5.1: Def 1.1.8 (p7), Riemann function (p20–28), continuous extension (p34).
