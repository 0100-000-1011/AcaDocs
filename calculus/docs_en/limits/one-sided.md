# One-sided limits

> Theme: Limits and Continuity · Limit laws and existence

## One-sided limits

Some functions are defined only on one side of $a$ (such as $\ln x$ to the right of $0$), or behave differently on the two sides. This leads to **one-sided limits**:

- Right-hand limit $\lim_{x\to a^+}f(x)=L$: replace $0<\vert x-a\vert<\delta$ in the definition by $a<x<a+\delta$.
- Left-hand limit $\lim_{x\to a^-}f(x)=L$: replace it by $a-\delta<x<a$.

**Theorem (Thm 1.1.6)** $\lim_{x\to a}f(x)=L$ if and only if both one-sided limits exist and both equal $L$.

This theorem works in two directions: positively, to prove a two-sided limit one may compute the two sides separately; **negatively (by contraposition), it is the most economical tool for showing that a limit does not exist** — if the left and right limits differ (a jump), or one side fails to exist, then the two-sided limit does not exist. The step function $U(x)$ above is an example: left limit $0$, right limit $1$, so $\lim_{x\to0}U(x)$ does not exist.

## An example with a Dirichlet-type function

Ex 1.1.17 in the lecture studies a piecewise function taking different values at rational and irrational points. Such functions (and the more famous Dirichlet function $\mathbf 1_{\mathbb Q}$) oscillate violently on both sides of every point, so neither one-sided limit exists and there is no limit anywhere. It reminds us that "being defined" and "having a limit" are two different things.

!!! tip "Three routes to proving that a limit does not exist"
    1. The left and right limits differ (use Thm 1.1.6);
    2. Find two sequences tending to $a$ along which the function values tend to different limits (the sequential characterisation, see [sequence limits](sequence-limit.md));
    3. Negate the $\varepsilon$–$\delta$ definition directly (see [the ε–δ definition](epsilon-delta.md)).
