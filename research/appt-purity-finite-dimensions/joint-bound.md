# 块正算符的两个负谱量及一类 APPT 谱的绝对可分性

**相关结果。** 另一端只有一个更低谱值的情形见[低端一项](bottom-singleton.md)，两种判据的邻域见[两端谱值稳定性](edge-stability.md)。

本稿为独立的书面推导，不用极射线枚举、数值优化或形式化库。它研究 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的一个谱族。尚未经外部同行评议，不作优先权断言。

## 1. 联合界

设 $2\le m\le n$。称 $\mathbb C^m\otimes\mathbb C^n$ 上的 Hermitian 算符 $W$ 为块正，若它在所有乘积向量上的二次型非负。记
$$
  \nu(W)=\sum_{\lambda_i(W)<0}|\lambda_i(W)|,\qquad
  \mu(W)=\max(0,-\lambda_{\min}(W)).
$$

**定理 1**　对每个块正的 $W$，存在同一个向量 $q\in\mathbb R_+^m$，满足
$$
  \sum_i q_i^2=\mathrm{Tr}\,W,\qquad
  \nu(W)\le\sum_{i<j}q_i q_j,\qquad
  \mu(W)\le\max_{i<j}q_iq_j. \tag{1}
$$
反过来，给定 $q$，取 $\psi=\sum_i q_i|ii\rangle$ 和 $W=(\psi\psi^*)^\Gamma$ 即同时取等。这里 $\Gamma$ 表示第二子系统的部分转置。这个 $W$ 在乘积向量上的二次型是模平方，谱由 $q_i^2,\pm q_iq_j$ 及补零构成。

**证明**　取 $W$ 的最小特征值的单位本征向量，写出 Schmidt 分解
$$
  v=\sum_{i=1}^m s_i e_i\otimes f_i,\qquad \sum_i s_i^2=1,
$$
以零系数和正交向量补齐到 $m$ 项。按第一因子基 $e_i$ 分块，记 $W_{ij}=(\langle e_i|\otimes I)W(|e_j\rangle\otimes I)$。各 $W_{ii}\succeq0$，取 $d_i=\mathrm{Tr}\,W_{ii}$ 和 $q_i=\sqrt{d_i}$。以下两步始终使用这一组数。

第一步，块正性给出
$$
 |\langle x,W_{ij}x\rangle|^2
 \le\langle x,W_{ii}x\rangle\langle x,W_{jj}x\rangle .
$$
这来自固定 $x$ 后第一因子上二阶主子式非负。在任意酉矩阵 $U$ 的正交本征基中对角求迹，再用 Cauchy–Schwarz，得到 $|\mathrm{Tr}(UW_{ij})|\le\sqrt{d_i d_j}$。对 $U$ 取最大值得 $\|W_{ij}\|_1\le\sqrt{d_i d_j}$。这是已知的非对角块迹范数估计，亦见 [POVM-Matrix Bounds on Entanglement Witnesses and New Absolutely Separable Spectra](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.html)。按块应用迹范数三角不等式，
$$
  \|W\|_1\le\sum_{ij}\|W_{ij}\|_1\le\left(\sum_i q_i\right)^2 .
$$
由 $2\nu(W)=\|W\|_1-\mathrm{Tr}\,W$ 得第一条负谱估计。特别地，迹为零的块正算符只能为零。

第二步，给定 $\epsilon>0$，取 $r_i=\sqrt{d_i+\epsilon}$。令 $\zeta_i$ 独立均匀取三次单位根，构造乘积向量
$$
  w=\left(\sum_i\frac{s_i}{\sqrt{r_i}}\zeta_i e_i\right)
     \otimes\left(\sum_j\sqrt{r_j}\,\overline{\zeta_j} f_j\right).
$$
展开相位平均，只有正、负相位指标的多重集合相等的项保留。全相同的指标只计一次，得到
$$
 \mathbb E ww^*=vv^*
   +\sum_{i\ne j}s_i^2\frac{r_j}{r_i}
        |e_i f_j\rangle\langle e_i f_j|.
$$
由块正性、$W_{ii}\succeq0$ 以及 $f_j$ 的正交性，
$$
\begin{aligned}
 -\langle v,Wv\rangle
 &\le \sum_i\frac{s_i^2}{r_i}
      \sum_{j\ne i} r_j\langle f_j,W_{ii}f_j\rangle\\
 &\le \sum_i s_i^2\frac{d_i}{r_i}\max_{j\ne i}r_j
 \le \max_{i\ne j}r_i r_j.
\end{aligned}
$$
令 $\epsilon\downarrow0$ 即得 (1)。取 $v$ 的 Schmidt 基使这一步可与第一步直接合用。证毕。

**推论 1**　若 $\mathrm{Tr}\,W=1$，则 $\mu\le1/2$。记 $u=\max\{1/m,\mu\}$，有
$$
  2\nu+1\le \left(2\sqrt u+\sqrt{(m-2)(1-2u)}\right)^2. \tag{2}
$$
将 $q$ 降序排列。令 $z=(q_1^2+q_2^2)/2$，则 $z\ge u$，且
$\sum_i q_i\le2\sqrt z+\sqrt{(m-2)(1-2z)}$。右侧在 $[1/m,1/2]$ 上非增，得到 (2)。对 $m>2$，从 $1/m$ 到 $1/2$ 的每个指定 $\mu$ 都能在 (2) 中取等，只需在定理 1 的反向构造中取前两项 $\sqrt{\mu}$、其余项 $\sqrt{(1-2\mu)/(m-2)}$。当 $m=2$ 时以 $q_1=q_2=1/\sqrt2$ 取等。

## 2. 单个较大特征值与有界其余谱

定义
$$
  \phi_m(b)=2-b-\frac{2(m-2)b^2}{2-(m-3)b},
  \qquad 0\le b\le\frac{2}{m-1}.
$$

**定理 2**　若 $0\le b\le 2/(m-1)$ 且 $0\le p\le\phi_m(b)$，则对任意 $0\preceq X\preceq I$ 及单位向量 $v$，
$$
  I+bX+pvv^* \tag{3}
$$
迹归一化后绝对可分。这里不要求 $X$ 与 $vv^*$ 对易。

**证明**　可分正算符锥的对偶正是块正算符锥。这也直接来自有限维分离定理，因为单位乘积投影集合紧，其凸包紧且迹恒等于 1。任取块正 $W$。在 $W$ 的本征基中 $X$ 的对角元介于 0 和 1，于是
$$
 \mathrm{Tr}\,W(I+bX+pvv^*)\ge
 \mathrm{Tr}\,W-b\nu(W)-p\mu(W)
 \ge \sum_i q_i^2-b\sum_{i<j}q_iq_j-p\max_{i<j}q_iq_j . \tag{4}
$$
下面给出 (4) 末式对所有非负 $q$ 都非负的充要条件。令 $q$ 降序排列，固定前两项之和及其余各项之和。把前两项平均、其余各项平均，平方和下降或不变，全部两两乘积之和及最大乘积上升或不变。故只需检验 $q=(1,1,t,\ldots,t)$，$0\le t\le1$，另有全零向量平凡。条件变成
$$
 p\le 2+(m-2)t^2-b\left(1+2(m-2)t+\frac{(m-2)(m-3)}2t^2\right). \tag{5}
$$
在 $t=1$ 得 $b\le2/(m-1)$。在此范围，右侧最小值为 $\phi_m(b)$，取于 $t=2b/(2-(m-3)b)$。$m=2$ 时直接为 $p\le2-b$。故 (4) 非负。任意全局酉共轭保留 (3) 的形式，归一化后即为绝对可分态。证毕。

令 $R=m(m-1)/2,\ J=m(m+1)/2,\ N=mn$。

**定理 3**　设迹归一化前的有序特征值为
$$
  1+b+p,\quad
  (1+b)^{[R-1]},\quad
  c_1,\ldots,c_{N-m^2},\quad
  1^{[J]},\qquad 1\le c_i\le1+b,\qquad b,p\ge0 ,
$$
方括号表示重数。下列三项等价。

1. 归一化后的谱为 APPT。
2. $b\le2/(m-1)$ 且 $p\le\phi_m(b)$。
3. 归一化后的谱绝对可分。

从 1 到 2，按降序谱与 $(\psi\psi^*)^\Gamma$ 的升序谱反向配对，取 Schmidt 系数为 $q$，就得到 (4) 末式非负的必要条件。前 $R$ 项容纳所有负特征值，末 $J$ 项容纳所有正特征值。零系数可由连续性处理。应用 (5) 即得 2。这给出 [Tran 研究的三值谱 APPT 判据](https://arxiv.org/abs/2611.01492) 中首项重数为一、两端重数足够的情形，同时允许中间各项自由变化。从 2 到 3 用定理 2，把第二项至中间部分按区间 $[1,1+b]$ 写入 $I+bX$，并取 $Xv=v$。$b=0$ 时无需构造中间比例。从 3 到 1 用乘积态的部分转置仍为正半定。证毕。

**应用范围**　取 $c_i$ 全为端点即覆盖 $I+bP+pvv^*$，其中 $P$ 是秩 $k\in[R,N-J]$ 的投影且 $Pv=v$。这提供了三层纯度候选的绝对可分性证明。它也适用于仓库中[充分大维数、临界窗口的一项优化结论](../appt-critical-purity-optimizer-20261014/PAPER.md)所得到的同形谱，只要使用该稿相应的维数和参数前提。对一般 APPT 谱，第二至第 $R$ 项或末 $J$ 项可以各自不等，单凭 (1) 不能逐项控制这些特征值的贡献。
