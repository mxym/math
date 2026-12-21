# APPT 纯度的有限维极值

本目录研究任意全局酉变换下仍具有正部分转置的复密度矩阵，所求量为纯度 $\mathrm{Tr}(\rho^2)$ 的最大值及所有取等谱。

## 结果

- [十一维全部尺寸及取等谱](eleven/README.md)给出 APPT 和 AS 的精确解。$11\times n$ 的最优谱在 $n\le39$ 时为单峰，$40\le n\le46$ 时有三个特征值，$n\ge47$ 时为双层谱。

- [块正算符的有限秩逼近及 PPT 态的白噪声界](gaussian-witness.md)给出一般 PPT 态的可分化估计。作为推论，对任意维数、任意秩 $k$ 的正交投影 $P$，保证 $I+bP$ 绝对可分的统一最大系数满足 $b_k\sim\sqrt{2/k}$。

- [绝对可分态最大超额纯度的一致渐近式](as-asymptotic.md)以任意块正算符为检验对象，给出 $m\to\infty$ 时对所有 $n\ge m$ 一致的 $(mn)^2(P_{\rm AS}-1/(mn))\sim\max\{8,4+n/m\}$。因此总维数增大时，两类态的最大超额纯度之比一致趋于 1。该推导沿用仓库的 APPT 多层构造和上界，另证绝对可分下界。

- [首次失效的总维数](first-failure/README.md)为 **380**。所有总维数更小的系统都满足 AKW 最大纯度公式。总维数为 380 时，只有 $10\times38$ 超过该公式。见[附加验证](first-failure/first.py)。

- [十维全部尺寸及取等谱](ten/README.md) 给出 APPT 和 AS 的精确解。在 $10\times38$、$10\times39$、$10\times40$ 中唯一有序最优谱有三个不同特征值，分别对应秩 $148,154,161$。在 $n\le37$ 时为单峰，在 $n\ge41$ 时为双层谱。见[整数与有理数计算](ten/check.py)及[记录](ten/verification.txt)。

- [块正算符的联合负谱界](joint-bound.md)给出适用于任意维数的绝对可分充分条件，并证明一类带单个较大特征值、两端有足够重数的谱满足 APPT 当且仅当绝对可分。该证明无需计算机枚举。

- [较小局部维数至 9 的完整分类](through-nine/README.md) 和[整数验证](through-nine/verify.py)给出 $2\le m\le9,\ n\ge m,\ n>2$ 的所有最大值及取等谱。特别地，$7,8,9$ 维的切换点依次为 $27,31,35$。对 $m\ge9,\ mn\le314$ 也给出单峰最优谱。
- 结合 [Tran 的反例](https://arxiv.org/abs/2611.01492)，[AKW 猜想 6.7](https://arxiv.org/abs/2608.03390) 对固定 $m$ 的全部允许 $n$ 成立当且仅当 $m\le9$。该推论只分类哪些 $m$ 具有这个全称性质。

- [六维定理和推导](six/README.md) 给出 $6\times n$ 的全部尺寸，以及 $6\le m\le n$ 且 $mn\le134$ 的结论。后一个范围的唯一有序最优谱是 $(3,1,\ldots,1)/(mn+2)$。适用于 APPT 和绝对可分态。
- [整数验证程序](six/verify.py) 和[运行记录](six/verification.txt) 覆盖极射线枚举、有限比较及无穷尾段的系数符号。运行命令为 `python3 -B six/verify.py`，仅需 Python 3.10 或更高版本的标准库。

已有公开证明覆盖 $6\times n$ 在 $n\ge23$ 时的 APPT 最大值、唯一有序谱和最小切换门槛。六维稿特别研究 $6\le n\le22$ 的全局上界及取等条件，并给出贯通两段的同一套证书。具体文献及适用范围见稿内。

## 研究范围

本目录为有 AI 辅助的书面数学与计算机辅助证明，未经外部同行评审，未作 Lean 形式化或优先权声明。沿用仓库的[高维纯度分析](../../formalizations/appt-high-dimensional-review/README.md)与[充分大局部维数下的门槛研究](../appt-exact-purity-onset-20261014/README.md)。对固定维数的证明单独给出，不将渐近阈值直接代入小维数。纯度极值相同不蕴含两个态集合相同。
