# Definition of the derivative

> Theme: Derivatives and Differentials · Derivatives and rules

## From average rate of change to instantaneous rate of change

Let a particle move along a line with position $f(t)$. Its **average velocity** over the time interval $[t_0,t_0+h]$ is

$$\frac{f(t_0+h)-f(t_0)}{h}.$$

Letting $h\to0$, if this quotient has a limit we obtain the **instantaneous velocity** at time $t_0$. Geometrically, the quotient is the **slope of the secant** through the two points $P=(a,f(a))$, $Q=(a+h,f(a+h))$ on the curve; as $h\to0$ the secant tends to the **tangent**, whose slope is the derivative.

![Secant tending to tangent](../assets/figs/derivative-tangent.svg)

## Definition of the derivative

**Definition (Def 1.2.1)** The derivative of $f$ at $a$ is

$$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h},$$

provided this limit exists (as a finite real number). An equivalent form is $\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$. If it exists, $f$ is said to be **differentiable** at $a$.

The numerator of the difference quotient is the change in the function, the denominator the change in the variable; the derivative is the limit of the ratio of changes as the change tends to zero — the instantaneous rate of change.

## Differentiable implies continuous

**Theorem (Thm 1.2.2)** If $f$ is differentiable at $a$, then $f$ is continuous at $a$.

The proof is neat: as $x\to a$,

$$f(x)-f(a)=\frac{f(x)-f(a)}{x-a}\cdot(x-a)\to f'(a)\cdot0=0,$$

(the difference quotient tends to $f'(a)$, hence is bounded, and is multiplied by $x-a\to0$), so $\lim_{x\to a}f(x)=f(a)$.

**The converse is false**: continuous need not be differentiable. The classic counterexample is $f(x)=\vert x\vert$ at $0$: continuous, yet right derivative $1$ and left derivative $-1$, so not differentiable.

## One-sided derivatives and typical non-differentiabilities

Similarly to one-sided limits, define the **right derivative** $f'_+(a)=\lim_{h\to0^+}\frac{f(a+h)-f(a)}h$ and the **left derivative** $f'_-(a)$. The function is differentiable iff both exist and are equal.

Example 1.2.3 of the lecture analyses $f(x)=\sqrt{\vert x\vert}$ at $0$: the difference quotient is $\frac{\sqrt{\vert h\vert}}h$, which tends to $+\infty$ as $h\to0^+$ and to $-\infty$ as $h\to0^-$. Both one-sided derivatives are "infinite", so $f'(0)$ does not exist (the graph has a vertical tangent at the origin).

**Four common types of non-differentiable points**:
1. Corners (e.g. $\vert x\vert$ at $0$) — left and right derivatives differ;
2. Vertical tangents (e.g. $\sqrt[3]x$ at $0$, or $\sqrt{\vert x\vert}$) — the derivative is infinite;
3. Discontinuities — non-differentiable by Thm 1.2.2;
4. Oscillation (e.g. $x\sin(1/x)$-type functions whose difference quotient oscillates near $0$).

!!! note "Lecture reference"
    L8 §2.1: Def 1.2.1 (p9), Thm 1.2.2 (p19), one-sided derivatives and the $\sqrt{\vert x\vert}$ example (p22–25), cases of non-differentiability (p26–30).
