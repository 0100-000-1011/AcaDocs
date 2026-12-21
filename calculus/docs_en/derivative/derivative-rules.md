# Differentiation rules

> Theme: Derivatives and Differentials · Derivatives and rules

## Basic differentiation rules

Once the limit definition of the derivative is accepted, a whole set of rules follows. Let $f,g$ be differentiable and $c$ a constant:

- $(f\pm g)'=f'\pm g'$;
- $(cf)'=cf'$;
- **Product rule** $(fg)'=f'g+fg'$;
- **Quotient rule** $\left(\dfrac fg\right)'=\dfrac{f'g-fg'}{g^2}\ (g\ne0)$;
- **Power rule** $(x^n)'=nx^{n-1}$ (for integer $n$; for real exponents see [general powers](../transcendental/exponential.md)).

The product rule is not $(fg)'=f'g'$ — the most common beginner's mistake. The proof adds and subtracts a term: $f(x+h)g(x+h)-f(x)g(x)=[f(x+h)-f(x)]g(x+h)+f(x)[g(x+h)-g(x)]$, then divides by $h$ and takes the limit.

## The chain rule

**Theorem (Thm 1.2.3, Chain Rule)** If $g$ is differentiable at $a$ and $f$ is differentiable at $g(a)$, then the composite $f\circ g$ is differentiable at $a$, and

$$(f\circ g)'(a)=f'\big(g(a)\big)\cdot g'(a).$$

That is, "derivative of the outer function times derivative of the inner function". It is the most-used rule in differentiation. Two common mistakes: forgetting the inner derivative (e.g. writing $(\sin x^2)'$ as $\cos x^2$), and confusing inner with outer. A safe method is to name the intermediate variable $u=g(x)$, differentiate $f(u)$ first, then multiply by $u'$.

## Higher derivatives

The derivative of $f'$ is written $f''$ (second order), and continuing gives $f^{(n)}$. For products there is the **Leibniz formula** (Example 1.2.8 in the lecture):

$$(fg)^{(n)}=\sum_{k=0}^n\binom nk f^{(k)}g^{(n-k)},$$

formally identical to the binomial theorem.

## Implicit differentiation

Some functions are given implicitly by an equation $F(x,y)=0$ (such as $x^3+y^3=9xy$). **Implicit differentiation** treats $y$ as a function of $x$, differentiates both sides with respect to $x$ (using the chain rule, i.e. multiplying any term containing $y$ by $y'$), and then solves for $y'$.

For example, differentiating $x^2+y^2=1$ gives $2x+2yy'=0$, so $y'=-x/y$ (where $y\ne0$). Examples 1.2.10–1.2.13 in the lecture illustrate implicit differentiation and its higher-order version, and also use it to derive $(\arcsin x)'=1/\sqrt{1-x^2}$ (consistent with [the derivative of an inverse function](../transcendental/inverse-function.md)).

!!! note "Lecture reference"
    L9 §2.2: basic rules (p3), Thm 1.2.3 chain rule (p9), higher derivatives and Leibniz (p26–40), implicit differentiation (p41–63).
