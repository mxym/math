# 正扰动平方范数达到 2.04 时的全维数 PPT 可分性

设 $\|\cdot\|_{\rm F}$ 为 Frobenius 范数，$\Gamma$ 为第一因子的部分转置。所有有限小数均表示精确有理数。下述书面证明只用解析不等式，未经独立同行评审或形式化验证，不作优先权主张。

**定理 1。** 在任意有限维复双体空间上，设
$$
 Z=I+X+E,\qquad X\succeq0,\quad \|X\|_{\rm F}^2\le2.04,\quad
 E=E^*,\quad \|E\|_{\rm F}\le 0.0001 .
$$
则 $Z$ 为 PPT 即蕴含可分，$Z$ 为 APPT 即蕴含绝对可分。更强地，若 $Z$ 为 PPT，某个迹一块正算符 $W$ 满足 $\mathrm{Tr}(WZ)\le0$，则必有
$$
 W=(\psi\psi^*)^\Gamma,\qquad
 \|\psi\|=1,\qquad Z^\Gamma\psi=0. \tag{1}
$$

在 $E=0$ 的情形，特别包括 $I+bP$ 且 $b\ge0,\ b^2\,\mathrm{rank}\,P\le2.04$。这里允许扰动有大的单个本征值，也允许秩随维数增长。与[正扰动谱邻域](positive-neighborhood.md)相比，本篇在平方范数接近 2 时给出更大的显式常数。两种条件的适用范围不同。定理并未断言该球内全部算符都是 PPT。应用见[带秩限制的 Schatten 半径](rank-moments.md)。

## 1. 大负部平方和迫使两个边际低纯度

记 $H,K$ 为 $W$ 的两个边际，$v=\mathrm{Tr}\,W_-^2$，$z=\mathrm{Tr}\,W^2\le1$。先给出对任意迹一块正算符的推论，
$$
 2v>3/4\quad\Longrightarrow\quad
 \max(\mathrm{Tr}\,H^2,\mathrm{Tr}\,K^2)\le1-2v . \tag{2}
$$
由[半数以内的边际纯度界](half-purity.md)，只须说明任何一个边际的最大本征值 $a\ge1/2$ 都给出 $v\le3/8$。

以此边际的本征基分行，设 $b=1-a$。若 $b=0$，只剩一个正半定对角块。否则令 $t=\sqrt{a/b}\ge1$，把第一行列同时除以 $t$，得到
$$
 W_0=\begin{pmatrix}A&C\\ C^*&B\end{pmatrix}.
$$
它块正，$\mathrm{Tr} A=\mathrm{Tr} B=b,\ A\succeq0$，对应边际的最大本征值是 $b$，同时 $\|C\|_{\rm F}\le b$ 由[行块界](joint-bound.md#1-联合界)得到。归一化用半数界并保留第一项边际纯度，得 $\|(W_0)_-\|_{\rm F}\le\sqrt{3/2}\,b$。由负部 Frobenius 范数的变分公式
$$
 \|D_-\|_{\rm F}=\max_{T\succeq0,\ \|T\|_{\rm F}\le1}-\mathrm{Tr}(DT)
$$
知加正半定项不会增大它，且它次可加。只含 $C,C^*$ 两个交叉块的 Hermitian 矩阵有负部范数 $\|C\|_{\rm F}$。因此
$$
 \sqrt v\le\sqrt{3/2}\,b+(t-1)b
 =\sqrt{ab}+(\sqrt{3/2}-1)b\le\sqrt{3/8}.
$$
这就证得 (2)。

现在设定理中的 $W$ 存在。置 $\eta=0.0001,\ \varepsilon=0.0199$。由
$$
 1-\eta\le-\mathrm{Tr}(WX)\le\sqrt{2.04\,v}
$$
得 $2v\ge1-\varepsilon=0.9801$。故由 (2) 和[平方根矩阵界](marginal-roots.md#1-两个不同方向的结论)，
$$
 \mathrm{Tr}\,H^2,\mathrm{Tr}\,K^2\le\varepsilon,\qquad
 \sqrt z\ge 2v+\mathrm{Tr}\big[W(\sqrt H\otimes\sqrt K)\big]\ge0.9801 . \tag{3}
$$
最后一个迹非负，因为平方根张量积可分。

## 2. 从三次矩中取出部分转置纯态

下文用[统一可分球稿第 4.1 节](uniform-ball.md#41-小乘积期望)在任意尺寸得到的三次矩估计。给定块正 $T$，两个边际记为 $H_T,K_T$，则
$$
 \begin{aligned}
 \mathrm{Tr}\,T^3+\mathrm{Tr}[(T^\Gamma)^3]\ \ge\
 &\ [3(\mathrm{Tr}\,T)\mathrm{Tr}\,T^2-(\mathrm{Tr}\,T)^3]/2\\
 &+3\mathrm{Tr}[(H_T\otimes K_T)T]
   -\mathrm{Tr}\,H_T^3-\mathrm{Tr}\,K_T^3 . \tag{4}
 \end{aligned}
$$
这是该节式 (13) 的第一个不等式按齐次性延拓，未使用小乘积期望的假设。令 $s$ 为 $W$ 和 $W^\Gamma$ 所有正本征值的立方和，$\lambda$ 为其中最大的本征值。沿用该节紧随 (13) 的 Cauchy–Schwarz 估计，得到
$$
 s\ge(3z-1)/2-2\varepsilon^{3/2}>0.935,\qquad
 s^2\le z(\lambda s+2\varepsilon).
$$
确切地说，在 $C=W_+^2,\ F=((W^\Gamma)_+)^2$ 下，$s=\mathrm{Tr}[W(C+F^\Gamma)]$，两个平方范数之和不超过 $\lambda s$，而交叉迹不超过 $\mathrm{Tr}\,K^2$。因此
$$
 \lambda\ge\frac32-\frac{1/2+0.00562}{0.9801^2}-\frac{2\varepsilon}{0.935}>0.931 .
$$
因 $\lambda^2+v>1$，取到 $\lambda$ 的只能是 $W^\Gamma$。写
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\quad Y\psi=0,\quad
 t=1-\lambda=\mathrm{Tr}\,Y,\quad y=\|Y\|_{\rm F},\quad M=Q^\Gamma.
$$
这里 $0\le t<0.069$。$t=0$ 时由 $z\le1$ 直接得到 (1)，故以下反设 $t>0$。

以 $U,V$ 和 $A,B$ 分别记 $Q,Y$ 的两个边际，置 $d=\mathrm{Tr}\,U^2=\mathrm{Tr}\,V^2$。由[统一可分球稿式 (3)](uniform-ball.md#基本估计)，$W^\Gamma$ 的任一边际均大于等于其平方的对应边际。因而
$$
 A+\lambda t U,\ B+\lambda t V\succeq0,\qquad
 d\le\varepsilon/\lambda^4,\quad
 \|A\|_{\rm F},\|B\|_{\rm F}\le\sqrt{4+d}\,t . \tag{5}
$$
前两项正矩阵的迹均为 $(1+\lambda)t\le2t$，展开平方范数时去掉负交叉项即得末式。边际纯度界来自 $W^\Gamma$ 的边际 $\bar H,K$ 分别大于等于 $\lambda^2 U,\lambda^2 V$。

## 3. 用二次项估计余项范数

对 $0\le u\le1/\lambda$，矩阵 $Q+uY=(1-\lambda u)Q+u W^\Gamma$ 块正。将它代入 (4)。两边常数项和一次项相同，故比较二次项得到
$$
 \begin{aligned}
 y^2\le t^2
 &+2\mathrm{Tr}(U A^2)+2\mathrm{Tr}(V B^2)
    -2\mathrm{Tr}[(A\otimes B)Q]\\
 &+2\mathrm{Tr}\,[M(Y^\Gamma)^2]
    -2\mathrm{Tr}[(A\otimes V+U\otimes B)Y]. \tag{6}
 \end{aligned}
$$
核对展开时，左边两种立方的常数项之和为 $1+\mathrm{Tr}\,U^3$，一次项系数为 $3\mathrm{Tr}[(U\otimes V)Y]$，二次项系数为 $3\mathrm{Tr}[M(Y^\Gamma)^2]$。这里用了 $(M^2)^\Gamma=U\otimes V$ 和 $QY=0$。式 (4) 右边第一行的二次项系数为 $3(y^2-t^2)/2$，第二行按 $H_T=U+uA,\ K_T=V+uB$ 展开即得 (6)。

取 $h\ge\sqrt d$，则 $U,V,M$ 的算符范数都至多为 $h$。在 (6) 右边第三个迹中，写 $A=A'-\lambda t U,\ B=B'-\lambda t V$。由 (5)，$A',B'$ 半正定且迹不超过 $2t$。正乘积项对 $Q$ 的期望非负，另有
$$
 \mathrm{Tr}[(A'\otimes V)Q]\le h\,\mathrm{Tr}(A'U)\le2h^2t
$$
及交换两因子后的同一估计。故 $-\mathrm{Tr}[(A\otimes B)Q]\le4h^2t^2$。对最后一个迹用 Frobenius 范数，得到
$$
 (1-2h)y^2\le
 [1+4h(4+h^2)+8h^2]t^2+4h\sqrt{4+h^2}\,ty . \tag{7}
$$

下表每一行从 $t\le a$ 推出 $\sqrt d\le h,\ y\le Ct,\ t\le b$。全部是有理数比较。

| $a$ | $h$ | $C$ | $b$ |
|---:|---:|---:|---:|
| 0.069 | 0.163 | 3.55 | 0.052 |
| 0.052 | 0.157 | 3.43 | 0.037 |
| 0.037 | 0.153 | 3.35 | 0.028 |
| 0.028 | 0.150 | 3.29 | 0.025 |

具体地，$h^2(1-a)^4\ge\varepsilon$。置 $L=(1-2h)C^2-1-4h(4+h^2)-8h^2$，有 $L>0,\ L^2\ge16h^2(4+h^2)C^2$，故 (7) 给出 $y\le Ct$。再用 $\lambda^2=z-y^2\ge0.9801^2-C^2a^2\ge(1-b)^2$。附有[有理数复算](frobenius-204-check.py)。

## 4. 在核的正交补上保留对角项

我们需要
$$
 \mathrm{Tr}(Y^\Gamma |M|)\ \ge\ -d^{3/2}y . \tag{8}
$$
取 $\psi=\sum_i s_i|ii\rangle$ 的 Schmidt 基，$s_i>0$，并使用部分转置后对应的共轭基。于是 $|M|^\Gamma=\sqrt U\otimes\sqrt V$。在 $|ii\rangle$ 张成的空间以 $s=(s_i)$ 为单位列向量，令 $P=I-ss^*$，$D_0=\mathrm{diag}(s_i^2)$。$P D_0 P$ 的第 $i$ 个对角元为 $s_i^2(1-2s_i^2+d)$。将 $P D_0 P/(1+d)$ 写成若干 $v v^*$ 的和，每个 $v\perp s$。把这些项看成 $\sum_i v_i |ii\rangle$ 的外积，按[相位平均](marginal-roots.md#4-1-右侧与共同边际)加上 $|ij\rangle,\ i\ne j$ 处的 $|v_i v_j|$，得到可分算符。所用每个乘积向量都与 $\psi$ 正交，因为对角子空间的投影就是 $\sum_i v_i|ii\rangle$。

由 Cauchy–Schwarz，所加系数的总量在每个 $|ij\rangle$ 处不超过 $s_i s_j$。把差额补齐，所得算符与 $Y$ 配对非负，因为 $Y$ 对与 $\psi$ 正交的乘积向量非负。又 $YQ=0$，故配对时 $P D_0 P$ 可以换成 $D_0$。因此
$$
 \mathrm{Tr}(Y^\Gamma |M|)
 \ge \frac{d}{1+d}\sum_i s_i^2\langle ii|Y|ii\rangle
 \ge -d^{3/2} y .
$$

## 5. 使用实际的 PPT 条件

置 $w=\mathrm{Tr}(M Z)=\psi^* Z^\Gamma\psi\ge0$。有 $w\le1+\sqrt{2.04}+\eta$。因为 $X\succeq0$，
$$
 \mathrm{Tr}(M_- X)\ge-\mathrm{Tr}(M X)\ge1-w-\eta .
$$
由 $\|2M_-\|_{\rm F}^2=2(1-d)$，得到
$$
 \|X-2M_-\|_{\rm F}^2\le 0.04+4\eta+4w-2d=:T-2d .
$$
此处 $T\le 10$，$\sqrt d\le0.15$，故
$d^{3/2}+\sqrt{T-2d}\le\sqrt T$，由两平方根之差不小于 $d/\sqrt T$ 即得。
由 $2M_-=|M|-M$、$\mathrm{Tr}(Y^\Gamma M)=0$ 及 (8)，
$$
 \begin{aligned}
 \mathrm{Tr}(WZ)
 &\ge\lambda w+t-y\big[\eta+\sqrt{0.04+4\eta+4w}\big]\\
 &\ge t-y(\eta+0.201)-y^2/\lambda .
 \end{aligned}
$$
最后一步用 $\sqrt{0.04+4\eta}<0.201$ 及对 $\lambda w-2y\sqrt w$ 配方。由第 3 节，
$$
 \mathrm{Tr}(WZ)\ge t[1-3.29(0.2011)-3.29^2(0.025)/0.975]>0 ,
$$
与反设矛盾，故 (1) 成立。可分性由块正锥对偶得到。若 $Z$ 为 APPT，可对每个整体酉共轭应用同一定理。
