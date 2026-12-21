# Rolle, Lagrange and Cauchy mean value theorems

> Theme: Derivatives and Differentials · Mean value theorems

## The three mean value theorems

The mean value theorems link "local information about the derivative" with "global change of function values", and they are the core of the theory of calculus.

**Rolle's theorem (Thm 1.2.6)** If $f$ is continuous on $[a,b]$, differentiable on $(a,b)$, and $f(a)=f(b)$, then there exists $\xi\in(a,b)$ with $f'(\xi)=0$.

Geometrically: on a smooth curve whose endpoints have the same height, some point in between must have a horizontal tangent. The proof uses EVT: $f$ attains its maximum and minimum on the interval; if both are equal then $f$ is constant (derivative $0$ everywhere); otherwise an extremum is attained in the interior, and Fermat's theorem makes the derivative zero there.

![Mean value theorem](../assets/figs/mvt.svg)

**Lagrange's mean value theorem (Thm 1.2.7)** If $f$ is continuous on $[a,b]$ and differentiable on $(a,b)$, then there exists $\xi\in(a,b)$ such that

$$f(b)-f(a)=f'(\xi)(b-a).$$

That is, "the average rate of change over the whole interval $\frac{f(b)-f(a)}{b-a}$ equals the instantaneous rate of change at some point". The proof is a clever application of Rolle: construct $F(x)=f(x)-\frac{f(b)-f(a)}{b-a}(x-a)$; then $F(a)=F(b)=0$, so Rolle gives $F'(\xi)=0$, which is the claim.

**Corollary (Cor 1.2.8)** If $f'\equiv0$ on an interval, then $f$ is constant. This is a direct application of Lagrange's theorem and the basis for uniqueness when "recovering a function from its derivative".

## Cauchy's mean value theorem

**Theorem (Thm 2.4.1)** If $f,g$ are continuous on $[a,b]$, differentiable on $(a,b)$, and $g'(x)\ne0$ there, then there exists $\xi\in(a,b)$ such that

$$\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(\xi)}{g'(\xi)}.$$

Taking $g(x)=x$ recovers Lagrange. Cauchy's theorem is the direct basis for [L'Hôpital's rule](../lhopital-taylor/lhopital.md) and for the [Lagrange remainder in Taylor's formula](../lhopital-taylor/taylor-lagrange.md). Its proof again constructs an auxiliary function and uses Rolle: $F(x)=[f(b)-f(a)]g(x)-[g(b)-g(a)]f(x)$.

## Examples of use

Examples 1.2.29 and 1.2.31 in the lecture use mean value theorems to count roots: $x^{100}=x+1$ has exactly one root, and $\sin x=x^2$ has exactly two roots. The pattern is "assume two roots $\to$ Rolle gives an interior zero of the derivative $\to$ but the derivative has too few zeros $\to$ contradiction".

!!! note "Lecture reference"
    L11 §2.5: Rolle (p42), Lagrange (p54), Cor 1.2.8 (p56); L28 §4.1.1: Cauchy MVT Thm 2.4.1 (p3).
