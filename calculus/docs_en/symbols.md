# Symbol Table

Notation used throughout MAT1011 Honors Calculus I, organised in the style of the OI-wiki symbol table: the number $n\,k.m$ has $k$ as the category index; a symbol with different meanings in different contexts is listed separately.

## 1. Logic and sets

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n1.1 | $∈$ | belongs to | $x∈[a,b]$, $x∈\mathbb R$ |
| n1.2 | $⊂$ | is contained in (subset) | $\{x_n\}⊂I$, $I$ an interval |
| n1.3 | $∀$ | universal quantifier "for all" | $∀ε>0$ there exists $δ>0$ ... |
| n1.4 | $∃$ | existential quantifier "there exists" | $∃δ>0$; $∃!$ means "exists uniquely" |
| n1.5 | $⇒$, $\Longrightarrow$ | implies | $f'(x)>0$ on an interval $⇒$ $f$ is increasing |
| n1.6 | $⇔$, $\iff$, $\Longleftrightarrow$ | if and only if | $f$ integrable $⇔$ $\overline J=\underline J$ |
| n1.7 | $:=$ | defined to be | $\int_a^\infty f:=\lim_{b\to\infty}\int_a^b f$ |
| n1.8 | $≠$ | not equal to | $g'(x)≠0$ |
| n1.9 | $≈$ | approximately equal | $f(x)≈f(a)+f'(a)(x-a)$ |
| n1.10 | $∼$ | asymptotically equivalent (equivalent infinitesimals) | $\sin x∼x$ as $x→0$; $g∼f$ means $g=f+o(f)$ |
| n1.11 | $≺$ | lower order | $f≺g\iff\lim f/g=0$; $\ln x≺x^\alpha≺e^{bx}$ |
| n1.12 | $→$ | tends to / converges to | $x→a$, $a_n→L$, $x→+∞$ |
| n1.13 | $↦$ | maps to | $n↦a_n$ (a sequence is a function on positive integers) |
| n1.14 | $∘$ | composition | $(g∘f)(x)=g(f(x))$ |
| n1.15 | $≡$ | identically equal | $f'≡0⇒f$ is constant |
| n1.16 | $±$ | plus or minus (two cases) | $x→±∞$; $x=±1$ |
| n1.17 | $·$, $×$ | multiplication / scalar product | $\Delta x_i·f(x_i^*)$; $\Omega=[a,b]×\mathbb R$ |
| n1.18 | $!$ | factorial | $n!=1·2·\cdots·n$, $0!=1$ |

## 2. Number sets, intervals and bounds

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n2.1 | $\mathbb R$ | set of real numbers | the range of $\ln x$ is $\mathbb R$ |
| n2.2 | $\mathbb Q$ | set of rational numbers | Dirichlet function $\mathbf 1_{\mathbb Q}$, see n3.10 |
| n2.3 | $[a,b]$ | closed interval | $\{x∈\mathbb R:a≤x≤b\}$ |
| n2.4 | $(a,b)$ | open interval | $\{x∈\mathbb R:a<x<b\}$ |
| n2.5 | $[a,b)$, $(a,b]$ | half-open intervals | square bracket includes the endpoint, round bracket excludes it |
| n2.6 | $(a,+∞)$, $(-∞,b]$ | unbounded intervals | endpoint conventions as above |
| n2.7 | $+∞$, $-∞$, $∞$ | infinity (not a number) | $x→+∞$; $\lim_{x\to c}f(x)=+∞$ |
| n2.8 | $±∞$ | plus or minus infinity | $x→±∞$ |
| n2.9 | $\vert x\vert$ | absolute value | $\vert x-a\vert<δ$; $\vert f(x)-L\vert<ε$ |
| n2.10 | $\lfloor x\rfloor$ | floor | $\lfloor x\rfloor≤x<\lfloor x\rfloor+1$; e.g. $\lfloor2.4\rfloor=2$ |
| n2.11 | $\sup S$ | supremum (least upper bound) | $M=\sup S$; the supremum theorem is the root of completeness |
| n2.12 | $\inf S$ | infimum (greatest lower bound) | $\overline J=\inf_P S(P)$ |
| n2.13 | $\max$, $\min$ | maximum, minimum | $\max_{n≤j≤m}\vert a_j\vert$; $m_i=\inf_{[x_{i-1},x_i]}f$ |

## 3. Functions, mappings and function classes

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n3.1 | $f(x)$ | value of $f$ at $x$ | $y=f(x)$ |
| n3.2 | $f^{-1}$ | inverse function | $(\sin^{-1}x)'=1/\sqrt{1-x^2}$; not the reciprocal $1/f$ |
| n3.3 | $O(g)$ | big O (same or lower order) | $f(x)=O(g(x))$: $\vert f\vert≤C\vert g\vert$ near $x→a$ |
| n3.4 | $o(g)$ | little o (strictly lower order) | $f=o(g)\iff f/g→0$; $\sin x=x+o(x)$ |
| n3.5 | $\binom nk$ | binomial coefficient | $\binom nk=\frac{n!}{k!(n-k)!}$ (used in the Leibniz formula) |
| n3.6 | $\deg P$ | degree of a polynomial | partial fractions require $\deg P<\deg Q$ |
| n3.7 | $\mathrm{av}(f)$ | average value on an interval | $\mathrm{av}(f)=\frac1{b-a}\int_a^b f(x)\,dx$ |
| n3.8 | $\operatorname{supp}\rho$ | support (closure of the nonzero set) | $\operatorname{supp}\rho⊂[-1,1]$ |
| n3.9 | $ω_f(ε)$ | modulus of continuity | $\vert f(x')-f(x'')\vert≤ω_f(δ)$ when $\vert x'-x''\vert<δ$ |
| n3.10 | $\mathbf 1_A$ | indicator function | $\mathbf 1_{\mathbb Q}$ is the Dirichlet function |
| n3.11 | $C^1$, $C_c^\infty$ | continuously differentiable class; smooth compactly supported class | $f_y$ continuous ($C^1$) $⇒$ locally Lipschitz; test functions lie in $C_c^\infty$ |
| n3.12 | $\xi$ | intermediate point | $f'(\xi)=\frac{f(b)-f(a)}{b-a}$, $\xi∈(a,b)$ (see n5.6) |
| n3.13 | $L(x)$ | linearisation | $L(x)=f(a)+f'(a)(x-a)$ |
| n3.14 | $x^*$ | limit of Newton iteration (root) | $\vert x_{n+1}-x^*\vert≤C\vert x_n-x^*\vert^2$ |
| n3.15 | $\mathcal F$ | family of curves | orthogonal trajectories meet every curve of $\mathcal F$ at a right angle |

## 4. Limits and continuity

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n4.1 | $\lim_{x\to a}f(x)=L$ | limit (ε–δ definition) | $∀ε>0$, $∃δ>0$, $0<\vert x-a\vert<δ⇒\vert f(x)-L\vert<ε$ |
| n4.2 | $\lim_{x\to a^+}f$, $\lim_{x\to a^-}f$ | right limit, left limit | replace $0<\vert x-a\vert<δ$ by $a<x<a+δ$ or $a-δ<x<a$ |
| n4.3 | $\lim_{x\to c^±}f(x)=±∞$ | infinite limits | vertical asymptotes; for $x→\pm\infty$ replace $δ$ by $M$ |
| n4.4 | $\lim_{x\to+\infty}f$, $\lim_{x\to-\infty}f$ | limits at infinity | horizontal asymptotes |
| n4.5 | $ε$ | prescribed output accuracy | $\vert f(x)-L\vert<ε$ |
| n4.6 | $δ$ | input accuracy determined by $ε$ | $δ$ may depend on $ε$ |
| n4.7 | $N$ | tail threshold for sequences | $n>N⇒\vert a_n-L\vert<ε$ |
| n4.8 | $\limsup$ | limit superior | used in series-tests remarks to control tail sums |
| n4.9 | $M_i$, $m_i$ | supremum, infimum on a subinterval | $M_i=\sup_{[x_{i-1},x_i]}f$, $m_i=\inf_{[x_{i-1},x_i]}f$ |
| n4.10 | $ω_i$ | oscillation on a subinterval | $ω_i=M_i-m_i$; integrability criterion $\sum ω_i\Delta x_i$ |

## 5. Derivatives, differentials and Taylor

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n5.1 | $f'(x)$, $f''(x)$, $f^{(n)}(x)$ | first, second, $n$-th derivative | $(fg)^{(n)}=\sum_{k=0}^n\binom nk f^{(k)}g^{(n-k)}$ |
| n5.2 | $\frac{dy}{dx}$, $\frac{df}{dx}$, $\frac{d}{dx}$ | derivative notation | also written $\frac{d}{dx}f(x)$ |
| n5.3 | $\frac{d^n y}{dx^n}$ | $n$-th derivative | |
| n5.4 | $\Delta x$, $\Delta y$ | increments of the independent, dependent variable | $\Delta y=f'(a)\Delta x+o(\Delta x)$ |
| n5.5 | $dx$, $dy$, $df$ | differentials | $dy=f'(a)\,dx$, $dx=\Delta x$; $\Delta y≈dy$ |
| n5.6 | $\xi$ | point in the mean value theorems | Rolle/Lagrange/Cauchy and the integral mean value theorem |
| n5.7 | $R_n(x)$ | Taylor remainder | $R_n(x)=f(x)-\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k$ |
| n5.8 | $o((x-a)^n)$, $O((x-a)^{n+1})$ | Peano / higher-order Taylor remainder | see n3.3, n3.4 |
| n5.9 | $I_n$ | Wallis integral | $I_n=\int_0^{\pi/2}\sin^n x\,dx$, $I_n=\frac{n-1}{n}I_{n-2}$ |
| n5.10 | $\frac{d}{dx}$, $\frac{d^n}{dx^n}$ | differentiation operators | $\frac{d}{dx}$ is the operator $f↦f'$ |

## 6. Integrals

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n6.1 | $\int f(x)\,dx$ | indefinite integral (family of antiderivatives) | result contains $+C$ |
| n6.2 | $\int_a^b f(x)\,dx$ | definite integral (Riemann integral) | $a$ lower limit, $b$ upper limit |
| n6.3 | $F(x)=\int_a^x f(t)\,dt$ | variable-upper-limit integral | the main object of the Fundamental Theorem (FTC) |
| n6.4 | $P:a=x_0<x_1<\cdots<x_n=b$ | partition | $\Delta x_i=x_i-x_{i-1}$ |
| n6.5 | $\Vert P\Vert$ | norm of the partition (widest subinterval) | $\Vert P\Vert=\max_i\Delta x_i$ |
| n6.6 | $x_i^*$ | sample point in the $i$-th subinterval | $x_i^*∈[x_{i-1},x_i]$ |
| n6.7 | $R(P,f)$ | Riemann sum | $R(P,f)=\sum_{i=1}^n f(x_i^*)\,\Delta x_i$ |
| n6.8 | $S(P)$, $s(P)$ | Darboux upper sum, lower sum | $S(P)=\sum M_i\Delta x_i$, $s(P)=\sum m_i\Delta x_i$ |
| n6.9 | $\overline J$, $\underline J$ | upper integral, lower integral | $\overline J=\inf_P S(P)$, $\underline J=\sup_P s(P)$ |
| n6.10 | $\mathrm{av}(f)$ | average value | $\mathrm{av}(f)=\frac1{b-a}\int_a^b f$ |
| n6.11 | $\mathrm{PV}$ | Cauchy principal value | $\mathrm{PV}\int_{-\infty}^{\infty}\sin x\,dx=0$ (symmetric truncation) |
| n6.12 | $\int_a^\infty f$, $\int_{-\infty}^b f$, $\int_{-\infty}^{\infty}f$ | improper integrals over unbounded intervals | the two-sided one requires both halves to converge independently |
| n6.13 | $\int_a^c f$ ($c$ a singular point) | improper integral of an unbounded integrand | $\int_a^c f=\lim_{t\to c^-}\int_a^t f$ |
| n6.14 | $\iint$ | double integral | $\iint e^{-(x^2+y^2)}\,dx\,dy$ |
| n6.15 | $\int_a^b fg$ | integral of a product | the second mean value formula (see dirichlet-abel) |

## 7. Sequences and series

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n7.1 | $\{a_n\}$ | sequence | $n↦a_n$, $n∈\mathbb N^+$ |
| n7.2 | $s_n=\sum_{k=1}^n a_k$ | $n$-th partial sum | the limit of partial sums defines the sum of a series |
| n7.3 | $\sum_{k=1}^\infty a_k=s$ | infinite series and its sum | converges $⇔$ $s_n→s$ |
| n7.4 | $\rho$ | limit in the ratio / root tests | $\lim\vert a_{k+1}/a_k\vert=\rho$; $\rho<1$ converges, $\rho>1$ diverges, $\rho=1$ inconclusive |
| n7.5 | $\sigma_j$ | partial sums in Abel summation by parts | $\sigma_j=\sum_{k≤j}b_k$ |
| n7.6 | $\sum_{k=1}^\infty\frac1{k^p}$ | $p$-series | converges $⇔$ $p>1$ (integral test) |
| n7.7 | $\gamma$ | Euler–Mascheroni constant | $\gamma=\lim_{n\to\infty}\big(\sum_{k=1}^n\frac1k-\ln n\big)≈0.57721$ |
| n7.8 | $n!$ | factorial (common in the ratio test) | $\sum\frac1{n!}$ converges |

## 8. Exponential, logarithmic, trigonometric and hyperbolic functions

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n8.1 | $e$ | base of the natural logarithm | $e=\lim_{n\to\infty}\big(1+\frac1n\big)^n≈2.71828$ |
| n8.2 | $e^x$ | natural exponential function | inverse of $\ln x$; $(e^x)'=e^x$ |
| n8.3 | $a^x$, $x^\alpha$ | exponential / power function | general power $x^\alpha=e^{\alpha\ln x}$ |
| n8.4 | $\ln x$ | natural logarithm | $\ln x=\log_e x$; $(\ln x)'=1/x$ |
| n8.5 | $\pi$ | pi | $3.14159\cdots$ |
| n8.6 | $\sin x$, $\cos x$, $\tan x$, $\sec x$ | sine, cosine, tangent, secant | $\tan x=\sin x/\cos x$, $\sec x=1/\cos x$ |
| n8.7 | $\arcsin x$, $\arccos x$, $\arctan x$ | inverse trigonometric functions (principal values) | $\arcsin x∈[-\pi/2,\pi/2]$ |
| n8.8 | $\operatorname{arccot}x$, $\operatorname{arcsec}x$, $\operatorname{arccsc}x$ | remaining inverse trigonometric functions | also written $\cot^{-1}$, $\sec^{-1}$, $\csc^{-1}$ |
| n8.9 | $\sinh x$, $\cosh x$, $\tanh x$, $\coth x$ | hyperbolic functions | $\sinh x=\frac{e^x-e^{-x}}2$, $\cosh x=\frac{e^x+e^{-x}}2$ |
| n8.10 | $\operatorname{arsinh}x$, $\sinh^{-1}x$ | inverse hyperbolic sine | $(\operatorname{arsinh}x)'=1/\sqrt{1+x^2}$ |
| n8.11 | $\sin^n x$ | $n$-th power of $\sin x$ | $\sin^n x=(\sin x)^n$ (written this way for $n≥2$) |
| n8.12 | $\theta$ | angle variable | $\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$ |
| n8.13 | $\sqrt{a}$ | square root ($k$-th root written $\sqrt[k]{a}$) | $\sqrt{1+x^2}$; $\sqrt[k]{\vert a_k\vert}$ |
| n8.14 | $\cos^2x$, $\sin^2x$ | powers of trigonometric functions (shorthand) | $\cos^2x+\sin^2x=1$ |

## 9. Complex numbers, Fourier and the δ distribution

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n9.1 | $i$ | imaginary unit | $i^2=-1$; $e^{i\theta}=\cos\theta+i\sin\theta$ |
| n9.2 | $\bar z$ | complex conjugate | $\bar A$ is the conjugate of $A$ (partial fractions proof); $\bar x_0$ |
| n9.3 | $F[f](\xi)$ | Fourier transform | $F[f](\xi)=\int_{-\infty}^{\infty}e^{-i\xi x}f(x)\,dx$ |
| n9.4 | $F^{-1}[g](x)$ | inverse Fourier transform | $F^{-1}[g](x)=\frac1{2\pi}\int_{-\infty}^{\infty}e^{ix\xi}g(\xi)\,d\xi$ |
| n9.5 | $\hat f(\xi)$ | shorthand for the Fourier transform | $\hat f=F[f]$, $\hat y=F[y]$ |
| n9.6 | $\delta(x)$ | Dirac δ distribution (generalised function) | $\int_{-\infty}^{\infty}f(y)\delta(x-y)\,dy=f(x)$ |
| n9.7 | $\delta_\varepsilon(u)$ | approximate identity (approximation of δ) | $\delta_\varepsilon(u)=\frac1\varepsilon\rho(u/\varepsilon)$, $\int\delta_\varepsilon=1$ |
| n9.8 | $\rho$ | kernel ($\rho≥0$, $\int\rho=1$) | $\operatorname{supp}\rho⊂[-1,1]$ |
| n9.9 | $\delta_{ij}$ | Kronecker delta | $1$ if $i=j$, else $0$; $\sum_j f_j\delta_{ij}=f_i$ |
| n9.10 | $*$ | convolution | $(f*g)(x)=\int f(y)g(x-y)\,dy$; $f*\delta=f$ |
| n9.11 | $\delta(x-y)$ | δ kernel | used for convolution and the sifting property |

## 10. Differential equations

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n10.1 | $y'=f(x,y)$ | first-order ODE in normal form | a solution is $y=\varphi(x)$ |
| n10.2 | $y(x_0)=y_0$ | initial condition (IVP) | initial value problem |
| n10.3 | $\varphi(x)$ | solution of the ODE | $\varphi'(x)=f(x,\varphi(x))$ for $x∈I$ |
| n10.4 | $I$ | interval of existence | a solution matters only on its interval of existence and may blow up at an endpoint |
| n10.5 | $\mu(x)$ | integrating factor for first-order linear ODEs | $\mu(x)=e^{\tilde P(x)}$ |
| n10.6 | $\tilde P(x)$ | an antiderivative of the coefficient $P$ | $\tilde P(x)=\int_a^x P(s)\,ds$ |
| n10.7 | $\Omega=[a,b]×\mathbb R$ | domain of $f$ | domain in the global existence–uniqueness theorem (Thm 3.1.2) |
| n10.8 | $\dot x$, $\dot y$ | time derivatives | autonomous system $\dot x=F(x,y)$, $\dot y=G(x,y)$ |
| n10.9 | $x_{k+1}=x_k+dx$, $y_{k+1}=y_k+f(x_k,y_k)dx$ | Euler iteration | $dx$ is the step; $k=0,1,2,\dots$ |
| n10.10 | $L$ | Lipschitz constant | $\vert f(x,y_1)-f(x,y_2)\vert≤L\vert y_1-y_2\vert$ |
| n10.11 | $C$ | constant of integration | arbitrary constant in indefinite integrals and one-parameter families $y=Ce^{kx}$ |
| n10.12 | $F(x,y)$ | right-hand side of the family $y'=F(x,y)$ | orthogonal trajectories satisfy $y'=-1/F(x,y)$ |

## 11. Other notation and abbreviations

| No. | Symbol | Meaning | Notes and examples |
|---|---|---|---|
| n11.1 | $\Gamma(s)$ | Gamma function | $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}\,dx$ ($s>0$) |
| n11.2 | $\mathrm B(p,q)$ | Beta function | $\mathrm B(p,q)=\int_0^1 x^{p-1}(1-x)^{q-1}\,dx$ |
| n11.3 | $\zeta$ | Riemann function (notation of Example 1.1.20) | equals $1/q$ at a reduced rational $p/q$, $0$ at irrationals; unrelated to the zeta function |
| n11.4 | $\ell^2$ | square-summable sequences (the $\ell^2$ inequality) | induced by the integral Cauchy–Schwarz inequality |
| n11.5 | $\blacksquare$ | end of proof | placed at the end of a proof |
| n11.6 | IVT | Intermediate Value Theorem | a continuous function assumes every value between its endpoint values |
| n11.7 | EVT | Extreme Value Theorem | a continuous function on a closed interval attains its maximum and minimum |
| n11.8 | FTC | Fundamental Theorem of Calculus | $\frac{d}{dx}\int_a^x f=f(x)$ |
| n11.9 | MCT | Monotone Convergence Theorem | monotone and bounded implies convergent |
| n11.10 | PV | Cauchy principal value | see n6.11 |
| n11.11 | IVP | Initial Value Problem | see n10.2 |

## 12. Lecture and homework citation notation

| No. | Notation | Meaning | Example |
|---|---|---|---|
| n12.1 | L15 | Lecture 15 | L47 §1.1 |
| n12.2 | §1.1 | section number of the lecture notes | citation of a subsection |
| n12.3 | Thm / Def / Prop / Lem / Cor / Ex | theorem / definition / proposition / lemma / corollary / example | Thm 2.1.4, Ex 2.6.30 |
| n12.4 | Question | discussion question in the notes | Question 2.4.31 |
| n12.5 | HW5:Q3 | Homework 5, Question 3 | appears under Examples and Exercises on topic pages |
| n12.6 | Ch.2 | chapter of the notes | Ch.2 Def 1.2.1 |
