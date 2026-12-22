# APPT 态在可分球边界外的全维数统一保证

**后续结果。** [统一纯度界](uniform-purity.md)将定理 1 的 $\delta$ 提高到 $0.01$，另有[有理数复算](uniform-purity-check.py)。

本文为书面研究稿，未经独立评审或 Lean 形式化，不作优先权主张。研究对象是 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。[Kocupyr 的公开稿件](https://hexagonmath.org/2612.02322v2)给出在每个固定维数下存在正余量的结论。这里给出不依赖维数的显式常数，度量使用最优缩放后到单位阵的 Hilbert–Schmidt 距离。常数相当保守。

## 1. 结论及证明思路

令 $N=mn$，两边为任意有限复维数 $m,n\ge2$。用 $\Gamma$ 表示一个因子的部分转置，$\|\cdot\|_2$ 表示 Hilbert–Schmidt 范数。正半定矩阵在所有整体酉共轭下都是 PPT 时称为 APPT，在所有整体酉共轭下都可分时称为绝对可分。

**定理 1**　取 $\delta=10^{-26}$。若 $I+X$ 是 APPT，且 $\|X\|_2^2\le1+\delta$，则 $I+X$ 绝对可分。因而对迹一的 APPT 态 $\rho$ 有
$$
 \mathrm{Tr}\,\rho^2\le\frac1{N-1-\delta}
 \quad\Longrightarrow\quad\rho\ \text{绝对可分}. \tag{1}
$$
后一表述来自
$\min_{s>0}\|s\rho-I\|_2^2=N-1/\mathrm{Tr}\,\rho^2$。

**定理 2**　若 $I+X$ 仅为 PPT，但同时有 $\|X\|_\infty\le 9/10$ 和 $\|X\|_2^2\le 1+\delta$，则 $I+X$ 可分。

经典可分球的条件是 $\|X\|_2\le1$，下文也直接推出。式 (1) 中固定的是分母减去的正数，纯度本身增加约 $\delta/N^2$。本文没有证明任何维数下的整个 APPT 锥等于绝对可分锥。

证明的出发点是能检出反例的迹一块正算符 $W$ 必须极接近 $-X$。当 $W$ 的平方范数接近 1 时，我们证明下述两种情况足以覆盖所有可能。

* $W$ 或 $W^\Gamma$ 有接近 1 的正本征值，且本征向量远离乘积向量。扣掉相应本征项，余项的范数至多为其迹乘一个固定常数。这里检验 PPT 即可。
* $W$ 在一个乘积向量上的值接近 1。用两种方向上的交叉块构造一个纯态部分转置的整体酉共轭，使余项与主项的内积也很小。这里需要 APPT。

### 基本估计

称 $W$ 块正，若它在每个乘积向量上的二次型非负。按任何第一因子正交基分块，有
$$
 W_{ii}\succeq0,\quad d_i=\mathrm{Tr}\,W_{ii},\quad
 \|W_{ij}\|_1\le\sqrt{d_i d_j},\qquad
 \|W\|_2\le\mathrm{Tr}\,W . \tag{2}
$$
对固定 $y$，标量矩阵 $(y^*W_{ij}y)$ 半正定。对二阶主子式的不等式在任意酉矩阵的本征基上求和，得到 $|\mathrm{Tr}(U W_{ij})|\le\sqrt{d_i d_j}$，取上确界即得迹范数估计。按块平方求和得末式，详见[联合界](joint-bound.md)。交换因子仍成立。

由可分锥的对偶性，只需检验迹一的块正算符。记
$$
 H=\mathrm{Tr}_B W,\quad K=\mathrm{Tr}_A W,\qquad z=\mathrm{Tr}\,W^2 .
$$
$H,K$ 是迹一正半定矩阵。由 (2) 对任一指定首行求平方和有
$$
 \mathrm{Tr}_B W^2\preceq H,\qquad \mathrm{Tr}_A W^2\preceq K. \tag{3}
$$
若 $\mathrm{Tr}\,W(I+X)<0$，则 Cauchy–Schwarz 和 (2) 要求
$$
 1-\delta\le z\le1,\qquad \|W+X\|_2\le\sqrt\delta . \tag{4}
$$
当 $\|X\|_2\le1$ 时直接矛盾，给出上述可分球。令
$$
 p=\max_{\|e\|=\|f\|=1}\langle e f,W e f\rangle ,
$$
其中 $e f=e\otimes f$。每个对角块均至多为 $pI$。由
$1-z=\sum_{ij}(d_i d_j-\|W_{ij}\|_2^2)$，每项非负，故 $d_i^2-pd_i\le\delta$。特别地
$$
 \max(\|H\|_\infty,\|K\|_\infty)\le p+\sqrt\delta . \tag{5}
$$

## 2. 几条高斯估计

下文使用独立的标准复高斯向量。标量分量圆对称，模平方是均值 1 的指数变量。若 $M$ 是定矩阵，对独立的 $x,y$ 有
$$
 \mathbb E|x^*M y|^2=\|M\|_2^2,\qquad
 \mathbb E|x^* M y|^2 (x^*A x)\le 2\|M\|_2^2\,\mathrm{Tr}\,A\quad (A\succeq0).
 \tag{6}
$$
后式由配对给出 $\|M\|_2^2\,\mathrm{Tr}\,A+\mathrm{Tr}(MM^* A)$。变量可作共轭，必要时相应转置 $A$。

若 $V,D$ 分别是 $x,y$ 的双线性式或半双线性式，允许两式的共轭位置不同，记两系数矩阵的范数为 $a,b$，则
$$
 \mathbb E|V D|\ge ab/8 . \tag{7}
$$
确实，若 $a>0$，给定 $x$，$V$ 是一个复高斯标量，其方差与 $a^2$ 的比在适当酉基中为 $\sum p_i|x_i|^2$，$p_i\ge0,\sum p_i=1$。由对数凹性及 $\int_0^\infty e^{-t}\log t\,dt\ge-1$，先对 $y$、再对 $x$ 积分得 $\mathbb E\log |V|\ge\log a-1$。对 $D$ 同理，用 Jensen 不等式和 $e^{-2}>1/8$ 即得。零系数的情形显然。

还要用到形如 $F=(\langle y|)E(x\otimes y)$ 的三次式，其中 $E$ 从两个因子的张量积映到第二因子。此时
$$
 \|E\|_2\le(\mathbb E|F|^2)^{1/2}\le\sqrt{32}\,\mathbb E|F|. \tag{8}
$$
写成 $F=\sum x_i y^*E_i y$。第一步用 $\mathbb E|y^*M y|^2=\|M\|_2^2+|\mathrm{Tr}\,M|^2$。对 Hermitian 的 $M$，将二次型减去均值再对角化。若本征值为 $c_i$，中心四阶矩为 $3(\sum c_i^2)^2+6\sum c_i^4\le9(\sum c_i^2)^2$。由三角不等式加回均值，得 $\|y^* M y\|_{L^4}\le2\|y^*M y\|_{L^2}$。分解为实部和虚部，对两个平方在 $L^2$ 中用三角不等式，把这一界推广到任意 $M$。给定 $y$ 对 $x$ 取四阶矩，得 $2(\sum |y^* E_i y|^2)^2$。再用三角不等式积分即有 $\mathbb E|F|^4\le32(\mathbb E|F|^2)^2$，插值得 (8)。

## 3. 去掉正本征项后的线性估计

**引理 1**　设 $W$ 为迹一块正算符，$W\psi=\lambda\psi$，$\lambda>0$，$\|\psi\|=1$。置
$$
 Q=\psi\psi^*,\quad Y=W-\lambda Q,\quad t=1-\lambda,\quad y_0=\|Y\|_2 .
$$
记 $h$ 为 $\psi$ 最大 Schmidt 系数的平方。则
$$
 \begin{array}{ll}
 y_0\le40t,& h\le 1/8,\\
 y_0\le70000t,& 1/8\le h\le99/100 .
 \end{array} \tag{9}
$$
这是对迹亏损的一次界。仅由 $\|W\|_2\le1$ 得到的界是 $\sqrt{1-\lambda^2}$。

令 $A=\mathrm{Tr}_B Y,\ B=\mathrm{Tr}_A Y,\ U=\mathrm{Tr}_B Q,\ V=\mathrm{Tr}_A Q$。由 (3)，$A\succeq-\lambda t U,\ B\succeq-\lambda tV$，因为 $W^2=Y^2+\lambda^2 Q$。因此
$$
 \|A\|_1,\|B\|_1\le3t,\qquad Y\psi=0. \tag{10}
$$
在与 $\psi$ 正交的乘积向量上，$Y$ 非负。

### 3.1 分散的 Schmidt 系数

对第一因子取标准复高斯 $g$，记 $M_g=(\langle g|\otimes I)M(|g\rangle\otimes I)$。$Q_g$ 至多秩一，$Y_g$ 在 $Q_g$ 的核上半正定。置 $q=\mathrm{Tr}\,Q_g$。在 $Q_g$ 的像及核上分块，对半正定的核压缩使用平方和不超过迹平方，得
$$
 q\,\mathrm{Tr}(Y_g^2)
 \le q(\mathrm{Tr}\,Y_g)^2+2\mathrm{Tr}(Q_gY_g^2)
   -2(\mathrm{Tr}\,Y_g)\mathrm{Tr}(Q_gY_g).
$$
因 $|\mathrm{Tr}(Q_gY_g)|^2\le q\,\mathrm{Tr}(Q_gY_g^2)$，右端至多为
$2q(\mathrm{Tr}\,Y_g)^2+3\mathrm{Tr}(Q_gY_g^2)$。

以下 $\Gamma$ 取第一因子部分转置。展开三阶高斯配对，有
$$
\begin{aligned}
 \mathbb E q\,\mathrm{Tr}(Y_g^2)
 &=\mathrm{Tr}\,B^2+y_0^2+2\mathrm{Tr}[(U\otimes I)Y^2]
                  +2\mathrm{Tr}[(U\otimes B)Y]\ge y_0^2-6t y_0,\\
 \mathbb E\mathrm{Tr}(Q_gY_g^2)
 &=\mathrm{Tr}(VB^2)+\mathrm{Tr}[(I\otimes V)Y^2]
        +\mathrm{Tr}\big[Q^\Gamma(Y^\Gamma)^2\big]\le9t^2+2h y_0^2 .
\end{aligned}
$$
第二行的六个置换中，另两个对换含 $QY$ 或 $YQ$，另一个三轮换含 $QY^2$，均为零。用到 $\|Q^\Gamma\|_\infty=\|V\|_\infty=h$。第一行可直接将 $q=g^*Ug$ 插入二阶配对。由 Hölder，$\mathbb E q(\mathrm{Tr}\,Y_g)^2\le54t^2$，因为对任意 Hermitian 的 $L$ 有 $\|g^* Lg\|_{L^3}\le6^{1/3}\|L\|_1$。综上
$$
 (1-6h)y_0^2\le135t^2+6t y_0 .
$$
当 $h\le1/8$ 即得第一条界。

### 3.2 有一个较大的 Schmidt 系数

取 Schmidt 基，使 $\psi=\sqrt h(|00\rangle+r)$，其中 $r$ 在两个首方向的正交补的张量积内，记 $d=\|r\|$，则 $1/10\le d\le\sqrt7$。依次以 $00,01,10,11$ 标记四个子空间，1 表示对应首方向的整个正交补。置
$$
 l=Y_{00,00},\quad A_1=Y_{10,10},\quad B_1=Y_{01,01},
 \quad a=\mathrm{Tr}\,A_1,\quad b=\mathrm{Tr}\,B_1.
$$
两块 $A_1,B_1$ 均半正定，且由 (10) 得 $l+(a+b)/2\le3t$。定义
$$
 Jz=z-|00\rangle\langle r,z\rangle,\qquad Z=J^*YJ,\qquad z\in11.
$$
由 $Y\psi=0$ 得
$$
 \mathrm{Tr}\,Z=t+l/h-a-b. \tag{11}
$$
事实上 $Y_{00,11}r=-l$，故 $J$ 的两个交叉项共贡献 $2l$。

取 $x,y$ 在两边的正交补中，写 $z=x\otimes y,\ c=r^*z$。对任何 $s\ne0$，乘积向量
$$
 (s|0\rangle+x)\otimes(-c|0\rangle/s+y)
$$
与 $\psi$ 正交，因而在 $Y$ 上的二次型非负。令 $s=R e^{i\theta}$，其常数 Fourier 系数为
$$
 Z(z)+R^2 B_1(y)+R^{-2}|c|^2 A_1(x). \tag{12}
$$
括号表示二次型。对 $R$ 取下确界，得 $Z(z)+2|c|\sqrt{A_1(x)B_1(y)}\ge0$。对独立标准复高斯 $x,y$ 取期望，由 Cauchy–Schwarz 及 (11)，
$$
 0\le\mathrm{Tr}\,Z+2d\sqrt{ab}
 \le (1+3/h)t-\big(1+1/(2h)-d\big)(a+b).
$$
因括号系数为 $1+(d-1)^2/2$，有 $a+b\le25t$，且 $\mathrm{Tr}\,Z\le25t$。对 $t>0$，$Z+t rr^*+t^{-1}A_1\otimes B_1$ 块正，添加项的迹至多 $7t+625t/4<164t$。由 (2) 得 $\|Z\|_2\le353t$。若 $t=0$，由 $\|W\|_2\le1$ 已知 $Y=0$。

余下只需控制非对角块。令
$$
 D=Y_{01,10},\qquad E=Y_{01,\cdot}J,\qquad F=Y_{10,\cdot}J,\qquad
 e=y^*E z,\quad f=x^*F z .
$$
(12) 所在非负三角多项式的每个 Fourier 系数模长均至多为常数项，这由积分三角不等式得到。一次和二次系数的模长分别为
$$
 |R e-(c/R)\bar f|,\qquad |c|\,|y^*D x| .
$$
由 (6)，对 $R=1,2$，常数项的期望至多
$25t+4b+2d^2a\le375t$。将两次的一次系数按 $2: {-1}$ 作线性组合再除以 3，得 $\mathbb E|e|\le375t$。交换两个因子同理得 $\mathbb E|f|\le375t$。由 (8)，$\|E\|_2,\|F\|_2\le2250t$。对二次系数用 (7)，得 $d\|D\|_2/8\le375t$，故 $\|D\|_2\le30000t$。

映射 $L=\mathrm{diag}(I_{01},I_{10},J)$ 的像为 $\psi^\perp$，最小奇异值至少为 1。因 $Y\psi=0$，用 $L$ 的左逆可得 $\|Y\|_2\le\|L^*YL\|_2$。按这三个子空间将各块的范数相加，
$$
 \|Y\|_2\le a+b+\|Z\|_2+2(\|D\|_2+\|E\|_2+\|F\|_2)\le70000t.
$$
引理 1 得证。

## 4. 平方范数接近 1 时提取纯态方向

下文始终假定 (4)，分三段讨论 $p$。

### 4.1 小乘积期望

**引理 2**　若 $p<10^{-5}$，则 $W$ 和 $W^\Gamma$ 至少一个有本征值 $\lambda\ge1-3\cdot10^{-5}$，相应单位本征向量的最大 Schmidt 系数平方至多为 $1/8$。

证明。以下三阶估计在任意维数成立。记
$$
 S=\mathrm{Tr}\,W^3+\mathrm{Tr}[(W^\Gamma)^3].
$$
由 $W_g\succeq0$，三阶初等对称式非负，故
$$
 2\mathrm{Tr}(W_g^3)\ge3(\mathrm{Tr}\,W_g)\mathrm{Tr}(W_g^2)-(\mathrm{Tr}\,W_g)^3 .
$$
同[高斯压缩稿](gaussian-witness.md#3-随机压缩的二阶和三阶矩)，三阶配对给出
$$
\begin{aligned}
 \mathbb E\mathrm{Tr}(W_g^3)&=\mathrm{Tr}\,K^3+3\mathrm{Tr}[(I\otimes K)W^2]+S,\\
 \mathbb E(\mathrm{Tr}\,W_g)\mathrm{Tr}(W_g^2)
 &=\mathrm{Tr}\,K^2+z+2\mathrm{Tr}[(H\otimes K)W]+2\mathrm{Tr}[(H\otimes I)W^2],\\
 \mathbb E(\mathrm{Tr}\,W_g)^3&=1+3\mathrm{Tr}\,H^2+2\mathrm{Tr}\,H^3 .
\end{aligned}
$$
分别对两个因子作此运算再取平均，中间含 $W^2$ 的差项消去。由 $H\otimes K$ 可分，
$$
 S\ge(3z-1)/2+3\mathrm{Tr}[(H\otimes K)W]-\mathrm{Tr}\,H^3-\mathrm{Tr}\,K^3
 \ge(3z-1)/2-2(p+\sqrt\delta)^2 . \tag{13}
$$

设 $A=(W_+)^2,\ B=((W^\Gamma)_+)^2$，下标加号表示正部。置
$$
 s=\mathrm{Tr}(W A)+\mathrm{Tr}(W^\Gamma B)\ge S,\qquad
 \lambda=\max(\lambda_{\max}(W),\lambda_{\max}(W^\Gamma)).
$$
对任意正半定 $A,B$，取第一因子部分转置时，
$$
 |\mathrm{Tr}(AB^\Gamma)|\le\mathrm{Tr}[(\mathrm{Tr}_A A)(\mathrm{Tr}_A B)] .
$$
按谱分解只需证明 $A=uu^*,B=vv^*$。写 $u_i,v_i$ 为对应行，则左侧为 $\big|\sum_{ij}\langle u_i,v_j\rangle\langle v_i,u_j\rangle\big|$，用 Cauchy–Schwarz 即得。由 (3) 对 $W,W^\Gamma$ 应用，两边第二因子边际均为 $K$，上界至多为 $\mathrm{Tr}\,K^2$。于是
$$
 s^2=\big(\mathrm{Tr}\,W(A+B^\Gamma)\big)^2
 \le z(\lambda s+2\mathrm{Tr}\,K^2).
$$
由 (5)、(13)，$s>1-10^{-9}$，故 $\lambda\ge s/z-2(p+\sqrt\delta)/s>1-3\cdot10^{-5}$。对取到它的矩阵用 (3)，$\lambda^2 h\le\|K\|_\infty$，即得所需 Schmidt 界。证毕。

### 4.2 一个达到最大乘积期望的方向

以下取达到 $p$ 的乘积向量为 $|00\rangle$，仍用 $00,01,10,11$ 表示四个子空间。分别固定一个因子，另一个因子必须是相应压缩的最大本征向量。因此可写
$$
 W=\begin{pmatrix}
 p&0&0&v^*\\
 0&B&D&E\\
 0&D^*&A&F\\
 v&E^*&F^*&C
 \end{pmatrix}.
$$
$A,B$ 正半定，$C$ 块正。置
$$
 \alpha=\mathrm{Tr}\,A,\quad \beta=\mathrm{Tr}\,B,\quad
 m_0=\alpha+\beta,\quad \gamma=\mathrm{Tr}\,C=1-p-m_0,\quad
 a=\|v\|,\quad b=\|D\|_2.
$$
本节的 $A,B$ 只表示这些块。取第二因子部分转置，令 $w$ 为 $(W^\Gamma)_{11,00}$，则 $\|w\|=b$。选择哪一个因子转置不影响平方范数或本征值。

由 (2)，对角块 $\mathrm{diag}(p,B)$ 对 $1-z$ 的贡献至少为 $2p\beta$，交换因子同理。因此 $m_0\le\delta/p$。按第一因子逐块求和、在第二因子限于正交补，得 $\|E\|_2^2\le\beta\gamma$。交换因子得 $\|F\|_2^2\le\alpha\gamma$。再由 $\|C\|_2\le\gamma$，
$$
 z\le p^2+(1-p)^2+2(a^2+b^2),\qquad
 a^2+b^2\ge p(1-p)-\delta/2 . \tag{14}
$$

对正交补中任意 $x,y$，置 $z_1=x\otimes y,\ V=v^*z_1,\ L=y^*D x$。用 $(s|0\rangle+x)\otimes(u|0\rangle+y)$ 检验 $W$。同时把 $s,u$ 变号取平均，去掉 $E,F$ 项。选两相位使 $\bar s\bar u V,\bar s u L$ 同时实且非正，再对模长之比及乘积取最优，得
$$
 |V|+|L|\le\sqrt{p C(z_1)}+\sqrt{A(x)B(y)} . \tag{15}
$$
确实，除以 $2|su|$ 后，$p|su|^2+C(z_1)$ 给出第一根号，$|s|^2B(y)+|u|^2A(x)$ 给出第二根号。由 (7) 和 $L^2$ 三角不等式，
$$
 a^2+b^2+ab/4\le(\sqrt{p\gamma}+\sqrt{\alpha\beta})^2. \tag{16}
$$

还需一个直接的块逼近。对 $M=\max(a^2,b^2)$，若 $M=a^2$，令 $C_0=vv^*/p$，若 $M=b^2$，令 $C_0=(ww^*)^\Gamma/p$。则
$$
 \|C-C_0\|_2\le \gamma-M/p+2m_0(M/p+1/(4p)). \tag{17}
$$
必要时先将 $W$ 换为 $W^\Gamma$ 使第一种情形成立，最后再转置回来。若 $m_0=0$，由 (15) 知 $C-C_0$ 块正。若 $m_0>0$，则
$$
 C-C_0+m_0 C_0+(p m_0)^{-1}A\otimes B
$$
块正。事实上由 (15) 可得 $p C(z_1)\ge |V|^2-2|V|\sqrt{A(x)B(y)}$，再用二次不等式。所加项的迹至多为 $m_0(M/p+1/(4p))$。应用 (2) 和三角不等式即得 (17)。

### 4.3 中间区间

若 $10^{-5}\le p<0.98$，由 (14)、(16) 得
$$
 ab/4\le\delta/2+\sqrt{p\gamma}\,m_0+m_0^2/4\le2\delta/p.
$$
因此 $\min(a^2,b^2)\le 8\delta/p$，$M\ge p(1-p)-9\delta/p$。由 (16) 也有 $M\le1$。必要时取部分转置使 $a^2=M$，记此方向的矩阵为 $\widetilde W$。由 (17) 得
$$
 \|C-vv^*/p\|_2\le 12\delta/p^2 .
$$
在 $00\oplus11$ 上，$\widetilde W$ 的压缩与向量 $\sqrt p\,|00\rangle+v/\sqrt p$ 的外积只在 $11$ 块相差上式的误差。故
$$
 \lambda_{\max}(\widetilde W)\ge p+M/p-12\delta/p^2\ge1-21\delta/p^2>1-10^{-13}.
$$
扣去此本征项后余项范数至多 $\sqrt{1-\lambda^2}<10^{-6}$。$\widetilde W$ 的最大乘积期望仍为 $p$，而本征项的最大乘积期望为 $\lambda h$。因此 $h\le(p+10^{-6})/\lambda<0.99$。

### 4.4 前两段的结论

在 $p<0.98$ 的两种情形中，把 $W$ 或 $W^\Gamma$ 写成 $\lambda Q+Y$。若取部分转置，同时把 $X$ 换为同方向的部分转置。用波浪号指所选方向，则 $I+\widetilde X\succeq0$，$\|\widetilde X+\widetilde W\|_2\le\sqrt\delta$。令 $t=1-\lambda$。由引理 1，$p<10^{-5}$ 时可用 $C_1=40,\ t\le3\cdot10^{-5}$，中间区间可用 $C_1=70000,\ t\le10^{-13}$。两种情形均有
$$
 \mathrm{Tr}\,Y(I+\widetilde X)
 \ge t-\|Y\|_2^2-\sqrt\delta\|Y\|_2
 \ge t(1-C_1^2 t-C_1\sqrt\delta)\ge0,
$$
其中用到 $YQ=0$。另一个正半定项也与 $I+\widetilde X$ 配对非负，矛盾。若 $\|X\|_\infty\le9/10$，由 (4) 有 $p\le9/10+\sqrt\delta$，故定理 2 到此已经得证。

## 5. 大乘积期望与两个交叉块

最后设 $p\ge0.98$，沿用第 4.2 节原始方向的记号。以下步骤使用 APPT 性质。

令
$$
 q=p+a^2/p,\qquad t=1-q-b^2/q .
$$
由 (16)，
$$
\begin{aligned}
 t&\ge 1-p-(a^2+b^2)/p\\
 &\ge m_0(1-\sqrt{\gamma/p}-m_0/(4p))+ab/(4p)
 \ge 4m_0/5+ab/(4p) .
\end{aligned} \tag{18}
$$
因此 $0\le t\le0.02$。由 (14) 得
$$
 t=1-p-(a^2+b^2)/p+a^2b^2/(p^2q)
 \le \delta/(2p)+16t^2/q,
$$
所以 $t\le\delta$，这里用 $16t/q\le0.32/0.98$。同时
$$
 \gamma-M/p\le t+\min(a^2,b^2)/p\le5t,\qquad M/p\le1-p\le0.02.
$$
最后一项由 (18) 得到。式 (17) 给出 $\|C-C_0\|_2\le8t$，因而
$$
 \left\|C-\frac{vv^*}{p}-\frac{(ww^*)^\Gamma}{q}\right\|_2\le13t . \tag{19}
$$
当 $M=a^2$，第二个减项的范数至多 $4t$。当 $M=b^2$，第一个减项的范数至多 $4t$，改变分母的误差为 $a^2 b^2/(p^2 q)\le16t^2/q\le t$。

### 5.1 单边交叉块

这里还需要 $\|E\|_2,\|F\|_2$ 关于 $t$ 的一次界。先选取 $a^2=M$ 的方向作推导。部分转置只对相应的块重排指标或取共轭，保留这两个范数。

用第 4.2 节的 $x,y,V,L$，在乘积向量中取 $s=R e^{i\theta},\ u=-V/(ps)$。此时 $p|su|^2+2\mathrm{Re}(\bar s\bar u V)=-|V|^2/p$。常数 Fourier 系数是
$$
 C(z_1)-|V|^2/p+R^2 B(y)+R^{-2}|V|^2 A(x)/p^2 .
$$
$L$ 项只产生二次谐波。与第 3.2 节同样，一次系数为
$R\,y^*E z_1-(V/(pR))\,\overline{x^*F z_1}$。
由 (6)，在 $R=1,2$ 时常数项期望至多
$$
 \gamma-M/p+4\beta+2M\alpha/p^2\le 11t .
$$
用两次的一次系数消去 $F$ 项，再用 (8) 得 $\|E\|_2\le66t$。交换因子同理 $\|F\|_2\le66t$。

### 5.2 使两个方向共用一个正本征值

构造向量
$$
 \xi=\sqrt q\,|00\rangle+w/\sqrt q,\qquad
 \chi=\sqrt p\,|00\rangle+v/\sqrt p .
$$
$\|\chi\|^2=q$。取一个整体酉 $U_0$，在 $00\oplus11$ 内把 $|00\rangle$ 送到 $\chi/\sqrt q$，在 $01\oplus10$ 上取恒等。定义
$$
 D_0=U_0(\xi\xi^*)^\Gamma U_0^*,\qquad R_0=W-D_0 .
$$
在部分转置后，$\xi$ 的交叉项恰好给出 $01,10$ 之间的块 $D,D^*$，不受上述酉变换影响。$q|00\rangle\langle00|$ 则成为 $\chi\chi^*$。

还要控制酉变换对 $(ww^*)^\Gamma/q$ 的作用。可在 $|00\rangle$ 与 $v$ 的平面内选标准实旋转，其他方向取恒等，$v=0$ 时无须旋转。于是
$$
 \|U_0-I\|_\infty=\sqrt{2-2\sqrt{p/q}}\le\frac{\sqrt2\,a}{\sqrt{pq}} .
$$
故这一项改变的 Hilbert–Schmidt 范数至多
$$
 2\|U_0-I\|_\infty b^2/q
 \le\frac{2\sqrt2\,a b^2}{q\sqrt{pq}}\le2t ,
$$
最后用 $ab\le4pt,\ b^2/p\le0.02,\ q\ge p\ge0.98$。为保持首行恰为零，先取辅助算符
$$
 D_1=\chi\chi^*+\frac{(ww^*)^\Gamma}{q}
       +\big(\text{块 }D,D^*\text{ 放在 }01,10\text{ 之间}\big).
$$
令 $R_1=W-D_1$，则 $\mathrm{Tr}\,R_1=\mathrm{Tr}\,R_0=t$。$R_1$ 在 $00$ 的行列及 $01,10$ 之间均为零，由 (19) 及单边交叉块估计，$\|R_1\|_2\le300t$。而 $\|R_0-R_1\|_2\le2t$。

对 $R_1$ 有
$$
 \mathrm{Tr}(W R_1)\le (300t)^2+13t(a^2/p+b^2/q)
 \le 90000t^2+0.26t .
$$
对 $D_1-D_0$，利用 $\|W-p|00\rangle\langle00|\|_2\le\sqrt{1-p^2}\le1/5$。其在 $00$ 处的对角元绝对值至多
$$
 \frac{b^2}{q}(1-p/q)=\frac{a^2 b^2}{p q^2}\le 17t^2 .
$$
所以
$$
 \mathrm{Tr}(W R_0)\le90017t^2+0.66t .
$$
由 (4)，$\mathrm{Tr}\,R_0(I+X)\ge t(1-0.66-90017t-302\sqrt\delta)\ge0$。另一方面，
$$
 \mathrm{Tr}\,D_0(I+X)
 =\langle \xi,(U_0^*(I+X)U_0)^\Gamma \xi\rangle\ge0
$$
由 APPT 成立。与反例的严格负配对矛盾，至此证明所有满足条件的 $I+X$ 可分。任意整体酉共轭后仍满足同样条件，故绝对可分。定理 1 得证。

## 6. 适用边界

本稿的常数只用于给出严格、统一的正余量。若 $I+X$ 满足 PPT 而未假定 APPT，第 5.2 节最后的整体酉变换可能不保持 PPT，故第 5 节没有给出普通 PPT 的同一结论。定理 2 则完全避开这一步。两条定理均不依赖对维数增长速率的任何限制，也没有使用有限维枚举。
