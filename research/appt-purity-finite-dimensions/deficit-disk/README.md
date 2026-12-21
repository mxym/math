# 两个任意下偏差的精确判据及所有取等见证

以下处理 $\mathbb C^m\otimes\mathbb C^n$，$m,n\ge2$，对正算符先除以迹再谈态。称在乘积向量上二次型非负的 Hermitian 算符为块正。本文是关于 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的书面及计算机辅助证明稿，未经外部评议或 Lean 核验，不主张优先权。

**定理 1。** 迹一块正算符 $W$ 的最大两个本征值 $\lambda_1,\lambda_2$ 满足
$$
  \boxed{\ \lambda_1+z\lambda_2\le c=\frac{1+\sqrt{1+z^2}}2
              \quad(0\le z\le1).\ } \tag{1}
$$
对于 $0<z\le1$，取等当且仅当 $W$ 是纯态投影的部分转置，纯态只有两个非零 Schmidt 系数，较小与较大之比为 $z/(1+\sqrt{1+z^2})$。

**定理 2。** 设 $v,w$ 是任意正交单位向量，$0\le q\le p\le1$，则
$$
 I-pvv^*-qww^*\ \text{为 APPT}
 \ \Longleftrightarrow\ 4p+q^2\le4
 \ \Longleftrightarrow\ I-pvv^*-qww^*\ \text{绝对可分}. \tag{2}
$$

式 (2) 包括相同的两个下偏差。等深的 $3\times3$ 结论已有 [SuEgg1207 的稿件](https://isitsolved.com/journal/2612.01697/a-sharp-separability-bound-for-rank-two-subtractions-on-two)。本目录的[等深证明](../equal-deficits.md)不用区间计算，[先前对短弧的分析](../deficit-arc/README.md)适用于 $q\le8p/15$。这里用不同的行基选取来统一整个区间。证明只从等深稿引用第 1 节的矩阵元引理。

## 1. 行基与两列权重

将 $v,w$ 放在等距映射 $V$ 的两列，记
$$
 T=vv^*+zww^*=V\,\mathrm{diag}(1,z)V^*.
$$
将证 $\mathrm{Tr}(WT)\le c$。$z=0$ 时用 $W_{ii}\succeq0$ 及[分块迹范数估计](../joint-bound.md)
$$
 d_i=\mathrm{Tr}\,W_{ii},\quad \sum_i d_i=1,\qquad
 \|W_{ij}\|_1\le\sqrt{d_i d_j} \tag{3}
$$
得到 $\|W\|_2^2\le\sum_{ij} d_i d_j=1$，即得结论。下设 $0<z\le1$，并令
$$
 H=(1+z)/2,\qquad p_0=(1-z)/2,\quad
 S=\begin{pmatrix}H&p_0\\p_0&H\end{pmatrix},\qquad d=H^2+p_0^2.
$$

在第一因子选行基，另作一次两列的酉变换，使 $T=V'S(V')^*$，且 $V'$ 的行块为
$$
 \sqrt{1-g}\,U_1 D,\qquad \sqrt{1-g}\,U_2 E,\qquad
 \sqrt{g_j}\,U_j\quad(j\ge3).
 \tag{4}
$$
其中 $U_i:\mathbb C^2\to\mathbb C^n$ 均为等距映射，$g=\sum_{j\ge3}g_j$，
$D=\mathrm{diag}(l,k), E=\mathrm{diag}(k,l), l\ge k\ge0, l^2+k^2=1$。

为此先用原来的两列。只要剩余行空间的维数至少三，在其上选一行，使两列在此行的 Gram 矩阵为标量阵。这是因为两对角元之差和非对角元的实部、虚部给出三个无迹 Hermitian 二次型，[Au-Yeung 与 Poon 的联合数值域凸性](https://faculty.sites.iastate.edu/ytpoon/files/inline-files/02.pdf)给出共同零点。每次取走这样的行，余下 Gram 矩阵之和仍是标量阵，故可一直做到只剩两行。此时余下的和为 $(1-g)I_2$。在最后的二维行空间上令第一行的两个列范数平方都等于 $(1-g)/2$。两个实条件可同时满足，因去掉标量部分得到两个无迹二阶 Hermitian 矩阵，在 Bloch 球上取同时垂直于其两个实三维向量的单位向量即可。第二行也就有相同的两个范数。两行的 Gram 矩阵只在非对角项上有相反数，先调列相位使第一行非对角元为非负实数，再对两列作归一化的和与差。这样 Gram 矩阵成为 $(1-g)D^2,(1-g)E^2$，原来的权重变为 $S$。零列的单位方向按正交性补齐。$g=1$ 时前两行全零，取任意允许的 $l,k$。

令
$$
 u=2lk,\quad v_0=l^2-k^2=\sqrt{1-u^2},\quad
 a=\sqrt{H^2-zu^2},\quad b=\sqrt{p_0^2+zu^2}.
$$
以下只用两个独立几何参数 $z,u\in[0,1]$，以及记录对角块损失的一个标量。

## 2. 两组内部的配对

置 $A=d_1+d_2$，$h=1-A$，$M=\sqrt{A(1-g)},\ N=\sqrt{hg}$。有 $M+N\le1$。在 (4) 的前两行内，$DSD$ 和 $ESE$ 的本征值同为 $(H\pm a)/2$。而 $\|DSE\|_\infty=(p_0+b)/2$，可在右侧乘交换矩阵得到迹为 $p_0$、行列式为 $-z u^2/4$ 的实对称矩阵。

对 $i=1,2$，令 $f_i$ 为 $U_i$ 搬运后的相应最大本征值单位方向，置
$$
 e_i=1-\langle f_i,W_{ii}f_i\rangle/d_i,\qquad
 e=(d_1 e_1+d_2 e_2)/A .
$$
分母为零的比例任选 $[0,1]$ 中的值。第 $i$ 个对角项至多为 $(1-g)d_i[(H+a)/2-ae_i]$。用 (3) 及 $2\sqrt{d_1 d_2}\le A$，前两行内部总贡献至多
$$
 M^2(B-ae),\qquad B=(1+a+b)/2.
$$
其余行内部由 (3) 及 $\|S\|_\infty=1$ 至多贡献
$(\sum_{j\ge3}\sqrt{d_j g_j})^2\le N^2$。

## 3. 两组之间的耦合

设 $DS$ 的奇异值为 $\ell\ge k_0\ge0$，则 $ES$ 有相同的奇异值。因平方和为 $d$，积为 $zu/2$，令
$$
 x=(\ell+k_0)/\sqrt2=\sqrt{(d+zu)/2},\qquad
 y=(\ell-k_0)/\sqrt2=\sqrt{(d-zu)/2}.
$$
用 (3) 和 Cauchy–Schwarz，两组之间的贡献至多
$2\ell\sqrt{1-g}(\sqrt{d_1}+\sqrt{d_2})\sum_{j\ge3}\sqrt{g_j d_j}\le2MN(x+y)$。
若 $u=1$，则 $x+y=1<c$，这个估计已足够。下设 $u<1$。

### 3.1 两端的方向角

在实平面第一象限内，以第一坐标轴为起点，记 $DSD$ 的主本征方向角为 $\alpha$，$DS$ 的主左、右奇异方向角为 $\rho,\sigma$。三角均在 $[0,\pi/4]$ 内。由二阶实对称矩阵的对角差和两倍非对角元直接得到
$$
\begin{array}{c|cc}
 &\cos(2\cdot)&\sin(2\cdot)\\ \hline
 \alpha & H v_0/a & p_0u/a\\
 \rho & d v_0/L_0 &2Hp_0u/L_0\\
 \sigma& z v_0/L_0 & 2Hp_0/L_0
\end{array}
 \qquad L_0=\sqrt{d^2-z^2u^2}.
$$
第二行来自 $DS^2D$，第三行来自 $SD^2S$。在第二个行块中坐标交换。令
$$
 \Delta=\rho-\alpha,\qquad \eta=\pi/4-\sigma .
$$
有 $\sin(2\Delta)=zp_0u v_0/(a L_0)$，$\sin(2\eta)=zv_0/L_0$。因 $p_0u\le a$，得 $0\le\Delta\le\eta$。记 $\omega=\eta-\Delta$。

### 3.2 用对角块控制主奇异方向

对 $i=1,2$，主左奇异向量经 $U_i$ 搬运后记作 $r_i$，置 $\cos^2\theta_i=\langle r_i,W_{ii} r_i\rangle/d_i$，$\theta_i\in[0,\pi/2]$。该向量与 $f_i$ 的夹角为 $\Delta$。对任意迹一正半定矩阵 $R$，函数 $f\mapsto\arccos\sqrt{\langle f,Rf\rangle}$ 在单位方向角距离下为 1-Lipschitz。事实上可用等距映射 $f\mapsto(\sqrt R f,\sqrt{I-R} f)$，此函数就是像向量到第一直和分量的最小方向角。因此
$\theta_i\le\arcsin\sqrt{e_i}+\Delta$。
令 $\sin^2\theta=\sum_{i=1,2}d_i\sin^2\theta_i/A$，则
$$
 \theta\le\arcsin\sqrt e+\Delta .
$$
这里用到 $s\mapsto\sin^2(\min\{\pi/2,\arcsin\sqrt s+\Delta\})$ 的凹性。在达到 1 前它是仿射项加上 $\sin(2\Delta)\sqrt{s(1-s)}$，到 1 后保持常数。

固定 $j\ge3$。从两行到第 $j$ 行的两个主右奇异方向经 $U_j$ 搬运后记作 $s_1,s_2$。它们的内积为 $\sin(2\sigma)$。记 $b_i=\langle s_i,W_{jj}s_i\rangle/d_j$。由两个秩一投影之和的范数，
$$
 \bar b=(b_1+b_2)/2\le(1+\sin(2\sigma))/2=\cos^2\eta .
$$
零迹项无贡献，以下在分母非零时计算。

由 (3)，在左、右两组奇异向量上相配的两个矩阵元的绝对值之和至多为 $\sqrt{d_i d_j}$。对主项另用[矩阵元引理](../equal-deficits.md#1-单个矩阵元和两个对角块)，
$$
 \frac{|\mathrm{Tr}(T_{ji}W_{ij})|}{\sqrt{(1-g)g_j d_i d_j}}
 \le k_0+\frac{\ell-k_0}{2}
 (1+\cos\theta_i\sqrt{b_i}+\sin\theta_i\sqrt{1-b_i}).
$$
对 $i$ 求和，常数项用 $\sum_i\sqrt{d_i}\le\sqrt{2A}$，另两项用
$$
 \sum_i\sqrt{d_i}(\cos\theta_i\sqrt{b_i}+\sin\theta_i\sqrt{1-b_i})
 \le\sqrt{2A}\left(\cos\theta\sqrt{\bar b}+\sin\theta\sqrt{1-\bar b}\right)
 \le\sqrt{2A}\cos((\omega-\arcsin\sqrt e)_+).
$$
最后一步用两角差公式和 $\arccos\sqrt{\bar b}\ge\eta$。对 $j$ 求和，计入共轭项，得到
$$
 \mathrm{Tr}(WT)\le M^2(B-ae)+2MN F+N^2,\quad
 F=x+y\cos((\omega-\arcsin\sqrt e)_+).
 \tag{5}
$$
$u=1$ 时取 $F=x+y$。

## 4. 归约到两个标量

我们证明
$$
 B\le c,\qquad F<c+\sqrt{(c-1)(c-B+ae)}. \tag{6}
$$
记 $Q=\sqrt{1+z^2}$。由 $a^2+b^2=d$ 及 $a^2-b^2=z(1-2u^2)$，
$$
 P_*=\frac{c-1}{z^2}=\frac1{2(Q+1)},\qquad
 L=\frac{c-B}{z^2}=\frac{(1-2u^2)^2}{2(Q+a+b)(a+b)^2}.
$$
故 $B\le c$。同样，由 $x^2+y^2=d$ 及 $x^2-y^2=zu$，
$$
 X=\frac{x+y-c}{z^2}=P_*-\frac{u^2}{(d+2xy)(Q+x+y)} .
$$
若 $X<0$，则 (6) 成立。这包括 $u=1$。

将角度消去。由第 3.1 节，
$$
 \cos(2\omega)=\frac{p_0(2H^2-zu-zu^2)}{a(d-zu)}.
$$
确实，两角差公式给出的分子为
$p_0[2H^2(d-zu^2)+z^2u(1-u^2)]$，分母为 $a(d^2-z^2u^2)$，约去 $d+zu$ 即可。又
$$
 4a y^2\sin^2\omega=(a-p_0)(H^2-zu-p_0a),\quad
 a-p_0=\frac{z(1-u^2)}{a+p_0},\quad
 H^2-zu-p_0a=\frac{z(1-u)(a-p_0u)}{a+p_0}.
$$
从而
$$
 J=\frac{y\sin\omega}{z}
   =\frac{(1-u)\sqrt{(1+u)(1-p_0u/a)}}{2(a+p_0)},
 \quad Y=y\cos\omega=\sqrt{y^2-z^2J^2},
 \quad G=X-\frac{J^2}{y+Y}=\frac{x+Y-c}{z^2}.
$$
有 $Y>0$。只需处理 $e\le\sin^2\omega$，因为此后 $F$ 不变且 (6) 右侧不减。令 $s=\sqrt e/z$。用 $\sqrt{1-e}\le1-e/2$，
$$
 \frac{F-c}{z^2}\le G+Js-\frac{Y}{2}s^2,\qquad
 \frac{\sqrt{(c-1)(c-B+ae)}}{z^2}
 =\sqrt{P_*(L+a s^2)}\ge \frac45\sqrt{P_*L}+\frac35s\sqrt{P_*a}.
$$
后一式用单位向量 $(4/5,3/5)$ 配对。两式之差对 $s\ge0$ 取上界，只需证明以下二选一，
$$
 X<0\quad\text{或}\quad
 G+\frac{(J-\frac35\sqrt{P_*a})_+^2}{2Y}<\frac45\sqrt{P_*L}.
 \tag{7}
$$
这些量在 $z$ 很小时仍可直接用右端公式估计，全程没有除以小参数 $z$。

**有限区间证明。** [检验器](boxes.py)从 $0\le z,u\le1$ 开始，每次沿长边平分。区间端点单位为 $2^{-48}$，加减直接进行，乘积取四端点的界，取倒数前要求下端严格为正。平方单独处理跨零区间。所有开方的真值根号内非负，故下端先与零取最大，开方用整数平方根，上端再加一单位。遇到分母区间含零时继续二分。只有 (7) 某一分支按严格不等式在整个盒中成立时才停止该盒。这样也覆盖 $z=0$ 的延拓参数，$u=1$ 附近仅需第一分支。

共检查 4,255 盒，划分 2,127 盒，第一分支通过 26 盒，第二分支通过 2,102 盒。最小边长 $1/256$。在本目录以 Python 3.10 或更高版本执行 `python3 -B boxes.py`，只需标准库，见[输出](verification.txt)。这证明 (7) 及 (6)。

## 5. 等号结构

由 (5)、(6)，
$$
 \mathrm{Tr}(WT)\le c(M+N)^2-
 \left(\sqrt{c-B+ae}\,M-\sqrt{c-1}\,N\right)^2\le c.
$$
若 $MN>0$，第一步严格。若 $M=0$，则至多为 $1<c$。所以取等必有 $N=0,M=1$，即 $A=1,g=0$。按 (3)，$W$ 只能支撑在前两行上，按 (4) 两个向量也都在此支撑中。交换局部因子重复同一论证，得 $W,v,w$ 都支撑在某个 $2\times2$ 系统中。

由两比特 PPT 充要性，在此支撑内 $W$ 为纯态投影和纯态投影部分转置的凸组合，理由同[矩阵元引理](../equal-deficits.md)。纯态投影与 $T$ 配对至多 1。对具有 Schmidt 系数 $\alpha_1\ge\alpha_2$ 的纯态部分转置，配对至多为
$$
 \alpha_1^2+z\alpha_1\alpha_2\le c.
$$
这是二阶实对称矩阵的最大特征值，等号要求 $\alpha_2/\alpha_1=z/(Q+1)$。因此每个非零权重的项必须是这样一个部分转置，且它们的前两个本征向量张成同一个空间 $\mathrm{ran}\,T$，因为第二与第三个本征值严格分离。

在其中任一项的局部基中，该空间为
$\mathrm{span}\{|00\rangle,(|01\rangle+|10\rangle)/\sqrt2\}$，只有一条乘积直线，可由二阶行列式直接看出。因此每一项的最大本征投影相同，第二大本征投影也相同。第三个投影是局部二维支撑中与第一乘积方向在两侧分别正交的乘积投影，最后一个为余下正交补。于是各项的四个本征投影及本征值都相同。$W$ 本身就是上述纯态部分转置。反过来这样的部分转置的前两个本征值为 $\alpha_1^2,\alpha_1\alpha_2$，确实取等。取 $v,w$ 为 $W$ 的前两个本征向量即证定理 1。

## 6. 由见证回到谱

当 $p>0$，令 $z=q/p$。由定理 1，对任意 $v,w$ 和每个迹一块正 $W$，
$$
 \mathrm{Tr}\,[W(I-pvv^*-qww^*)]\ge1-pc .
$$
故 $pc\le1$ 时由可分锥对偶性得到绝对可分。反之，若 $pc>1$，取上节的纯态部分转置作为见证，将 $v,w$ 通过全局酉变换送到它的前两个本征方向，即得到非 PPT 的共轭。$pc\le1$ 等价于 $p+\sqrt{p^2+q^2}\le2$，即 $4p+q^2\le4$。$p=0$ 平凡，$q=0$ 可取乘积投影作见证。定理 2 得证。

若 $X\succeq0$，$I+X-pvv^*-qww^*$ 未必能从定理 2 推出绝对可分，因 $X$ 未必可分。上述论证只处理所写的下偏差谱族。
