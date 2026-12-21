# The ε–δ definition of a limit

> Theme: Limits and Continuity · Limits: intuition and definition

## Writing "arbitrarily close" as an inequality

The intuitive statement "$f(x)$ tends to $L$ as $x$ tends to $a$" must be made precise before it can be used in proofs. The idea is to translate "close" into an **arbitrarily prescribed error tolerance**.

**Definition (Def 1.1.1, $\varepsilon$–$\delta$ limit)** Let $f$ be defined on some deleted neighbourhood of $a$. We say that

$$\lim_{x\to a}f(x)=L$$

if for **every** $\varepsilon>0$ there exists $\delta>0$ such that $0<\vert x-a\vert<\delta$ implies $\vert f(x)-L\vert<\varepsilon$.

How to read it: you (the opponent) give me any output tolerance $\varepsilon$ (you want $f(x)$ squeezed into the $\varepsilon$-neighbourhood of $L$), and I can find an input tolerance $\delta$ (as long as $x$ lies in the $\delta$-neighbourhood of $a$) that guarantees the output meets the requirement. $\varepsilon$ comes first, $\delta$ second, and $\delta$ may depend on $\varepsilon$ — this order of quantifiers is the soul of the definition.

![The ε–δ definition](../assets/figs/epsilon-delta.svg)

The condition $0<\vert x-a\vert$ (that is, $x\ne a$) stresses once again: the limit is not concerned with the point $a$ itself.

## Using the definition to prove that a limit does not exist

The definition is not only a positive tool but also a tool for negation. To refute $\lim_{x\to a}f(x)=L$, it suffices to find **some** $\varepsilon_0>0$ such that for **every** $\delta>0$ there exists $x$ with $0<\vert x-a\vert<\delta$ but $\vert f(x)-L\vert\ge\varepsilon_0$.

Example 1.1.5 of Lecture 2 revisits $1/x$ rigorously with this device: suppose $\lim_{x\to0}\frac1x=L$ exists, and take $\varepsilon=1$. Then there is $\delta>0$ such that $0<\vert x\vert<\delta\Rightarrow\vert 1/x-L\vert<1$. But taking $x$ small enough, say $0<x<\min(\delta,\,1/(\vert L\vert+2))$, gives $\vert1/x-L\vert\ge 1/x-\vert L\vert> \vert L\vert+2-\vert L\vert=2>1$, a contradiction. Hence the limit does not exist.

For $\sin(1/x)$ one instead takes two special sequences of points (see the [previous page](three-failures.md)): whatever $L$ is, $f$ can always be kept away from it.

## A most useful simple case

If $f$ satisfies $\vert f(x)-L\vert\le C\vert x-a\vert$ near $a$ ($C$ a constant), then given $\varepsilon$ we may take $\delta=\varepsilon/C$. Such "linear control" estimates recur in the squeeze theorem, in derivatives and in continuity proofs — the essence is always to control the output error by the input error.

!!! note "Lecture reference"
    L2 §1.2: Informal definition (p3), Def 1.1.1 (p13), Remark 1.1.2 (p19), Example 1.1.5 revisited (p39–45).
