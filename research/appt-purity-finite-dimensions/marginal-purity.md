# 负部平方和与一个边际的纯度

**后续结果。** [行对的联合估计](half-purity.md)把下文的 $25/61$ 放宽到 $1/2$。

这里给出[一般负部平方和界](triangular.md)的一个局部精化。它对单个块正算符成立，无需极大性或共同边际。证明使用[边际平方根不等式](marginal-roots.md)和二行压缩。本文为书面研究稿，未经独立同行评议或形式化核验，不作优先权主张。

**定理 1。** 取有限维复双体空间上的迹一块正算符 $W$。设 $H$ 是它的任一局部边际。若 $\lambda_{\max}(H)\le25/61$，则
$$
 \boxed{\quad 2\mathrm{Tr}\, W_-^2\le 1-\mathrm{Tr}\,H^2 .\quad} \tag{1}
$$
取等当且仅当 $W$ 是纯态投影的部分转置。任意满足假设、秩不超过另一因子维数的 $H$ 都有取等例子。常数 $25/61$ 是证明中的充分限制，未断言其必要性。

例如，若 $H$ 有 $r$ 个非零本征值 $h_i$，则 (1) 的右端为 $(r-1)/r-\sum_i(h_i-1/r)^2$。当两边际都满足条件时，可以使用纯度较高的一个。

## 1. 一个非对角块的平方范数

令 $H=\mathrm{Tr}_B W$，$K=\mathrm{Tr}_A W$。在第一因子的 $H$ 本征基中分块，记 $P_i=W_{ii}$，于是 $K=\sum P_i$，$h_i=\mathrm{Tr}\,P_i$。下标 $\rm F$ 表示 Frobenius 范数。对 $i\ne j$ 有
$$
 \|W_{ij}\|_{\rm F}^2
 \le\min\{h_i h_j,\ \|P_i\|_{\rm F}\|P_j\|_{\rm F}+\mathrm{Tr}(P_iP_j)\}. \tag{2}
$$
第一项来自[非对角块迹范数界](joint-bound.md#1-联合界)，故可以删去零行列。为证第二项，取 $L=tP_i+P_j/t$，其中 $t>0$。由块正性和算术几何平均不等式，
$$
 2|u^* W_{ij}u|\le u^*Lu .
$$
令 $E=(L+\epsilon I)^{-1/2} W_{ij}(L+\epsilon I)^{-1/2}$，$\epsilon>0$。其 Hermitian 实部和虚部的算符范数均不超过 $1/2$，所以 $EE^*+E^*E\preceq I$。在 $L+\epsilon I$ 的本征基中，令本征值为 $l_a$，则
$$
 \|W_{ij}\|_{\rm F}^2=\sum_{a,b}l_a l_b |E_{ab}|^2
 \le \tfrac12\sum_{a,b}(l_a^2+l_b^2)|E_{ab}|^2
 \le \tfrac12\mathrm{Tr}(L+\epsilon I)^2 .
$$
令 $\epsilon\downarrow0$，再取 $t^2=\|P_j\|_{\rm F}/\|P_i\|_{\rm F}$ 即得。

## 2. 平方根的重叠项

**引理 2。** 设 $A,B\succeq0$，$\mathrm{Tr}\,A=1$，$s=\|A\|_{\rm F}$，$\mathrm{Tr}\,B=d>0$。记
$$
 F=\mathrm{Tr}(A\sqrt{A+B}),\qquad o=\mathrm{Tr}(AB).
$$
有
$$
 F\ge s^{3/2}
       +\frac{\sqrt s+2\sqrt d}{2(\sqrt s+\sqrt d)^2}\,o . \tag{3}
$$
更一般地，右侧的 $d$ 可换成 $\|B\|_\infty$。

证明。由 Schatten 范数的单调性，$\mathrm{Tr}\,A^{3/2}\ge s^{3/2}$。用标量平方根的积分表示并按谱演算，
$$
 \sqrt{A+B}-\sqrt A
 =\frac1\pi\int_0^\infty t^{1/2}
 [(A+tI)^{-1}-(A+B+tI)^{-1}]\,dt .
$$
括号内的差等于
$$
 (A+tI)^{-1} B^{1/2}
 (I+B^{1/2}(A+tI)^{-1}B^{1/2})^{-1}
 B^{1/2}(A+tI)^{-1}.
$$
中间的逆矩阵不小于 $tI/(t+d)$。先乘 $A$ 取迹，再使用 $(A+tI)^{-2}\succeq(s+t)^{-2}I$ 以及 $A$ 与此逆矩阵平方可交换，故所得积分至少为
$$
 \frac o\pi \int_0^\infty\frac{t^{3/2}}{(t+d)(t+s)^2}\,dt
 =o\frac{\sqrt s+2\sqrt d}{2(\sqrt s+\sqrt d)^2}.
$$
末式可取 $t=u^2$ 后作部分分式分解，重根时由连续性得到。整个证明只需 $B\preceq dI$。

## 3. 每一行的估计

对固定的非零行 $i$，在引理 2 中取
$$
 h=h_i,\qquad A=P_i/h,\qquad B=(K-P_i)/h,\qquad d=(1-h)/h .
$$
将 (2) 的两个界分别按 $j\ne i$ 求和，使用 $\|P_j\|_{\rm F}\le h_j$，得到
$$
 h-\sum_j\|W_{ij}\|_{\rm F}^2
 \ge h^2\big[1-s^2+(d(1-s)-o)_+\big]. \tag{4}
$$
另一方面，所需的行上界为
$$
 2(1-F)\le1-s^2+(d(1-s)-o)_+ . \tag{5}
$$
令 $x=\sqrt s,\ w=\sqrt d,\ c=(x+2w)/(x+w)^2$。由 (3)，(5) 只需
$$
 1+s^2-2s^{3/2}\le c o+(d(1-s)-o)_+ .
$$
右端对 $o\ge0$ 的最小值是 $\min(1,c)d(1-s)$。左端等于
$$
 (1-s)\left(1+\frac{x^2(1-x)}{1+x}\right)\le (1-s)(3-x)/2 .
$$
这里 $0\le x\le1$。括号本身不超过 $1+1/4$，因为 $x^2(1-x)/(1+x)\le x(1-x)$。当 $h\le25/61$ 时 $w\ge6/5$，故 $d\ge36/25>1+1/4$。还需 $cd\ge(3-x)/2$。函数
$$
 w^2(x+2w)/(x+w)^2
$$
随 $w>0$ 递增，对 $x\ge0$ 递减且凸。在 $w=6/5,\ x=1$ 处其值为 $612/605>1$，关于 $x$ 的导数为 $-828/1331<-1/2$。使用此处切线即可。至此 (5) 得证。

## 4. 合并

令 $D=\sqrt H\otimes\sqrt K$，$z=\mathrm{Tr}\,W^2$。第 $i$ 行对 $\mathrm{Tr}(WD)$ 的贡献恰为 $h_i^2 F$。由 (4)、(5) 逐行相加，
$$
 1-z\ge2\,[\mathrm{Tr}\,H^2-\mathrm{Tr}(WD)] . \tag{6}
$$
由[边际平方根稿式 (1)](marginal-roots.md#1-两个不同方向的结论)中的 $W+D\succeq0$，
$$
 2\mathrm{Tr}\,W_-^2
 \le\mathrm{Tr}(D|W|)-\mathrm{Tr}(DW)
 \le \sqrt z-\mathrm{Tr}(DW)
 \le (1+z)/2-\mathrm{Tr}(DW)
 \le 1-\mathrm{Tr}\,H^2 .
$$
等号要求 $z=1$。由[平方范数取等分类](marginal-roots.md#5-最后一项取等的刚性)，只可能为纯态投影或其部分转置。因 (1) 右端严格为正，排除前者。任给所述 $H$，用它的非零本征值平方根作 Schmidt 系数，在另一因子部分转置，负幅度平方和正好为 $\sum_{i<j}h_i h_j$。
