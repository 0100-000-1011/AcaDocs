# MAT1011 Homework 4 $\to$ 讲义对应表

<div class="archive-note">Original course archive — kept verbatim in Chinese. 原始资料存档，保留中文原文。</div>

作业文件：`/Users/eason/File/Curriculum/MAT1011/Homework assignments/Homework4.pdf`（Due 15 Oct 18:00，诚道楼 5 层）
板书页码 = 幻灯片上印的编号（= PDF 页）。

## 一句话结论

HW4 是 **Ch.1 导数部分**的作业，用到的讲次集中在 **L9、L10、L11、L12、L13**（求导法则 / 微分与线性化 / 极值与中值定理 / 单调凹凸 / 拐点），
背景工具来自 **L3**（极限运算法则、$\sin\theta/\theta$）、**L5**（介值定理）、**L6**（无穷远处极限）。
**完全不涉及积分（L14–L19）。**

## 逐题对照

| 题 | 内容 | 主要讲义 | 关键条目 / 同型范例 |
|---|---|---|---|
| Q1 | 用 $(1+u)^r = 1+ru+o(u)$ 做 $x = 0$ 附近近似 | **L10** | 线性化 §2.3.1（p5–p8）；o 记号（p45–p48）；**$(1+x)^\alpha = 1+\alpha x+o(x)$ 就是 L10 p49 Ex.1** |
| Q2 | 复合函数求 $f'$（三小问） | **L9**（+L10） | **Thm 1.2.3 链式法则 L9 p9**；链式法则的证明 L10 p37 |
| Q3 | 用线性近似求极限，禁用 L'Hôpital | **L10** + L3 + L6 | **L10 p49–p53**，其中 (b) 与讲义 L10 p52 的 $\lim(^{m}\sqrt{1+\alpha x}-^{n}\sqrt{1+\beta x})/x = \alpha/m - \beta/n$ **完全同型**；(c) 还需 $\sin x \approx x \to$ **L3 p48（Thm 1.1.7）**；(d) 的换元 $t = 1/x \to$ **L6 §1.6** + **L10 p55–p57 Ex.2（$x\to \infty$ 同型）** |
| Q4 | $x^{2}+xy+y^{2} = 7$ 求 $y'$、$y''$ | **L9** | §2.2.5 隐函数求导（p41–p46）；隐函数求切线 **Example 1.2.11 p48–p49**；**Example 1.2.12 $p51$**。二阶导＝对等式再求一次导（同 p43 做法） |
| Q5 | $\vert \arctan x - \arctan y\vert \le \vert x - y\vert$ | **L11**（+L9） | **Thm 1.2.7 MVT L11 p54–p55**；$\arctan' = 1/(1+x^{2})$ 用 **L9 p46–p47 反函数求导法**（讲义做了 arcsin 的同型示范），或直接引 Thomas 结论 |
| Q6 | $f(x) = x^{4} - 4x^{3}$ 的凹凸区间与拐点 | **L12 + L13** | 凹凸定义与 **Prop 1.2.12 二阶导判定 L12 p55–p57**；**拐点定义 L13 p3**、例 1.2.45 **L13 p4–p12**；$"f'' = 0$ 但不是拐点"的反例正是 **L13 p9（$f = x^{4}$）** |
| Q7 | $\lim f'(x) = L \Longrightarrow \lim f(x)/x = L$ | **L11** + L6 | MVT **L11 p54**；**手法与 $L11$ p59–p60 Exercise 1.2.33 完全相同**（用 MVT 把差商换成 $f'(c_x)$ 再取极限）；$x\to \infty$ 语言见 L6 p3–p5 |
| Q8 | $\vert f'(x)\vert \le C\vert f(x)\vert$，$f(0) = 0 \Longrightarrow f\equiv 0$ | **L11** | MVT p54 + **Cor 1.2.8（p56）**；配合 **EVT Thm 1.2.4 p11** 取最值点作反证 |
| Q9 | $x^{3} - 3x+1 = 0$ 恰三个实根 | **L5 + L11** | **Thm 1.1.11 IVT，L5 p26–p27**；**Rolle Thm 1.2.6 $L11 p42$ / MVT $p54$**。讲义同型：**L11 p47–p52（Ex 1.2.29 证 $x^{100} = x+1$ 恰一根；p52 用 Rolle 数零点个数）** |
| Q10 | $(x^\alpha+y^\alpha)^{1/\alpha} > (x^\beta+y^\beta)^{1/\beta}$（$0 < \alpha < \beta$） | **L12** | §2.6.3 凸函数 **p23–p31**；**Prop 1.2.11（p31）**；**Example 1.2.39（p26–p30，$f = x^{n}$ 严格凸）**；**Exercise 1.2.42（p45–p49，$f'$ 严格递增 $\Longleftrightarrow$ 严格凸）**；幂函数求导见 L9 |
| Q11 | $f'(a) = f'(b) \Longrightarrow \exists c, f'(c) = (f(c) - f(a))/(c - a)$ | **L11** | Rolle $p42$ / MVT p54–p56；辅助函数造法与 **MVT 的证明 L11 p55**（$h = f -$ 割线）同一套路 |

## Thomas 指定习题的归属

| 作业里标注的小节 | 对应讲义 | Thomas 题号 |
|---|---|---|
| §1.2.3 Differentials | **L10** | 3.9: 14(f), 38, 56 |
| — | **L9/L10** | Ch.3 Practice: 14, 36, 40, 118；Ch.3 Advanced: 4, 20, 21, 24 |
| §1.2.4 Extreme values of functions | **L11**（+L12） | 4.1: 56, 62, 68；4.5: 28 |
| §1.2.5 The mean value theorem | **L11** | 4.2: 16, 56, 66, 72 |

## 需要注意的两个坑

1. **Q3 明令禁用 L'Hôpital**——讲义里本来也没讲（全 19 讲零命中），唯一路径就是 L10 的线性近似 + o 记号。
2. **Q1(b) 的切线近似是常数**（$\sqrt{9}+x^{2}$ 在 0 处 $f' = 0$，切线为 $y = 3$），所以题目额外要求"第一个非常数项"，即 $x^{2}/6$。
