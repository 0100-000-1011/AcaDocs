# Sequence limits and supremum theorems

> Theme: Limits and Continuity · Sequence limits and supremum theorems

## Limits of sequences

A sequence $\{a_n\}$ is just a function $n\mapsto a_n$ defined on the positive integers. As $n\to\infty$:

**Definition (Def 1.1.12)** $\lim_{n\to\infty}a_n=L$ means: for every $\varepsilon>0$ there exists an integer $N$ such that $n>N\Rightarrow\vert a_n-L\vert<\varepsilon$.

The only difference from function limits is that the continuous variable $x$ becomes the discrete $n$ and $M$ becomes an integer $N$. Uniqueness, the algebraic laws, squeezing and order preservation all hold. If $\lim a_n=+\infty$ we say it diverges to infinity; note that **unbounded $\ne$ diverging to infinity** ($a_n=(-1)^n n$ is unbounded but does not tend to $+\infty$).

## A bridge between function limits and sequence limits

**Proposition (Prop 1.1.13)** $\lim_{x\to a}f(x)=L$ if and only if for every sequence $x_n\to a$ with $x_n\ne a$, we have $f(x_n)\to L$.

This works both ways:

- Positively, it converts a proof about function limits into the (discrete) language of sequences;
- **Negatively, it is a powerful tool for proving non-existence of a limit**: it suffices to find two sequences $x_n\to a$, $x_n'\to a$ such that $f(x_n)$ and $f(x_n')$ tend to different values. The oscillation of $\sin(1/x)$ on the previous page was handled exactly this way.

## The supremum theorem: the core of completeness of the reals

**Theorem (Thm 1.1.15, Infimum–Supremum)** Every nonempty subset of the reals that is bounded above has a least upper bound (supremum $\sup$); every nonempty subset bounded below has a greatest lower bound (infimum $\inf$).

This is the **completeness** of the reals, the common foundation of IVT above, EVT later, integrability, the monotone convergence theorem (MCT) and the Cauchy criterion. The rationals do not satisfy it (e.g. $\{q\in\mathbb Q:q^2<2\}$ has no supremum in $\mathbb Q$), so calculus built on a "number line" of rationals would collapse.

**Two gaps in the lecture notes**: this course uses Bolzano–Weierstrass (every bounded sequence has a convergent subsequence) as a black box from "the theory of the reals" and never states it formally; Darboux's theorem (the intermediate value property of derivatives) is likewise absent throughout. When you meet these two, realise that they are external tools, not links in the proof chain of this course.

!!! note "Lecture reference"
    L7 §1.7–§1.8: Def 1.1.12 (p3), Prop 1.1.13 (p25–33), Def 1.1.14 and Thm 1.1.15 (p35–42).
