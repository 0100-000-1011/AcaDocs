# Selected Q&A for this theme

> Theme: L'Hôpital, Infinitesimals and Taylor · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-lhopital-gap"></a>

## Q1. How many gaps are there in that fake proof of the $\infty/\infty$ case of L'Hôpital's rule?

Nominally three breaks, essentially one root cause (using the conclusion as a hypothesis) plus one boundary loophole:

1. **The first equality on p36**: applying 0/0 L'Hôpital to $\frac{1/g}{1/f}$ requires verifying that $\lim\frac{(1/g)'}{(1/f)'}=\lim\frac{f^2}{g^2}\frac{g'}{f'}$ exists; its existence is equivalent to the existence of the very $\lim f/g$ to be proved — circular.
2. **Splitting the product limit on p37**: $\lim\frac{f^2}{g^2}=L^2$ directly uses $\lim f/g=L$ (the conclusion); and writing $\frac1{\lim(f'/g')}$ requires $L\neq0$.
3. **The "Then" line**: solving $L=L^2/\lim(f'/g')$ for the limit divides by $L$, illegal when $L=0$ (counterexample $f=\ln x, g=x$).

The standard answer writes only item 2: "when splitting the product limit, one uses $\lim f/g=L$, which is the conclusion to be proved, not a known condition — circular reasoning."

> Related topic: [L'Hôpital, Infinitesimals and Taylor · L'Hôpital's rule and indeterminate forms](lhopital.md) · asked 2026-11-18

<a id="qa-big-o-why"></a>

## Q2. Why is big O used in the third line here? Is it a typo?

Not a typo. Big O gives a **uniform upper bound**: $R(x)=O(x^4)$ means there is a constant $C$ with $|R(x)|\le C|x|^4$ as $x\to0$; little o emphasises that the ratio $\to0$. Taylor expansions are often written $\cos x=1-\frac{x^2}{2}+O(x^4)$, because here only the order of the remainder matters, not the precise constant; if one later takes $\frac{R(x)}{x^3}\to0$, one must use $o(x^3)$.

Relation: $O(x^k)$ means "at most order $k$", $o(x^k)$ means "higher than order $k$"; $o\Rightarrow O$, but not conversely.

> Related topic: [Derivatives and Differentials · Big O and little o](../derivative/bigO-littleo.md) · asked 2026-10-13

<a id="qa-power-parameter"></a>

## Q3. $(1+x)^t\sim1+tx+o(x)$: does it still hold if $t$ is a function of $x$?

Not necessarily; it depends on how fast $t(x)$ grows. Write the power as an exponential:

$$(1+x)^{t(x)}=e^{t\ln(1+x)}=1+t\ln(1+x)+\frac{(t\ln(1+x))^2}{2}+\cdots$$

The exact expansion is $1+tx+\frac{t(t-1)}{2}x^2+o(t^2x^2)$, with the leading term of the remainder $\frac{t^2x^2}{2}$. For this to be $o(x)$, one needs $t^2x\to0$, i.e. $t=o(x^{-1/2})$.

- If $t$ is bounded (or tends to a finite limit), it holds;
- If $t=x^{-1/2}$, the error is already $O(x)$, so it fails;
- If $t=1/x$, then $(1+x)^{1/x}\to e\neq2=1+tx$.

> Related topic: [L'Hôpital, Infinitesimals and Taylor · Taylor's formula with Peano remainder](taylor-peano.md) · asked 2026-11-11

<a id="qa-lagrange-remainder"></a>

## Q4. Why is the Lagrange form of the remainder correct?

Because it is the higher-order generalisation of MVT, with Cauchy MVT as the mechanism. Let $R_n(x)=f(x)-T_n(x)$ ($T_n$ the Taylor polynomial at $a$). Then

$$R_n(a)=R_n'(a)=\cdots=R_n^{(n)}(a)=0,\qquad R_n^{(n+1)}(t)=f^{(n+1)}(t).$$

Apply Cauchy MVT to $R_n(x)$ and $(x-a)^{n+1}$ on $[a,x]$ (or apply Rolle repeatedly to $R_n(x)/(x-a)^{n+1}$): there exists $\xi$ between $a$ and $x$ such that

$$R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}.$$

The hypothesis is that $f$ is $n+1$ times differentiable on the interval. For $n=0$ this is the ordinary MVT.

> Related topic: [L'Hôpital, Infinitesimals and Taylor · Taylor's formula with Lagrange remainder](taylor-lagrange.md) · asked 2026-11-19

<a id="qa-differentiate-both-sides"></a>

## Q5. Does differentiating both sides of Taylor's formula $n+1$ times count as a proof?

No. After differentiating, the $(n+1)$-st derivative of $T_n$ is $0$, leaving only $f^{(n+1)}(x)=R_n^{(n+1)}(x)$ — this is the **starting point** of the proof (it says what the $(n+1)$-st derivative of the remainder is), not an expression or bound for $R_n(x)$ itself.

The root cause: Taylor's formula is a local identity "$f$ at the point $x$ = polynomial + remainder", not two functions identically equal on an interval; differentiating wipes out all lower-order terms and constants, losing exactly the size of the remainder, which is the core information. Estimating $R_n(x)$ requires an MVT/Cauchy-MVT type argument.

> Related topic: [L'Hôpital, Infinitesimals and Taylor · Taylor's formula with Lagrange remainder](taylor-lagrange.md) · asked 2026-11-19
