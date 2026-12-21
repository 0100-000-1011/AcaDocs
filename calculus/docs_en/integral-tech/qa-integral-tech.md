# Selected Q&A for this theme

> Theme: Integration Techniques · Selected Q&A for this theme

This page collects, in chronological order, the questions raised while studying this theme, together with the answers given; each entry ends with a link to the relevant knowledge page.
<a id="qa-sinh-sub"></a>

## Q1. In HW10 Q1b, can I substitute $x+1=\sinh t$?

Yes. Let $u=x+1=\sinh t$; then $du=\cosh t\,dt$, $\sqrt{u^2+1}=\cosh t$ (always positive, no sign discussion needed), and the integrand becomes

$$\int \frac{\cosh t\,dt}{\sinh t\cosh t}=\int\operatorname{csch}t\,dt=\ln\left|\tanh\frac t2\right|+C.$$

Note that the basic formula table in L32 has $\csc$ but not $\operatorname{csch}$; this step needs deriving $\frac{d}{dt}\ln\tanh\frac t2=\operatorname{csch}t$ on the spot (or switching to a hyperbolic/tangent substitution). The limits are changed accordingly to $t=\operatorname{arsinh}u=\ln(u+\sqrt{u^2+1})$.

> Related topic: [Integration Techniques · Trigonometric substitution](trig-sub.md) · asked 2026-11-26

<a id="qa-quadratic-denominators"></a>

## Q2. How do you compute $\int\frac{dx}{x^2+1}$ and $\int\frac{dx}{x^2-1}$?

The first is directly a basic formula: $\displaystyle\int\frac{dx}{x^2+1}=\arctan x+C$.

The second uses partial fractions: $\dfrac1{x^2-1}=\dfrac12\left(\dfrac1{x-1}-\dfrac1{x+1}\right)$, giving

$$\int\frac{dx}{x^2-1}=\frac12\ln\left|\frac{x-1}{x+1}\right|+C,$$

and on $|x|<1$ it can also be written $-\operatorname{artanh}x+C$.

(By the way: if you meet $\int\frac{dx}{(x^2+1)^2}$, split the numerator $1=(x^2+1)-x^2$ to get the reduction $J_2=\frac12\arctan x+\frac{x}{2(x^2+1)}+C$.)

> Related topic: [Integration Techniques · Basic integral formulas and Wallis](basic-formulas.md) · asked 2026-11-26

<a id="qa-substitution-bounds"></a>

## Q3. After a substitution, which variable do the integration limits follow? Can I write $\int_{x=a}^b$?

One rule: **the differential is the variable's name tag, and the limits belong to the variable in the differential**. After any substitution, the differential and the limits must be changed to the new variable together, or both kept in the old variable — never mixed.

- If $u=g(x)$: $\displaystyle\int_{x=a}^{b}f(g(x))g'(x)\,dx=\int_{u=g(a)}^{g(b)}f(u)\,du$ (limits become $u$-values, no back-substitution needed).
- If $x=\varphi(t)$: change the limits to the corresponding $t$-values; if monotonicity fails, split into pieces.
- $\int_{x=a}^{b}$ is only a mnemonic notation, not standard; the standard form is $\int_a^b\cdots dx$, or state the variable correspondence explicitly.

> Related topic: [Integration · Integration by substitution](../integration/substitution.md) · asked 2026-11-26

<a id="qa-tangent-half-angle"></a>

## Q4. When do I use the universal substitution $t=\tan(x/2)$? What are the traps?

It is for **rational functions** of $\sin x,\cos x$: let $t=\tan\frac x2$, then

$$\sin x=\frac{2t}{1+t^2},\quad \cos x=\frac{1-t^2}{1+t^2},\quad dx=\frac{2\,dt}{1+t^2},$$

and the integral becomes a rational function of $t$, handled by partial fractions.

Traps: (1) when $x$ crosses $(2k+1)\pi$, $\tan(x/2)$ is undefined; split the interval at such points and treat $t\to\pm\infty$ as improper limits; (2) if the integrand contains only even powers of $\cos x$, or $\sin x\cos x$, using $t=\tan x$ or a differential manipulation is easier; (3) after integrating one usually substitutes $x=2\arctan t$ back — mind the branch.

> Related topic: [Integration Techniques · Rationalizing trigonometric integrands](trig-rational.md) · asked 2026-11-26
