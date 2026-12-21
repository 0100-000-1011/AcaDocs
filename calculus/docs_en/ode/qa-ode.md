# Selected Q&A for this theme

> Theme: Ordinary Differential Equations · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-lipschitz-where"></a>

## Q1. Where is Lipschitz? What is the definition and why does it matter?

**Lecture location: L50 §1.3 Theory of first order equations**
- p5: definition (**locally / globally Lipschitzian with respect to $y$**)
- p6: **Thm 3.1.1** (local existence and uniqueness)
- p7: **Thm 3.1.2** (global existence and uniqueness)
- p8–14: counterexamples where conditions fail — Ex 3.1.15 ($y'=y^2$ blows up in finite time), Ex 3.1.16 ($y'=2\sqrt{|y|}$ non-unique), Ex 3.1.17 (logistic, showing the global condition is only sufficient)

**Website location**
- `ode/ode-theory`: section 1 "Existence and uniqueness: is the question well posed?" gives the definition and two theorems; section 2 "Three counterexamples" explains one by one why the Lipschitz condition cannot be dropped.
- `integration/uniform-continuity`: last section "Relation to Lipschitz continuity and differentiability" discusses the link with uniform continuity: Lipschitz $\Rightarrow$ uniformly continuous (take $\delta=\varepsilon/L$), not conversely ($\sqrt x$ is uniformly continuous on $[0,1]$ but not Lipschitz); bounded $f'$ $\Rightarrow$ Lipschitz $\Rightarrow$ uniformly continuous.

**The definition itself**: locally Lipschitz in $y$ means there are a constant $L$ and $a,b>0$ near $(x_0,y_0)$ such that

$$|f(x,y_1)-f(x,y_2)|\le L|y_1-y_2|$$

for all $|x-x_0|<a,\ |y_i-y_0|<b$; global means the same $L$ works on all of $\Omega$. Continuous $f_y$ ($C^1$) $\Rightarrow$ locally Lipschitz; this is the most common test.

**Why it matters**: Lipschitz is "a uniform upper bound on the rate of change in $y$". $y^2$ is not globally Lipschitz on $\mathbb R$ ($|y_1+y_2|$ unbounded) $\to$ solutions may blow up in finite $x$; $2\sqrt{|y|}$ fails even local Lipschitz at $y=0$ $\to$ the IVP has infinitely many solutions. Note here Lipschitz is for the two-variable function $f(x,y)$ in $y$, the same inequality as "a one-variable function $f$ is Lipschitz on an interval" in another setting.

> Related topic: [Ordinary Differential Equations · Existence and uniqueness, counterexamples and the brachistochrone](ode-theory.md) · asked 2026-12-20
