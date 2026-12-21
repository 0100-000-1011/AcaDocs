# Limit laws and the squeeze theorem

> Theme: Limits and Continuity · Limit laws and existence

## The algebra of limits

Verifying $\varepsilon$–$\delta$ point by point is tedious, but limits enjoy **algebraic closure**, which lets us compute limits as if we were doing algebra.

**Theorem (Thm 1.1.3, limit laws)** If $\lim_{x\to a}f(x)=A$ and $\lim_{x\to a}g(x)=B$, then

$$\lim(f\pm g)=A\pm B,\qquad \lim(fg)=AB,\qquad \lim\frac{f}{g}=\frac AB\ (B\ne0).$$

Products and quotients need a little care: the proof of $\lim fg=AB$ uses $fg-AB=(f-A)g+A(g-B)$ and the triangle inequality after taking absolute values; for quotients first prove $1/g\to1/B$ (using that $B\ne0$ forces $g$ to stay away from $0$ near $a$).

Immediate consequences: every polynomial is continuous at every point ($\lim_{x\to a}P(x)=P(a)$), and every rational function satisfies $\lim\frac{P(x)}{Q(x)}=\frac{P(a)}{Q(a)}$ where the denominator is nonzero. Examples 1.1.9 and 1.1.10 in the lecture are exactly these two conclusions.

There is also an **order-preserving** property (Ex 1.1.13): if $f\le g$ near $a$ and both limits exist, then $\lim f\le\lim g$. In particular, $f\ge0$ implies $\lim f\ge0$ — note that strict inequalities may become non-strict after taking limits ($f>0$ yields only $\lim f\ge0$).

## The squeeze theorem

**Theorem (Thm 1.1.4, Sandwich / Squeeze)** If $g(x)\le f(x)\le h(x)$ on a deleted neighbourhood of $a$ and $\lim g=\lim h=L$, then $\lim f=L$.

The proof is the sandwich estimate: given $\varepsilon$, both $g$ and $h$ eventually lie in $(L-\varepsilon,L+\varepsilon)$, so the squeezed $f$ is forced into the same interval.

![Squeeze theorem](../assets/figs/sandwich.svg)

The typical use of squeezing is a "bounded factor $\times$ a factor tending to $0$": if $\vert g(x)\vert\le M$ and $h(x)\to0$, then $-M\vert h\vert\le gh\le M\vert h\vert$, both ends tend to $0$, so $gh\to0$. This is used repeatedly later for limits of the form $\frac{\sin x}{x}$, for integrability and for Taylor remainders.

## A basic lemma

**Lemma (Lemma 1.1.5)** For every real $\theta$, $-\vert\theta\vert\le\sin\theta\le\vert\theta\vert$ and $-\vert\theta\vert\le1-\cos\theta\le\vert\theta\vert$.

The first follows directly from the unit-circle geometry (for $\theta>0$, use $\sin\theta\le\theta$); the second uses $1-\cos\theta=2\sin^2(\theta/2)\le2(\theta/2)^2=\theta^2/2$, which is at most $\vert\theta\vert$ when $\vert\theta\vert\le\sqrt2$, while for larger $\theta$ the bound $1-\cos\theta\le2$ suffices. This lemma is the cornerstone for proving $\lim\sin\theta=0$ (Ex 1.1.15) and the important limit $\frac{\sin\theta}{\theta}\to1$.

!!! note "Lecture reference"
    L3 §1.3: Thm 1.1.3 (p3), Thm 1.1.4 with figure (p13–14), Ex 1.1.13 order preservation (p23), Lemma 1.1.5 (p27).
