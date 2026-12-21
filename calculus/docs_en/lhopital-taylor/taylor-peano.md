# Taylor's formula with Peano remainder

> Theme: L'Hôpital, Infinitesimals and Taylor · Taylor's formula

## The idea of Taylor's formula

Many functions can be well approximated near a fixed point $a$ by a polynomial. Goal: find coefficients $a_k$ such that

$$f(x)=a_0+a_1(x-a)+a_2(x-a)^2+\cdots+a_n(x-a)^n+o\big((x-a)^n\big).$$

Polynomials are easy to evaluate, differentiate and integrate; replacing a complicated function by one is a central technique of analysis.

## Uniqueness of the coefficients

The lecture determines the coefficients through a series of increasingly rigorous discussions:

- Ex 2.4.22 shows: if one only requires the expansion to hold (right-hand side $o((x-a)^n)$), **without requiring $f$ to be smooth**, the coefficients can be arbitrary (e.g. $x^\alpha D(x)$, a Dirichlet-type function with $\alpha>n$, satisfies the expansion with all coefficients zero yet is extremely discontinuous).
- Ex 2.4.23: if $n\ge1$ and the expansion holds, then $a_0=\lim f$; if $f$ is continuous then $a_1=f'(a)$.
- Ex 2.4.25: the counterexample $x^{5/2}\sin(1/x^2)$ has an expansion at $0$ up to $n=2$ with all coefficients zero, yet $f''(0)$ does not exist.

**Theorem (Ex 2.4.26)** If $f$ has $n$ derivatives at $a$ and the expansion holds, then

$$a_k=\frac{f^{(k)}(a)}{k!}.$$

The proof applies L'Hôpital $k$ times or uses induction. This is where Taylor coefficients come from.

## The Peano remainder theorem

**Theorem (Thm 2.4.4, Maclaurin–Peano)** If $f$ has $n$ derivatives at $a=0$, then

$$f(x)=\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k+o(x^n).$$

(The version at a general point $a$ is Thm 2.4.5.)

The proof applies L'Hôpital $n-1$ times to the remainder $R(x)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k$ to show $\frac{R(x)}{x^n}\to0$. If $f^{(n+1)}(0)$ exists, the remainder can be upgraded to $O(x^{n+1})$.

## Common Peano expansions

$$\begin{aligned}
e^x&=1+x+\frac{x^2}{2}+\frac{x^3}{6}+o(x^3),\\
\sin x&=x-\frac{x^3}{6}+o(x^3),\qquad \cos x=1-\frac{x^2}{2}+\frac{x^4}{24}+o(x^4),\\
\ln(1+x)&=x-\frac{x^2}{2}+\frac{x^3}{3}+o(x^3),\\
(1+x)^\alpha&=1+\alpha x+\frac{\alpha(\alpha-1)}{2}x^2+o(x^2).
\end{aligned}$$

The last covers $\sqrt{1+x}$, $\frac1{\sqrt{1+x}}$, etc. (the lecture gives explicit expansions for $\alpha=\pm\frac12,\pm\frac13$).

![Taylor polynomials converging order by order](../assets/figs/taylor-approx.svg)

These expansions are the main tool for [computing limits](taylor-applications.md).

!!! note "Lecture reference"
    L30 §4.3: motivation and uniqueness of coefficients (p3–26), Thm 2.4.4 (p28), Peano expansions (p35–39), Thm 2.4.5 (p40). Homework: HW8:Q8, HW9:Q1/Q2/Q7/Q8/Q9 below.
