# 数学符号表

本页汇总 MAT2040 讲义与作业里出现的记号，按类别编号（编号格式 `k.m`，`k` 为类别号）。记号写法与讲义一致。

## 1 矩阵与向量

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 1.1 | $A\in\mathbb{R}^{m\times n}$ | $m\times n$ 实矩阵，$a_{ij}$ 为其 $(i,j)$ 元 | 行数 $m$、列数 $n$ |
| 1.2 | $I$ | 单位矩阵 | 对角线为 1、其余为 0 |
| 1.3 | $O$，$\vec{0}$ | 零矩阵、零向量 | 零向量 $\vec{0}\in\mathbb{R}^n$ |
| 1.4 | $A^T$ | 转置 | $\operatorname{row}(A^T)=\operatorname{col}(A)$ |
| 1.5 | $A^{-1}$ | 逆矩阵（若存在） | $AB=BA=I$ |
| 1.6 | $E$ | 初等矩阵 | $I\xrightarrow{ERO}E$ |
| 1.7 | $P$ | 置换矩阵 | 由单位阵作若干次行交换得到；$P^{-1}=P^T$ |
| 1.8 | $\alpha A$ | 数乘 | $[a_{ij}]\mapsto[\alpha a_{ij}]$ |

## 2 方程组与高斯消元

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 2.1 | $Ax=b$ | $m\times n$ 线性方程组 | $A$ 为系数矩阵，$b$ 为常数列 |
| 2.2 | $\tilde{A}=[A\mid b]$ | 增广矩阵 | $Ax=b$ 与 $A'x=b'$ 等价 $\iff\tilde{A}\sim\tilde{A}'$ |
| 2.3 | $A\sim B$ | 行等价 | 由若干初等行变换（ERO）互化 |
| 2.4 | $E_i\leftrightarrow E_j$，$E_i\to\alpha E_i$，$E_i\to E_i+\beta E_j$ | 三类初等行变换（行交换、数乘、倍加） | 不改变解集 |
| 2.5 | $R_i$，leading entry，pivot | 第 $i$ 行、首非零元（主元） | REF 中各行的首零个数严格递增 |
| 2.6 | REF / RREF | 行阶梯形 / 行最简形 | RREF 唯一，REF 不唯一 |
| 2.7 | dependent / free variable | 主变量 / 自由变量 | 主变量个数 = 主元个数 |
| 2.8 | $Ax=0$ | 齐次方程组 | 一定相容；$A$ 为 fat 矩阵时有无穷多解 |

## 3 向量空间、张成与基

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 3.1 | $\mathbb{R}^n$ | 实 $n$ 维列向量全体 | $x=\begin{bmatrix}x_1\\ \vdots\\ x_n\end{bmatrix}$ |
| 3.2 | $\operatorname{span}\{u_1,\ldots,u_n\}$ | 张成空间（所有线性组合） | 恒为子空间 |
| 3.3 | $u\boxplus v$，$\alpha\boxtimes u$ | 抽象向量空间中的加法与数乘 | 讲义用 $\boxplus,\boxtimes$ 与矩阵加法区分 |
| 3.4 | $W\subseteq V$ | 子空间 | 非空 + 对加法、数乘封闭 |
| 3.5 | L.I. / L.D. | 线性无关 / 线性相关 | $c_1u_1+\cdots+c_nu_n=0$ 只有零解即 L.I. |
| 3.6 | $\{u_1,\ldots,u_n\}$ basis，$\dim(V)$ | 基；维数（基的向量个数） | 基不唯一，但维数唯一 |
| 3.7 | $[x]_U$ | $x$ 关于基 $U$ 的坐标向量 | $x=c_1u_1+\cdots+c_nu_n\Rightarrow[x]_U=(c_1,\ldots,c_n)^T$ |
| 3.8 | $A=[[w_1]_U\ \cdots\ [w_n]_U]$ | 过渡矩阵（transition matrix） | 列是新基向量在旧基下的坐标 |

## 4 四个子空间与秩

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 4.1 | $\operatorname{null}(A)$ | 零空间 | $\{x:Ax=0\}$，$\mathbb{R}^n$ 的子空间 |
| 4.2 | $\operatorname{col}(A)$ | 列空间 | $\operatorname{span}\{a_1,\ldots,a_n\}\subseteq\mathbb{R}^m$ |
| 4.3 | $\operatorname{row}(A)$ | 行空间 | $\operatorname{row}(A)=\operatorname{col}(A^T)$ |
| 4.4 | $\operatorname{rank}(A)$ | 秩 | 行秩 = 列秩；$\operatorname{rank}(A)=\operatorname{rank}(A^T)$ |
| 4.5 | RREF 主元列 | 列空间的基 | 用 $A$ 的 RREF 找主元列号 $\ell_1,\ldots,\ell_k$，再回到原矩阵取列 |
| 4.6 | full rank | 满秩 | $\operatorname{rank}(A)=\min\{m,n\}$ |

## 5 行列式

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 5.1 | $\det(A)$ | 行列式 | 公理：三角阵取对角元之积；$\det(AB)=\det A\det B$ |
| 5.2 | $M_{ij}$ | 删去第 $i$ 行、第 $j$ 列的子矩阵 | $n\times n$ 矩阵对应 $(n-1)\times(n-1)$ |
| 5.3 | $\alpha_{ij}=\det(M_{ij})$，$A_{ij}=(-1)^{i+j}\alpha_{ij}$ | 余子式（minor）与代数余子式（cofactor） | 按行/列展开用；注意 $A_{ij}$ 与矩阵元素 $a_{ij}$ 区分 |
| 5.4 | $\operatorname{adj}(A)$ | 伴随矩阵 | 其 $(i,j)$ 元为 $A_{ji}$（转置排列） |
| 5.5 | $\sigma$，$\operatorname{sgn}(\sigma)$ | 排列及其符号 | 由逆序数（或对换次数）决定 |

## 6 线性变换与相似

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 6.1 | $L:V\to W$ | 线性变换 | $L(\alpha_1v_1+\alpha_2v_2)=\alpha_1L(v_1)+\alpha_2L(v_2)$ |
| 6.2 | $\operatorname{ker}(L)$ | 核 | $\{v\in V:L(v)=\vec{0}_W\}$，$V$ 的子空间 |
| 6.3 | $L(S)$，range $L(V)$ | 子空间的像；$L$ 的值域 | $L(V)$ 是 $W$ 的子空间 |
| 6.4 | $[L(v)]_Q=A[v]_P$ | 矩阵表示 | $A=[\,[L(\gamma_1)]_Q\ \cdots\ [L(\gamma_n)]_Q\,]$ |
| 6.5 | $B=SAS^{-1}$ | 相似 | 同一线性变换在不同基下的矩阵表示 |
| 6.6 | injective / surjective | 单射 / 满射 | $L$ 单射 $\iff\operatorname{ker}(L)=\{\vec{0}\}$ |

## 7 点积、正交、投影与最小二乘

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 7.1 | $x\cdot y=x^Ty$ | 点积（内积） | $x_1y_1+\cdots+x_ny_n$ |
| 7.2 | $\lVert x\rVert$ | 欧氏长度（范数） | $\sqrt{x\cdot x}$；$\lVert x-y\rVert$ 为欧氏距离 |
| 7.3 | $x\perp y$ | 正交 | $x\cdot y=0$ |
| 7.4 | $w_p=\dfrac{x\cdot y}{\lVert y\rVert^2}\,y$ | $x$ 在 $y$ 方向上的投影 | 记作 $w_p$（讲义记号）；$\lVert w_p-x\rVert$ 最小 |
| 7.5 | $W^\perp$ | 正交补 | $\{x:x\perp w\ \forall w\in W\}$；$(W^\perp)^\perp=W$ |
| 7.6 | $V=U\oplus W$ | 直和 | 每个 $x\in V$ 唯一写成 $x=y+z$，$y\in U,z\in W$ |
| 7.7 | $r(\hat x)=b-A\hat x$ | 残差（residual） | 最小二乘解使 $\lVert r(\hat x)\rVert$ 最小 |
| 7.8 | $A^TAx=A^Tb$ | 正规方程（normal equation） | 最小二乘解由其解给出；$r(x^*)\perp\operatorname{col}(A)$ |
| 7.9 | $\hat x$，$x^*$ | 近似解 / 最小二乘解 | $\lVert r(x^*)\rVert\le\lVert r(\hat x)\rVert\ \forall\hat x$ |

## 8 内积空间与正交化

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 8.1 | $\langle x,y\rangle$ | 一般内积 | 正定、对称、对第一变量线性 |
| 8.2 | $\lVert x\rVert_e$（内积范数） | $\sqrt{\langle x,x\rangle}$ | 由内积诱导的范数 |
| 8.3 | orthogonal set / orthonormal set | 正交集 / 标准正交集 | 正交集自动线性无关；再单位化得标准正交集 |
| 8.4 | ONB | 标准正交基（orthonormal basis） | 每对正交且每个向量长度为 1 |
| 8.5 | Gram–Schmidt 过程 | 由基 $\{u_1,\ldots,u_n\}$ 造标准正交基 $\{v_1,\ldots,v_n\}$ | $v_i=r_i/\lVert r_i\rVert$，$r_i=u_i-\sum_{j<i}\langle u_i,v_j\rangle v_j$ |
| 8.6 | $A=QR$ | QR 分解 | $Q$ 列标准正交，$R$ 上三角；fat 矩阵用窄 QR |

## 9 特征值、对角化与二次型

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 9.1 | $\lambda$，$x$ | 特征值，特征向量 | $Ax=\lambda x$，$x\ne\vec{0}$ |
| 9.2 | $p_A(\lambda)=\det(A-\lambda I)$ | 特征多项式 | 特征方程为 $p_A(\lambda)=0$ |
| 9.3 | $\operatorname{tr}(A)$ | 迹 | $\sum_i a_{ii}=\sum_i\lambda_i$；$\det(A)=\prod_i\lambda_i$ |
| 9.4 | $A=XDX^{-1}$ | 可对角化（diagonalizable） | $\iff A$ 有 $n$ 个线性无关特征向量 |
| 9.5 | $A=QRQ^T$ | Schur 分解 | $Q$ 正交，$R$ 上三角；$A$ 对称时 $R$ 退化为对角阵 $D$ |
| 9.6 | $A=QDQ^T$ | 正交对角化 | 对称矩阵必可；$Q$ 的列是标准正交特征向量 |
| 9.7 | $f(x)=x^TAx$ | 二次型 | $A$ 对称；$a_{ij}=a_{ji}=\frac{1}{2}(c_{ij}+c_{ji})$ |
| 9.8 | $A\succ 0$，$A\succeq 0$，$A\prec 0$，$A\preceq 0$ | 正定、半正定、负定、半负定 | 等价于特征值全 $>0$、$\ge0$、$<0$、$\le0$ |
| 9.9 | $A_S$ | 主子矩阵（principal submatrix） | 取 $i,j\in S$ 的元；$A\succ0\Rightarrow A_S\succ0$ |

## 10 集合、逻辑与量词

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 10.1 | $\in$，$\notin$ | 属于 / 不属于 | $x\in\mathbb{R}^n$；$x\notin W$ |
| 10.2 | $\subseteq$，$\subset$ | 包含于（子集） | $U\subseteq V$ 指 $U$ 是 $V$ 的子空间 |
| 10.3 | $\emptyset$ | 空集 | 本站中零元另记 $\vec{0}$，勿与空集混用 |
| 10.4 | $\cap$，$\cup$ | 交集 / 并集 | $U\cap W$ 本身是子空间；$U\cup W$ 一般不封闭 |
| 10.5 | $\setminus$ | 差集 | $\mathbb{R}^3\setminus\{\vec{0}\}$ 指去掉零向量 |
| 10.6 | $\forall$，$\exists$ | 对任意 / 存在 | $\forall x\ne\vec0$；$\exists S$ 非奇异使 $B=S^{-1}AS$ |
| 10.7 | $\Rightarrow$，$\Leftarrow$，$\iff$ | 推出 / 被推出 / 等价 | $A$ 可逆 $\iff\det A\ne0$ |
| 10.8 | $\nRightarrow$ | 不能推出 | 线性无关 $\nRightarrow$ 正交 |
| 10.9 | $\{x:\text{条件}\}$ | 集合描述法 | $\operatorname{Null}(A)=\{x:Ax=\vec0\}$ |
| 10.10 | $\infty$ | 无穷 | 区间 $[0,\infty)$；$C[0,1]$ 上的积分上下限为有限值 |

## 11 常用函数、常数与排版记号

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 11.1 | $\alpha,\beta,\gamma$ | 希腊字母（系数） | 线性组合的标量系数 |
| 11.2 | $\lambda,\mu$ | 希腊字母（特征值） | $Ax=\lambda x$；互异特征值 $\lambda\ne\mu$ |
| 11.3 | $\theta$ | 希腊字母（夹角） | $x\cdot y=\lVert x\rVert\lVert y\rVert\cos\theta$ |
| 11.4 | $\tau(\vec\sigma)$ | 排列的符号 | $(-1)^m$，$m$ 为对换次数；亦记 $\operatorname{sgn}$ |
| 11.5 | $\pi$ | 圆周率 | Fourier 系中的 $1/\sqrt{2\pi}$ |
| 11.6 | $\Delta$ | 三角形 / 判别式记号 | 讲义用「upper $\Delta$」表示上三角 |
| 11.7 | $\bar{x}$，$\hat{x}$ | 平均值 / 估计量 | $\hat x$ 为最小二乘解；$\bar U$ 表示标准正交化后的基 |
| 11.8 | $\cos\theta$，$\sin\theta$ | 三角函数 | 出现在点积夹角公式与 Fourier 基中 |
| 11.9 | $\circ$ | 复合 / 度 | 变换复合 $L\circ M$；角度 $90^\circ$ |
| 11.10 | $\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ | 对角矩阵 | 对角元依次为 $\lambda_1,\dots,\lambda_n$ |
| 11.11 | $\lVert\cdot\rVert$，$\vert\cdot\vert$ | 范数 / 绝对值 | $\lVert x\rVert$ 为长度；$\vert\alpha\vert$ 为标量绝对值 |
| 11.12 | $\vdots$，$\ddots$ | 竖向 / 斜向省略号 | 矩阵中省略的行、列与对角线 |

## 12 排版记号与通用运算

| 编号 | 符号 | 含义 | 备注与示例 |
|---|---|---|---|
| 12.1 | $\approx$ | 约等于 | $\sqrt{1/3}\approx0.577$ |
| 12.2 | $\pm$ | 正负 | $\lambda=2\pm\sqrt5$ |
| 12.3 | $\equiv$ | 恒等 / 同余 | $x\equiv0$ 表示恒为零 |
| 12.4 | $\Longrightarrow$，$\leftarrow$ | 长推出箭头 / 左箭头 | 讲义中 $\Longrightarrow$ 用于分隔推理步骤 |
| 12.5 | $\delta$ | 小写 delta | 常见于增量、Kronecker $\delta_{ij}$ |
| 12.6 | $\ell$ | 手写体 l | 用于区分标量与向量下标 $\ell$ |
| 12.7 | $\int_a^b f\,dx$ | 定积分 | $C[a,b]$ 上内积的构件 |
| 12.8 | $\max$，$\min$ | 最大值 / 最小值 | $\lambda_{\max}$、$\lambda_{\min}$ 为最大、最小特征值 |
| 12.9 | $\neq$，$\ne$ | 不等于 | $\lambda\ne\mu$ |
| 12.10 | $\mathit{ast}$（$*$） | 伴随 / 转置共轭记号 | 讲义中 $A^*$ 偶作共轭转置 |
| 12.11 | $\checkmark$ | 打勾（正确） | 讲义用作「此路可行」的标记 |
| 12.12 | $\displaystyle$，$\textstyle$ | 显示 / 行内公式样式 | 控制分式与求和的大小 |
| 12.13 | $\dfrac{a}{b}$，$\tfrac{a}{b}$ | 大号 / 小号分式 | 同为 $a/b$，两种写法排版大小不同 |
| 12.14 | $\quad$，$\qquad$ | 数学空白 | 分隔同一条公式中的并列等式 |
| 12.15 | $\bigl(\;\bigr)$，$\Bigl(\;\Bigr)$，$\left(\dots\right)$ | 括号尺寸控制 | 用于包住分式与矩阵 |
| 12.16 | $\mathbf{v}$ | 粗体向量 | 强调向量而非分量 |
| 12.17 | $\underbrace{\cdots}_{\text{说明}}$ | 下花括号标注 | 在公式下方写解释 |
| 12.18 | $\ast$ | 任意元占位符 | 矩阵中表示「此处元素不必关心」，如 $\begin{bmatrix}0&\cdots&0&\ast\end{bmatrix}$ |
| 12.19 | $\deg f$ | 多项式的次数 | $P_n=\{f:\deg f\le n\}$ |
