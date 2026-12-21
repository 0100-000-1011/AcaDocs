# 有理函数与部分分式

> 主题：积分技术 · 有理函数与部分分式

## 有理函数积分的思路

有理函数 $R(x)=\frac{P(x)}{Q(x)}$（$P,Q$ 多项式）的积分有完整算法：把它拆成**部分分式**的和，每项都能积出来。

## 第一步：化为真分式

若 $\deg P\ge\deg Q$，先做多项式除法 $R(x)=S(x)+\frac{P_1(x)}{Q(x)}$，其中 $\frac{P_1}{Q}$ 是**真分式**（$\deg P_1<\deg Q$）。多项式部分 $S$ 直接积分。

## 第二步：分解分母

由代数基本定理，$Q$ 在复数域分解为一次因式；合并共轭复根后，在实数域上得到**不可约分解**

$$Q(x)=a\prod_j(x-r_j)^{m_j}\prod_l(x^2+p_lx+q_l)^{n_l},$$

其中二次因式判别式 $<0$（不可再分解）。

## 第三步：写出部分分式形式

**命题（Prop 2.5.1）** 真分式可唯一分解为

$$\frac{P(x)}{Q(x)}=\sum_{j,k}\frac{A_{jk}}{(x-r_j)^k}+\sum_{l,k}\frac{B_{lk}x+C_{lk}}{(x^2+p_lx+q_l)^k}.$$

每个 $(x-r)^m$ 贡献 $m$ 项，每个不可约二次 $(x^2+px+q)^n$ 贡献 $n$ 项（分子是一次式）。

## 第四步：逐项积分

两类基本项：

- $\displaystyle\int\frac{dx}{(x-a)^n}$：幂函数（$n=1$ 时 $\ln|x-a|$）；
- $\displaystyle\int\frac{Lx+M}{(x^2+px+q)^n}dx$：配方 $u=x+\frac p2$，化为 $\int\frac{du}{(u^2+b^2)^n}$ 和 $\int\frac{u\,du}{(u^2+b^2)^n}$，后者换元 $v=u^2+b^2$，前者用**降阶公式 $J_{n}$**（Ex 2.5.7）：

$$J_n=\frac{2n-3}{2(n-1)b^2}J_{n-1}+\frac{u}{2(n-1)b^2(u^2+b^2)^{n-1}},\quad J_1=\frac1b\arctan\frac ub.$$

## Heaviside 遮盖法

对**互异一次因式**，系数 $A_j$ 可用"遮盖法"秒算：

$$A_j=\left.\frac{P(x)}{Q(x)/(x-r_j)}\right|_{x=r_j},$$

即捂住 $(x-r_j)$ 后代入 $x=r_j$。讲义 Ex 2.5.9 演示。

## 典型例子

讲义 Ex 2.5.8：$\int\frac{dx}{x^4-1}$（分解 $(x^2-1)(x^2+1)$）、$\int\frac{dx}{x^4+1}$（用 $x^4+1=(x^2+1)^2-2x^2$ 配成两个二次因式）、$\int\frac{x^2+1}{(x^2-2x+2)^2}dx$（用 $J_2$）。

!!! note "讲义对应"
    L34 §5.3.1–2：不可约分解（p3–10）、$J_{n}$ 降阶（p13–19）、Prop 2.5.1（p20–23）、四步法（p25–29）、Heaviside（p47–54）、Ex 2.5.8（p32–46）。作业见下方 HW10:Q2。

## 例题与习题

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

