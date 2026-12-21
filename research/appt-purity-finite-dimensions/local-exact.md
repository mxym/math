# 有界维数的局部可分余量与全局精确可分性

本文把[近似的局部可分性检验](local-separability.md)推进到精确结论，但要求每个被检验的局部系统有固定的可分余量。它允许原矩阵和部分转置同时有核，在局部维数无界时也允许少量谱值远离 1。证明使用[平坦扰动稿](flat-exact.md)的极限构造和[长矩形稿](flat-rectangular.md)的余项估计。新步骤是同时逼近两个转置方向、处理两组条件约束，以及把未消掉的局部部分重新识别为块正见证。本文为书面证明稿，未经独立评议或 Lean 核验，不主张优先权。

## 1. 定理及谱推论

用 $\Gamma$ 表示第一因子部分转置，$\|\cdot\|_2$ 表示 Hilbert–Schmidt 范数，$\|\cdot\|_\infty$ 表示算符范数。以下可分、PPT 等概念用于未归一化算符。

**定理 1。** 给定 $C<\infty,\ 0\le c<1,\ 0<\delta<1$。存在有限整数 $d=d(C,c,\delta)$，使下述结论在每个 $2\le m\le n$ 都成立。设
$$
  Z=I+X+H,\qquad X=X^*,\quad H=H^*,\qquad
  \|X\|_2\le C,\qquad \|H\|_\infty\le c/m.
  \tag{1}
$$
若 $Z$ 是 PPT，且对所有局部子空间 $U,V$，$1\le\dim U,\dim V\le d$，都有
$$
       Z|_{U\otimes V}-\delta I_{U\otimes V}\quad\text{可分}, \tag{2}
$$
则 $Z$ 可分。竖线表示正交压缩。$X,H$ 无须对易。没有要求 $Z$ 或 $Z^\Gamma$ 的最小本征值有正下界。

**推论 1。** 在 (1) 的范数条件下设 $Z$ 为 APPT。令 $a=\min(d,m), b=\min(d,n), l=ab,N=mn$，$\lambda$ 为 $Z$ 的降序谱。若对 $0\le j\le l$，全部 $l+1$ 个谱
$$
  (\lambda_1,\ldots,\lambda_j,
      \lambda_{N-l+j+1},\ldots,\lambda_N)-\delta\mathbf1
  \tag{3}
$$
在 $a\times b$ 上都绝对可分，则 $Z$ 绝对可分。

事实上，整体酉变换后 (1) 仍成立。任取 $a\times b$ 压缩上的块正见证，用零延拓回原空间。将正、负本征值分别与最小、最大谱值反序配对，取负本征值的数目为 $j$，得该压缩减去 $\delta I$ 后与见证配对非负。由可分锥对偶性得 (2)，更小的压缩也自动满足它。对全局每个方向应用定理 1。若 (1) 的分解在一个方向上成立，所有方向都可取同样界。

例如对 APPT 谱，以第 $R=m(m-1)/2$ 和第 $N-J+1$ 个谱值的均值定标，$J=m(m+1)/2$。若
$$
  m\frac{\lambda_R-\lambda_{N-J+1}}{\lambda_R+\lambda_{N-J+1}}\le c<1,
$$
则[长矩形稿定理 2 的截断](flat-rectangular.md#1-命题)给出 (1)，可取 $C=\sqrt{24}$。对长宽比有固定上界的 APPT 谱也总能取 $c=0$ 和固定 $C$，见[平坦扰动稿推论 2](flat-exact.md#1-结论)的证明。

**一个直接的谱族。** 固定 $C,c$ 如 (1)，并固定 $\tau>0$。存在 $\epsilon>0$，使任何满足 (1) 的 APPT 谱，只要除至多两个谱值 $1-p,1-q$ 外的全部谱值都在 $[1-\epsilon,1+\epsilon]$，且
$$
 0\le q\le p,\qquad 4p+q^2\le4-\tau,
$$
就绝对可分。亦可把两个例外换成 $1+p,1-q$，$p,q\ge0,\ p^2+4q\le4-\tau$。

事实上可先取小的 $\delta>0$，使除以 $1-2\delta$ 后的偏差仍满足[两下偏差定理](deficit-disk/README.md)或[异号定理](opposite.md)。省略任意例外仍成立。因而 (3) 中将非例外值换成 1 后，甚至再减去 $\delta I$ 都绝对可分。确定 $d$ 后只要 $d\epsilon\le\delta$，余下 $\delta I$ 加上任意这类扰动都绝对可分，由 $\|W\|_1\le a$ 对迹一块正见证成立即可见。这里可将 $d$ 增大到至少 2。这个推论允许其余谱值任意变化至 PPT 边界。并没有从不带余量的局部可分性推断全局可分性。

## 2. 同时减去两类正项

反设定理 1 不成立。取 $d_j\to\infty$ 的反例。下文省略部分序号。由可分锥分离，存在块正 $W$ 使 $\mathrm{Tr}(W Z^\Gamma)<0$，因为部分转置保持可分锥。第 2 至 6 节先假定 $m\to\infty$。若 $m$ 沿子列有界，见第 7 节。

对 Hermitian $Y$ 写
$$
 A_Y=\mathrm{Tr}_B Y,\qquad B_Y=\mathrm{Tr}_A Y,\qquad t_Y=\mathrm{Tr}\,Y,\qquad
 \mathcal N(Y)^2=\|Y\|_2^2+\|A_Y\|_2^2+\|B_Y\|_2^2+t_Y^2 .
$$
取整数 $r>C^2/(1-c)^2$。在正半定 $P,Q$、各自秩至多 $r$ 的条件下极小化
$$
 \mathcal N(W-P-Q^\Gamma).
$$
极小值能取到，因为残量的迹有界就使两个正项的迹有界。极小值严格正，否则与 PPT 配对不可能为负。将 $W,P,Q$ 同除以极小值，记
$$
 Y=W-P-Q^\Gamma,\quad \mathcal N(Y)=1,\qquad
 L(Y)=Y+A_Y\otimes I+I\otimes B_Y+t_Y I .
$$
$\mathcal N^2$ 的梯度是 $2L(Y)$。把 $P,Q$ 各写成至多 $r$ 个向量投影之和，允许向量不归一。对各列作任意变分得
$$
 L(Y)\,\mathrm{ran}\,P=0,\qquad L(Y)^\Gamma\,\mathrm{ran}\,Q=0 . \tag{4}
$$

沿子列使每个正项的各个本征值都有 $[0,\infty]$ 中的极限，按极限为无穷、有限正数和零分成三组。只有第一组先作为条件约束。把后两组加回 $Y$ 得到 $Y^0$，即 $W$ 减去两个方向上第一组的贡献。则 $\mathcal N(Y^0)$ 一致有界，且
$$
  \mathrm{Tr}(Y^0 Z^\Gamma)<0 .
$$
$Y^0$ 在满足以下条件的乘积向量上非负，
$$
 e\otimes f\perp\mathcal L_j,\qquad
 \bar e\otimes f\perp\mathcal L'_j ,
 \tag{5}
$$
其中两空间是第一组本征向量各自的张成空间。这里所有 $P,Q$ 都指已按极小值归一化后的正项。

每个第一组本征向量都满足相应的近核条件，即在原方向有 $\|Z^\Gamma u_j\|\to0$，另一方向为 $\|Z v_j\|\to0$。这一点也适用于 $c>0$，相关有界性细节如下。若 $Y^0$ 满足 (5)，对第一因子高斯向量 $g$ 压缩时至多有 $2r$ 个负本征值，因而[平坦扰动稿 (3)、(4)](flat-exact.md#2-条件非负性和小算符范数的余项)适用，交换因子同样成立。又由[长矩形稿 (6)、(7)](flat-rectangular.md#3-部分转置迹范数的剩余量)对 $R=Y^0$ 应用其中的行压缩证明，每行删去两类约束的行向量至多 $2r$ 个（第二类对共轭行取值），得 $\|(Y^0)^\Gamma\|_1/m=O_r(\mathcal N(Y^0))$。故 $|\mathrm{Tr}(Y^0 Z^\Gamma)|$ 有界。所有减去的正项与相应的 $Z^\Gamma,Z$ 配对非负，其加权和也有界，否则 $\mathrm{Tr}(WZ^\Gamma)<0$ 不成立。因此第一组中的每个单位向量都与相应正矩阵配对趋零，而 $\|Z\|_\infty,\|Z^\Gamma\|_\infty\le1+C+c$。这证明近核条件。

## 3. 两个方向的极限

本节说明需要对[平坦扰动稿第 2 至 4 节](flat-exact.md)作的更改。先对 $Y^0$ 工作。所有极限都沿进一步子列取得。将 $X^\Gamma,X$ 和两组条件向量同时纳入两侧的可数向量表，另纳入 $P,Q$ 所有列出的单位本征向量。部分转置仍取第一因子。以 $\mathcal H$ 表示固定坐标的乘积空间，$\mathcal D,\mathcal E$ 表示两个方向记录分散向量的空间。两边分别在 $\mathcal H\oplus\mathcal D,\ \mathcal H\oplus\mathcal E$ 上，得到
$$
 \mathcal Y=\begin{pmatrix} Y_c&R\\R^*&D\end{pmatrix},\qquad
 \mathcal Y'=\begin{pmatrix}Y_c^\Gamma&S\\S^*&E\end{pmatrix}.
$$
$A_{Y^0},B_{Y^0}$ 按 Hilbert–Schmidt 范数收敛到迹类 $A,B$，$t_{Y^0}\to t$。平坦扰动稿 (8)、(9) 的两个方向合计没有平方范数损失的结论照常成立。原因是那里的第 2 节引理 1 对见证只用到了随机压缩的迹范数二阶矩有界，这里已由 (5) 得到。条件不需要见证本身消灭约束向量。

对 $Z^\Gamma,Z$ 取矩阵元极限，得到两个有界正算符
$$
 \mathcal Z_1=\begin{pmatrix} C_1&T_1\\T_1^*&I+F_1+P_0\end{pmatrix},
 \qquad
 \mathcal Z_2=\begin{pmatrix} C_2&T_2\\T_2^*&I+F_2\end{pmatrix},
 \qquad C_1=I+K_0,\quad C_2=I+K_0^\Gamma .
$$
其中 $K_0,T_i,F_i$ 来自 $X^\Gamma,X$ 的有限平方范数极限，$P_0$ 是 $H^\Gamma$ 的矩阵元极限在 $\mathcal D$ 上的压缩，$\|P_0\|_\infty\le c$。由[长矩形稿第 2 节](flat-rectangular.md#2-极限中的有界扰动)，$H^\Gamma$ 在固定乘积坐标上的作用趋零。$H$ 的算符范数本身趋零。为了记号统一，令 $P_1=P_0,\ P_2=0$。由 (2) 和有限维可分锥的闭性，$C_i-\delta I$ 在每个固定有限坐标矩形内可分，故 $C_i\succeq\delta I$。这里第一因子坐标在转置前后取共轭基。

定义 Hilbert–Schmidt 算符 $U_i=C_i^{-1}T_i$ 及正半定 Schur 补
$$
 G_i=I+F_i+P_i-U_i^* C_i U_i\succeq0.
$$
由近核条件，两类约束向量的极限张成
$$
 \mathcal L=\{(-U_1v,v):v\in L_1\},\qquad
 \mathcal L'=\{(-U_2v,v):v\in L_2\},\qquad L_i\subset\ker G_i .
$$
两个 $L_i$ 的维数分别等于各类条件数，因为核向量由第二个坐标唯一决定。

沿用平坦扰动稿的标准复高斯向量 $g$ 和压缩记号。随机算符和随机迹为
$$
 M(g)=\begin{pmatrix}
 B+\Delta_{Y_c}(g)&R_g&S_{\bar g}\\
 R_g^*&D&0\\
 S_{\bar g}^*&0&E
 \end{pmatrix},\qquad y(g)=t+:g^* A g: .
$$
$M(g)$ 几乎处处为迹类，迹范数可积，$\mathrm{Tr}\,M(g)\le y(g)$。其在以下两组向量的共同正交补上的压缩半正定，
$$
 (-U_{1,g}v,v,0)\quad(v\in L_1),\qquad
 (-U_{2,\bar g}w,0,w)\quad(w\in L_2).
 \tag{6}
$$
这里 $U_{1,g}=(\langle g|\otimes I)U_1$，另一项同理。证明是平坦扰动稿引理 2 的同一个 Gram 矩阵极限。转置侧约束的有限向量用 $\bar g$ 压缩，两种分散向量之间的交叉内积二阶矩趋零，而 (6) 在后两个直和分量上各自有独立坐标。因此联合 Gram 矩阵极限正定，可以同时作正交补投影。压缩到约束空间的迹收敛，其补空间上的迹只有非负损失。这里 $D,E$ 都为迹类。

最后，有限平方范数部分的迹配对收敛到
$$
 \lim\mathrm{Tr}(Y^0 X^\Gamma)=
 \mathrm{Tr}(Y_c K_0)+2\mathrm{Re}\,\mathrm{Tr}(R^*T_1+S^*T_2)
 +\mathrm{Tr}(DF_1)+\mathrm{Tr}(EF_2).
 \tag{7}
$$
两项实部中的迹分别在各自定义域上求，式中为两迹之和。确实，对 $Y^0$ 采用平坦扰动稿 (9) 的有限截断。第二个方向的截断删去左上角，按部分转置与 $X$ 配对，故核心项只计一次。有限矩阵元收敛后以 $\|X\|_2\le C$ 控制截断误差。

记
$$
 b=t-\mathbb E\mathrm{Tr}\,M(g)
   =t-\mathrm{Tr}\,B-\mathrm{Tr}\,D-\mathrm{Tr}\,E\ge0 .
$$
由[长矩形稿第 3 节引理](flat-rectangular.md#3-部分转置迹范数的剩余量)，
$$
 \limsup|\mathrm{Tr}(Y^0 H^\Gamma)-\mathrm{Tr}(DP_1)|\le c b. \tag{8}
$$
该引理的证明中，只需在构造每个行空间 $V_i$ 时再加入转置方向的约束在共轭行上的向量。这样两个行和它们所对应的共同补空间上的乘积向量满足 (5)，故所需二行块正性仍成立。原秩界中的约束数换成至多 $2r$，其余截断、迹与范数极限不变。

## 4. 从条件正性恢复一个局部块正算符

令
$$
 J_1=R U_1^*+U_1 R^*+U_1 D U_1^*,\qquad
 J_2=S U_2^*+U_2 S^*+U_2 E U_2^* .
$$
它们是迹类。定义 Hilbert–Schmidt 算符
$$
 V_0=Y_c+J_1+J_2^\Gamma,\qquad
 B_0=B+\mathrm{Tr}_A J_1+\mathrm{Tr}_A J_2 .
$$
这里不假定部分转置保持无限维迹类。对任意 $f$，向量
$(f,U_{1,g}^* f,U_{2,\bar g}^* f)$ 与 (6) 正交。将 $M(g)$ 拉回这组向量，得到
$$
 B_0+\Delta_{V_0}(g)\succeq0\quad\text{几乎处处}. \tag{9}
$$
这是由于 $J_1,J_2$ 对应的项为非中心化压缩，第二项用 $\bar g$ 等价于在 $g$ 处压缩 $J_2^\Gamma$。恒等式先在有限坐标上成立，再按二阶均值取极限。

给定 $k$，对 $g$ 前 $k$ 个坐标取条件期望，得到对每个 $z\in\mathbb C^k$ 都有
$$
 B_0-\sum_{i=1}^k(V_0)_{ii}
   +\sum_{i,l=1}^k\bar z_i z_l(V_0)_{il}\succeq0 .
$$
有限多项式的连续性使高斯几乎处处成立推出处处成立。分别取 $z=0$ 和让 $z$ 沿固定方向放大，得到
$$
 \sum_{i\le k}(V_0)_{ii}\preceq B_0,\qquad V_0\ \text{块正}.
$$
特别地 $B_0\succeq0$ 且
$$
 v_0:=\sum_{i,l}\langle i,l|V_0|i,l\rangle\le\mathrm{Tr}\,B_0 .
$$
用 $V_0$ 的有限坐标矩形压缩与相应的 $C_1-\delta I$ 配对，再让矩形穷尽全空间。非负对角和单调收敛，Hilbert–Schmidt 配对收敛，因此
$$
 \mathrm{Tr}\,B_0+\mathrm{Tr}(V_0 K_0)
 \ge (\mathrm{Tr}\,B_0-v_0)+\delta v_0\ge0 .
 \tag{10}
$$

另一方面，$D$ 在 $L_1^\perp$ 上的压缩非负，$E$ 在 $L_2^\perp$ 上的压缩非负。这直接由 (6) 得到。因为 $G_i$ 消灭 $L_i$，
$\mathrm{Tr}(DG_1),\mathrm{Tr}(EG_2)$ 都非负。展开定义并用 $C_i U_i=T_i$，由 (7)、(8) 及 $\mathrm{Tr}(Y^0 Z^\Gamma)<0$ 得
$$
 0\ge (1-c)b+
   \mathrm{Tr}\,B_0+\mathrm{Tr}(V_0 K_0)
       +\mathrm{Tr}(D G_1)+\mathrm{Tr}(E G_2)\ge0. \tag{11}
$$
例如第一个方向中 $\mathrm{Tr}(J_1 C_1)$ 等于
$2\mathrm{Re}\,\mathrm{Tr}(R^*T_1)+\mathrm{Tr}(D U_1^*C_1 U_1)$。第二个方向用 $\mathrm{Tr}(J_2^\Gamma K_0)=\mathrm{Tr}(J_2 K_0^\Gamma)$。两项平方形式正好与两个 Schur 补内的负项抵消。

因此 $b=0,\ v_0=0,\ B_0=0,\ V_0=0$。最后一式因每个有限压缩都是迹零块正算符，由[块迹范数界](joint-bound.md)成立。还得到
$$
 \mathrm{Tr}(Y^0 Z^\Gamma)\longrightarrow0 . \tag{12}
$$
这里 (11) 是这列数的下极限的下界与非正上界合用，故可得 (12)。

## 5. 极限算符在两个方向上的分解

继续对 $Y^0$ 工作。由 (9) 的左侧为零，$M(g)$ 在 (6) 正交补上的正半定压缩消灭全部向量 $(f,U_{1,g}^* f,U_{2,\bar g}^* f)$。分别与 $(0,v,0)$，$v\in L_1^\perp$，以及 $(0,0,w)$，$w\in L_2^\perp$，配对并取平方范数期望，
$$
 (R+U_1 D)|_{L_1^\perp}=0,\qquad
 (S+U_2 E)|_{L_2^\perp}=0 .
$$
所以 $R,S$ 都是迹类，因为其与迹类算符的差至多为有限秩。定义迹类算符
$$
 Y_1=\begin{pmatrix}-J_1&R\\R^*&D\end{pmatrix},\qquad
 Y_2=\begin{pmatrix}-J_2&S\\S^*&E\end{pmatrix}.
 \tag{13}
$$
它们分别在 $\mathcal L^\perp,(\mathcal L')^\perp$ 上有正半定压缩。确实，将第一项左右分别乘以
$\left(\begin{smallmatrix}I&U_1\\0&I\end{smallmatrix}\right)$ 及其伴随，得到
$$
 \begin{pmatrix}0&R+U_1D\\R^*+D U_1^*&D\end{pmatrix}.
$$
右乘所用的三角映射将 $\mathcal H\oplus L_1^\perp$ 双射到 $\mathcal L^\perp$，且上式在前一空间上的压缩非负。另一个方向相同。

将 (13) 的原方向与第二项的转置方向相加，恰好给出 $Y^0$ 的所有极限块。这里指左上块按 $Y_c=-J_1-J_2^\Gamma$ 合并，其余块各计一次。其边际及迹也全部由这两个算符恢复，精确地，
$$
 \begin{aligned}
 A&=-\mathrm{Tr}_B J_1-(\mathrm{Tr}_B J_2)^T,\qquad
 B=-\mathrm{Tr}_A J_1-\mathrm{Tr}_A J_2,\\
 t&=\mathrm{Tr}\,Y_1+\mathrm{Tr}\,Y_2 .
 \end{aligned} \tag{14}
$$
第二式由 $B_0=0$，第三式由 $b=0$。第一式由 $y(g)=\mathrm{Tr}\,M(g)$ 几乎处处成立得到，后者来自 $b=0$ 和逐点迹损失非负。具体地，左上压缩 $B+\Delta_{Y_c}(g)$ 等于 $-(J_1)_g-(J_2)_{\bar g}$。对迹类取随机压缩的迹得到对应边际的高斯二次型，可用有限秩截断及迹范数收敛验证。减去均值，利用中心化二次型的二阶矩等于系数矩阵的平方范数，便得 (14)。

## 6. 最优性条件排除全部残量

现在返回极小化后的 $Y$。由 (12) 及各被减项与相应正矩阵的配对非负，第二组即有限正极限本征值对应的每个单位向量也满足近核条件。每个方向上第一、二组合计的个数都严格小于 $r$。否则在原方向上有 $r$ 个正交归一向量 $u_i$ 满足
$$
 C^2\ge\|X^\Gamma\|_2^2\ge\sum_{i=1}^r\|X^\Gamma u_i\|^2
     \ge r(1-c-o(1))^2 ,
$$
矛盾。另一方向直接用 $X,H$ 得到同样结论。因此两个正项各有一个空位或一个趋零本征值。

设 $\mathcal G_1,\mathcal G_2$ 表示 $L(Y),L(Y)^\Gamma$ 在上述两个极限空间上的矩阵元极限。则
$$
 \mathcal G_1\preceq0,\quad \mathcal G_2\preceq0,\qquad
 \mathcal G_1\mathcal L=0,\quad \mathcal G_2\mathcal L'=0 .
 \tag{15}
$$
后两项由 (4) 得到。前两项可直接用空位证明。以 $P$ 为例，先删去其趋零本征项 $\lambda vv^*$（空位时取零），再加入任意 $s uu^*$，$s>0$，$\|u\|=1$。因 $\mathcal N(uu^*)\le2$，由极小性，
$$
 1\le \mathcal N(Y+\lambda vv^*-s uu^*)^2
 \le 1-2s\langle u,L(Y)u\rangle+4s^2+o(1)
$$
对固定 $s$ 一致成立。先取极限再令 $s\downarrow0$。对 $Q$ 同理，因为 $\mathcal N$ 在部分转置下不变。

为说明这些极限与 (13) 的关系，记 $Y$ 自身的极限数据为
$Y_{c,*}, R_*,D_*,S_*,E_*,A_*,B_*,t_*$。它们存在，因 $Y^0$ 只减去有界个本征值有界的项。对任一这样的单位向量序列 $u_j$，按极限构造写成固定坐标部分 $u_c$ 和分散部分 $u_d$。$u_j u_j^*$ 的原方向记录正是 $(u_c,u_d)$ 的投影，转置侧只留下固定坐标块的部分转置。两边际的 Hilbert–Schmidt 极限只用固定部分计算，迹则仍为 1，见[平坦扰动稿第 3 节](flat-exact.md#3-同时记录两种转置方向的极限)。因此从 $Y_i$ 中减去相应方向第二组的极限本征项，得到的两算符 $Y_{1,*},Y_{2,*}$ 仍按 (13) 后的合并规则和 (14) 给出 $Y$ 的全部数据。这里的合并规则只涉及矩阵块相加与边际、迹相加，无须对减后的矩阵重新构造 $J_i$。第二组的每个极限向量也由 (4) 被相应的 $\mathcal G_i$ 消灭。

明确写出第一个梯度极限，
$$
 \mathcal G_1=
 \begin{pmatrix}Y_{c,*}&R_*\\R_*^*&D_*\end{pmatrix}
 +\begin{pmatrix} A_*\otimes I+I\otimes B_*&0\\0&0\end{pmatrix}+t_* I .
$$
第二个将首项换成 $\left(\begin{smallmatrix}Y_{c,*}^\Gamma&S_*\\S_*^*&E_*\end{smallmatrix}\right)$，第二项用 $A_*^T$ 代替 $A_*$。这是因为局部紧算符张量单位算符在分散向量上的作用趋零，可先用有限秩逼近，再用最大 Schmidt 系数趋零。包括所有固定实现向量在内的矩阵元收敛由同一有限截断论证得到。

最后，由 (13)、(15) 及第二组项与梯度的配对为零，
$$
\begin{aligned}
 0&\ge\mathrm{Tr}(\mathcal G_1 Y_1)+\mathrm{Tr}(\mathcal G_2 Y_2)\\
  &=\mathrm{Tr}(\mathcal G_1 Y_{1,*})+\mathrm{Tr}(\mathcal G_2 Y_{2,*})\\
  &=\|Y_{c,*}\|_2^2+2\|R_*\|_2^2+\|D_*\|_2^2+
     2\|S_*\|_2^2+\|E_*\|_2^2+
     \|A_*\|_2^2+\|B_*\|_2^2+t_*^2=1 .
\end{aligned}
$$
首行只把负半定梯度与对应正交补上的非负压缩配对。倒数一步将两个左上块以 Hilbert–Schmidt 等距的部分转置合并，边际和迹用 (14) 的合并规则。最后一步用 $Y$ 的平方范数无损失及 $\mathcal N(Y)=1$。无损失可由 $Y^0$ 的截断结论减去有限个本征项得到，也可对 $Y$ 直接用同一证明，因为它满足包括全部本征项在内的至多 $2r$ 个乘积约束。矛盾。

## 7. 较小局部维数有界的情形

设子列上 $m$ 固定。取 $\epsilon>0$ 满足 $2m\epsilon<\min(\delta,1-c)/2$。把 $X$ 中本征值模至多 $\epsilon$ 的部分记作 $E$，余下 $X_0$ 的秩至多 $C^2/\epsilon^2$。对 $Z$ 取迹一块正分离见证 $W$。从包含 $X_0$ 的所有第二因子 Schmidt 方向的空间出发，按[局部噪声稿第 4 节](local-separability.md#4-第一因子有界但第二因子任意大时)用 $H$ 的所有块逐次扩张第二因子空间。初始维数至多 $1+m C^2/\epsilon^2$，每次至多扩大 $1+m^2$ 倍。

固定充分大的扩张次数 $J$，在前 $J$ 步中取一步，其新增局部投影 $R$ 满足 $\mathrm{Tr}(WR)\le1/J$。记扩张前的局部投影为 $Q$，$q=\mathrm{Tr}(WQ)\in[0,1]$。由该稿 (7)，$H$ 的交叉块与 $W$ 配对绝对值至多 $4c/\sqrt J$。$X_0$ 无交叉块。$E$ 的交叉项代价至多 $2m\epsilon$，用 $\|W\|_1\le m$ 即得。在 $Q$ 内由 (2) 贡献至少 $\delta q$，因为对固定 $J$，局部维数最终都不超过 $d_j$。补空间内由压缩见证迹范数至多 $m(1-q)$，贡献至少 $(1-c-m\epsilon)(1-q)$。故
$$
 \mathrm{Tr}(WZ)\ge \delta q+(1-c-m\epsilon)(1-q)-2m\epsilon-4c/\sqrt J>0
$$
对充分大的固定 $J$ 成立，矛盾。至此定理 1 得证。

## 8. 尚未覆盖的情形

$d(C,c,\delta)$ 由反证法得到。一般 APPT 谱可能在固定小局部空间上任意接近可分锥的边界，或要求 (1) 中的 $c$ 趋近于 1。定理没有排除这些情况，也没有给出一般 APPT 与绝对可分等价的结论。
