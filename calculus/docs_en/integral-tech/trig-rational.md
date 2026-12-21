# Rationalizing trigonometric integrands

> Theme: Integration Techniques · Other techniques

## Integrating rational functions of trigonometric functions

Integrals of the form $\int R(\sin x,\cos x)\,dx$ ($R$ rational) can always be turned into integrals of rational functions by substitution, then handled by [partial fractions](partial-fractions.md). The lecture gives three levels of substitution, to be chosen by "the simpler the better".

## Conclusion 2.5.2: odd in one variable

If $R$ is **odd in $\sin x$** (i.e. $R(-\sin x,\cos x)=-R(\sin x,\cos x)$), take $t=\cos x$ ($dt=-\sin x\,dx$) to get a rational function. If odd in $\cos x$, take $t=\sin x$.

The principle: oddness guarantees $R(\sin x,\cos x)=R_1(\cos x)\cdot\sin x$ (in a suitable sense), so $dx$ pairs with $\sin x$ to give $\sin x\,dx=-dt$.

## Conclusion 2.5.3: invariant under simultaneous sign change

If $R(-\sin x,-\cos x)=R(\sin x,\cos x)$ (numerator and denominator have the same total degree/parity in $(\sin,\cos)$), take $t=\tan x$ ($dx=\frac{dt}{1+t^2}$, $\sin^2x=\frac{t^2}{1+t^2}$, etc.) to get a rational function.

## Conclusion 2.5.4: the universal substitution

Without the above symmetries, use the **universal half-angle substitution** $t=\tan\frac x2$:

$$\sin x=\frac{2t}{1+t^2},\qquad \cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.$$

These turn $\sin x,\cos x,dx$ all into rational expressions in $t$, so **every** $R(\sin x,\cos x)$ can in principle be integrated. The drawback is that the degree in $t$ may be high and the computation tedious, so try the first two first.

## Examples

Example 2.5.11(a) in the lecture, $\int\frac{\sin x\,dx}{\cos x\sqrt{1+\sin^2x}}$: the integrand is odd in $\sin x$ (the numerator has $\sin x\,dx$), so take $t=\cos x$ then $u=\sqrt2/t$. (b) $\int\frac{dx}{\sin^4x+\cos^4x}$: even in both, so take $t=\tan x$ + partial fractions.

Example 2.5.12 uses $t=\tan\frac x2$ for $\int\frac{1+\sin x}{\sin x(1+\cos x)}dx$, etc.

!!! note "Lecture reference"
    L36 §5.3.4: Conclusions 2.5.2/2.5.3/2.5.4 with proofs (p4–30), Ex 2.5.11 (p31–40), Ex 2.5.12 (p41–49).
