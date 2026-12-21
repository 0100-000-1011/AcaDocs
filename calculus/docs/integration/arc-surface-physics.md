# 弧长、旋转面与物理应用

> 主题：积分学基础 · 定积分的应用

## 弧长

把曲线 $y=f(x)$（$f'$ 连续）在 $[a,b]$ 上用折线逼近：取分割点，连接相邻点得小线段，长度 $\sqrt{(\Delta x_i)^2+(\Delta y_i)^2}=\sqrt{1+\left(\frac{\Delta y_i}{\Delta x_i}\right)^2}\,\Delta x_i$。由中值定理 $\frac{\Delta y_i}{\Delta x_i}=f'(\xi_i)$，取极限得弧长公式

$$L=\int_a^b\sqrt{1+\big(f'(x)\big)^2}\,dx.$$

![折线逼近弧长](../assets/figs/arc-length.svg)

对参数曲线 $(x(t),y(t))$ 有 $L=\int\sqrt{x'(t)^2+y'(t)^2}\,dt$。

## 旋转面面积

曲线 $y=f(x)$ 绕 $x$ 轴旋转生成的曲面面积：把小弧段 $\sqrt{1+f'^2}\,dx$ 旋转成"圆环带"，面积 $\approx2\pi f(x)\cdot\sqrt{1+f'^2}\,dx$，故

$$S=2\pi\int_a^b f(x)\sqrt{1+f'(x)^2}\,dx.$$

绕 $y$ 轴则把 $f(x)$ 换成 $x$（半径）。

## 物理应用：功

恒力 $F$ 沿位移方向做功 $W=F\cdot d$。变力沿直线运动时，把位移微元 $dx$ 上的功记作 $F(x)dx$，累加得

$$W=\int_a^b F(x)\,dx.$$

讲义 §2.4 的 Example 包括：弹簧的胡克定律 $F=kx$（拉伸做功 $\int kx\,dx=\frac12kx^2$）、抽水做功（每层水的重量 $\times$ 提升距离）、引力做功等。共同套路：写出微元贡献 $dW$，确定积分限，累加。

!!! note "讲义对应"
    L21 §2.3–§2.4：弧长定义与例（p3–19）、旋转面面积（p20–36）、功 $W=\int Fdx$（p37–41）。作业见下方 HW7:Q4。

## 例题与习题

### HW7:Q4

#### Question 4

$y = x^{2}/2 - (1/4)\ln x$，$1 \le x \le 2$。先算

$$y' = x - \frac{1}{4x},\qquad 1+(y')^2 = 1 + x^2 - \frac12 + \frac{1}{16x^2} = \Big(x + \frac{1}{4x}\Big)^2$$

##### (a) 弧长

$$\sqrt{1+(y')^2} = x + \frac{1}{4x}\ (>0)$$

$$L = \int_1^2\Big(x+\frac{1}{4x}\Big)dx = \Big[\frac{x^2}{2} + \frac{\ln x}{4}\Big]_1^2 = \boxed{\frac32 + \frac{\ln 2}{4}} \approx 1.673287$$

##### (b) 绕 y 轴的旋转面面积（不含两端圆盘）

绕 y 轴时半径是 x，故

$$S = \int_1^2 2\pi x\sqrt{1+(y')^2}\,dx = 2\pi\int_1^2 x\Big(x+\frac{1}{4x}\Big)dx = 2\pi\int_1^2\Big(x^2+\frac14\Big)dx$$

$$S = 2\pi\Big[\frac{x^3}{3} + \frac{x}{4}\Big]_1^2 = 2\pi\Big(\frac73 + \frac14\Big) = \boxed{\frac{31\pi}{6}} \approx 16.2316$$

---

