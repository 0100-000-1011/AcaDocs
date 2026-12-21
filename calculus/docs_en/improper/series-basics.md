# Series: definitions and tests for positive-term series

> Theme: Improper Integrals · Infinite series

## Definition of an infinite series

Adding infinitely many numbers means, strictly, the **limit of the sequence of partial sums**:

$$\sum_{k=1}^{\infty}a_k=s\quad\Longleftrightarrow\quad s_n=\sum_{k=1}^{n}a_k\ \text{converges to}\ s .$$

If the partial sums diverge, the series diverges (this includes $s_n\to\pm\infty$ and oscillatory cases such as $\sum(-1)^{k-1}$). Hence all the tools of the limits chapter — the [Cauchy criterion](improper-def.md), the [monotone convergence theorem](mct.md), squeezing — apply directly to series. The relation between series and improper integrals is given by the integral test below; this is why the two sit in the same theme.

**Necessary condition (the $n$-th term test)** If $\sum a_k$ converges then $a_k\to0$ (since $a_k=s_k-s_{k-1}\to s-s=0$); the converse fails: $\sum 1/k$ diverges while $1/k\to0$. So $a_k\not\to0$ immediately implies divergence.

**Geometric series** $\sum_{k=0}^\infty ar^k$: converges to $\dfrac{a}{1-r}$ when $|r|<1$, diverges when $|r|\ge1$ (for $|r|\ge1$ the terms do not tend to $0$). It is the basic reference for comparison tests.

## Tests for nonnegative series

Assume $a_k\ge0$ below; then the partial sums $s_n$ are increasing, and "converges $\iff s_n$ is bounded" ([MCT](mct.md)). So only comparison is needed.

**The integral test** If $f$ is nonnegative and decreasing on $[1,\infty)$, then $\sum_{k=1}^\infty f(k)$ and $\int_1^\infty f(x)\,dx$ converge or diverge together. Reason: $f(k)\ge\int_k^{k+1}f\ge f(k+1)$, which squeezes the partial sums between integrals.

**$p$-series**: $\sum\frac1{k^p}$ converges $\iff p>1$ (corresponding to $\int_1^\infty x^{-p}dx$, see [p-integrals](improper-def.md)). It is the benchmark for all comparisons.

![p-series](../assets/figs/series-ptest.svg)

**Comparison test**: $0\le a_k\le b_k$ and $\sum b_k$ converges $\Rightarrow\sum a_k$ converges (equivalently, $\sum a_k$ diverges $\Rightarrow\sum b_k$ diverges).

**Limit comparison test**: if $a_k,b_k>0$ and $a_k/b_k\to L\in(0,\infty)$, the two series converge or diverge together; if $L=0$ then $\sum b_k$ converges $\Rightarrow\sum a_k$ converges; if $L=\infty$ then $\sum b_k$ diverges $\Rightarrow\sum a_k$ diverges. This comes from the $\varepsilon$-version of comparison and tests the "order" of $a_k$.

**Ratio test (d'Alembert)**: $\lim\left|\dfrac{a_{k+1}}{a_k}\right|=\rho<1$ converges, $\rho>1$ diverges, $\rho=1$ inconclusive.
**Root test (Cauchy)**: $\lim\sqrt[k]{|a_k|}=\rho$ likewise. Both come from comparison with a geometric series; when $\rho=1$ (e.g. $\sum 1/k$ vs $\sum1/k^2$) one must return to comparison or the integral test. Ratio/root tests work best for terms with factorials or $n$-th powers, and usually fail for rational expressions.

!!! note "Lecture reference"
    This page corresponds to the "positive-term series" part of §7.1–§7.3. Note that the three files L43–L45 are currently OneDrive cloud placeholders (PDF bodies have not landed), so page-by-page checking is impossible; this page is written from the standard content of Thomas §10.1–§10.4 and the numbering system of L46, and page numbers should be added when L43–45 arrive. HW12:Q10 (Cauchy product) belongs to L46, see [series tests](series-tests.md).
