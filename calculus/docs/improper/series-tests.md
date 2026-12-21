# 级数判别法：Leibniz、重排、Dirichlet/Abel

> 主题：反常积分 · 无穷级数

## 交错级数

形如 $\sum_{n=1}^\infty(-1)^{n-1}u_n$（$u_n>0$）的级数。注意"交错"并不要求符号严格交替，如 $\sin n/n$、$1+\frac12-\frac13-\frac14+\frac15+\frac16-\cdots$ 这类"成块换号"的也算（Ex 2.7.21）。

**定理 2.7.12（Leibniz 判别法）** 若 $u_n$ 单调递减且 $u_n\to0$，则 $\sum(-1)^{n-1}u_n$ 收敛。

证明用部分和的奇偶两列：$s_{2m}-s_{2(m-1)}=u_{2m-1}-u_{2m}\ge0$ 故 $\{s_{2m}\}$ 递增；$s_{2m+1}=s_{2m}-u_{2m+1}\le s_{2m}$ 且 $s_{2m+1}\ge s_{2m}-u_2$（用单调性逐项配对），故偶子列有上界 $u_1$、奇子列有下界，由 [MCT](mct.md) 两列都收敛。又因 $s_{2m+1}-s_{2m}=-u_{2m+1}\to0$，两列同极限，故 $s_n$ 收敛。

**交错级数估计定理（Exercise 2.7.24）** 若 $u_n\searrow0$ 且 $L=\sum(-1)^{n-1}u_n$，则对每个 $n$：

$$|s_n-L|\le u_{n+1},\qquad L\ \text{介于}\ s_n\ \text{与}\ s_{n+1}\ \text{之间}.$$

道理同上：$L$ 被夹在相邻两个部分和之间，而它们的间距是 $u_{n+1}$。这给出**误差可控**的数值求和法：截断误差不超过下一项。

## 重排与级数乘法

对有限和可以任意交换次序，对无穷和则不然。

**例 2.7.26 / 2.7.27（重排可以改变和）** $\sum(-1)^{n-1}/n=\ln2$，但把它按"一正两负""若干正后一批负"重新排列，可以使和变成任意指定的数（甚至发散）。讲义用 $m=2$、$m=40$ 两组数值演示：把若干正项的和抬高到 $1/2+\delta$ 再抵消，需要用到 $\sum_{k=m}^{n}\frac1k\ge\int_m^{n+1}\frac{dx}{x}$ 的估计。原因正在于这是**条件收敛**：正部与负部各自发散。

**定理 2.7.13（重排定理）** 若 $\sum a_n$ **绝对收敛**（即 $\sum|a_n|$ 收敛），则它的任意重排都收敛到同一和。

证明两步：(1) $\sum a_n$ 本身收敛，记和为 $L$、部分和 $s_k$；给定 $\varepsilon$，取 $N_1$ 使 $k\ge N_1$ 时 $|s_k-L|<\varepsilon/2$，取 $N\ge N_1$ 使 $\sum_{k>N}|a_k|<\varepsilon/2$。重排后的前 $n$ 项若已包含 $a_1,\dots,a_N$，则它与 $s_n$ 之差只涉及其余项的绝对值之和 $<\varepsilon/2$，故与 $L$ 相差 $<\varepsilon$。(2) 同样论证用于 $\sum|a_n|$ 保证重排绝对收敛。证毕。

**定理 2.7.14（级数乘法）** 若 $\sum|a_i|$、$\sum|b_j|$ 都收敛，则把全部乘积 $a_ib_j$ 按任意方式排成的级数收敛到 $AB$，其中 $A=\sum a_i$、$B=\sum b_j$。

证明要点：令 $\{w_k\}$ 为全部乘积的任一排列；由 $\sum|a_ib_j|=(\sum|a_i|)(\sum|b_j|)<\infty$，部分和 $\sum_{k\le n}w_k$ 绝对收敛，再由定理 2.7.13 可随意重排。特别取"方块"排法：$d_n=a_1b_n+\dots+a_nb_n+\dots+a_nb_1$，则 $\sum_{k\le n}d_k=\big(\sum_{i\le n}a_i\big)\big(\sum_{j\le n}b_j\big)\to AB$。**Cauchy 乘积** $c_n=\sum_{k=1}^n a_kb_{n-k}$ 是另一排列下的特殊情形，注意方块排法与对角线排法在只条件收敛时可以不同——HW12:Q10 的例子正是 $\sum c_n$ 的反例：两个条件收敛级数之 Cauchy 乘积可以发散（$|c_n|\to\pi\ne0$）。

**注**："绝对收敛 $\Rightarrow$ 可任意重排"的结论对条件收敛不成立；绝对值级数的速度来自 $|a_n|$ 衰减够快（例如 $\sum|a_n|<\infty$）。

## 级数版 Dirichlet 与 Abel 判别法

这是 [反常积分版判别法](dirichlet-abel.md) 的离散对应，证明同样靠"分部求和"。

**引理 2.7.15（求和分部）** 对两组数 $a_1,\dots,a_n$、$b_1,\dots,b_n$，令 $\sigma_j=\sum_{k\le j}b_k$，则

$$\sum_{j=1}^n a_jb_j=a_n\sigma_n+\sum_{j=1}^{n-1}(a_j-a_{j+1})\sigma_j .$$

因为 $b_j=\sigma_j-\sigma_{j-1}$ 代入即得（与 [Stieltjes 分部 / Abel 变换](dirichlet-abel.md) 同一公式）。

**引理 2.7.16（Abel 引理）** 若 $|\sigma_j|\le M$ 且 $a_j$ 单调，则 $\left|\sum_{j=1}^n a_jb_j\right|\le M\left(|a_1|+2|a_n|\right)$（讲义证明用 $a_j\ge a_{j+1}$ 情形：$\le M(a_1-a_n)+|a_n|M$）。

**定理 2.7.17（Dirichlet 判别法）** 若 $\{a_n\}$ 单调且 $a_n\to0$，而 $\sum b_n$ 的部分和 $|\sigma_n|\le L$ 有界，则 $\sum a_nb_n$ 收敛。

**定理 2.7.18（Abel 判别法）** 若 $\{a_n\}$ 单调有界，且 $\sum b_n$ 收敛，则 $\sum a_nb_n$ 收敛。

证明：由 [Cauchy 准则的级数版](improper-def.md)，取 $m>n\ge N$，用引理 2.7.15 对 $\sum_{j=n}^{m}a_jb_j$ 分部求和，把 $|\sigma_j|\le 2L$ 控制住，得 $|\sum_{j=n}^{m}a_jb_j|\le 6L\max_{n\le j\le m}|a_j|<\varepsilon$（Dirichlet 情形）；Abel 情形把 $a_n$ 的极限提掉后化为 Dirichlet——这与积分版两定理的互推完全平行。讲义还给出用 $\limsup$ 控制尾和的 Remark（p56–58），对单调 $a_n$ 把条件写成"$\sup_m|\sum_{j=n}^m b_j|\to0$ 或 $a_n$ 单调有界 + 部分和有界"两条。

**应用与习题**：Exercise 2.7.32 考察 $\sum\frac{\sin nx}{n}$、$\sum\frac{\cos nx}{n}$ 等；Exercise 2.7.31 用定理 2.7.14 处理 $\sum a^n/n!$ 类型的乘积。讲义 p67–69 用 Euler 公式 $e^{ix}=\cos x+i\sin x$ 求 $\sum_{k=1}^{n}\cos kx$、$\sum_{k=1}^{n}\sin kx$ 的封闭表达式：

$$\sum_{k=1}^{n}e^{ikx}=e^{ix}\frac{1-e^{inx}}{1-e^{ix}}=\frac{\sin\frac{nx}{2}}{\sin\frac{x}{2}}e^{i(n+1)x/2},$$

取实部/虚部即得（几何级数求和）；当 $x\in(0,2\pi)$ 时其模有界，正是 Dirichlet 判别中"部分和有界"的来源。

!!! note "讲义对应"
    L46（封面印 Lecture 45）§7.3（Thomas §10.6+）：7.3.1 交错级数与重排/乘法（p3–50）、7.3.2 Dirichlet 与 Abel 判别（p51–69）。对应 Ex 2.7.21（p4–5）、Thm 2.7.12（p6–8）、Exercise 2.7.22（p9–16）、Exercise 2.7.24（p17–20）、Ex 2.7.26/2.7.27（p22–31）、Thm 2.7.13（p33–38）、Thm 2.7.14（p41–48）、Exercise 2.7.31（p49–50）、Lemma 2.7.15/2.7.16（p51–55）、Thm 2.7.17（p59–62）、Thm 2.7.18（p63–65）、Exercise 2.7.32（p66）、Euler 公式求和（p67–69）、Exercise 2.7.33（p70）。作业见下方 HW12:Q10。

## 例题与习题

### HW12:Q10

##### Q10

###### (a) 条件收敛但 Cauchy 乘积发散

$a_n=\frac{(-1)^{n-1}}{\sqrt n}$：$b_n=\frac1{\sqrt n}\searrow0$ 给交错收敛；$\sum\frac1{\sqrt n}$ 发散给非绝对收敛。故 $\sum a_n$ **条件收敛**。

Cauchy 乘积：

$$c_n=\sum_{k=1}^{n-1}a_ka_{n-k}=\sum_{k=1}^{n-1}\frac{(-1)^{k-1}(-1)^{n-k-1}}{\sqrt{k(n-k)}}=(-1)^n\sum_{k=1}^{n-1}\frac1{\sqrt{k(n-k)}},$$

（因 $(-1)^{k-1+n-k-1}=(-1)^{n-2}=(-1)^n$。）故

$$\vert c_n\vert=\sum_{k=1}^{n-1}\frac1{\sqrt{k(n-k)}}=\frac1n\sum_{k=1}^{n-1}\frac1{\sqrt{(k/n)(1-k/n)}}\longrightarrow\int_0^1\frac{dt}{\sqrt{t(1-t)}}=\pi.$$

（Riemann 和：端点奇性可积，截断后取极限。）数值：$n=10^4$ 时 $\vert c_n\vert\approx3.112\to\pi$。

因 $\vert c_n\vert\to\pi>0$，通项 $c_n\not\to0$，故 $\sum_{n\ge2}c_n$ **发散**。这说明条件收敛级数的 Cauchy 乘积不保收敛。

###### (b) $\lim\vert c_n\vert=\pi$

见上，$\boxed{\pi}$。

---

