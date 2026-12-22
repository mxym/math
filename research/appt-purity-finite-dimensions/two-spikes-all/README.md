# 任意维数下两个负特征值的界和秩二谱的绝对可分性

**后续结果。** 本文的 $7/5$ 已由[等高锐界](../sharp-two.md)提高到精确门槛 $\sqrt2$。另见[不等高圆弧](../upper-arc.md)。本文的局部缩放引理仍在后续证明中使用。

本稿处理 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的一个定量问题，改进[三维一侧的估计](../two-spikes.md)。证明包括一个只有三个实变量的有理区间检验，未作外部同行评议或形式化验证。

已有公开结果在 $3\times3$ 给出等高秩二的精确门槛 $\sqrt2$，见 [Kocupyr 的稿件](https://hexagonmath.org/2612.02322v2) 和 [KuprelAI 的分块证明](https://isitsolved.com/journal/2612.01686/absolute-separability-for-singular-spectra-and-a-sharp-two)。本文关注同一个常数可以保证的维数范围。

设 $W$ 为 $\mathbb C^m\otimes\mathbb C^n$ 上的块正算符，$m,n\ge2$。从 $W$ 的负特征值绝对值中取最大的两个 $\mu_1\ge\mu_2$，不足补零。

**定理**　每个非零的 $W$ 满足
$$
 \mu_1+\mu_2<\frac57\,\mathrm{Tr}\,W .
$$
故对任意秩二正交投影 $P$，$I+bP$ 在 $0\le b\le7/5$ 时绝对可分。本文对正算符使用此词时，默认除以自身的迹。

当两边维数都至少为 3，APPT 的精确门槛为 $\sqrt2$，见[反序配对的计算](../two-spikes.md#4-可分谱及尚未覆盖的范围)。取 Schmidt 系数 $(1/\sqrt2,1/2,1/2)$ 的纯态部分转置，得到迹一的块正算符且 $\mu_1+\mu_2=1/\sqrt2$。因此本界与可能的最优值相差不到 $0.0072$。没有据此判定 $b=\sqrt2$ 时的可分性。

## 1. 极值迫使两个边际相同

设 $\mathrm{Tr}\,W=1$。对任一局部正交基，写第一因子上的分块为 $W_{ij}$。由[非对角块迹范数引理](../joint-bound.md)，
$$
 W_{ii}\succeq0,\qquad
 d_i=\mathrm{Tr}\,W_{ii},\qquad \|W_{ij}\|_1\le\sqrt{d_i d_j}.
 \tag{1}
$$
故 $\|W\|_2^2=\sum_{ij}\|W_{ij}\|_2^2\le1$，此处下标 2 表示 Hilbert–Schmidt 范数。该截面闭且有界，且非零块正算符均能如此归一化。固定维数，取使 $\nu=\mu_1+\mu_2$ 最大的 $W$。反设 $\nu\ge c=5/7$。由单项界 $\mu_1\le1/2$ 知两项皆正。设 $x_1,x_2$ 为相应的正交单位本征向量，$V$ 以它们为两列，置
$$
 P=VV^*,\quad w=\mu_2/\nu,\quad
 \rho=-WP/\nu=V\,\mathrm{diag}(1-w,w)V^*,\quad
 s=-\mathrm{Tr}(W\rho)=\nu[(1-w)^2+w^2].
$$
则 $1-1/(2c)\le w\le1/2$。

**边际恒等式。** 对任意第一因子上的 Hermitian 矩阵 $A$，取 $B=A\otimes I$。对实数 $u$，
$W(u)=(I+uB)W(I+uB)$ 块正。函数
$$
 u\longmapsto -\mathrm{Tr}(W(u)P)/\mathrm{Tr}\,W(u)
$$
在零的邻域至多为 $\nu$，并在零取等。这由变分原理和 $W$ 的极值性得到。在零求导，用 $WP=PW=-\nu\rho$，得 $\mathrm{Tr}(B\rho)=\mathrm{Tr}(BW)$。另一因子同理。因而
$$
 H=\mathrm{Tr}_B W=\mathrm{Tr}_B\rho,\qquad
 K=\mathrm{Tr}_A W=\mathrm{Tr}_A\rho .
 \tag{2}
$$
以下交换因子使 $\mathrm{Tr}\,H^2\ge\mathrm{Tr}\,K^2$。用 $H$ 的本征基分块，$d_1=a\ge d_2=b\ge d_3\ge\cdots$ 为本征值，令
$$
 t=1-a-b,\qquad L=\sum_{i\ge3}d_i^2\le t\min(b,t).
$$
若 $d_i=0$，由 (1) 该行列全零，可限制到支撑。若仅有一行非零，$W$ 半正定，故 $b>0$。

## 2. 局部变换给出的一族算符不等式

**引理 1**　对所有实数 $r\ge1$，
$$
 W+\mathrm{diag}(a/r,rb,rd_3,\ldots)\otimes I\succeq0. \tag{3}
$$

证明。令 $Z=(H^{-1/2}\otimes I)W(H^{-1/2}\otimes I)$，则 $\mathrm{Tr}_B Z=I$。给定任意向量 $y$，令 $p_i$ 为其降序 Schmidt 系数的平方，取对应 Schmidt 基。以 $r_1=r,\ r_j=1\ (j>1)$ 在[联合界的相位平均](../joint-bound.md#1-联合界)中代入，得
$$
 -\langle y,Zy\rangle\le\sum_i(p_i/r_i)\max_{j\ne i}r_j
 =p_1/r+r(\|y\|^2-p_1).
$$
这里每个 Schmidt 行上 $Z$ 的对角块迹为 1，即使第一因子维数更大，公式只需在 Schmidt 支撑上使用，可补零到两项。$p_1$ 至少为 $y$ 在任一指定第一因子单位方向上的行范数平方，且 $1/r-r\le0$。取 $y=(H^{1/2}\otimes I)x$，以首行范数平方代入，得 (3)。证毕。

在 (3) 中令 $r=\sqrt{a/b}$，有
$$
 c(1-w)\le\mu_1\le\sqrt{ab},\qquad
 a\ge c/2,\qquad t\le1-c . \tag{4}
$$
又由 (2)，把 (3) 与 $\rho$ 配对可得 $s\le a^2/r+r(b^2+L)$。令 $E=b^2+t\min(b,t)$，优化后得
$$
 c[(1-w)^2+w^2]\le s\le
 G(a,E)=
 \begin{cases}
 a^2+E,&a^2\le E,\\
 2a\sqrt E,&a^2\ge E .
 \end{cases} \tag{5}
$$

令 $X_i=(\langle e_i|\otimes I)V$，$D_i=X_i^*X_i$。有 $\sum D_i=I_2$，$\mathrm{Tr}\,P_{ii}=\mathrm{Tr}\,D_i\le d_i/w$，且 $P_{ij}=X_i X_j^*$。当 $b>t>0$，在 (3) 中取 $r=\sqrt{a/t}$ 并压缩到 $V$ 的像，因第三行起的 $d_i\le t$，
$$
 \mu_2 I_2\preceq\mathrm{diag}(\mu_1,\mu_2)
 \preceq \sqrt{at}\,I_2+(b-t)\sqrt{a/t}\,D_2 .
$$
因此 $\ell=\lambda_{\min}(D_2)$ 满足
$$
 \ell\ge\frac{(cw-\sqrt{at})_+\sqrt{t/a}}{b-t}. \tag{6}
$$

## 3. 两列正交带来的额外损失

置 $J_i=\mathrm{Tr}(W_{ii}P_{ii})\ge0$，
$S_{ij}=-\mathrm{Re}\,\mathrm{Tr}(W_{ij}P_{ji})$，$i\ne j$。由 $WP=-\nu\rho$ 和 (1) 得
$$
 \nu d_i+J_i=\sum_{j\ne i}S_{ij},\qquad
 S_{ij}\le\sqrt{d_i d_j}\,C_{ij},\qquad
 C_{ij}=\|X_i X_j^*\|_\infty\le1/2 .
 \tag{7}
$$
最后一界可由 $P-I/2$ 的算符范数为 $1/2$ 得到。对首行使用 Cauchy–Schwarz 不等式，
$$
 \frac{c^2a}{1-a}\le\sum_{j\ne1}C_{1j}^2.
$$
$C_{1j}^2$ 是 $D_1^{1/2}D_jD_1^{1/2}$ 的最大本征值，用迹估计时，在 $j=2$ 处至少多算了 $\lambda_{\min}(D_1)\ell$。写 $u=\lambda_{\min}(D_1)$，则
$$
 \frac{c^2a}{1-a}\le
 \mathrm{Tr}\,D_1(I_2-D_1)-u\ell
 \le\frac12-(u-1/2)^2-u\ell .
$$
由配方有
$$
 a\le\frac1{1+2c^2},\qquad
 \frac12-\frac{c^2a}{1-a}\ge\ell(2-\ell)/4. \tag{8}
$$
当 $\ell$ 较大时，(8) 比只用迹的界严格更强。

## 4. 剩余各行的配对代价

以下用 $T$ 表示第三行起的行指标，$F=\mathrm{Tr}(W_{TT}P_{TT})$。将 (7) 对前两行求和，减去第三行起的和，跨组项抵消。得到
$$
 \nu(1-2t)=2S_{12}-J_1-J_2+F,\qquad
 F\ge c(1-2t)-\sqrt{ab}.
$$
因 $t\le1-c<1/2$，上式可用 $\nu\ge c$。令 $f=(c(1-2t)-\sqrt{ab})_+$。用 (1) 和
$\|P_{ij}\|_\infty\le\sqrt{\mathrm{Tr}\,D_i\,\mathrm{Tr}\,D_j}\le\sqrt{d_i d_j}/w$，先得 $wf\le t^2$。若对角项保留原值，则
$$
 wf\le\sum_{i\in T}\mathrm{Tr}(W_{ii}\rho_{ii})+t^2-L .
$$
这里 $\rho\succeq wP$，右侧非负，故允许取正部。

还需要在固定行基下的一次相位平均。对 $x=\sum e_i\otimes y_i$，用独立均匀的三次单位根 $\zeta_i$ 测试乘积向量
$(\sum\zeta_i e_i)\otimes(\sum\bar\zeta_i y_i)$，得
$$
 -\langle x,Wx\rangle\le\sum_{i\ne j}\langle y_j,W_{ii}y_j\rangle .
$$
对 $x_1,x_2$ 以 $1-w,w$ 加权求和，由 (2) 和因子的选序得到
$$
 s+\sum_i\mathrm{Tr}(W_{ii}\rho_{ii})
 \le\mathrm{Tr}\,K^2\le a^2+b^2+L.
$$
合并即得
$$
 wf\le t^2,\qquad c[(1-w)^2+w^2]+wf\le a^2+b^2+t^2 . \tag{9}
$$

## 5. 三个实变量的有限排除

由 (4)、(8) 和单项界，只需考虑以下长方体
$$
 c/2\le a\le(1+2c^2)^{-1},\qquad
 0\le t\le1-c,\qquad 1-1/(2c)\le w\le1/2 .
$$
[检验程序](boxes.py)以 $U=7\cdot10^7$ 为公分母，用整数端点向外包住该区域。取 $b=1-a-t$ 的区间与 $[0,\sup a]$ 相交。每个盒子使用以下排除步骤。

1. 若 $b$ 区间为空，或 (4) 以 $\sup a,\sup b,\sup w$ 代入仍失败，排除。
2. 对 (8) 左端用 $\inf a$ 求向上舍入的上界。上界为负则排除。
3. 在 (5) 中 $G$ 随 $a,E$ 非减，故右端用上端点。左端用 $\sup w$ 并向下取整至 $U^{-2}$。对含根号的比较用平方。
4. $f$ 的下界用 $\sup t$、$\sup a$ 和 $\sup b$，根号向上舍入。以 $\inf w$ 求 $wf$ 下界，检验 (9) 右端取上界后能否成立。
5. 在 $\inf b>\sup t$ 且 $\inf t>0$ 的盒子里，用 (6) 求 $\ell$ 下界。分子取 $\inf w$、$\sup a$ 和 $\sup t$，根号向上舍入，另一因子 $\sqrt{t/a}$ 用 $\inf t,\sup a$ 向下舍入，分母取 $\sup b-\inf t$。若下界大于 1 则排除。否则代入 (8)，因 $\ell(2-\ell)$ 在 $[0,1]$ 非减，仍可作必要条件检验。

未排除的盒子沿最长边取整点二分，共检查 21,627 个盒子，10,814 个叶盒子全部排除，见[输出](verification.txt)。程序仅使用整数加减乘、整除、比较和整数平方根。复算命令为 `python3 -B boxes.py`。至此反设不成立。最后用可分锥对偶性，
$$
 \mathrm{Tr}\,W(I+bP)\ge\mathrm{Tr}\,W-b(\mu_1+\mu_2)\ge0
$$
对每个块正 $W$ 和每个秩二投影成立，定理得证。

**不等高的两项。** 对正交单位向量 $x,y$ 和 $p\ge q\ge0$，本定理与单项界还给出
$$
 \frac{p-q}{2}+\frac{5q}{7}\le1\quad\Longrightarrow\quad
 I+pxx^*+qyy^*\ \text{绝对可分}.
$$
相应 APPT 条件在 $m,n\ge3$ 时是 $p^2+q^2\le4$。本稿没有覆盖整个四分之一圆盘。

在较小系数充分小时，[边界稳定性的推论](../boundary-consequences.md)给出了沿圆周的一段精确判据。
