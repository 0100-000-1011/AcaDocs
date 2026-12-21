# 对数函数 ln

> 主题：超越函数 · 反函数与对数指数

## 自然对数：从积分定义

传统上 $\ln x$ 定义为 $e^x$ 的反函数，但讲义采用更自足的路线——**先用积分定义**，再反推指数。

**定义（Def 2.3.3）** 对 $x>0$，

$$\ln x=\int_1^x\frac{dt}{t}.$$

数 $e$ 定义为使 $\ln e=1$ 的那个数（存在唯一性由 $\ln$ 严格递增保证）。

![ln 的图像](../assets/figs/logarithm.svg)

这个定义的好处：$\ln$ 的性质的证明都归结为积分性质。例如 $\ln x$ 在 $x>1$ 时为正（积分正）、$0<x<1$ 时为负（反向积分）。

## 对数的基本性质

**定理（Thm 2.3.4）** $\ln(xy)=\ln x+\ln y$，$\ln(x^r)=r\ln x$（$r$ 有理），$\ln 1=0$，$\ln(1/x)=-\ln x$。

证明例：$\ln(xy)-\ln x=\int_1^{xy}\frac{dt}{t}-\int_1^x\frac{dt}{t}=\int_x^{xy}\frac{dt}t$，换元 $t=xs$ 得 $\int_1^y\frac{ds}{s}=\ln y$。

**命题（Prop 2.3.5）** $\ln x$ 在 $(0,\infty)$ 上严格递增且严格凹（$(\ln x)''=-1/x^2<0$），并且 $\lim_{x\to\infty}\frac{\ln x}{x^p}=0$（任何正幂 $p$）——即对数增长比任何幂都慢（见 [增长阶](../lhopital-taylor/orders.md)）。

## 导数与积分

由 FTC 立刻得 $(\ln x)'=1/x$。于是 $\int\frac{dx}{x}=\ln|x|+C$（绝对值保证 $x<0$ 时也成立）。

分部积分给出 $\int\ln x\,dx=x\ln x-x+C$。讲义还用**对数求导法**处理 $x^x$、$\prod f_i(x)^{g_i}$ 这类"幂指函数"：取对数把乘除幂化为加减乘，再求导（Example 2.3.6）。

## 一个刻画唯一性的例子

讲义 Ex 2.3.4 证明：若连续函数 $f$ 满足 $f(xy)=f(x)+f(y)$，则 $f(x)=c\ln x$。这解释了为什么对数函数是唯一满足"乘法变加法"的连续函数。

!!! note "讲义对应"
    L23 §3.2：Def 2.3.3（p3）、Thm 2.3.4（p9）、Prop 2.3.5（p14）、导数与对数求导（p22–29）。作业见下方 HW7:Q10。

## 例题与习题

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

