# Operations and composition of continuous functions

> Theme: Limits and Continuity · Continuity

## Closure of continuity under operations

**Theorem (Thm 1.1.9)** If $f,g$ are continuous at $a$, then $f\pm g$, $fg$, $f/g$ (with $g(a)\ne0$) are continuous at $a$; so are $\vert f\vert$ and $\sqrt[n]{f}$ (on a suitable domain).

This is just applying the [limit laws](limit-laws.md) to $\lim_{x\to a}f(x)=f(a)$. Hence all polynomials, rational functions (where the denominator is nonzero), $\vert x\vert$ and $\sqrt[n]{x}$ are continuous on their domains.

## Limits of composite functions

**Theorem (Thm 1.1.10, limit of a composite)** If $\lim_{x\to a}g(x)=b$, $\lim_{y\to b}f(y)=L$, and $g$ is **not identically equal** to $b$ near $a$ (or $f$ is continuous at $b$), then

$$\lim_{x\to a}f(g(x))=L.$$

The condition "not identically equal to $b$" is often forgotten but cannot be dropped: if $g(x)\equiv b$, then $f(g(x))\equiv f(b)$, while $\lim_{y\to b}f(y)=L$ may differ from $f(b)$ (removable discontinuity), and the conclusion would be false. Example 1.1.21 in the lecture gives a counterexample with discontinuous $g$, showing that limits cannot be interchanged inside a composition at will.

If $f$ is **continuous** at $b$, the condition holds automatically, and then

$$\lim_{x\to a}f(g(x))=f\!\left(\lim_{x\to a}g(x)\right)=f(b),$$

i.e. "a continuous function can swallow the limit sign" — extremely handy when computing limits.

## Global properties of continuous functions (preview)

A function continuous on a closed interval $[a,b]$ has two pillar properties that will be used again and again:

- **Intermediate Value Theorem (IVT)**: see the [next page](ivt.md); it guarantees that all intermediate values are attained;
- **Extreme Value Theorem (EVT)**: a continuous function on a closed interval attains its maximum and minimum; this is the starting point of [Fermat's theorem and extrema](../derivative/extremum-fermat.md).

!!! note "Lecture reference"
    L5 §1.5.2: Thm 1.1.9 (p3), Thm 1.1.10 and the counterexample Example 1.1.21 (p13–15).
