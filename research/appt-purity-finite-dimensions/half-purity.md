# 负部平方和的边际纯度界达到半数

本篇将[原有单行证明](marginal-purity.md)中的 $25/61$ 放宽为 $1/2$。改进使用两个行块的共同损失，不对块正算符作极值假设。全文为解析研究稿，未经独立同行评议或形式化核验。

**定理 1。** 设 $W$ 为任意有限维双体空间上的迹一块正算符，$H$ 为它的任一局部边际。若 $H$ 的最大本征值不超过 $1/2$，则
$$
 \boxed{\qquad 2\mathrm{Tr}\,W_-^2\le 1-\mathrm{Tr}\,H^2 .\qquad} \tag{1}
$$
取等当且仅当 $W$ 是纯态投影的部分转置。给定这样的边际，若另一局部维数不小于其秩，可以用 $H$ 的非零本征值的平方根作为 Schmidt 系数取等。

较强的结论是，记 $K$ 为另一边际，$D=\sqrt H\otimes\sqrt K$（按需要交换因子），$z=\mathrm{Tr}\,W^2$。则
$$
 1-z\ \ge\ 2\,[\mathrm{Tr}\,H^2-\mathrm{Tr}(WD)] ,\qquad
 2\mathrm{Tr}\,W_-^2\ \le\ 1-\mathrm{Tr}\,H^2-\tfrac12(1-\sqrt z)^2 . \tag{2}
$$
由[平方根矩阵下界](marginal-roots.md#1-两个不同方向的结论)有 $W+D\succeq0$，于是
$$
 2\mathrm{Tr}\,W_-^2\le\mathrm{Tr}(D|W|)-\mathrm{Tr}(DW)
 \le\sqrt z-\mathrm{Tr}(DW).
$$
故 (2) 首式蕴含次式。(1) 的等号迫使 $z=1$，且 (1) 右端严格为正。由[取等分类](marginal-roots.md#5-最后一项取等的刚性)及纯态部分转置的本征值公式即得取等结论。以下只证 (2) 首式。

## 1. 一对行给出的两种损失

在 $H$ 的本征基按行分块，省略本征值为零的行。记
$$
 h_i=H_{ii},\quad P_i=W_{ii}=h_i A_i,\quad
 s_i=\|A_i\|_{\rm F},\quad r_i=\sqrt{1-s_i^2},\quad y_i=\frac{h_i}{1-h_i}.
$$
则 $A_i$ 为迹一正半定算符，$0<y_i\le1$。对 $i\ne j$ 写
$$
 o_{ij}=\mathrm{Tr}(A_i A_j),\qquad
 d_{ij}=1-\|W_{ij}\|_{\rm F}^2/(h_i h_j).
$$
有
$$
 \boxed{\quad d_{ij}\ \ge\
 \max\{0,\ 1-s_i s_j-o_{ij},\ o_{ij}-r_i r_j\}.\quad} \tag{3}
$$
前两项见[单行稿式 (2)](marginal-purity.md#1-一个非对角块的平方范数)。为证第三项，把两行分别除以 $\sqrt{h_i},\sqrt{h_j}$ 作局部合同，令 $C=W_{ij}/\sqrt{h_i h_j}$。因为 $H$ 已对角化，$\mathrm{Tr}\,C=0$。对任意 $t>0$ 及单位复数 $\zeta$，
$$
 Q=t A_i+t^{-1}A_j+\zeta C+\bar\zeta C^*
$$
是迹为 $t+t^{-1}$ 的正半定算符。将 $\mathrm{Tr}\,Q^2\le(t+t^{-1})^2$ 在单位圆上平均，得到
$$
 2\|C\|_{\rm F}^2+2o_{ij}\le 2+t^2r_i^2+t^{-2}r_j^2 .
$$
对 $t$ 取下确界即得 (3)，允许 $r_i r_j=0$。这一项使 $o_{ij}$ 较大时仍能控制 $d_{ij}$。

## 2. 分摊对角块的损失

置
$$
 L(s)=1+s^2-2s^{3/2},\qquad
 c(s)=\frac{\sqrt s+2}{(\sqrt s+1)^2}.
$$
由[单行稿引理 2](marginal-purity.md#2-平方根的重叠项)，
$$
 \begin{aligned}
 F_i&=\mathrm{Tr}\, A_i\sqrt{K/h_i}\\
 &\ge s_i^{3/2}
  +\frac{y_i c(s_i)}2\sum_{j\ne i}\frac{h_j}{h_i}\,o_{ij}.
 \end{aligned} \tag{4}
$$
事实上该引理中的 $d$ 等于 $1/y_i\ge1$。因 $w^2(x+2w)/(x+w)^2$ 关于 $w$ 单调递增，在 $x=\sqrt{s_i},\ w=\sqrt d$ 处用 $w=1$ 的值作下界即可。

现在 $\mathrm{Tr}(WD)=\sum_i h_i^2 F_i$ 且
$$
 1-z=\sum_i h_i^2(1-s_i^2)+2\sum_{i<j} h_i h_j d_{ij}.
$$
由 (4)，要证明 (2) 首式，只须
$$
 \sum_i h_i^2L(s_i)\le
 \sum_{i<j}h_i h_j [2d_{ij}+(y_i c(s_i)+y_j c(s_j))o_{ij}].
$$
左边恰好是 $\sum_{i<j}h_i h_j [y_i L(s_i)+y_j L(s_j)]$。所以对每一对行，只须验证
$$
 y_i L(s_i)+y_j L(s_j)
 \le 2d_{ij}+[y_i c(s_i)+y_j c(s_j)]o_{ij}. \tag{5}
$$

## 3. 四个角点

固定 $s=s_i,\ t=s_j,\ d=d_{ij},\ o=o_{ij}$。式 (5) 对 $y_i,y_j$ 仿射，故只需在 $[0,1]^2$ 的四个角点成立。记
$$
 A=1-st,\qquad B=\sqrt{(1-s^2)(1-t^2)}.
$$
有 $A\ge B$ 及 $d\ge\max(0,A-o,o-B)$，因此对 $c\ge0$ 有
$$
 2d+co\ge
 \begin{cases}
 (1+c/2)A-(1-c/2)B,&0\le c\le2,\\
 2A,&c\ge2.
 \end{cases} \tag{6}
$$
第一行可分别在 $o\le(A+B)/2$ 和 $o\ge(A+B)/2$ 代入 $d\ge A-o$ 和 $d\ge o-B$，第二行直接由 $d+o\ge A$ 得到。

**两项皆零。** 显然。

**恰有一项为一。** 不妨设 $y_i=1$。取 $c=c(s)\le2$，对 (6) 第一行中关于 $t,\sqrt{1-t^2}$ 的部分使用 Cauchy–Schwarz，下界为
$$
 1+c/2-\sqrt{(1-c/2)^2+2cs^2}.
$$
它不小于 $L(s)$。令 $x=\sqrt s$，注意 $L(s)\le1$，故移项后可平方。两边平方的差为
$$
 \frac{1-x}{(1+x)^2}\,P(x),
 \quad P(x)=1-x^2+3x^3-x^4-4x^5+4x^7+x^8-x^9 .
$$
代入 $x=u/(1+u)$，$(1+u)^9 P(x)$ 按升幂的系数为
$$
 1,\ 9,\ 35,\ 80,\ 122,\ 127,\ 83,\ 30,\ 8,\ 2.
$$
故在整个闭区间成立。

**两项皆为一。** 取 $c=c(s)+c(t)$。若 $c\ge2$，由 $L(s)\le1-s^2$、$L(t)\le1-t^2$，两者之和不超过 $2A$。若 $c<2$，由 $B\le A$，(6) 第一行至少为 $cA$。有
$$
 L(s)\le c(s)(1-s^2),\qquad
 c(s)(1-s^2)+c(t)(1-t^2)\le [c(s)+c(t)]\,(1-st).
$$
第一项之差为 $(1-x)(x^4+x^3+1-x)/(1+x)$，第二项之差为 $(s-t)[s c(s)-t c(t)]\ge0$，因为 $x^2 c(x^2)$ 的导数为 $x(x^2+3x+4)/(1+x)^3$。这完成了 (5) 和定理的证明。

本文仍留下最大边际本征值超过 $1/2$ 的一般情形。此时只能有一行的 $y_i$ 超过 1，不能直接使用第 3 节的四个角点。
