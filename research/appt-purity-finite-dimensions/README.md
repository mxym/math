# APPT、绝对可分性与最大纯度

设 $2\le m\le n,\ n>2,\ N=mn$。考虑 $\mathbb C^m\otimes\mathbb C^n$ 上的复密度矩阵。任意全局酉共轭后仍有正半定部分转置称为 APPT，任意全局酉共轭后仍可分称为绝对可分（AS）。本目录分别研究最大纯度 $\mathrm{Tr}(\rho^2)$、所有取等谱和给定谱的绝对可分性。

**阅读入口。** 要查具体尺寸，先看下表和[任意维数的双层切换点](exact-onset/README.md)。要查 APPT 能否推出 AS，见[两个下偏差](deficit-disk/README.md)、[一上一下](opposite.md)和[边界稳定性](two-outlier-stability.md)。两个集合的最大纯度和取等谱相同，仍不能推出集合相同。[Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的一般情形在这里没有解决。

本目录为有 AI 辅助的书面证明和计算机辅助证明。未经独立同行评议，未作 Lean 形式化，不主张文献优先权。各稿标出引用的公开结论、所用证书和适用范围。

## 1. 已完全分类的尺寸

下表每个尺寸下，**两种最大纯度相等，且有同一个唯一有序最优谱**。矩阵均需除以自身的迹。$P$ 为正交投影，$v$ 为单位向量。三类取等态如下。

* 单峰为 $I+2vv^*$，纯度 $A_N=(N+8)/(N+2)^2$。
* 三层为 $I+bP+\phi_m(b)vv^*$，其中 $Pv=v$，$0<b<2/(m-1)$，$\phi_m(b)=2-b-2(m-2)b^2/(2-(m-3)b)$。各维数稿逐项给出秩和确定 $b$ 的代数方程与隔离区间。
* 双层为 $(m-1)I+2P$，其中 $k=\mathrm{rank}\,P=\lceil(m-1)n/2\rceil$，纯度 $B_N(k)=((m-1)^2N+4mk)/((m-1)N+2k)^2$。

表中均列 $n$ 的范围。对应列写出的矩阵取遍所有取等态。

| $m$ 及证明 | 单峰 | 三层 | 双层 |
|---:|---:|---:|---:|
| [2](through-nine/README.md) | 无 | 无 | $\ge3$ |
| [3](through-nine/README.md) | 3–8 | 无 | $\ge9$ |
| [4](through-nine/README.md) | 4–13 | 无 | $\ge14$ |
| [5](through-nine/README.md) | 5–18 | 无 | $\ge19$ |
| [6](six/README.md) | 6–22 | 无 | $\ge23$ |
| [7](through-nine/README.md) | 7–26 | 无 | $\ge27$ |
| [8](through-nine/README.md) | 8–30 | 无 | $\ge31$ |
| [9](through-nine/README.md) | 9–34 | 无 | $\ge35$ |
| [10](ten/README.md) | 10–37 | 38–40 | $\ge41$ |
| [11](eleven/README.md) | 11–39 | 40–46 | $\ge47$ |
| [12](twelve/README.md) | 12–40 | 41–53 | $\ge54$ |
| [13](thirteen/README.md) | 13–41 | 42–60 | $\ge61$ |
| [14](fourteen/README.md) | 14–41 | 42–68 | $\ge69$ |
| [15](fifteen/README.md) | 15–42 | 43–77 | $\ge78$ |
| [16](sixteen/README.md) | 16–43 | 44–86 | $\ge87$ |
| [17](seventeen/README.md) | 17–43 | 44–95 | $\ge96$ |
| [18](eighteen/README.md) | 18–44 | 45–105 | $\ge106$ |
| [19](nineteen/README.md) | 19–44 | 45–116 | $\ge117$ |
| [20](twenty/README.md) | 20–45 | 46–127 | $\ge128$ |

[由矩形向其他总维数传递](transfer/README.md)另证 $m\ge21,\ mn\le900$ 的 109 个尺寸均为单峰。因此 **$m\le20$ 或 $mn\le900$** 的全部允许尺寸均已分类。例子包括 $30\times30$。传递证明只额外检验五变量不等式，沿用二十维证书。

## 2. 任意维数下的双层切换点和旧公式的判定

对每个 $m$，双层谱取得最大值当且仅当 $n\ge n_*(m)$，此时唯一有序最优谱如上。$m\le9$ 查表，$m\ge10$ 有
$$
 n_*(m)=1+\left\lfloor\frac{m^2+5m+7}{4}\right\rfloor+
 \mathbf1_{\{10,11,12,15,16,19,20,23,24\}}(m).
$$
见[切换点证明和有理证书](exact-onset/README.md)。这也给出 $m\ge25$ 时简化的上取整公式，延续[仓库原有的渐近切换点研究](../appt-exact-purity-onset-20261014/README.md)。

[Ahiable、Kothakonda 和 Winter 的猜想 6.7](https://arxiv.org/abs/2608.03390)中的值为 $\max\{A_N,B_N(k)\}$。参见 [Tran 的反例及长矩形结果](https://arxiv.org/abs/2611.01492)、[仓库高维分析](../../formalizations/appt-high-dimensional-review/README.md)及[按较小维数的分界](through-nine/README.md)。

* [首次失效的总维数是 380](first-failure/README.md)，该总维数只有 $10\times38$ 失效。上表三层列共 414 个尺寸，最大值均严格超过旧公式。
* [全维反例区间](failure-band/README.md)给出显式 AS 构造，且在指定的候选族及其凸包内判定何时严格超过旧公式。[少数例外谱值的 APPT 检验](spectral-test/README.md)与[投影秩受限的 AS 构造](restricted-rank/README.md)进一步扩展了反例范围。
* 对 APPT 的 $m\ge42$ 和 AS 的 $m\ge46$，旧公式成立当且仅当 $n\ge n_*(m)$。较小的正方形仍有待判定，不能据此称 42 或 46 是首个反例边长。

**剩余尺寸的计数。** 只问旧公式是否成立，以上显式结论未判定的范围为
$$
 \max(m,\lfloor900/m\rfloor+1)\le n<\ell_m.
$$
下表给出上端点。APPT 列只计 $21\le m\le41$，AS 列只计 $21\le m\le45$。将各行各 $m$ 的非负区间长度相加分别是 198 和 252。两组尺寸可以重叠。

| $m$ | APPT 的 $\ell_m$ | AS 的 $\ell_m$ |
|---:|---:|---:|
| 21–22 | 46 | 46 |
| 23–27 | 47 | 47 |
| 28–29 | 48 | 48 |
| 30–31 | 47 | 48 |
| 32–33 | 46 | 48 |
| 34–35 | 45 | 49 |
| 36–37 | 44 | 48 |
| 38–39 | 43 | 48 |
| 40 | 43 | 47 |
| 41 | 42 | 47 |
| 42–44 | 已判定 | 47 |
| 45 | 已判定 | 46 |

这些计数只指本目录的结论。在已知严格超过旧公式的尺寸中，还有许多尺寸缺少真正的最大值或取等谱。

## 3. 全维谱判据及其局限

令 $v,w$ 为正交单位向量，所列算符允许先归一化。下表前三行给出充要条件。最后一行给出部分边界及充分条件。

| 谱族 | 结论 | 证明 |
|---|---|---|
| $I+pvv^*-qww^*$，$p\ge0,\ 0\le q\le1$ | APPT 和 AS 均等价于 $p^2+4q\le4$ | [异号偏差](opposite.md) |
| $I-pvv^*-qww^*$，$0\le q\le p\le1$ | APPT 和 AS 均等价于 $4p+q^2\le4$ | [完整曲线和取等见证](deficit-disk/README.md) |
| 两个谱值，各自重数均至少为某绝对常数 $K_0$ | APPT 等价于 AS，含边界 | [大重数二值谱](two-level.md) |
| $I+pvv^*+qww^*$，$m\ge3,\ 0\le q\le p$ | APPT 等价于 $p^2+q^2\le4$。$q$ 充分小时 AS 也等价。等高时 $p=q\le7/5$ 保证 AS | [圆周端弧](boundary-consequences.md)、[全维等高界](two-spikes-all/README.md) |

* [联合负谱界](joint-bound.md)证明单个最大负幅度与全部负幅度之和可以用同一个 Schmidt 向量控制。它给出三层最优谱的 AS 证明，也允许中段在两端之间变化。
* 两个下偏差的推导还有[初步界](two-deficits.md)、[短弧](deficit-arc/README.md)与[等深的纯解析证明](equal-deficits.md)。两个上偏差可参看[三维因子估计](two-spikes.md)与[带秩条件的分块证明](rank-two-row.md)。后者注明已有的 $3\times3$ 等高精确结果。任意维数的全圆盘尚未证完。
* [两个例外值的稳定性](two-outlier-stability.md)允许其余任意多项有小偏差，给出包括 PPT 边界的精确 AS 结论。需要最低谱值和范数条件。长宽比有界时，[直接推论](boundary-consequences.md)包括迹一 APPT 态只要 $N\lambda_1$ 充分接近 3 就绝对可分。
* [显式可分球余量](uniform-ball.md)适用于所有 APPT 态，纯度不超过 $1/(N-1-10^{-26})$ 时一定绝对可分。关于平坦谱，依次见[近似结论](flat-spectra.md)、[平方范数有界时的精确结论](flat-exact.md)和[长矩形](flat-rectangular.md)。
* [高斯压缩](gaussian-witness.md)和[块正见证的局部逼近](local-witness.md)导出[白噪声量的有限维逼近](local-separability.md)。加入范数控制与局部可分余量后可得[精确局部判据](local-exact.md)。这些结果没有给出无条件的有限维截断。

## 4. 维数趋于无穷时

记 $\rho=n/m,\ L=\log m,\ V_{\mathcal C}=N^2(P_{\mathcal C}-1/N)$，其中 $P_{\mathcal C}$ 表示相应最大纯度。

* [一致渐近式](as-asymptotic.md)给出对所有 $n\ge m$ 一致的 $V_{\rm AS}\sim V_{\rm APPT}\sim\max\{8,4+\rho\}$。
* [精确最优谱定理](linear-optimizer.md)及其[范围扩展](delayed-loss.md)给出更强的有限维结论。任取 $0<\epsilon<32$，当 $m$ 充分大且 $\rho\ge4-(32-\epsilon)(\log L)/L$，两种最大纯度精确相等，全部最优谱由一族投影和单个峰值给出。特别地，$n=4m$ 时 $V_{\rm AS}=V_{\rm APPT}=8-16\sqrt{2/m}+o(m^{-1/2})$。此处尚无有效的起始维数。
* 对任意固定 $1\le C<4$，在 $1\le\rho\le C$ 上，由[图的平方和损失](graph-loss.md)、[加入剩余顶点后的加强](delayed-loss.md)和[非均匀分层](entropy-layers.md)有
  $$
  (32-o(1))\frac{\log L}{L}\le 8-V_{\rm APPT}\le8-V_{\rm AS}
  \le O\!\left(\frac{(\log L)^2\log\log L}{L}\right).
  $$
  下界构造的演变见 [Sidon 分层](sidon-layers.md)、[星形集中](star-concentration.md)与[随机标号](random-layers.md)。两端尚有对数因子差距。

## 5. 接近最优需要多少种谱值

[谱值个数定理](level-count.md)对任意谱形给出必要条件。设 $1\le\rho\le C<4$。若一列 APPT 态满足 $V=N^2(\mathrm{Tr}(\sigma^2)-1/N)\to8$，记 $D$ 为不同本征值个数，则
$$
 \liminf D(8-V)\ge8 .
$$
因此两类真正的最大纯度谱所需的不同谱值个数都趋于无穷。反向，若限制至多 $D$ 个谱值，且 $D\to\infty,\ D\le(1-\epsilon)\log_2\log m$，两类受限最优值在 $1\le\rho\le4$ 一致为
$$
 \max\{4+\rho,\ 8-8/D\}+o(1/D).
$$
该结论使用[固定层级递推](../appt-multilevel-counterexample/OPTIMAL_HIERARCHY.md)，另证层数随维数增长时的构造及不限制层间距离的上界。

**对真正最优谱的限制。** [谱值个数定理第 6 节](level-count.md#6-不限制谱值数时的二分结论)还给出对所有 $n\ge m$ 一致的二分结论。对充分大的 $m$，任一 APPT 或 AS 最大纯度谱，或者属于单峰加投影族、至多有三个谱值，或者至少有常数乘 $L/((\log L)^2\log\log L)$ 个谱值。不论长宽比如何变化，恰有四个不同本征值的谱最终都不可能最优。

## 6. 复算

每个含计算证书的子目录给出入口、依赖关系和运行记录。保留目录结构，在相应目录中用 Python 3.10 或更高版本执行稿内命令。例如二十维有限段用 `python3 -B verify20.py`，无穷尾段另用[全维切换点证书](exact-onset/README.md)。[传递证明](transfer/README.md)和[两个下偏差](deficit-disk/README.md)各有自己的 `python3 -B boxes.py`。高维极射线枚举需要数 GB 内存。运行记录用于核对中间计数，证明还依赖正文中的覆盖、归约及取等论证。
