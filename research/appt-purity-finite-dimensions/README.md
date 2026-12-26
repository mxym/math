# APPT、绝对可分性与最大纯度

[English guide and proofs](en/README.md) · [秩限制与二值谱证明索引](en/rank-guide.md) · [三个独立上偏差](en/three.md) · [负谱幂次和](en/moments.md) · [每个位置的 APPT 极值](en/extrema.md) · [统一纯度界](uniform-purity.md)

设 $2\le m\le n,\ n>2,\ N=mn$。考虑 $\mathbb C^m\otimes\mathbb C^n$ 上的复密度矩阵。任意全局酉共轭后仍有正半定部分转置称为 APPT，任意全局酉共轭后仍可分称为绝对可分（AS）。本目录分别研究最大纯度 $\mathrm{Tr}(\rho^2)$、所有取等谱和给定谱的绝对可分性。

**阅读入口。** 要查具体尺寸，先看下表和[任意维数的双层切换点](exact-onset/README.md)。要查 APPT 能否推出 AS，见[精确谱族与边界邻域](#3-绝对可分性的精确谱族)。两个集合的最大纯度和取等谱相同，仍不能推出集合相同。[Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的一般情形在这里没有解决。

本目录为有 AI 辅助的书面证明和计算机辅助证明。未经独立同行评议，未作 Lean 形式化，不主张文献优先权。各稿标出引用的公开结论、所用证书和适用范围。

**标准五维 Weyl–Bell 基。** [九个谱检验与构造证明](weyl-five.md)证明在 $\mathbb C^5\otimes\mathbb C^5$ 的标准 Weyl–Bell 基下，所有 APPT 对角态都可分，任意置换这 25 个系数也成立。分解使用 30 条直线和至多两个额外乘积态的退相干贡献。[精确脚本](weyl-five-check.py)只依赖 Python 标准库。[超出直线锥的例子](weyl-lines.md)给出四维和五维下只用直线无法分解的 APPT 态，[重构程序](weyl-examples-check.py)逐项还原了三个例子。结论仍限定在特定基及其局部酉像中。

**标准四维 Weyl–Bell 基。** [六个谱不等式与可分分解](weyl-four.md)回答 [Patra 和 Hiesmayr 第 13 页](https://arxiv.org/pdf/2610.12000#page=13)提出的一个后续方向。标准 $\mathbb Z_4^2$ Weyl–Bell 基下的每个 APPT 对角态都可分，在同一基内任意置换系数也可分。用 28 条线和至多一个额外乘积态的退相干贡献构造可分锥内的分解。[整数程序](weyl-four-check.py)验证 256 个候选泛函和两个仿射轨道。任意酉共轭可能离开这个基，故结论限定于上述方向。

**三次幂与局部对称性。** [三次幂比较](cubic-center.md)把允许自由平移的 APPT 精确半径扩展到 $1\le q\le3/2$，端点为 $(36/5)^{1/3}$。在 $4/3<q\le3/2$ 时，AS 一侧还需排除一般块正算符。[局部对称性定理](local-symmetry.md)给出足以保证可分的表示条件，当第二因子的每个非零不变子空间的维数都至少为 $m^2$ 时，所有谱均只需一个线性检验。

**四个或五个独立上偏差。** 在 $m\ge4$ 时，设 $X\succeq0$ 最多有五个非零本征值，按降序补零记为 $a,b,c,d,e$，令 $s=\mathrm{Tr}\,X^2$。若 $s\le40/(9+\sqrt{17})$，或 $e=0$ 且 $s\le625/196$，则 $I+X$ 的 APPT 和 AS 共同充要条件为
$$
 16-4s-4a(bc+de)+(be-cd)^2\ge0 .
$$
例如 $(a,b,c,d)=(11/10,1,4/5,3/\sqrt{28})$ 在 APPT 边界上，且不属于任何秩四 Schatten 保证球。见[给定权重的证明与两个边界例子](weighted-spectra.md)和[有理数计算器](weighted-spectra.md#testing-rational-examples)。范围外尚不能据此推出 AS。

**允许自由平移的谱扰动。** 对 $X\succeq0$，以 $d_q(X)=\min_c\|X-cI\|_q$ 度量它偏离标量的程度。[平移后的 Schatten 半径](centered-schatten.md)给出 $I+X$ 在 $1\le q\le4/3$ 和 $2\le q\le\infty$ 两段的 APPT、AS 共同最优保证半径，并处理两个符号有不同范数预算的情形。$m=2$ 时所有指数都覆盖。特别地，当
$$
 \sum_i(\lambda_i-\bar\lambda)^2\le\frac{m+1}{m-1}\lambda_N^2
$$
时，绝对可分。常数对每个 $m\times n$ 都最优，在非零谱上这个判据和 AS 边界的接触谱在缩放下唯一。见[共同分解和方差判据](compatible-minors.md)，其中也有跨两组行的一整批二阶子式同时为零的分解条件。

**见证的正负特征值数。** 设双体纠缠见证有 $p$ 个严格正特征值和 $q$ 个严格负特征值。[双线性映射的证明](bilinear-inertia.md)给出锐界
$$
 q\le\left\lfloor\frac{(p-1)^2}{4}\right\rfloor .
$$
等号时见证的值域恰为两个局部子空间的张量积，两维数之和为 $p+1$，相差至多一。每个 $p\ge3$ 都能构造取等例子。当 $p\le4$ 时，见证不能检测任何 PPT 态。当 $p=5$ 时，若能检测 APPT 态，[见证本身必支撑在三行三列](five-positive.md)。这将正特征值恰有五个的反例搜索归约到 $3\times3$，仍须解决该尺寸内的问题。另见[保留谱的凸比较的局部压缩](local-spectral-compression.md)和[早期秩界](positive-inertia.md)。

**单个二次方程能检验到哪里。** 每个乘积向量的系数矩阵的二阶子式都为零。对这些子式的任意一个复线性组合，允许单独选择纯态分解，要求每一项都满足这个方程。对所有整体酉方向、所有这样的方程都能做到，当且仅当
$$
 \lambda_1\le\lambda_{N-1}+2\sqrt{\lambda_N\lambda_{N-2}} .
$$
[证明与反例](single-quadric.md)说明了为何单个方程只能探测到这条界。APPT 满足它，AS 则要求同一个分解同时满足全部子式。以上证明为解析推导，可另用安装了 NumPy 的 Python 运行 [bilinear-check.py](bilinear-check.py) 检查有限例子。

**秩受限半径与二值谱。** 设 $X\succeq0$，$\mathrm{rank}\,X\le k$。对 $I+X$ 的 Schatten $q$ 范数扰动球，$1\le q\le18/7$ 时所有维数和所有秩上限的 APPT、AS 精确半径都相同。$18/7<q\le\infty$ 时只剩 $m\ge4,\ k=4$ 尚未判定。对高值重数 $k$、低值重数 $l=N-k$ 的二值谱，现有证明尚未覆盖 $k=4<\binom m2$ 和 $3\le l<\min(1891,\binom{m+1}2)$。见[结论、证明依赖及复算方法](en/rank-guide.md)与[有序极值计算器](two-level-extrema.py)。半径结论针对整个球，单个球外谱需要另行判断。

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

## 3. 绝对可分性的精确谱族

下文 $v,w,z$ 为正交单位向量，$P$ 为正交投影，$R=m(m-1)/2,\ J=m(m+1)/2$。谱和矩阵均可先归一化。表中每行在所列范围内给出 APPT 和 AS 共同的充要条件。

| 谱族及范围 | 共同判据 | 证明 |
|---|---|---|
| $I+pvv^*-qww^*$，$p\ge0,\ 0\le q\le1$ | $p^2+4q\le4$ | [异号偏差](opposite.md) |
| $I-pvv^*-qww^*$，$0\le q\le p\le1$ | $4p+q^2\le4$ | [双下偏差](deficit-disk/README.md) |
| $I+bP$，$\mathrm{rank}\,P=r(r-1)/2,\ 2\le r\le m,\ b\ge0$ | $0\le b\le2/(r-1)$，取较高谱值的重数 | [三角数秩](triangular.md) |
| $I+pvv^*+qww^*$，$p\ge q\ge0,\ m\ge3$ | $p^2+q^2\le4$ | [任意比例的圆盘](upper-disk.md) |
| $I+pvv^*+qww^*+rzz^*$，$p,q,r\ge0,\ m\ge3$ | $p^2+q^2+r^2+pqr\le4$ | [任意维数的三上偏差](three-upper-all.md) |
| $I+bP+pvv^*$，$Pv=v$，$R\le\mathrm{rank}\,P\le N-J$，$p,b\ge0$ | $b\le2/(m-1)$ 且 $p\le\phi_m(b)$ | [高端一项](joint-bound.md) |
| $I+bP-pvv^*$，$Pv=0$，$R\le\mathrm{rank}\,P\le N-J$，$p,b\ge0$ | $b\le2/(m-1)$ 且 $p\le1-(m-1)b^2/[2(2-(m-2)b)]$ | [低端一项](bottom-singleton.md) |

最后两行中，除对应的例外项外，允许将中间 $N-m^2$ 个位置的谱值独立改到 $[1,1+b]$，详见对应稿件的谱排序。在 $3\times n$ 上还有更强的[最低六项判据](three-rows-tail.md)。只要 $\lambda_{N-5}=\lambda_N>0$，最大三项与最低项之比分别减 1 得 $p,q,r$ 后，$p^2+q^2+r^2+pqr\le4$ 就是 APPT 与 AS 的共同充要条件，中段所有谱值只须满足排序。对[二值谱](two-level-exact.md)，若高值重数 $k<R$，现已覆盖[除 $k=4$ 外的所有情形](en/rank-guide.md)。若低值重数 $l<J$，则已覆盖 $l=1,2$ 和[$l\ge1891$](two-modes.md)。中段 $R\le k\le N-J$ 已全部覆盖。[大重数平台与一个例外项](large-plateaus.md)将此结论扩展到三值谱 $(a,H^{[k]},L^{[j]})$ 和 $(H^{[k]},a,L^{[j]})$，只要求谱降序且 $k,j$ 充分大，另允许满足稿内条件的中间谱值。

**两个上偏差加一个下偏差。** $I+\alpha xx^*+\beta yy^*-buu^*$ 的 APPT 充要条件为 $\alpha^2+\beta^2\le4(1-b)$。在此条件下，若 $u$ 的第二大 Schmidt 系数足够小，则当前方向可分，门槛与维数无关，见[混合偏差的邻域](mixed-neighborhood.md)。若 $x,y$ 都与 $u$ 的两个 Schmidt 支撑的张量积正交，则有[显式的局部缩放证明](mixed-filter.md)。

**尚未解决。** $m\ge3$ 的一般 APPT 谱问题仍然开放。两个偏差的三种符号组合已分别处理。三个独立的上偏差已经处理。[四项和五项](weighted-spectra.md#5-four-independent-upper-deviations)目前有平方和限制。[两个负幅度的边际归约](two-marginal-reduction.md)记录了一个更强候选不等式的必要条件和条件推论。

**APPT 轨道里的具体方向。** 由 [Mergen 公开稿的极小方向结论](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.html)可知，若 $Z$ 为 APPT，且当前方向的 $Z^\Gamma$ 奇异，则 $Z$ 可分。我们在[核维数与两端重数](singular-transpose.md)中证明，非零时若核至少二维，则整个谱绝对可分，两端必须为比例 $(m+1)/(m-1)$ 的平台。所有使部分转置最小本征值在酉轨道上达到最小的方向也都可分。固定 $m$ 时，这些方向还有[独立于长边的可分邻域](kernel-neighborhood.md)。轨道其余方向仍需研究。

### 3.1. 块正算符与一般扰动

* [任意维数的双上偏差](upper-disk.md)证明迹一块正见证的两个最大负幅度满足 $\mu_1^2+\mu_2^2\le1/4$。证明使用[多行分解](multirow-coupling.md)、[投影估计](upper-end.md)和[整数区间程序](upper-disk-check.py)。最后的区间计算也可改用[八个固定区间上的系数证明](upper-coefficients.md)。较早的[等高锐界](sharp-two.md)、[不等高圆弧](upper-arc.md)和[另一端圆弧](boundary-consequences.md)仍可单独阅读。

* [三个独立上偏差](three-upper-all.md)先在[三行系统](three-upper.md)用两个对称函数比较边际和最优 Schmidt 系数，再将剩余行合并，给出三个最大负幅度的全部非负线性组合的锐界。系数均正且取等时，见证必为 Schmidt 秩三纯态投影的部分转置。后两项等高时另有[不依赖区间证明的解析推导](three-joint.md)。
* [两个边际的平方根](marginal-roots.md)给出矩阵不等式和共同边际估计。[三角数秩稿](triangular.md)由此得到迹一块正算符最大的 $k$ 个负幅度之和至多为 $(\sqrt{1+8k}-1)/4$，全部负幅度的平方和至多为 $(m-1)/(2m)$，[立方和至多为 $1/8$](triangular.md#5-负部的其他幂次和)。因此对正半定扰动，Schatten $3/2$ 范数下的精确绝对可分半径是 2。精化见[行子空间的尾质量](triangular-tail.md)和[半数以内的边际纯度](half-purity.md)。
* [全部负谱幂次和与正扰动半径](negative-moments.md)证明每个实数 $1\le p<\infty$ 下，$\sum_i\mu_i^p$ 的最大值为 $\max_{2\le r\le m}\binom r2 r^{-p}$，按整数 $r$ 取最大值。对 $X\succeq0$，$I+X$ 的精确 APPT 和绝对可分保证半径在全部 Schatten $q$ 范数下一致，$1\le q\le\log 3/\log 2$ 时均为 2。
* 对 $X\succeq0$，若 $\|X\|_{\rm F}^2\le2.10$ 且 $E=E^*$、$\|E\|_{\rm F}\le0.0005$，则 $I+X+E$ 只要 PPT 即可分，任一零配对的迹一块正见证都是纯态投影的部分转置。见[三次迹估计](cubic-radii.md)和[有理数复算](cubic-radii-check.py)。
* 额外限制 $\mathrm{rank}\,X\le k$ 时，[秩受限精确半径](en/rank-guide.md)对 $k\ne4$ 或 $m\le3$ 覆盖所有 $q$，在 $k=4,\ m\ge4$ 时覆盖 $1\le q\le18/7$。对 Frobenius 范数，令 $r\le m$ 为满足 $\binom r2\le k$ 的最大整数，半径恰为 $\sqrt{2r/(r-1)}$。另见[固定边数的图谱半径](colex-radius.md)，其中 $1\le\alpha\le2$，对 $r\ge10^6$ 的任意图或至多 $r+1$ 个非孤立顶点的图均给出同一个极图。
* 设 $X\succeq0$ 的本征值为 $b_i$。$\sum b_i^2/(2+b_i)\le1$ 或 $\sum b_i^2\le2m/(m-1)$ 都保证 $I+X$ 绝对可分。参见[谱判据的证明](triangular.md#4-正扰动谱判据)、[正扰动外侧的 PPT 邻域](positive-neighborhood.md)和[任意符号的扰动](signed-perturbations.md)。[加强的余量定理](signed-margin.md)将有符号谱函数 $F_\theta$ 的门槛在 APPT 条件下提高到 $1.0001$，在当前方向为 PPT 且 $\theta\ge0.004$ 时提高到 $1+10^{-9}$ 并允许独立误差。
* 给定方向时，[三行系统的秩条件](smaller-spike.md)允许任一上偏差的 Schmidt 秩至多为二。[两行正算符与多行向量](two-row-tail.md)允许额外多行和任意秩的两行正算符。双 qutrit 完整证明依次使用[行 Gram 恒等式](row-gram.md)、[对角项分配](row-shift.md)和[角度区间证书](row-angle.md)。

### 3.2. 边界、邻域和有序本征值

* [所有二值 APPT 谱和有序本征值的上下界](two-level-exact.md)给出全部尺寸、全部位置的公式。设 $c_k$ 为高低重数 $k,N-k$ 下允许的最低谱值与最高谱值之比的最小值，只需一个至多三阶矩阵。令 $A_k=1/(k+(N-k)c_k)$，则 $\lambda_k\le A_k,\ \lambda_{k+1}\ge c_k A_k,\ \sum_{i\le k}\lambda_i\le k A_k$，取等谱唯一。另列出 AS 也可达到的范围。可用[有理数脚本](two-level-extrema.py)计算。
* 令 $k=r(r-1)/2,\ 2\le r\le m$。在迹一 APPT 和 AS 集合中，第 $k$ 大本征值的最大值均为 $(1+2/(r-1))/(N+r)$。当 $m\ge3$，第二大本征值的最大值为 $(1+\sqrt2)/(N+2\sqrt2)$。见[有序本征值及其邻域](upper-outliers.md#4-有序本征值的精确最大值)，以及[上偏差稳定性](upper-stability.md)和[双 qutrit 圆盘邻域](disk-stability.md)。固定 $k$ 后，若第 $k$ 大本征值相对最优值的亏损至多为 $D/m$，对每个固定 $D>0$，$m$ 充分大时不论 $n$ 多大都能推出 AS，见[长宽比不受限的版本](upper-outliers.md#6-不限制长宽比时的有序本征值门槛)。
* 固定 $m$、任意 $n\ge m$ 时，[算符范数邻域](operator-neighborhood.md)将以单位阵为中心的可分半径 $1/m$ 对 PPT 算符提高到 $(1+\eta_m)/m$，其中 $\eta_m>0$。证明使用[接近取等的能量估计](operator-rigidity.md)。[对称张量构造](operator-counterexample.md)给出另一侧界，对普通 PPT 的保证半径在 $m\ge3$ 时至多为 $1/(m-1)$，因而 $\eta_m$ 不能取统一正常数。[两端谱值的稳定性](edge-stability.md)允许第 3 节最后两行的平台分裂，也覆盖 $\lambda_N/\lambda_1$ 充分小的所有 APPT 谱。
* 在 $3\times n$ 上存在不依赖 $n$ 的 $\epsilon>0$，使 $\lambda_{N-5}-\lambda_N\le\epsilon\lambda_1$ 的 APPT 谱都绝对可分。见[最低六项的稳定性](three-rows-tail.md#4-允许最低六项分裂)。这不要求 $\lambda_2-\lambda_3$ 也小。
* 任意 $2\le m\le n$ 时，若 $m\lambda_N\le10^{-11}\lambda_1$，APPT 就蕴含 AS。见[最低谱值的显式门槛](rectangular-margin.md)，其中也给出了同时允许 Frobenius 范数误差和算符范数误差的可分邻域。若相对某一共同谱值只有 $O(m)$ 项偏差，[推论 7](rectangular-margin.md#5-只有线性多个偏差时可以去掉最低谱值下界)去掉了一上一下或两下稳定性定理中的最低谱值下界。
* [两个例外值的稳定性](two-outlier-stability.md)处理一上一下或两下，须有最低谱值和范数条件。长宽比有界时，[直接推论](boundary-consequences.md)包括迹一 APPT 态只要 $N\lambda_1$ 充分接近 3 就绝对可分。[多个上偏差的稳定性](upper-outliers.md)处理三角数秩、任意三个上偏差的中心及整个双上偏差圆盘。
* [所有有限 Schatten 指数的邻域](moment-stability.md)允许正扰动超出精确保证半径一个固定比例。对 $1\le q\le Q<\infty$，该比例只依赖 $Q$，给定方向检验 PPT 即可推出可分。若 $q$ 在 $(2,\infty)$ 的固定紧区间内，给定任意固定倍数，小边充分大时同样成立。
* [只用谱两端的可分球](edge-ball.md)取 $e$ 为最高 $R$ 项和最低 $J$ 项组成的表。$(m^2-1)\sum e_i^2\le(\sum e_i)^2$ 即可推出绝对可分。若已知 APPT，则 $m^2-1$ 可换成 $m^2-1-\delta_m$，其中 $\delta_m>0$ 与 $n$ 无关，见[两端可分球的邻域](edge-ball-stability.md)。
* [统一纯度界](uniform-purity.md)适用于所有维数。APPT 态的纯度不超过 $1/(N-1.01)$ 时一定绝对可分。证明将[早期余量](uniform-ball.md)中的 $10^{-26}$ 提到 $0.01$。关于平坦谱，依次见[近似结论](flat-spectra.md)、[平方范数有界时的精确结论](flat-exact.md)和[长矩形](flat-rectangular.md)。
* [任意有符号扰动的定量比较](quantitative-flat.md)以显式二次矩控制需要加入的白噪声。[超平面内的可分球](hyperplane-ball.md)证明中心 $I-\psi\psi^*$ 的球在 $\psi$ 纠缠时有正半径，最大 Schmidt 系数平方 $h\to1$ 时半径渐近于 $\sqrt{2(1-h)}$，$h\to0$ 时半径趋于 1 且亏损为 $h$ 阶。[统一可分球](hyperplane-uniform.md)在 $h\le4/5$ 时给出半径下界 $2/5$，[大权重估计](hyperplane-sharp.md)在 $4/5\le h<1$ 时给出下界 $(1+1/(2h(1-h)))^{-1/2}$，后一界恰好在 Schmidt 秩二时取等。
* [两个 Schmidt 坐标的联合估计](joint-compression.md)给出 $X\succeq0$、$\|X\|_\infty\le1/60$、$\|X\|_{\rm F}^2\le2.04$ 时 $I-X$ 从 PPT 推出可分的证明，也处理有正负两种符号的扰动。若 $0\preceq X\preceq bI$，$b\le1/32$，$b\,\mathrm{Tr}\,X\le2$，还可用[压缩矩阵两端的估计](two-modes.md)。
* [正特征值估计](positive-slots.md)证明，若迹一块正算符任一边际的算子范数至多 $1/21$，前三个特征值之和严格小于 $3/2$。[边际归一化判据](normalized-marginal.md)限制了能够检测四个独立上偏差的见证。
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

在本目录下执行 `python3 -I -B verify-spectral-families.py` 可依次运行[谱族证明的 31 项算术检查](verify-spectral-families.py)。需要 Python 3.10 或更新版本，仅使用标准库。各项计算验证有限不等式或程序输出，解析推导仍需独立审阅。另见[英文索引](en/rank-guide.md#4-reproducibility)。

每个含计算证书的子目录给出入口、依赖关系和运行记录。保留目录结构，在相应目录中用 Python 3.10 或更高版本或 C++20 编译器执行稿内命令。本轮的检查只需 Python 3.10 以上标准库，在本目录执行下列命令即可。

~~~sh
python3 -B upper-end-check.py
python3 -B upper-coefficients-check.py
python3 -B upper-disk-check.py
python3 -B frobenius-204-check.py
python3 -B uniform-purity-check.py
python3 -B flat-subtractions-check.py
python3 -B two-level-extrema.py --self-test
~~~

双上偏差先运行第一项，再在第二、三项中任选其一，分别核对固定区间系数和自适应整数区间证明。接下来三项检查有理常数比较，最后一项为极值计算的自测。书面归约仍需单独审阅。以下四份较早的区间证明可以独立复算。

| 结论 | 检验 | 输出 |
|---|---|---|
| 双 qutrit 完整圆盘 | [C++20](row-angle-check.cpp) | [六个区域](row-angle-check.txt) |
| 三行系统的秩条件 | [Python](smaller-spike-check.py) | [两个区域](smaller-spike-check.txt) |
| 全维数等高秩二 | [Python](sharp-two-check.py) | [整数区间](sharp-two-check.txt) |
| 全维数不等高圆弧 | [C++20](upper-arc-check.cpp) | [两个区域](upper-arc-check.txt) |

二十维有限段用 `python3 -B verify20.py`，无穷尾段另用[全维切换点证书](exact-onset/README.md)。[传递证明](transfer/README.md)和[两个下偏差](deficit-disk/README.md)各有自己的 `python3 -B boxes.py`。高维极射线枚举需要数 GB 内存。运行记录用于核对中间计数，证明还依赖正文中的覆盖、归约及取等论证。
