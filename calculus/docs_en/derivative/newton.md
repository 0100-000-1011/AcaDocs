# Newton's method

> Theme: Derivatives and Differentials · Applications of derivatives

## Newton's method: iteration for roots

Newton's method (the tangent method) is the classical algorithm for approximating a root of $f(x)=0$. The idea: start from a guess $x_0$, draw the tangent at the current point, and take its intersection with the $x$-axis as the next guess.

The tangent line is $y=f(x_n)+f'(x_n)(x-x_n)$; setting $y=0$ and solving gives

$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.$$

![Newton iteration](../assets/figs/newton.svg)

## Convergence

If $f$ is smooth, $f'(x^*)\ne0$, and the initial value $x_0$ is close enough to the true root $x^*$, the iteration converges quadratically:

$$\vert x_{n+1}-x^*\vert\le C\vert x_n-x^*\vert^2.$$

That is, each iteration roughly doubles the number of correct digits. Example 2.4.36 in Lecture 31 gives the precise form: if $\vert f''\vert\le2b$ and $\vert f'\vert\ge a>0$ near the root, then $\vert x_{n+1}-x^*\vert\le\frac{b}{2a}\vert x_n-x^*\vert^2$, hence $x_n$ satisfies $u_n\le C_0e^{-\alpha\cdot2^n}$ (the $2^n$ in the exponent displays quadratic convergence).

## Limitations of the iteration

Newton's method is not guaranteed to converge; the lecture gives two kinds of counterexamples:

- **For $e^x$** (no real root): the iteration diverges to $-\infty$ or behaves erratically;
- **For $\sqrt{\vert x\vert}$-type functions**: $f'$ blows up near $x=0$, the iteration may oscillate, jumping between two points.

Failure usually comes from: an initial guess too far from the root, $f'$ getting close to zero along the iteration path (the tangent becomes nearly horizontal, throwing the next point far away), or failure of the smoothness hypotheses.

## Using the monotone convergence theorem to guarantee convergence

Another rigorous route (Lecture 41) uses the monotone convergence theorem (MCT): prove that the sequence $\{x_n\}$ is monotone and bounded, hence converges, then pass to the limit in the recursion to get $\lim x_n=\sqrt a$. For example, the Newton iteration for $\sqrt2$, $x_{n+1}=\frac12(x_n+\frac2{x_n})$, satisfies $x_n\ge\sqrt2$ and is decreasing from $n=1$, so it converges to $\sqrt2$. See [the monotone convergence theorem](../improper/mct.md).

!!! note "Lecture reference"
    L13 §2.7: Newton iteration (p31), counterexamples in Example 1.2.47 (p36–40); L31 Ex 2.4.36 quadratic convergence (p36–41); L41 Ex 2.6.20 (p29–33). Homework: HW9:Q10 below.

## Examples and Exercises

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

### HW9:Q10

##### Q10（Extra）：Newton 迭代 $x_{n+1} = \frac12\big(x_n + \frac a{x_n}\big)$

###### (a) 良定义性与收敛到 $\sqrt a$

**良定义**：$x_0 > 0$；若 $x_n > 0$ 则 $x_{n+1} = \frac12(x_n + \frac a{x_n}) > 0$。归纳得一切 $x_n \in (0,\infty)$，除法永远合法。

**下界**（AM–GM，对每个 $n\ge0$）：

$$x_{n+1} = \frac12\Big(x_n + \frac a{x_n}\Big) \ge \sqrt{x_n\cdot\frac a{x_n}} = \sqrt a$$

**单调**：对 $n \ge 1$，$x_n \ge \sqrt a$ $\Longrightarrow$ $\frac a{x_n} \le x_n$ $\Longrightarrow$ $x_{n+1} = \frac{x_n + a/x_n}{2} \le x_n$。

故 $\{x_n\}_{n\ge1}$ 递减有下界 $\sqrt a$ $\Longrightarrow$ 收敛到某 $\ell \ge \sqrt a$。迭代式取极限（右边连续）：$\ell = \frac12(\ell + \frac a\ell)$ $\Longrightarrow$ $\ell^2 = a$ $\Longrightarrow$

$$\boxed{\lim x_n = \sqrt a}$$

###### (b) 显式公式

令 $y_n = \dfrac{x_n - \sqrt a}{x_n + \sqrt a}$。直接计算：

$$x_{n+1} - \sqrt a = \frac{x_n^2 - 2\sqrt a\,x_n + a}{2x_n} = \frac{(x_n - \sqrt a)^2}{2x_n},\qquad x_{n+1} + \sqrt a = \frac{(x_n + \sqrt a)^2}{2x_n}$$

相除：

$$y_{n+1} = \Big(\frac{x_n - \sqrt a}{x_n + \sqrt a}\Big)^2 = y_n^2 \quad\Longrightarrow\quad y_n = y_0^{\,2^n}$$

解出 $x_n$：由 $y_n = \frac{x_n - \sqrt a}{x_n + \sqrt a}$ 反解 $x_n = \sqrt a\,\frac{1+y_n}{1-y_n}$：

$$\boxed{x_n = \sqrt a\cdot\frac{1 + y_0^{2^n}}{1 - y_0^{2^n}}},\qquad y_0 = \frac{x_0 - \sqrt a}{x_0 + \sqrt a}\in(-1,1)$$

由于 $\vert y_0\vert < 1$，$y_0^{2^n}\to0$ **二阶指数速度**，$x_n\to\sqrt a$——(a) 的收敛性在这里是免费的副产品，而且精度是"位数翻倍"式的。（数值复核：三组随机 $(a,x_0)$ 迭代 10 步与公式完全一致 ✓。顺带：$x_n = \sqrt a\coth\big(2^n\,\operatorname{artanh}\frac{\sqrt a}{x_0}\big)$ 的等价形式，来自 $\coth$ 倍角公式。）

---
