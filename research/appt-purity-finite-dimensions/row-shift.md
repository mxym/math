# 在两行之间重新分配对角块

本稿续接[秩一行压缩的 Gram 恒等式](row-gram.md)。下面给出一个只需一个非对角块的算符范数的充分条件。它在 $3\times3$ 适用，允许任意秩的正扰动。证明不需要两个高本征向量正交分解后的任何一个具有低 Schmidt 秩。书面推导，未经独立评审或形式化核验。

## 1. 判据和参数

设 $T\succeq0$ 作用在 $\mathbb C^3\otimes\mathbb C^3$，$\mathrm{Tr}(T^2)=4$，且有一个秩一的行压缩。按[前稿第 3 节](row-gram.md#3-更换后两行基)分解
$$
 T=\begin{pmatrix}\sqrt p f&0\\ y_2&Z_2\\ y_3&Z_3\end{pmatrix}
 \begin{pmatrix}\sqrt p f&0\\ y_2&Z_2\\ y_3&Z_3\end{pmatrix}^*,
 \qquad \|f\|=1,\quad E=ff^*,
$$
并选取后两行使 $y_2^*(I-pE)y_3=0$，$u=\|y_2\|^2\le v=\|y_3\|^2$。以下设 $0<p<1,\ u>0$。其余情形已由前稿的式 (1)、(2) 处理。记
$$
 X=[y_2,\ Z_2],\qquad Y=[y_3,\ Z_3],\qquad C=XY^*,\qquad J=\|C\|_\infty^2 .
$$

**定理。** 令 $\gamma=13/20$。下列任一不等式足以推出 $I+T$ 可分，
$$
 \boxed{\quad J\le 1-p(u+v)+\gamma\,p v(1-p v).\quad} \tag{1}
$$
$$
 (p+v-u)^2\ge 4p v[1-\gamma(1-p v)]. \tag{2}
$$
条件 (2) 只需前一列的三个长度。特别地，当 $u/v\le \gamma(1-p v)$ 时结论成立。这里使用特定的后两行基，与前稿第 1 节的 (2) 所用的基可能不同。

记
$$
 a=pu,\qquad c=pv,\qquad r=u/v,\qquad L=1-c,\qquad z=\sqrt L.
$$
有 $0<a\le c<1$，因为 $p+u+v\le2$ 且 $u>0$。由[前稿式 (1)](row-gram.md#1-提取一行)，
$$
 J\le L-\tfrac14(p+u-v)^2 .
$$
故 (2) 推出 (1)。以下只证 (1)。

## 2. 对角块需要满足什么条件

设 $b_2=u,b_3=v,\ U_i=y_i/\sqrt{b_i}$，$Q=I-pE$。前稿第 3 节中的两个上方对角块
$$
 H_i=pE+\frac{Q U_i U_i^* Q}{1-p|f^*U_i|^2}
$$
满足 $H_2+H_3\preceq I+pE$，且 $H_i\succeq pE,\ H_i\succeq U_iU_i^*$。对于下方对角块 $M_i$，只要
$$
 M_i\succeq y_i y_i^*,\qquad M_i\succeq p b_i E , \tag{3}
$$
便能使支撑在第 $1,i$ 两行、非对角块为 $\sqrt p f y_i^*$ 的矩阵半正定且 PPT。两个方向各扣除一个秩一项即可，见前稿。这里允许 $M_i$ 作用在所有三列上，用 [$2\times3$ 的 PPT 充分性](https://arxiv.org/abs/quant-ph/9605038) 得到可分性。

令 $M_2=XX^*+D_2,\ M_3=YY^*+D_3$。要求 $D_2,D_3\succeq0$，则 (3) 中第一条自动成立。分离剩余第一行后，还需保证
$$
 \begin{pmatrix} I-D_2 & C\\ C^*& I-D_3\end{pmatrix} \tag{4}
$$
半正定且 PPT。若 $J\le 1-a-c$，取 $D_2=aI,\ D_3=cI$ 即可，因为 $J\le (1-a)(1-c)$。下设 $J>1-a-c$。引入
$$
 e=(L-J)/c,\qquad g=r-e .
$$
则 $0\le e<r\le1$，而 (1) 恰给出 $0<g\le\gamma L$。

在第 2 行取
$$
 \delta=\max\{0,\lambda_{\max}(aE-XX^*)\},\qquad D_2=\delta I .
$$
有 $0\le\delta\le a$，且 $M_2$ 满足 (3)。若 $\delta=0$，取 $D_3=cI$，由 $J\le L$ 得证。以下设
$$
 t=\delta/a\in(0,1],\qquad d=r(1-t),\qquad
 \eta=1-g+d=1-rt+e.
$$
注意 $1-\delta-J=c\eta>0$。

第 3 行允许调整一个列向量 $w$，其维数等于 $Y$ 的列数。令
$$
 b=f-Yw,\qquad D_3=\frac{c\,bb^*}{1-c\|w\|^2}.
$$
当分母为正时，$M_3\succeq cE$，因为
$\sqrt c f=Y(\sqrt c w)+\sqrt{1-c\|w\|^2}\cdot\sqrt c\,b/\sqrt{1-c\|w\|^2}$，
而系数的模平方和为 1。

由 Schur 补，(4) 的两项要求归结为 $D_3\preceq I-P/(1-\delta)$，其中 $P=C^*C,CC^*$ 都要取到。由 $0\preceq P\preceq JI$，
$$
 (I-P/(1-\delta))^{-1}\preceq I+P/(c\eta).
$$
所以只需找到同一个 $w$，使
$$
 c(\|b\|^2+\|w\|^2)+\frac1\eta\|A b\|^2\ \le\ 1
 \quad (A=C,\ C^*) . \tag{5}
$$
下面的 $b$ 非零，故 (5) 同时保证了分母为正。

## 3. 选取向量并检验原方向

令 $n_2=\|X\|_\infty^2,\ n_3=\|Y\|_\infty^2$。有
$$
 n_2\le2z,\qquad n_3\le2-c/2,\qquad n_2n_3\le 2-J .
$$
事实上，令 $M=X^*X,\ N=Y^*Y$，则
$$
 4=p^2+2p(u+v)+\mathrm{Tr}(M^2)+\mathrm{Tr}(N^2)+2\|C\|_{\rm F}^2 .
$$
用 $\mathrm{Tr}(N^2)\ge v^2$ 得 $n_2^2\le4-(p+v)^2\le4L$。直接用 $n_3^2\le4-2c$ 得第二条，第三条由 $2n_2n_3\le n_2^2+n_3^2$ 得到。

取
$$
 B=\begin{cases}1+2z,&0\le z\le 15/16,\\
                  7/2,&15/16<z\le1,\end{cases}
 \qquad \sigma=\frac{n_2}{\eta B},\qquad s=c\sigma .
$$
有 $s\le 1$ 和 $s+B\le 2+2z$。在第一段用 $\eta\ge1-\gamma L\ge c$ 即可。在第二段用 $c\le31/256,\ n_2\le2,\ \eta\ge7/20$ 得 $s<1/4$。

令
$$
 b=(I+\sigma YY^*)^{-1}f,\quad w=\sigma Y^* b,\quad
 q=\|b\|,\quad R=b/q,\quad F=|R^*f|^2 .
$$
确有 $b=f-Yw$。两边用 $R$ 作内积，得 $R^*f=\sqrt F\ge q>0$，且
$$
 \sigma\|Y^* b\|^2=q(\sqrt F-q).
$$
在 (5) 的 $A=C$ 情形，用 $\|C b\|^2\le n_2\|Y^* b\|^2$，左侧至多为
$$
 c q^2+(s+B)q(\sqrt F-q)
 \le c q^2+2(1+z)q(1-q)=1-[1-(1+z)q]^2 .
$$

## 4. 检验转置方向

记 $h=\|C^*R\|^2\le J$，$U=1+h/(c\eta)$。此时 (5) 左侧等于 $c q^2 U+s q(\sqrt F-q)$。注意
$$
 1-F\le\|f-b\|^2\le\sigma n_3 q(\sqrt F-q).
$$
若 $c F U\le1$，则 (5) 成立，因为
$$
 1-q^2/F\ge 2q(\sqrt F-q)\ge s q(\sqrt F-q).
$$
当 $c F U>1$ 时，将 $c q^2 U=(q^2/F)c F U$ 中超过 $q^2/F$ 的部分上界为 $c F U-1$。所以两种情形都只需验证
$$
 c F U\le 1+\frac{2-s}{\sigma n_3}(1-F) .
$$
乘以 $\eta$ 并使用 $c\eta+J=1-\delta$，上式等价于
$$
 K(1-F)+F(J-h)\ \ge\ Lrt-e,\qquad
 K=1-\delta+\eta\,\frac{2-s}{\sigma n_3}. \tag{6}
$$

这里 $\delta$ 的极小选择提供了一个额外的方向估计。因 $\delta>0$ 是 $aE-XX^*$ 的本征值，
$$
 a f^*(XX^*+\delta I)^{-1} f=1,\qquad
 f^*X(M+\delta I)^{-1}X^*f=1-t.
$$
第二式可由奇异值分解得到。以 $M+\delta I$ 为权使用 Cauchy–Schwarz，有
$$
 \|C^* f\|^2\le(1-t)\|Y(M+\delta I)Y^*\|_\infty
             \le(1-t)(J+\delta n_3).
$$
将 $f$ 分成沿 $R$ 的分量和垂直分量，对 $(JI-CC^*)^{1/2}$ 用三角不等式，
$$
 \sqrt{J-\|C^* f\|^2}
 \le\sqrt{F(J-h)}+\sqrt{J(1-F)} .
$$
因此 (6) 左侧至少为
$$
 \frac{K}{K+J}\left(J-\|C^* f\|^2\right)
 \ \ge\ t\frac K{K+J}(J-c n_3 d). \tag{7}
$$
最后用了 $(1-t)\delta=c t d$。

## 5. 两变量多项式

若 $d\ge g$，则 $Lrt-e=L(g-d)-ce\le0$，(6) 已成立。下设 $0\le d<g\le \gamma L$。我们先证
$$
 \frac{K}{K+L}(L-c n_3 d)\ge \gamma L^2 . \tag{8}
$$
记 $y=d/(\gamma L)\in[0,1]$，$G=\gamma L,\ H=1-G+Gy$，故 $\eta\ge H$。由 $n_2 n_3\le 2-J\le 1+2c$ 及 $\delta\le c$，
$$
 K=1-\delta+\frac{\eta(2B\eta-c n_2)}{n_2 n_3}
 \ \ge\ L+\frac{2H(BH-c z)}{1+2c}=\frac{P}{1+2c} .
$$
这里 $BH\ge c z$ 来自 $H\ge c$。所以用 $n_3\le 2-c/2$ 后，(8) 只需
$$
 \mathcal P(z,y)=\big(1-G-\gamma y c(2-c/2)\big)P
                   -G L(1+2c)>0,\quad
 P=L(1+2c)+2H(BH-cz). \tag{9}
$$
这一步中因子 $1-G-\gamma y c(2-c/2)$ 由 (9) 本身保证为正。

下面给出 (9) 的小型有理数检验。代入 $L=z^2,\ c=1-z^2$，在两段中分别取 $z=15x/16,\ z=(15+x)/16$。按各段的 $B$ 展开 $\mathcal P=\sum_{ij}a_{ij}x^i y^j$，次数至多为 $(9,3)$。用二项式恒等式把它改写成 Bernstein 基，系数为
$$
 b_{kl}=\sum_{\substack{i\le k\\j\le l}} a_{ij}
  \frac{\binom{k}{i}\binom{l}{j}}{\binom{9}{i}\binom{3}{j}},
 \qquad 0\le k\le9,\quad 0\le l\le3 .
$$
以下是每列十个系数的最小值。

| $z$ | $l=0$ | $l=1$ | $l=2$ | $l=3$ |
|---|---:|---:|---:|---:|
| $15x/16$ | $1098110207/4294967296$ | $5885196203511/10995116277760$ | $7/10$ | $661058281/18790481920$ |
| $(15+x)/16$ | $1/8000$ | $8921/24000$ | $653/600$ | $132918759971/85899345920$ |

全部为正，故在单位正方形上 $\mathcal P>0$。这证明了 (8)。

最后令 $\theta=K/(K+J)$。由 $J\le L$ 和 (8)，得 $\theta(L-c n_3 d)\ge g L$。所以 (7) 至少为
$$
 t g L-t\theta c e \ \ge\ L(g-d)-ce = Lrt-e ,
$$
其中 $t g=g-gd/r\ge g-d$。这正是 (6)，于是 (5) 的两个方向都满足。(4) 半正定且 PPT，再用 $2\times3$ 的 PPT 充分性，完成证明。

## 6. 仍需处理的区域

在这一种基和这一种第一行的选择下，本定理尚未覆盖的情形必须满足
$$
 \frac{(p+v-u)^2}{4pv}<1-\frac{13}{20}(1-pv),
 \qquad J>1-p(u+v)+\frac{13}{20}pv(1-pv).
$$
[角度判据](row-gram.md#4-一个保证部分转置半正定的角度条件)仍能独立使用。这里只给出了充分条件。
