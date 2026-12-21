# Extrema and Fermat's theorem

> Theme: Derivatives and Differentials · Mean value theorems

## Definition of extrema

- **Global (absolute) maximum**: $f(a)\ge f(x)$ for all $x\in D$;
- **Local (relative) maximum**: $f(a)\ge f(x)$ for all $x$ in some neighbourhood of $a$.

Local extrema look only nearby, global extrema at the whole domain. The Extreme Value Theorem (EVT) guarantees that a continuous function on a closed interval attains a global maximum and minimum; but locating the extrema requires derivatives.

## The Extreme Value Theorem (EVT)

**Theorem (Thm 1.2.4)** A continuous function on a closed interval $[a,b]$ attains its maximum and minimum.

This is a corollary of the [supremum theorem](../limits/sequence-limit.md), and a prerequisite for Rolle's theorem and the tests for extrema. Note that neither "closed interval" nor "continuous" can be dropped: on an open interval $f(x)=1/x$ has no maximum, and a discontinuous function on a closed interval may fail to attain its extrema.

## Fermat's theorem: the derivative vanishes at an interior extremum

**Theorem (Thm 1.2.5, Fermat)** If $f$ attains a local extremum at $a$ and $f'(a)$ exists, then $f'(a)=0$.

Proof idea (lecture p26): suppose $a$ is a maximum. For sufficiently small $h>0$, $f(a+h)-f(a)\le0$, so the right difference quotient $\frac{f(a+h)-f(a)}h\le0$, and taking the limit gives $f'_+(a)\le0$; for $h<0$ the numerator is still $\le0$ but the denominator is negative, so the left quotient is $\ge0$ and $f'_-(a)\ge0$. Since $f$ is differentiable the two are equal, hence both are $0$.

**Key warning**: $f'(a)=0$ is only a **necessary** condition for an extremum, not a sufficient one. $f(x)=x^3$ has $f'(0)=0$ at $0$ yet no extremum there (an inflection point). Moreover extrema may occur where the derivative fails to exist (e.g. $\vert x\vert$ has a minimum at $0$ but is not differentiable there) or at endpoints. So finding extrema means checking three kinds of points: **points with $f'=0$, points where $f'$ does not exist, and endpoints**.

## A physical example: Snell's law of refraction

Example 1.2.27 of the lecture derives Snell's law from Fermat's principle (light takes the path of least time): write the total time as a function of the position of the incidence point, set its derivative to zero at the extremum, and obtain $\frac{\sin\theta_1}{v_1}=\frac{\sin\theta_2}{v_2}$. A classic application of "extremum $\to$ derivative $=0$".

!!! note "Lecture reference"
    L11 §2.4: EVT (p11, proof p13–15), Fermat (p26), Snell's law (p35–41).
