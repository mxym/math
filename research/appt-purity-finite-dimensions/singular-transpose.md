# APPT 算符部分转置的核维数与平台重数

本文讨论 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。与[奇异输入谱的结论](https://isitsolved.com/journal/2612.01686/absolute-separability-for-singular-spectra-and-a-sharp-two)不同，这里容许输入满秩，考察的是**当前方向的部分转置**有核。全文为书面推导，未经独立评审或形式化验证，不作优先权主张。

**已知结论与本文范围。** [Mergen 的文稿介绍](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.html)及其[公开预览第 3 页](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.pdf#page=3)已宣布更强的局部极小方向平移后可分结论（该稿定理 4）。因此下面定理 1 作为已知结果列出。为说明定理 2 和[长边一致邻域](kernel-neighborhood.md)所需的并列组、显式矩阵块与可分余量，第 2、3 节保留自足推导。本文主要考察核维数、两端重数和可分邻域。

## 1. 结论

令 $2\le m\le n$，$N=mn$，$R_s=s(s-1)/2$，$J_s=s(s+1)/2$，$R=R_m$，$J=J_m$。在 $\mathbb C^m\otimes\mathbb C^n$ 上令 $\Gamma$ 表示第一因子部分转置。APPT 指任意整体酉方向的部分转置都半正定。记 $Z$ 的谱按 $\lambda_1\ge\cdots\ge\lambda_N$ 排列。可分性允许未归一化。

**定理 1（已知极小方向结论的特例）。** 若 $Z$ 是 APPT 且 $\ker Z^\Gamma\ne0$，则 $Z$ 可分。等价地，APPT 谱的任一纠缠实现若存在，其部分转置必须正定。更一般地，APPT 谱上凡使部分转置的最小本征值达到整个酉轨道最小值的方向，一律可分。

**定理 2。** 若非零 APPT 算符满足 $\dim\ker Z^\Gamma\ge2$，则必有
$$
 \lambda_1=\lambda_R,\qquad \lambda_N=\lambda_{N-J+1},\qquad
 \frac{\lambda_1}{\lambda_N}=\frac{m+1}{m-1}. \tag{1}
$$
此时整个谱绝对可分。若最大和最小谱值的重数分别为 $k,l$，则在满足 (1) 的谱上，所有方向中核维数的最大值恰为
$$
 \min\{\lfloor k/R\rfloor,\lfloor l/J\rfloor\}. \tag{2}
$$
且任何方向的核都有一组单位正交基，每个向量均有 $m$ 个相等的 Schmidt 系数，不同向量的第二因子 Schmidt 支撑两两正交。

[下一篇](kernel-neighborhood.md)把定理 1 扩展到固定 $m$ 时独立于 $n$ 的邻域。这里没有证明所有 APPT 谱在任意方向都可分。

## 2. 零配对确定的矩阵块

零算符无需讨论。若 $\lambda_N=0$，用 Schmidt 系数 $(1,t)$ 的纯态投影部分转置进行反序配对，得
$$
 0\le\lambda_N+(\lambda_{N-1}-\lambda_1)t+\lambda_{N-2}t^2
 \qquad(t>0).
$$
因此 $\lambda_1=\lambda_{N-1}$。$Z$ 正比于 $I-uu^*$，由[可分球](uniform-ball.md#基本估计)即知可分。$(uu^*)^\Gamma$ 的本征值 1 至多一重，所以定理 2 的前提不成立。以下令 $\lambda_N>0$。

取 $z\in\ker Z^\Gamma$ 为单位向量。可取局部基使
$$
 z=\sum_{i=1}^r q_i|ii\rangle,\qquad q_i>0,\quad\sum_i q_i^2=1 .
$$
第一因子换基时在转置前后取对应的共轭基。$r\ge2$，否则正定 $Z$ 在乘积向量上的期望为零。记 $W_z=(zz^*)^\Gamma$。对任意整体酉 $U$，
$$
 \mathrm{Tr}(W_z UZU^*)\ge0=\mathrm{Tr}(W_z Z).
$$
所以 $Z$ 与 $W_z$ 对易，且谱反序配对。对易也可对 $U=\exp(itH)$ 取导数得到，反序由任意两项交换得到。$W_z$ 的非零本征值及本征向量为
$$
 q_i^2,\ |ii\rangle;\qquad
 \pm q_iq_j,\quad s_{ij}^{\pm}=(|ij\rangle\pm |ji\rangle)/\sqrt2,\quad i<j .
$$
其支撑是两个 Schmidt 支撑给出的 $r\times r$ 子系统。$Z$ 的最大 $R_r$ 项配给负号，最小 $J_r$ 项配给正号及对角，剩余谱配给零。

**引理 3。** 在 $W_z$ 的每个非零本征空间上，$Z$ 必为标量矩阵。若 $r<m$，在 $W_z$ 的核上也是标量矩阵。

**证明。** 对每个并列的非零特征值，把其获配的谱值按任意次序分给上面列出的标准向量。这样换向仍有零配对。记分给 $|ii\rangle$ 的值为 $d_i$，分给 $s_{ij}^+,s_{ij}^-$ 的值依次为 $u_{ij},v_{ij}$，其中 $v_{ij}\ge u_{ij}$。每次分配得到的二次式
$$
 f(x)=\sum_i d_i x_i^2+\sum_{i<j}(u_{ij}-v_{ij})x_ix_j \tag{3}
$$
由 APPT 对所有正 $x$ 非负，且 $f(q)=0$，故 $\nabla f(q)=0$。若同一非零本征值内获配两项不同的值，交换两项，所得两个梯度之差为一个非零常数乘两个不同单项式的梯度之差。在 $q_i>0$ 时，$x_i^2$ 和 $x_ix_j$ 这些不同单项式的梯度支撑各不相同，同一非零并列组的符号也一致，矛盾。因此该组只收到一个值，消除了组内任意换基的自由度。

若 $r<m$，给 $q$ 增加一个分量 $t>0$。新产生的 $r$ 对正负乘积及一项对角由剩余谱分配。如果剩余谱不恒定，可令其中最大、最小值配给同一对的负、正号，其余对也都让负号获得较大者。原配对为零，现在一次项严格为负，二次项有界，充分小的 $t$ 将违反 APPT。证毕。

## 3. 显式可分分解

在 $r\times r$ 子系统中，$S=Z^\Gamma$ 在对角子空间 $\mathrm{span}\{|ii\rangle\}$ 上为实对称矩阵 $D$，其对角项为 $d_i$，非对角项为 $-w_{ij}$，其中
$$
 w_{ij}=(v_{ij}-u_{ij})/2\ge0.
$$
在每个 $|ij\rangle$、$|ji\rangle$ 上的本征值为 $w_{ij}+u_{ij}$。由 $Dq=0$，
$$
 D=\sum_{i<j}b_{ij}b_{ij}^*,\qquad
 b_{ij}=\sqrt{w_{ij}}\left(\sqrt{q_j/q_i}\,e_i-
                                \sqrt{q_i/q_j}\,e_j\right).
$$
把 $b_{ij}$ 视为对角子空间向量。该秩一项加上
$w_{ij}(|ij\rangle\langle ij|+|ji\rangle\langle ji|)$ 可分。具体地，若向量的两个对角系数为 $a,-b$，其中 $a,b\ge0$，取乘积向量
$$
 (\sqrt a\,e_i+\zeta\sqrt b\,e_j)\otimes
 (\sqrt a\,e_i-\bar\zeta\sqrt b\,e_j)
$$
的外积，对三次单位根 $\zeta$ 平均，得到这三项，因为 $ab=w_{ij}$。余下 $u_{ij}$ 的对角项为非负乘积投影之和。故这个子系统中 $S$ 可分，转置回去也可分。

若 $r<m$，由引理 3，支撑外为单位阵的倍数，沿其余乘积基直接分解。若 $r=m$，剩下的是 $m\times(n-m)$ 的局部子系统，记其上 $Z$ 的压缩为 $L$。由全一 Schmidt 向量的检验，
$$
 R\lambda_R\le\sum_{i=1}^R\lambda_i
 \le\sum_{i=N-J+1}^{N}\lambda_i\le J\lambda_{N-J+1}. \tag{4}
$$
$L$ 的谱介于 $\lambda_{N-J+1}$ 与 $\lambda_R$ 之间。除以这两端均值后，它离单位阵的算符范数距离至多为 $1/m$，故由[块正算符的迹范数界](joint-bound.md#1-联合界)可分。这里即使 $n-m<m$ 也适用。没有剩余列时略去。合并各块证得定理 1 首句。

令 $\beta=\min_U\lambda_{\min}((UZU^*)^\Gamma)\ge0$。用乘积向量检验有 $\beta\le\lambda_N$，故 $Z-\beta I$ 仍为非负 APPT 算符。对任一达到 $\beta$ 的方向减去 $\beta I$，用已证结论后加回即可，证明定理 1 末句。

## 4. 两个核方向迫使谱的两端全平

设 $\mathcal L=\ker Z^\Gamma$。先给出一个线性代数观察。若存在固定非零子空间 $E$，使对每个非零 $z\in\mathcal L$，$W_z E=E$，则 $\dim\mathcal L=1$。

事实上将向量表示成 $n\times m$ 矩阵，各列为按第一因子分行得到的第二因子向量。令 $X$ 是 $z$ 的矩阵，$Y$ 是 $E$ 中向量的矩阵，$W_z$ 作用后得到
$$
 X(X^*Y)^{\mathsf T}.
$$
令 $A$ 为所有这些 $Y$ 的 $Y^{\mathsf T}$ 的像张成的空间，$B$ 为所有 $Y$ 的像张成的空间。由满射条件，$B\subset\mathrm{ran}\,X$，$A\subset\mathrm{ran}\,X^*$，后者可将上式转置看出。因此 $X^*$ 在 $B$ 上单射，$(X^*Y)^{\mathsf T}$ 具有和 $Y^{\mathsf T}$ 相同的像。再用满射得到 $X A=B$，且 $X$ 在 $A$ 上单射。故对任意非零 $z$，$X:A\to B$ 均为同维同构。若有两个独立方向，对应矩阵限制的复线性组合必有非零组合奇异，取一个可逆矩阵相对于另一个的本征值即可。这就矛盾。

现在取 $\mathcal L$ 内最小 Schmidt 秩 $r$。若最高谱值重数 $k\le R_r$，则其整个本征空间在每个 $W_z$ 的严格负空间内且被 $W_z$ 保持。它就能充当 $E$。最低谱值重数 $l\le J_r$ 时同理，使用严格正空间。因此当 $\dim\mathcal L\ge2$，必有 $k>R_r,\ l>J_r$。若 $r<m$，对秩 $r$ 的核向量，剩余谱仍同时含最高和最低值，违反引理 3（正的常数谱不可能有核）。故 $r=m$。

代入两个平台值，任一单位核向量的零配对给出
$$
 0=\lambda_N-(\lambda_1-\lambda_N)\sum_{i<j}q_iq_j
 \ \ge\ \lambda_N-(\lambda_1-\lambda_N)(m-1)/2\ \ge0 .
$$
末步为 (4)。故必有 (1)，所有 $q_i=1/\sqrt m$。由刚才的算符范数判据，整个谱绝对可分。

最后，对满足 (1) 的谱，即使只有一条核直线，上述估计对补零的 Schmidt 系数仍成立，故每个核向量 $z$ 对应的矩阵满足 $X^*X=\|z\|^2 I_m/m$。极化即知正交核向量有正交的列空间。每组列需要 $R$ 个最高值及 $J$ 个最低值，给出 (2) 上界。反过来，在第二因子上取 (2) 所给数目的互相正交的 $m$ 维空间，能够放下是因为 $R+J=m^2$ 且 $k+l\le mn$。在每块的反对称、对称空间分别放最高、最低值，其余谱任意补齐。每块各贡献一个均匀 Schmidt 核向量。定理 2 得证。
