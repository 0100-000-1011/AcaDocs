# Selected Q&A for this theme

> Theme: Limits and Continuity · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-nohopital-trig"></a>

## Q1. Without L'Hôpital, using only $|\sin x|\le|x|$, how do you compute $\lim_{x\to0}\dfrac{\cos2x-4\cos x+3}{x^4}$?

The numerator is a perfect square: $\cos2x-4\cos x+3=2(\cos x-1)^2=2(1-\cos x)^2$, so the expression equals $2\left[\dfrac{1-\cos x}{x^2}\right]^2$.

Then use $1-\cos x=2\sin^2\frac x2$: $\dfrac{1-\cos x}{x^2}=\dfrac12\left(\dfrac{\sin(x/2)}{x/2}\right)^2\to\dfrac12$. Here $\frac{\sin t}{t}\to1$ follows from squeezing $1-\frac{t^2}{2}\le\cos t\le\frac{\sin t}{t}\le1$ (using $1-\cos t=2\sin^2\frac t2\le \frac{t^2}{2}$); only $|\sin t|\le|t|$ is used throughout.

Answer: $2\cdot(\frac12)^2=\dfrac12$.

> Related topic: [Limits and Continuity · The important limit sinθ/θ](important-limit.md) · asked 2026-10-07

<a id="qa-infinite-limit"></a>

## Q2. Does $\lim f=\infty$ count as "having a limit"? Can I write $\lim_{x\to0^+}\frac1x=\infty$ directly?

In this course, **no**. "The limit exists" always means the limit is some finite real number $L$; $\lim f=+\infty$ is a **notation** describing a mode of divergence, with its own definition: for every $M>0$ there is $\delta>0$ such that $0<|x-c|<\delta\Rightarrow f(x)>M$ (L6).

So it is legitimate to write $\lim_{x\to0^+}\frac1x=+\infty$, but if a question asks "does the limit exist?", the answer is **No** (Lecture 1 p36 says explicitly that $1/x$ at $0$ has no limit; L2 p39–45 proves it rigorously by contradiction). Similarly $f'(0)=\infty$ is also described as "the derivative does not exist".

> Related topic: [Limits and Continuity · Infinite limits and asymptotes](infinity-asymptote.md) · asked 2026-10-07

<a id="qa-limit-everywhere-discontinuous"></a>

## Q3. Does there exist a function that has a limit at every point but is not continuous?

Yes. The simplest is a removable discontinuity: $f(0)=1$, and $f(x)=0$ for $x\neq0$. The limit exists at every point (at $x=0$, $\lim_{x\to0}f(x)=0$; elsewhere the limit is the function value), yet $f$ is not continuous at $0$ because the limit $0\neq f(0)$.

More generally, any function whose discontinuities are all removable has this property. If one also requires "the limit equals the function value", that is precisely the definition of continuity, and no exceptions remain.

> Related topic: [Limits and Continuity · Definition of continuity and discontinuity points](continuity-def.md) · asked 2026-10-26

<a id="qa-sequential-continuity"></a>

## Q4. What does "sequential criterion for limits and continuity" mean?

It refers to the **Heine sequential criterion**: $\lim_{x\to a}f(x)=L$ if and only if $f(x_n)\to L$ for every sequence with $x_n\to a$, $x_n\neq a$. And $f$ is continuous at $a$ iff $f(x_n)\to f(a)$ for every $x_n\to a$.

Its uses: (1) to prove that a limit does not exist, find two sequences giving different limits; (2) to reduce questions about function limits/continuity to sequence limits, where the algebra of sequences and the supremum theorem (monotone bounded convergence) are available.

> Related topic: [Limits and Continuity · Sequence limits and supremum theorems](sequence-limit.md) · asked 2026-10-08
