# 多层构造中的星形集中及更快的收敛速度

本文改进 [Sidon 层构造](sidon-layers.md)的下界。同一构造同时适用于绝对可分与 APPT。记 $2\le m\le n\le4m,\ N=mn$，令
$V_{\mathcal C}=N^2(P_{\mathcal C}-1/N)$，其中 $P_{\mathcal C}$ 是相应类中的最大纯度。

**定理。** 对所有充分大 $m$，有绝对常数 $C$ 使
$$
 \boxed{\displaystyle
 V_{\rm APPT}\ge V_{\rm AS}\ge
 8-C\,\frac{(\log\log m)^{3/2}}{\sqrt{\log m}} .
 }\tag{1}
$$
这给出一个明确的有限层构造。文中对数都是自然对数。证明是书面推导，未作独立同行评议、形式化验证或优先权主张。

## 1. 稀疏图的稳定性估计

以下矩阵的 $\|\cdot\|_F$ 表示 Frobenius 范数，$\|\cdot\|$ 表示算符范数。考虑一列非负实对称矩阵 $A$，行列指标为有限多个不同的非负整数，设
$$
 A_{ii}=0,\qquad \|A\|_F^2\le2,\qquad A_{ij}\le w,\qquad w\to0 .
$$
把 $A_{ij}>0$ 视为边。要求边两端相距大于 10，且相距大于 10 的任意两点有至多 $b$ 个共同邻点。另有非负对角矩阵 $D$，其元素至多 $2w$。每个点的邻点中至多有 $b$ 个位置的 $D$ 元素非零。$b$ 为固定常数。

**引理。** 若 $\lambda_{\max}(A+D)\ge1$，存在顶点 $i$，令
$B=\{j:|j-i|\le10\}$，将矩阵按 $B$ 和其补分块为
$$
 A+D=
 \begin{pmatrix}D_B&C\\ C^t&E+D'\end{pmatrix}
$$
（$D_B$ 包括 $A$ 在 $B$ 内的边，$E$ 零对角），则
$$
 \lambda_{\max}(A+D)
 \le 1+\|D_B\|-\frac14(1-\|C\|_F^2)+O_b(w^2).
 \tag{2}
$$
此外 $\|C\|_F^2\to1$。所有渐近估计沿满足假设的任意序列成立。

**证明。** 写 $r_i=\sum_j A_{ij}^2$。相近的有序对满足
$|(A^2)_{ij}|^2\le r_i r_j$。对其余有序对，在共同邻点上用 Cauchy–Schwarz，得到
$$
 \mathrm{Tr}\,A^4
 \le (21+b)\sum_i r_i^2.
$$
这里相近项使用 $2r_i r_j\le r_i^2+r_j^2$，远项用
$\sum_{ijk} A_{ik}^2 A_{kj}^2=\sum_k r_k^2$。
由于 $\lambda_{\max}(A)\ge1-2w$，可取 $r_i\ge c_b>0$。固定这样的 $i$，记 $p=A e_i/\sqrt{r_i}$。这是一个支撑在 $B$ 外的非负单位向量，$\|p\|_\infty=O_b(w)$，且
$$
 \|(Ap)_{B^c}\|^2
 \le \frac b{r_i}\sum_k A_{ik}^2 r_k=O_b(w^2). \tag{3}
$$

先说明 $\|E\|_F=o(1)$。按 [Sidon 稿第 2 节](sidon-layers.md#2-无需完全无环的图估计)的三角形计数，$\mathrm{Tr}\,A^3=O_b(w)$。由最大本征值至少为 $1-2w$、所有本征值平方和至多 2，知最大本征值趋于 1，最小本征值趋于 $-1$，其余本征值平方和趋于零。具体说，最大本征值的三次方至多为 $O_b(w)$ 加上其余本征值平方和的 $3/2$ 次方。所以它至多为 $1+o(1)$。另一方面，全部负本征值的绝对值立方和至少为 $1-o(1)$，且不超过最大负幅度乘负本征值平方和，故最大负幅度也趋于 1。

于是 $A$ 在 Frobenius 范数下与首尾两个本征方向上的截断相差 $o(1)$。$p,Ap$ 都距这两个方向张成的平面 $o(1)$，因为 $r_i$ 有正下界。又 $\|Ap\|\ge\sqrt{r_i}$、$\langle p,Ap\rangle=O_b(w)$。由 (3)，$p$ 与 $q=(Ap)_B/\|(Ap)_B\|$ 正交归一，且也都距该平面 $o(1)$。两个二维正交投影之差的 Frobenius 范数平方为 4 减去其乘积迹的两倍，故这两个投影相差 $o(1)$。因此可把 $A$ 压到 $p,q$ 张成的平面，误差仍为 $o(1)$。再压到 $B^c$ 后只剩 $\langle p,Ap\rangle pp^t$，这就证明了 $\|E\|_F=o(1)$。同理或由 $\|A\|_F^2\to2$ 和 $|B|\le21$ 得 $\|C\|_F^2\to1$。

现在保留二阶误差。记 $\delta=1-\|C\|_F^2$，则 $\|E\|_F^2\le2\delta$。取 $A+D$ 的非负最大本征向量，将其在 $B^c$ 上的部分归一化为 $z$，因 $\|D_B\|=O_b(w)$ 它非零。令 $l=1-\|Cz\|^2\ge\delta$。矩阵 $C$ 的第 $i$ 行是 $\sqrt{r_i}p^t$，此处把 $p$ 识别为 $B^c$ 上的向量。于是
$$
 l-\delta\ge r_i(1-\langle p,z\rangle^2),\qquad
 \|z-p\|=O_b(\sqrt l).
$$
在 $i$ 的邻点所诱导的图中，最大度至多为 $b$。所以
$$
 |p^t E p|
 \le \|E\|_F\left(\sum_{j,k:\ E_{jk}>0}p_j^2p_k^2\right)^{1/2}
 \le O_b(w\sqrt\delta).
$$
同样 $p^tD'p=O_b(w^3)$，因为至多 $b$ 个邻点有对角项。由 (3)，$\|(E+D')p\|=O_b(w)$。在 $p$ 处展开 $z^t(E+D')z$，用 $\|E+D'\|=o(1)$，得到
$$
 z^t(E+D')z\le O_b(w\sqrt l+w^3)+o(1)l .
$$
对完整的单位本征向量应用 Rayleigh 商，非对角两块的总贡献至多 $\|Cz\|$。故
$$
 \lambda_{\max}(A+D)
 \le \|D_B\|+\sqrt{1-l}+O_b(w\sqrt l+w^3)+o(1)l
 \le \|D_B\|+1-l/4+O_b(w^2).
$$
最后用 $\sqrt{1-l}\le1-l/2$ 和配方。即得 (2)。

## 2. 标号、对角项与权重

令 $L=\log m,\ H=100\log L$。和 [Sidon 稿](sidon-layers.md#3-标号与投影秩)一样选奇素数 $J\asymp\sqrt{L/H}$ 使 $256HJ^2\le L$。这次取
$$
 s_j=2Jj+(j^2\bmod J),\qquad
 \delta_j=32H(J+s_j),\qquad 0\le j<J.
$$
有 $32HJ\le\delta_j\le L/2$。不同非零有序差至少相距 $32H$。另有以下性质。

**计数。** 固定整数 $N$，方程 $2s_j-s_l=N$ 的有序解数至多 6。事实上 $2j-l$ 只有至多三种取法，因为三个余数的带符号和在 $(-J,2J)$ 内。给定 $2j-l=t$，在模 $J$ 下有 $2j^2-(2j-t)^2=N$。二次系数非零，故至多两解。

在非负整数顶点上，若 $k-i>10$ 且 $|(i+k)H-\delta_j|<4H$，则将 $i,k$ 相连，标号为 $j$。对角项只可放在满足 $|2iH-\delta_j|<15H$ 的点。每条边和每个这样的点各有唯一标号。与原 Sidon 稿一样，相距大于 10 的两点有至多 9 个共同邻点。若 $k$ 是 $i$ 的邻点且可以有对角项，则存在 $j,l$ 满足
$$
 |2\delta_j-\delta_l-2iH|<23H .
$$
故 $2s_j-s_l$ 有至多两种值。由上面的计数及给定 $j$ 后至多 9 个 $k$，可统一取 $b=108$。

置 $K=10^4$，对充分大 $J$ 取
$$
 \theta=\frac{\log(J/(K^2\log J))}{2J},\qquad
 w_j=c_0 e^{\theta j},\qquad \sum_{j=0}^{J-1}w_j^2=1 .
$$
由几何级数，$c_0\sim K\log J/J$，$w=\max w_j=O(\sqrt{\log J/J})$。对每个标号，允许把总计至多 $w_j^2$ 的平方权重分配到其无向边，作为对称矩阵 $A$ 的非负元素。另在上述允许的点给出 $D_{ii}\le2w_j$。

**推论。** 对所有这样的有限矩阵，一致有
$$
 \lambda_{\max}(A+D)\le1+O(\log J/J).
 \tag{4}
$$
若最大本征值至少 1，取引理中的 $i,B$。若 $D_B$ 非零，令 $j$ 为其所有非零条目中最大的标号。有 $|2iH-\delta_j|\le35H$，$\|D_B\|\le22w_j$。对 $0\le l\le\lfloor j/2\rfloor-2$，由 $s_l\le2Jl+J-1$ 及 $s_j\ge2Jj$ 知
$\delta_l<(i-14)H$。这些标号的边无法接到 $B$ 上任何顶点，因为另一端非负。因此
$$
 1-\|C\|_F^2\ge
 \sum_{l=0}^{\lfloor j/2\rfloor-2} w_l^2
 \ge\frac{c_0}{e^{2\theta}-1}
      (e^{-3\theta}w_j-c_0).
$$
空和时右端非正。由于 $c_0/(e^{2\theta}-1)\to K$，式 (2) 右侧的对角块项被抵消，只余 $O(c_0+w^2)$ 的误差。若 $D_B=0$，直接应用 (2)。即得 (4)。

## 3. 纯度构造

取 $r_j=\lfloor m^2 e^{-\delta_j}\rfloor$，任意秩 $r_j$ 正交投影 $P_j$，另取任意单位向量 $v$。对每个迹一块正算符 $W$，按 [Sidon 稿第 4 节](sidon-layers.md#4-同时估计各层)对第二边际的本征值以宽度 $H$ 分组，保留 $iH\le L/2+4H$ 的顶点，质量为 $p_i$，总质量为 $s$。设 $Q_j$ 为标号 $j$ 的无向边两端质量乘积之和，$a_j$ 为对角标号 $j$ 的顶点总质量。该节的逐块证明给出
$$
 2\max(0,-\lambda_{\min}(W))\le1-s+O(e^{L/2+5H}/m),\qquad
 \frac{|\mathrm{Tr}(P_jW)|}{\sqrt{r_j}}
 \le a_j+\sqrt{Q_j}+O(L^{-98}).
$$
这里变更了 $\delta_j$ 的下界，原证明只用到 $r_j\ge\lfloor m^{3/2}\rfloor$、标号间隔及上界 $\delta_j\le L/2$，这些条件仍保持。特别地，标号带内两端距离至多 10 的块并入 $a_j$，其余带内的边都横跨 $\delta_j/(2H)$。

当 $Q_j>0$，赋予标号 $j$ 的边 $i,k$ 以矩阵元 $w_j\sqrt{p_i p_k/Q_j}$，否则置零。对角标号为 $j$ 的点置 $D_{ii}=2w_j$，其他对角元置零。以坐标为 $\sqrt{p_i}$ 的向量应用 (4)，
$$
 2\sum_j w_j(a_j+\sqrt{Q_j})\le (1+O(\log J/J))s .
$$
由 $\sum_j w_j\le\sqrt J$，误差之和可以吸收。于是取足够大的绝对常数 $C_1$ 及 $c_1=(1+C_1\log J/J)^{-1}$ 后，
$$
 I+X,\qquad X=2 c_1 vv^*+2 c_1\sum_j\frac{w_j}{\sqrt{r_j}}P_j
$$
对所有块正算符配对非负。族对全局酉共轭封闭，故归一化后绝对可分。

全部投影配对非负，给出 $\mathrm{Tr}(X^2)\ge8 c_1^2$。又 $T=\mathrm{Tr}\,X\le2+2\sqrt J\,m e^{-16HJ}$，所以 $T^2/N=o(\log J/J)$。得到
$$
 N^2\left(\frac{\mathrm{Tr}((I+X)^2)}{(N+T)^2}-\frac1N\right)
 =\frac{\mathrm{Tr}(X^2)-T^2/N}{(1+T/N)^2}\ge 8-O(\log J/J).
$$
由 $J\asymp\sqrt{L/H}$ 即得 (1)。与[图损失界](graph-loss.md)合用，任给 $C_0<4$，在 $1\le n/m\le C_0$，
$$
 \frac{32-o(1)}{\log m}\le 8-V_{\rm APPT}\le 8-V_{\rm AS}
 \le C\frac{(\log\log m)^{3/2}}{\sqrt{\log m}} .
$$
精确误差阶仍待确定。
