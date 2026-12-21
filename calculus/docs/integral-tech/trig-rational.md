# 三角函数有理化

> 主题：积分技术 · 其他技巧

## 三角函数有理式的积分

形如 $\int R(\sin x,\cos x)\,dx$（$R$ 是有理函数）的积分，总可以通过代换化为有理函数积分，再用 [部分分式](partial-fractions.md) 处理。讲义给出三个层次的代换，按"能简单就简单"的原则选用。

## 结论 2.5.2：关于某变量为奇

若 $R$ 关于 $\sin x$ 是**奇函数**（即 $R(-\sin x,\cos x)=-R(\sin x,\cos x)$），则令 $t=\cos x$（$dt=-\sin x\,dx$）即可化为有理式。若关于 $\cos x$ 为奇则令 $t=\sin x$。

原理：奇性保证 $R(\sin x,\cos x)=R_1(\cos x)\cdot\sin x$（某种意义下），于是 $dx$ 配套出 $\sin x\,dx=-dt$。

## 结论 2.5.3：同时变号不变

若 $R(-\sin x,-\cos x)=R(\sin x,\cos x)$（即分子分母关于 $(\sin,\cos)$ 同次或同奇偶），则令 $t=\tan x$（$dx=\frac{dt}{1+t^2}$，$\sin^2x=\frac{t^2}{1+t^2}$ 等）化为有理式。

## 结论 2.5.4：万能代换

没有上述对称性时，用**万能半角代换** $t=\tan\frac x2$：

$$\sin x=\frac{2t}{1+t^2},\qquad \cos x=\frac{1-t^2}{1+t^2},\qquad dx=\frac{2\,dt}{1+t^2}.$$

三者把 $\sin x,\cos x,dx$ 全化为 $t$ 的有理式，故**任何** $R(\sin x,\cos x)$ 都能积出来（原理上）。缺点是 $t$ 的次数可能很高，计算繁琐，所以优先试前两种。

## 例题

讲义 Ex 2.5.11(a) $\int\frac{\sin x\,dx}{\cos x\sqrt{1+\sin^2x}}$：因被积式关于 $\sin x$ 为奇（分子有 $\sin x\,dx$），用 $t=\cos x$ 再令 $u=\sqrt2/t$；(b) $\int\frac{dx}{\sin^4x+\cos^4x}$：关于两者都是偶，用 $t=\tan x$ + 部分分式。

Ex 2.5.12 用 $t=\tan\frac x2$ 处理 $\int\frac{1+\sin x}{\sin x(1+\cos x)}dx$ 等。

!!! note "讲义对应"
    L36 §5.3.4：Conclusion 2.5.2/2.5.3/2.5.4 与证明（p4–30）、Ex 2.5.11（p31–40）、Ex 2.5.12（p41–49）。
