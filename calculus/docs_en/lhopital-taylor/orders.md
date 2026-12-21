# Infinitesimals and orders (big O / little o)

> Theme: L'Hôpital, Infinitesimals and Taylor · Infinitesimals and orders (big O / little o)

## Orders of growth: which grows faster

As $x\to\infty$, functions grow at wildly different rates. Example 2.4.14 in the lecture gives a clear **hierarchy**:

$$\ln x\ \prec\ x^\alpha\ (\alpha>0)\ \prec\ e^{bx}\ (b>0).$$

That is, logarithm slowest, powers in the middle, exponential fastest. Formally, $f\prec g$ ($f$ lower order than $g$) means $\lim\frac{f}{g}=0$.

![Hierarchy of growth](../assets/figs/growth-hierarchy.svg)

Finer points: $x^\alpha\sin x$ is of the same order as $x^\alpha$ but does not tend to a definite multiple (oscillation); $(\ln x)\sin x$ is lower order than $x^\varepsilon$. To determine an order of growth use logs or L'Hôpital: $\lim\frac{\ln f}{\ln x}$ gives the "exponent".

## Algebra of O and o

Section 4.2 of the lecture systematises [big O and little o](../derivative/bigO-littleo.md):

- $f=O(g)$, $f=o(g)$ defined as before;
- **Addition/subtraction**: $O(x^m)\pm O(x^n)=O(x^{\min(m,n)})$;
- **Multiplication**: $O(x^m)\cdot O(x^n)=O(x^{m+n})$, and similarly for $o$;
- **Substitution rule** (Ex 2.4.21): if $g\sim f$ (i.e. $g=f+o(f)$), substitution is allowed in sums and differences, but **care is needed when used as an argument** (e.g. higher-order terms of $\sin g$ vs $\sin f$).

A standard conclusion (Ex 2.4.15): if $\lim_{x\to0}\frac{f(x)}{x^n}=a$, then $f(x)=ax^n+o(x^n)$. This is the bridge translating "a limit value" into "an asymptotic expansion".

## Two classic dangerous splittings

Question 2.4.31 in the lecture lists two common errors worth engraving in memory:

1. **Replacing carelessly inside a difference**: in $\sin x-\tan x$, truncating each at first order ($\sin x\sim x$, $\tan x\sim x$) gives $x-x=0$ and loses the truth. The right way: expand far enough, $\sin x=x-\frac{x^3}{6}+o(x^3)$, $\tan x=x+\frac{x^3}{3}+o(x^3)$; the difference is $-\frac{x^3}{2}+o(x^3)$. The principle: "when subtracting, expand up to the first term that does not cancel".
2. **Differentiating an asymptotic relation**: $f=o(x)$ does not imply $f'=o(1)$ (see the $x^2\sin(1/x)$ counterexample in [big O and little o](../derivative/bigO-littleo.md)).

## A model order computation

∗Ex 2.4.4 in the lecture computes the order of

$$\int_0^{\sin x}\sqrt{\tan t}\,dt-\int_0^{\tan x}\sqrt{\sin t}\,dt.$$

By substitution and expansion it becomes $\frac1{\sqrt2}\int_{\sin x}^{\tan x}\frac{dt}{\sqrt t}+\cdots$; the main term comes from the difference of the two upper limits $\tan x-\sin x\sim\frac{x^3}{2}$, and the integrand kernel near $x$ is $\sim\sqrt x$, so the whole is $\sim x^{7/2}$, with limit $-\frac37$. This is a comprehensive example of "order computation".

!!! note "Lecture reference"
    L29 §4.2: orders of growth (p3–10), definition of O/o (p6–14), Ex 2.4.15 (p15), algebra (p24–35), Question 2.4.31 (p36–38), ∗Ex 2.4.4 (p47–63).
