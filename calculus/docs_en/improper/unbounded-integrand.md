# Unbounded integrands: integrals with a singularity

> Theme: Improper Integrals · Definitions and criteria

## Integrals with a singularity: the case of an unbounded integrand

The previous page [improper integrals](improper-def.md) dealt with an unbounded **interval**; the other case is a bounded interval with an **unbounded integrand** (integral with a singularity):

- If $f$ is locally integrable on $[a,b)$ and $|f(x)|\to\infty$ as $x\to b^-$ ($b$ the singular point), define

$$\int_a^b f(x)\,dx=\lim_{t\to b^-}\int_a^t f(x)\,dx ;$$

- if the singular point is at the left endpoint $a$, take $t\to a^+$ symmetrically;
- if the singular point is **interior**, $c\in(a,b)$, one must **split and require independent convergence**:

$$\int_a^b f=\int_a^c f+\int_c^b f\quad(\text{converges only if both limits exist}).$$

One limit existing while the other diverges does not count as convergence; no [Cauchy principal value](improper-def.md) is invoked here — PV is another convention, not the definition.

**Examples** $\int_0^1\frac{dx}{x}=+\infty$; $\int_0^1\frac{dx}{\sqrt{x}}=2$ (converges); $\int_0^1\ln x\,dx=-1$ (limit $\lim_{t\to0^+}[x\ln x-x]_t^1=-1$).

## Basic tools

They correspond item by item to the unbounded-interval case (the proof just moves the endpoint to an interior point and repeats the same limit argument):

- **Cauchy criterion**: $\int_a^b f$ converges $\iff$ for every $\varepsilon>0$ there is $\eta>0$ such that $t,t'\in(b-\eta,b)$ implies $\left|\int_t^{t'}f\right|<\varepsilon$. Handiest for proving divergence: find $\varepsilon_0>0$ such that for every $\eta$ one can pick $t,t'$ with integral difference $\ge\varepsilon_0$.
- **$p$-integral benchmark**: $\int_0^1\frac{dx}{x^p}$ converges $\iff p<1$; $\int_1^\infty\frac{dx}{x^p}$ converges $\iff p>1$. The exponent conditions point in opposite directions because "near a singularity one needs $p<1$ for integrability"; remember $\int_0^1 x^{-q}dx=\frac{1}{1-q}$ ($q<1$).
- **Comparison for nonnegative functions**: $0\le f\le g$ and $\int g$ converges $\Rightarrow\int f$ converges; **limit comparison**: $f/g\to L\in(0,\infty)$ means the same fate; for $L=0$ or $\infty$ the usage is as in [the unbounded-interval version](comparison-tests.md).
- **Monotone convergence**: for $f\ge0$, $F(t)=\int_t^b f$ is decreasing in $t\downarrow$ and bounded below by $0$, so the limit always exists (possibly $+\infty$), see [MCT](mct.md).
- **Dirichlet/Abel**: on a bounded interval $[a,b]$ a bounded oscillatory factor combined with a monotone factor also works; the second mean value formula applies directly (the interval is finite).

## Typical examples

- $\int_0^1\frac{dx}{x^p}$: for $p=1$ it is $\ln$ and diverges; for $p<1$ it converges to $\frac{1}{1-p}$; for $p>1$ it diverges.
- $\int_0^1\frac{\ln x}{\sqrt{x}}dx$: compare $\ln x/\sqrt{x}$ with $x^{-q}$; taking $1/2<q<1$ gives $|x^q\ln x/\sqrt{x}|=x^{q-1/2}|\ln x|\to0$, so it converges.
- $\int_0^1\frac{dx}{\sqrt{1-x^2}}$: singular point at $x=1$; substitution $x=\sin t$ gives $\pi/2$, converges (this is also continuity of $\arcsin$ at the endpoint).
- $\int_{-1}^{1}\frac{dx}{x^2}$: interior singular point $0$, split into $\int_{-1}^0+\int_0^1$; both halves diverge, so the whole diverges — do not claim it is "$0$" by oddness.
- $\int_1^2\frac{dx}{x\sqrt{x^2-1}}$: singular point at $x=1$; $x=\sec t$ turns it into $\int_0^{\pi/3}dt$, converges.
- Mixed type: $\int_0^\infty\frac{dx}{x^p}$ has both a singularity at $0$ and an infinite end; split into $\int_0^1+\int_1^\infty$, requiring $p<1$ and $p>1$ respectively, so **no** $p$ makes the whole converge — such "both ends must be watched" cases must be split, not merged into one exponent condition.

## Interface with the Γ function and integral transforms

Singular integrals are ubiquitous in probability and special functions: $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}dx$ has a singularity at $x=0$ (requiring $s>0$) and an infinite interval at $x=\infty$ (convergence from $e^{-x}$); $\mathrm{B}(p,q)=\int_0^1 x^{p-1}(1-x)^{q-1}dx$ has singularities at both endpoints (requiring $p,q>0$); the kernel $e^{-i\xi x}$ of the [Fourier transform](fourier-transform.md) is bounded and convergence relies on decay of $f$, or on smoothness. Treating the two types separately and then combining is the standard workflow for such problems.

!!! note "Lecture reference"
    §6.2 (improper integrals of unbounded integrands), corresponding to the second half of Thomas §8.8 and the singular integrals of §8.7. **Note**: the three files L43–L45 are currently OneDrive cloud placeholders (the PDF bodies have not landed), so this page cannot cite lecture page numbers; it is written from the course numbering and Thomas's content. Once L43–45 arrive, the definition, the $p$-integral conditions and the example numbers should be checked against them, and the actual lecture examples (expected to be later Ex 2.6.x items) added.
