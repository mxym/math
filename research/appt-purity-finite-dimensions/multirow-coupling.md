# 两个指定行与多行余部的可分分解

本文用[两比特系统的 PPT 充分性定理](https://arxiv.org/abs/quant-ph/9605038)证明一个辅助分解，再将它用于[两个上偏差的显式范围](upper-end.md)。这里无需两个指定行张成的空间对任一边际不变。本文是书面研究稿，未经独立评审或形式化验证，不作优先权主张。

## 1. 结论与定标

第一因子分成二维空间 $A$ 和其正交补 $B$。在 $A$ 内取基 $e_1,e_2$。第二因子的维数至少为二，取其中两个正交单位向量 $u_1,u_2$，写 $U_i=u_i u_i^*$。记
$$
 u=e_1\otimes u_1+e_2\otimes u_2,\qquad
 z\in B\otimes\mathbb C^n,\qquad \|z\|=1 .
$$
所有分块均按第一因子分，$I_B$ 单独出现在对角块时表示 $B\otimes\mathbb C^n$ 上的单位阵。可分性均指原来两个局部因子之间的可分性。

**引理 1。** 若 $\lambda\ge 7/4$，则下式可分，
$$
 \begin{pmatrix}
  \mathrm{diag}(U_1+\lambda^{-1} I,U_2+\lambda^{-1} I) & u z^*\\
  z u^* & \lambda I_B+zz^*
 \end{pmatrix}. \tag{1}
$$

因此，给定任意单位向量 $y=y_A+y_B$，记 $k=\|y_B\|^2>0$。在 $A$ 中对角化 $y_A$ 的第一边际，写 $y_A=\sum_i \sqrt{b_i}\,e_i\otimes u_i$，其中 $b_1+b_2=1-k$。零行可补选正交方向。令 $E_i=e_i e_i^*$。则每个 $c\ge 7k/4$ 都使下式可分，
$$
 yy^*-\sum_{i\ne j\le 2}(E_i\otimes I) yy^*(E_j\otimes I)
 +\frac{k}{c}\sum_{i=1,2} b_i E_i\otimes I+c I_B . \tag{2}
$$
将 (1) 的 $z$ 取成 $y_B/\sqrt k$，$\lambda=c/k$，在第一因子以 $\mathrm{diag}(\sqrt{b_1},\sqrt{b_2},\sqrt k\, I|_B)$ 作合同即得。(2) 的特点是恰好删去两个指定行之间的交叉项，余部内部的全部交叉项仍保留。

## 2. 分出余行内部的项

设 $z=\sum_j\sqrt{p_j}\,h_j\otimes f_j$ 是 Schmidt 分解，$\sum_j p_j=1$，$p_j>0$。两侧分别正交归一，记 $H_j=h_j h_j^*$，$F_j=f_j f_j^*$。只须在这些余行上工作，其余行单独加回正乘积项。先分出可分矩阵
$$
 zz^*+\sum_j H_j\otimes\sum_{s\ne j}p_s F_s . \tag{3}
$$
确实，取独立均匀三次单位根 $\zeta_j$，将
$(\sum_j\zeta_j h_j)\otimes(\sum_s\sqrt{p_s}\bar\zeta_s f_s)$
的投影式外积平均就得到 (3)。特别地，每个余行 $h_j$ 的方向 $f_j$ 上都还保留完整的系数 $\lambda$。

余行中剩下的块只有 $\lambda I-\sum_{s\ne j}p_s F_s$。只须证明 $\lambda=l=7/4$ 时这个剩余矩阵可分。事实上在 $A$ 乘 $\sqrt{l/\lambda}$、在 $B$ 乘 $\sqrt{\lambda/l}$ 作局部合同，跨组的块不变，在 $A$ 上还可逐行补回 $(1-l/\lambda)U_i$，在余行上补回 $(\lambda/l-1)\sum_{s\ne j}p_s F_s$。

接下来对每个 $i\in\{1,2\}$ 和每个 $j$ 构造可分矩阵
$$
 \begin{pmatrix} D_{ij}&\sqrt{p_j}u_i f_j^*\\
 \sqrt{p_j} f_j u_i^*&C_{ij}\end{pmatrix}
 \quad\text{作用在两行 }e_i,h_j . \tag{4}
$$
要求 $\sum_j D_{ij}\preceq U_i+I/l$ 且 $\sum_i C_{ij}\preceq lI-\sum_{s\ne j}p_s F_s$。这样相加后差额可逐行补齐。各块都约化到 $\mathrm{span}\{u_i,f_j\}$ 和正交补，正交补只有对角乘积项。因此只需验证原矩阵及第一因子转置后的半正定性。若 $D=D_{ij}$ 正定，两条 Schur 补条件分别为
$$
 C_{ij}\succeq p_j\langle u_i,D^{-1}u_i\rangle F_j,\qquad
 C_{ij}\succeq p_j\langle f_j,D^{-1}f_j\rangle U_i. \tag{5}
$$

固定 $j$，缩写 $p=p_j,F=F_j$，置 $L=l-1+p$。给定 $Q>0$ 和实数 $R$，取
$$
 C_{ij}=QF+L(I-R F)U_i(I-R F).
$$
若 $2Q+L(1-R)^2\le l$，由 $U_1+U_2\preceq I$ 有
$$
 \sum_i C_{ij}\preceq l F+L(I-F)
 \preceq l I-\sum_{s\ne j}p_s F_s .
$$
还可从 $u_i=(I-R F)u_i+R F u_i$ 用 Cauchy–Schwarz 得到
$$
 C_{ij}\succeq QF,\qquad
 C_{ij}\succeq\left(\frac1L+\frac{R^2 r}{Q}\right)^{-1}U_i,
 \qquad r=|f_j^*u_i|^2 . \tag{6}
$$

## 3. 按最大 Schmidt 权重分配

以下 $l=7/4$。记 $h=\max(1/2,\max_j p_j)$。若 $h>1/2$，把唯一最大的项标为第一项。给每一行指定一个数 $x_j$，
$$
 x_j=\begin{cases}
 h & h>1/2,\ j=1,\\
 1-h & h>1/2,\ j>1,\\
 1/2 & h=1/2 .
 \end{cases}
$$
于是 $0<p_j\le x_j\le1$，$p_s\le 1-x_j$ 对每个 $s\ne j$ 成立。第 2 节的 $L$ 可以改为 $l-1+x_j$。还有
$$
 x_j(1-x_j)=h(1-h),\qquad
 \sum_j p_j x_j^2=h^3+(1-h)^3=1-3h(1-h).
$$
这两个等式使下面的两项分配可以同时用满对角块。

对给定的 $i,j$ 缩写 $x=x_j,\ p=p_j,\ F=F_j,\ U=U_i,\ r=|f_j^*u_i|^2$，设
$$
 \begin{aligned}
 v&=1/3,\quad d=3h(1-h)/l,\quad c=3(1-x)/l,\quad b=x^2/l,\quad
 a=1+1/l-d(1-v)^2,\\
 L&=l-1+x,\qquad Q=1/a,\qquad Z=l-2Q,\qquad R=L/(L+4Z).
 \end{aligned}
$$
有 $a\ge29/21$，故 $Z>0$。取
$$
 D_{ij}=p[aU+b(I-U)]+d(I-vU)F(I-vU),\qquad
 C_{ij}=QF+L(I-RF)U(I-RF) .
$$
由于 $\sum_j F_j\preceq I$，前述两个等式给出
$$
 \sum_j D_{ij}\preceq aU+(1/l-d)(I-U)+d(I-vU)^2=U+I/l.
$$
而
$$
 L(1-R)^2=\frac{16LZ^2}{(L+4Z)^2}\le Z
$$
由 $(L-4Z)^2\ge0$ 得到。故 (6) 前的合计上界成立，且由 $D_{ij}\succeq p[aU+b(I-U)]$ 知 (5) 的第一条成立。

## 4. 转置后的估计

因为 $d=xc\ge pc$，有 $D_{ij}\succeq p G$，其中
$$
 G=aU+b(I-U)+c(I-vU)F(I-vU).
$$
在含 $u_i,f_j$ 的二维空间内，选第一向量为 $u_i$，第二向量沿 $f_j$ 的正交分量，若为零则任取。直接求逆得到
$$
 \langle f_j,G^{-1}f_j\rangle=
 \frac{br+a(1-r)+cv^2r(1-r)}
 {ab+ca(1-r)+cb(1-v)^2r}.
$$
结合 (6)，只须说明以下标量在 $0\le x,r\le1$ 非负，
$$
 H=ab+ca(1-r)+cb(1-v)^2r-
 [br+a(1-r)+cv^2r(1-r)]\,(1/L+aR^2r). \tag{7}
$$

下面给出一张系数证书。置 $J=64x^3+432x^2-364x+351$，则
$$
 a=(16x^2-16x+33)/21,\qquad R=(4x+3)(16x^2-16x+33)/J .
$$
由 $L+4Z>0$ 知 $J>0$。把 $441(4x+3)J^2 H$ 写成多项式 $G_0(x,r)$，两个次数分别至多为 11 和 3。置
$$
 G_1(X,Y)=(1+X)^{11}(1+Y)^9
 G_0\left(\frac X{1+X},\frac Y{1+Y}\right).
$$
下表列出 $[X^iY^j]G_1$ 在 $0\le j\le9$ 上的最小值，按 $i$ 递增排列，
$$
 \begin{array}{c|rrrrrr}
 i&0&1&2&3&4&5\\\hline
 \min &0&0&81496368&658491120&2219085504&4580472000\\[2pt]
 i&6&7&8&9&10&11\\\hline
 \min &6621636000&7036815648&5621794752&2120101452&277147332&0
 \end{array}
$$
例如，若 $[x^m r^n]G_0=e_{mn}$，则这些系数由
$$
 [X^iY^j]G_1=\sum_{m\le i,n\le j}e_{mn}
 \binom{11-m}{i-m}\binom{9-n}{j-n}
$$
给出，亦可用[标准库脚本](upper-end-check.py)复算。因此 $X,Y\ge0$ 时 $G_1\ge0$，再取连续极限即证 (7)。至此 (5) 的第二条成立，由第 2 节的构造即得引理。

本文没有断言 $7/4$ 最优。对只有一个余行的情形，[两行分块法](rank-two-row.md#1-行压缩判据)允许改用随 $f$ 选择的两条行基，得到不限制 $c>0$ 的另一种分解。

## 5. 最大 Schmidt 权重很大时的改进

**引理 2。** 设 $z$ 的最大 Schmidt 系数平方 $h\ge17/20$。则 (1) 对所有 $\lambda\ge6/5$ 成立，相应的 (2) 只须 $c\ge6k/5$。这里按 $y_A$ 的第一边际选基，和引理 1 一样。

由引理 1，只须证明 $6/5\le\lambda\le7/4$。写 $p_1=h,\ q=1-h$，故 $0\le q\le3/20$。所有数值均为精确有理数。和第 2 节不同，本节先在第一因子上用 $\sqrt\lambda I|_A\oplus\lambda^{-1/2}I|_B$ 作合同。因此目标对角块分别为 $\lambda U_i+I$ 和 $I_B+zz^*/\lambda$，交叉项不变。

设 $\rho=13/20,\ \gamma=13/12,\ \xi=(\sqrt{p_j})_j$。令
$$
 C=\xi\xi^*+\mathrm{diag}(-\rho h,\ q\rho/(1-\rho),\ q\rho/(1-\rho),\ldots).
$$
它半正定。确实，对首项 $(1-\rho)h$ 作 Schur 补，余下
$\rho(q I-\xi'\xi'^*)/(1-\rho)$，其中 $\xi'$ 删去第一项，$\|\xi'\|^2=q$。

对 $r_1=\gamma(1-\rho),\ r_j=1\ (j>1)$，下面的矩阵可分，
$$
 \sum_{j,s} C_{js}(h_j\otimes f_j)(h_s\otimes f_s)^*
 +\sum_j H_j\otimes\sum_{s\ne j}(r_j/r_s) C_{ss} F_s .
$$
把 $C$ 分成若干个 $w w^*$ 之和，对每项将
$(\sum_j\sqrt{r_j}\zeta_j h_j)\otimes(\sum_s w_s\bar\zeta_s f_s/\sqrt{r_s})$
的外积按第 2 节平均即得。

在目标中先扣除此矩阵的 $1/\lambda$ 倍。余行之间的非对角项全部处理完毕。余行 $j$ 上剩余的对角块下界为
$$
 \lambda^{-1}[M_\sigma F_j+L_\sigma(I-F_j)],
 \qquad
 \sigma=\begin{cases}1&j=1,\\ 2&j>1,\end{cases}
$$
其中
$$
 \begin{aligned}
 M_1&=\lambda+\rho h,& L_1&=\lambda-\gamma q,\\
 M_2&=\lambda-q\rho/(1-\rho),& L_2&=\lambda-h/\gamma .
 \end{aligned}
$$
这里用了 $C_{ss}\le q/(1-\rho)\le h/\gamma$ 对 $s>1$ 成立。以上四数都严格为正。

## 6. 集中情形的两行矩阵

对每对 $(i,j)$ 仍用 (4) 的形式，记 $U=U_i,\ F=F_j,\ r=|u_i^*f_j|^2$。本节参数重新定义如下，
$$
 \begin{aligned}
 d&=27/50,\quad v=1/4,\quad A=16/5+(\lambda-6/5)/5,\quad
 a=\lambda+1-d(1-v)^2-q A,\quad b=1-d,\\
 Q_1&=h/a,\quad Q_2=1/A,\quad R_1=61/200+q,\quad R_2=9/25.
 \end{aligned}
$$
均有 $a,b>0$。取
$$
 \begin{aligned}
 D_{ij}&=d(I-vU)F(I-vU)+
 \begin{cases} aU+b(I-U)&j=1,\\ p_j A U&j>1,\end{cases}\\
 C_{ij}&=Q_\sigma F+(L_\sigma/\lambda)(I-R_\sigma F)U(I-R_\sigma F).
 \end{aligned}
$$
由 $\sum_j F_j\preceq I$ 和 $\sum_{j>1}p_j=q$ 得 $\sum_j D_{ij}\preceq\lambda U+I$。和第 2 节一样，$\sum_i C_{ij}$ 所需的上界只要求 $2\lambda Q_\sigma+L_\sigma(1-R_\sigma)^2\le M_\sigma$。每个两行矩阵在转置前半正定，因为 $D_{ij}\succeq(p_j/Q_\sigma)U,\ C_{ij}\succeq Q_\sigma F$。

转置后，$j=1$ 用第 4 节相同的求逆公式，将其中的 $c$ 换成 $d$。对于 $j>1$，即使 $D_{ij}$ 奇异也可用
$f_j=(I-vU)f_j+vU f_j$ 和 Cauchy–Schwarz 得到
$$
 D_{ij}\succeq\left(1/d+v^2r/(p_j A)\right)^{-1} F.
$$
再用 (6)（其中 $L$ 换为 $L_\sigma/\lambda$），$j>1$ 时只须
$$
 (q/d+v^2/A)(\lambda/L_2+A R_2^2)\le1 .
$$
这里用 $p_j\le q$ 和 $r\le1$。总之，只须证明以下四个多项式非负，
$$
 \begin{aligned}
 B_1&=a[M_1-L_1(1-R_1)^2]-2\lambda h,\\
 B_2&=A[M_2-L_2(1-R_2)^2]-2\lambda,\\
 E_2&=AdL_2-(q A+v^2d)(\lambda+L_2 A R_2^2),\\
 E_1&=L_1[ab+da(1-r)+db(1-v)^2r]\\
 &\hspace{10pt}-[br+a(1-r)+dv^2r(1-r)](h\lambda+L_1 a R_1^2 r).
 \end{aligned} \tag{8}
$$

对下表每一行，把对应的多项式代入
$$
 q=\frac3{20}\frac X{1+X},\qquad
 \lambda=\frac65+\frac{11}{20}\frac Y{1+Y},\qquad r=\frac Z{1+Z},
$$
再乘 $(1+X)^i(1+Y)^j(1+Z)^k$。所得次数分别至多为 $i,j,k$。表中最后一列列出每个 $X$ 次数对应的最小系数（遍历所有 $Y,Z$ 次数）乘 $10^7$ 再向下取整。复算只须将第 4 节的二项系数公式多加一维，亦见[程序](upper-end-check.py)。

| 式子 | $(i,j,k)$ | 按 $X$ 次数递增列出 |
|---|---|---|
| $B_1$ | $(4,2,0)$ | 89391, 2243758, 3930748, 1849347, 55416 |
| $B_2$ | $(1,2,0)$ | 10770313, 41185 |
| $E_2$ | $(2,3,0)$ | 4341470, 4744917, 127817 |
| $E_1$ | $(5,3,7)$ | 0, 331843, 1243375, 1739062, 1075375, 53901 |

这些数均非负，故 (8) 在整个参数盒内成立，闭边界仍由连续性得到。把所有两行矩阵相加，补回正的对角差额并撤销局部合同，证明引理 2。
