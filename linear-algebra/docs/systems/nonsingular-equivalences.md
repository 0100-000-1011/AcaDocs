# 可逆矩阵的等价刻画

> 线性方程组与矩阵 · 可逆性与 LU 分解  
> 对应讲义：第 5 章 §1、§2、§3  
> 原始讲义：[第 5 章 PDF](../assets/files/Lecture%20Notes/chapter%205.pdf)

判断方阵是否可逆，未必需要真的算出逆矩阵。行化简的终态、齐次方程的解集、初等矩阵的乘积，这些看似不同的对象其实从不同侧面描述同一个性质。本页把它们整理成一条等价链，并说明"单侧逆即双侧逆"这一反常却关键的结论。

## 定义

设 $A \in \mathbb{R}^{n\times n}$。若 $A^{-1}$ 存在则称 $A$ **非奇异**，否则称**奇异**（§ 4.1）。若存在同阶矩阵 $B$ 使 $AB=I$，称 $B$ 为 $A$ 的右逆；使 $BA=I$ 的称为左逆。定义本身要求两者兼有，接下来的要点说明在方阵情形这其实多余。

## 要点与性质

对 $A \in \mathbb{R}^{n\times n}$，下列条件彼此等价（§ 5.1、§ 5.3）：$A$ 非奇异；$A\mathbf{x}=\emptyset$ 只有零解 $\mathbf{x}=\emptyset$；$A\sim I$，即行等价于单位阵；存在初等矩阵使 $E_k\cdots E_1A=I$；$A$ 有右逆；$A$ 有左逆。这里 $\emptyset$ 表示零元，不是空集。

推理的主干是"行化简加计数"。若 $A\mathbf{x}=\emptyset$ 只有零解，则 RREF 没有自由变量，$n$ 列必须全为主元列，故 RREF 只能是 $I$。反向地，若 $A\sim I$，则 $A=E_1^{-1}E_2^{-1}\cdots E_k^{-1}$ 是初等矩阵之积，而每个初等矩阵可逆，乘积也可逆。

单侧逆足够这一点值得单独强调。设 $AB=I$ 而 $A$ 奇异，则 $A$ 的 RREF 记为 $R$，因 $n$ 列不能全为主元列，$R$ 必含零行；记 $R=E_k\cdots E_1A$，于是 $RB=E_k\cdots E_1AB=E_k\cdots E_1$。左边含零行，右边却是可逆矩阵，矛盾。故 $A$ 非奇异，进而 $B=A^{-1}AB=A^{-1}$。于是 $AB=I$ 与 $BA=I$ 互相蕴含。由此还可推出乘法保持可逆性：$AB$ 非奇异当且仅当 $A$ 与 $B$ 都非奇异（§ 5.3）。

## 例子

取 $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$。齐次方程 $A\mathbf{x}=\emptyset$ 有非零解 $\mathbf{x}=\begin{bmatrix}2\\-1\end{bmatrix}$，因为两行的内积都为 $0$，故 $A$ 奇异。行化简给出 $\begin{bmatrix}1&2\\0&0\end{bmatrix}$，只有一列含主元，不可能化成 $I$——两条判据指向同一结论。

再看上三角的 $C=\begin{bmatrix}1&2\\0&3\end{bmatrix}$。两个对角元都非零，一步缩放与一步消元即可把它化为 $I$，且 $C\mathbf{x}=\emptyset$ 只有零解，故 $C$ 非奇异，逆为

\[
C^{-1}=\begin{bmatrix}1&-\frac{2}{3}\\ 0&\frac{1}{3}\end{bmatrix}.
\]

## 相关

- [逆矩阵与初等矩阵](inverse-and-elementary.md)
- [零空间、列空间与基的求法](../spaces/nullspace-and-columnspace.md)
- [高斯消元、REF 与 RREF](gaussian-elimination.md)
