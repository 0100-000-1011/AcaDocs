# Exponential functions and general powers

> Theme: Transcendental Functions · Inverse functions, logarithms and exponentials

## The natural exponential function

$e^x$ is defined as the inverse of $\ln x$ (since $\ln$ is strictly increasing with range $\mathbb R$, the inverse is defined on all reals). Hence $e^x>0$ always, and $e^{x+y}=e^x e^y$ (Thm 2.3.7).

![Graph of eˣ](../assets/figs/exponential.svg)

**Proposition (Prop 2.3.8)** $e^x$ is strictly increasing and strictly convex ($(e^x)'=(e^x)''=e^x>0$).

## Derivative

By the inverse-function theorem ([Thm 2.3.2](inverse-function.md)):

$$(e^x)'=\frac1{(\ln)'(e^x)}=\frac1{1/e^x}=e^x.$$

That is, $e^x$ is its own derivative — the root of its ubiquity in differential equations and growth models. The lecture also gives another derivation using the limit $\lim_{h\to0}\frac{e^h-1}{h}=1$ (Ex 2.3.15).

## General powers and general exponentials

**Definition (Def 2.3.9)** For $a>0$ define

$$a^x=e^{x\ln a},\qquad x^\alpha=e^{\alpha\ln x}\ (x>0).$$

This definition unifies the cases "irrational exponent" and "both base and exponent are variables". Hence $(a^x)'=a^x\ln a$ and $(x^\alpha)'=\alpha x^{\alpha-1}$ for real $\alpha$.

## Differentiating mixed powers: examples

For $y=x^x$, write $x^x=e^{x\ln x}$; then

$$y'=e^{x\ln x}\cdot(\ln x+1)=x^x(\ln x+1).$$

This is the essence of logarithmic differentiation: every power-exponential function becomes a composite of $e^{(\cdot)}$.

!!! note "Lecture reference"
    L24 §3.3: Thm 2.3.7 (p6), Prop 2.3.8 (p9), Ex 2.3.15 (p11), Def 2.3.9 (p29).
