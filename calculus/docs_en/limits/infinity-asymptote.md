# Infinite limits and asymptotes

> Theme: Limits and Continuity · Infinite limits and asymptotes

## The variable tends to infinity

So far we discussed $x\to a$ with finite $a$. Now let $x$ itself run off to infinity.

**Definition** $\lim_{x\to+\infty}f(x)=L$ means: for every $\varepsilon>0$ there exists $M>0$ such that $x>M\Rightarrow\vert f(x)-L\vert<\varepsilon$. That is, "once $x$ is large enough, $f(x)$ lies in the $\varepsilon$-neighbourhood of $L$". The negative direction $\lim_{x\to-\infty}$ uses $x<-M$; the two-sided $\lim_{x\to\infty}$ requires both directions to tend to the same $L$.

Example 1.1.28 in the lecture points out that all previous limit laws (sums, products, quotients, squeezing) remain valid for $x\to\pm\infty$; one only replaces $\delta$ by $M$.

## The function values tend to infinity

For another class of limits the "limit value" is infinity — this is **not** existence of an ordinary limit but a description of how divergence occurs.

**Definition** $\lim_{x\to c}f(x)=+\infty$ means: for every $N>0$ there exists $\delta>0$ such that $0<\vert x-c\vert<\delta\Rightarrow f(x)>N$. Intuitively, "the closer $x$ gets to $c$, the larger $f$ becomes, without bound". The case $-\infty$ is similar; for $x\to\pm\infty$ and $f\to\pm\infty$ the neighbourhood is replaced by $M$.

For example $\lim_{x\to0^+}\frac1{x^{1/3}}=+\infty$ (Ex 1.1.30(a)). Distinguish carefully between "unbounded" and "tending to infinity": $\sin(1/x)$ is bounded ($\le1$) near $0$ but has no limit; $1/x$ is unbounded near $0$ and (one-sidedly) tends to infinity.

## Asymptotes

An asymptote is a line that a curve hugs at infinity; there are three kinds:

- **Horizontal asymptote** $y=L$: if $\lim_{x\to+\infty}f(x)=L$ (or $x\to-\infty$). For example $f(x)=\frac1x$ has horizontal asymptote $y=0$.
- **Vertical asymptote** $x=c$: if $\lim_{x\to c^\pm}f(x)=\pm\infty$. For example $\frac1x$ at $x=0$.
- **Slant asymptote** $y=mx+b$ ($m\ne0$): if $\lim_{x\to\infty}\big(f(x)-(mx+b)\big)=0$, where $m=\lim\frac{f(x)}x$ and $b=\lim\big(f(x)-mx\big)$.

![Asymptotes](../assets/figs/asymptote.svg)

Standard recipe for a slant asymptote: first compute $m=\lim_{x\to\infty}f(x)/x$; if it exists and is nonzero, compute $b=\lim(f(x)-mx)$. For example $f(x)=\frac{x^2+1}{x}=x+\frac1x$ gives $m=1$, $b=0$, so the slant asymptote is $y=x$.

!!! note "Lecture reference"
    L6 §1.6: definitions of infinite limits (p3–8), Ex 1.1.30 (p9–12), three types of asymptotes (p13–24).
