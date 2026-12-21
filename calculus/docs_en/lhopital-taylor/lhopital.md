# L'Hôpital's rule and indeterminate forms

> Theme: L'Hôpital, Infinitesimals and Taylor · L'Hôpital's rule and indeterminate forms

## Indeterminate forms and L'Hôpital's rule

If $f\to0$ and $g\to0$ as $x\to a$, the limit of the quotient $\frac{f(x)}{g(x)}$ cannot be computed directly by the quotient law (the denominator tends to $0$); it is called a $0/0$ **indeterminate form**. Similarly there are $\infty/\infty$, $\infty\cdot0$, $\infty-\infty$, $1^\infty$, $0^0$, $\infty^0$.

**Theorem (Thm 2.4.2, L'Hôpital, 0/0)** If $f,g\to0$ (as $x\to a$), both are differentiable near $a$, $g'\ne0$ there, and $\lim\frac{f'(x)}{g'(x)}=L$ (finite or $\pm\infty$), then

$$\lim_{x\to a}\frac{f(x)}{g(x)}=L.$$

**Theorem (Thm 2.4.3, ∞/∞)** Replace the hypotheses by $f,g\to\infty$; the same conclusion holds. There are also versions for $x\to\pm\infty$ and one-sided ones.

## Why it is true

The proof uses [Cauchy's mean value theorem](../derivative/mvt.md): between $a$ and $x$,

$$\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(\xi)}{g'(\xi)}$$

($f(a)=g(a)=0$); as $x\to a$, $\xi\to a$, so the right-hand side $\to L$. The $\infty/\infty$ case is slightly more involved (one first fixes an endpoint and then takes the limit) but also rests on Cauchy MVT.

## An important methodological warning

L'Hôpital's rule has **strict hypotheses**; abusing it leads to errors. Two classic traps:

1. **First confirm it is an indeterminate form.** If $\frac{f}{g}\to\frac{\text{non-zero}}{0}$ or $\frac{\text{finite}}{\text{non-zero}}$, compute directly; do not use L'Hôpital.
2. **"The limit of the ratio of derivatives exists" is a hypothesis, not a conclusion.** If $\lim\frac{f'}{g'}$ does not exist (and is not a bounded-oscillation situation), the rule does not apply — this does not mean $\lim\frac fg$ does not exist. For example in $\frac{x+\sin x}{x}$, $f'/g'=1+\cos x$ oscillates without a limit, yet the original quotient $\to1$ (just split it).

The lecture's discussion of whether "in the $\infty/\infty$ case one can infer $L=\lim f/g$ backwards" stresses: treating existence as an input is circular reasoning. The correct procedure is always to verify first that $\lim f'/g'$ exists, then draw the conclusion.

## Converting other indeterminate forms

- $\infty\cdot0$: write as $\frac{f}{1/g}$ to get $0/0$ or $\infty/\infty$;
- $\infty-\infty$: combine over a common denominator or take reciprocals;
- $1^\infty,0^0,\infty^0$: take logarithms, $f^g=e^{g\ln f}$, reducing to the limit of $g\ln f$ (Examples 2.4.11, 2.4.12 in the lecture).

For example $\lim_{x\to\infty}(1+\frac1x)^x$: taking logs, $x\ln(1+\frac1x)\to1$, so the limit is $e$ (consistent with [Thm 2.3.12](../transcendental/exponential.md)).

!!! note "Lecture reference"
    L28 §4.1: Cauchy MVT (p3), Thm 2.4.2 (p16), Thm 2.4.3 (p34), power indeterminate forms (p62–64).
