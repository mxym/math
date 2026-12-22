# 两行正算符加一个任意 Schmidt 秩的上偏差

本文研究给定方向的可分性。相对于[三行的构造](smaller-spike.md)，这里允许增加任意多行，要求两行空间对另一个向量的第一边际不变。证明不使用区间检验。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

**定理。** 在任意有限维复双体空间中，设 $A$ 为第一局部因子上的二维子空间，$y$ 是单位向量，$R\succeq0$ 支撑在 $A$ 与第二因子的张量积上。假设
$$
 Ry=0,\qquad H_y=\mathrm{Tr}_B(yy^*)\ \text{保持子空间}\ A .
$$
则对任意 $\alpha\ge0$，
$$
 \boxed{\quad
 \frac{\sqrt{\alpha^2+\|R\|_\infty^2}}2\,I+\alpha yy^*+R
 \quad\text{可分}.\quad} \tag{1}
$$
这里下标 $\infty$ 表示算符范数。特别允许 $R=\beta xx^*$，其中 $x\perp y$ 且 $x$ 的第一局部支撑包含于 $A$。不需要限制 $y$ 的 Schmidt 秩、$R$ 的秩或两个系数的大小次序。若两侧维数至少为三，(1) 中常数在此类方向上精确。一般酉变换可能破坏子空间假设。

## 1. 分组和目标

若 $\alpha=0$，在两行上应用[二行收缩分解](rank-two-row.md#1-行压缩判据)即可，因为 $0\preceq R\preceq\|R\|_\infty I$ 蕴含非对角块范数至多为 $\|R\|_\infty/2$。若 $R=0$，直接用[纯态相位分解](joint-bound.md#1-联合界)，非对角补项系数至多为 $1/2$。故按齐次性设 $\alpha=1$，$s=\|R\|_\infty>0$，$c=\sqrt{1+s^2}/2$。

分别在 $A$ 和 $A^\perp$ 对角化 $H_y$，于是 $y$ 的全部非零行两两正交。将前两行写成 $y_i=\sqrt{b_i}U_i$，$i=1,2$，其余非零行指标组成集合 $T$，行向量为 $\sqrt{p_j} f_j$。这里 $U_i,f_j$ 是第二因子的单位方向，零行涉及的项直接删去。记
$$
 u=b_1\le b_2=v,\qquad b=u+v,\qquad
 p=\sum_{j\in T}p_j=1-b,\qquad d_i=p b_i/c,\qquad
 \Pi=\sum_{j\in T} f_j f_j^* .
$$
有 $d_i\le c$，因为 $pb\le1/4\le c^2$。若 $p=0$，两行上的 $yy^*+R$ 范数至多 $\max(1,s)$，仍由二行收缩分解成立。若 $b=0$，两项位于互补的局部子空间，分别使用本节开头的两个结论。以下设 $pb>0$。

我们先用可分项处理涉及 $T$ 的块，包括它与前两行间的所有交叉项。留给前两行的非对角块是
$$
 L=y_1 y_2^*+R_{12}.
$$
每个 $R_{ii}$ 可作为单独的可分项保留。

## 2. 多行的同时分配

令 $e_k$ 为行基。若给定非负振幅 $a_k$、单位方向 $F_k$ 和正权 $\rho_k$，记 $w=\sum_k a_k e_k\otimes F_k$。则
$$
 ww^*+\sum_{k\ne l}\rho_k a_l^2/\rho_l\,
 |e_k F_l\rangle\langle e_k F_l| \tag{2}
$$
可分。将两个因子分别取为 $\sum\sqrt{\rho_k}\zeta_k e_k$ 和
$\sum(a_k/\sqrt{\rho_k})\bar\zeta_k F_k$，独立三次单位根平均即得。振幅为零的指标可以在这一次构造中删去。

**情形一，$p\le c$。** 取一组联合分布的非负随机量 $z_j$。以概率 $1/2$ 取全体 $z_j=\sqrt{p_j}$。以其余 $1/2$ 概率按 $p_j/p$ 选一个指标 $j$，只让该项取 $p/\sqrt{p_j}$，其余为零。于是
$$
 \mathbb E z_j=\sqrt{p_j},\qquad
 \mathbb E z_j^2=(p_j+p)/2,\qquad
 \mathbb E z_j z_k=\sqrt{p_jp_k}/2\quad(j\ne k).
$$
对 $i=1,2$ 各构造一项 (2)，其向量和权为
$$
 w=e_i\otimes y_i+\sum_{j\in T}z_j e_j\otimes f_j,
 \qquad \rho_i=b_i\sqrt p/c,\qquad \rho_j=z_j .
$$
若 $b_i=0$，只删去该次的 $i$ 行，仍保留其余行的构造。取期望后相加，前两行之间没有交叉项，涉及 $T$ 的所有非对角块正好等于 $yy^*$ 中的相应块。第 $i$ 行的对角块为
$$
 y_i y_i^*+\sum_{j\in T} d_i\sqrt{p_j/p}\,f_j f_j^*
 \preceq y_i y_i^*+d_i\Pi .
$$
第 $j$ 行除去 $p_j f_j f_j^*$ 后的对角块为
$$
 p f_j f_j^*+
 \sum_{k\in T,\ k\ne j}\sqrt{p_jp_k}\,f_k f_k^*+
 c\sqrt{p_j/p}\sum_{i:\,b_i>0}U_iU_i^*\preceq cI .
$$
最后用到了方向正交以及 $p\le c$。

**情形二，$p>c$。** 置 $\sigma=c/(c+p)<1/2$。对 $i=1,2$ 分别取
$$
 w=e_i\otimes y_i/\sqrt\sigma+\sum_{j\in T}\sqrt{\sigma p_j}\,e_j\otimes f_j,
 \qquad \rho_i=b_i\sqrt{p/\sigma}/c,\qquad \rho_j=\sqrt{\sigma p_j}.
$$
再在 $T$ 上补一项，振幅和权都取 $\sqrt{(1-2\sigma)p_j}$。这三项 (2) 复现同一组非对角块。前两行各自的对角块至多为
$$
 y_i y_i^*+d_i(U_iU_i^*+\Pi)\preceq y_i y_i^*+d_i I .
$$
其余各行 $j$ 除去 $p_j f_j f_j^*$ 后仍有上一情形中的后两项，第一项 $p f_j f_j^*$ 消失。因 $\sqrt{p_jp_k}\le p/2\le c$，各行可用 $cI$ 支付。

两种情形的对角差均为半正定，可以单独作为乘积项加回。因此只须证明下列二行矩阵可分，
$$
 \begin{pmatrix}cI-d_1 D&L\\ L^*&cI-d_2 D\end{pmatrix},\qquad
 D=\begin{cases}\Pi,&p\le c,\\ I,&p>c.\end{cases} \tag{3}
$$

## 3. 二行剩余项

若 $s\ge b$，因 $R$ 与前两行的 $y$ 分量支撑正交，$\|L\|_\infty\le s/2$。又
$$
 (c-d_1)(c-d_2)=c^2-pb+p^2uv/c^2\ge s^2/4 .
$$
直接将 (3) 的两个对角块各取出 $(c-d_i)I$，用二行收缩分解即可。若 $s<b$ 且 $p>c$，由[压缩界 (2)](smaller-spike.md#1-一个带修正项的压缩界)，
$$
 \|L\|_\infty^2\le uv+(s/2-u)_+^2\le uv+s^2/4\le(c-d_1)(c-d_2),
$$
末步用 $p>c$。这也可直接应用二行收缩分解。

余下设 $s<b,\ p\le c$，取 $\tau=s/b$。由于
$\|\tau y_A y_A^*+R\|_\infty=s$，其中 $y_A$ 是 $y$ 的两行压缩，故
$$
 \|\tau y_1y_2^*+R_{12}\|_\infty\le s/2 .
$$
如果能选取 $l_i\ge0$，令 $m_i=c-l_i$，满足
$$
 l_1l_2\ge s^2/4,\qquad m_i\ge d_i,\qquad
 m_1m_2\ge(1-\tau)^2 uv , \tag{4}
$$
则以 $l_i I$ 处理上面的非对角块。以 $m_i(I-\Pi)$ 处理余下的 $(1-\tau)y_1y_2^*$，因两方向均垂直于 $\Pi$ 的像，仍可在该正交补上用二行收缩分解。剩余 $(m_i-d_i)\Pi$ 均为正。

若 $d_2\le c-s/2$，取 $l_1=l_2=s/2$。有
$(1-\tau)\sqrt{uv}\le(b-s)/2\le c-s/2$，故 (4) 成立。否则取
$$
 l_2=c-d_2,\qquad l_1=s^2/(4l_2).
$$
这里 $l_2>0$ 由 $c^2-pv>0$ 得到。前面的乘积估计保证 $l_1\le c-d_1$。为验证 (4) 末式，展开
$$
 m_1m_2=d_2\Big(c-\frac{s^2}{4(c-d_2)}\Big)
 =pv\frac{(p-1/2)^2+pu}{c^2-pv}.
$$
因 $c^2-pv<cs/2$，只需证 $p^2\ge(1-\tau)^2cs/2$。

由 $p(1-p)\ge pv>c(c-s/2)$，且
$c(c-s/2)=(1+s^2-s\sqrt{1+s^2})/4$ 随 $s$ 递减，列出足够的有理数比较。右栏使用 $(1-\tau)^2cs/2\le(1-s)^2s\sqrt{1+s^2}/4$，其中 $(1-s)^2s$ 在 $1/3$ 之后递减。

| $s$ 范围 | $p$ 下界 | $(1-\tau)^2cs/2$ 上界 |
|---|---|---|
| $(0,1/2]$ | $11/50$ | $(4/27)(9/8)/4$ |
| $[1/2,2/3]$ | $1/5$ | $(1/8)(5/4)/4$ |
| $[2/3,1]$ | $17/100$ | $(2/27)(3/2)/4$ |

中栏可由各段右端点的 $c(c-s/2)$ 与所列数 $p_0$ 的 $p_0(1-p_0)$ 比较得到。各行中栏平方均大于右栏，(4) 得证，完成可分分解。

## 4. 常数的锐性

取 $a_{ij}=(|ij\rangle-|ji\rangle)/\sqrt2$，$y=a_{12}$，$R=\beta a_{13}a_{13}^*$，$A$ 由第 1、3 行张成。全部假设满足。用 Schmidt 系数为
$(1,\alpha/\sqrt{\alpha^2+\beta^2},\beta/\sqrt{\alpha^2+\beta^2})/\sqrt2$
的对应标准对角纯态投影的部分转置检验 (1)，恰好得到零。因而当 $\alpha^2+\beta^2>0$ 时减小系数会破坏 PPT。
