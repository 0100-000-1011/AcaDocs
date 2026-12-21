# Intuition, and three ways a limit fails

> Theme: Limits and Continuity · Limits: intuition and definition

## Why we need "limits"

One of the central questions of calculus is: as the variable $x$ gets arbitrarily close to some value $a$ (but is **not equal** to $a$), does the function value $f(x)$ get arbitrarily close to some definite number $L$? If so, we say $\lim_{x\to a}f(x)=L$.

Notice that "close to but not equal to" is the key phrase: the limit describes the behaviour **near** $a$, and has nothing to do with the value $f(a)$ itself — indeed $f$ need not even be defined at $a$.

An intuitive example: the **instantaneous velocity** of a car at a given moment. You cannot divide "the displacement at this instant by the time at this instant" (that is $0/0$), but you can look at the **average velocity** over a very short time interval and then let that interval tend to zero. This "limit of average velocity" is the instantaneous velocity. Example 1.1.2 in Lecture 1 makes precisely this point: average velocity $\to$ velocity.

## Three typical ways a limit fails

Not every function has a limit at every point. The lecture classifies the failures into three prototypes; once you understand them, you understand every essential point of the concept of a limit.

**1. Jump** — the two sides tend to different values.

For the unit step function $U(x)=0\ (x<0)$, $U(x)=1\ (x>0)$: as $x\to0^-$, $U\to0$; as $x\to0^+$, $U\to1$. The two sides have different "targets", so there is no single limit.

![Jump discontinuity](../assets/figs/limit-jump.svg)

**2. Unbounded** — the function values run away.

$g(x)=1/x$ tends to $+\infty$ as $x\to0^+$ and to $-\infty$ as $x\to0^-$. No **finite real number** $L$ is being approached, so (in the usual sense) the limit does not exist. The point to stress: "tending to infinity" is not the same as "the limit is infinity" — the definition of a limit requires $L$ to be a real number.

![Unbounded](../assets/figs/limit-unbounded.svg)

**3. Oscillation** — the function values swing back and forth infinitely often and never settle down.

$h(x)=\sin(1/x)$. As $x\to0$, $1/x\to\infty$, so the sine is compressed infinitely many times and oscillates violently between $-1$ and $1$. You can find a sequence $x_n\to0$ with $h(x_n)=1$ (take $1/x_n=\pi/2+2n\pi$), and also a sequence $x_n'\to0$ with $h(x_n')=-1$. Different paths give different values, so the limit does not exist.

![Oscillation](../assets/figs/limit-oscillation.svg)

## Reading the definition out of the failures

These three failures correspond exactly to the three requirements in the definition that follows:

- The jump failure $\Rightarrow$ we need a **two-sided** limit (left and right agree); see [one-sided limits](one-sided.md).
- The unbounded failure $\Rightarrow$ the limit value must be a **finite real number**.
- The oscillation failure $\Rightarrow$ no matter how $x$ approaches $a$, $f(x)$ must tend to the **same** $L$ — this is exactly what the universal quantifier "for all $x$ satisfying the condition" in the $\varepsilon$–$\delta$ definition controls.

On the next page we write "arbitrarily close" in the precise $\varepsilon$–$\delta$ language, and also see how these three counterexamples are rigorously refuted by the definition.

!!! note "Lecture reference"
    L1 §1.1: intuitive introduction; Examples 1.1.1–1.1.5; the three types of failure on slides p32–40.
