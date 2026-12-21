# The logarithmic function ln

> Theme: Transcendental Functions · Inverse functions, logarithms and exponentials

## The natural logarithm: defined by an integral

Traditionally $\ln x$ is defined as the inverse of $e^x$, but the lecture takes a more self-contained route — **define it first by an integral**, then recover the exponential.

**Definition (Def 2.3.3)** For $x>0$,

$$\ln x=\int_1^x\frac{dt}{t}.$$

The number $e$ is defined as the number with $\ln e=1$ (existence and uniqueness follow from strict monotonicity of $\ln$).

![Graph of ln](../assets/figs/logarithm.svg)

The advantage of this definition: all properties of $\ln$ reduce to properties of the integral. For example $\ln x$ is positive for $x>1$ (integral of a positive function) and negative for $0<x<1$ (reversed integral).

## Basic properties of the logarithm

**Theorem (Thm 2.3.4)** $\ln(xy)=\ln x+\ln y$, $\ln(x^r)=r\ln x$ ($r$ rational), $\ln 1=0$, $\ln(1/x)=-\ln x$.

Sample proof: $\ln(xy)-\ln x=\int_1^{xy}\frac{dt}{t}-\int_1^x\frac{dt}{t}=\int_x^{xy}\frac{dt}t$; substituting $t=xs$ gives $\int_1^y\frac{ds}{s}=\ln y$.

**Proposition (Prop 2.3.5)** $\ln x$ is strictly increasing and strictly concave on $(0,\infty)$ ($(\ln x)''=-1/x^2<0$), and $\lim_{x\to\infty}\frac{\ln x}{x^p}=0$ for every $p>0$ — logarithmic growth is slower than any power (see [orders of growth](../lhopital-taylor/orders.md)).

## Derivative and integral

The FTC immediately gives $(\ln x)'=1/x$. Hence $\int\frac{dx}{x}=\ln|x|+C$ (the absolute value makes it valid for $x<0$ too).

Integration by parts gives $\int\ln x\,dx=x\ln x-x+C$. The lecture also uses **logarithmic differentiation** for "power-exponential" functions such as $x^x$ or $\prod f_i(x)^{g_i}$: take logarithms to turn products/quotients/powers into sums/differences/multiples, then differentiate (Example 2.3.6).

## An example of uniqueness

Example 2.3.4 in the lecture proves: if a continuous function $f$ satisfies $f(xy)=f(x)+f(y)$, then $f(x)=c\ln x$. This explains why the logarithm is the unique continuous function turning multiplication into addition.

!!! note "Lecture reference"
    L23 §3.2: Def 2.3.3 (p3), Thm 2.3.4 (p9), Prop 2.3.5 (p14), derivative and logarithmic differentiation (p22–29). Homework: HW7:Q10 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW7:Q10

#### Question 10（Extra）

求所有连续 $f: (0, \infty) \to \mathbb{R}$ 满足 $f(xy) = f(x) + f(y)$。

**构造步骤**：

1. 取 $x = y = 1$：$f(1) = 2f(1) \Longrightarrow$ **$f(1) = 0$**。
2. 取 $y = 1/x$：$0 = f(1) = f(x) + f(1/x) \Longrightarrow$ **$f(1/x) = -f(x)$**。
3. 归纳：$f(x^{n}) = nf(x)$（$n \in \mathbb{N}$），再由 2 得对 $n \in \mathbb{Z}$ 成立。
4. 对 $m \in \mathbb{Z}$、$n \in \mathbb{N}$：$f(x^{m/n})\cdot n = f((x^{m/n})^n) = f(x^m) = mf(x)$，故 **$f(x^{m/n}) = (m/n)f(x)$**，即 $f(x^r) = rf(x)$ 对一切 $r \in \mathbb{Q}$。
5. 设 $r \in \mathbb{R}$，取有理数列 $r_{k} \to r$。由指数函数的连续性 $x^{r_{k}} \to x^r$，再用 f 的连续性：

$$f(x^r) = \lim_k f(x^{r_k}) = \lim_k r_k f(x) = r f(x)$$

6. 特取 $x = e$、$r = \ln u$（$u > 0$）：$u = e^{\ln u}$，故

$$f(u) = f\big(e^{\ln u}\big) = (\ln u)\,f(e)$$

**结论**：设 $c = f(e)$，则 **$f(x) = c\cdot \ln x$**，$c \in \mathbb{R}$ 任意。

**验证**：$c\cdot \ln(xy) = c(\ln x + \ln y)$，且连续，确实满足。∎

（连续性不可省：不连续时可用 Hamel 基构造病态解。本题的全部内容就是“ln 是唯一（相差常数倍的）连续对数型函数”，对应 L23 p9 Thm 2.3.4 的一套运算律。）

---
