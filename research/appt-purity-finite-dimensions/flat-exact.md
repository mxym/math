# 受限平方范数下，算符范数足够小的 PPT 扰动可分

本文给出一个关于普通 PPT 的渐近可分性定理，并应用于 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。本文为书面研究草稿，未经独立评审或形式化验证，不作优先权主张。证明只用有限维随机压缩和取子列，使用可分 Hilbert 空间整理极限，不假设无限维锥的对偶定理。

## 1. 结论

**定理 1**　对每个有限 $C>0$，存在 $\eta(C)>0$，使得在任意有限复二体维数下，
$$
 \|X\|_2\le C,\qquad \|X\|_\infty\le\eta(C),\qquad I+X\ \text{为 PPT}
 \quad\Longrightarrow\quad I+X\ \text{可分}. \tag{1}
$$
$\|\cdot\|_2$ 是 Hilbert–Schmidt 范数，$\|\cdot\|_\infty$ 是算符范数。$X$ 是任意 Hermitian 矩阵，可同时有正负本征值。不要求 $I+X$ 的部分转置有严格正的下界。

**推论 1**　若一列 APPT 算符写作 $I+X_j$，其中 $\sup_j\|X_j\|_2<\infty$ 且 $\|X_j\|_\infty\to0$，则从某项起全部绝对可分。事实上可对每个整体酉方向使用同一个 $\eta(C)$。

**推论 2**　对任意固定 $c<\infty$，在 $2\le m\le n\le cm$ 的尺寸中，存在 $\xi(c)>0$，使得若 $Z$ 是 APPT 且 $\|Z-I\|_\infty\le\xi(c)$，则 $Z$ 绝对可分。由[谱截断引理](flat-spectra.md)，可按第 $mn-m(m+1)/2+1$ 个本征值重新定标，得到
$$
 Z/u=I+B+Y,\qquad \|B\|_\infty\le2/(m-1),\quad \|Y\|_2\le\sqrt{24}.
$$
于是 $\|B+Y\|_2\le4\sqrt c+\sqrt{24}$，且若 $\|Z-I\|_\infty\le\xi<1$，则 $\|B+Y\|_\infty\le2\xi/(1-\xi)$。由定理 1 即得结论。该推论只在这里使用长宽比条件。

[先前的高斯逼近](gaussian-witness.md)在 (1) 的极限条件下允许再加 $o(1)I$。[二值谱稿](two-level.md)对同号扰动且平方范数至多 $2+10^{-14}$ 给出了显式选取过程。本文去掉了额外白噪声，并允许任意固定的平方范数上界，代价是 $\eta(C)$ 只由反证法得到。

### 证明策略

若有一列反例，写 $T_j=X_j^\Gamma$，其中 $\Gamma$ 始终取第一因子部分转置。$I+T_j\succeq0$。可分锥分离并取部分转置，给出块正的 $Y_j$ 使
$$
 \mathrm{Tr}\,Y_j(I+T_j)<0 . \tag{2}
$$
由谱分解可知，$T_j$ 只有有界个本征值能趋于 $-1$。我们将证明可以从 $Y_j$ 提取一个正本征项，其单位本征向量 $u_j$ 满足 $\|(I+T_j)u_j\|\to0$。减去此项仍有 (2)，但可能丢失块正性。关键是新的矩阵仍在与所取向量正交的乘积向量上非负。下文在这种较弱的条件下反复提取，每次得到一个新的正交方向，导致矛盾。

## 2. 条件非负性和小算符范数的余项

称 $Y$ 在子空间 $L$ 的正交补上条件块正，若它在所有属于 $L^\perp$ 的乘积向量上有非负二次型。这里 $Y$ 为 Hermitian。设 $r=\dim L$。定义
$$
 A=\mathrm{Tr}_B Y,\quad B=\mathrm{Tr}_A Y,\quad t=\mathrm{Tr}\,Y,\qquad
 \mathcal N(Y)^2=\|Y\|_2^2+\|A\|_2^2+\|B\|_2^2+t^2 .
$$
对第一因子取独立标准复高斯分量组成的向量 $g$，写
$$
 Y_g=(\langle g|\otimes I)Y(|g\rangle\otimes I),\quad
 \Delta_Y(g)=Y_g-B,\qquad u_g=(\langle g|\otimes I)u .
$$
配对四个高斯分量即得
$$
 \mathbb E\Delta_Y=0,\quad
 \mathbb E\|\Delta_Y\|_2^2=\|Y\|_2^2,\quad
 \mathbb E(\mathrm{Tr}\,Y_g)^2=t^2+\|A\|_2^2 .
 \tag{3}
$$
特别地，$\mathbb E\mathrm{Tr}(Y_g\Delta_R)=\mathrm{Tr}(YR)$。由条件块正性，$Y_g$ 在 $\{u_g:u\in L\}^\perp$ 上半正定，至多有 $r$ 个负本征值。故
$$
 \|Y_g\|_1\le|\mathrm{Tr}\,Y_g|+2\sqrt r\,\|Y_g\|_2,\qquad
 (\mathbb E\|Y_g\|_1^2)^{1/2}\le(1+2\sqrt r)\mathcal N(Y).
 \tag{4}
$$
交换两因子也成立。对压缩取期望，得 $\|A\|_1,\|B\|_1\le(1+2\sqrt r)\mathcal N(Y)$。

**引理 1**　设 $Y_j$ 具有上述条件块正性，$r$ 固定且 $\mathcal N(Y_j)\le1$。若 Hermitian 的 $R_j$ 满足
$$
 \sup_j\|R_j\|_2<\infty,\qquad
 \|R_j\|_\infty+\|R_j^\Gamma\|_\infty\to0 ,
$$
则 $\mathrm{Tr}(Y_j R_j)\to0$。

**证明。** 先设 $\|\mathrm{Tr}_A R_j^2\|_\infty\to0$。省略序号，令 $K=\mathrm{Tr}_A R^2$。有
$$
 \mathbb E\mathrm{Tr}\,\Delta_R^4
 \le 3\mathrm{Tr}\,K^2+\mathrm{Tr}\,R^4+\mathrm{Tr}[(R^\Gamma)^4]
       +4\sqrt{\mathrm{Tr}\,R^4\ \mathrm{Tr}[(R^\Gamma)^4]}. \tag{5}
$$
具体地，把 $\Delta_R=\sum_{ij}(\bar g_i g_j-\delta_{ij})R_{ij}$ 的四次迹配对。因已中心化，只保留四个位置上没有不动点的置换。每个置换 $\pi$ 的项为
$\sum\mathrm{Tr}(R_{i_1 i_{\pi(1)}}\cdots R_{i_4 i_{\pi(4)}})$。三个双对换中有两个给出 $\mathrm{Tr}\,K^2$，另一项为
$\sum_{ijab}\mathrm{Tr}(R_{ij} R_{ab} R_{ji} R_{ba})$，对两个相邻块的乘积用 Cauchy–Schwarz 得同样上界。六个四轮换中，顺逆循环各给出上式一个四次迹，另四个由循环移位互变。其中 $(1243)$ 的项等于
$\sum_{il}\mathrm{Tr}((R^2)_{il}((R^\Gamma)^2)_{il})$，故有 (5)。

由 (5) 和假设，$\mathbb E\|\Delta_R\|_\infty^2\to0$。结合 (3)、(4) 的迹范数估计即证此情形。

一般情形，取 $P$ 为 $K$ 的前 $q$ 个本征方向投影，在第一因子补恒等。令 $q$ 趋于无穷而 $q(\|R\|_\infty^2+\|R^\Gamma\|_\infty^2)\to0$，维数不足时取整个空间。分解为
$$
 R_0=(I-P)R(I-P),\qquad R_1=R-R_0 .
$$
两项及其部分转置的算符范数均趋零。$\mathrm{Tr}_A R_0^2$ 的算符范数至多为 $\|R\|_2^2/(q+1)$，因为 $R_0^2\preceq(I-P)R^2(I-P)$。另一方面，
$$
 \|\mathrm{Tr}_B R_1^2\|_\infty\le q(\|R\|_\infty^2+\|R^\Gamma\|_\infty^2).
$$
确实，固定第一因子单位向量 $x$，在第二因子按 $P$ 的基对 $\|R_1(x\otimes e_i)\|^2$ 求和。输入指标属于 $P$ 的由第一项控制。其余输出指标必须属于 $P$，将第二因子分块转置后由第二项控制。两种部分转置只相差全转置，范数相同。于是对 $R_1$ 交换因子用已证情形，得到引理。证毕。

## 3. 同时记录两种转置方向的极限

本节详述紧性步骤。以下沿子列工作，仍用 $j$ 标记。允许在两个因子补零，使维数趋于无穷。对矩阵 $T_j$ 补零就是对 $I+T_j$ 补恒等，对 $Y_j$、$L_j$ 和各向量补零。条件块正性保留，因为局部投影将乘积向量送到乘积向量或零且保留与补零向量的内积。

假设
$$
 \|T_j\|_2\le C,\quad \|T_j^\Gamma\|_\infty\to0,\quad I+T_j\succeq0,\qquad
 \mathcal N(Y_j)=1 .
$$
$L_j$ 有固定数目 $r$ 的正交单位基 $u_{aj}$，$Y_j$ 在其正交补上条件块正。记 $A_j,B_j,t_j$ 如第 2 节。

### 3.1 向量空间

把各矩阵 $T_j,Y_j,Y_j^\Gamma$ 的本征值分别按模降序排列。取子列使每个固定位置的本征值有极限。第 $k$ 个本征值的模至多为相应 Hilbert–Schmidt 范数除以 $\sqrt k$。收集以下可数组向量序列。

* 在原方向，取 $T_j,Y_j$ 中极限本征值非零的所有单位本征向量和 $u_{aj}$。
* 在转置方向，取 $Y_j^\Gamma$ 中极限本征值非零的所有单位本征向量。

选取局部正交坐标，在转置方向对第一因子使用共轭坐标。可使所收集的每个序列中每个固定位置的 Schmidt 单位向量都在各自的 $\ell^2$ 中按范数收敛，并同时使 $A_j,B_j$ 中按模降序的本征基逐个收敛。做法是把两边要保留的局部向量分别列成可数表，转置方向的第一因子先共轭。令每张表前 $k$ 个向量落在坐标前 $k$ 维，按表逐个扩大张成空间即可。然后用有限维紧性和对角取子列。取子列还可使 $t_j\to t$，并使 $A_j,B_j$ 的各个本征值收敛。由 (4) 的迹范数界，本征值平方和的尾部一致趋零，因此
$$
 A_j\longrightarrow A,\quad B_j\longrightarrow B
 \quad\text{在 Hilbert–Schmidt 范数下成立}. \tag{6}
$$
这里不假定迹收敛到极限算符的迹。

记固定坐标空间 $\mathcal H=\mathcal A\otimes\mathcal B$，其中 $\mathcal A=\mathcal B=\ell^2$。每个收集的向量 $v_j$ 都有坐标弱极限 $v_c\in\mathcal H$，其差 $v_j-v_c$ 的最大 Schmidt 系数趋于零。为证这一点，只取前 $k$ 个 Schmidt 项，令各系数也逐个收敛。这部分按范数收敛，余下的系数矩阵算符范数至多 $1/\sqrt{k+1}$。先取极限再令 $k$ 趋于无穷即可。比较不同维数时一律在固定坐标中补零。

在每个方向分别取子列，使所有差向量两两内积收敛。其极限 Gram 矩阵给出一个可分 Hilbert 空间，原方向记 $\mathcal D$，转置方向记 $\mathcal E$。具体地，给形式线性组合赋予该内积，商去零范数部分后完备化。把 $v_j$ 表为极限向量 $v=(v_c,v_d)$，在相应的
$\mathcal H\oplus\mathcal D$ 或 $\mathcal H\oplus\mathcal E$ 中，同一方向的内积均收敛到这些向量的内积。无需在 $\mathcal D$ 和 $\mathcal E$ 之间指定内积。

为实现 $\mathcal D,\mathcal E$ 的基，分别从差向量序列作有限线性组合和 Gram–Schmidt 正交化。在极限中按序跳过线性相关项，用相同有限系数在第 $j$ 个空间中实现。对每个有限组，所得向量渐近正交归一且最大 Schmidt 系数趋零。必要时把固定坐标向量截到实际维数内，造成的范数误差趋零。与每个固定坐标向量的内积也趋零。以下称为基的实现。

### 3.2 矩阵及其有限截断

在每个方向用非零极限本征值及对应的极限向量定义 Hilbert–Schmidt 算符。同一矩阵的这些极限向量正交归一，平方可和性来自有限部分的一致界。记
$$
 \mathcal T=\begin{pmatrix}0&T\\T^*&F\end{pmatrix},\quad
 \mathcal Y=\begin{pmatrix}Y_c&R\\R^*&D\end{pmatrix}
 \quad\text{在 }\mathcal H\oplus\mathcal D,
 \qquad
 \mathcal Y'=\begin{pmatrix}Y_c^\Gamma&S\\S^*&E\end{pmatrix}
 \quad\text{在 }\mathcal H\oplus\mathcal E . \tag{7}
$$
这些算符分别来自 $T_j,Y_j,Y_j^\Gamma$。任意固定有限个本征项之外的算符范数一致地由上述 $1/\sqrt k$ 界控制，因此取任意两组已实现的向量作矩阵元时极限恰由 (7) 给出。这说明 $I+\mathcal T\succeq0$。固定坐标中的部分转置只重排矩阵元，故第三个算符的左上块如式所示，而第一个左上块因 $\|T_j^\Gamma\|_\infty\to0$ 为零。

下面给出用 (7) 估计整列矩阵的细节。将 $\mathcal H$ 截到两个因子的前 $k$ 个坐标，将 $\mathcal D,\mathcal E$ 分别截到前 $k$ 个基向量，维数不足时取全部。对固定 $k$ 的有限矩阵，按上述基的实现把每个外积送回第 $j$ 个有限系统。

* 原方向截断 $\mathcal Y$ 并实现，记为 $U_{kj}$。
* 转置方向截断 $\mathcal Y'$，将左上块换为零后实现，记为 $V_{kj}$。
* 置 $D_{kj}=U_{kj}+V_{kj}^\Gamma$。

若向量 $a,b$ 的最大 Schmidt 系数为 $s_a,s_b$，则
$\|(ab^*)^\Gamma\|_\infty=s_a s_b$。分别取 Schmidt 分解可见，部分转置后的矩阵在两套正交乘积基之间的奇异值为两列 Schmidt 系数的两两乘积。因此固定截断中只要有一端来自 $\mathcal D$ 或 $\mathcal E$，相应外积在相反方向的算符范数就趋零。

由此
$$
 \lim_{k\to\infty}\limsup_j
 \big(\|Y_j-D_{kj}\|_\infty+\|(Y_j-D_{kj})^\Gamma\|_\infty\big)=0. \tag{8}
$$
详细地，在原方向忽略算符范数趋零的 $V_{kj}^\Gamma$。将 $Y_j$ 先按本征值截到固定的前 $l$ 项，剩余算符范数至多 $1/\sqrt{l+1}$。此有限和与 $U_{kj}$ 之差的算符范数收敛到对应极限有限和之差的范数，因为所需的有限 Gram 矩阵收敛。取 $l\to\infty$ 后再取 $k\to\infty$ 即得所述界。在转置方向，$U_{kj}$ 只留下固定坐标块的部分转置，它与 $V_{kj}$ 合成第三个算符的完整截断。论证相同。

令
$$
 b_*=\|Y_c\|_2^2+2\|R\|_2^2+\|D\|_2^2+2\|S\|_2^2+\|E\|_2^2 .
$$
对固定 $k$，$\|D_{kj}\|_2^2$ 及 $\mathrm{Tr}(Y_jD_{kj})$ 的极限均为上述右边用截断块代入的值 $b_k$。前者的交叉内积趋零，因为 $U_{kj}$ 固定有限秩、迹范数有界，$\|V_{kj}^\Gamma\|_\infty\to0$。后者直接用矩阵元收敛。取子列使 $\|Y_j\|_2^2$ 有极限，沿 (8) 取足够慢的 $k=k(j)\to\infty$ 使两个极限都达到 $b_*$ 且 (8) 中两误差趋零。第 2 节引理 1 对 $Y_j-D_{k(j)j}$ 适用，因此
$$
 \lim_j\|Y_j\|_2^2=b_*,\qquad
 \lim_{k\to\infty}\limsup_j\|Y_j-D_{kj}\|_2=0 . \tag{9}
$$
换言之，两个方向的截断加起来没有遗漏平方范数。又因 $T_j$ 的平方范数有界，在与 $T_j$ 配对时可先用相同有限截断，转置项因 $\|T_j^\Gamma\|_\infty\to0$ 没有贡献。故
$$
 \lim_j\mathrm{Tr}(Y_j T_j)=\mathrm{Tr}(\mathcal Y\mathcal T)
 =2\mathrm{Re}\,\mathrm{Tr}(R^*T)+\mathrm{Tr}(DF). \tag{10}
$$

## 4. 条件块正性的随机压缩极限

现假定 $Y_j L_j=0$ 且 $\|(I+T_j)u_{aj}\|\to0$。由第 3 节，在原方向 $L_j$ 对应一个 $r$ 维空间 $\mathcal L$，有
$$
 \mathcal Y\mathcal L=0,\qquad \mathcal L\subset\ker(I+\mathcal T).
$$
令
$$
 G=I+F-T^*T\succeq0,\qquad
 \ker(I+\mathcal T)=\{(-T v,v):v\in\ker G\},\qquad
 \mathcal L=\{(-T v,v):v\in L_1\}. \tag{11}
$$
这是以单位块作 Schur 补，$L_1$ 为 $\ker G$ 的一个 $r$ 维子空间。尤其是 $\mathcal L$ 的第二坐标线性无关，条件约束在随机压缩下不会降秩。

固定一列独立标准复高斯 $g_i$，在第 $j$ 个问题中取前面相应数目的分量。对 $M:\mathcal D\to\mathcal H$ 为 Hilbert–Schmidt 的情形，记
$$
 M_g=(\langle g|\otimes I)M:\mathcal D\to\mathcal B .
$$
此记号按有限截断的二阶均值极限定义，$\mathbb E\|M_g\|_2^2=\|M\|_2^2$。对于 $S:\mathcal E\to\mathcal H$ 同样使用 $S_{\bar g}$。对 $Y_c$ 的中心化压缩 $\Delta_{Y_c}$ 和 $A$ 的中心化二次型 $:g^*A g:$ 也用二阶均值极限定义，后者在有限维指 $g^*A g-\mathrm{Tr}\,A$。由 (3) 这些定义都不需要 $g$ 本身属于 $\ell^2$。

**引理 2**　在 $\mathcal B\oplus\mathcal D\oplus\mathcal E$ 中定义随机算符和随机实数
$$
 M(g)=\begin{pmatrix}
 B+\Delta_{Y_c}(g)& R_g&S_{\bar g}\\
 R_g^*&D&0\\
 S_{\bar g}^*&0&E
 \end{pmatrix},
 \qquad y(g)=t+:g^* A g: .
$$
则几乎处处 $M(g)$ 是迹类，其在
$$
 \mathcal L(g)^\perp,\qquad \mathcal L(g)=\{(-T_g v,v,0):v\in L_1\}
$$
上的压缩半正定，且
$$
 \mathrm{Tr}\,M(g)\le y(g),\qquad
 \mathbb E\|M(g)\|_1<\infty. \tag{12}
$$

**证明。** 先说明与有限系统中随机向量的对应。$\mathcal B$ 中用原坐标，$\mathcal D$ 的某个基若由向量 $d_j$ 实现，则在第二因子中用 $(d_j)_g$ 实现。$\mathcal E$ 的基若由 $e_j$ 实现，则用 $(e_j)_{\bar g}$。任意有限组这些向量的 Gram 矩阵依概率趋于单位阵。事实上，同方向两个压缩的内积期望为原内积，方差至多为其中一个向量最大 Schmidt 系数的平方乘另一向量的范数平方。不同方向时均值为零，二阶绝对矩至多为同样界的两倍。与固定第二因子坐标的内积的二阶绝对矩也趋零。这些结论直接由高斯四阶配对得到。例如将两个系数矩阵写成 $U,V$，两种内积形如 $g^*U^*Vg$ 及 $g^TU^*Vg$ 或其共轭，所需方差分别至多为 $\|U^*V\|_2^2$ 和 $2\|U^*V\|_2^2$。

在固定有限截断内检查 $B_j+\Delta_{Y_j}(g)$。原方向来自 $\mathcal D$ 的向量外积，压缩后正是上述随机向量的外积，中心化时减去的均值趋于零。只要外积一侧的最大 Schmidt 系数趋零，均值的 Hilbert–Schmidt 范数就趋零，这是
$\|\mathrm{Tr}_A(ab^*)\|_2\le s_a\|b\|$ 的结果。转置方向使用 $(V^\Gamma)_g=V_{\bar g}$。纯坐标块则给出 $\Delta_{Y_c}$。因此上述随机实现下的全部固定矩阵元都依概率收敛到所列 $M(g)$ 的对应矩阵元。去掉有限截断时，用 (3)、(6)、(9) 控制随机压缩在二阶均值中的平方范数误差。测试向量的范数依概率有界，无需它们与随机矩阵独立。另外
$$
 \mathrm{Tr}(Y_j)_g=t_j+:g^*A_jg:\longrightarrow y(g)
$$
在二阶均值下成立。这里左侧指压缩后的迹。

同样的矩阵元收敛也包括测试向量 $(u_{aj})_g$。原向量由有限截断近似时误差平方的期望就是截断前的向量误差平方。极限中对应向量为 $(-T_g v_a,v_a,0)$，其中 $(-T v_a,v_a)$ 是 $\mathcal L$ 的所取基。因此它们的 Gram 矩阵依概率趋于正定矩阵。以上只涉及可数个极限，进一步取子列可使之同时几乎处处成立。

对有限坐标压缩，迹范数的期望由 (4) 和 Fatou 引理一致控制。事实上有限组随机实现可先按 Gram 矩阵作正交归一化，其极限矩阵元不变。令所取有限坐标递增穷尽全空间，得到 $M(g)$ 的迹范数可积。这里可用迹范数的对偶表示，有限坐标压缩的迹范数上确界等于整个迹范数，允许无穷值。将每个测试向量先投影到 $(u_{aj})_g$ 张成空间的正交补，投影公式由 Gram 矩阵求逆连续给出，极限正是投影到 $\mathcal L(g)^\perp$。故条件块正性给出所述半正定压缩。

最后，有限系统中在约束空间及其正交补上分别取迹。前一项收敛到 $M(g)$ 在 $\mathcal L(g)$ 上的压缩迹。后一项非负，且至少等于任一有限坐标正交投影在该补空间上再压缩后与正半定块的配对。取极限后令有限坐标穷尽，得到后一项的下极限至少为 $M(g)$ 在 $\mathcal L(g)^\perp$ 上的压缩迹。两项相加即得 (12)。证毕。

## 5. 取等迫使出现新的核方向

**引理 3**　在第 3、4 节的条件下，若还有 (2)，则 $\mathcal Y$ 是一个非零半正定算符，且
$$
 \mathrm{ran}\,\mathcal Y\subset \ker(I+\mathcal T)\cap\mathcal L^\perp .
 \tag{13}
$$

**证明。** 构造正半定随机算符
$$
 Z(g)=
 \begin{pmatrix}
 I&T_g&0\\
 T_g^*&T_g^*T_g+G&0\\
 0&0&I
 \end{pmatrix}.
$$
它是映射 $b\mapsto(b,T_g^*b,0)$ 与其伴随的乘积再加 $0\oplus G\oplus I$。由 (11) 它消灭 $\mathcal L(g)$。因而
$\mathrm{Tr}(M(g)Z(g))\ge0$。利用 $\mathbb E T_g^*T_g=T^*T$ 和 $\mathbb E\mathrm{Tr}(R_g^*T_g)=\mathrm{Tr}(R^*T)$ 得
$$
 \mathbb E\mathrm{Tr}(M(g)(Z(g)-I))
 =2\mathrm{Re}\,\mathrm{Tr}(R^*T)+\mathrm{Tr}(DF).
$$
各项可积，交叉项用二阶均值，$T_g^*T_g$ 项用 $D$ 有界。结合 (2)、(10)、(12)，
$$
 0\ge t+\mathrm{Tr}(\mathcal Y\mathcal T)
 =\mathbb E\big[y(g)-\mathrm{Tr}\,M(g)+\mathrm{Tr}(M(g)Z(g))\big]\ge0 . \tag{14}
$$
两个非负随机量都必须几乎处处为零。

把 $M(g)$ 压缩到 $\mathcal L(g)^\perp$。这是一个半正定算符，故由配对取零知它消灭 $Z(g)$ 的像及像的闭包。特别是整个 $\mathcal E$ 和每个 $(b,T_g^*b,0)$ 都在这部分。由此 $E=0$，并且 $S_{\bar g}=0$，故 $S=0$。又有
$$
 B+\Delta_{Y_c}(g)+R_g T_g^*+T_g R_g^*+T_g D T_g^*=0 .
 \tag{15}
$$
后三项是 $J=R T^*+T R^*+T D T^*$ 的非中心化高斯压缩。$J$ 为迹类，因此可先取有限截断，从 (15) 的期望得到 $B=-\mathrm{Tr}_A J$。减去期望，再用 (3) 的等距性质，得到
$$
 Y_c=-J,\qquad B=\mathrm{Tr}_A Y_c . \tag{16}
$$

对 $v\perp L_1$，$(0,v,0)$ 也在 $\mathcal L(g)^\perp$ 内。将其与 $(b,T_g^*b,0)$ 配对，得 $(R_g+T_gD)v=0$。取平方范数期望得 $(R+TD)v=0$。此外，$D$ 压缩到 $L_1^\perp$ 后半正定，且该压缩消灭 $(\ker G)^\perp$，因为这是 $G$ 的像的闭包。

在 $\mathcal H\oplus\mathcal D$ 中作如下合同
$$
 \begin{pmatrix}I&T\\0&I\end{pmatrix}
 \mathcal Y
 \begin{pmatrix}I&0\\T^*&I\end{pmatrix}
 =
 \begin{pmatrix}0&R+TD\\R^*+DT^*&D\end{pmatrix}.
$$
右侧的左上块用到 (16)。右乘的三角映射将 $\mathcal H\oplus L_1^\perp$ 双射到 $\mathcal L^\perp$，并将 $\mathcal H\oplus(\ker G)^\perp$ 双射到 $\ker(I+\mathcal T)^\perp$。所以 $\mathcal Y$ 在 $\mathcal L^\perp$ 上的压缩半正定，且在 $\ker(I+\mathcal T)^\perp$ 上的二次型为零。又 $\mathcal Y\mathcal L=0$，因此 $\mathcal Y$ 半正定并满足 (13)。

若 $\mathcal Y=0$，则 $S=E=0$ 及 (9) 给出 $\|Y_j\|_2\to0$。由 (16) 得 $B=0$，所以 $M(g)=0$。由 (14) 取等，$y(g)=0$ 几乎处处，二阶矩给出 $t=0,A=0$。这与 (6) 和 $\mathcal N(Y_j)=1$ 矛盾。因此 $\mathcal Y\ne0$。证毕。

## 6. 反复提取与终止

假设定理 1 对某个 $C$ 不成立。取一列反例使 $\|X_j\|_\infty\to0$，置 $T_j=X_j^\Gamma$。由可分锥分离得 (2)，开始时 $L_j=0$。在每一步用正标量缩放 $Y_j$ 使 $\mathcal N(Y_j)=1$。

用引理 3，$\mathcal Y$ 是非零半正定紧算符，故有正本征值。由其在第 3 节的定义，某个固定序号的 $Y_j$ 本征值 $\lambda_j$ 收敛到正数。去掉有限个初项使 $\lambda_j>0$，记所取单位本征向量为 $u_j$。因 $Y_j L_j=0$，有 $u_j\perp L_j$。由 (13)，
$$
 \langle u_j,(I+T_j)u_j\rangle\to0 .
$$
再由 $0\preceq I+T_j\preceq(1+C)I$ 得 $\|(I+T_j)u_j\|\to0$。令
$$
 Y'_j=Y_j-\lambda_j u_j u_j^*,\qquad L'_j=L_j\oplus\mathbb C u_j.
$$
新矩阵消灭 $L'_j$，在其正交补中的乘积向量上仍非负，因为减去的项在那里为零。且所减项与 $I+T_j$ 配对非负，故 (2) 仍严格成立。特别地，新矩阵非零，可以归一化继续。

这一步可以实施任意预先指定的有限次数，取子列不会破坏已经得到的条件。若取出 $r$ 个正交单位向量，则
$$
 C^2\ge\|T_j\|_2^2\ge\sum_{a=1}^r\|T_j u_{aj}\|^2\longrightarrow r
 \quad\text{（末尾的和趋于 } r\text{）}.
$$
取 $r=\lfloor C^2\rfloor+1$ 即矛盾。证毕。

## 7. 范围和局限

定理 1 是一个一致的存在性结论，未估计可用的 $\eta(C)$。只有当平方范数有共同上界时，最后一步才能用固定次数终止。若只是 $X$ 的算符范数趋零而平方范数无界，不能直接使用本证明。对一般 APPT 谱，即使两个因子维数同时趋于无穷，仍可能有少数本征值偏离 1 达到常数量级。本文也没有处理这种一般情形。
