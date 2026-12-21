# 知识地图

按主题、知识块与知识点列出全站页面；点击主题名进入主题概览。

## [线性方程组与矩阵](systems/index.md)

> 从线性方程组出发建立矩阵语言：消元与解集判定、矩阵运算、逆矩阵、可逆性的等价刻画，以及置换矩阵与 LU 分解。

### 线性方程组与高斯消元

- [线性方程组与矩阵表示](systems/linear-systems.md) —— 线性方程组的术语、等价变换，以及系数矩阵、增广矩阵与矩阵-向量乘积。
- [高斯消元、REF 与 RREF](systems/gaussian-elimination.md) —— 首非零元、行阶梯形与行最简形，以及用初等行变换化简增广矩阵。
- [线性方程组的解与齐次方程](systems/solution-structure.md) —— 主变量与自由变量、相容性判别，以及齐次方程组解集的结构。

### 矩阵运算与逆矩阵

- [矩阵加法、数乘与乘法](systems/matrix-operations.md) —— 矩阵线性运算、矩阵与向量及矩阵与矩阵的乘法规则。
- [特殊矩阵与转置](systems/special-matrices-transpose.md) —— 三角矩阵、单位矩阵、矩阵的幂，以及转置与对称矩阵。
- [逆矩阵与初等矩阵](systems/inverse-and-elementary.md) —— 逆矩阵的定义与唯一性，以及初等矩阵和初等行变换的关系。

### 可逆性与 LU 分解

- [可逆矩阵的等价刻画](systems/nonsingular-equivalences.md) —— 可逆、行等价于单位阵、初等矩阵之积与 $AB=BA=I$ 的等价叙述。
- [置换矩阵、三角矩阵与 LU 分解](systems/lu-decomposition.md) —— 置换矩阵、上下三角矩阵的乘法封闭性，以及 $A=LU$ 分解。

## [向量空间](spaces/index.md)

> 从 $\mathbb{R}^n$ 与线性组合出发，抽象出向量空间、子空间、基与维数，并用零空间、列空间、行空间与秩刻画线性方程组和矩阵。

### 向量、线性组合与解结构

- [向量、线性组合与生成空间](spaces/vectors-and-span.md) —— $\mathbb{R}^n$ 中的向量运算、线性组合、生成空间与极小子集删除。
- [线性无关与线性相关](spaces/linear-independence.md) —— 线性无关与线性相关的定义，以及用齐次方程和列数作判别。
- [参数向量形式](spaces/parametric-vector-form.md) —— 解集的参数向量形式、特解与齐次解空间。

### 抽象向量空间与子空间

- [向量空间与函数空间](spaces/vector-space-axioms.md) —— 封闭性、向量空间公理，以及多项式空间与连续函数空间。
- [子空间的判定](spaces/subspaces.md) —— 向量空间的基本推论、子空间判别法，以及生成空间必为子空间。

### 基、维数与坐标

- [基与维数](spaces/basis-and-dimension.md) —— 基的等价刻画、维数的定义，以及向量个数与无关性的关系。
- [坐标向量与过渡矩阵](spaces/coordinates-and-transition.md) —— 基下的坐标向量及其唯一性，以及新旧基之间的过渡矩阵。

### 四个基本子空间与秩

- [零空间、列空间与基的求法](spaces/nullspace-and-columnspace.md) —— 零空间与列空间的子空间性质，以及用 RREF 求两者的基。
- [行空间与秩](spaces/rowspace-and-rank.md) —— 行空间与列空间、转置的关系，行变换保持行空间，以及行秩等于列秩。
- [秩-零度定理](spaces/rank-nullity.md) —— 零度与秩的关系，以及矩阵的秩-零度定理。

## [行列式](determinant/index.md)

> 行列式的公理化定义、余子式展开、基本性质、伴随矩阵与 Leibniz 组合公式。

### 行列式的定义与展开

- [行列式的公理化定义](determinant/determinant-axioms.md) —— 行列式的基本定义，以及三角阵取对角元之积、乘法性两条公理。
- [余子式、代数余子式与按行展开](determinant/cofactor-expansion.md) —— 子矩阵、余子式、代数余子式，以及按行或按列展开行列式。

### 行列式的性质与组合公式

- [行列式的性质与伴随矩阵](determinant/determinant-properties-adjugate.md) —— 行列式对行和列的线性、相等行或列导致零行列式，以及伴随矩阵求逆公式。
- [排列、逆序数与 Leibniz 公式](determinant/leibniz-formula.md) —— 排列的符号、逆序数，以及行列式的 Leibniz 组合公式。

## [线性变换](lt/index.md)

> 把矩阵看作线性映射：核、像、单射与满射、矩阵表示，以及基变换下的相似矩阵。

### 线性变换与核像

- [线性变换的定义与性质](lt/linear-transformations.md) —— 线性变换的定义与等价叙述、常见例子和基本性质。
- [核、像与单射满射](lt/kernel-and-image.md) —— 核、子空间的像、值域，以及用核判别单射。

### 矩阵表示与相似

- [线性变换的矩阵表示](lt/matrix-representation.md) —— 标准基与一般基下线性变换的矩阵表示及其列向量求法。
- [相似矩阵与基变换](lt/similarity.md) —— 基变换矩阵与相似关系 $B=SAS^{-1}$。

## [正交性与内积空间](inner/index.md)

> 点积、投影、正交补、最小二乘、一般内积空间、标准正交基、Gram-Schmidt 与 QR 分解。

### 点积、正交与投影

- [点积、范数与正交投影](inner/dot-product-and-orthogonality.md) —— 点积、欧氏长度与距离、正交向量，以及向量在方向上的投影。
- [正交子空间与正交补](inner/orthogonal-subspaces.md) —— 子空间的正交、正交补的定义，以及四个基本子空间定理。
- [直和分解与二次正交补](inner/direct-sum-and-orthogonal-complement.md) —— 直和的定义、$\mathbb{R}^n=V\oplus V^{\perp}$，以及 $(V^{\perp})^{\perp}=V$。

### 最小二乘

- [最小二乘与正规方程](inner/least-squares.md) —— 残差、最小二乘解、正交条件与正规方程 $A^{T}Ax=A^{T}b$。
- [线性拟合与最小二乘应用](inner/least-squares-fitting.md) —— 用最小二乘法求给定数据点的最佳拟合直线。

### 内积空间与标准正交基

- [内积公理、范数与 Cauchy–Schwarz 不等式](inner/inner-product-spaces.md) —— 一般内积公理、诱导范数，以及正交与 Cauchy–Schwarz 不等式。
- [正交集、标准正交集与标准正交基](inner/orthonormal-sets-and-bases.md) —— 正交与标准正交集的定义、线性无关性，以及标准正交基下的坐标公式。
- [正交矩阵](inner/orthogonal-matrices.md) —— 正交矩阵的定义、$Q^{-1}=Q^{T}$，以及保持内积与范数。

### Gram-Schmidt 与 QR 分解

- [Gram–Schmidt 正交化](inner/gram-schmidt.md) —— 从任意基出发逐步减去投影，构造标准正交基。
- [QR 分解与窄 QR 分解](inner/qr-decomposition.md) —— 方阵的 QR 分解与长方矩阵的窄 QR 分解。

## [特征值与二次型](eigen/index.md)

> 特征值与特征向量、对角化、Schur 分解、对称矩阵的谱定理，以及正定二次型。

### 特征值与特征向量

- [特征值、特征向量与特征方程](eigen/eigenvalues-and-characteristic-equation.md) —— 特征值与特征向量的定义、特征多项式，以及特征向量的非唯一性。
- [特征值的运算性质、迹与行列式](eigen/eigenvalue-properties.md) —— 矩阵幂、逆、转置与相似下的特征值，以及迹与行列式等于特征值之和与积。

### 对角化与谱定理

- [可对角化条件与特征向量基](eigen/diagonalization.md) —— 可对角化的定义、特征向量基判别法，以及互异特征值充分条件。
- [Schur 分解与对称矩阵谱定理](eigen/schur-and-spectral-theorem.md) —— 实方阵的 Schur 分解，以及对称矩阵的正交对角化与求法。

### 二次型与正定矩阵

- [二次型及其对称矩阵](eigen/quadratic-forms.md) —— 二次型的定义及其对称矩阵表示。
- [正定矩阵与主子矩阵判别](eigen/positive-definite-matrices.md) —— 正定、半正定、不定与特征值符号的等价关系，以及主子矩阵判别法。
