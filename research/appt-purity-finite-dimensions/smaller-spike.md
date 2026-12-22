# 两个上偏差中任意一项具有 Schmidt 秩至多二时

设 $x,y$ 是 $\mathbb C^3\otimes\mathbb C^n$ 中的正交单位向量，$n\ge3$。本文把[三行分块构造](rank-two-row.md)的秩条件从较高一项放宽到任意一项。证明使用一个三变量整系数多项式检验，未经独立评审或形式化核验。

**定理。** 假设 $x$ 的 Schmidt 秩至多为二。给定 $\alpha,\beta\ge0$，有
$$
 \boxed{\quad\frac{\sqrt{\alpha^2+\beta^2}}2 I+\alpha yy^*+\beta xx^*
 \quad\text{可分}.\quad} \tag{1}
$$
不要求 $\beta\ge\alpha$。若两向量在更大系统中共用维数至多三的局部支撑，结论同样适用，只需在支撑外加上可分的单位阵直和。

式 (1) 中的单位阵系数是给定谱在所有全局酉方向下都 PPT 的最小系数，见[反序配对](two-spikes.md#4-可分谱及尚未覆盖的范围)。本定理只对满足秩条件的方向证明可分性。特别地，若迹一块正算符 $W$ 的两个最负本征值为 $-\mu_1,-\mu_2$，并且其中任意一个能选取 Schmidt 秩至多二的本征向量，就有 $\mu_1^2+\mu_2^2\le1/4$。取相应正交本征向量，以对应负幅度作为 $\alpha,\beta$，将 (1) 与 $W$ 配对即得。

## 1. 一个带修正项的压缩界

设 $P$ 为正交投影，$Q=I-P$，$w$ 为单位向量，$b\ge s\ge0$，且
$$
 R=bww^*+Z,\qquad 0\preceq Z\preceq s(I-ww^*),\qquad
 e=\min(\|Pw\|^2,\|Qw\|^2).
$$
则
$$
 \|PRQ\|_\infty^2\le b^2 e(1-e)+(s/2-be)_+^2. \tag{2}
$$
这里 $a_+=\max(a,0)$。对每个 $k\ge0$，还得到
$$
 \|PRQ\|_\infty^2-k b^2 e(1-e)
 \le \tfrac14\max\{s^2,(1-k)b^2\}. \tag{3}
$$
单独使用 (3) 时允许 $s\ge b$，因为此时 $0\preceq R\preceq sI$ 给出 $\|PRQ\|_\infty\le s/2$。

证明。交换 $P,Q$ 使 $\|Pw\|^2=e$。在 $s=0$ 时直接代入即可。设 $u',v'$ 分别是两子空间中的单位向量，$h=|(u')^*w|,\ j=|(v')^*w|$。从 $Z$ 中减去 $s(I-ww^*)/2$，差在 $w^\perp$ 上的算符范数至多为 $s/2$，故
$$
 |(u')^*Rv'|\le (b-s/2)hj+\tfrac{s}{2}\sqrt{(1-h^2)(1-j^2)},
 \qquad h^2\le e,\quad j^2\le 1-e .
$$

若 $e\le s/(2b)$，对 $(j,\sqrt{1-j^2})$ 用 Cauchy–Schwarz，右侧的平方至多为 $s^2/4+b(b-s)e$。若 $e\ge s/(2b)$，右侧至多为 $b\sqrt{e(1-e)}$。为看清后者，对两个乘积各用加权算术几何平均，取在 $h=\sqrt e,\ j=\sqrt{1-e}$ 处相等的权重。所得关于 $h^2,j^2$ 的仿射上界的系数分别为
$$
 \frac{b(1-e)-s/2}{2\sqrt{e(1-e)}},\qquad
 \frac{be-s/2}{2\sqrt{e(1-e)}} .
$$
它们均非负，故可在两个上端点取值。这证明了 (2)。

从这两段平方上界中减去 $k b^2 e(1-e)$。第二段变成 $(1-k)b^2e(1-e)$，满足 (3)。第一段是 $e$ 的凸函数，在 $e=0$ 处等于 $s^2/4$，在另一端点与第二段相接，故也满足 (3)。证毕。

## 2. 先缩小参数范围

单独一项已有[纯态的相位构造](joint-bound.md#1-联合界)，下设 $\alpha,\beta>0$。除以 $\alpha$ 后令
$$
 s=\beta/\alpha,\qquad \delta=s/2,\qquad c=\sqrt{1/4+\delta^2},
 \qquad T=yy^*+sxx^*.
$$
取第一行使 $x_1=0$。置 $p=\|y_1\|^2,\ b=1-p$。若 $p=0$，后两行间的非对角块范数至多为 $\max(1,s)/2\le c$，由[两行收缩算符的可分分解](rank-two-row.md#1-行压缩判据)可知 $cI+T$ 可分。该分解说明，当 $a_2,a_3\ge0$ 且 $\|D\|_\infty^2\le a_2 a_3$ 时，以下矩阵可分，
$$
 \begin{pmatrix} a_2 I&D\\D^*&a_3 I\end{pmatrix}. \tag{4}
$$

当 $p>0$，记 $f=y_1/\sqrt p,\ E=ff^*$。按[三行分块引理](rank-two-row.md#1-行压缩判据)选取余下两行的基，使 $(I-E)y_2,(I-E)y_3$ 正交。令
$$
 u=\|y_2\|^2,\quad v=\|y_3\|^2,\quad u\le v,\quad u+v=b.
$$
该引理中分离出的向量正是 $y$。令 $L=\|T_{23}\|_\infty$，引理给出的充分条件为
$$
 c^2\ge\max(pu,pv),\qquad c^2\ge p b+L^2-\frac{p^2 u v}{c^2}. \tag{5}
$$
第二式等价于 $(c-pu/c)(c-pv/c)\ge L^2$。第一式因 $p b\le1/4$ 满足。若 $u=0$，则 $L\le s/2$，第二式也满足。

当 $u>0$，把 $y$ 的后两行归一化为 $w$，它与 $x$ 正交。后两行上的压缩为 $bww^*+sxx^*$，所以可在 (3) 中取 $k=p^2/c^2$，得到
$$
 L^2-\frac{p^2 u v}{c^2}
 \le \tfrac14\max\{s^2,(1-p^2/c^2)b^2\}.
$$
因 $p b+s^2/4\le c^2$，只需 $c^2\ge p b+(1-p^2/c^2)b^2/4$。利用 $c-p b/(2c)>0$，这等价于 $2c^2\ge b(c+p)$。

**以下设**
$$
 b(c+p)\ge2c^2,\qquad 0<p<1/2,\qquad 0<\delta<2/9. \tag{6}
$$
后两条范围由第一条推出。事实上 $(1-p)(c+p)$ 在 $p\ge1/2$ 上递减，在 $p=1/2$ 时严格小于 $2c^2$，因 $c>1/2$。又因 $(1-p)(c+p)\le(1+c)^2/4$，有 $c\le1/(2\sqrt2-1)$，代入 $c^2=1/4+\delta^2$ 得到上述 $\delta$ 范围。特别地 $p<c$ 且 $s<b$。

## 3. 在每行只扣除一个方向

置 $b_2=u,\ b_3=v,\ d_i=p b_i/c$。取 $g_2,g_3$ 两个正交单位向量，均垂直 $f$，使得 $y_i\in U_i=\mathrm{span}(f,g_i)$。令 $G_i=g_i g_i^*$，$N_i$ 是 $U_i$ 中与 $y_i$ 正交的一维投影。设 $q=(c+p)/2$，考察第 1 行和第 $i$ 行上的
$$
 B_i=\begin{pmatrix}
 qE+cG_i &\sqrt p\, f y_i^*\\
 \sqrt p\, y_i f^*& y_i y_i^*+d_i N_i
 \end{pmatrix}. \tag{7}
$$
与原分块相比，下方对角块中的 $d_i I$ 换成了 $d_i N_i$。

每个 $B_i$ 都可分。它仅支撑在两比特空间内，且 $q\ge p$ 给出半正定性。记 $r_i=|f^*y_i|^2/b_i$。在第一因子转置后以两个对角块的逆平方根作合同，非对角块的范数平方为
$$
 p b_i\left(\frac{r_i}{q}+\frac{1-r_i}{c}\right)
          \left(\frac{r_i}{b_i}+\frac{1-r_i}{d_i}\right)
 =
 \left(1+\frac{c-p}{c+p}r_i\right)
 \left(1-\frac{c-p}c r_i\right)\le1.
$$
故 PPT，使用[两比特与 $2\times3$ 的 PPT 充分性](https://arxiv.org/abs/quant-ph/9605038)。

从 $cI+T$ 减去这两个矩阵后，第一行剩下 $c(I-E-G_2-G_3)\succeq0$，且与另外两行的交叉块为零。后两行的 $s x_i x_i^*$ 作为可分对角项另放。需要处理的矩阵只剩
$$
 \begin{pmatrix}
 cI-d_2N_2& y_2 y_3^*+s x_2 x_3^*\\
 y_3 y_2^*+s x_3 x_2^*& cI-d_3N_3
 \end{pmatrix}. \tag{8}
$$

## 4. 把剩余的检验限制到三个方向

给出 (8) 可分的一组充分条件。取 $s/b\le t<1$ 及 $0\le l_i<c$，令 $m_i=c-l_i$。所需条件为
$$
\begin{aligned}
 l_2l_3&\ge uv t^2+(\delta-ut)_+^2,\\
 m_2 v &\ge m_3 u,\qquad
 m_2(m_3-d_3)\ge(1-t)^2uv,\qquad d_2/m_2\le8/9.
\end{aligned} \tag{9}
$$

首先取非对角块 $D=t y_2 y_3^*+s x_2 x_3^*$，在 (2) 中将 $b$ 换成 $tb$。因为 $tb\ge s$，该界适用，得到 $\|D\|_\infty^2\le l_2l_3$。用 (4) 将这一部分连同 $l_i I$ 分离。

余下的对角块为 $A_i=m_i I-d_iN_i$。因 $m_2v\ge m_3u$，有 $d_2/m_2\le d_3/m_3<1$，故两块均正定。余下非对角块为 $(1-t)y_2y_3^*$。在 $\mathrm{span}(f,g_2,g_3)$ 的正交补上只剩对角项，故只需在一个 $2\times3$ 系统中检验正性和 PPT。对角块逆平方根合同下，原非对角块范数平方为 $(1-t)^2uv/(m_2m_3)\le1$，因为 $N_i y_i=0$。

转置后，设
$$
 a_i=\frac{d_i}{m_i-d_i},\qquad
 U=\sqrt{(1-r_2)r_3},\quad V=\sqrt{(1-r_3)r_2}.
$$
有 $U+V\le1$，这是 Cauchy–Schwarz。由 $g_2\perp g_3$，$y_3^*N_2 y_3=vU^2,\ y_2^*N_3 y_2=uV^2$。故所需的第二个范数平方为
$$
 (1-t)^2(y_3^*A_2^{-1}y_3)(y_2^*A_3^{-1}y_2)
 =\frac{(1-t)^2uv}{m_2m_3}(1+a_2U^2)(1+a_3V^2).
$$
现在 $0\le a_2\le a_3$ 且 $a_2\le8$，所以
$$
 (1+a_2U^2)(1+a_3V^2)\le 1+a_3(U^2+V^2+8U^2V^2)\le1+a_3.
$$
最后一步用 $4UV\le1$。这给出的范数平方至多为 $(1-t)^2uv/[m_2(m_3-d_3)]\le1$。于是 (9) 确实足够。

## 5. 选取三个系数

置 $g=v-u\ge0$。以下始终沿用 (6)。

### 5.1. 当 $g\ge2\delta$

取
$$
 t=\frac{\delta}{u+\delta},\quad l_2=ct,\quad
 l_3=\frac{uvt^2+(\delta-ut)^2}{ct}=\frac{t(uv+\delta^2)}c.
$$
有 $s/b\le t<1$，因为 $b\ge2(u+\delta)$。又 $c^2-pv-uv=(v-1/2)^2+\delta^2$，故
$$
 m_2(m_3-d_3)-(1-t)^2uv
 =(1-t)\big[(v-1/2)^2+(1-t)\delta^2\big]\ge0.
$$
这也保证 $m_3>0$。有 $v\ge u+\delta$，所以 $m_2v=cuv/(u+\delta)\ge cu\ge m_3u$。最后
$$
 \frac{d_2}{m_2}=\frac{p(u+\delta)}{c^2}
 \le\frac{p(1-p)}{2c^2}\le1/2.
$$
满足 (9)。

### 5.2. 当 $0\le g\le2\delta$

取
$$
 t=\frac{2\delta}{b},\qquad l_2=\delta(1+g),\qquad l_3=\frac{\delta}{1+g}.
$$
有 $t<1,\ 0<l_i<c$，且 $uvt^2+(\delta-ut)^2=\delta^2=l_2l_3$。由于
$$
 (1+g)v-\frac{u}{1+g}=g\left(1+v+\frac{u}{1+g}\right)\le2g,
$$
可得 $m_2v-m_3u\ge(c-2\delta)g\ge0$。由 $u=(b-g)/2$ 和 $c-\delta\ge b\delta$ 得
$$
 \frac{d_2}{m_2}
 =\frac{p(b-g)}{2c(c-\delta-\delta g)}
 \le \frac{pb}{2c(c-\delta)}\le\frac{c+\delta}{2c}\le\frac{13}{18}<8/9.
$$

剩下一个标量检验。下节证明在本段范围内至少有以下一式成立，
$$
\begin{aligned}
 2c^2&> b(c+p),\\
 F&=\big(c-\delta(1+g)\big)\left(c-\frac{\delta}{1+g}-\frac{pv}c\right)
      -uv\left(1-\frac{2\delta}b\right)^2>0.
\end{aligned} \tag{10}
$$
第一式已由 (6) 排除，故 (9) 的最后一个待证不等式也成立。

## 6. 三变量整数证书

令 $z=\delta/(c+1/2)$，则
$$
 c=\frac{1+z^2}{2(1-z^2)},\qquad \delta=\frac{z}{1-z^2}.
$$
有 $0\le 2p\le1,\ 0\le9z/2\le1$。取 $P=2p,\ Z=9z,\ g=2\delta l$。用 $(x,y,l)\in[0,1]^3$ 覆盖两个区域，
$$
 (P,Z)=(x,2xy)\qquad\text{或}\qquad(P,Z)=(xy,2x).
$$
因 (6) 不需要原点，取 $x=\max(P,Z/2)$。写
$$
 B=2-P,\quad C=81+Z^2,\quad D=2(81-Z^2),\quad
 J=18Z,\quad G=2Jl,\quad Q=D+G .
$$
这使 $b=B/2,\ c=C/D,\ \delta=J/D,\ g=G/D$。将 (10) 的两个左端减右端分别乘 $4D^2$ 与 $64b^2 C D^4 Q$，得到
$$
\begin{aligned}
 A&=8C^2-DB(2C+PD),\\
 H&=2B^2D(CD-JQ)\big[8C(CQ-JD)-PDQ(BD+2G)\big]\\
 &\qquad-CQ(BD-2G)(BD+2G)(BD-4J)^2.
\end{aligned}
$$
两个乘数都为正。[检验程序](smaller-spike-check.py)展开两个多项式，检查 $H$ 可提出 $x^2$，再验证每个子盒上 $A$ 或 $H/x^2$ 的 Bernstein 系数全为正。$H/x^2$ 作为多项式在 $x=0$ 也有定义，在本文所需的 $x>0$ 上，其正性等价于 $H>0$。

具体地，单变量次数 $d$ 时，幂基系数 $a_j$ 给出的第 $i$ 个 Bernstein 系数为 $\sum_{j\le i}\binom ij a_j/\binom dj$，由二项式展开可见。对三轴依次使用该式，乘上公分母后保留整数。Bernstein 基函数在单位立方体内非负且和为 1，故全部系数为正时检验通过。若两者均未通过，沿一轴在中点二分，轮换三轴。子盒系数由 de Casteljau 相邻平均得到，每一行的两个子列均整体乘 $2^d$，无浮点取整。

复算命令为 `python3 -B smaller-spike-check.py`。两个区域各有 25、21 个叶盒，最大二分深度均为 13，详见[输出](smaller-spike-check.txt)。这证明 (10)，完成 (1) 的证明。

**严格性。** 在 $\alpha,\beta>0$ 且 $u>0$ 时，以上构造还允许把 $c$ 略微减小。第 2 节若 $2c^2>b(c+p)$，则 (5) 严格，因为 $s^2/4+p b\le c^2$ 只可能在 $p=1/2$ 取等。此时 $p^2uv/c^2>0$，需要另查 (3) 取等的可能。这里 $b=1/2$。若 $s\ge b$，则 $L\le s/2$ 已给出严格性。若 $s<b$，则在 (3) 第一段的凸函数上，零端点才可能取等，另一端点因 $2c^2>b(c+p)$ 严格小于所需上界，故 $u>0$ 也严格。

在 (6) 的范围内，固定 $t,l_i$ 只把 (7) 至 (9) 中的 $c$ 略微减小。(9) 第一式与 $c$ 无关。第 5.1 节的平方差估计因 $\delta>0,\ t<1$ 有严格余量，第 5.2 节的 $F>0$ 由证书给出。两处 $d_2/m_2<8/9$。当 $g>0$ 时 $m_2v>m_3u$，若 $g=0$ 则 $l_2=l_3$，降低 $c$ 后仍取等。因 $c>p$，这些改动不影响 (7) 的证明。于是只有 $p=1/2,\ u=0,\ L=s/2$ 可能在可分锥边界。取等时的局部形状及其推论见[双上偏差稳定性](upper-stability.md)。
