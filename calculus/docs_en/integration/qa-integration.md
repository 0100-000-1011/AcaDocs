# Selected Q&A for this theme

> Theme: Integration · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-by-parts-definite"></a>

## Q1. Can integration by parts be written in definite-integral form?

Yes, and the definite-integral form is cleaner: for $f,g\in C^1[a,b]$,

$$\int_a^b f(x)g'(x)\,dx=\Big[f(x)g(x)\Big]_a^b-\int_a^b f'(x)g(x)\,dx.$$

This follows by integrating the product rule $(fg)'=f'g+fg'$ on $[a,b]$ and using FTC; the $u,v$ notation is $\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du$.

The indefinite form has families of antiderivatives on both sides (up to constants); the definite form has definite numbers on both sides, and the boundary term $[fg]_a^b$ must be computed explicitly — this is also the root of the "constants cancel to give 0=1 paradox" in indefinite integrals.

> Related topic: [Integration · Integration by parts](by-parts.md) · asked 2026-10-28

<a id="qa-ftc-two-parts"></a>

## Q2. Is the use of FTC just computing an antiderivative and substituting the endpoints?

Not only — that is only **Part II** of FTC: $\int_a^b F'(t)\,dt=F(b)-F(a)$.

**Part I** (FTC1): $\dfrac{d}{dx}\displaystyle\int_a^x f(t)\,dt=f(x)$ ($f$ continuous). It has three kinds of uses: (1) differentiating variable-upper-limit integrals and their composite forms $\frac{d}{dx}\int_a^{u(x)}f=f(u)u'$, even when $f$ has no elementary antiderivative (such as $\sin t^2$); (2) guaranteeing that every continuous function has an antiderivative (the variable-limit integral is one); (3) continuity/monotonicity/limits of functions defined by integrals.

FTC2 is "integration undoes differentiation"; FTC1 is "differentiation undoes integration"; together they make up the Fundamental Theorem of Calculus.

> Related topic: [Integration · The Fundamental Theorem of Calculus (FTC)](ftc.md) · asked 2026-10-28

<a id="qa-variable-upper-integral"></a>

## Q3. Where did we learn to differentiate integrals with variable limits?

In L18: Thm 2.1.12 (L18 p11) gives the basic case $\frac{d}{dx}\int_a^x f(t)dt=f(x)$; Exercise 2.1.24 (p30–32) gives the general formula

$$\frac{d}{dx}\int_{v(x)}^{u(x)}f(t)\,dt=f(u(x))u'(x)-f(v(x))v'(x).$$

Proof idea: let $F(x)=\int_\alpha^x f$; the integral is $F(u(x))-F(v(x))$, then apply the chain rule — no new technique, only FTC Part 1 + composite differentiation.

> Related topic: [Integration · The Fundamental Theorem of Calculus (FTC)](ftc.md) · asked 2026-10-28

<a id="qa-darboux-sums"></a>

## Q4. Which one is the Darboux sum?

It refers to the upper and lower Darboux sums on L16 p25–26: for a partition $P$, let $M_k=\sup_{I_k}f$, $m_k=\inf_{I_k}f$ ($I_k$ the $k$-th subinterval); then

$$S(P)=\sum_k M_k\Delta x_k,\qquad s(P)=\sum_k m_k\Delta x_k.$$

These correspond to the upper and lower Darboux integrals $\bar J=\inf_P S(P)$, $\underline J=\sup_P s(P)$.

Integrable $\iff \underline J=\bar J$ (Thm 2.1.3) $\iff \lim_{\|P\|\to0}(S-s)=0$ (Thm 2.1.4–2.1.5). Darboux sums are determined by the partition alone (unlike Riemann sums, which also depend on sample points), so one can take infima/suprema; they are the tool for proving integrability.

> Related topic: [Integration · Integrable and non-integrable functions, Darboux sums](integrability.md) · asked 2026-10-28

<a id="qa-discontinuous-integrable"></a>

## Q5. But how can a discontinuous function still be integrable?

Differentiation is a pointwise limit and tolerates no discontinuity; integration is an accumulated average and is very forgiving of "not too many" discontinuities. Riemann integrability only requires the function to be bounded with sufficiently few discontinuities (finitely many; countably many not accumulating into an interval), because a small piece containing a discontinuity has width $\Delta x\to0$, so its contribution to the Darboux gap $S-s$ is crushed to $0$ by the width — no matter how large the jump.

The same step function $f=\mathbf 1_{x>0}-\mathbf 1_{x<0}$: it is a legitimate integrand ($\int_{-1}^1 f=0$), yet it **cannot be the derivative of any function** (Darboux's intermediate value property forbids jumps); its variable-limit integral $F(x)=|x|-1$ is continuous everywhere, but has a corner at $0$ where $F'(0)$ does not exist.

> Related topic: [Integration · Integrable and non-integrable functions, Darboux sums](integrability.md) · asked 2026-10-29

<a id="qa-antiderivative-set"></a>

## Q6. Is the statement "the indefinite integral is the set of antiderivatives" correct?

Yes. The indefinite integral $\int f(x)\,dx$ denotes the family of all antiderivatives $F(x)+C$ of $f$ on an interval; if $F_1,F_2$ are both antiderivatives, then $(F_1-F_2)'=0$, so by Cor 1.2.8 they differ by a constant.

Distinctions: (1) the definite integral is a definite number, the indefinite integral a family of functions; (2) an integrable function need not have an antiderivative (Darboux: $f$ must be a derivative to have the intermediate value property; a step function has none); (3) on a disconnected domain the constants on different branches may differ.

> Related topic: [Derivatives and Differentials · Antiderivatives and the indefinite integral](../derivative/antiderivative.md) · asked 2026-10-29

<a id="qa-integral-function-continuity"></a>

## Q7. If $F$ is not differentiable at $0$, does that mean it need not be continuous at $0$ as an antiderivative?

No. There are two layers: an **antiderivative** must satisfy $F'=f$, and differentiability implies continuity; but the **variable-limit integral** $F(x)=\int_a^x f(t)dt$ is automatically continuous (even Lipschitz) as soon as $f$ is integrable and bounded, even if $f$ is discontinuous at $0$.

What FTC says is only: at **continuity points** of $f$, $F'=f$; at discontinuity points of $f$, $F$ still exists and is continuous, it may merely fail to be differentiable (or the derivative may not equal $f$). So "$F$ not differentiable at $0$" does not mean "$F$ may be discontinuous".

> Related topic: [Integration · The Fundamental Theorem of Calculus (FTC)](ftc.md) · asked 2026-10-15

<a id="qa-uniform-continuity-where"></a>

## Q8. Where is uniform continuity? How does it differ from ordinary continuity?

In **L16 §1.2.3** of the lecture: the definition is **Def 2.1.6** (p36, slide 45), the three counterexamples ($1/x$, $x^2$, $\sin\frac1x$) are on p37–40, and the key lemma is **Lemma 2.1.7** (p42): continuous on a closed interval $\Rightarrow$ uniformly continuous, proved on p42–46; it is then used for Thm 2.1.8 (continuous $\Rightarrow$ integrable, p47).

**The difference is the order of quantifiers**: continuity is $\forall x_0\,\forall\varepsilon\,\exists\delta(\varepsilon,x_0)$, uniform continuity is $\forall\varepsilon\,\exists\delta(\varepsilon)\,\forall x,y$ — $\delta$ must not depend on position; the same width must work on the whole domain at once. The negation is best used as: find two sequences $x_n,y_n$ with $|x_n-y_n|\to0$ but $|f(x_n)-f(y_n)|\ge\varepsilon_0$ (e.g. $x_n=\frac1n,y_n=\frac1{n+1}$ for $f=\frac1x$).

**Why it is needed**: the integrability proof needs the oscillations of all subintervals to be controlled simultaneously once the partition is fine; pointwise continuity only gives each point its own $\delta(x_0)$. On a bounded closed interval sequential compactness (Bolzano–Weierstrass or finite covers) compresses these $\delta$'s to finitely many, then take the minimum. Hence on $\mathbb R$ "bounded closed" cannot be dropped: bounded but not closed ($\sin\frac1x$ on $(0,1)$), closed but unbounded ($x^2$ on $[1,\infty)$) both fail.

Relation to Lipschitz: Lipschitz $\Rightarrow$ uniformly continuous, not conversely ($\sqrt x$ on $[0,1]$).

> Related topic: [Integration · Uniform continuity and the Heine–Cantor theorem](uniform-continuity.md) · asked 2026-12-20

<a id="qa-x2-not-counterexample"></a>

## Q9. Isn't $x^2$ not uniformly continuous on $[1,\infty)$? How could it be a counterexample?

You are right: **$x^2$ is indeed not uniformly continuous on $[1,\infty)$**, so it cannot be used to refute "not uniformly continuous means unbounded or oscillatory". The original item on the page was imprecise and has been rewritten.

**What that misconception item meant**: one cannot judge non-uniform continuity from "the graph is unbounded/oscillatory". Using $x^2$ as a counterexample was wrong — it is unbounded, smooth, and **indeed** not uniformly continuous, so it complies with the wrong statement rather than refuting it. Its real role is case (b), p37–40 of the lecture: showing that the word "**bounded**" in "bounded closed interval" of Lemma 2.1.7 cannot be dropped ($[1,\infty)$ is closed but not compact).

**Correct positive and negative examples must be listed separately**
- *Unbounded yet uniformly continuous*: $x$ on $\mathbb R$; $\sqrt x$ on $[0,\infty)$ ($|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$, take $\delta=\varepsilon^2$).
- *Bounded oscillatory yet uniformly continuous*: $\sin x$ on $\mathbb R$ ($|\sin x-\sin y|\le|x-y|$).
- *Bounded yet not uniformly continuous*: $\frac1x$ on $(0,1]$ ($x_n=\frac1n,y_n=\frac1{n+1}$); $\sin\frac1x$ on $(0,1)$.
- *Unbounded and not uniformly continuous*: $x^2$ on $[1,\infty)$ ($x_n=n,\ y_n=n+\frac1{2n}$, function-value difference $>1$).

**The reliable criterion** is still two sequences: $\exists\varepsilon_0>0$ and $x_n,y_n$ with $|x_n-y_n|\to0$ but $|f(x_n)-f(y_n)|\ge\varepsilon_0$. Derivatives give only a sufficient condition: bounded $f'$ $\Rightarrow$ Lipschitz $\Rightarrow$ uniformly continuous; unbounded $f'$ does not imply non-uniform continuity ($\sqrt x$ has unbounded derivative at $0$ yet is uniformly continuous).

> Related topic: [Integration · Uniform continuity and the Heine–Cantor theorem](uniform-continuity.md) · asked 2026-12-20

<a id="qa-derivative-unbounded-not-criterion"></a>

## Q10. Can one say: uniformly continuous $\Leftrightarrow$ there exists $x_n$ with $f'(x_n)\to\infty$?

**No.** Whether written as "uniformly continuous $\Leftrightarrow$ $\exists x_n,\ f'(x_n)\to\infty$" or used to test "not uniformly continuous", it is wrong.

**Counterexample (most direct)**: $f(x)=\sqrt x$ is uniformly continuous on $[0,1]$ (continuous on a bounded closed interval, or directly $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$), yet

$$f'(x)=\frac1{2\sqrt x}\to+\infty\quad(x\to0^+).$$

So "the derivative tends to $+\infty$ along some sequence" and uniform continuity **can hold simultaneously**; "unbounded derivative $\Rightarrow$ not uniformly continuous" is false.

**What derivatives can say (on an interval, differentiable everywhere)**:
- Bounded $f'$ $\Rightarrow$ (mean value theorem) $f$ Lipschitz on the interval $\Rightarrow$ uniformly continuous.
- Contrapositive: for $f$ **differentiable everywhere** on an interval, if it is not uniformly continuous then $|f'|$ is unbounded, i.e. $\exists x_n,\ |f'(x_n)|\to+\infty$ (note the absolute value; $f(x)=-x^2$ on $[1,\infty)$ has $f'=-2x\to-\infty$, not $+\infty$).
- But this is only "not uniformly continuous $\Rightarrow$ $|f'|$ unbounded", **not an equivalence**: the reverse arrow is refuted by $\sqrt x$. And "differentiable everywhere" cannot be dropped — continuous non-differentiable functions (e.g. a nowhere-differentiable periodic function composed with $1/x$) have no $f'$ at all, so the derivative language cannot even state this criterion, yet they can still fail uniform continuity.

**Root cause**: uniform continuity says "$|f(x)-f(y)|\to0$ uniformly over the domain as $|x-y|\to0$"; it is about differences of function values, not slopes. A large derivative only says the function is locally steep, but as long as the steepness is integrable/controllable (the vertical tangent of $\sqrt x$ at $0$), total change can still be uniformly small; while $\sin\frac1x$ fails uniform continuity on $(0,1)$ because oscillation makes the value difference always $1$, not because "the derivative $\to\infty$". To decide, still use the two sequences of the definition: $|x_n-y_n|\to0$ while $|f(x_n)-f(y_n)|\ge\varepsilon_0$.

> Related topic: [Integration · Uniform continuity and the Heine–Cantor theorem](uniform-continuity.md) · asked 2026-12-20
