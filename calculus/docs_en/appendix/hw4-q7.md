# HW4 Question 7 — 完整解答

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

**题目（Homework4.pdf, $Q7$）**

> Suppose $f:(1,+\infty)\to\mathbb R$ is differentiable and $\lim_{x\to+\infty}f'(x)=L\in\mathbb R$. Prove that  
> $\lim_{x\to+\infty}\frac{f(x)}{x}=L.$

**所用讲义工具**

| 工具                                          |   | 位置                               |
| ------------------------------------------- | - | -------------------------------- |
| 可导 $\Longrightarrow$ 连续（Thm 1.2.2）                          |   | L8 p19                           |
| **中值定理 MVT（Thm 1.2.7）**                     |   | **L11 p54**                      |
| $x\to+\infty$ 的 $\varepsilon$–$M$ 定义        |   | L6 **p3**                        |
| 极限四则运算对 $\lim_{x\to\infty}$ 同样成立（Ex 1.1.28） |   | L6 **p5**                        |
| 同型手法（差商换成 $f'(c_x)$ 再取极限）                   |   | **$L11$ p59–p60, Exercise 1.2.33** |

---

## 证明

**第 1 步：把 $L$ 剥掉，化为常数 1 的情形。**  
令  
$g(x):=f(x)-Lx,\qquad x>1 .$  
$g$ 在 $(1,+\infty)$ 上可导且  
$g'(x)=f'(x)-L\ \xrightarrow[x\to+\infty]{}\ 0 .$  
又  
$\frac{f(x)}{x}=\frac{g(x)}{x}+L,$  
所以**只要证 $\lim_{x\to+\infty}\dfrac{g(x)}{x}=0$** 即可。

**第 2 步：用 $g'\to0$ 选“锚点” $M$，把 $g'$ 在整个 $(M,\infty)$ 上压住。**  
任给 $\varepsilon>0$。因为 $g'(t)\to0\ (t\to+\infty)$，按 $x\to+\infty$ 的 $\varepsilon$–$M$ 定义（L6 p3），存在 $M_0>1$，使得  
$t>M_0\ \Longrightarrow\ |g'(t)|<\frac\varepsilon2 .$  
固定 $M:=M_0$（这就是关键：**锚点一旦固定，后面所有 MVT 得到的点 $c$ 都强制落在 $M$ 的右侧**）。

**第 3 步：对 $g$ 在 $[M,x]$ 上用中值定理。**  
$g$ 在 $(1,\infty)$ 上可导 $\Longrightarrow$ $g$ 在 $(1,\infty)$ 上连续（Thm 1.2.2，L8 p19）。故对任意 $x>M$，$g$ 在 $[M,x]$ 上连续、在 $(M,x)$ 内可导，由 **MVT（Thm 1.2.7，L11 p54）** 存在 $c\in(M,x)$ 使  
$g(x)-g(M)=g'(c)\,(x-M).$  
因为 $c>M>M_0$，由第 2 步有 $|g'(c)|<\dfrac\varepsilon2$，于是  
$|g(x)-g(M)|\le \frac\varepsilon2\,(x-M)<\frac\varepsilon2\,x .$

**第 4 步：除以 $x$，收尾。**  
记 $C:=|g(M)|$（固定常数）。对任意 $x>\max\left\{M,\ \dfrac{2C}{\varepsilon}\right\}$，  
$\left|\frac{g(x)}{x}\right|\le\frac{|g(x)-g(M)|}{x}+\frac{|g(M)|}{x}<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .$  
故 $\displaystyle\lim_{x\to+\infty}\frac{g(x)}{x}=0$，从而  
$\lim_{x\to+\infty}\frac{f(x)}{x}=\lim_{x\to+\infty}\left(\frac{g(x)}{x}+L\right)=0+L=\boxed{L}. \qquad\blacksquare$

---

## 为什么不直接照抄 Ex 1.2.33 的套路？

讲义 **L11 p60** 的证明写的是：取 $c_x\in(a,x)$ 使 $\dfrac{f(x)-f(a)}{x-a}=f'(c_x)$，然后

> Let $x$ decrease to $a$, then $c_x\to a^+$.

那里 $c_x\to a$ 之所以成立，靠的是**夹逼**：$a<c_x<x$ 且 $x\to a$，两端都跑到 $a$，中间的 $c_x$ 被夹住。

**换到 $x\to+\infty$ 就失效了**：$1<c_x<x$ 这个夹逼只能告诉你 $c_x>x$ 的左端自由，$x\to\infty$ **推不出** $c_x\to\infty$——$c_x$ 完全可以一直待在某个有界区间里。例如取 $f$ 满足 $f'(t)=L\ (t\ge2)$、而在 $[1,2)$ 上 $f'$ 乱来：则对 $x>2$，  
$\frac{f(x)-f(1)}{x-1}=L+\frac{K}{x-1}\quad (K=f(2)-f(1)-L),$  
$f'(c_x)=L+\dfrac{K}{x-1}\ne L$（只要 $K\ne0$），所以这些 $c_x$ **只能落在 $[1,2)$ 内**，绝不趋于无穷。

所以正确做法不是“让 $c_x$ 跑向无穷”，而是**先把锚点 $M$ 定死**，再在 $[M,x]$ 上用 MVT——这样 $c\in(M,x)$ 自动满足 $c>M$，$f'(c)$ 天然落在“$f'$ 已经靠近 $L$”的区域里，不需要任何关于 $c$ 如何随 $x$ 变化的断言。

---

## 快速自检（两例）

| $f(x)$        | $f'(x)$                | $L$ | $f(x)/x$                       |
| ------------- | ---------------------- | --- | ------------------------------ |
| $\arctan x$   | $\dfrac1{1+x^2}\to0$   | 0   | $\dfrac{\arctan x}{x}\to0$ ✓   |
| $x+\arctan x$ | $1+\dfrac1{1+x^2}\to1$ | 1   | $1+\dfrac{\arctan x}{x}\to1$ ✓ |

---

## 答题要点（阅卷关注的三处）

1. **辅助函数 $g=f-Lx$**——把“极限等于 $L$”变成“极限等于 0”，与讲义 MVT 证明里造 $h=f-g$ 是同一套辅助函数思路（L11 p55）。
2. **$M$ 必须先取定**，再对 $[M,x]$ 用 MVT；不能对 $[1,x]$ 用然后声称 $c_x\to\infty$。
3. 最后一步是**拆成两项分别估**：$\dfrac{|g(x)-g(M)|}{x}\le\varepsilon/2$（靠 MVT + $c>M$）与 $\dfrac{|g(M)|}{x}<\varepsilon/2$（靠 $x$ 足够大）。
