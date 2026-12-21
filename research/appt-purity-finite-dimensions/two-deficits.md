# 任意维数下块正算符的前两个特征值与双重向下偏差

本文把[两个负特征值的三维证明](two-spikes.md)中的标量压缩逐次应用于更高维数，控制有序谱的另一端。假设复空间。未经独立评审或形式化，不作优先权断言。

等深情形的最优常数已在[后续解析证明](equal-deficits.md)中得到。此稿保留较短的估计和对两类行的分解。

## 1. 结论

设 $W$ 为 $\mathbb C^m\otimes\mathbb C^n$ 上的块正算符，$2\le m\le n$，$\lambda_1(W),\lambda_2(W)$ 为最大的两个特征值。

**定理**　有
$$
 \lambda_1(W)+\lambda_2(W)\le\frac{2+\sqrt3}{3}\,\mathrm{Tr}\,W. \tag{1}
$$
因此对任意秩二正交投影 $P$，
$$
 0\le b\le 3(2-\sqrt3)\quad\Longrightarrow\quad I-bP\ \text{绝对可分}. \tag{2}
$$
这一系数约为 $0.80385$。在 $m\ge3$ 时，APPT 的精确边界为 $2(\sqrt2-1)$，约为 $0.82843$。

## 2. 除最后两行外全部为标量

照[三维证明第 2 节](two-spikes.md)，对秩二投影取等距映射 $V$ 使 $P=VV^*$，在第一因子选基并置
$$
 X_i=(\langle e_i|\otimes I)V,\qquad D_i=X_i^*X_i,\qquad \sum_i D_i=I_2 .
$$
当尚未选基的空间维数至少为 3、其余压缩矩阵之和为标量时，用 [Au-Yeung 与 Poon 的联合数值域凸性](https://faculty.sites.iastate.edu/ytpoon/files/inline-files/02.pdf)选出一行使 $D_i$ 为标量。三个二次型是对角元之差、非对角元的实部和虚部，其在剩余空间上的迹仍为零。重复直到只剩两行。在最后两行间平衡迹并对角化，得
$$
 D_i=a_i I_2\quad(i\le m-2),\qquad
 D_{m-1}=\mathrm{diag}(p+t,p-t),\quad D_m=\mathrm{diag}(p-t,p+t),
$$
$$
 A=\sum_{i\le m-2}a_i,\qquad p=(1-A)/2,\qquad 0\le t\le p .
$$
$m=2$ 时前一段为空。

## 3. 只需一个二阶比较

记 $d_i=\mathrm{Tr}\,W_{ii}$。由[非对角块迹范数界](joint-bound.md)及对角块正半定，
$$
 \mathrm{Tr}(WP)\le
 \sum_{i,j}\sqrt{d_i d_j}\,\|D_i^{1/2}D_j^{1/2}\|_\infty .
$$
令 $r=(\sqrt{a_1},\ldots,\sqrt{a_{m-2}})^T$。右侧的系数矩阵为
$$
 \begin{pmatrix}
 rr^T&\sqrt{p+t}\,r&\sqrt{p+t}\,r\\
 \sqrt{p+t}\,r^T&p+t&\sqrt{p^2-t^2}\\
 \sqrt{p+t}\,r^T&\sqrt{p^2-t^2}&p+t
 \end{pmatrix}.
$$
在前一组只保留 $r$ 方向，最后两项取和、差，最大本征值即由下列矩阵给出，$A=0$ 时首行补零。
$$
 B=\begin{pmatrix}A&\sqrt{2A(p+t)}\\
 \sqrt{2A(p+t)}&p+t+\sqrt{p^2-t^2}\end{pmatrix}.
$$
设 $z=(2+\sqrt3)/3>1$。为证 $zI-B\succeq0$，只需
$$
 z(z-A)\ge(z+A)(p+t)+(z-A)\sqrt{p^2-t^2}.
$$
右侧由 Cauchy–Schwarz 至多为
$p(z+A)+p\sqrt{(z+A)^2+(z-A)^2}$。左侧减去 $p(z+A)$ 后等于 $z(z-1)+p(z-A)$，严格为正。故移项平方并除以 $z-A>0$，只需
$$
 f(A)=(z^2-p^2)(z-A)-2pz(z+A)\ge0.
$$
代入 $p=(1-A)/2$，导数为 $(3A-1)(2z+A-1)/4$。因此最小值在 $A=1/3$，其值为 $z^3-z^2-z/3+1/27=0$。于是 $\mathrm{Tr}(WP)\le z\,\mathrm{Tr}\,W$。对最大两个特征方向的投影使用此式即得 (1)，再由可分锥对偶性得 (2)。

## 4. 端点比较及不等高偏差

对 $I-bP$ 的反序谱配对，需检验最大的两个正特征值之和。单位 Schmidt 向量降序为 $\xi$ 时，这两项为 $\xi_1^2,\xi_1\xi_2$，最大和为 $(1+\sqrt2)/2$。这由二阶实对称矩阵的最大本征值得到。因而 $b\le2(\sqrt2-1)$ 恰为 APPT 条件。式 (1) 的常数没有达到这个必要条件所对应的对偶下界 $(1+\sqrt2)/2$。

若 $v_1,v_2$ 为正交单位向量，$x\ge y\ge0$，则
$$
 x+\frac{\sqrt3-1}{3}y\le1
 \quad\Longrightarrow\quad I-xv_1v_1^*-yv_2v_2^*\ \text{绝对可分}.
$$
这是用 $\lambda_1(W)\le\|W\|_2\le\mathrm{Tr}\,W$ 处理系数 $x-y$，另用 (1) 处理系数 $y$。这些结论只给出可分保证，未给出所有投影上的最优常数。

任意比例的最优判据及取等见证见[完整双下偏差定理](deficit-disk/README.md)。
