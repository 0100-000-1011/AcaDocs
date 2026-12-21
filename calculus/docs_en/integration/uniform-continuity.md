# Uniform continuity and the Heine–Cantor theorem

> Theme: Integration · Definition of the definite integral and integrability

# Uniform continuity: why "continuous $\Rightarrow$ integrable" on a closed interval

## Motivation from integrability

In the Darboux-sum proof of Thm 2.1.8 (continuous $\Rightarrow$ integrable), once the partition is fine enough we need the oscillations $\omega_i=M_i-m_i$ on **every** subinterval to be below the same $\varepsilon/(b-a)$. Pointwise continuity only gives: for each $x_0$ there is its own $\delta(x_0)$. If these $\delta(x_0)$ can shrink to $0$ along the interval (as happens for $1/x$ near $0$), no single mesh width $\|P\|$ can control all subintervals at once.

**Uniform continuity** (Def 2.1.6) is exactly the condition guaranteeing that "one $\delta$ works for all points". A function continuous on a closed interval happens to have it automatically (Lemma 2.1.7, Heine–Cantor).

## Definition: the order of quantifiers

**Continuity (pointwise)** at every point $x_0\in D$:

$$\forall x_0\in D,\ \forall \varepsilon>0,\ \exists \delta=\delta(\varepsilon,x_0)>0:\quad |x-x_0|<\delta\ \Rightarrow\ |f(x)-f(x_0)|<\varepsilon .$$

**Uniform continuity** on all of $D$:

$$\forall \varepsilon>0,\ \exists \delta=\delta(\varepsilon)>0,\ \forall x,y\in D:\quad |x-y|<\delta\ \Rightarrow\ |f(x)-f(y)|<\varepsilon .$$

The whole difference lies in the order of $\forall x_0$ and $\exists\delta$: in uniform continuity $x_0$ is moved after $\exists\delta$, and one can test directly with two arbitrary points $x,y$. $\delta$ depends only on $\varepsilon$ and on the set $D$, not on position. Intuitively: the graph of $y=f(x)$, at any height and any position, changes by less than $\varepsilon$ vertically over a strip of width $\delta$ (see figure).

![Pointwise continuity versus uniform continuity](../assets/figs/uniform-continuity.svg)

## Negation: how to prove "not uniformly continuous"

Negating the definition gives a criterion that can be constructed directly:

$$\exists\varepsilon_0>0,\ \forall\delta>0,\ \exists x,y\in D:\quad |x-y|<\delta\ \text{and}\ |f(x)-f(y)|\ge\varepsilon_0 .$$

In practice one **finds two sequences** $x_n,y_n\in D$ with $|x_n-y_n|\to0$ but $|f(x_n)-f(y_n)|\ge\varepsilon_0$ throughout. The three standard counterexamples of the lecture, p37–40:

- **(a) $f(x)=1/x$ on $(0,1]$**: fix $x_0>0$; $|1/x-1/x_0|<\varepsilon$ requires $|x-x_0|<\delta<x_0^2\varepsilon$. As $x_0\to0^+$ every $\delta$ fails. Take $x_n=\frac1n,\ y_n=\frac1{n+1}$: $|x_n-y_n|\to0$ while $|f(x_n)-f(y_n)|=1$.
- **(b) $f(x)=x^2$ on $[1,\infty)$**: at $x_0$ one needs $\delta<\varepsilon/(2x_0)$, which fails as $x_0\to\infty$. Take $x_n=n,\ y_n=n+\frac1{2n}$: the distance $\to0$, while $y_n^2-x_n^2=1+\frac1{4n^2}>1$.
- **(c) $f(x)=\sin\frac1x$ on $(0,\pi)$**: the lecture takes $x_0=\frac1{2n\pi}$ ($f=0$) and $x_1=\frac1{(2n+\frac12)\pi}$ ($f=1$); the distance $\approx\frac1{4n\pi}\to0$, and the difference of function values is always $1$.

Note that the intervals in (a)(c) are not closed ($0$ is removed), and the interval in (b) is unbounded — these three counterexamples show precisely that neither word of "bounded closed" in Lemma 2.1.7 can be dropped.

## The main theorem: Heine–Cantor (Lemma 2.1.7)

**If $f$ is continuous on the bounded closed interval $I=[a,b]$, then $f$ is uniformly continuous on $I$.**

Proof (lecture p42–46, by contradiction and sequential compactness): suppose $f$ is not uniformly continuous; then there exist $\varepsilon_0>0$ and $x_n,y_n\in I$ with

$$|x_n-y_n|<\frac1n,\qquad |f(x_n)-f(y_n)|\ge\varepsilon_0 .$$

$\{x_n\}\subset I$ is bounded, so Bolzano–Weierstrass gives a convergent subsequence $x_{n_j}\to x_0$, and $I$ closed ensures $x_0\in I$. From $|x_{n_j}-y_{n_j}|<\frac1{n_j}$ we get $y_{n_j}\to x_0$. Since $f$ is continuous at $x_0$,

$$|f(x_{n_j})-f(y_{n_j})|\le|f(x_{n_j})-f(x_0)|+|f(x_0)-f(y_{n_j})|<\varepsilon_0,$$

contradicting $|f(x_{n_j})-f(y_{n_j})|\ge\varepsilon_0$.

**Why both "closed" and "bounded" are needed**:
- Bounded but not closed: $1/x$ on $(0,1]$, where $0$ is an "escape point"; $\sin(1/x)$ on $(0,1)$ cannot even be saved by boundedness.
- Closed but unbounded: $x^2$ on $[1,\infty)$.
- The essence is compactness: either use **finite covers** (choose a local $\delta$ at each point; compactness leaves finitely many, take the smallest $\delta$), or use **sequential compactness** as above; the two are the same compactness.

## Use in the integrability proof (Thm 2.1.8)

Given $\varepsilon>0$, take the uniform-continuity $\delta$ such that $|x-y|<\delta\Rightarrow|f(x)-f(y)|<\frac{\varepsilon}{b-a}$, then take a partition $P$ with $\|P\|<\delta$. On every subinterval $I_k$,

$$\omega_k=\sup_{I_k}f-\inf_{I_k}f\le\frac{\varepsilon}{b-a},$$

hence

$$S(P)-s(P)=\sum_k\omega_k\Delta x_k\le\frac{\varepsilon}{b-a}\sum_k\Delta x_k=\varepsilon .$$

By Thm 2.1.4, $f$ is integrable. This also makes clear why pointwise continuity is not enough: pointwise gives only $\delta(\varepsilon,x_0)$; compactness reduces these to finitely many and takes the $\min$, producing a uniform $\delta(\varepsilon)$.

## Relation to Lipschitz continuity and differentiability

- **Lipschitz $\Rightarrow$ uniformly continuous**: if $|f(x)-f(y)|\le L|x-y|$, take $\delta=\varepsilon/L$. In particular, bounded $f'$ $\Rightarrow$ Lipschitz $\Rightarrow$ uniform continuity.
- **The converse fails**: $\sqrt x$ is uniformly continuous on $[0,1]$ (compact interval + continuous), but $\frac{\sqrt x-0}{x-0}=\frac1{\sqrt x}$ is unbounded, so it is not Lipschitz. Uniform continuity only requires $|f(x)-f(y)|\to0$ as $|x-y|\to0$, not a linear rate.
- **Correct scope of the derivative criterion**: "$\exists x_n$ with $f'(x_n)\to+\infty$ (or $|f'(x_n)|\to+\infty$)" is **not** a criterion for uniform continuity, still less its negation. $\sqrt x$ is uniformly continuous on $[0,1]$, yet $f'(x)=\frac1{2\sqrt x}\to+\infty$ ($x\to0^+$) — unbounded derivative and uniform continuity can hold simultaneously. Only when $f$ is **differentiable everywhere** on an interval does the converse hold: bounded $f'$ $\Rightarrow$ (mean value theorem) Lipschitz $\Rightarrow$ uniform continuity; contrapositively, "not uniformly continuous $\Rightarrow$ $|f'|$ unbounded". This step relies on "differentiable everywhere + interval domain"; for non-differentiable functions $f'$ is not available, and the test returns to two sequences.
- **Uniform continuity is a global property on the set $D$**: $1/x$ is not uniformly continuous on $(0,1]$, yet is uniformly continuous on $[1,\infty)$ ($|1/x-1/y|=\frac{|x-y|}{xy}\le|x-y|$). The same formula, a different domain, a different conclusion.

## Common misconceptions

- **"continuous + bounded $\Rightarrow$ uniformly continuous"**: false. $\sin(1/x)$ is continuous and bounded on $(0,1)$ yet not uniformly continuous; bounded closed (compact) is needed.
- **"uniform continuity is a property near a point"**: false; it is a global property on $D$ and cannot be discussed at a single point.
- **"not uniformly continuous $\Leftrightarrow$ unbounded or oscillatory" (or "unbounded/oscillatory means not uniformly continuous")**: both directions are wrong. The unbounded $x$ and $\sqrt x$ are still uniformly continuous on $[0,\infty)$ ($|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$); the bounded oscillatory $\sin x$ is uniformly continuous on $\mathbb R$ ($|\sin x-\sin y|\le|x-y|$). Conversely, the bounded $\frac1x$ is not uniformly continuous on $(0,1]$. $x^2$ on $[1,\infty)$ **is indeed** not uniformly continuous, but it is there to refute the "bounded" hypothesis of Lemma 2.1.7 (case (b) above, closed but unbounded), not as an example of "reading uniform continuity off the graph" — smoothness and unboundedness are only hints; the test still returns to two sequences.
- In proofs, the choice of $x_n,y_n$ **does not require** knowing an explicit formula for $f$: "distance $\to0$ at the same $\varepsilon_0$ while the value difference does not go to $0$" is enough.

!!! note "Lecture reference"
    L16 §1.2.3: **Def 2.1.6** uniform continuity (p36, slide 45) · the three counterexamples (a)(b)(c) (p37–40, slides 46–50) · **Lemma 2.1.7** continuous on a closed interval $\Rightarrow$ uniformly continuous (p42, slide 51; proof p42–46, slides 52–55) · the integrability proof of **Thm 2.1.8** (from p47, slides 56–58). Read this page together with [integrable and non-integrable functions, Darboux sums](integrability.md).
