# Selected Q&A for this theme

> Theme: Derivatives and Differentials · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-local-extremum-tests"></a>

## Q1. How does the lecture prove that a point is a local extremum? Can I just compute the second derivative?

You can, but the second-derivative test is not omnipotent. Four routes:

1. **Definition**: find an open interval $I$ on which $f(x)\le f(c)$ (or $\ge$) for all $x\in I$.
2. **Sign change of $f'$** (Prop 1.2.9): $f'$ changing from $-$ to $+$ gives a minimum, from $+$ to $-$ a maximum; no sign change means no extremum. Only requires differentiability near $c$; **also works at corners**.
3. **Second-derivative test** (Thm 1.2.10): requires $f''$ continuous on an open interval containing $c$ **and $f'(c)=0$**; $f''(c)>0\Rightarrow$ minimum, $f''(c)<0\Rightarrow$ maximum, and $f''(c)=0$ is **inconclusive** ($x^3,x^4,-x^4$ at $0$ give non-extremum, minimum, maximum respectively).
4. **First locate candidates** (Fermat): an interior extremum must be a critical point ($f'(c)=0$ or $f'(c)$ undefined).

Note: if $f'(c)$ does not exist, the second-derivative test cannot even be applied; one must use the definition or the sign change of $f'$.

> Related topic: [Derivatives and Differentials · Monotonicity: first and second derivative tests](monotonicity.md) · asked 2026-10-08

<a id="qa-constant-derivative"></a>

## Q2. If $f'(x)=0$, can I directly conclude that $f(x)$ is constant?

Yes, if $f'(x)=0$ at **every point** of **one interval** — this is Corollary 1.2.8, proved by contradiction with MVT: if $f(a_1)\neq f(b_1)$, MVT gives $f'(\xi)=\frac{f(b_1)-f(a_1)}{b_1-a_1}\neq0$, contradiction.

Three hypotheses: (1) the domain must be connected (an interval); on $\mathbb R\setminus\{0\}$, $f=0\,(x<0)$, $f=1\,(x>0)$ has $f'\equiv0$ yet is not constant (different constants on different branches); (2) it must vanish at every point, not just at isolated points ($x^3$ at $0$); (3) the conclusion holds only on that interval.

> Related topic: [Derivatives and Differentials · Rolle, Lagrange and Cauchy mean value theorems](mvt.md) · asked 2026-10-08

<a id="qa-fpp-nonneg-monotone"></a>

## Q3. How does $f''\ge0$ imply that $f'$ is increasing?

Apply MVT once to $f'$: take any $\alpha<\beta$; on $[\alpha,\beta]$, $f'$ is continuous and differentiable inside, so

$$f'(\beta)-f'(\alpha)=f''(\xi)(\beta-\alpha)\ge0,\qquad \xi\in(\alpha,\beta).$$

Hence $f'(\alpha)\le f'(\beta)$.

Note it is **MVT applied to $f'$**, not to $f$. The strict version $f''>0$ (except at finitely many points) cannot be used directly this way, because $\xi$ might land on an exceptional point; the lecture instead uses the $\varepsilon$-perturbation $g_\varepsilon(x)=f(x)+\varepsilon x^2$ (L12 p51) to make $g_\varepsilon''>0$ everywhere and then takes a limit.

> Related topic: [Derivatives and Differentials · Convexity, concavity and inflection points](convexity.md) · asked 2026-10-14

<a id="qa-increasing-terminology"></a>

## Q4. So does "increasing" mean non-strictly increasing by default?

In the actual usage of this lecture and in mainstream modern convention: **yes**. `increasing` / `non-decreasing` means $x_1<x_2\Rightarrow f(x_1)\le f(x_2)$ (weak); strict monotonicity is written `strictly increasing` ($<$).

However, L12 p3–p4 also notes that in Thomas's textbook "increasing" means strictly increasing, so there are two conventions. In exams the safest thing is to write the inequality itself rather than the adjective: state clearly whether you are proving $f(x_1)\le f(x_2)$ or $<$.

> Related topic: [Derivatives and Differentials · Monotonicity: first and second derivative tests](monotonicity.md) · asked 2026-10-14

<a id="qa-derivative-oscillation"></a>

## Q5. If the derivative oscillates, must the original function also oscillate?

It depends on whether $f'$ **changes sign**. The criterion is not oscillation itself but whether it crosses zero:

- **Sign-changing oscillation** (positive and negative back and forth) $\Rightarrow$ $f$ is certainly not monotone: it rises and falls infinitely often. This follows from the contrapositive of Exercise 1.2.34 ($f'>0\Rightarrow$ strictly increasing).
- **No sign change but no limit** (e.g. $f'(x)=2+\sin(1/x)\ge1$) $\Rightarrow$ the function can still be strictly monotone. Explicit example $f(x)=x(2+\sin\ln|x|)$ has $f'(x)=2+\sin\ln|x|+\cos\ln|x|\in[2-\sqrt2,2+\sqrt2]\subset(0,\infty)$, yet $f'$ oscillates infinitely near $0$.

Also, derivatives have the Darboux intermediate value property, so they cannot have jump discontinuities; a discontinuity of $f'$ can only occur by oscillation.

> Related topic: [Derivatives and Differentials · Derivative limits and MVT proof problems](derivative-mvt-ex.md) · asked 2026-10-14

<a id="qa-inverse-zero-derivative"></a>

## Q6. If $f'$ is zero somewhere, isn't the inverse function non-differentiable there?

Yes. The inverse-function formula $(f^{-1})'(y)=\dfrac1{f'(x)}$ ($y=f(x)$) requires $f'(x)\neq0$. For example $f(x)=x^3$ has $f'(0)=0$; its inverse $x^{1/3}$ has a vertical tangent at $0$ and is not differentiable there. For $f(x)=x^2$, it is not even one-to-one near $0$, so there is no inverse at all.

Only when $f'(a)\neq0$ and $f'$ is continuous nearby does the inverse-function theorem give a local guarantee.

> Related topic: [Transcendental Functions · Inverse functions and their derivatives](../transcendental/inverse-function.md) · asked 2026-11-05

<a id="qa-critical-point"></a>

## Q7. Is a critical point a point where the derivative is zero or does not exist?

Yes. An interior point $c$ of the domain with $f'(c)=0$ or $f'(c)$ undefined is called a critical point.

Two additions: endpoints of an interval are not critical points, but must be checked separately when optimizing; being critical is only a necessary condition for a possible extremum, not sufficient ($f(x)=x^3$ has $f'=0$ at $0$ yet no extremum).

> Related topic: [Derivatives and Differentials · Extrema and Fermat's theorem](extremum-fermat.md) · asked 2026-10-26

<a id="qa-strict-convex-zero"></a>

## Q8. Does "strictly convex" allow $f''=0$ at finitely many points?

Yes. Prop 1.2.11: if $f''(x)>0$ on an interval **except at finitely many points**, then $f$ is strictly convex. Standard example $f(x)=x^4$: $f''=12x^2$ vanishes at $0$, yet $x^4$ is strictly convex.

Mechanism: $f''\ge0\Rightarrow f'$ is increasing; if $f''$ vanishes only at finitely many points, then for $a<b$, $f'(b)-f'(a)=\int_a^b f''>0$ (otherwise $f''\equiv0$ on $(a,b)$, contradicting finitely many zeros), so $f'$ is strictly increasing and $f$ is strictly convex. The borderline is that $f''=0$ must not fill a whole subinterval (then that piece is a straight line); this condition is only sufficient, not necessary.

> Related topic: [Derivatives and Differentials · Convexity, concavity and inflection points](convexity.md) · asked 2026-10-29

<a id="qa-strict-increasing-finite-zero"></a>

## Q9. Does $f'(x)=0$ at finitely many points still count as strictly increasing? How do I use MVT to prove the zero is unique in that case?

Yes: if $f'\ge0$ and $f'=0$ only at finitely many points, then $f$ is strictly increasing.

You **cannot** just apply MVT once on $[a,b]$ and be done — the intermediate point $\xi$ might land exactly on one of those zeros, giving only $f(b)\ge f(a)$. Two correct steps: (1) by MVT (or the monotonicity criterion for $f'\ge0$), $f$ is non-decreasing; (2) by contradiction: if some $a<b$ has $f(a)=f(b)$, then for $x\in[a,b]$, $f(a)\le f(x)\le f(b)=f(a)$, so $f$ is constant on $[a,b]$, hence $f'\equiv0$ on $(a,b)$ (infinitely many zeros), contradiction. So $f$ is strictly increasing.

Strictly increasing $\Rightarrow$ injective $\Rightarrow$ at most one zero (together with IVT, exactly one if one exists).

> Related topic: [Derivatives and Differentials · Monotonicity: first and second derivative tests](monotonicity.md) · asked 2026-10-29
