# MAT1011 HW9 $\to$ 讲义对照表

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

主题：**Taylor 公式（Lagrange 余项 / Peano 余项）**。知识边界：理论核心是 **L29（$O/o$ 运算法则）+ L30（Taylor 定理两版余项）+ L31（余项的数值应用）**，配套回用 L26（反三角导数）、L11（Rolle/MVT）、L15（Riemann 和）、L18（FTC）、L32/L33（公式表/三角代换）。

这份数对照表的亮点：**L31 的三道习题几乎逐字命中 HW9 的三道大题**——$Ex 2.4.28(d)(e) \to Q2(a)(b)$、$Ex 2.4.34(a) \to Q3(c)$、$Ex 2.4.35 \to Q5/Q6$、$Ex 2.4.29(a) \to Q8$、$Ex 2.4.36 \to Q10$。写证明时直接仿写讲义行文即可。

## 逐题对照

| 题 | 考点 | 讲义出处 |
|---|---|---|
| **Q1(a)** | $e^x \cos x$ 的 5 阶 Maclaurin + Lagrange 余项（$f⁽^{6}⁾ = 8e^x \sin x$，$R_{5} = e^{\theta x}\sin(\theta x)x^{6}/90$） | L30 p42–47（Thm 2.4.6 定理+证明）、p48(a)（$e^x$ 的 Lagrange 形式表） |
| **Q1(b)** | ln(1+2x)：把 p50(d) 的 ln(1+x) 公式代 $x \to 2x$ | L30 p50(d)（ln 的 Lagrange 形式）、p35–36（Peano 形式表） |
| **Q1(c)** | $(1 - x)^{-1/2}$：$\alpha = -1/2$ 的 $(1+x)^\alpha$，余项 $(1 - \theta x)^{-11/2}$ | L30 p50(e)（$(1+x)^\alpha$ Lagrange 形式）、p39（$\alpha = -1/2$ Peano 展开现成） |
| **Q1(d)** | arctan x 4 阶：$f⁽^{5}⁾(0) = 0$ 但 $f⁽^{5}⁾(\theta x)$ 保险兜底（高阶项藏在余项里） | L26 p17–18（$\arctan' = 1/(1+x^{2})$ 求导链）、L30 p42–47 |
| **Q2(a)** | e^{sin x} 5 阶：复合展开（sin 代入 $e^y$），$O/o$ 记账 | **L31 p5–7 Ex 2.4.28(d)——同一个函数**（讲义只到 3 阶，加阶同理） |
| **Q2(b)** | $\cos(e^x) 4$ 阶：**$e^x \to 1 \ne 0$，必须按 cos(1+w) 展开再代 $w = e^x - 1$**；$x^{3}$ 的 sin 1 项相消 | L31 p8–11 Ex 2.4.28(e)（$\sin(e^x)$ 同款技巧：$\sin 1\cdot \cos w + \cos 1\cdot \sin w$） |
| **Q2(c)** | $(\arcsin x)^{2} 6$ 阶：arcsin 展开（$x + x^{3}/6 + \cdots$）后平方 | L26 p14–16（$\arcsin'$ 反函数求导）、L31 p5–11（复合展开记账法） |
| **Q2(d)** | $x^x$ 在 $x = 1$ 的 4 阶 Taylor：换元 $t = x - 1$，写 $x^x = e^{x \ln x}$ 复合展开 | L30 p40–41（Thm 2.4.5 在 a 处的 Taylor）、L31 p5–11（复合记账法） |
| **Q3(a)** | $(\arcsin x - \arctan x)/x^{3} \to 1/2$：两个展开相减，首项差 $x^{3}/6$ | L29 p15–16（Ex 2.4.15：$\lim f/x^{n} = a \Longleftrightarrow f = ax^{n} + o(x^{n})$）、L26 p12–22（反三角导数出系数） |
| **Q3(b)** | $(\tan x - \sin x - x^{3}/2)/x^{5} \to 1/8$：$\tan x = x + x^{3}/3 + 2x^{5}/15 + \cdots$ | **L31 p4 Ex 2.4.28(c)（tan x 的 3 阶 Maclaurin 就是讲义习题）**、L29 p17（sin 展开表） |
| **Q3(c)** | $\big((e^x - 1)/x\big)^{1/x} - \sqrt e\big)/x \to \sqrt e/24$：取对数 $\to \frac1x\ln(1 + x^{2}/2 + \cdots) \to$ 指数还原 | **L31 p23–27 Ex 2.4.34(a)（$(e^x - x)^{1/x^{2}}$ 同款"取 $\ln\to$展开$\to e$ 还原"两步走）** |
| **Q3(d)** | $x\to \infty$ 时 $x^{2}[(1+1/x)^x - e + e/(2x)] \to 11e/24$：$y = 1/x$ 化回 $x\to 0$，$(1+x)^x = e\cdot e^{x - 1/2+\cdots}$ | L31 p13–15（Ex 2.4.30(b) 的 $y = 1/x$ 换元）、L30 p36–39（$(1+x)^\alpha$）、L29 p14（$x\to x_{0}$ 的 o 记号） |
| **Q4(a)** | $x^{-5}\int_{0}^{x}(e^{xt} - 1 - xt)dt \to 1/6$：被积函数展开 $e^{xt} = 1+xt+x^{2}t^{2}/2+\cdots$，逐项积分 | **L31 p19–22 Ex 2.4.33(b)（变限积分内被积函数展开后逐项积分，完全同款）**、L29 p28–33（Ex 2.4.19：$\int o(t^{n})dt = o(x^{n+1})$） |
| **Q4(b)** | $(1/x\cdot \int_{0}^{x}e^{-t^{2}}dt)^{1/x^{2}} \to e^{-1/3}$：$\int e^{-t^{2}} = x - x^{3}/3\cdot (1/2!)\cdot \cdots$ 取 ln | **L31 p32–35 Ex 2.4.35(a)（同一个被积函数 $e^{-x^{2}}$）**、L31 p24–27（$1/x^{2}\cdot \ln(\cdots) \to e$ 还原技巧） |
| **Q5** | $\int_{0}^{1/2}(1 - \cos t)/t^{2} dt$ 的有理逼近：cos 展开 + Lagrange 余项积分放缩，按 $10^{-7}$ 预算选阶 | **L31 p32–35 Ex 2.4.35（整题就是"用 Maclaurin + Lagrange 余项逼近积分"的模板）**、L30 p49(c)（cos 的 Lagrange 形式） |
| **Q6(a)** | $\int_{0}^{1/2}e^{-t^{2}}dt$：展到 $x^{8}$ 项（$a = 1/2$ 恰好是讲义参数量级） | **L31 p32–35 Ex 2.4.35(a)——同一个积分**（含 $\rho_{n} = \int R_{n}$ 的余项放缩） |
| **Q6(b)** | $\int_{0}^{1/4}\ln(1+t^{2})dt$：ln(1+u) 展开代 $u = t^{2}$ | L31 p32 Ex 2.4.35(b)（$\int_{0}^a \ln$ 型同款）、L30 p50(d) |
| **Q6(c)** | $\int_{0}^{1} \sin(t^{2})dt$：sin 展开 Lagrange 余项恒正 $\to$ 低估 | L30 p49(b)（sin 的 Lagrange 形式）、L31 p33–35（余项进积分的放缩写法） |
| **Q7** | Lagrange 余项中 $\theta$ 的唯一性 $+ \lim \theta(h) = 1/(n+2)$：存在性 = Thm 2.4.6 的 MVT；唯一性 $= f⁽^{n+1}⁾$ 严格增（单射）；极限 = 对 $f⁽^{n+1}⁾(\theta h)$ 再做 Taylor | L30 p42–48（Thm 2.4.6；p48 明确$"\theta$ depends on n, x"）、L12 p9（Thm 1.2.10：$f' > 0 \Longrightarrow$ 严格增）、L29 p26–27（o 运算法则算极限） |
| **Q8** | $e^{-1/x^{2}}$：归纳证 $f⁽^{k}⁾ = R_k(1/x)e^{-1/x^{2}} \Longrightarrow P_{n} \equiv 0$；但 $f \ne 0$ 处处 $\Longrightarrow$ Taylor 级数不收敛到 f | **L31 p12 Ex 2.4.29(a)——同一个函数**（归纳结构照抄）、$L30 p33$ Remark(a)（$f⁽^{n+1}⁾(0)$ 存在时余项的进一步形态）、L30 p28–33（Thm 2.4.4 Peano 版） |
| **Q9**（Extra） | 二阶 Peano 展开不强制 $f''(0) = 2a$：反例 $f = ax^{2} + x^{3}\sin(1/x)$（HW8 Q1(c) 现象） | **$L30$ p9–16 Question 2.4.24 + 两个假证明 + Example 2.4.25（$x^{5/2}\sin(1/x^{2})$）——整段就是这个概念**、L29 p35（$x^{2}\sin(1/x)$ 可微版反例） |
| **Q10**（Extra） | Newton 迭代 $x_{n+1} = \tfrac{1}{2}(x_n + a/x_n)$：AM–GM 收敛；$(b) y_n = y_0^{2^{n}}$ 平方加速 | **L31 p36–41 Ex 2.4.36——同一个迭代**（二次收敛估计 $\mid x_{n+1} - x$*$\mid \le b/2a\cdot \mid x_n - x$*$\mid^{2} + p40–41$ 的 $u_n \le (cu_{n - 1})^{2}$ 迭代 exactly 是 (b) 的骨架） |
| **Q11**（Extra） | $\mid f\mid \le 1$ 于 $[-1, 1] \Longrightarrow \exists \xi, \mid f'''(\xi)\mid \le 24$：在 $\pm 1, \pm 1/2$ 插值三次多项式，Rolle $\times 3$；最优性 $T_{3} = 4x^{3} - 3x$ | L11 p42–46（Rolle Thm 1.2.6）、p52（Example 1.2.31 的"反复 Rolle"模式：f 有 $\ge 4$ 个零点 $\Longrightarrow f'''$ 有 $\ge 1$ 个零点）、p55（MVT） |

## Thomas 部分对照

| Thomas | 内容 | 讲义 |
|---|---|---|
| 7.5 #58 | $\lim (e^x+x)^{1/x} = e^{2}$（$1^\infty$ 型取对数） | L31 p23–27（Ex 2.4.34(a) 的 $\ln\to$展开$\to e$ 还原）、L29 p39–41（Ex 2.4.21 替换合法性） |
| 7.5 #62 | $\lim ((x^{2}+1)/(x+2))^{1/x} = 1$：ln 化为 $(1/x)\cdot \ln(1 + \cdots)$ | 同上两处 + L29 p10（Ex 2.4.14 有理函数的相对阶） |
| Practice #72 | $\int_{-2/\sqrt{5}}^{-\sqrt{6}/\sqrt{5}} dy/(\mid y\mid \sqrt{5y^{2} - 3}) = -\pi/(12\sqrt{3})$：sec 代换，**$y<0$ 时 $\vert y\vert$ 反号** | L33 p3–6（三类 $\sqrt{\ }$ 代换）、L26 p23–24（$\sec^{-1}$ 积分公式 + $x>a$ / $x<-a$ 分类）、L27 p31（$x < 0$ 时反双曲公式的符号处理） |
| Practice #96 | $x^{3}/(x^{2} - 1) - x^{3}/(x^{2}+1) = 2x^{3}/(x^{4} - 1) \to 0$ | L29 p10（Ex 2.4.14：有理函数与首项同阶）；合并后直接读出 o(1) |
| Add & Adv #5 | $\Sigma 1/(n+k) \to \ln 2$：认成 $(1/n)\Sigma 1/(1+k/n)$ | L15 p9–19（Riemann 和与定积分定义）、L18 p11–15（FTC 算 $\int_{0}^{1} dx/(1+x)$）、L32 p7（公式 20） |
| Add & Adv #16 | $g(x+y) = (g(x)+g(y))/(1 - g(x)g(y))$、$g' = 1+g^{2}$ 重建 tan | L26 p17–18（$\arctan' = 1/(1+x^{2})$：$h = \arctan\circ g$ 求导得 1）、L11 p57（Cor 1.2.8：导数恒 $0 \Longrightarrow$ 常数）、L18（FTC 收尾） |

## 复习优先级

1. **L31 p32–35（Ex 2.4.35）**：Q5 + Q6(a)(b)(c) 四道题的公共模板——选阶、余项进积分、放缩到 $10^{-7}$，逐行照抄；
2. **L31 p36–41（Ex 2.4.36）**：Q10 两问的全部骨架（二次收敛估计 + 平方迭代）；
3. **L30 p9–16（Question 2.4.24 + Example 2.4.25）**：Q9 的概念出处，假证明的两个坑要能复述；
4. **L31 p5–11（Ex 2.4.28(d)(e)）**：Q2 全部复合展开的记账法（O(o) 何时能丢、何时必须保留）；
5. **L29 p28–33（Ex 2.4.19）**：Q4(a) 的积分-余项交换法则。

## 陷阱提示

- **Q2(b)**：$e^x$ 的展开基点是 1 不是 0——按 cos(1+w) 展开，$w = e^x - 1 = x + x^{2}/2 + \cdots$。直接把 $e^x$ 当小量代入 cos 的 Maclaurin 是最常见错误。
- **Q2(c)**：arcsin x 的展开讲义没有现成的，要用 L26 的反函数求导逐阶攒系数，再平方；平方时注意 $2\cdot x\cdot (x^{3}/6) = x^{4}/3$ 这类交叉项。
- **Q3(c)**：先取对数把幂指结构拆掉，展开到 $x^{2}$ 精度（$x^{3}/6$ 那一项不能丢，它正是分子上的 1/x 系数来源）。
- **Q5**：展到 4 阶余项 $\approx 8.7\times 10^{-6} > 10^{-7}$，**精度不够**；必须展到 7 阶。选阶前先算余项预算（L31 p35 的 $\rho_{n}$ 放缩就是这么用的）。
- **Q6**：三个余项都恒正 $\to$ 全是**低估**（Q5 是高估，符号来自余项的 $(-1)^{n+1}$）。书写时明确指出余项不变号，才能下"高估/低估"的结论。
- **Q7(a)**：唯一性论证的关键是 $f⁽^{n+1}⁾$ 严格增——这要求 $f⁽^{n+2}⁾ > 0$（题设），不要写反方向。
- **Q8(b)**：不存在 $\delta$ 的原因是 Taylor 级数（全零）在任意 $x\ne 0$ 处不等于 f(x)；不是级数发散——级数收敛得很好，只是收敛到 0。
- **Q9**：反例的验证分两步：Peano 展开 $f = ax^{2} + o(x^{2})$（$x^{3}\sin(1/x) = o(x^{2})$）与 $f''(0)$ 不存在（$f'(x)/x = 2a + 2 - 2\cos(1/x) + o(1)$，沿两列序列极限不同）。
- **Thomas #72**：y 取负值，$\sec^{-1}\mid u\mid$ 求导后 $\mid u\mid$ 引入负号；答案 $- \pi/(12\sqrt{3})$ 的负号就来自这里，别丢。
