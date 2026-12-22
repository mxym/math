# 三行系统中的秩一压缩与不等高的两项

**后续结果。** [$3\times n$ 的秩条件](smaller-spike.md)已放宽至任意一项，[$3\times3$ 的完整判据](row-angle.md)已去掉对本征向量的秩限制。

[公开的双 qutrit 等高秩二证明](https://isitsolved.com/journal/2612.01686/absolute-separability-for-singular-spectra-and-a-sharp-two)把矩阵分配给三个二行子系统。等高的 $3\times3$ 门槛也见 [Kocupyr 的稿件](https://hexagonmath.org/2612.02322v2)。这里使用前一证明的构造，保留各项的权重及最后一个非对角块的范数，给出 $3\times n$ 上的可分判据和一个有附加假设的精确双负谱界。下述结果未经外部评审或 Lean 验证。

## 1. 行压缩判据

设 $T\succeq0$ 作用在 $\mathbb C^3\otimes\mathbb C^n$，$n\ge3$，某个第一因子方向的压缩 $T_{11}$ 的秩至多为一。若压缩为零，第一行列全零。此时任取其余行基，$c\ge\|T_{23}\|_\infty$ 即可保证 $cI+T$ 可分，证明见下。

若 $T_{11}=pee^*$，$p>0,\ \|e\|=1$，置
$$
 y=T(|1\rangle\otimes e)/\sqrt p,\qquad
 T=yy^*+R .
$$
由 Cauchy–Schwarz，$R\succeq0$ 且 $R$ 的第一行列全零。写 $E=ee^*$。在余下两行对 $(I-E)y_i$ 的 Gram 矩阵作酉对角化，于是 $(I-E)y_2,(I-E)y_3$ 正交。在 $e^\perp$ 选正交单位向量 $g_2,g_3$ 使 $y_i\in\mathrm{span}(e,g_i)$，包括投影为零的情况。记
$$
 b_i=\|y_i\|^2,\qquad G_i=g_i g_i^*,\qquad L=\|T_{23}\|_\infty,\qquad A=L^2+p(b_2+b_3).
$$

**引理**　若 $c>0$ 且
$$
 c^2\ge\frac{A+\sqrt{A^2-4p^2b_2b_3}}{2}, \tag{1}
$$
则 $cI+T$ 可分。特别地，$c^2\ge L^2+p(\|y\|^2-p)$ 足够。

**证明。** 取 $q=(c+p)/2$，$d_i=pb_i/c$。沿用上述公开证明中连接第一行和第 $i$ 行的矩阵
$$
 B_i=\begin{pmatrix}
 qE+cG_i &\sqrt p\, e y_i^*\\
 \sqrt p\,y_i e^*&d_iI+y_i y_i^*
 \end{pmatrix},\qquad i=2,3 .
$$
若 $b_i=0$，显然可分。否则在第二因子的 $\mathrm{span}(e,g_i)$ 上检验两比特正性及 PPT，其正交补只贡献对角乘积项。设 $k=|e^* y_i|^2/b_i$。对角块分别以逆平方根作合同，原矩阵正定块之间的非对角块范数平方为
$$
 \frac{p b_i}{q(d_i+b_i)}=\frac{2pc}{(p+c)^2}\le1 .
$$
先在第一因子转置，再作同一合同，范数平方为
$$
 p b_i\left(\frac{k}{q}+\frac{1-k}{c}\right)
 \left(\frac{1-k}{d_i}+\frac{k}{d_i+b_i}\right)
 =
 \left(1+\frac{c-p}{c+p}k\right)\left(1-\frac{c}{c+p}k\right)\le1 .
$$
后一不等式将第一因子的 $c-p$ 换成 $c$ 即得。故由[两比特 PPT 充分性](https://arxiv.org/abs/quant-ph/9605038)，两个 $B_i$ 都可分。

剩下的非对角块属于
$$
 B_{23}=\begin{pmatrix}
 (c-d_2)I&T_{23}\\
 T_{32}&(c-d_3)I
 \end{pmatrix}.
$$
式 (1) 的右侧不小于 $\max(pb_2,pb_3)$，并使 $(c-d_2)(c-d_3)\ge L^2$。若有一个对角块为零，非对角块亦为零。否则在第一因子缩放到单位对角块，非对角块是压缩算符。任意方阵压缩算符都可写为酉矩阵的凸组合，这可由奇异值分解并把各奇异值写成 $\pm1$ 的凸组合得到。对每个酉矩阵作谱分解后，整个二行块是二阶半正定矩阵与谱投影的张量积之和。故 $B_{23}$ 可分，这也证明了 $T_{11}=0$ 的断言。

从 $cI+T$ 减去三个可分矩阵，余下三个对角块分别为 $c(I-E-G_2-G_3),R_{22},R_{33}$，均半正定。证毕。

## 2. 两个不等高的特征值

**定理**　设 $x,y$ 为 $3\times n$ 上正交单位向量，$x$ 的 Schmidt 秩至多为二，$\alpha\ge\beta\ge0$。则
$$
 \frac{\sqrt{\alpha^2+\beta^2}}2 I+\alpha xx^*+\beta yy^*
 \quad\text{可分}. \tag{2}
$$
因此在这一类定向中，APPT 圆盘上的每一点都通过可分性检验。

取第一行使 $x_1=0$，令 $T=\alpha xx^*+\beta yy^*$。若 $p=\beta\|y_1\|^2>0$，上节分离出的向量就是 $\sqrt\beta\,y$ 乘一个相位，故 $p(b_2+b_3)=p(\beta-p)\le\beta^2/4$。对任意剩余行基，
$$
 L\le\|T-\alpha I/2\|_\infty\le\alpha/2 .
$$
应用引理即得 (2)，$p=0$ 时同样成立。若交换局部因子，或这两个向量在更大空间共享一个维数至多为三的局部支撑，补上可分的单位阵直和也得到相同结论。

**对偶推论。** 设 $W$ 块正，最负的两个本征值为 $-\mu_1\le-\mu_2<0$。若能选取相应正交单位本征向量 $x,y$ 满足上述支撑条件及 $x$ 的 Schmidt 秩条件，则
$$
 2\sqrt{\mu_1^2+\mu_2^2}\le\mathrm{Tr}\,W .
$$
在 (2) 中取 $\alpha=\mu_1,\beta=\mu_2$ 与 $W$ 配对即可。该常数可由 Schmidt 系数为 $(1/\sqrt2,\cos\theta/\sqrt2,\sin\theta/\sqrt2)$ 的纯态部分转置达到，其中 $0<\theta\le\pi/4$，对应的两个特征向量为反对称向量。

## 3. 适用范围

当 $\alpha=\beta$，只要两维像空间含有一个 Schmidt 秩至多为二的非零向量，就能取它归一化作为 $x$。在 $3\times3$，任一二维矩阵空间含有非零奇异矩阵，这是齐次二元行列式多项式在复射影直线上有零点的结果。故恢复上面引用的等高双 qutrit 定理。

对 $3\times4$，矩阵束
$$
 \begin{pmatrix}u&v&0&0\\0&u&v&0\\0&0&u&v\end{pmatrix}
$$
在 $(u,v)\ne(0,0)$ 时总有秩三。对不等高两项，即使在 $3\times3$ 中也不能任意旋转本征向量。因此 (2) 本身并不判定所有对应谱的绝对可分性。无定向附加条件的较小范围见[局部变换及区间证明](two-spikes-all/README.md)。
