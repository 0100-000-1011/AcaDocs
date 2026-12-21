# Selected Q&A for this theme

> Theme: Improper Integrals · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-why-monotone-2515"></a>

## Q1. Why do Ex 2.5.15 / 2.5.17 insist on monotonicity? Isn't continuity/integrability enough?

Monotonicity is genuinely used in two places:

- **Ex 2.5.15** (monotone $\Rightarrow$ integrable): for equal subintervals, the oscillation is $\omega_k=g(x_k)-g(x_{k-1})$, and the Darboux gap is $\sum\omega_k\Delta x=\frac{b-a}{n}\sum(g(x_k)-g(x_{k-1}))=\frac{b-a}{n}(g(b)-g(a))\to0$; monotonicity **telescopes** the sum into the total variation. Continuous functions are also integrable, but that needs uniform continuity — a different proof.
- **Ex 2.5.17 (Bonnet)**: when $g\ge0$ is monotone, write $g$ as a decreasing weight; Abel summation (integration by parts) gives $\int_a^b fg=g(a)\int_a^\xi f$; monotonicity guarantees each weight difference $g(x_{k-1})-g(x_k)\ge0$ and bounded total variation. A merely integrable $g$ that changes sign violently need not satisfy such a bound.

> Related topic: [Integration Techniques · The second mean value formula and irrational integrands](../integral-tech/second-mvt.md) · asked 2026-12-03

<a id="qa-2516-monotone-g"></a>

## Q2. In Ex 2.5.16, $\sup fg\le\sup f\sup g$ also holds for integrable $g$; why does the theorem still require $g$ to be monotone?

The key is that the screenshot does not use "$\sup g$" but **endpoint values**: $\sup_{I_k}fg\le g(x_k)\sup_{I_k}f$ and $\inf_{I_k}fg\ge g(x_{k-1})\inf_{I_k}f$. Replacing $\sup_{I_k}g$ by $g(x_k)$ and $\inf_{I_k}g$ by $g(x_{k-1})$ is valid only when $g$ is increasing; for general $g$ one only gets $(\sup_{I_k}g)(\sup_{I_k}f)$, and when $f,g$ change sign $\sup fg\le\sup f\sup g$ is **false** (example: $f=-1,-2$ and $g=-2,-1$ on $[0,\frac12],(\frac12,1]$ give $fg\equiv2$, but $\sup f\sup g=1<2$).

Your observation is correct: as long as $g$ is integrable, $fg$ is still integrable (oscillation estimate $\omega(fg)\le\sup|f|\,\omega(g)+\sup|g|\,\omega(f)$). The theorem assumes monotonicity to pave the way for the chain of results that follows (Ex 2.5.17, 2.5.18, Dirichlet/Abel), and to produce the telescoping structure $\sum(g(x_k)-g(x_{k-1}))=g(b)-g(a)$ in the proof.

> Related topic: [Integration Techniques · The second mean value formula and irrational integrands](../integral-tech/second-mvt.md) · asked 2026-12-09

<a id="qa-integral-fg-visual"></a>

## Q3. How can I understand $\int f(x)g(x)\,dx$ visually?

Most directly: it is the signed area under the product curve $f(x)g(x)$ above the $x$-axis. But a more useful intuition treats $g$ as a **weight**:

- If $g\ge0$, then $\dfrac{\int_a^b fg}{\int_a^b g}$ is the weighted average of $f$ with weight $g$, lying between $\inf f$ and $\sup f$; positive parts get larger weight, negative parts smaller. The integral is a weighted sum.
- **Bonnet's picture**: a decreasing $g$ is like a dimmer switch, dimming from full brightness $g(a)$ at $x=a$; $\int fg=g(a)\int_a^\xi f$ says the total effect equals leaving full brightness only on the initial segment $[a,\xi]$ and switching off afterwards.
- The discrete version is the weighted average in Abel summation / staggered subtraction.

> Related topic: [Integration Techniques · The second mean value formula and irrational integrands](../integral-tech/second-mvt.md) · asked 2026-12-09

<a id="qa-delta-g-P"></a>

## Q4. Is $\Delta(g,P)$ just $g(a)-g(b)$?

No. Here $\Delta(g,P)=S(P)-s(P)=\sum_k \omega_k(g)\,\Delta x_k$ is the **Darboux gap** on the partition $P$ (upper Darboux sum minus lower Darboux sum); each term carries the subinterval width $\Delta x_k$, not the endpoint difference $g(a)-g(b)$.

It measures the oscillation-weighted sum of $g$ over small intervals. When $g$ is monotone and the partition is equidistant, $\omega_k=g(x_k)-g(x_{k-1})$, so

$$\Delta(g,P)=\frac{b-a}{n}\sum_{k=1}^n\bigl(g(x_k)-g(x_{k-1})\bigr)=\frac{b-a}{n}\bigl(g(b)-g(a)\bigr)\to0,$$

a telescoping sum; the factor $\frac{b-a}{n}$ comes from equidistant $\Delta x_k$; without that factor it would equal $g(b)-g(a)$. When $g$ is merely integrable, $\Delta(g,P)\to0$ still holds, but it is not equal to the endpoint difference.

> Related topic: [Integration Techniques · The second mean value formula and irrational integrands](../integral-tech/second-mvt.md) · asked 2026-12-09

<a id="qa-abel-transform-origin"></a>

## Q5. The proof of Ex 2.5.17 looks like staggered subtraction; how would one think of it?

Because it is exactly **summation by parts (Abel transformation)**, the discrete version of integration by parts:

$$\sum_{k=1}^n a_k b_k=A_n b_n-\sum_{k=1}^{n-1}A_k(b_{k+1}-b_k),\qquad A_k=\sum_{j\le k}a_j.$$

Motivation: when $f$ is only integrable, its local values are hard to control, but the **partial integral** $F(x)=\int_a^x f$ is bounded and well-behaved. Write $g$ as $g(a)-\sum\Delta g$, so

$$\int_a^b fg=g(a)\int_a^b f-\int_a^b F\,dg.$$

Monotonicity lets $\int_a^b F\,dg$ be controlled by a bound on $|F|$ times the total variation $g(a)-g(b)$, giving Bonnet/Dirichlet tests. This has the same origin as staggered subtraction and Dirichlet's test in series — both "replace the hard-to-control factor by partial sums, and push the variation onto the monotone weight".

> Related topic: [Improper Integrals · Dirichlet's and Abel's tests](dirichlet-abel.md) · asked 2026-12-09

<a id="qa-euler-trick"></a>

## Q6. The Euler-formula trick in Ex 2.6.1 — did it appear in the lecture before?

The complex-exponential notation $e^{i\theta}=\cos\theta+i\sin\theta$ is only used officially in the Fourier subsection of L38 (p5–6); before that the lecture had not presented "complex exponential integration" as an example. Here the use in Ex 2.6.1 is:

$$\int_0^b e^{-(a+ki)x}\,dx=\frac{1-e^{-(a+ki)b}}{a+ki}\xrightarrow{b\to\infty}\frac{1}{a+ki}\qquad(a>0),$$

then taking real/imaginary parts gives both $\int_0^\infty e^{-ax}\cos kx\,dx=\frac{a}{a^2+k^2}$ and $\int_0^\infty e^{-ax}\sin kx\,dx=\frac{k}{a^2+k^2}$.

It also works without complex exponentials: integrate $\int e^{-ax}\cos kx$ by parts twice and solve a $2\times2$ linear system for $I,J$; the result is the same but the algebra is longer. The complex exponential turns it into one exponential integral.

> Related topic: [Improper Integrals · The Fourier transform and formal inversion](fourier-transform.md) · asked 2026-12-09

<a id="qa-principal-value"></a>

## Q7. What is PV (Cauchy principal value)?

**PV** = *principal value* (Cauchy principal value). It is a convention that **assigns a value to an otherwise divergent integral by symmetric truncation**:

$$\mathrm{PV}\int_{-\infty}^{\infty}f(x)\,dx=\lim_{b\to\infty}\int_{-b}^{b}f(x)\,dx,$$

and with an interior singularity $c$, $\mathrm{PV}\int_a^b f=\lim_{\varepsilon\to0^+}\left(\int_a^{c-\varepsilon}f+\int_{c+\varepsilon}^b f\right)$, cutting the same distance on both sides so that infinities cancel symmetrically.

Key point: it is **not** an ordinary improper integral. The ordinary definition requires both tails to converge independently; $\mathrm{PV}\int x=0$ but $\int_{-\infty}^\infty x\,dx$ diverges, since another path $\int_{-b}^{2b}x\,dx=\frac32b^2\to\infty$ gives a different answer. PV depends on the symmetric convention and must be written explicitly as PV; in Fourier transforms/physics symmetric cancellation is what makes it meaningful. If the ordinary integral converges, its PV exists and equals it.

> Related topic: [Improper Integrals · Improper integrals: definition and Cauchy criterion](improper-def.md) · asked 2026-12-09

<a id="qa-fourier-inverses"></a>

## Q8. Are $F$ and $F^{-1}$ mutually inverse?

Under suitable conditions they are mutually inverse operators. With the lecture's convention

$$\mathcal F[f](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}f(x)\,dx,\qquad \mathcal F^{-1}[g](x)=\frac1{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}g(\xi)\,d\xi,$$

one has $\mathcal F^{-1}\circ\mathcal F=\mathrm{id}$ and $\mathcal F\circ\mathcal F^{-1}=\mathrm{id}$ — this is the **Fourier inversion theorem**; the factor $\frac1{2\pi}$ is exactly what makes them mutual inverses.

The formal computation $\mathcal F^{-1}[\mathcal F[f]](x)=\frac1{2\pi}\iint e^{i\xi(x-y)}f(y)\,dy\,d\xi=\int f(y)\delta(x-y)\,dy=f(x)$ uses $\frac1{2\pi}\int e^{i\xi t}d\xi=\delta(t)$, but the double integral is not absolutely convergent; conditions are needed: e.g. $f,\hat f\in L^1$ (pointwise) or $L^2$ (Plancherel sense) or the Schwartz class (absolute convergence). So it does not hold unconditionally; the lecture uses it only formally (p18 "assume convergent").

Notation note: $F^{-1}$ can also mean the reciprocal $1/F$ or the function inverse; here it is the operator inverse.

> Related topic: [Improper Integrals · The Fourier transform and formal inversion](fourier-transform.md) · asked 2026-12-09

<a id="qa-delta-sifting"></a>

## Q9. Why is $\int f(y)\delta(x-y)\,dy=f(x)$? Does this identity hold conditionally or generally?

$\delta$ is not a function; the integral cannot be read as a pointwise product. It is a distribution (generalised function). Define it via an **approximate identity**: take $\rho\ge0$, $\int\rho=1$, supported in $[-1,1]$, and $\delta_\varepsilon(u)=\rho(u/\varepsilon)/\varepsilon$; then $\int\delta_\varepsilon=1$, and

$$\int f(y)\delta_\varepsilon(x-y)\,dy=\int f(x+\varepsilon s)\rho(-s)\,ds\xrightarrow{\varepsilon\to0}f(x)\int\rho(-s)\,ds=f(x)$$

($f$ continuous at $x$, kernel support fixed bounded, uniform estimate). So $\int f(y)\delta(x-y)dy$ is shorthand for this limit.

**Scope**: as a distributional pairing $\langle\delta_x,f\rangle=f(x)$, it is an **exact identity** for $f$ in the domain (continuous/test functions), independent of the kernel $\rho$. Conditions concern the class of $f$: at a jump it gives $(f(x^+)+f(x^-))/2$ (depends on a symmetric kernel), for an $a.e.$ function it is meaningless, and $\delta\cdot\delta$ is undefined. It also corresponds to the convolution unit and $F[\delta]=1$.

> Related topic: [Improper Integrals · The Dirac δ distribution and the sifting property](delta-distribution.md) · asked 2026-12-09

<a id="qa-ex267"></a>

## Q10. Does Ex 2.6.7(b) imply the hypothesis of (a), so that the conclusion of (a) can be used directly?

Yes, and the proof of (b) is exactly (a) + FTC.

- **(a)**: if $\lim_{x\to\infty}f(x)=A$ exists and $\int_a^\infty f$ converges, then $A=0$ (otherwise $f$ eventually stays away from $0$ and the integral diverges).
- **(b)**: let $f\in C^1$ and suppose both $\int_a^\infty f$ and $\int_a^\infty f'$ converge. By FTC, for each finite $b$, $\int_a^b f'=f(b)-f(a)$; letting $b\to\infty$ gives $\lim_{b\to\infty}f(b)=f(a)+\int_a^\infty f'=:A$, so the hypothesis of (a) holds, and (a) gives $A=0$.

Caution: $\int f'$ converging alone does not give $A=0$ ($f\equiv1$ has $\int f'=0$ but $A=1$, $\int f$ diverges); (b) also needs $\int f$ to converge. $C^1$ ensures FTC applies.

> Related topic: [Improper Integrals · Properties of improper integrals](improper-props.md) · asked 2026-12-09

<a id="qa-searrow-notation"></a>

## Q11. What does the $\searrow$ arrow mean?

$b_n\searrow 0$ reads "**decreases monotonically to $0$**": one symbol contains two facts, $b_1>b_2>\cdots>0$ and $\lim b_n=0$. Similarly $a_n\nearrow L$ means increases monotonically to $L$; $\uparrow,\downarrow$ are also used this way.

In Leibniz's test, $b_n\searrow0$ is exactly the three conditions "positive terms, decreasing, tending to $0$" needed for $\sum(-1)^{n-1}b_n$ to converge. For example $b_n=\ln(1+\frac1n)\searrow0$, so $\sum(-1)^{n-1}b_n$ converges while $\sum b_n$ diverges ($b_n\sim1/n$); hence the former is conditionally convergent.

> Related topic: [Improper Integrals · Series tests: Leibniz, rearrangement, Dirichlet/Abel](series-tests.md) · asked 2026-12-09

<a id="qa-f-vs-f2-exercise-265"></a>

## Q12. Exercise 2.6.5: Let $f$ be continuous and non-negative on $[a,\infty)$. (a) Does convergence of $\int_a^\infty f(x)\,dx$ imply convergence of $\int_a^\infty \vert f(x)\vert^2\,dx$? (b) Does the converse implication hold?

**Both answers are No.** Since $f\ge0$, $\vert f\vert=f$ and $\vert f\vert^2=f^2$. The two failures have different mechanisms: (b) fails by *thin spreading* (decay too slow), (a) fails by *concentration* (finite area built from spikes of unbounded height).

**(a) No. Counterexample: a sequence of tent spikes.** On $[2,\infty)$, for each integer $n\ge2$ put a triangle of height $n$ over $[n-\frac1{n^3},\,n+\frac1{n^3}]$:

$$f(x)=n\bigl(1-n^3\vert x-n\vert\bigr)\ \ (\vert x-n\vert\le\tfrac1{n^3}),\qquad f(x)=0\ \text{otherwise}.$$

$f$ is continuous and non-negative, and the supports are pairwise disjoint (the $n=2$ support ends at $1.875$, while the $n=3$ support starts near $2.963$). Each triangle has area $\frac12\cdot\frac{2}{n^3}\cdot n=\frac1{n^2}$, so

$$\int_2^\infty f\,dx=\sum_{n\ge2}\frac1{n^2}<\infty,\qquad \int_2^\infty f^2\,dx=\sum_{n\ge2}\frac12\cdot\frac{2}{n^3}\cdot n^2=\sum_{n\ge2}\frac1n=+\infty.$$

Root cause: on an unbounded interval, $\int f<\infty$ **does not force $f$ to be bounded**. If one adds the hypothesis "$f$ bounded ($f\le M$)", then $f^2\le Mf$ and (a) becomes true; on a closed bounded interval continuity gives boundedness for free, so (a) can only fail on an infinite interval.

**(b) No. Counterexample: $f(x)=\frac1x$ on $[1,\infty)$.**

$$\int_1^\infty\frac{dx}{x^2}=1<\infty,\qquad \int_1^\infty\frac{dx}{x}=\lim_{R\to\infty}\ln R=+\infty.$$

More generally, for $f(x)=x^{-p}$: $\int f^2$ converges $\iff 2p>1\iff p>\frac12$, whereas $\int f$ converges $\iff p>1$. Every $\frac12<p\le1$ separates the two statements. So the hypothesis of (b) only gives "decay faster than $x^{-1/2}$", short of the "faster than $x^{-1}$" that $\int f$ needs. On a finite interval $[a,b]$ this implication cannot fail: Cauchy–Schwarz gives $\int_a^b f\le\bigl(\int_a^b f^2\bigr)^{1/2}(b-a)^{1/2}$.

**One-line summary**: (a) fails via concentration (heights $\to\infty$, widths shrinking faster); (b) fails via spreading (bounded yet slowly decaying). On an exam, give these two explicit counterexamples, verify continuity, and add that on a finite interval both directions hold (boundedness / Cauchy–Schwarz); the failure comes solely from infinite measure.

> Related topic: [Improper Integrals · Improper integrals: definition and Cauchy criterion](improper-def.md) · asked 2026-12-20

<a id="qa-limit-zero-vs-integral-exercise-266"></a>

## Q13. Exercise 2.6.6: Let $f$ be continuous and non-negative on $[a,\infty)$. (a) Does convergence of $\int_a^\infty f$ imply $\lim_{x\to\infty} f(x)=0$? (b) Does $\lim_{x\to\infty} f(x)=0$ imply convergence of $\int_a^\infty f$? (c) Give a continuous positive function on $[a,\infty)$ such that $\int_a^\infty f$ converges, yet $\lim_{x\to\infty} x^p f(x)=\infty$ for every $p>1$.

**(a) No, (b) No, (c) $f(x)=\dfrac1{x(\ln x)^2}$ on $[e,\infty)$.**

**(a) No: the integral only sees area, it does not force values to go to $0$.** On $[2,\infty)$, for each integer $n\ge2$ put a height-$1$ triangle on $[n-\frac1{n^2},\,n+\frac1{n^2}]$:

$$f(x)=\max\bigl(0,\;1-n^2\vert x-n\vert\bigr).$$

The supports are pairwise disjoint and each triangle has area $\frac12\cdot\frac{2}{n^2}\cdot1=\frac1{n^2}$, so $\int_2^\infty f=\sum_{n\ge2}\frac1{n^2}<\infty$; but $f(n)=1$ for every $n$, so $\lim_{x\to\infty}f(x)$ does not exist (in particular it is not $0$). (With height $n$ and half-width $1/n^3$ this is the 2.6.5(a) counterexample: $f(n)=n\to\infty$, also refuting boundedness.) Contrast: for a non-negative series, $\sum a_n<\infty$ forces $a_n\to0$ ($a_n=S_n-S_{n-1}$); the continuous version fails because integrability does not control pointwise values.

**(b) No: $f\to0$ gives no decay rate.** $f(x)=\frac1x$ on $[1,\infty)$ tends to $0$, yet $\int_1^\infty\frac{dx}{x}=\infty$; more generally $x^{-p}$ diverges for every $0<p\le1$. To force convergence one needs faster than $x^{-1}$, e.g. $f\le Cx^{-q}$ with $q>1$ eventually.

**Together with Exercise 2.6.7(a)**: if $\lim_{x\to\infty}f$ exists and $\int f$ converges, the limit must be $0$. Part 2.6.6(a) shows the limit need not exist; 2.6.6(b) shows a zero limit is not sufficient — "$f\to0$" is neither necessary nor sufficient for convergence.

**(c) $f(x)=\dfrac1{x(\ln x)^2}$ on $[e,\infty)$.**
- Continuous and positive ($x\ge e\Rightarrow\ln x\ge1$).
- $\displaystyle\int_e^R\frac{dx}{x(\ln x)^2}=\left[-\frac1{\ln x}\right]_e^R=1-\frac1{\ln R}\to1<\infty$.
- For any $p>1$: $\displaystyle x^p f(x)=\frac{x^{p-1}}{(\ln x)^2}\to+\infty$, since $p-1>0$ and powers beat logarithms.
It sits on the boundary $x^{-1}$ of the $p$-test and gains just enough area from $(\ln x)^{-2}$; $\int x^{-1}(\ln x)^{-q}$ converges iff $q>1$, so this decays slower than every $x^{-p}$ with $p>1$.

> Related topic: [Improper Integrals · Improper integrals: definition and Cauchy criterion](improper-def.md) · asked 2026-12-20

<a id="qa-continuity-already-in-265-266"></a>

## Q14. If I add the condition "$f$ is continuous" to 2.6.5 and 2.6.6, do the conclusions change?

**No — both exercises already assume $f$ is continuous and non-negative on $[a,\infty)$** (L39 p19–p20), and every counterexample already is continuous (indeed positive):
- 2.6.5(a) tents $f(x)=n(1-n^3\vert x-n\vert)$ on $\vert x-n\vert\le n^{-3}$: piecewise linear, dropping to $0$ at the support endpoints, hence continuous and non-negative;
- 2.6.5(b) $1/x$ on $[1,\infty)$ and 2.6.6(c) $1/(x\ln^2x)$ on $[e,\infty)$: continuous and positive;
- 2.6.6(a) height-$1$, width-$2/n^2$ tents: continuous and non-negative; 2.6.6(b) is again $1/x$.
So all answers remain **No**. Continuity is a pointwise regularity condition; it cannot prevent "area concentrated into spikes" or "globally too slow decay" — the obstruction is **infinite measure plus the fact that integrability controls neither pointwise values nor decay rate**, not lack of continuity.

**Extra conditions that do flip the answers**:
- 2.6.5(a): $f$ bounded ($f\le M\Rightarrow f^2\le Mf$), or $f$ decreasing (then $xf(x)\to0\Rightarrow f^2\le\varepsilon f/a$).
- 2.6.5(b): a finite interval (Cauchy–Schwarz); on an infinite interval no simple boundedness-type fix exists ($1/x$ is already bounded).
- 2.6.6(a): $\lim_{x\to\infty}f$ **exists** suffices (2.6.7(a): convergence + limit exists $\Rightarrow$ limit is $0$); or $f$ monotone (forces the limit to exist).
- 2.6.6(b): quantitative decay, e.g. $0\le f\le Cx^{-q}$ eventually with $q>1$; "$f\to0$" or "$f$ continuous" alone does not suffice.

> Related topic: [Improper Integrals · Improper integrals: definition and Cauchy criterion](improper-def.md) · asked 2026-12-20

<a id="qa-cs-b-implies-a-exercise-269"></a>

## Q15. In Exercise 2.6.9, can part (b) imply part (a)?

**Yes.** Given that $\int_a^\infty\vert f\vert^2$ and $\int_a^\infty\vert g\vert^2$ converge, set $C=\int_a^\infty\vert f\vert^2\cdot\int_a^\infty\vert g\vert^2<\infty$.

1. Cauchy–Schwarz on the finite interval $[a,b]$ ($f,g$ continuous, so these are ordinary integrals):

$$\left(\int_a^b\vert fg\vert\right)^2\le\int_a^b\vert f\vert^2\int_a^b\vert g\vert^2\le\int_a^\infty\vert f\vert^2\int_a^\infty\vert g\vert^2=C.$$

2. Hence $F(b)=\int_a^b\vert fg\vert$ is increasing in $b$ and bounded above by $\sqrt C$; therefore $\lim_{b\to\infty}F(b)$ exists and is $\le\sqrt C$ — this is exactly (a), convergence of $\int_a^\infty\vert fg\vert$ (bounded monotone functions have a limit at $\infty$; or cite Prop 2.6.6 / MCT).
3. Letting $b\to\infty$ in step 1 (now that (a) supplies the left-hand limit) gives (b): $\left(\int_a^\infty\vert fg\vert\right)^2\le\int_a^\infty\vert f\vert^2\int_a^\infty\vert g\vert^2$. The inequality in (b) is precisely the uniform bound that proves (a): (b) $\Rightarrow$ (a).

If the integral $\int_a^\infty\vert fg\vert$ in (b) is read as an extended improper integral with values in $[0,+\infty]$, the right side finite makes the left side $+\infty$ impossible, so (a) follows at once. (b) is strictly stronger than (a): it is (a) with the sharp constant.

**Shorter alternative for (a)**: $\vert fg\vert\le\frac12(\vert f\vert^2+\vert g\vert^2)$ pointwise, so comparison gives $\int_a^\infty\vert fg\vert\le\frac12\left(\int\vert f\vert^2+\int\vert g\vert^2\right)<\infty$. This yields a sum bound, not the product bound (b) — the latter needs Cauchy–Schwarz.

**Consistent with 2.6.5(b)**: a single $f\in L^2$ need not lie in $L^1$ ($1/x$), but the product of **two** $L^2$ functions is always in $L^1$.

> Related topic: [Improper Integrals · Comparison tests and p-integrals](comparison-tests.md) · asked 2026-12-20

<a id="qa-minkowski-from-cs-exercise-269c"></a>

## Q16. If we square both sides of Ex. 2.6.9(c) and subtract $\int\vert f\vert^2+\int\vert g\vert^2$, we get LHS $\le0$ and RHS $\ge0$ — isn't that too easy?

**Squaring and subtracting is valid, but "the LHS is $\le0$" is not.** Write $\|h\|_2=\left(\int_a^\infty\vert h\vert^2\right)^{1/2}$.

Both sides are non-negative, so squaring is equivalent to

$$\|f-g\|_2^2\le\bigl(\|f\|_2+\|g\|_2\bigr)^2=\|f\|_2^2+\|g\|_2^2+2\|f\|_2\|g\|_2.$$

After subtracting $\|f\|_2^2+\|g\|_2^2$,

$$\text{LHS}=\|f-g\|_2^2-\|f\|_2^2-\|g\|_2^2=-2\int_a^\infty\mathrm{Re}(f\bar g)\,dx,\qquad \text{RHS}=2\|f\|_2\|g\|_2\ge0.$$

The LHS has **no fixed sign**: it equals $-2\int\mathrm{Re}(f\bar g)$, which is $\le0$ only when $\int\mathrm{Re}(f\bar g)\ge0$ (e.g. $f,g\ge0$). Counterexample to that claim: $g=-f$ gives $\|f-g\|_2^2=4\|f\|_2^2$, so LHS $=+2\|f\|_2^2>0$, RHS $=2\|f\|_2^2$ — equality, still true, but not via "LHS $\le0\le$ RHS".

What remains to prove is exactly the lower half of Cauchy–Schwarz:

$$\int_a^\infty\mathrm{Re}(f\bar g)\,dx\ge-\|f\|_2\|g\|_2,$$

which follows from $\left\vert\int_a^\infty f\bar g\,dx\right\vert\le\int_a^\infty\vert f\vert\,\vert g\vert\,dx\le\|f\|_2\|g\|_2$, the last step being (b). So **(b) (C–S) $\Rightarrow$ (c) (triangle inequality) in three lines** — it is supposed to be easy: this is Minkowski, a standard corollary of C–S, and the three parts are arranged as "integrability → C–S → triangle".

**For $f,g\ge0$ your shortcut works**: $\int\mathrm{Re}(f\bar g)\ge0\Rightarrow\|f-g\|_2^2\le\|f\|_2^2+\|g\|_2^2\le(\|f\|_2+\|g\|_2)^2$. In general $f,g$ may change sign, the cross term may be negative, and the absolute-value bound from (b) is needed. The $\ell^2$ series version (p28) is the same with discrete C–S.

> Related topic: [Improper Integrals · Comparison tests and p-integrals](comparison-tests.md) · asked 2026-12-20
