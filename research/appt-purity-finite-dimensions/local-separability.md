# APPT 的可分性差距可以由有界维数的系统一致逼近

本稿研究 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的定量形式。给定正误差，对所有维数、所有长宽比，同一个有限局部维数就足以把 APPT 态所需的白噪声量估计到这个误差以内。这里的维数上界很大。本文未证明任意 APPT 态绝对可分。书面证明，未经独立同行评审或 Lean 核验，不主张优先权。

## 1. 白噪声系数与定理

设 $Z$ 为正半定算符，允许未归一化。在 $\mathbb C^m\otimes\mathbb C^n$ 上定义
$$
 d(Z)=\min\{t\ge0: Z+tI\ \text{可分}\},\qquad
 d_{\rm abs}(Z)=\max_U d(UZU^*),
$$
其中 $U$ 遍历全局酉。$d_{\rm abs}(Z)$ 即使 $Z+tI$ 绝对可分所需的最小 $t$。由可分锥对偶性，
$$
 d(Z)=\max\left(0,\max_W-\mathrm{Tr}(WZ)\right),
$$
$W$ 遍历迹为 1 的块正算符。由 $\|W\|_2\le1$，这个见证集合紧，因此上述最大值都存在。$\|\cdot\|_2$ 为 Hilbert–Schmidt 范数。所有这些系数均正齐次。对迹为 1 的 $\rho$ 和 $Z=mn\rho$，加入 $tI$ 后再归一化，等价于掺入权重 $t/(1+t)$ 的完全混合态。

令 $d_D(Z)$ 是 $d$ 在所有局部压缩上的最大值，两个压缩后的局部维数均在 $1,\ldots,D$ 中。局部压缩指将 $Z$ 限制到 $S\otimes T$，其中 $S,T$ 分别是两因子的子空间，在压缩空间中计算 $d$。

**定理 1（逐个方向）**　对每个 $\epsilon>0$，有可有效选取的有限整数 $D=D(\epsilon)$，对所有 $m,n$ 及每个 APPT 的 $0\preceq Z\preceq I$ 都有
$$
 d_D(Z)\le d(Z)\le d_D(Z)+\epsilon . \tag{1}
$$
$Z$ 不必接近平坦。左侧是局部压缩保持可分性。右侧对每一个给定的 $Z$ 成立。

**定理 2（只需两端谱）**　取相同的 $D$，设 $a=\min(m,D),\ b=\min(n,D),\ l=ab,\ N=mn$。设 $Z$ 的谱降序为 $\lambda$。对 $0\le j\le l$，令
$$
 L_j=(\lambda_1,\ldots,\lambda_j,\lambda_{N-l+j+1},\ldots,\lambda_N),
$$
空段忽略。每个 $L_j$ 都是 $a\times b$ 的 APPT 谱，且
$$
 \max_{0\le j\le l}d_{\rm abs}(\mathrm{diag}\,L_j)
 \ \le\ d_{\rm abs}(Z)\
 \le\ \max_{0\le j\le l}d_{\rm abs}(\mathrm{diag}\,L_j)+\epsilon . \tag{2}
$$
对用 $Z=N\rho$ 定标的迹一 APPT 态，将定理中的 $D$ 换为 $D(\epsilon/9)$ 即可保持同样精度。证明见第 5 节。

## 2. 有界平方范数情形

**引理 1**　令 $Z=uI+X$ 为 PPT，$u\ge0$。对任意 $\alpha>0$，有
$$
 d(Z)\le d_{k(\alpha)}(Z)+\alpha\|X\|_2 , \tag{3}
$$
其中 $k(\alpha)$ 是[块正局部逼近定理](local-witness.md)中的有效维数界。

**证明。** 将任意归一化见证写作 $W=A+B^\Gamma+V+E$，取该定理中的精度 $\alpha$。则 $A+B^\Gamma$ 与 $Z$ 的配对非负，而 $V$ 是局部维数至多为 $k(\alpha)$、迹至多为 1 的块正算符。其配对至少为 $-d_{k(\alpha)}(Z)$。由 $\mathrm{Tr}\,E\ge0$，余项配对至少为 $-\alpha\|X\|_2$。证毕。

以下令 $2\le m\le n$，局部维数为 1 时结论平凡。$Z=0$ 时亦平凡。对其余 APPT 算符，按[谱截断引理](flat-spectra.md)缩放回原来单位，写成
$$
 Z=uI+C+Y,\qquad u=\lambda_{N-J+1}\in(0,1],\quad J=m(m+1)/2,
$$
$$
 0\preceq C\preceq\frac{2u}{m-1}I,\qquad
 uI+C\ \text{绝对可分},\qquad
 \|Y\|_2\le\sqrt{24},\qquad \mathrm{rank}\,Y\le m^2. \tag{4}
$$
秩界来自截断只改动谱端前 $m(m-1)/2$ 项和最后 $J$ 项。因为 $\|C\|_2$ 可随 $n/m$ 增大，(3) 暂不能直接用于一般情形。

## 3. 第一因子足够大时

取正有理数 $\delta<\min(1,\epsilon/40)$，置
$$
 h=\lceil 2/\delta^2\rceil,\qquad M=2^h,\qquad
 \theta=\delta/\sqrt M,\qquad K=k(\theta).
$$
本节处理 $m\ge K$。对任意迹为 1 的块正 $W$ 用[局部逼近定理](local-witness.md)写作 $W=A+B^\Gamma+V+E$，$\|E\|_2\le\theta$，$V$ 支撑在至多 $K\times K$ 的局部子空间。这里可改取第一因子部分转置，只需对 $B$ 作一次全转置。

将 $A,B$ 的本征值合并降序排列为 $\beta_i$，补零。因总和至多为 1，有
$$
 \sum_{j=0}^{h}2^j\sum_{i>2^j}\beta_i^2\le2\sum_i i\beta_i^2\le2 .
$$
故存在 $L\in\{1,2,4,\ldots,M\}$，使尾部平方和至多为 $\delta^2/L$。保留前 $L$ 项得到 $A_0,B_0$。记 $W_0=A_0+B_0^\Gamma+V$，有
$$
 \|W-W_0\|_2\le(1+\sqrt2)\delta/\sqrt L . \tag{5}
$$
令 $P$ 投影到第二因子中 $V$ 的局部支撑和上述至多 $L$ 个本征向量的全部第二因子 Schmidt 方向的张成空间。必要时补一个方向使其非空。记 $Q=I_m\otimes P$。于是
$$
 W_0=QW_0Q,\quad
 \mathrm{rank}\,P\le mL+K\le2mL,\quad
 \|Q(C+Y)Q\|_2\le\sqrt{24}+4\sqrt{2L}\le H:=5+6\sqrt M .
$$

在 $Q$ 的像上，$QZQ$ 为 PPT，$QWQ$ 块正且迹至多为 1。由 (3) 取 $\alpha=\delta/H$，且局部压缩再作局部压缩仍是局部压缩，故
$$
 \mathrm{Tr}(WQZQ)\ge -d_{k(\alpha)}(Z)-\delta . \tag{6}
$$
在 $\bar Q=I-Q$ 的像上由 (4)，$\mathrm{Tr}(W\bar Q(uI+C)\bar Q)\ge0$。尚余矩阵
$$
 U=Y-QYQ+QC\bar Q+\bar QCQ,\qquad QUQ=0 .
$$
因 $\mathrm{rank}\,Q\le2m^2 L$，
$$
 \|U\|_2\le\sqrt{24}+\sqrt{2\,\mathrm{rank}\,Q}\,\frac{2}{m-1}\le5+8\sqrt L.
$$
由 $QUQ=0$ 得 $\mathrm{Tr}(WU)=\mathrm{Tr}((W-W_0)U)$，其绝对值至多为 $13(1+\sqrt2)\delta$。结合 (6)，误差至多为 $(1+13(1+\sqrt2))\delta<\epsilon$。这就处理了 $m\ge K$ 的全部 $n$。

## 4. 第一因子有界但第二因子任意大时

本节处理 $2\le m<K$。写 $C=(C_{ij})_{1\le i,j\le m}$，每块作用在第二因子上。令 $T_0$ 为 $Y$ 的非零本征向量的全部第二因子 Schmidt 方向所张成的空间。若为空，补一个单位向量。由 (4) 知 $\dim T_0\le m^3$。逐次令
$$
 T_{j+1}=T_j+\sum_{i,k=1}^m C_{ik}T_j,\qquad
 Q_j=I_m\otimes P_{T_j} .
$$
于是 $\dim T_j\le m^3(1+m^2)^j$，$Z$ 将 $Q_j$ 的像送入 $Q_{j+1}$ 的像，且 $Y=Q_0YQ_0$。对 $J_0=\lceil(16/\epsilon)^2\rceil$，取 $0\le j<J_0$ 使
$$
 R=Q_{j+1}-Q_j,\qquad \eta=\mathrm{Tr}(WR)\le 1/J_0 .
$$
这可行，因为每个差投影都是局部投影，迹配对非负，各项合计至多为 1。

下面给出交叉项的迹范数估计。设 $R=I_m\otimes P$，将 $W$ 按第一因子分块。记 $d_i=\mathrm{Tr}\,W_{ii},\ e_i=\mathrm{Tr}(PW_{ii})$。则
$$
 \|PW_{ik}\|_1\le\sqrt{e_i d_k}+\sqrt{e_k d_i},\qquad
 \|RW\|_1\le2m\sqrt\eta . \tag{7}
$$
事实上对 $PW_{ik}$ 的非零奇异值取成对的左、右奇异向量，左向量全在 $P$ 的像中。使用[矩形块估计式 (7)](as-asymptotic.md)，再对各对向量用 Cauchy–Schwarz 求和，得第一式。按块相加，用 $\sum d_i=1,\ \sum e_i=\eta$ 即得第二式。

取 $Q=Q_j$。由于 $Y=QYQ$ 且 $C$ 将 $Q$ 的像送入 $Q+R$ 的像，全部交叉项就是 $QCR+RCQ$。由 (4)、(7)，
$$
 |\mathrm{Tr}(W(QCR+RCQ))|\le 2\|RW\|_1\|C\|_\infty
 \le16\sqrt\eta\le\epsilon .
$$
在 $Q$ 的像上直接用局部可分性差距，补空间上用 $uI+C$ 可分。这就完成小 $m$ 情形。因此可取
$$
 D(\epsilon)=\max\left\{k(\delta/H),\ K^3(1+K^2)^{J_0}\right\}.
$$
根式参数若不方便，可随时用较小正有理精度重作相应的逼近。定理 1 得证。

## 5. 从局部压缩到只取谱端

对定理 1 两边取全部全局酉共轭的最大值。较小的局部压缩见证可在 $a\times b$ 子系统中补零，仍块正、迹不变。故只需此一个尺寸。任意此尺寸的块正见证嵌入大系统后，最大化负迹配对时，负本征值与 $Z$ 的最大若干项配对，正本征值与最小若干项配对，见证本身的零本征值可分配给余下的谱值。以 $j$ 取见证的负本征值数目即可在 $L_j$ 中实现同样的值。这给出 (2) 的右侧。

任一 $L_j$ 均可通过选取 $Z$ 的本征向量并作全局酉变换，作为一个 $a\times b$ 局部压缩得到。对小系统的任意酉可在正交补上用恒等延拓，再作局部压缩。因而 $L_j$ 为 APPT，且整个系统的绝对可分白噪声系数至少为每个小系统所需的系数。这给出左侧，定理 2 得证。

若 $Z=N\rho$，其第 $N-J+1$ 项至多为 $N/(N-J+1)\le3$。由最小三项之和的检验，$\|Z\|_\infty\le9$。对 $Z/9$ 用定理 2 再乘回 9 即得所述精度。

## 6. 推论

**推论 1（单个突出特征值）**　设 $Z$ 构成一列算符范数一致有界的 APPT 正算符。若 $\lambda_2-\lambda_N\to0$，或者 $\lambda_1-\lambda_{N-1}\to0$，则 $d_{\rm abs}(Z)\to0$。可允许这个例外特征值与其余特征值保持固定距离。

第一种情形，置 $c=\lambda_2$，则 $\lambda_1\le3c$。对任一固定 $D$，(2) 中的每个谱都在算符范数至多 $\lambda_2-\lambda_N$ 的误差内等于常数谱或 $cI+pvv^*$ 的谱，$0\le p\le2c$。这些矩阵由[联合负谱界](joint-bound.md)都是绝对可分的。第二种情形则取 $c=\lambda_{N-1}$，用 $cI-pvv^*$，$0\le p\le c$，由块正见证范数至多为迹即知绝对可分。固定 $D$ 时，算符范数误差乘 $D$ 就控制平方范数开方，进而控制 $d_{\rm abs}$ 的误差。先固定精度使用 (2)，再令精度任意小即得结论。

若额外有某固定 $\gamma>0$ 使 $Z-\gamma I$ 也是 APPT，则相同推论应用于 $Z-\gamma I$，说明 $Z$ 最终本身绝对可分。

**推论 2（全维最坏差距的有效逼近）**　定义
$$
 G=\sup_{m,n}\sup\{d_{\rm abs}(Z):0\preceq Z\preceq I,\ Z\ \text{为 APPT}\}.
$$
将维数限制到 $m,n\le D$ 得到 $G_D$。则
$$
 G_{D(\epsilon)}\le G\le G_{D(\epsilon)}+\epsilon .
$$
因为 (2) 中的谱仍满足同样约束。每个 $G_D$ 可以通过实闭域上的[有效量词消去](https://researchportal.bath.ac.uk/en/publications/effective-quantifier-elimination-over-real-closed-fields/)逼近到任意精度。把矩阵元分成实部和虚部，酉性、归一化、正半定、对所有乘积向量的块正性和对所有全局酉的 PPT 条件都是有限实多项式公式。对有理 $t$ 判定是否存在配对小于 $-t$ 的见证即可二分。初始上界可取 $D$，由 $\|W\|_2\le1$ 和 $\|Z\|_2\le D$ 得到。

因此 $G$ 是可计算实数。$G=0$ 等价于所有有限维 APPT 态绝对可分。这里得到的是任给正误差的上下夹逼，不能从可计算性推出在有限步中判定与零相等。维数界及量词消去的开销也使这种方法暂不适合作为数值算法。
