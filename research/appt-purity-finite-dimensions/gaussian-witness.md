# 块正算符的有限秩逼近及 PPT 态的白噪声界

本文为书面证明草稿，讨论一般 PPT 态及其在任意酉共轭下仍为 PPT 的特例。无穷维极限均通过有限维不等式处理。尚未经独立评审或形式化认证，不作优先权声明。

## 1. 三个结论

用 $\|\cdot\|_1,\|\cdot\|_2,\|\cdot\|_\infty$ 分别表示迹范数、Hilbert–Schmidt 范数和算符范数。块正算符 $W=W^*$ 在一切乘积向量上的二次型非负。下文所称可分解算符指 $D=A+B^\Gamma$，其中 $A,B\succeq0$，$\Gamma$ 为一个因子的部分转置。转置另一个因子给出相同的锥，因为可对 $B$ 再作全转置。对偶锥背景可参见 [Johnston 与 Patterson 关于见证谱的工作](https://arxiv.org/abs/1708.05901)。

**定理 1**　设 $\mathrm{Tr}\,W=1$ 且 $W$ 块正。如果任一边际的算符范数为 $h$，则存在可分解算符 $D$ 满足
$$
 \mathrm{Tr}\,D\le1,\qquad \|W-D\|_2\le 10 h^{1/24}. \tag{1}
$$
下面较重要的是得到一种带有指定正谱子空间的逼近，见引理 1。

**定理 2**　对每个 $\epsilon>0$，存在与两因子维数无关的有限整数 $r_\epsilon$，使任何迹为 1 的块正 $W$ 都可写为
$$
  W=D+F+E,\qquad D=A+B^\Gamma,\qquad A,B\succeq0,\quad\mathrm{Tr}\,D\le1,
$$
$$
 F=F^*,\quad \mathrm{rank}\,F\le r_\epsilon,\quad
 \|F\|_2\le2,\quad E=E^*,\quad \|E\|_2\le\epsilon . \tag{2}
$$
这里有限秩项不要求具有符号或块正性。

**定理 3**　若 $I+X$ 为 PPT，即 $I+X\succeq0$ 且 $(I+X)^\Gamma\succeq0$，则
$$
 \left(1+\epsilon\|X\|_2+2\sqrt{r_\epsilon}\|X\|_\infty\right)I+X
 \quad\text{可分}. \tag{3}
$$
若 $I+X$ 在所有全局酉共轭后都为 PPT，则 (3) 在所有全局酉共轭后都可分。特别地，对任何一列 $\|X\|_2=O(1)$、$\|X\|_\infty\to0$ 的此类算符，可以把添加到 $I+X$ 上的单位阵系数取为 $o(1)$。这不证明有限尺寸下所有 APPT 态都绝对可分。

## 2. 准备

在 $\mathbb C^a\otimes\mathbb C^b$ 上，取第一因子分块 $W=(W_{ij})$，记 $H=\mathrm{Tr}_A W,\ K=\mathrm{Tr}_B W$。两个边际均正半定。若 $d_i=\mathrm{Tr}\,W_{ii}$，则
$$
 \|W_{ij}\|_1\le\sqrt{d_i d_j},\qquad
 \|W\|_2\le\mathrm{Tr}\,W . \tag{4}
$$
第一式来自固定第二因子向量后的二阶行列式估计和迹范数对偶，见[联合负谱界](joint-bound.md)。第二式由第一式按块平方求和得到。两个因子可交换，故 (4) 也适用于另一分块方向。$\Gamma$ 保持块正性、迹和 Hilbert–Schmidt 范数。若一个块正算符迹为零，则它为零。

先取 $\Gamma$ 为第一因子部分转置。令 $W$ 块正、迹为 1，$h=\|H\|_\infty$。对第二因子任意单位向量 $f$，按含 $f$ 的基分块，(4) 给出
$$
 \mathrm{Tr}[(I\otimes ff^*)W^2]\le\langle f,Hf\rangle\le h . \tag{5}
$$
同一估计适用于 $W^\Gamma$，因为其第二因子边际仍为 $H$。如果 $u$ 是 $W$ 或 $W^\Gamma$ 的单位本征向量，本征值为 $\alpha\ne0$，则
$$
 \|\mathrm{Tr}_A uu^*\|_\infty\le h/\alpha^2. \tag{6}
$$
这也是 $u$ 的最大 Schmidt 系数的平方，且等于 $\|(uu^*)^\Gamma\|_\infty$。

## 3. 随机压缩的二阶和三阶矩

令 $g\in\mathbb C^a$ 由独立标准圆对称复高斯变量组成，方差为 1。取
$$
 Y(g)=(\langle g|\otimes I) W (|g\rangle\otimes I)
     =\sum_{ij}\bar g_i g_j W_{ij}\succeq0.
$$
有 $\mathrm{Tr}\,Y=g^*Kg$，所以 $\mathbb E\mathrm{Tr}\,Y=1$，$\mathbb E(\mathrm{Tr}\,Y)^2=1+\mathrm{Tr}\,K^2\le2$。另有精确公式
$$
\begin{aligned}
 \mathbb E\mathrm{Tr}\,Y^2
   &=\mathrm{Tr}\,H^2+\mathrm{Tr}\,W^2,\\
 \mathbb E\mathrm{Tr}\,Y^3
   &=\mathrm{Tr}\,H^3+3\mathrm{Tr}[(I\otimes H)W^2]
        +\mathrm{Tr}\,W^3+\mathrm{Tr}(W^\Gamma)^3 .
\end{aligned} \tag{7}
$$
这里 $\mathrm{Tr}(W^\Gamma)^3$ 指 $\mathrm{Tr}[(W^\Gamma)^3]$。展开乘积后，对每个带横线指标与不带横线指标作双射配对并令配对指标相等。这个规则可由独立性、相位不变性和 $\mathbb E|g_i|^{2k}=k!$ 直接得到。三阶时恒等置换给出 $\mathrm{Tr}\,H^3$，三个对换给出中间的三项，两个三轮换的块乘积为 $\sum_{ijk}\mathrm{Tr}(W_{ij}W_{jk}W_{ki})$ 及 $\sum_{ijk}\mathrm{Tr}(W_{ji}W_{kj}W_{ik})$。第一行同理。

## 4. 同时取两个正谱部分

**引理 1**　若 $\tau=h^{1/6}\le1/4$，分别令 $A,B$ 为 $W,W^\Gamma$ 保留本征值至少为 $\tau$ 的部分，其余本征值置零。则
$$
 \mathrm{Tr}\,A+\mathrm{Tr}\,B\le1+4\tau,\qquad
 \|W-A-B^\Gamma\|_2\le4\tau^{1/4}. \tag{8}
$$

**证明**　记两列保留本征值合并为 $\alpha_1,\ldots,\alpha_k$，分别选用各自的正交单位本征向量。每个 $\alpha_i\le1$。从 $W$ 的向量 $u$ 构造 $x=(\langle g|\otimes I)u$，从 $W^\Gamma$ 的向量 $v$ 构造 $x=(\langle\bar g|\otimes I)v$。后一种构造利用 $Y(g)=Y_{W^\Gamma}(\bar g)$。以这些 $x$ 为列组成矩阵 $S$，令 $G=S^*S$。四个高斯因子的配对给出
$$
 \mathbb E\|x_i\|^2=1,\qquad
 \mathbb E(x_i^*Yx_i)=\alpha_i+\mathrm{Tr}[H\,\mathrm{Tr}_A(u_i u_i^*)]\ge\alpha_i, \tag{9}
$$
其中 $u_i$ 泛指相应的单位向量。第二式的两种配对分别给出本征值和边际项。

还需要
$$
  \mathbb E\|G-I_k\|_2^2\le 2k^2 h/\tau^2. \tag{10}
$$
将本征向量写作 $b\times a$ 的系数矩阵 $U$，列由第一因子指标标记。由 (6) 有 $\|U\|_2=1$，$\|U\|_\infty\le\sqrt h/\tau$。同一组的两列内积是 $g^*U^*Vg$ 或把 $g$ 换成 $\bar g$ 的量，均值为 Kronecker 符号，方差为 $\|U^*V\|_2^2\le h/\tau^2$。不同组给出形如 $g^T U^*Vg$ 的量或相应共轭，均值为零，二阶绝对矩至多为 $2\|U^*V\|_2^2$。逐项相加得 (10)。

令 $x_+=\max(x,0)$，对 Hermitian 矩阵以谱演算定义正部。对 $s\ge0$ 取
$$
 f(s)=\mathbb E\mathrm{Tr}(Y-sI)_+,\qquad
 f_0(s)=\sum_i(\alpha_i-s)_+.
$$
在 (9) 中只选 $\alpha_i>s$ 的列，先以 $(Y-sI)_+$ 控制 $Y-sI$，然后用 $\|SS^*\|_\infty\le1+\|G-I_k\|_2$，得
$$
 f_0(s)\le f(s)+\mathbb E[\|G-I_k\|_2\,\mathrm{Tr}\,Y]
 \le f(s)+2k\sqrt h/\tau . \tag{11}
$$
在 $s=0$ 处，$k\tau\le1+2k\tau^2$，故 $k\le2/\tau$，(11) 的误差至多 $4\tau$。这也给出了 (8) 的迹估计。

由 (7)、(4) 和 $H\preceq hI$，
$$
 \mathbb E\mathrm{Tr}\,Y^3-\sum_i\alpha_i^3
 \le4h+2\tau\le6\tau . \tag{12}
$$
因为两个未保留谱的正本征值之立方和各至多为 $\tau$，负值只会减小右侧所需的上界。为将 (12) 转给二阶矩，令 $d(s)=f(s)-f_0(s)$。有 $d\le1$，$d\ge-4\tau$，且 $s\ge1$ 时 $d\ge0$。积分恒等式
$$
 \int_0^\infty s\,d(s)\,ds=
 (\mathbb E\mathrm{Tr}\,Y^3-\textstyle\sum\alpha_i^3)/6
$$
来自对单个正数的正部积分。对 $t=\sqrt\tau$，先在 $[0,t]$ 用 $d\le1$，再在 $[t,\infty)$ 只保留正部并用 $1\le s/t$，得到
$$
\begin{aligned}
 \mathrm{Tr}\,W^2-\sum_i\alpha_i^2
 &\le\mathbb E\mathrm{Tr}\,Y^2-\sum_i\alpha_i^2
   =2\int_0^\infty d(s)\,ds\\
 &\le 2t+\frac2t\left(\tau+4\tau\int_0^1 s\,ds\right)
 =8\sqrt\tau .
\end{aligned} \tag{13}
$$
最后用 $\mathrm{Tr}(WA)=\mathrm{Tr}\,A^2$，$\mathrm{Tr}(WB^\Gamma)=\mathrm{Tr}\,B^2$，以及
$$
 |\mathrm{Tr}(AB^\Gamma)|
 \le(h/\tau^2)\,\mathrm{Tr}\,A\,\mathrm{Tr}\,B\le \tau^4 ,
$$
其中第一步逐个本征向量使用 (6)，第二步用迹和至多为 2。展开平方范数得上界 $8\sqrt\tau+2\tau^4\le16\sqrt\tau$。证毕。

将 $A+B^\Gamma$ 除以 $\max(1,\mathrm{Tr}\,A+\mathrm{Tr}\,B)$，Hilbert–Schmidt 误差至多再增加 $4\tau$。若 $\tau>1/4$ 则直接取零，(4) 足够。因此定理 1 成立。需要时可将 $h$ 换成边际算符范数的任何更大上界，同一证明成立。

## 5. 两个边际都有大本征值时

取两个边际的降序本征基。给定整数 $1\le k<l$，在两边都保留前 $k$ 个基向量及序号大于 $l$ 的基向量，分别标为 0 和 1。基数不足时允许相应部分为空。在这些基中作部分转置。设两边被删中段的边际质量合计至多为 $\eta$，记 $s=1/l$。每边 1 部分的边际算符范数至多为 $s$。设 $s\le4^{-12}$。令 $W'$ 为左右同时保留的局部压缩，嵌回原空间时补零。由 (4) 在两个分块方向上分别求和，所有涉及被删行或列的块的平方范数和至多为 $2\eta$，所以
$$
 \|W-W'\|_2\le\sqrt{2\eta}. \tag{14}
$$
以 $00,01,10,11$ 表示四个张量积子空间。只需在 $00$ 以外估计 $W'$ 与近似算符的差，因为所有涉及 $00$ 的行列可由秩至多 $2k^2$ 的项吸收。

**第一步，估计其余小块。** 将 $W'$ 限制在第二因子 1 部分，并沿第一因子分块为 $M_{ij}$。其对角块的算符范数至多为 $s$，迹记为 $a_i$，总和至多 1。由[矩形块估计中的式 (7)](as-asymptotic.md)，
$$
 \|M_{ij}\|_\infty\le 2\sqrt{s a_j},\qquad
 \|M_{ij}\|_1\le\sqrt{a_i a_j}.
$$
因此当 $i$ 属于第一因子 0 部分时，
$$
 \sum_{i\in0,j}\|M_{ij}\|_2^2
 \le 2\sqrt s\sum_{i\in0}\sqrt{a_i}\sum_j a_j
 \le 2\sqrt{ks}.
$$
这控制了从 $01$ 到 $01,11$ 的块。交换两因子得到从 $10$ 到 $10,11$ 的估计。加上共轭转置块，以上各块合起来的 Hilbert–Schmidt 范数至多 $4(ks)^{1/4}$。还剩 $11$ 上的对角块及 $01$ 与 $10$ 之间的矩形块。

**第二步，在 $11$ 上保留正谱。** 令 $Z=W'_{11,11}$，$c=\mathrm{Tr}\,Z$，取 $\sigma=s^{1/12}$。本节以第二因子作部分转置。可以找到只支持在 $11$ 的正算符 $A,B$，满足
$$
\begin{aligned}
 \mathrm{Tr}\,A+\mathrm{Tr}\,B&\le c+4\sigma,\\
 \|Z-A-B^\Gamma\|_2&\le4\sigma^{1/4},\qquad
 Z^\Gamma\preceq B+\sigma I.
\end{aligned} \tag{15}
$$
若 $c<\sqrt s$，由 (4) 直接取 $A=B=0$。否则 $Z/c$ 的两个边际的算符范数都至多 $\sqrt s$，引理 1 以这个上界、按交换后的因子顺序适用。保留谱截断后乘回 $c$ 即得 (15)，最后一式使用未保留的正本征值至多为 $c\sigma$。

**第三步，用正算符补全交叉块。** 令 $V=(W')^\Gamma$，$C=V_{00,00}$，$R=V_{00,11}$，$T=V_{11,11}=Z^\Gamma$。矩形块 $R$ 经过部分转置重排后恰是 $W'_{01,10}$。必须同时控制拟合精度和迹的支出。

取 $00$ 的任一单位乘积基向量 $u=e\otimes f$，任意 $v\in11$，令 $g$ 为第一因子 1 部分上的标准复高斯向量，$y=(\langle g|\otimes I)v$。于是
$\mathbb E(g\otimes y)=v$，$\mathbb E\|y\|^2=\|v\|^2$。在乘积向量
$$
 (\lambda e+g)\otimes(\lambda^{-1}f+y)
$$
上测试 $V$，取 $\lambda=s^{-1/4}$。对 $g$ 的共同相位平均后，$00$ 与 $11$ 之间的配对保留，$01,10$ 各自只贡献对角项。对高斯变量取期望，这两项至多分别为
$\lambda^2s\|v\|^2$ 和 $\lambda^{-2}$。第一项用第二因子 1 部分上的边际上界，第二项用第一因子求迹后该乘积方向的值至多为 1。与 (9) 同一配对公式给出
$$
 \mathbb E\langle g\otimes y,T(g\otimes y)\rangle
 =v^*T v+\mathrm{Tr}\big[(\mathrm{Tr}_A T)(\mathrm{Tr}_A vv^*)\big]
 \le v^*Bv+(\sigma+s)\|v\|^2 .
$$
因而令 $\omega=\sigma+s+\sqrt s$，对一切 $v$ 有
$$
 0\le u^*Cu+\sqrt s+2\mathrm{Re}\,u^*Rv+v^*(B+\omega I)v .
$$
在 $v$ 上取最小，再对 $00$ 的乘积基求和。设 $G=R(B+\omega I)^{-1/2}$，便得
$$
 \|G\|_2^2\le\mathrm{Tr}\,C+k^2\sqrt s .
$$
在 $00\oplus11$ 上取正算符
$$
 \widetilde B=\binom{G}{B^{1/2}}
                  \begin{pmatrix}G^*&B^{1/2}\end{pmatrix}.
$$
其 $11$ 块为 $B$，交叉块满足
$$
 \|R-GB^{1/2}\|_2
 \le\sqrt\omega\,\|G\|_2
 \le\sqrt{\omega(1+k^2\sqrt s)} . \tag{16}
$$
这里使用 $\sqrt{x+\omega}-\sqrt x\le\sqrt\omega$。部分转置重排矩阵元，保持此块的平方范数和。若 $11$ 为空，相关算符直接取零。

**第四步，合并并选择截断。** 令 $D_0=A+\widetilde B^\Gamma$。由 $c+\mathrm{Tr}\,C\le1$，
$$
 \mathrm{Tr}\,D_0\le1+\zeta,\qquad \zeta=4\sigma+k^2\sqrt s.
$$
用 $\max(1,\mathrm{Tr}\,D_0)$ 除 $D_0$ 得 $D$，改动的 Hilbert–Schmidt 范数至多为 $\zeta$。记 $Q$ 是 $00$ 的正交补投影。由 (14) 至 (16) 和第一步，
$$
 \|Q(W-D)Q\|_2\le
 \sqrt{2\eta}+4(ks)^{1/4}+4\sigma^{1/4}
 +2\sqrt{\omega(1+k^2\sqrt s)}+\zeta . \tag{17}
$$
取 $E=Q(W-D)Q,\ F=W-D-E$，则 $F$ 只涉及 $00$ 的行列，所以秩至多 $2k^2$。由于选取一组矩阵元在 Hilbert–Schmidt 范数下是正交投影，$\|F\|_2\le\|W-D\|_2\le2$。

最后说明 $k,l$ 如何与维数无关地选择。先取 $\eta>0$ 使 $\sqrt{2\eta}\le\epsilon/2$，取整数 $J\ge2/\eta$。从 $k_0=1$ 起，逐次取 $k_{j+1}>k_j$ 足够大，使 $k=k_j,l=k_{j+1}$ 满足 $s\le4^{-12}$ 且 (17) 除首项外之和至多为 $\epsilon/2$。这可行，因为固定 $k$ 后其余项随 $l\to\infty$ 全趋零。两个边际的迹和为 2，故 $J$ 段中至少一段的被删质量至多 $2/J\le\eta$。将该段代入 (17)，取统一的 $r_\epsilon=2k_J^2$ 即证定理 2。这个秩上界很大，本稿只用于说明一致性。

## 6. 从见证到可分性

对 $I+X$ 为 PPT 的情形，$\mathrm{Tr}[D(I+X)]\ge0$。由 (2)，
$$
 \mathrm{Tr}[W(I+X)]
 \ge1-\mathrm{Tr}\,D-\|F\|_1\|X\|_\infty-\|E\|_2\|X\|_2
 \ge-2\sqrt{r_\epsilon}\|X\|_\infty-\epsilon\|X\|_2.
$$
加入 (3) 指明的单位阵倍数后，对所有迹为 1 的块正算符配对非负，故可分。若原算符是 APPT，逐个酉共轭使用此结论，因为两个范数都酉不变。先给定 $\epsilon$，沿序列让 $\|X\|_\infty$ 趋零，再使 $\epsilon$ 任意小，便得定理 3。换成迹为 1 的态 $\rho$ 时可令 $X=ab\,\rho-I$，添加 $\alpha I$ 再归一化对应混入权重 $\alpha/(1+\alpha)$ 的完全混合态。

**推论 1（负谱前缀）**　令 $\nu_k(W)$ 是最大的至多 $k$ 个负本征值绝对值之和。则
$$
 \lim_{k\to\infty}\ \sup_{a,b,W}\frac{\nu_k(W)}{\sqrt k}
 =\frac1{\sqrt2},
$$
其中遍历所有有限维、迹为 1 的块正 $W$。事实上 $\nu_k$ 等于 $-\mathrm{Tr}(PW)$ 在秩至多 $k$ 的正交投影上的最大值。对单位向量 $v$，$(vv^*)^\Gamma$ 的负部平方范数为 $\sum_{i<j}s_i^2s_j^2\le1/2$。按 $B$ 的谱分解，$\nu_k(D)\le\sqrt{k/2}$。故由 (2) 有
$$
 \nu_k(W)\le\sqrt{k/2}+2\sqrt{r_\epsilon}+\epsilon\sqrt k .
$$
先让 $k$ 增大，再令 $\epsilon\downarrow0$。反方向取最大纠缠向量的部分转置，Schmidt 秩 $l$ 取满足 $l(l-1)/2\le k$ 的最大整数。负本征值绝对值总和为 $(l-1)/2$，给出下界。

**推论 2（所有秩 $k$ 投影的一致门槛）**　令 $b_k$ 是对所有有限维两因子系统中所有秩 $k$ 的正交投影 $P$，$I+bP$ 都可分的最大 $b\ge0$。则
$$
 \lim_{k\to\infty}\sqrt k\,b_k=\sqrt2.
$$
由于投影集合对酉共轭封闭，可分也可换成绝对可分。上个推论给出充分的 $b$。必要方向可在其下界构造中扩大第二个因子维数，把全部负特征方向用零特征方向补到秩 $k$，再用这个投影测试。该推论的量词遍历全部有限维数，单个固定尺寸可能有更高门槛。

## 7. 适用范围

式 (1) 在一个边际分散时直接以可分解算符逼近。式 (2) 允许边际集中，代价是一个秩界依赖精度的修正项。式 (3) 中的算符范数项正来自该修正，本证明没有消除这一项。即使对白噪声系数可取 $o(1)$ 的序列，也未由本稿证明白噪声系数可以恒为零。
