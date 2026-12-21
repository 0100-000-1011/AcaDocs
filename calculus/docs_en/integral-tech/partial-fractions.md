# Rational functions and partial fractions

> Theme: Integration Techniques · Rational functions and partial fractions

## The idea of integrating rational functions

The integral of a rational function $R(x)=\frac{P(x)}{Q(x)}$ ($P,Q$ polynomials) has a complete algorithm: split it into a sum of **partial fractions**, each of which can be integrated.

## Step 1: make it proper

If $\deg P\ge\deg Q$, first divide: $R(x)=S(x)+\frac{P_1(x)}{Q(x)}$, where $\frac{P_1}{Q}$ is **proper** ($\deg P_1<\deg Q$). The polynomial part $S$ is integrated directly.

## Step 2: factor the denominator

By the fundamental theorem of algebra, $Q$ factors into linear factors over $\mathbb C$; pairing conjugate roots gives the **irreducible factorisation over $\mathbb R$**

$$Q(x)=a\prod_j(x-r_j)^{m_j}\prod_l(x^2+p_lx+q_l)^{n_l},$$

where each quadratic factor has negative discriminant (so cannot be factored further).

## Step 3: write the partial-fraction form

**Proposition (Prop 2.5.1)** A proper fraction decomposes uniquely as

$$\frac{P(x)}{Q(x)}=\sum_{j,k}\frac{A_{jk}}{(x-r_j)^k}+\sum_{l,k}\frac{B_{lk}x+C_{lk}}{(x^2+p_lx+q_l)^k}.$$

Each $(x-r)^m$ contributes $m$ terms, each irreducible quadratic $(x^2+px+q)^n$ contributes $n$ terms (with a linear numerator).

## Step 4: integrate term by term

Two kinds of basic terms:

- $\displaystyle\int\frac{dx}{(x-a)^n}$: a power (for $n=1$, $\ln|x-a|$);
- $\displaystyle\int\frac{Lx+M}{(x^2+px+q)^n}dx$: complete the square with $u=x+\frac p2$, reducing to $\int\frac{du}{(u^2+b^2)^n}$ and $\int\frac{u\,du}{(u^2+b^2)^n}$; the latter by $v=u^2+b^2$, the former by the **reduction formula $J_n$** (Ex 2.5.7):

$$J_n=\frac{2n-3}{2(n-1)b^2}J_{n-1}+\frac{u}{2(n-1)b^2(u^2+b^2)^{n-1}},\quad J_1=\frac1b\arctan\frac ub.$$

## Heaviside cover-up method

For **distinct linear factors**, the coefficients $A_j$ can be found at a glance by the cover-up method:

$$A_j=\left.\frac{P(x)}{Q(x)/(x-r_j)}\right|_{x=r_j},$$

i.e. cover up $(x-r_j)$ and substitute $x=r_j$. Example 2.5.9 in the lecture demonstrates this.

## Typical examples

Example 2.5.8 in the lecture: $\int\frac{dx}{x^4-1}$ (factor $(x^2-1)(x^2+1)$), $\int\frac{dx}{x^4+1}$ (use $x^4+1=(x^2+1)^2-2x^2$ to split into two quadratic factors), $\int\frac{x^2+1}{(x^2-2x+2)^2}dx$ (use $J_2$).

!!! note "Lecture reference"
    L34 §5.3.1–2: irreducible factorisation (p3–10), reduction for $J_n$ (p13–19), Prop 2.5.1 (p20–23), the four-step method (p25–29), Heaviside (p47–54), Ex 2.5.8 (p32–46). Homework: HW10:Q2 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW10:Q2

##### Q2

###### (a) $\displaystyle\int_0^1\frac{dx}{(x+1)^2(x+2)}$

$$\frac{1}{(x+1)^2(x+2)} = \frac{A}{x+1}+\frac{B}{(x+1)^2}+\frac{C}{x+2}$$

Clearing fractions：$1 = A(x+1)(x+2)+B(x+2)+C(x+1)^2$。

- $x=-1$：$B = 1$；$x=-2$：$C = 1$；比较 $x^2$ 系数：$A+C = 0 \Rightarrow A = -1$。（验证常数项：$2A+2B+C = -2+2+1 = 1$ ✓）

$$\int_0^1\Big(\frac{-1}{x+1}+\frac{1}{(x+1)^2}+\frac{1}{x+2}\Big)dx = \Big[\ln\frac{x+2}{x+1} - \frac{1}{x+1}\Big]_0^1 = \ln\frac32-\frac12-\ln2+1$$

$$= \boxed{\frac12 - \ln\frac43}$$

###### (b) $\displaystyle\int_0^1\frac{3x^2+x+1}{(x^2+1)(x^2+2x+2)}\,dx$

两个互约二次因子（L34/L35）：

$$\frac{3x^2+x+1}{(x^2+1)(x^2+2x+2)} = \frac{Ax+B}{x^2+1}+\frac{Cx+D}{x^2+2x+2}$$

展开比较系数：$x^3{:}\ A+C=0$；$x^2{:}\ 2A+B+D=3$；$x{:}\ 2A+2B+C=1$；$x^0{:}\ 2B+D=1$。解得 $A=1,\ B=0,\ C=-1,\ D=1$：

$$\frac{x}{x^2+1} + \frac{1-x}{x^2+2x+2}$$

- 第一块：$\frac12\ln(x^2+1)\Big\vert_0^1 = \frac{\ln2}{2}$
- 第二块：把分子写成 $-\frac12(2x+2)+2$：

$$\int_0^1\frac{1-x}{x^2+2x+2}dx = -\frac12\ln(x^2+2x+2)\Big\vert_0^1 + 2\int_0^1\frac{dx}{(x+1)^2+1} = -\frac{\ln5}{2}+\frac{\ln2}{2}+2\Big[\arctan(x+1)\Big]_0^1$$

合计：

$$\boxed{\ln 2 - \frac{\ln 5}{2} + 2\arctan 2 - \frac{\pi}{2}}$$

###### (c) $\displaystyle\int_0^1\frac{x^3+2}{x^3+1}\,dx$

先做多项式除法（L34 p11–14）：$\dfrac{x^3+2}{x^3+1} = 1 + \dfrac{1}{x^3+1}$。

$$\frac{1}{x^3+1} = \frac{1}{(x+1)(x^2-x+1)} = \frac{A}{x+1}+\frac{Bx+C}{x^2-x+1}$$

$1 = A(x^2-x+1)+(Bx+C)(x+1)$：$x=-1 \Rightarrow A=\frac13$；$x^2{:}\ A+B=0 \Rightarrow B=-\frac13$；常数：$A+C=1 \Rightarrow C=\frac23$。

$$\int_0^1\frac{dx}{x^3+1} = \frac{\ln2}{3}+\int_0^1\frac{-\frac x3+\frac23}{x^2-x+1}dx$$

分子凑导数：$-\frac x3+\frac23 = -\frac16(2x-1)+\frac12$：

$$-\frac16\ln(x^2-x+1)\Big\vert_0^1 + \frac12\int_0^1\frac{dx}{(x-\frac12)^2+\frac34} = \frac{1}{\sqrt3}\arctan\frac{2x-1}{\sqrt3}\Big\vert_0^1 = \frac{1}{\sqrt3}\cdot\frac{\pi}{3}$$

（$x^2-x+1$ 在 $[0,1]$ 端点值相同，$\ln$ 项消掉。）

$$\boxed{1 + \frac{\ln 2}{3} + \frac{\pi}{3\sqrt3}}$$

###### (d) $\displaystyle\int_{-1}^0\frac{dx}{(x^2+2x+2)^2}$

$u = x+1\ (u: 0\to1)$：$\int_0^1\frac{du}{(u^2+1)^2}$。

降次公式（$u=\tan t$ 导出）：$\displaystyle\int\frac{du}{(u^2+1)^2} = \frac{u}{2(u^2+1)}+\frac{1}{2}\arctan u + C$。

$$\Big[\frac{u}{2(u^2+1)}+\frac12\arctan u\Big]_0^1 = \frac14+\frac{\pi}{8} = \boxed{\frac14+\frac{\pi}{8}}$$

---
