# 任意维数下两个最大负幅度之和的锐界

本稿处理 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 中的秩二等高谱。双 qutrit 的等高端点已见 [Kocupyr 的稿件](https://hexagonmath.org/2612.02322v2)和[分块证明](https://isitsolved.com/journal/2612.01686/absolute-separability-for-singular-spectra-and-a-sharp-two)。本文将维数限制去掉。沿用[此前的全维数估计](two-spikes-all/README.md)中的局部变分，加入两个估计，一个来自相位平均后保留的正半定矩阵，另一个来自只改变本征向量的第一行。末尾用整数区间证书，未经独立同行评审或形式化验证，不作优先权主张。

**定理。** 设 $m,n\ge2$。对 $\mathbb C^m\otimes\mathbb C^n$ 上任意块正算符 $W$，取其负本征值的两个最大绝对值 $\mu_1\ge\mu_2$，不足补零。则
$$
 \boxed{\ \mu_1+\mu_2\le \frac1{\sqrt2}\mathrm{Tr}\,W.\ } \tag{1}
$$
因此对任意秩二正交投影 $P$，$I+\sqrt2 P$ 都绝对可分。若 $m,n\ge3$，对 $b\ge0$，$I+bP$ 绝对可分的充要条件就是 APPT 条件 $b\le\sqrt2$。

还有一个取等结论。设 $W\ne0$ 且 (1) 取等。则 $\mu_1=\mu_2$，相应的两个正交单位负本征向量张成的空间在局部酉变换下是
$$
 \mathrm{span}\{a_{12},a_{13}\},\qquad
 a_{ij}=(|ij\rangle-|ji\rangle)/\sqrt2 .
 \tag{2}
$$
反过来，这个空间确实可以达到 (1) 的上界。

## 1. 变分与记号

令 $c=1/\sqrt2$。由[块正算符的联合界](joint-bound.md#1-联合界)，非零块正算符可按迹一归一化。对任一第一因子正交基，记块为 $W_{ij}$，有
$$
 W_{ii}\succeq0,\quad d_i=\mathrm{Tr}\,W_{ii},\quad
 \|W_{ij}\|_1\le\sqrt{d_i d_j},\quad \mu_1\le1/2 .
 \tag{3}
$$
这里 $\|\cdot\|_1$ 是迹范数，$\|\cdot\|_\infty$ 是算符范数。因 $\|W\|_{\rm F}^2\le\sum_{ij}d_i d_j=1$，固定维数的迹一截面紧。取使 $\nu=\mu_1+\mu_2$ 最大的 $W$。设 $\nu\ge c$，则 $\mu_2>0$。取对应的正交单位本征向量 $x,y$，令
$$
 V=[x,y],\quad P=VV^*,\quad q=\mu_1/\nu,\quad w=\mu_2/\nu,\quad
 L=\mathrm{diag}(q,w),\quad \Lambda=\nu L,\quad
 \rho=VLV^* .
$$
于是 $WP=PW=-\nu\rho$，$q+w=1$，$1-1/(2c)\le w\le1/2$。

记两个边际为 $H=\mathrm{Tr}_B W,\ K=\mathrm{Tr}_A W$。对任意局部 Hermitian 算符 $D=A\otimes I$ 或 $I\otimes B$，令 $W_u=(I+uD)W(I+uD)$。它块正，且 $-\mathrm{Tr}(W_u P)/\mathrm{Tr}\,W_u$ 在 $u=0$ 取极大。求导得 $\mathrm{Tr}(D W)=\mathrm{Tr}(D\rho)$，故
$$
 H=\mathrm{Tr}_B\rho,\qquad K=\mathrm{Tr}_A\rho .
 \tag{4}
$$
交换因子使 $\mathrm{Tr}\,H^2\ge\mathrm{Tr}\,K^2$。取 $H$ 的降序本征基，置
$$
 a=d_1,\quad b=d_2,\quad t=\sum_{i\ge3}d_i=1-a-b,\qquad
 E=\sum_{i\ge3}d_i^2\le t^2 .
$$
若 $b=0$，由 (3) 得 $W\succeq0$，矛盾。将 $V$ 的行块记作 $X_i=[x_i,y_i]$，设
$$
 D_i=X_i^*X_i,\qquad \sum_i D_i=I_2,\qquad
 d_i=\mathrm{Tr}(LD_i),\qquad s=-\mathrm{Tr}(W\rho)=\nu(q^2+w^2).
$$

由[局部缩放引理](two-spikes-all/README.md#2-局部变换给出的一族算符不等式)，对每个实数 $r\ge1$，
$$
 W+\mathrm{diag}(a/r,rb,rd_3,\ldots)\otimes I\succeq0. \tag{5}
$$
简述证明。在支撑上以 $H^{-1/2}$ 局部合同归一化，使第一边际为单位阵。对任意向量在其 Schmidt 基中用[相位平均](joint-bound.md#1-联合界)，权重取 $(r,1,\ldots,1)$，可知负配对不超过 $p_1/r+r\sum_{i>1}p_i$，$p_i$ 为降序 Schmidt 系数平方。因 $1/r-r\le0$，可用任一指定行的范数平方替代首项中的 $p_1$，并保持总和不变。撤销合同即得 (5)。零边际的行列由 (3) 消失。取 $r=\sqrt{a/b}$，有
$$
 M=cq\le\mu_1\le p=\sqrt{ab} . \tag{6}
$$

## 2. 第一行及尾部的预算

置
$$
 J_i=\mathrm{Tr}(W_{ii}P_{ii}),\quad
 j_i=\mathrm{Tr}(W_{ii}\rho_{ii}),\quad
 S_{ij}=-\mathrm{Re}\,\mathrm{Tr}(W_{ij}P_{ji}),\quad
 C_{ij}=\|P_{ij}\|_\infty\quad(i\ne j).
$$
有 $wJ_i\le j_i\le qJ_i$。由 $WP=-\nu\rho$ 及 (3) 得
$$
 \nu d_i+J_i=\sum_{j\ne i} S_{ij},\quad
 S_{ij}\le\sqrt{d_i d_j}\, C_{ij},\quad C_{ij}\le1/2 ,
$$
最后一项由 $\|P-I/2\|_\infty=1/2$ 得到。令 $\ell=\lambda_{\min}(D_2)$。由于 $C_{1j}^2$ 是 $D_1^{1/2}D_jD_1^{1/2}$ 的最大本征值，令 $v=\lambda_{\min}(D_1)$，有
$$
 \frac{(\nu a+J_1)^2}{a(1-a)}
 \le\sum_{j>1} C_{1j}^2
 \le\mathrm{Tr}(D_1-D_1^2)-v\ell
 \le\frac12-(v-1/2)^2-v\ell . \tag{7}
$$
第一步是 Cauchy–Schwarz。取 $h=1/2-a$，得
$$
 h\ge0,\quad J_1\le c h,\quad
 v\ge u=\left(1/2-\sqrt{h/(1-a)}\right)_+,\quad
 \frac{\ell(2-\ell)}4\le\frac h{1-a} . \tag{8}
$$
这里 $J_1\le\sqrt{a(1-a)/2}-ca\le c h$，最后一项是对 $v$ 配方。

记 $T$ 为第三行起的指标集，$F=\mathrm{Tr}(W_{TT}P_{TT})$。将前两行的等式相加再减去尾部各行，得
$$
 \nu(1-2t)=2S_{12}-J_1-J_2+F.
$$
由 $ab\ge c^2/4=1/8$ 得 $t\le1-c<1/2$。置
$$
 f=\big[c(1-2t)-p\big]_+ .
$$
因 $\mathrm{Tr}\,D_i\le d_i/w$，有 $\|P_{ij}\|_\infty\le\sqrt{d_i d_j}/w$，包括对角块。因此对尾部分块逐项估计给出
$$
 wf\le t^2,\qquad wf\le\sum_{i\in T}j_i+t^2-E . \tag{9}
$$
第二项保留了尾部的对角项。这两个上界均非负，允许取正部。

## 3. 相位平均的矩阵余量

这里给出比 $s+\sum_i j_i\le\mathrm{Tr}\,K^2$ 更强的必要条件。对任意向量 $\sum_i e_i\otimes v_i$，在乘积向量
$$
 \left(\sum_i\zeta_i e_i\right)\otimes
 \left(\sum_j\overline{\zeta_j}v_j\right)
$$
上检验 $W$，其中 $\zeta_i$ 独立均匀取三次单位根。展开平均，得到
$$
 Z=W+I\otimes K-\mathrm{diag}(W_{11},W_{22},\ldots)\succeq0 .
$$
由 (4) 有 $\mathrm{Tr}(Z\rho)=\mathrm{Tr}\,K^2-s-\sum_i j_i$。记 $U=X_1 L^{1/2}$，$l=w u$。若 $l>0$，则 $U^*U\succeq l I_2$。取
$$
 Y=U(U^*U)^{-1}
$$
并将它放在第一行，其余补零，记补零后的矩阵为 $\widehat Y$。由于 $Y^*U=I_2$，$UY^*$ 是正交投影，且 $K-W_{11}\succeq0$，
$$
 \mathrm{Tr}(\widehat Y^*ZV L^{1/2})
 =-\mathrm{Tr}\,\Lambda+\mathrm{Tr}((K-W_{11})UY^*)
 \le-\nu+1-a .
$$
右端为负，因为 $a\ge p\ge c/2$。又 $Z_{11}=K$，$YY^*\preceq I/l$ 且 $YY^*\preceq UU^*/l^2$，所以
$$
 \mathrm{Tr}(\widehat Y^*Z\widehat Y)
 \le (1-a)/l+j_1/l^2.
$$
用 $Z$ 所给出的半内积作 Cauchy–Schwarz，有
$$
 \mathrm{Tr}(Z\rho)+j_1
 \ge j_1+\frac{(c+a-1)^2 l^2}{(1-a)l+j_1}
 \ge \frac{(c+a-1)^2 l}{1-a}.
$$
最后一步用 $0<c+a-1\le1-a$，故中式对 $j_1\ge0$ 非减。若 $l=0$，首尾不等式仍成立。

代入 (9) 并用 $\mathrm{Tr}\,K^2\le a^2+b^2+E$，得到所需的额外项，
$$
 \boxed{\ wf+\frac{(c+a-1)^2wu}{1-a}
    \ \le\ a^2+b^2+t^2-c(q^2+w^2).\ } \tag{10}
$$

## 4. 两次改变第一行

若 $x$ 的第一行乘以 $\alpha$，所得向量在 $W$ 上的二次型为
$$
 -\mu_1[1+2(\alpha-1)g_x]+(\alpha-1)^2 x_1^*W_{11}x_1,\qquad
 g_x=\|x_1\|^2 .
$$
这是本征向量方程的直接结果。对 $y$ 作同样定义。取 $\alpha=2$，在 (5) 中令 $r=2\sqrt{a/b}$，则行缩放后的对角费用至多为 $2p$。由 (8)，
$$
 g_x\le\frac12+\frac{2(p-M)+c h}{2M}. \tag{11}
$$

再取 $\alpha=c,\ r=1$，对两个向量以 $q,w$ 加权求和。置 $k=1-c$。由于 $2k<1$，将左侧整体的 $\nu$ 降到 $c$ 后有
$$
 c\big[q^2+w^2-2k(q^2g_x+w^2g_y)\big]
 \le a^2/2+b^2+t^2+k^2 q c h .
$$
这里用到 $qg_x+wg_y=a$、$j_1\le q c h$。取
$$
 d=\tfrac12-w,\qquad z=(b-t)/2,\qquad
 b=\tfrac14+h/2+z,\quad t=\tfrac14+h/2-z.
$$
将 $q^2g_x+w^2g_y=wa+2dqg_x$ 与 (11) 代入，整理得
$$
 \boxed{\ \frac{ch}4\le
 h^2+2z^2-d^2+c(4k+k^2)dh+4kd(p-M).\ } \tag{12}
$$
由 $p^2=1/8-h^2/2+az$ 和 (6) 得
$$
 d+d^2+h^2\le 2az,\qquad 4z+6h\le1. \tag{13}
$$
第二项用 $b\le a$。特别地 $0\le d\le z$。

## 5. 接近等号的区域

若 $z=0$，则 (13) 已迫使 $h=d=0$。以下排除 $0<z\le1/1000$。

先有 $h\le\sqrt z<0.032$ 以及 $p-M\le az/(p+M)\le0.71z$。在 (12) 中，用 $c(4k+k^2)<1$ 及 $k<0.293$ 得
$$
 0.176 h\le 0.033 h+3z^2,\qquad h\le21z^2.
$$
另一方面，置 $\Delta=az,\ Q=\sqrt{at},\ N=cw$。因 $d\le 2\Delta\le0.001$，
$$
 N^2-Q^2=\Delta+(d^2-d+h^2)/2\ge2\Delta^2 .
$$
在 (5) 中取 $r=\sqrt{a/t}$。对 $V$ 的两列压缩，并以 $d_j\le t$ 估计尾部，有
$$
 N I_2\preceq\Lambda\preceq Q I_2+\sqrt{a/t}\,(b-t)D_2 .
$$
此处 $t\ge0.249$，$a\ge0.468$，故 $Q/(N+Q)>0.48$。于是
$$
 \ell\ge\frac{(N-Q)Q}{2\Delta}\ge0.48\Delta>0.22z.
$$
但 (8) 给出 $\ell\le8h\le168z^2$，矛盾。

## 6. 其余参数的整数证书

由 $a\ge c/2$ 和 $w\ge1-1/(2c)$，只须处理
$$
 0\le h\le0.147,\qquad 0.001\le z\le0.25,\qquad 0\le d\le0.208.
$$
[检验程序](sharp-two-check.py)使用单位 $1/U$，$U=10^{10}$，仅用 Python 整数和整数平方根。以小写字母记录下端点，大写字母记录上端点。以下依次是返回 1 至 5 的筛选规则。

1. 检验 (13) 及 $p^2\ge M^2$。由 $p^2=1/8-h^2/2+az$ 得上界，再向上开方。用 $C=\lfloor U/\sqrt2\rfloor$，取 $C/U\le c\le(C+1)/U$。
2. 在 (12) 中，左侧向下，右侧向上。对 $p-M$ 取上界并与零取大，保证乘法使用非负端点。
3. 用 $f=[c(1/2-h+2z)-p]_+$ 的下界检验 (9) 第一项。
4. 先省略 (10) 左侧第二项，右侧用 $a^2+b^2+t^2=3/8-h/2+3h^2/2+2z^2$ 取上界。
5. 对 $h/(1/2+h)$ 取上界并向上开方，得 $u$ 的下界。因 $c+a-1>0$，以 $a$ 的下端点对 (10) 左侧第二项向下取整并加回。

各筛选均只在必要条件的反向不等式严格时排除。其余盒子按最长边在整点二分，两个闭子盒覆盖父盒。命令 `python3 -B sharp-two-check.py` 的[输出](sharp-two-check.txt)给出 18,893 个盒子，共 9,447 个叶盒，全部排除。

## 7. 取等方向与绝对可分性

由上面的排除，只剩 $a=1/2,\ b=t=1/4,\ q=w=1/2$。(7) 给出 $\nu=c$，故 (1) 成立。任何取等见证都是极大者，可应用全部推导。

这时 $D_1=I_2/2$，并且 (7) 的第一行估计在任意后续行基下都取等。确实，(7) 中去掉 $v\ell$ 的论证只需 $d_1=1/2$ 和 $\sum_{j>1}d_j=1/2$。所以每个 $j>1$ 都有 $D_1^{1/2}D_jD_1^{1/2}$ 秩至多一。也就是说，$X_2,\ldots,X_m$ 的任意线性组合均秩至多一。

一族满足这种条件的非零秩一矩阵要么有公共像直线，要么它们的右侧行向量全都成比例。事实上，固定其中一张 $uv^*$，与它相加不增秩迫使每个成员的左因子与 $u$ 共线或右因子与 $v$ 共线。若两类中各有一个只满足一边，二者相加就有秩二。后一种公共右因子情形被 $\sum_{j>1}D_j=I_2/2$ 排除。

因此后续各行都取值于同一条直线。由 $\sum_{j>1}D_j=I_2/2$，可在后续行上酉变换使 $x$ 仅有第二行非零、$y$ 仅有第三行非零（第一行另计），行范数均为 $1/\sqrt2$。由 $H_{12}=H_{13}=0$，这条公共直线垂直于 $x_1,y_1$，且 $D_1=I_2/2$ 已使后两向量正交等长。调整局部基与相位便是 (2)。

用可分锥与块正锥的对偶性和极值原理，(1) 给出 $I+\sqrt2 P$ 在每个全局酉方向均可分。若只有一个负特征值，直接用 $\mu_1\le1/2$ 即可。对 $m,n\ge3$，取 Schmidt 系数 $(1/\sqrt2,1/2,1/2)$ 的纯态部分转置，恰在 (2) 上给出两个 $-1/(2\sqrt2)$。它既说明 (1) 取等，也排除了 $b>\sqrt2$ 时的 APPT。较小 $b$ 由凸性得到。此定理本身只涉及两个等高的上偏差。
