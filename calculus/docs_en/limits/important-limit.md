# The important limit sinθ/θ

> Theme: Limits and Continuity · Limit laws and existence

## The core limit $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$

This is the foundation of all of differential calculus. It is crucial because $\sin\theta\sim\theta$ (the two are equivalent infinitesimals as $\theta\to0$), a fact that runs through derivatives, Taylor expansions, arc length and everything that follows.

**Theorem (Thm 1.1.7)** $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$.

**Geometric proof (Lecture 3 p50–53)** Consider a sector of the unit circle with $0<\theta<\pi/2$. Compare the areas of three figures:
- inscribed triangle area $=\frac12\sin\theta$;
- sector area $=\frac12\theta$;
- circumscribed triangle area $=\frac12\tan\theta$.

By inclusion, $\frac12\sin\theta<\frac12\theta<\frac12\tan\theta$, i.e.

$$\cos\theta<\frac{\sin\theta}{\theta}<1.$$

As $\theta\to0^+$, $\cos\theta\to1$, so the squeeze gives limit $1$. For $\theta\to0^-$ use that $\sin$ is odd (hence $\frac{\sin(-\theta)}{-\theta}=\frac{\sin\theta}{\theta}$, the ratio is even) and argue similarly.

![Area proof on the unit circle](../assets/figs/sin-theta-theta.svg)

## Useful consequences

A number of standard conclusions follow from the basic limit:

- $\displaystyle\lim_{\theta\to0}\frac{\sin k\theta}{\theta}=k$ (put $u=k\theta$);
- $\displaystyle\lim_{\theta\to0}\frac{\tan\theta}{\theta}=1$ ($\frac{\tan\theta}{\theta}=\frac{\sin\theta}{\theta}\cdot\frac1{\cos\theta}$);
- **Ex 1.1.18**: $\displaystyle\lim_{\theta\to0}\frac{\cos\theta-1}{\theta^2}=-\frac12$. Use $1-\cos\theta=2\sin^2(\theta/2)$ to rewrite $\frac{1-\cos\theta}{\theta^2}=\frac12\left(\frac{\sin(\theta/2)}{\theta/2}\right)^2\to\frac12$, hence $\frac{\cos\theta-1}{\theta^2}\to-\frac12$.

These results reappear in a more systematic form in [L'Hôpital's rule](../lhopital-taylor/lhopital.md) and [Taylor expansions](../lhopital-taylor/taylor-peano.md).

!!! note "Lecture reference"
    L3 §1.4: Thm 1.1.7 (p48, area proof p50–53), consequences (p54), Ex 1.1.18 (p55).
