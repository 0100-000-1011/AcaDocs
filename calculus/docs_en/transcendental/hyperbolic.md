# Hyperbolic functions

> Theme: Transcendental Functions · Inverse trigonometric and hyperbolic functions

## Hyperbolic functions

Hyperbolic functions are defined through the exponential function and have striking parallels with trigonometric functions:

$$\sinh x=\frac{e^x-e^{-x}}2,\qquad \cosh x=\frac{e^x+e^{-x}}2,$$

$$\tanh x=\frac{\sinh x}{\cosh x},\qquad \coth x=\frac{\cosh x}{\sinh x}.$$

![Hyperbolic functions](../assets/figs/hyperbolic.svg)

$\cosh$ is even, $\sinh$ is odd; $\cosh x\ge1$ always.

## Identities

Hyperbolic functions satisfy identities parallel to the trigonometric ones but with different signs:

$$\cosh^2x-\sinh^2x=1,\qquad (\cosh x)^2-1=(\sinh x)^2.$$

(Compare trigonometric $\cos^2+\sin^2=1$ — hyperbolic has a minus sign because the parametrised curve is the hyperbola $u^2-v^2=1$, not a circle.)

Addition and double-angle formulas correspond one-to-one, e.g. $\sinh(x+y)=\sinh x\cosh y+\cosh x\sinh y$.

## Derivatives

$$(\sinh x)'=\cosh x,\qquad (\cosh x)'=\sinh x.$$

(Note that unlike $(\sin)'=\cos$, $(\cos)'=-\sin$, there is no minus sign for hyperbolic functions.)

## Inverse hyperbolic functions and integrals

$\sinh$ is strictly increasing with range $\mathbb R$; its inverse $\operatorname{arsinh}$ (written $\sinh^{-1}$) has derivative

$$(\sinh^{-1}x)'=\frac1{\sqrt{1+x^2}}\quad(\text{lecture p20}).$$

Proof: let $y=\sinh^{-1}x$; then $x=\sinh y$, differentiating gives $1=\cosh y\cdot y'$, so $y'=\frac1{\cosh y}=\frac1{\sqrt{1+\sinh^2y}}=\frac1{\sqrt{1+x^2}}$.

Hence $\int\frac{dx}{\sqrt{1+x^2}}=\sinh^{-1}x+C=\ln(x+\sqrt{1+x^2})+C$. This agrees with the hyperbolic treatment of $\int\frac{dx}{\sqrt{a^2+x^2}}$ in [trigonometric substitution](../integral-tech/trig-sub.md).

!!! note "Lecture reference"
    L27 §3.4.2: definitions (p3), identities and derivatives, inverse hyperbolic derivative (p20), Example 2.3.26 (p34).
