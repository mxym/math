# 三维因子下两个最大负特征值的和与绝对可分谱

**后续结果。** 现有[任意维数的等高锐界](sharp-two.md)和[$3\times3$ 上的完整双上偏差判据](row-angle.md)。本文保留早期证明和 APPT 圆盘的计算。

本文采用 [Mergen 的 POVM 矩阵方法](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.pdf)，用三个 Hermitian 矩阵的联合数值域选取第一行，得到一个更小的通用上界。上述预印本的公开摘要给出的常数为 $\sqrt{51}/9$。下文给出独立推导，未作外部同行评议、优先权认证或 Lean 形式化。

已有公开结果在 $3\times3$ 给出等高秩二的精确门槛 $\sqrt2$，见 [Kocupyr 的稿件](https://hexagonmath.org/2612.02322v2) 和 [KuprelAI 的分块证明](https://isitsolved.com/journal/2612.01686/absolute-separability-for-singular-spectra-and-a-sharp-two)。本文关注同一个常数可以保证的维数范围。 更强的全维数估计见[后续联合分析](two-spikes-all/README.md)。

## 1. 结论

在 $\mathbb C^3\otimes\mathbb C^n,\ n\ge3$ 上，令 $\mu_1\ge\mu_2\ge0$ 是块正算符 $W$ 的负本征值绝对值中最大的两个，不足时补零。

**定理**　有
$$
 \mu_1+\mu_2\le\frac{2}{\sqrt7}\,\mathrm{Tr}\,W . \tag{1}
$$
特别地，对任意秩二正交投影 $P$，
$$
 I+bP\ \text{绝对可分}\qquad (0\le b\le\sqrt7/2). \tag{2}
$$
已知的 APPT 端点为 $b=\sqrt2$，推导见下。式 (2) 仍在该端点之内。

## 2. 选择一行使压缩为标量

给定两个正交单位向量 $x,y$，以它们为列组成等距映射 $V:\mathbb C^2\to\mathbb C^3\otimes\mathbb C^n$。每个第一因子单位向量 $e$ 给出
$$
 X(e)=(\langle e|\otimes I)V,\quad
 D(e)=X(e)^*X(e)=V^*(ee^*\otimes I)V .
$$
在任何正交基上三个 $D$ 之和为 $I_2$。

**引理**　存在第一因子的一组正交单位基，使相应三个矩阵在同一列基中为
$$
 D_1=aI_2,\quad D_2=\mathrm{diag}(p+t,p-t),\quad
 D_3=\mathrm{diag}(p-t,p+t),\qquad
 0\le a\le1,\quad p=(1-a)/2,\quad0\le t\le p . \tag{3}
$$

**证明。** $D(e)$ 两个对角元之差、非对角元的实部和虚部分别是 $e$ 上的三个 Hermitian 二次型。其矩阵均迹为零，因为对任一正交基求和所得为 $I_2$ 的对应三个量。由 [Au-Yeung 与 Poon 的三矩阵联合数值域凸性定理](https://faculty.sites.iastate.edu/ytpoon/files/inline-files/02.pdf)，在复维数至少为 3 时，三个 Hermitian 二次型在单位球面上的联合值域是凸的。任一正交基给出的三个像的平均为原点，所以存在 $e_1$ 使三个量同时为零，得 $D_1=aI_2$。

在 $e_1^\perp$ 上只需使 $\mathrm{Tr}\,D(e_2)=\mathrm{Tr}\,D(e_3)$。取该二次型的正交本征基，再作和、差各除以 $\sqrt2$ 即可。因 $D_2+D_3=(1-a)I_2$，对角化其中一个就同时对角化另一个，得到 (3)。证毕。

## 3. 对见证配对

令 $P=VV^*$。在引理的第一因子基中写 $W=(W_{ij})$，置 $d_i=\mathrm{Tr}\,W_{ii}\ge0$。由[非对角块迹范数估计](joint-bound.md)，$\|W_{ij}\|_1\le\sqrt{d_i d_j}$。再由对角块正半定，
$$
 -\mathrm{Tr}(WP)\le\sum_{i\ne j}\sqrt{d_i d_j}\|X(e_j)X(e_i)^*\|_\infty .
$$
两个矩阵乘积的非零奇异值等于 $D_j^{1/2}D_i^{1/2}$ 的非零奇异值，这由极分解可见。故右侧为向量 $(\sqrt{d_i})$ 在如下矩阵上的二次型
$$
 C=
 \begin{pmatrix}
 0&r&r\\ r&0&s\\ r&s&0
 \end{pmatrix},
 \qquad r=\sqrt{a(p+t)},\qquad s=\sqrt{p^2-t^2}.
$$
设 $z=\lambda_{\max}(C)$。取后两个坐标之和、差即得 $z^2=sz+2r^2$。于是
$$
 z^2=z\sqrt{p^2-t^2}+2at+2ap\le p\sqrt{z^2+4a^2}+2ap.
$$
若 $z^2\le 2ap$ 则直接有 $z^2\le p^2+4ap$，否则移项平方、消去 $4a^2p^2$ 后也得同样结论。因此
$$
 z^2\le p^2+4ap=\frac{(1-a)(1+7a)}4
 =\frac47-\frac74\left(a-\frac37\right)^2\le\frac47 .
$$
结合 $\sum d_i=\mathrm{Tr}\,W$，即得任意秩二投影的配对上界。若有至少两个负本征值，取对应最负的两个方向即得 (1)。若只有一个，用[联合负谱界定理 1](joint-bound.md)的 $\mu_1\le\mathrm{Tr}\,W/2$。由可分锥对偶性和投影族对酉共轭封闭，(2) 得证。

## 4. 可分谱及尚未覆盖的范围

令 $v_1,v_2$ 为正交单位向量。对 $x\ge y\ge0$，(1) 与单项界给出
$$
 (x-y)/2+2y/\sqrt7\le1
 \quad\Longrightarrow\quad I+xv_1v_1^*+yv_2v_2^*
 \ \text{绝对可分}.
$$
还可以同时叠加任意 $0\preceq X\preceq I$。设 $u\in[1/3,1/2]$ 并定义
$$
 f(u)=\frac{(2\sqrt u+\sqrt{1-2u})^2-1}{2}.
$$
由[联合负谱界推论 1](joint-bound.md)，若 $b\ge0$ 且
$$
 \max_{1/3\le u\le1/2}\{bf(u)+(x-y)u\}+\frac{2y}{\sqrt7}\le1,
$$
则 $I+bX+xv_1v_1^*+yv_2v_2^*$ 绝对可分。此处对迹一见证取 $u=\max(1/3,\mu_1)$ 即可。

另一方面，$I+xv_1v_1^*+yv_2v_2^*$ 的 APPT 充要条件为 $x^2+y^2\le4$。反序配对中最大的两个负特征值绝对值为 $\xi_1\xi_2,\xi_1\xi_3$，其中 Schmidt 系数降序且平方和为 1。最大化 $\xi_1(x\xi_2+y\xi_3)$ 的值为 $\sqrt{x^2+y^2}/2$，由 Cauchy–Schwarz 及取 $\xi_1=1/\sqrt2,\ (\xi_2,\xi_3)$ 与 $(x,y)$ 同向得到。故在等高情形，(2) 把绝对可分系数保证到约 $1.32288$，与 APPT 上限约 $1.41421$ 仍有差距。这里没有声称 (1) 是对所有块正算符的最优常数。
