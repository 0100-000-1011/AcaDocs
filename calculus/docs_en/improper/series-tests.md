# Series tests: Leibniz, rearrangement, Dirichlet/Abel

> Theme: Improper Integrals · Infinite series

## Alternating series

Series of the form $\sum_{n=1}^\infty(-1)^{n-1}u_n$ ($u_n>0$). Note that "alternating" does not require strictly alternating signs: series such as $\sin n/n$, or $1+\frac12-\frac13-\frac14+\frac15+\frac16-\cdots$ (signs switching in blocks), also count (Ex 2.7.21).

**Theorem 2.7.12 (Leibniz test)** If $u_n$ is decreasing and $u_n\to0$, then $\sum(-1)^{n-1}u_n$ converges.

The proof uses the even and odd subsequences of partial sums: $s_{2m}-s_{2(m-1)}=u_{2m-1}-u_{2m}\ge0$, so $\{s_{2m}\}$ increases; $s_{2m+1}=s_{2m}-u_{2m+1}\le s_{2m}$ and $s_{2m+1}\ge s_{2m}-u_2$ (pairing terms using monotonicity), so the even subsequence is bounded above by $u_1$ and the odd subsequence bounded below; by [MCT](mct.md) both converge. Since $s_{2m+1}-s_{2m}=-u_{2m+1}\to0$, the two have the same limit, so $s_n$ converges.

**Alternating-series estimate (Exercise 2.7.24)** If $u_n\searrow0$ and $L=\sum(-1)^{n-1}u_n$, then for every $n$:

$$|s_n-L|\le u_{n+1},\qquad L\ \text{lies between}\ s_n\ \text{and}\ s_{n+1}.$$

Reason as above: $L$ is squeezed between two adjacent partial sums, whose gap is $u_{n+1}$. This gives a **controllable-error** numerical summation: the truncation error is at most the next term.

## Rearrangement and multiplication of series

For finite sums one may reorder freely; for infinite sums this fails.

**Examples 2.7.26 / 2.7.27 (rearrangement can change the sum)** $\sum(-1)^{n-1}/n=\ln2$, but rearranging it into "one positive, two negatives" or "a batch of positives then a batch of negatives" can make the sum any prescribed number (or diverge). The lecture demonstrates with $m=2$ and $m=40$: raise the sum of positives to $1/2+\delta$ and then cancel, using the estimate $\sum_{k=m}^{n}\frac1k\ge\int_m^{n+1}\frac{dx}{x}$. The reason is exactly that this is **conditionally convergent**: the positive and negative parts each diverge.

**Theorem 2.7.13 (rearrangement theorem)** If $\sum a_n$ is **absolutely convergent** (i.e. $\sum|a_n|$ converges), then every rearrangement converges to the same sum.

Proof in two steps: (1) $\sum a_n$ itself converges; let its sum be $L$ and partial sums $s_k$. Given $\varepsilon$, choose $N_1$ with $|s_k-L|<\varepsilon/2$ for $k\ge N_1$, and $N\ge N_1$ with $\sum_{k>N}|a_k|<\varepsilon/2$. Once the first $n$ terms of the rearrangement contain $a_1,\dots,a_N$, its difference from $s_n$ involves only the absolute sum of the remaining terms $<\varepsilon/2$, so it differs from $L$ by $<\varepsilon$. (2) The same argument applied to $\sum|a_n|$ shows the rearrangement is absolutely convergent. Done.

**Theorem 2.7.14 (multiplication of series)** If $\sum|a_i|$ and $\sum|b_j|$ converge, then the series formed by all products $a_ib_j$ in any order converges to $AB$, where $A=\sum a_i$, $B=\sum b_j$.

Proof sketch: let $\{w_k\}$ be any arrangement of all products; since $\sum|a_ib_j|=(\sum|a_i|)(\sum|b_j|)<\infty$, the partial sums $\sum_{k\le n}w_k$ converge absolutely, and Theorem 2.7.13 allows any rearrangement. In particular, take the "square" arrangement: $d_n=a_1b_n+\dots+a_nb_n+\dots+a_nb_1$; then $\sum_{k\le n}d_k=\big(\sum_{i\le n}a_i\big)\big(\sum_{j\le n}b_j\big)\to AB$. The **Cauchy product** $c_n=\sum_{k=1}^n a_kb_{n-k}$ is a special case under another arrangement; note that square and diagonal arrangements may differ in the conditionally convergent case — HW12:Q10 is exactly a counterexample for $\sum c_n$: the Cauchy product of two conditionally convergent series can diverge ($|c_n|\to\pi\ne0$).

**Note**: "absolutely convergent $\Rightarrow$ freely rearrangeable" fails for conditional convergence; the speed of the absolute series comes from $|a_n|$ decaying fast enough (e.g. $\sum|a_n|<\infty$).

## Series versions of Dirichlet's and Abel's tests

These are the discrete counterparts of the [improper-integral tests](dirichlet-abel.md), proved likewise by "summation by parts".

**Lemma 2.7.15 (summation by parts)** For two sets of numbers $a_1,\dots,a_n$ and $b_1,\dots,b_n$, let $\sigma_j=\sum_{k\le j}b_k$. Then

$$\sum_{j=1}^n a_jb_j=a_n\sigma_n+\sum_{j=1}^{n-1}(a_j-a_{j+1})\sigma_j .$$

This follows by substituting $b_j=\sigma_j-\sigma_{j-1}$ (the same formula as [Stieltjes summation by parts / Abel's transformation](dirichlet-abel.md)).

**Lemma 2.7.16 (Abel's lemma)** If $|\sigma_j|\le M$ and $a_j$ is monotone, then $\left|\sum_{j=1}^n a_jb_j\right|\le M\left(|a_1|+2|a_n|\right)$ (the lecture proves the case $a_j\ge a_{j+1}$: $\le M(a_1-a_n)+|a_n|M$).

**Theorem 2.7.17 (Dirichlet's test)** If $\{a_n\}$ is monotone with $a_n\to0$, and the partial sums of $\sum b_n$ satisfy $|\sigma_n|\le L$, then $\sum a_nb_n$ converges.

**Theorem 2.7.18 (Abel's test)** If $\{a_n\}$ is monotone and bounded and $\sum b_n$ converges, then $\sum a_nb_n$ converges.

Proof: by the [series version of the Cauchy criterion](improper-def.md), take $m>n\ge N$, sum $\sum_{j=n}^{m}a_jb_j$ by parts using Lemma 2.7.15, control $|\sigma_j|\le 2L$ to get $|\sum_{j=n}^{m}a_jb_j|\le 6L\max_{n\le j\le m}|a_j|<\varepsilon$ (Dirichlet case); in the Abel case subtract the limit of $a_n$ and reduce to Dirichlet — exactly parallel to the mutual derivation of the two integral versions. The lecture also gives a remark (p56–58) controlling the tail sums with $\limsup$: for monotone $a_n$ the condition can be written as either "$\sup_m|\sum_{j=n}^m b_j|\to0$" or "$a_n$ monotone and bounded + partial sums bounded".

**Applications and exercises**: Exercise 2.7.32 studies $\sum\frac{\sin nx}{n}$, $\sum\frac{\cos nx}{n}$, etc.; Exercise 2.7.31 uses Theorem 2.7.14 for products like $\sum a^n/n!$. Lecture p67–69 uses Euler's formula $e^{ix}=\cos x+i\sin x$ to find closed forms for $\sum_{k=1}^{n}\cos kx$, $\sum_{k=1}^{n}\sin kx$:

$$\sum_{k=1}^{n}e^{ikx}=e^{ix}\frac{1-e^{inx}}{1-e^{ix}}=\frac{\sin\frac{nx}{2}}{\sin\frac{x}{2}}e^{i(n+1)x/2},$$

taking real/imaginary parts (geometric-series summation); for $x\in(0,2\pi)$ its modulus is bounded, which is exactly the source of "bounded partial sums" in Dirichlet's test.

!!! note "Lecture reference"
    L46 (cover printed Lecture 45) §7.3 (Thomas §10.6+): 7.3.1 alternating series, rearrangement and multiplication (p3–50), 7.3.2 Dirichlet and Abel tests (p51–69). Corresponds to Ex 2.7.21 (p4–5), Thm 2.7.12 (p6–8), Exercise 2.7.22 (p9–16), Exercise 2.7.24 (p17–20), Ex 2.7.26/2.7.27 (p22–31), Thm 2.7.13 (p33–38), Thm 2.7.14 (p41–48), Exercise 2.7.31 (p49–50), Lemma 2.7.15/2.7.16 (p51–55), Thm 2.7.17 (p59–62), Thm 2.7.18 (p63–65), Exercise 2.7.32 (p66), summation via Euler's formula (p67–69), Exercise 2.7.33 (p70). Homework: HW12:Q10 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW12:Q10

##### Q10

###### (a) 条件收敛但 Cauchy 乘积发散

$a_n=\frac{(-1)^{n-1}}{\sqrt n}$：$b_n=\frac1{\sqrt n}\searrow0$ 给交错收敛；$\sum\frac1{\sqrt n}$ 发散给非绝对收敛。故 $\sum a_n$ **条件收敛**。

Cauchy 乘积：

$$c_n=\sum_{k=1}^{n-1}a_ka_{n-k}=\sum_{k=1}^{n-1}\frac{(-1)^{k-1}(-1)^{n-k-1}}{\sqrt{k(n-k)}}=(-1)^n\sum_{k=1}^{n-1}\frac1{\sqrt{k(n-k)}},$$

（因 $(-1)^{k-1+n-k-1}=(-1)^{n-2}=(-1)^n$。）故

$$\vert c_n\vert=\sum_{k=1}^{n-1}\frac1{\sqrt{k(n-k)}}=\frac1n\sum_{k=1}^{n-1}\frac1{\sqrt{(k/n)(1-k/n)}}\longrightarrow\int_0^1\frac{dt}{\sqrt{t(1-t)}}=\pi.$$

（Riemann 和：端点奇性可积，截断后取极限。）数值：$n=10^4$ 时 $\vert c_n\vert\approx3.112\to\pi$。

因 $\vert c_n\vert\to\pi>0$，通项 $c_n\not\to0$，故 $\sum_{n\ge2}c_n$ **发散**。这说明条件收敛级数的 Cauchy 乘积不保收敛。

###### (b) $\lim\vert c_n\vert=\pi$

见上，$\boxed{\pi}$。

---
