# 绝对可分态的最大超额纯度与 APPT 的一致渐近式

本文为书面证明草稿。对偶论证覆盖任意块正算符，包括不能写成正算符和另一正算符的部分转置之和的情形。全文无计算机枚举。尚未经独立同行评议或形式化审查，不作优先权声明。

## 1. 结论与依赖

在 $\mathbb C^m\otimes\mathbb C^n$ 上设 $2\le m\le n$，$D=mn$。记 $P_{\rm AS}$、$P_{\rm APPT}$ 分别为绝对可分态和绝对 PPT 态的最大纯度。所关注的超额纯度是相对于完全混合态的差 $P-1/D$。乘以 $D^2$ 后记为 $V_{\rm AS}$、$V_{\rm APPT}$。

**定理 A**　有
$$
 \lim_{m\to\infty}\ \sup_{n\ge m}
 \left|\frac{V_{\rm AS}(m,n)}{\max\{8,4+n/m\}}-1\right|=0. \tag{1}
$$
特别地，$P_{\rm AS}(m,m)=m^{-2}+8m^{-4}+o(m^{-4})$。对所有趋向无穷的总维数，还有
$$
 \lim_{D\to\infty}\ \sup_{\substack{mn=D\\2\le m\le n}}
 \left|\frac{P_{\rm AS}(m,n)-1/D}{P_{\rm APPT}(m,n)-1/D}-1\right|=0, \tag{2}
$$
这里沿有此类分解的整数 $D$ 取极限。

[仓库已有的 APPT 渐近证明](../appt-multilevel-counterexample/SHARP_ASYMPTOTIC.md)给出了 (1) 对应的 APPT 上下界，明确留下了绝对可分性问题。AS 包含于 APPT，因此上界可直接使用。本文第 7 节也列出其推导。本稿的重点是绝对可分下界。第 2 至 5 节处理 $1\le n/m\le4$，第 6 节处理宽矩形和固定 $m$。

本稿沿用[旧多层构造](../appt-multilevel-counterexample/MULTISCALE.md)中的分离秩、对数尺度和无环图思想。原来的部分转置检验只需考虑 Schmidt 系数的两两乘积。对一般块正算符，我们改用边际算符的谱和第 3 节的矩形块估计。选用的有限层系数略有不同。定理不判定一般有限维数中 AS 与 APPT 两集合是否相等。

## 2. 块正算符及其边际

设 $W$ 为 Hermitian 算符，对每个乘积向量二次型非负，且 $\mathrm{Tr}\,W=1$。令 $H=\mathrm{Tr}_A W$ 为第二因子上的边际，有 $H\succeq0$ 且迹为 1。用 $\|\cdot\|_1,\|\cdot\|_2,\|\cdot\|_\infty$ 依次表示迹范数、Hilbert–Schmidt 范数和算符范数。沿任意第一因子正交基分块为 $W_{ij}$。记 $D_i=W_{ii}\succeq0$，$a_i=\mathrm{Tr}\,D_i$，于是 $\sum_iD_i=H$。由[联合负谱界的证明](joint-bound.md)，
$$
 \|W_{ij}\|_1\le\sqrt{a_i a_j},\qquad
 \|W\|_2^2=\sum_{ij}\|W_{ij}\|_2^2\le1 . \tag{3}
$$
第一式来自固定第二因子向量后的二阶正性，再在迹范数对偶中对酉矩阵取本征基。交换两个因子同样成立。因此若 $E,F$ 是第二因子上由 $H$ 的本征基子集张成的投影，则
$$
 \|EWF\|_2^2\le\mathrm{Tr}(EH)\,\mathrm{Tr}(FH),
 \qquad
 \|EWF\|_1\le
 \left(\sum_{i\in E}\sqrt{\lambda_i(H)}\right)
 \left(\sum_{j\in F}\sqrt{\lambda_j(H)}\right). \tag{4}
$$
为简便，作用于复合系统的 $E,F$ 省去第一因子上的恒等算符。第一式按矩阵块平方求和，第二式按块用三角不等式。

另记 $\mu(W)=\max(0,-\lambda_{\min}(W))$。按特征值降序有
$$
 2\mu(W)\le\lambda_1(H)+\lambda_2(H). \tag{5}
$$
确实，取最小本征向量的 Schmidt 分解，在第二因子一侧的 Schmidt 基中重复[联合负谱界定理 1 的加权相位平均](joint-bound.md)。只需在 Schmidt 支撑上取相位，第一因子相应向量正交。所得 $\mu$ 至多为 $H$ 的两个不同对角元的几何平均。两者之和至多为 $H$ 最大的两个本征值之和。

## 3. 一条有限维矩形块估计

**引理 1**　取第二因子上的任意正交投影 $E,F$，允许它们重叠。令 $\xi=\|EHE\|_\infty,\ \eta=\|FHF\|_\infty$。若 $P$ 是复合空间中任意秩 $r$ 的正交投影，$0<\epsilon\le1$，则
$$
 \frac{|\mathrm{Tr}(P EWF)|}{\sqrt r}
 \le 2\sqrt{\frac{2m}{\epsilon r}}+
 2\sqrt2\,\epsilon^{1/4}+2\sqrt{r\xi\eta}. \tag{6}
$$
于是若 $r/m\to\infty$ 且 $r\xi\eta\to0$，左侧一致趋于零。可以取 $\epsilon=(m/r)^{2/3}$。

**证明**　先记录对任意第二因子向量 $x,y$ 成立的不等式
$$
 |x^*W_{ij}y|
 \le \sqrt{x^*D_i x\,y^*D_jy}
     +\sqrt{x^*D_jx\,y^*D_i y}. \tag{7}
$$
若 $i=j$，由正性即得。若 $i\ne j$，取乘积向量
$(e_i+u e^{i\theta}e_j)\otimes(x+v e^{-i\theta+i\alpha}y)$，
其中 $u,v>0$。对 $\theta$ 平均并选 $\alpha$ 使保留的交叉项为负，得
$$
 2uv|x^*W_{ij}y|
 \le x^*D_i x+u^2v^2y^*D_j y+u^2x^*D_j x+v^2y^*D_i y .
$$
除以 $2uv$ 后分别对 $uv,u/v$ 取下确界即得 (7)。

记 $X=EWF$。在 $E$ 的像内，取 $L_i$ 为 $ED_iE$ 的本征值至多 $\epsilon a_i$ 的子空间投影。在 $F$ 的像内，同理用 $FD_jF$ 构造 $R_j$。每个位置删去的秩至多为 $1/\epsilon$，因为压缩后的迹至多为相应的 $a_i$ 或 $a_j$。零迹时无需删除。令 $G_{ij}=L_i W_{ij} R_j$，即从左右对 $X$ 作两次分块对角压缩。因此
$$
 \mathrm{rank}(X-G)\le2m/\epsilon,\quad
 \|X-G\|_2\le2,\quad
 |\mathrm{Tr}(P(X-G))|\le2\sqrt{2m/\epsilon}. \tag{8}
$$

对一对 $i,j$，令
$$
 B_{ij}=L_i D_j L_i,\qquad C_{ij}=R_j D_i R_j.
$$
由 (7) 及所保留子空间上的上界，
$$
 |x^*G_{ij}y|
 \le\epsilon\sqrt{a_i a_j}\,\|x\|\|y\|
   +\sqrt{x^*B_{ij}x\,y^*C_{ij}y}. \tag{9}
$$
令 $U_{ij},V_{ij}$ 分别为 $B_{ij},C_{ij}$ 的本征值至少 $\epsilon a_j,\epsilon a_i$ 的谱投影，置 $Z_{ij}=U_{ij}G_{ij}V_{ij}$。若 $a_i a_j=0$ 则按 (3) 直接取该块为零。

在左侧被删部分有 $\|B_{ij}\|\le\epsilon a_j$，右侧全空间有 $\|C_{ij}\|\le a_i$，故 (9) 给出
$\|(I-U_{ij})G_{ij}\|_\infty\le2\sqrt\epsilon\sqrt{a_i a_j}$。同理估计 $U_{ij}G_{ij}(I-V_{ij})$。于是
$$
 \|G_{ij}-Z_{ij}\|_\infty\le4\sqrt\epsilon\sqrt{a_i a_j},\qquad
 \|G_{ij}-Z_{ij}\|_1\le2\sqrt{a_i a_j}.
$$
用两者之积控制平方 Hilbert–Schmidt 范数，再对所有块相加得
$$
 \|G-Z\|_2^2\le8\sqrt\epsilon,\qquad
 |\mathrm{Tr}(P(G-Z))|\le 2\sqrt{2r}\,\epsilon^{1/4}. \tag{10}
$$

在两个保留子空间上，(9) 的第一项至多为第二项。由于所取投影与相应正算符对易，
$$
 |x^*Z_{ij}y|\le2\sqrt{x^*B_{ij}x\,y^*C_{ij}y}.
$$
对分块向量 $(x_i),(y_j)$ 求和，使用 Cauchy–Schwarz。第一组平方和为
$\sum_i x_i^*L_i H L_i x_i\le\xi\sum_i\|x_i\|^2$，第二组同理至多为 $\eta\sum_j\|y_j\|^2$。所以 $\|Z\|_\infty\le2\sqrt{\xi\eta}$，从而 $|\mathrm{Tr}(PZ)|\le2r\sqrt{\xi\eta}$。加上 (8)、(10) 并除以 $\sqrt r$ 得 (6)。证毕。

## 4. 各个秩的贡献集中在哪些谱块

以下在 $m\le n\le C m$ 中取任意序列，$C$ 是固定常数，$m\to\infty$。允许每个尺寸任取迹为 1 的块正算符。为 $H$ 的正本征值 $h_i$ 定义
$$
 t_i=\max(0,1+\log_m h_i),\qquad
 \pi_m=\sum_i h_i\,\delta_{t_i}.
$$
零本征值可归入 $t=0$。这里 $\delta_t$ 表示点质量。取子列使 $[0,1]$ 上的概率测度 $\pi_m$ 弱收敛到 $\pi$，写 $p_t=\pi(\{t\})$。由 (5) 得
$$
 \limsup 2\mu(W)\le p_1. \tag{11}
$$
因为对任意 $\alpha>0$，不落在 $[1-\alpha,1]$ 的两个特征值之和至多为 $2m^{-\alpha}$，而闭区间的质量上极限由极限测度控制。

**引理 2**　固定 $0<\delta<1$，$r=\lfloor m^{2-\delta}\rfloor$。对任意秩 $r$ 的投影 $P$，沿上述子列有
$$
 \limsup \frac{|\mathrm{Tr}(PW)|}{\sqrt r}
 \le\sqrt{Q_\delta}+2p_{\delta/2},\qquad
 Q_\delta=\sum_{t<s,\ t+s=\delta} p_t p_s . \tag{12}
$$

**证明**　按 $t_i$ 将第二因子划为长度至多 $\gamma>0$ 的有限个区间，使用对应的正交投影。对区间 $I$ 取左、右端 $a_I,b_I$。该段最大特征值至多 $m^{b_I-1}$，维数至多 $C m^{1-a_I}$。第二个估计在 $a_I=0$ 时用 $n\le Cm$，其余情况用迹为 1。

若 $b_I+b_K<\delta$，则 $r m^{b_I+b_K-2}\to0$，由引理 1 可忽略这对块。若 $a_I+a_K>\delta$，则 (4) 和 Cauchy–Schwarz 给出
$\|E_I W E_K\|_1/\sqrt r\le C m^{1-(a_I+a_K)/2}/\sqrt r\to0$。
区间数先固定，所以忽略项总和也趋零。剩下的块对只涉及 $|t+s-\delta|\le2\gamma$ 的坐标。

把区间划分在 $\delta/2$ 处断开，使低侧和高侧成为两个正交子空间，同一点只分配一次。剩下的同侧块都在 $[\delta/2-2\gamma,\delta/2+2\gamma]$ 内。即使只选其中部分块，由 (4) 对平方范数按块求和，Hilbert–Schmidt 范数至多为此闭区间的 $\pi_m$ 质量。将其与 $P$ 配对并除以 $\sqrt r$ 后仍是同一上界。

从低侧到高侧的剩余矩形块的平方 Hilbert–Schmidt 范数，由 (4) 至多为
$$
 (\pi_m\times\pi_m)\{t\le\delta/2\le s,\ |t+s-\delta|\le2\gamma\}.
$$
投影 $P$ 的相应完整非对角块的 Hilbert–Schmidt 范数至多为 $\sqrt r/2$。事实上其平方是 $\mathrm{Tr}(P_{11}-P_{11}^2)$，低侧压缩 $P_{11}$ 的秩至多 $r$，本征值在 $[0,1]$。连同转置共轭方向的贡献，除以 $\sqrt r$ 后得到上式右侧的平方根。

先令 $m\to\infty$，对闭集用弱收敛上界，乘积测度也弱收敛。再令 $\gamma\downarrow0$，得
$p_{\delta/2}+\sqrt{Q_\delta+p_{\delta/2}^2}$。直线 $t+s=\delta$ 的乘积测度只来自原子对，这是逐条纤维积分的结果。最后用 $\sqrt{x+y^2}\le\sqrt x+y$ 即得 (12)。证毕。

## 5. 多层构造确实绝对可分

固定正整数 $J$，令 $\delta_j=3^{-j}$，$r_j=\lfloor m^{2-\delta_j}\rfloor$，$1\le j\le J$。记 $Q_j=Q_{\delta_j}$。在 $\pi$ 的原子上，对不同的 $t,s$，若 $t+s=\delta_j$ 就连边并以 $\delta_j$ 为标号。图中没有圈。否则在一个简单圈中取标号最大的边，它的两条相邻边均有更小的标号，因为同一顶点处相同标号的边有相同的另一个端点。由标号的选择，这两条邻边的标号都小于最大标号的一半。于是最大边两个端点的值也各小于最大标号的一半，矛盾。

图是可数二分图，$t=1$ 不参与任何边。故
$$
 \sum_{j=1}^J Q_j
 \le \left(\sum_{\text{左侧}}p_t\right)\left(\sum_{\text{右侧}}p_s\right)
 \le (1-p_1)^2/4,\qquad \sum_{j=1}^J p_{\delta_j/2}\le1-p_1 . \tag{13}
$$
这里二分图只使用参与边的顶点。对任意固定非负数 $e_j$，令 $E=\sum e_j,\ e_*=\max e_j$。同时用 (12)、(13) 和 Cauchy–Schwarz 得
$$
 \limsup\sum_j\sqrt{e_j/r_j}\,|\mathrm{Tr}(P_j W)|
 \le (1-p_1)\left(\sqrt E/2+2\sqrt{e_*}\right), \tag{14}
$$
其中 $P_j$ 是任意秩 $r_j$ 投影。所有 $j$ 都使用同一个弱极限。

现在固定 $0<\theta<1$，取
$$
 a=2(1-\theta),\qquad
 E=\frac{4(1-\theta)^2}{(1+4/\sqrt J)^2},\qquad e_j=E/J,
 \qquad X=a vv^*+\sum_{j=1}^J\sqrt{e_j/r_j}\,P_j,
$$
其中 $\|v\|=1$。由 (11) 和 (14)，
$$
 \liminf\mathrm{Tr}\,W(I+X)
 \ge1-(1-\theta)p_1-(1-\theta)(1-p_1)=\theta .
$$
这给出统一的最终正性。若任意大的 $m$ 仍有某个 $m\le n\le Cm$、某些投影和单位向量、某个迹为 1 的块正 $W$ 使配对小于 $\theta/2$，沿这列选择提取弱收敛子列就与上式矛盾。非零块正算符总能按迹归一化，故由可分锥的对偶性得到 $I+X$ 可分。任意酉共轭后的投影和向量也在允许范围内。因此迹归一化后为 AS。

令 $T=\mathrm{Tr}\,X,\ S=\mathrm{Tr}\,X^2$。每一对正算符的迹配对非负，所以 $S\ge a^2+E$。又 $T=a+\sum_j\sqrt{e_j r_j}=o(m)$，因为层数固定且每个 $\delta_j>0$。归一化后的超额纯度满足
$$
 D^2\left[\frac{D+2T+S}{(D+T)^2}-\frac1D\right]
 =\frac{S-T^2/D}{(1+T/D)^2}\ge a^2+E-o(1).
$$
先固定 $J,\theta$ 令 $m$ 增大，再让 $J$ 任意大、$\theta$ 任意小，得到 $\liminf_{m\to\infty}\inf_{m\le n\le4m}V_{\rm AS}(m,n)\ge8$。没有把随 $m$ 增长的层数代入固定层数的引理。

## 6. 宽矩形与固定 $m$

对 $n\ge4m$，令 $h=\lceil\sqrt m\rceil$，
$$
 b=\frac2{m+h},\qquad p=\phi_m(b)=2-b-\frac{2(m-2)b^2}{2-(m-3)b},\qquad
 k=\lceil(m-1)n/2\rceil .
$$
取秩 $k$ 的投影 $P$，取其像内的单位向量 $v$。由[联合负谱界定理 2](joint-bound.md)，$I+X$ 在 $X=bP+pvv^*$ 时归一化后为 AS。此处 $p\to2$，$mb\to2$ 且 $k/D\to1/2$，均对 $n\ge4m$ 一致。令 $\alpha=k/D$，有
$$
 S-T^2/D=p^2(1-1/D)+2bp(1-\alpha)+Db^2\alpha(1-\alpha),\qquad
 T/D=b\alpha+p/D.
$$
三项依次为 $4+o(1),o(1),(n/m)(1+o(1))$，分母 $(1+T/D)^2$ 一致趋于 1。得到宽矩形范围的相对下界。

对固定 $m$，取 $b=2/(m-1),p=0$ 和同一秩 $k$，亦为 AS。直接计算得 $D P_{\rm AS}\ge m^2/(m^2-1)-o(1)$。而[已有上界第 8 节](../appt-multilevel-counterexample/SHARP_ASYMPTOTIC.md)给出 $D P_{\rm APPT}\le m^2/(m^2-1)+o(1)$。这也可从下述第 7 节的单边差及全一向量检验得出：若 $\lambda_i$ 降序，$R=m(m-1)/2,\ L=m(m+1)/2,\ u=\lambda_{D-L+1}$，则 $\lambda_1\le3u$ 且 $\lambda_R\le (m+1)u/(m-1)$，后一式由最大纠缠向量的正负特征值直接配对得到。中间 $D-m^2+2$ 项位于 $[u,\rho u]$，$\rho=(m+1)/(m-1)$。由 $x^2\le(1+\rho)ux-\rho u^2$ 求和并对 $u$ 配方，其平方和至多为 $(1+\rho)^2/[4\rho(D-m^2+2)]$。其余固定多项的平方和为 $O_m(D^{-2})$，因为 $u\le1/(D-L+1)$。于是固定 $m$ 时两种超额纯度均等价于 $1/((m^2-1)D)$。

## 7. 用于封闭上下界的 APPT 一侧

以下复述[仓库平方和估计](../appt-multilevel-counterexample/SHARP_ASYMPTOTIC.md)的要点，便于独立阅读。设 $\lambda$ 是 APPT 的有序谱，沿用 $R,L,u$ 的记法。令 $\Delta_i=\lambda_i-\lambda_{D+1-i}$，$1\le i\le R$。把这些权重按任意排列填入 $m$ 阶对称零对角矩阵 $A$ 的上三角。则 $\|A\|_\infty\le2u$。事实上对任意非负单位 Schmidt 向量 $x$，把每对特征值分别放在相应负、正的非对角特征方向，剩下的 $m$ 个最小未使用特征值放到对角方向。对角方向的配对至多为 $u$，因此 $x^TAx\le2u$。任意实向量的二次型绝对值可用逐项绝对值后的二次型上界。

记 $w=\Delta_R,\ \eta_i=\Delta_i-w,\ S_1=\sum_i\eta_i$。把前 $m-1$ 项放在从第一顶点出发的边上，测试第一个坐标向量得 $\sum_{i<m}\eta_i^2\le4u^2$。另按上三角逐行降序填入 $\eta_i$，得到 $A_\eta$。对单位常向量 $e$ 有 $\sum_{i\ge m}\eta_i^2\le\|A_\eta e\|^2$。原因是若第 $j$ 行上三角最小项为 $v_j$，则该顶点的加权度至少为 $(m-1)v_j$，下一行的平方和至多 $(m-j-1)v_j^2\le (m-1)^2v_j^2/m$。逐行相加即可。给每条边再加 $w$ 并展开 $\|Ae\|^2$，得
$$
 \sum_i\eta_i^2\le8u^2-\frac{4(m-1)}m wS_1-(m-1)^2w^2,\qquad (m-1)w\le2u.
$$
以 $(\lambda_R+\lambda_{D-R+1})/2$ 为中心，每对距离之和为 $\Delta_i$，两边距离均至少为 $w/2$，中间未配对项的距离至多为 $w/2$。均值最小化平方距离，故
$$
 V=\sum_i\lambda_i^2-1/D\le\sum_i\eta_i^2+w S_1+Dw^2/4
 \le C_{m,n} u^2,\qquad C_{m,n}=\max\{8,4+D/(m-1)^2\}.
$$
若 $u>1/D$，前 $D-L+1$ 项距均值至少 $u-1/D$。故总有 $u\le 1/D+\sqrt{V/(D-L+1)}$。因 $C_{m,n}/(D-L+1)=O(m^{-2})$ 一致成立，对充分大 $m$ 有
$$
 D^2 V\le\frac{C_{m,n}}{(1-\sqrt{C_{m,n}/(D-L+1)})^2}
 \le (1+o(1))\max\{8,4+n/m\}.
$$
第 5、6 节的绝对可分下界与这一 APPT 上界夹出 (1)。沿任意总维数趋于无穷的序列，若 (2) 失败，可在偏差有正下界的子列中再取 $m$ 固定或 $m\to\infty$ 的子列。两者分别与第 6 节的固定维数极限及 (1) 的夹逼矛盾。证毕。
