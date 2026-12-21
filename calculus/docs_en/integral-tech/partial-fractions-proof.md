# Proof of the partial fraction theorem

> Theme: Integration Techniques · Rational functions and partial fractions

## Proof of the partial fraction theorem

The previous page gave the **form and use** of the partial fraction decomposition; here we supply the **existence and uniqueness** proof of Prop 2.5.1 (Lecture 35, starred, optional reading).

## The key lemma: peeling off one linear factor

Let $Q(x)=(x-x_0)^m Q_1(x)$ with $Q_1(x_0)\ne0$. Then for any numerator $P$ ($\deg P<\deg Q$), there is a unique decomposition

$$\frac{P(x)}{(x-x_0)^m Q_1(x)}=\frac{T(x)}{(x-x_0)^m}+\frac{P_1(x)}{Q_1(x)},$$

with $\deg T\le m-1$ and $\deg P_1\le\deg Q_1-1$.

**Proof method**: multiply both sides by $Q$ to get the polynomial identity

$$P(x)=T(x)Q_1(x)+P_1(x)(x-x_0)^m.$$

Comparing coefficients gives a linear system with $m$ unknowns for $T$ and $\deg Q_1$ unknowns for $P_1$. The key point is that the coefficient matrix for $T$ is **lower triangular** with diagonal entries $Q_1(x_0)\ne0$; hence its determinant is nonzero and the system has a unique solution. This gives existence and uniqueness at once.

## Peeling successively and induction

**Step 2**: apply the lemma repeatedly; first peel one term $T/(x-x_0)^m$ from $(x-x_0)^m$, then peel the next factor from the remaining proper fraction $\frac{P_1}{Q_1}$, and continue by induction until the denominator has only linear or irreducible quadratic factors.

## Handling complex conjugate roots

**Step 3**: if $x_0$, $\bar x_0$ are conjugate roots, the corresponding partial-fraction coefficients $A$, $\bar A$ are also conjugate. Combining $\frac{A}{x-x_0}+\frac{\bar A}{x-\bar x_0}$ gives a quadratic fraction with **real coefficients**

$$\frac{Bx+C}{x^2+px+q}\quad(p,q\in\mathbb R).$$

Higher powers $(x-x_0)^m$, $(x-\bar x_0)^m$ combine similarly into $\frac{B_kx+C_k}{(x^2+px+q)^k}$. This explains why the numerators of quadratic factors are linear in the real partial-fraction decomposition.

## Conclusion

The proof is entirely **constructive**: each step yields a linear system for the coefficients and proves existence and uniqueness. Thus Prop 2.5.1 is not only an "existence theorem" but also the algorithmic basis for actually computing partial fractions (the cover-up method is just a shortcut in the distinct-linear case).

!!! note "Lecture reference"
    L35 §5.3.3: Step 1 lemma and triangular system (p7–20), Step 2 peeling root by root (p21–23), Step 3 realifying conjugate pairs (p24–43).
