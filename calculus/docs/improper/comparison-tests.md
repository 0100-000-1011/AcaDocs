# 比较判别与 p 积分

> 主题：反常积分 · 比较判别与 p 积分

## 非负函数的比较判别

当 $f\ge0$ 时，$\int_a^\infty f$ 的行为（收敛/发散）由其"尾部大小"决定，可与已知基准比较。

**定理（Thm 2.6.4，直接比较）** 若 $0\le f\le g$ 且 $\int_a^\infty g$ 收敛，则 $\int_a^\infty f$ 收敛；若 $0\le g\le f$ 且 $\int g$ 发散，则 $\int f$ 发散。

证明用 Cauchy 准则：对 $b_1<b_2$，$\int_{b_1}^{b_2}f\le\int_{b_1}^{b_2}g\to0$。

**定理（Thm 2.6.5，极限比较）** 若 $f,g>0$ 且 $\lim_{x\to\infty}\frac{f(x)}{g(x)}=L\in(0,\infty)$，则 $\int f$ 与 $\int g$ 同收敛或同发散。

直观：比值趋于正有限数意味着 $f\sim Lg$（同阶），尾部行为一致。若 $L=0$ 则 $f$ 比 $g$ 低阶（$g$ 收敛则 $f$ 收敛）；若 $L=\infty$ 则相反。

![比较判别](../assets/figs/improper-compare.svg)

## 基准积分

- **p 积分**：$\int_1^\infty\frac{dx}{x^p}$ 收敛 $\iff p>1$；$\int_0^1\frac{dx}{x^p}$（瑕点在 0）收敛 $\iff p<1$。
- **对数改进**：$\int_e^\infty\frac{dx}{x(\ln x)^p}$ 收敛 $\iff p>1$（换元 $t=\ln x$ 化为 p 积分）；$\int_1^\infty\frac{\ln x}{x^p}dx$ 收敛 $\iff p>1$，值 $\frac1{(p-1)^2}$（Ex 2.6.15）。
- **指数**：$\int_0^\infty e^{-x^2}dx$ 收敛（Ex 2.6.14），其值 $\frac{\sqrt\pi}{2}$ 由极坐标技巧算出（$I^2=\iint e^{-(x^2+y^2)}dxdy$ 用极坐标）。

## 对数因子的"隐形"性

一个精妙的点（也是 HW11/12 的常考点）：对数因子不改变"幂次"，但能改变临界情形的收敛性。

- $\frac1{x}$ 发散，但 $\frac1{x(\ln x)^2}$ 收敛；
- 判断"阶"时 $\frac{\ln f}{\ln x}\to-1$ 只说明 $f$ 的幂次是 $-1$，对数因子是"隐形"的（对 $\lambda$ 判别不可见），但对收敛性起决定作用。

构造收敛但幂次恰为 $-1$ 的例子：$f(x)=\frac1{x(\ln x)^q}$（$q>1$），其 $\frac{\ln f}{\ln x}\to-1$（因为 $\ln\ln x=o(\ln x)$），但收敛。

## 与级数的联系

Ex 2.6.16 用阶梯函数比较证明：$\sum\frac1{k^p}$ 收敛 $\iff p>1$，$\sum\frac1{k(\ln k)^p}$ 收敛 $\iff p>1$。级数敛散与对应积分 $\int f$ 同命运（积分判别法的雏形）。

!!! note "讲义对应"
    L40 §6.1.4：Thm 2.6.4/2.6.5（p3–7）、Ex 2.6.14 高斯积分（p9–11）、Ex 2.6.15 对数积分（p12–18）、Ex 2.6.16 p 级数（p19–22）。作业见下方 HW11:Q1/Q2/Q3/Q5、HW12:Q2/Q3/Q11。

## 例题与习题

### HW11:Q1

##### Q1

###### (a) 收敛范围

当 $x\to\infty$ 时 $x^{-p}\to0$，故

$$\lim_{x\to\infty}\frac{\ln(1+x^{-p})}{x^{-p}}=\lim_{u\to0^+}\frac{\ln(1+u)}{u}=1\in(0,\infty).$$

由极限比较判别（Thm 2.6.5，L40 p5），$I_p$ 与 $\int_1^\infty x^{-p}dx$ 同敛散，而后者收敛当且仅当 $p>1$（Ex 2.6.2，L38 p25）。故

$$\boxed{p>1}.$$

（上界 $\ln(1+x^{-p})\le x^{-p}$ 只能推出 $p>1$ 时收敛；$0<p\le1$ 的发散必须靠极限比较，不能只靠放缩。）

###### (b) $I_2$

分部积分（$u=\ln(1+x^{-2}),\ dv=dx$）：

$$I_2=\Big[x\ln(1+x^{-2})\Big]_1^\infty+\int_1^\infty x\cdot\frac{2x^{-3}}{1+x^{-2}}\,dx
=-\ln2+\int_1^\infty\frac{2}{x^2+1}\,dx.$$

边界项：$x\ln(1+x^{-2})\sim x\cdot x^{-2}=1/x\to0$。于是

$$I_2=-\ln2+2\Big[\arctan x\Big]_1^\infty=-\ln2+2\Big(\frac\pi2-\frac\pi4\Big)=\boxed{\frac\pi2-\ln2}.$$

（级数法验算：$\ln(1+x^{-2})=\sum_{k\ge1}\frac{(-1)^{k+1}}{kx^{2k}}$，逐项积分得 $2\sum\frac{(-1)^{k+1}}{2k-1}-\sum\frac{(-1)^{k+1}}{k}=\frac\pi2-\ln2$ ✓。）

---

### HW11:Q2

##### Q2

记 $L=\lim\limits_{x\to\infty}\dfrac{\ln f(x)}{\ln x}=-\lambda$。

###### (a) $\lambda>1$ 收敛，$\lambda<1$ 发散

**$\lambda>1$：** 取 $\delta=\frac{\lambda-1}{2}>0$，则 $\lambda-\delta>1$。由极限定义，$\exists\,M\ge e$ 使 $x>M$ 时

$$\frac{\ln f(x)}{\ln x}<-\lambda+\delta=-(\lambda-\delta)\ \Longrightarrow\ \ln f(x)<-(\lambda-\delta)\ln x\ \Longrightarrow\ f(x)<x^{-(\lambda-\delta)}.$$

直接比较（Thm 2.6.4）给 $\int_M^\infty f<\infty$，加上 $[e,M]$ 上的有限积分为收敛。

**$\lambda<1$：** 取 $\delta=\frac{1-\lambda}{2}>0$，则 $\lambda+\delta<1$。$\exists M$ 使 $x>M$ 时

$$\frac{\ln f}{\ln x}>-\lambda-\delta=-(\lambda+\delta)\ \Longrightarrow\ f(x)>x^{-(\lambda+\delta)},$$

而 $\int_M^\infty x^{-(\lambda+\delta)}dx=\infty$（指数 $<1$，若 $\lambda+\delta\le0$ 则被积函数还不趋于 0），故 $\int_e^\infty f=\infty$。

###### (b) $\lambda=1$ 的两种情形

- **收敛例** $f(x)=\dfrac{1}{x(\ln x)^2}$：$\dfrac{\ln f}{\ln x}=-1-\dfrac{2\ln\ln x}{\ln x}\to-1$；而 $\int_e^\infty\frac{dx}{x(\ln x)^2}=\left[-\frac{1}{\ln x}\right]_e^\infty=1<\infty$。
- **发散例** $f(x)=\dfrac1x$：$\dfrac{\ln f}{\ln x}=-1$；$\int_e^\infty\frac{dx}{x}=\infty$。

两者都正连续，故 $\lambda=1$ 是不定情形。

---

### HW11:Q3

##### Q3

**充分性（$p>\frac12$）：** 逐点 Cauchy–Schwarz（L17 Ex 2.1.13）：

$$\int_e^\infty\frac{|f(x)|}{x^p}\,dx\le\Big(\int_e^\infty f(x)^2dx\Big)^{1/2}\Big(\int_e^\infty x^{-2p}dx\Big)^{1/2}<\infty$$

因 $\int_e^\infty x^{-2p}dx$ 收敛当且仅当 $2p>1$。

**必要性（$p\le\frac12$ 的反例）：** 取

$$f(x)=x^{-1/2}(1+\ln x)^{-3/4},\qquad x\ge e.$$

则

$$\int_e^\infty f^2=\int_e^\infty\frac{dx}{x(1+\ln x)^{3/2}}=\Big[-\frac{2}{\sqrt{1+\ln x}}\Big]_e^\infty<\infty,$$

但对 $p\le\frac12$（故 $\frac12+p\le1$），

$$\int_e^\infty\frac{|f|}{x^p}\,dx=\int_e^\infty\frac{dx}{x^{1/2+p}(1+\ln x)^{3/4}}\ \ge\ \int_e^\infty\frac{dx}{x(1+\ln x)^{3/4}}=\infty$$

（当 $\frac12+p<1$ 下界比较更明显：分母 $x^{1/2+p}\le x$；当 $=\frac12$ 时即 $\int \frac{dx}{x(\ln x)^{3/4}}$ 型发散）。故蕴含式对所有 $p\le\frac12$ 失败。

$$\boxed{p>\frac12}.$$

---

### HW11:Q5

##### Q5

设 $t_n=s-s_n=\sum_{k=n+1}^\infty\frac{1}{k(\ln k)^p}$。

**收敛性：** 被积函数 $g(x)=\frac{1}{x(\ln x)^p}$ 在 $[e,\infty)$ 正连续递减，由积分判别（L40 Ex 2.6.16 / L41 MCT）

$$\int_{n+1}^\infty g(x)\,dx\ \le\ t_n\ \le\ \int_n^\infty g(x)\,dx=\frac{(\ln n)^{1-p}}{p-1}<\infty,$$

故 $(s_n)$ 递增有上界，收敛。

**尾巴极限：** 同样的积分夹逼给

$$\frac{(\ln(n+1))^{1-p}}{p-1}\ \le\ t_n\ \le\ \frac{(\ln n)^{1-p}}{p-1}.$$

乘 $(\ln n)^{p-1}>0$：

$$\frac{1}{p-1}\Big(\frac{\ln n}{\ln(n+1)}\Big)^{p-1}\ \le\ (\ln n)^{p-1}t_n\ \le\ \frac{1}{p-1}.$$

因 $\frac{\ln n}{\ln(n+1)}\to1$，夹逼得

$$\boxed{\lim_{n\to\infty}(\ln n)^{p-1}(s-s_n)=\frac{1}{p-1}}.$$

---

### HW12:Q2

##### Q2

###### (a) $p>1$

$\ln(1+\frac1x)\sim\frac1x$（$x\to\infty$），故

$$\frac{\ln(1+1/x)}{(\ln x)^p}\sim\frac{1}{x(\ln x)^p}.$$

由极限比较（Thm 2.6.5，L40 p5）与 $\int_e^\infty\frac{dx}{x(\ln x)^p}$ 同敛散；后者经 $u=\ln x$ 化为 $\int_1^\infty u^{-p}du$，收敛当且仅当

$$\boxed{p>1}.$$

###### (b) $p<2$ 且 $q<1$

两个奇点分别处理：

- $x\to0^+$：$\sin x\sim x$，被积函数 $\sim x^{1-p}$，收敛当且仅当 $1-p>-1$，即 $p<2$。
- $x\to1^-$：$\sin x\to\sin1>0$，被积函数 $\sim(1-x)^{-q}$，收敛当且仅当 $q<1$。

两者必须同时成立：$\boxed{p<2,\ q<1}$。

###### (c) 发散；两侧分别 $-\infty$ 与 $+\infty$，PV $=0$

$$\frac1{x-x^3}=\frac1{x(1-x)(1+x)}=\frac1x+\frac{x}{1-x^2},$$

原函数 $F(x)=\ln\vert x\vert-\frac12\ln(1-x^2)$（$x\in(-1,1)$）。

- 右端：$F(\frac12)-\lim_{\varepsilon\to0^+}F(\varepsilon)=+\infty$（因 $-\ln\varepsilon\to+\infty$）。
- 左端：$\lim_{\varepsilon\to0^-}F(\varepsilon)-F(-\frac12)=-\infty$（因 $\ln\vert\varepsilon\vert\to-\infty$）。

故按 Def 3（L38 p12）双侧反常积分**发散**。但被积函数是奇函数，对称截断

$$\mathrm{PV}\int_{-1/2}^{1/2}\frac{dx}{x-x^3}=\lim_{\varepsilon\to0^+}\Big(\int_{-1/2}^{-\varepsilon}+\int_\varepsilon^{1/2}\Big)=0.$$

这正是 L38 p14 的 Question：对称截断存在不等于反常积分收敛。

---

### HW12:Q3

##### Q3

###### (a) $0<a<4$（比值判别）

$$u_n=\frac{a^n(n!)^2}{(2n)!},\qquad \frac{u_{n+1}}{u_n}=\frac{a(n+1)^2}{(2n+2)(2n+1)}=\frac{a(n+1)}{2(2n+1)}\longrightarrow\frac a4.$$

比值 $<1$ 当 $a<4$。$a=4$ 时比值 $=\frac{2n+2}{4n+2}>1$，且由 Wallis/Stirling（L32 p23/30）

$$u_n=\frac{4^n}{\binom{2n}{n}}\sim\sqrt{\pi n}\to\infty,$$

通项不趋零，发散。故 $\boxed{0<a<4}$。

###### (b) $a>4$

偶数项 $=\big(\frac4a\big)^n$，奇数项 $=\big(\frac2a\big)^n$。要通项 $\to0$ 必须两支都 $\to0$，即 $\frac4a<1$（$\frac2a<1$ 自动满足）。故

$$\boxed{a>4},$$

此时 $\sum(\frac4a)^n+\sum(\frac2a)^n$ 为两个收敛几何级数。$a=4$ 时偶数项恒为 $1$，发散。

###### (c) $0<a<2$（根值判别）

$$\sqrt[n]{u_n}=\Big(\frac{n+a}{n+2}\Big)^n=\Big(1+\frac{a-2}{n+2}\Big)^n\longrightarrow e^{a-2}.$$

收敛当 $e^{a-2}<1\iff a<2$；$a=2$ 时 $u_n\equiv1$ 发散。故 $\boxed{0<a<2}$。

---

### HW12:Q11

##### Q11

关键：把周期函数 $|\sin x|^\beta$ 换成一个周期内的平均值，再用比较判别。

###### (a) 当且仅当 $p>1$

记 $A=\int_0^\pi\sin^\beta t\,dt>0$。在每个周期 $[k\pi,(k+1)\pi]$ 上 $\int_{k\pi}^{(k+1)\pi}|\sin x|^\beta dx=A$，且 $x\asymp k$、$\ln x\asymp\ln k$。由积分比较（把每段周期上的积分与常数相比）：

$$\int_e^\infty\frac{|\sin x|^\beta}{x(\ln x)^p}dx\ \asymp\ \sum_{k\ge1}\frac{A}{k\pi\,(\ln k)^p}\ \asymp\ \int^\infty\frac{dt}{t(\ln t)^p},$$

后者 $u=\ln t$ 化为 $\int u^{-p}du$，收敛当且仅当 $p>1$。严格上下界：周期段上 $x(\ln x)^p$ 单调，用 $\frac{A}{(k+1)\pi(\ln((k+1)\pi))^p}\le\int_{k\pi}^{(k+1)\pi}\cdots\le\frac{A}{k\pi(\ln(k\pi))^p}$ 即可。故

$$\boxed{p>1}.$$

###### (b) 当且仅当 $p>1$

同理，周期平均后比较

$$\int^\infty\frac{dt}{t\ln t\,(\ln\ln t)^p},$$

令 $u=\ln\ln t$，$du=\frac{dt}{t\ln t}$，化为 $\int u^{-p}du$，收敛当且仅当 $p>1$：

$$\boxed{p>1}.$$

---

