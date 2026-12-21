# Inverse trigonometric functions

> Theme: Transcendental Functions · Inverse trigonometric and hyperbolic functions

## Definitions of the inverse trigonometric functions

The trigonometric functions are not injective on their full domains, so they must be restricted to **principal ranges** before an inverse can be defined:

- $\arcsin x$: $\sin$ restricted to $[-\pi/2,\pi/2]$, range $[-\pi/2,\pi/2]$;
- $\arccos x$: $\cos$ restricted to $[0,\pi]$, range $[0,\pi]$;
- $\arctan x$: $\tan$ restricted to $(-\pi/2,\pi/2)$, range $(-\pi/2,\pi/2)$;
- also $\operatorname{arccot}$, $\operatorname{arcsec}$, $\operatorname{arccsc}$.

![Inverse trigonometric functions](../assets/figs/inverse-trig.svg)

## Standard identities

The choice of principal ranges gives:

$$\arccos(-x)=\pi-\arccos x,\qquad \arctan x+\operatorname{arccot}x=\frac\pi2,\qquad \arcsin x+\arccos x=\frac\pi2.$$

These identities help simplify expressions.

## Derivatives of the six inverse trigonometric functions

The [inverse-function differentiation theorem](inverse-function.md) yields all six; the three most used are:

$$(\arcsin x)'=\frac1{\sqrt{1-x^2}},\quad (\arccos x)'=-\frac1{\sqrt{1-x^2}},\quad (\arctan x)'=\frac1{1+x^2}.$$

For $\arctan$: $y=\arctan x\Rightarrow x=\tan y$; differentiating gives $1=\sec^2y\cdot y'$, so $y'=\cos^2y=\frac1{1+\tan^2y}=\frac1{1+x^2}$.

The derivative of $\operatorname{arccsc}$ carries an absolute value: $(\operatorname{arccsc}x)'=-\frac1{\vert x\vert\sqrt{x^2-1}}$ (lecture p22).

## Integrals obtained from them

Turning the derivative formulas around gives important integrals:

$$\int\frac{dx}{\sqrt{1-x^2}}=\arcsin x+C,\qquad \int\frac{dx}{1+x^2}=\arctan x+C.$$

Example 2.3.25 in the lecture shows the more general "complete the square + split": e.g. $\int\frac{dx}{\sqrt{4x-x^2}}$, completing the square $4x-x^2=4-(x-2)^2$ gives $\arcsin\frac{x-2}{2}+C$; $\int\frac{dx}{ax^2+bx+c}$ becomes an $\arctan$-type integral after completing the square.

!!! note "Lecture reference"
    L26 §3.4.1: definitions and graphs (p3–6), identities (p8–10), six derivatives (p12–22), Example 2.3.25 (p25–30).
