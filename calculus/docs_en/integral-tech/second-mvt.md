# The second mean value formula and irrational integrands

> Theme: Integration Techniques · Other techniques

## Monotone functions and integrability

Lecture 37 first adds two basic results to pave the way for the second mean value formula:

**Ex 2.5.15** A monotone function on $[a,b]$ is integrable. The proof uses the Darboux criterion: for equal subintervals, $S(P)-s(P)=\frac{b-a}{n}\sum_{k=1}^n[f(x_k)-f(x_{k-1})]=\frac{b-a}{n}(f(b)-f(a))\to0$ (telescoping). Note that a monotone function may have countably many discontinuities, which the "finitely many discontinuities" of [Thm 2.1.8](../integration/integrability.md) does not cover; this is a necessary supplement.

**Ex 2.5.16** $f$ integrable, $g$ monotone $\Rightarrow fg$ integrable.

## Bonnet's formula (one form of the second mean value theorem)

**Ex 2.5.17** Let $f$ be integrable and $g\ge0$ monotone:

- (a) $g$ decreasing: $\displaystyle\int_a^b fg=g(a)\int_a^\xi f$ (for some $\xi\in[a,b]$);
- (b) $g$ increasing: $\displaystyle\int_a^b fg=g(b)\int_\xi^b f$.

**Proof idea**: let $F(x)=\int_a^x f$ and use integration by parts / Abel summation:

$$\int_a^b f\,g=g(b)F(b)+\int_a^b F\,d(-g),$$

(when $g$ is decreasing, $d(-g)\ge0$ is a positive measure). Since $F$ is continuous, its minimum $m$ and maximum $M$ satisfy $m\,g(a)\le\int fg\le M\,g(a)$ (the weights sum to $g(a)$); by IVT there is $\xi$ with $\int fg=g(a)F(\xi)=g(a)\int_a^\xi f$.

Intuitively: a decreasing $g$ is like a "dimmer switch"; the formula says the total effect equals full brightness $g(a)$ applied only to the first segment $[a,\xi]$.

## The second mean value formula (general form)

**Ex 2.5.18** If $g$ is monotone (not necessarily nonnegative), then there exists $\xi\in[a,b]$ such that

$$\int_a^b fg=g(a)\int_a^\xi f+g(b)\int_\xi^b f.$$

The proof subtracts $g(b)$ or $g(a)$ from $g$ to reduce to Bonnet's case.

## Substitutions for irrational functions

The second half of L37 gives two special substitutions:

- **Type 2**: for $\sqrt[n]{\frac{ax+b}{cx+d}}$-type expressions, set $t=\sqrt[n]{\frac{ax+b}{cx+d}}$ to get a rational function (Ex 2.5.13);
- **Type 3 (Euler substitutions)**: for $\sqrt{ax^2+bx+c}$, set $\sqrt{ax^2+bx+c}=\sqrt a\,x\pm t$ ($a>0$) or $=xt\pm\sqrt c$ ($c>0$) to rationalise.

These are the last class of techniques for integrals with radicals; together with the second mean value formula they close the topic "integration techniques".

!!! note "Lecture reference"
    L37 §5.3.5: Ex 2.5.15/2.5.16 (p3–8), Bonnet Ex 2.5.17 (p9–19), second mean value Ex 2.5.18 (p20–25), Type 2 (p27–35), Euler substitutions (p36–38). Homework: HW11:Q8 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW11:Q8

##### Q8

分部积分，对 $B>x$：

$$\int_x^B\frac{\sin t}{t^p}dt=\Big[-\frac{\cos t}{t^p}\Big]_x^B-p\int_x^B\frac{\cos t}{t^{p+1}}dt=\frac{\cos x}{x^p}-\frac{\cos B}{B^p}-p\int_x^B\frac{\cos t}{t^{p+1}}dt.$$

$B\to\infty$ 时 $\frac{\cos B}{B^p}\to0$，且 $\int_x^\infty\frac{\cos t}{t^{p+1}}dt$ 绝对收敛，故

$$R_p(x)=\frac{\cos x}{x^p}-p\int_x^\infty\frac{\cos t}{t^{p+1}}dt.$$

对余项用 **Bonnet 第二中值定理**（Ex 2.5.17，L37 p9）：$g(t)=t^{-p-1}$ 正递减，故存在 $\xi\in[x,B]$ 使

$$\int_x^B\frac{\cos t}{t^{p+1}}dt=g(x)\int_x^\xi\cos t\,dt=\frac{\sin\xi-\sin x}{x^{p+1}},$$

从而 $\Big|\int_x^B\frac{\cos t}{t^{p+1}}dt\Big|\le\frac{2}{x^{p+1}}$，令 $B\to\infty$ 仍成立。于是

$$\boxed{\Big|R_p(x)-\frac{\cos x}{x^p}\Big|\le p\cdot\frac{2}{x^{p+1}}=\frac{2p}{x^{p+1}}}.$$

---
