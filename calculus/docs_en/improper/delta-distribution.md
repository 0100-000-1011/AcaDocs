# The Dirac δ distribution and the sifting property

> Theme: Improper Integrals · Fourier transform and the δ distribution

## δ is not a function

Trying to treat $\delta(x)$ as an ordinary function fails: if $\delta(x)=0$ for $x\neq0$ and $\int_{\mathbb R}\delta=1$, then its support is the singleton $\{0\}$ — a null set — so its Lebesgue integral must be $0$, contradicting $\int\delta=1$. Hence $\delta$ is not "some tall thin function" but a **generalised function** (distribution): it is defined by what value it produces when acting on a function.

The standard definition uses a sequence of **approximate identity kernels**: take $\rho\ge0$ with $\int\rho=1$, $\operatorname{supp}\rho\subset[-1,1]$ (a triangle, parabola or bell all work), and set

$$\delta_\varepsilon(u)=\frac{1}{\varepsilon}\,\rho\!\left(\frac{u}{\varepsilon}\right),\qquad \int_{-\infty}^{\infty}\delta_\varepsilon(u)\,du=1 .$$

Width $\varepsilon$, height $1/\varepsilon$, area always $1$. As $\varepsilon\to0$, "height $\to\infty$, width $\to0$, area unchanged"; this limiting object is $\delta$. For suitable $f$, define

$$\int_{-\infty}^{\infty}f(y)\,\delta(x-y)\,dy:=\lim_{\varepsilon\to0}\int_{-\infty}^{\infty}f(y)\,\delta_\varepsilon(x-y)\,dy .$$

Note: the notation $\int\cdots dy$ here is a **pairing** ($\delta$ acting on $f$), not an ordinary integral of a pointwise product.

## The sifting property

![A spike sweeping across f, reading off f(x)](../assets/figs/delta-sift.svg)

**Proposition** Let $f$ be continuous at $x$. Then for any symmetric kernel (or at least one with $\int\rho=1$), 

$$\int_{-\infty}^{\infty}f(y)\,\delta(x-y)\,dy=f(x).$$

**Proof** Substitute $y=x+\varepsilon s$:

$$\int_{-\infty}^{\infty}f(y)\,\delta_\varepsilon(x-y)\,dy=\int_{-\infty}^{\infty}f(x+\varepsilon s)\,\rho(-s)\,ds .$$

Because $\rho$ is supported in $[-1,1]$, the $s$-integral runs over a fixed bounded interval; on it $|f(x+\varepsilon s)-f(x)|\le\omega_f(\varepsilon)\to0$ ($f$ continuous at $x$, $\omega_f$ its modulus of continuity), so

$$\lim_{\varepsilon\to0}\int f(x+\varepsilon s)\rho(-s)\,ds=f(x)\int\rho(-s)\,ds=f(x)\cdot1 .\qquad\blacksquare$$

**Intuition**: $\delta_\varepsilon$ is a probability density centred at $x$ with total weight $1$, so the integral is a weighted average of $f$ over a window of width $\sim\varepsilon$; the window average of a continuous function converges to its value at the centre. **The area must be exactly $1$**: with area $c$ the result is $c\,f(x)$. The height does not matter, which is why the diagram's "height $1/\varepsilon$, width $\varepsilon$" is only to keep the area while narrowing.

**Why the condition is on $f$, not on $x$**: the proof uses only "$f$ continuous at the point $x$". The value of the limit is independent of the kernel $\rho$ (for continuous $f$, any approximate identity gives the same answer) — this is what makes the definition of $\delta$ consistent. The table shows where the boundaries lie:

| Behaviour of $f$ near $x$ | Result |
|---|---|
| continuous | $f(x)$, independent of the kernel |
| jump with values $f(x^\pm)$ | symmetric kernel gives $\frac{f(x^+)+f(x^-)}{2}$; one-sided kernels give $f(x^+)$ or $f(x^-)$ — kernel-dependent, so not writable as $f(x)$ |
| defined only almost everywhere | meaningless (point values are not determined by an $a.e.$ class) |
| grows too fast / not locally integrable | the pairing may not exist |

That is: within its domain (continuous functions, or more strictly test functions $C_c^\infty$) this identity is **exact**, not an approximation; outside the domain the notation is meaningless, rather than "an equation that sometimes holds". At an endpoint a half weight appears: $\int_{-\infty}^{a}\delta(x-y)\,dy=\tfrac12$ ($x=a$), because the centre of the symmetric spike sits exactly on the boundary of the integration interval and only half its area is captured.

## Discrete analogue and formal algebra

$\delta$ is to a continuous index what the Kronecker symbol $\delta_{ij}$ is to integer indices:

$$\sum_j f_j\,\delta_{ij}=f_i\quad\longleftrightarrow\quad\int f(y)\,\delta(x-y)\,dy=f(x).$$

Hence $\delta$ is the unit of convolution: $f*\delta=f$; and multiplying $f$ by $\delta$ formally replaces $f$ by $f(x)$:

$$f(y)\,\delta(x-y)=f(x)\,\delta(x-y)\quad(\text{formal}),\qquad \delta(x-y)=\delta(y-x)\ (\text{even}),\qquad \int\delta=1 .$$

Versions with derivatives come from one integration by parts (the boundary term vanishes because $\delta$ only contributes at $y=x$):

$$\int_{-\infty}^{\infty}f(y)\,\delta'(x-y)\,dy=-f'(x).$$

Such operations — differentiating $\delta$, multiplying by smooth functions, integrating by parts — recur in Fourier transforms and formal PDE computations; as long as $f$ lies in a class of test functions, they are all rigorous.

## Relation to the Fourier transform

Writing the kernel of the inversion formula as a function of $y$ shows

$$f(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}\int_{-\infty}^{\infty}e^{-i\xi y}f(y)\,dy\,d\xi\ \ \xrightarrow{\text{formal}}\ \ \int f(y)\,\delta(x-y)\,dy ,$$

where formally $\delta(x-y)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{i\xi(x-y)}\,d\xi$ — the integral itself does not converge; its rigorous meaning is the approximate-identity limit:

$$\frac{1}{2\pi}\int_{-R}^{R}e^{i\xi(x-y)}\,d\xi=\frac{\sin R(x-y)}{\pi(x-y)}\ \longrightarrow\ \delta(x-y)\qquad(R\to\infty),$$

the Dirichlet kernel from the [Fourier transform](fourier-transform.md) page. Dually, $F[\delta]=\int e^{-i\xi x}\delta(x)\,dx=1$, the correspondence "convolution unit $\leftrightarrow$ multiplication by $1$". The limit $R\to\infty$ must first be truncated symmetrically; this is a different matter from an improper integral needing to be taken as a limit by [definition](improper-def.md) rather than truncated symmetrically at will: the former is a symmetric truncation of the kernel (which converges to $\delta$), the latter a symmetric truncation of the integral value (which gives only the [Cauchy principal value](improper-def.md)).

!!! note "Lecture reference"
    Supplementary class material, based on the formal Fourier inversion of L38 p16–24 and the discussion of symmetric truncation on p14; the lecture notes do not list a separate definition and proposition for $\delta$, so this page follows the classroom treatment. No corresponding homework.
