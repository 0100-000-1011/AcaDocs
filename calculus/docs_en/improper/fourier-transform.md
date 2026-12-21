# The Fourier transform and formal inversion

> Theme: Improper Integrals · Fourier transform and the δ distribution

## Why the Fourier transform appears among improper integrals

The starred subsection of §6.1.1 in Lecture 38 (p16–24) gives the motivation from applications: the two integrals one needs in science and engineering,

$$F[f](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}f(x)\,dx,\qquad F^{-1}[g](x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}g(\xi)\,d\xi,$$

are both **improper integrals over an unbounded interval**, called the Fourier transform of $f$ and the inverse Fourier transform of $g$. This is why the course introduces them in the improper-integrals chapter: the notation is meaningful only when $\int_{-\infty}^\infty|e^{-i\xi x}f(x)|dx=\int|f|$ converges (or it is defined via the [Cauchy principal value](improper-def.md)).

**Convention**: every computation in this subsection is *formal* — we assume all Fourier transforms appearing converge, and allow differentiation under the integral sign and interchanging the order of integration. Rigour belongs to later courses on PDE; here we only set up the procedure "the transform turns a differential equation into an algebraic equation".

## Basic properties

By [integration by parts](../integration/by-parts.md), if $y(\pm\infty)=0$:

$$F[y'](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}y'(x)\,dx=\Big[e^{-i\xi x}y(x)\Big]_{-\infty}^{\infty}+i\xi\int_{-\infty}^{\infty}e^{-i\xi x}y(x)\,dx=i\xi\,F[y](\xi),$$

the boundary term vanishing because $y\to0$ at infinity. Once more: $F[y'']=(i\xi)^2F[y]=-\xi^2F[y]$. This correspondence "differentiation $\leftrightarrow$ multiplication by $i\xi$" is the heart of the Fourier method.

Also (immediately from the definition): linearity; and $F[f*g]=F[f]\cdot F[g]$, where the convolution is $(f*g)(x)=\int f(y)g(x-y)\,dy$ — whose unit is precisely the [Dirac δ](delta-distribution.md): $f*\delta=f$.

## Formal solution: constant-coefficient equations and the heat equation

**(a) $-y''+y=f(x)$, $y(\pm\infty)=0$** (lecture p18–21). Write $\hat y=F[y]$, $\hat f=F[f]$ and transform both sides:

$$-\big(-\xi^2\hat y\big)+\hat y=\hat f\ \Longrightarrow\ \hat y=\frac{\hat f(\xi)}{1+\xi^2}\ \Longrightarrow\ y(x)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{e^{ix\xi}\hat f(\xi)}{1+\xi^2}\,d\xi .$$

A second-order differential equation has become an **algebraic** equation in $\xi$; solve for $\hat y$ and invert. The factor $1/(1+\xi^2)$ plays the role of a Green's function (convolution kernel).

**(b) $u_t-u_{xx}=f(t,x)$, $u(0,x)=\varphi(x)$, decaying as $|x|\to\infty$** (p22–24). Transforming in $x$ gives

$$\frac{d}{dt}\hat u+\xi^2\hat u=\hat f(t,\xi),\qquad \hat u(0,\xi)=\hat\varphi(\xi).$$

This is a first-order linear equation in $t$ with $\xi$ as a parameter; the integrating factor $e^{\xi^2t}$ gives $e^{\xi^2t}\hat u=\hat\varphi+\int_0^t e^{\xi^2s}\hat f(s,\xi)ds$, hence

$$\hat u(t,\xi)=e^{-\xi^2t}\hat\varphi(\xi)+\int_0^t e^{-(t-s)\xi^2}\hat f(s,\xi)\,ds,$$

and inverse transforming in $\xi$ gives $u(t,x)$. Note that **every step deals with improper integrals**: $e^{-\xi^2t}\hat\varphi$ is integrated over the whole $\xi$-axis, and as $t\downarrow0$ the factor $e^{-\xi^2t}$ gets narrower and taller with constant integral — exactly the phenomenon of [approximate identities for the δ distribution](delta-distribution.md).

## Example 2.6.1(b): one complex integral for both cos and sin

The solution on L38 p5–6 applies Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ (formal background, only introduced officially in L46; see [the table of basic integrals](../integral-tech/basic-formulas.md)): combine $\int_0^b e^{-ax}\cos kx\,dx$ and $\int_0^b e^{-ax}\sin kx\,dx$ into one complex integral

$$\int_0^b e^{-(a+ki)x}\,dx=\left[\frac{e^{-(a+ki)x}}{-(a+ki)}\right]_0^b=\frac{1-e^{-(a+ki)b}}{a+ki}.$$

Since $|e^{-(a+ki)b}|=e^{-ab}\to0$ ($a>0$), the upper-limit term vanishes and the limit is $\dfrac{1}{a+ki}=\dfrac{a-ki}{a^2+k^2}$. Taking real and imaginary parts:

$$\int_0^\infty e^{-ax}\cos kx\,dx=\frac{a}{a^2+k^2},\qquad \int_0^\infty e^{-ax}\sin kx\,dx=\frac{k}{a^2+k^2}.$$

This agrees with the result obtained by doing integration by parts twice ($I=\frac{1}{k}-\frac{a^2}{k^2}I$), but in one stroke; the key is that $|e^{-(a+ki)b}|$ is controlled only by the real part $-ab$, and the oscillating imaginary part does not affect decay.

## Are $F$ and $F^{-1}$ mutually inverse?

Notationally they are written as inverses, but strictly "$F^{-1}[F[f]]=f$" is an **inversion theorem** (requiring $f$ smooth and integrable enough, and $\hat f$ absolutely integrable), not an identity obtained by substituting the two formulas. In formal computations it is treated as true; but whenever one needs "recover $f$ from $\hat f$" in a proof (such as the heat-equation solution above), what is really used is the kernel of the inversion formula:

$$\frac{1}{2\pi}\int_{-R}^{R}e^{i\xi(x-y)}\,d\xi=\frac{\sin R(x-y)}{\pi(x-y)}\ \longrightarrow\ \delta(x-y),$$

i.e. "the Fourier integral collapses at $y=x$ into a spike of area $1$". Substituting back gives $f(x)=\int f(y)\delta(x-y)\,dy$, see [the Dirac δ distribution and the sifting property](delta-distribution.md). This also explains why, when $f$ is only conditionally convergent, one must take symmetric truncation in $\xi$ ([principal value](improper-def.md)): the limit of $\sin R(x-y)/\pi(x-y)$ exists only under symmetric truncation.

!!! note "Lecture reference"
    L38 p16–24 (definition of the Fourier transform, two formal solutions), p5–6 (complex-exponential treatment of Ex 2.6.1(b)); L19 p32–33 (Ex 2.1.35 computing Fourier coefficients of $x^2,x^3$ by integration by parts, see [integration by parts](../integration/by-parts.md)). This page is starred material with no corresponding homework.
