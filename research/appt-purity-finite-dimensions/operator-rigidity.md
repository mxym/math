# 算符范数界接近取等时的能量估计

本篇证明[固定小边的 PPT 可分邻域](operator-neighborhood.md)所用的定量引理。这里 $m\ge2$ 固定，第二因子的维数 $n$ 可变。$\Gamma$ 总是第一因子转置。$\|\cdot\|_1,\|\cdot\|_2,\|\cdot\|_\infty$ 分别表示迹范数、Hilbert–Schmidt 范数和算符范数。所有 $O(\cdot)$ 的常数只依赖于 $m$，$o(1)$ 沿所取序列趋于零。本文为书面研究稿，未经独立评审或形式化验证。

## 1. 目标和余量

**定理。** 设 $W$ 是迹一块正算符，$U$ 是 Hermitian 收缩，置
$$
 B=W^\Gamma,\qquad S_0=I-U^\Gamma/m,\qquad
 g=\mathrm{Tr}(W S_0)=1-\mathrm{Tr}(B U)/m .
$$
部分转置的算符范数放大至多为 $m$，用每块的范数和分块 Cauchy–Schwarz 即得，故 $S_0\succeq0$。由[行块迹范数界](joint-bound.md#1-联合界)，$\|B\|_1\le m$，故 $g\ge0$。

当 $g\to0$ 时存在半正定矩阵 $\rho$ 和映射 $L:\mathbb C^n\to\mathbb C^m\otimes\mathbb C^n$ 满足
$$
\begin{gathered}
 \|W-\rho\|_1=o(1),\qquad
 \|L\|_2=O(1),\quad \mathrm{Tr}(L^*S_0L)=O(g),\\
 \mathrm{Tr}(P\rho)\ \le\ C_m \|PL\|_2^2+o(1)
 \qquad\text{对所有正交投影 } P . \tag{1}
\end{gathered}
$$
末项误差与 $P$ 无关。特别地，对 $S_0$ 在 $[a,\infty)$ 上的谱投影 $P$，有 $\mathrm{Tr}(P\rho)\le C'_m g/a+o(1)$。$a>0$ 可以随序列变化。保留 $g$ 的一次幂在后续证明中很重要。

选择第一因子正交基，写 $B_{ij}=(\langle e_i|\otimes I) B (|e_j\rangle\otimes I)$，$P_i=B_{ii}=W_{ii}$，$d_i=\mathrm{Tr}\,P_i$，$K=\sum_i P_i$。写 $e_i M$ 代表映射 $v\mapsto e_i\otimes Mv$。在任何基中，
$$
 m(1-g)=\sum_{ij}\mathrm{Re}\,\mathrm{Tr}(U_{ji}B_{ij})
 \ \le\sum_{ij}\|B_{ij}\|_1\le\sum_{ij}\sqrt{d_i d_j}\le m. \tag{2}
$$
因此每项从实部到迹范数的差至多为 $mg$，且 $d_i=1/m+o(1)$，$\|B_{ij}\|_1=1/m+o(1)$。第一项渐近式来自 $\sum_{i<j}(\sqrt{d_i}-\sqrt{d_j})^2=m-(\sum\sqrt{d_i})^2$。

## 2. 一个共同的右侧权重

本节和下一节只需对有限个第一因子基同时使用 (2)，包括标准基。说明一下这些基如何选取。下文要从关于单位向量 $a$ 的多项式中提取系数，或把一个向量限制在某个固定坐标超平面上再提取。也会用 $a=e_i+t e_j,\ b=e_j-\bar t e_i$ 这一族正交对。每个所需系数都是有限个取值的固定线性组合。事实上相应标量函数张成有限维空间，取值泛函张成其对偶，否则存在处处为零的非零函数。对齐次式可先按范数还原非单位向量的取值。变元及其共轭的单项式线性无关，这可通过实部虚部的可逆线性代换看出。各向量或正交对补成正交基即可。这样可在进行估计前一次固定所有取值点和基，个数只依赖于 $m$。

用 $\mathcal B$ 表示这组基，置
$$
 D=\sum_{b\in\mathcal B}\sum_{i,j}|B^{(b)}_{ij}|,
 \qquad |M|=(M^* M)^{1/2}.
$$
有 $\mathrm{Tr}\,D\le m|\mathcal B|$。逆根只在支撑上取，核上取零。下文写 $M\simeq N$ 表示
$$
 \|(M-N)D^{-1/2}\|_2=O(\sqrt g).
$$
参与比较的映射均消灭 $\ker D$，因为最右端都是某个 $B^{(b)}_{ij}$ 或其线性组合。这个关系可作固定次数的线性组合，可在左侧乘一致有界的算符，也蕴含 $\|M-N\|_1=O(\sqrt g)$。每个基本块 $A=B^{(b)}_{ij}$ 满足
$$
 \|A D^{-1/2}\|_2^2\le\mathrm{Tr}|A|,\qquad
 A D^{-1} A^*\preceq |A^*|. \tag{3}
$$
这是因为 $D\succeq |A|$，从而 $|A|^{1/2} D^{-1}|A|^{1/2}\preceq I$。

记 $Z=(I-U^2)^{1/2}$。在任一选定的基中令 $B_{ij}=V |B_{ij}|$ 为极分解。把 $U(e_i V)$ 与 $e_j I$ 右乘 $|B_{ij}|^{1/2}$ 后比较，平方差加上 $\|Z(e_i V)|B_{ij}|^{1/2}\|_2^2$ 恰为
$2(\|B_{ij}\|_1-\mathrm{Re}\,\mathrm{Tr}(U_{ji}B_{ij}))$。再在右侧乘收缩 $|B_{ij}|^{1/2}D^{-1/2}$ 得
$$
 U(e_i B_{ij})\simeq e_j |B_{ij}|,\qquad Z(e_i B_{ij})\simeq0. \tag{4}
$$
对于对角块尤其有 $(I-U)(e_iP_i)\simeq0$。

## 3. 从换基得到近似交换关系

本节恢复标准基。用 $B_{ab}$ 表示压到两个向量 $a,b$ 的块。对角关系 $(I-U)(a B_{aa})\simeq0$ 取系数，得到
$$
 U(e_i B_{kj}+e_j B_{ki})\simeq e_i B_{kj}+e_j B_{ki}
 \qquad\text{对任意 }i,j,k . \tag{5}
$$
这里取的是 $a_i a_j\bar a_k$ 的系数，$i=j$ 时只需乘二。同样 $Z$ 作用在该和上近似为零。

对于 $i,k\ne j$，在 $e_j^\perp$ 中对 $a$ 使用 (4) 中 $a,e_j$ 的非对角关系。$U(a B_{a j})$ 在第 $j$ 行之外近似为零。取 $a_i\bar a_k$ 的系数，得
$$
 U(e_i B_{kj})\ \text{在第 }j\text{ 行外近似为零},\qquad
 Z(e_i B_{kj})\simeq0 . \tag{6}
$$
若 $i,j,k$ 两两不同，把 (6) 代入 (5)，得到 $U(e_i B_{kj})\simeq e_j B_{ki}$。若 $i=j$，同一结论由 (5) 直接成立。若 $k=i\ne j$，在 (5) 中取第 $i,j$ 行，结合 (6) 给出
$$
 U_{ij}P_i\simeq B_{ij},\qquad
 U_{ji}B_{ij}\simeq P_i-U_{jj}P_i . \tag{7}
$$

我们说明所有 $U_{jj}P_i,\ i\ne j$ 在 $\simeq$ 意义下相同。对正交向量 $a,b$，由 (4) 有 $U_{aa} B_{ab}\simeq0$。取 $a=e_i+t e_j,\ b=e_j-\bar t e_i$，提取 $\bar t$ 的系数得到
$$
 U_{ji}B_{ij}+U_{ii}(P_j-P_i)\simeq0 .
$$
由 (7) 以及 $U_{ii}P_i\simeq P_i$，有 $U_{ii}P_j\simeq U_{jj}P_i$。另外，固定 $j$ 时，在 $e_j^\perp$ 内的任意正交对 $a,b$ 满足 $U_{jj}B_{ab}\simeq0$。这是 (6) 在以 $b$ 为指定方向的基中的结论，所需基仍是预先取好的有限组。对标准向量及其两两和差使用此式，就有 $U_{jj}P_i\simeq U_{jj}P_k$，$i,k\ne j$。若 $m=2$，只有一对不同指标，前面的对称性已足够。

取 $R=U_{22}P_1$ 表示这个公共项。由 (5) 至 (7)，$i\ne j$ 时有
$$
 U(e_i B_{ij})\simeq e_j(P_i-R),\qquad
 U(e_j P_i)\simeq e_i B_{ij}+e_j R .
$$
因 $Z(e_i B_{ij})\simeq0$，在第一式左侧再作用一次 $U$ 后近似为 $e_i B_{ij}$。故 $U(e_jR)\simeq e_jR$，并且 $Z(e_j(P_i-R))\simeq0$，后者用了 $ZU=UZ$。从 (5) 和 (6) 还得 $Z(e_j P_i)\simeq0$，从而 $Z(e_jR)\simeq0$。每个 $j$ 都可选取 $i\ne j$。

置 $C_{kj}=B_{kj}-\mathbf1_{k=j}R$。上述各式合起来正是
$$
 \boxed{\quad U(e_i C_{kj})\simeq e_j C_{ki},
 \qquad Z(e_i C_{kj})\simeq0\quad(i,j,k\text{ 任意}).\quad} \tag{8}
$$
保留 $R$ 的原因是随后需要平方范数的误差为 $O(g)$。仅有迹范数的收敛在这一步不够。

## 4. 取一列并控制其能量

固定 $k=1$。令 $L$ 的第 $j$ 行为 $L_j=C_{kj}D^{-1/2}$。由 (3) 它有一致有界的 Hilbert–Schmidt 范数。对 (8) 右乘 $D^{-1/2}$ 后，两个误差平方之和为 $O(g)$。另一方面，
$$
\begin{aligned}
 &\sum_{i,j}\left[\|U(e_i L_j)-e_j L_i\|_2^2+
                  \|Z(e_i L_j)\|_2^2\right]\\
 &\qquad=2m\|L\|_2^2-2\sum_{i,j}\mathrm{Re}\,\mathrm{Tr}(L_i^* U_{ji}L_j)
 =2m\,\mathrm{Tr}(L^* S_0 L).
\end{aligned}
$$
这给出 (1) 的能量估计。

## 5. 与原见证的比较

这一节用 $M\sim N$ 表示 $\|M-N\|_1=o(1)$。从 (7) 得 $U_{ij}P_i\sim B_{ij}$。因此
$$
 \mathrm{Tr}(U_{ji}U_{ij}P_i)=1/m+o(1),\qquad
 \mathrm{Tr}[(I-U_{ji}U_{ij})P_i]=o(1).
$$
这里使用了 (2)。由于 $U_{ij}$ 是收缩，后式给出 $U_{ji}U_{ij}P_i\sim P_i$，只需将 $P_i$ 拆成两个平方根作 Cauchy–Schwarz。故 $U_{ji}B_{ij}\sim P_i$。由 (4)、(7)，有 $R\sim0$ 且 $|B_{ij}|\sim P_i$。同样推理可以在任一固定基中进行。此处若对新基还需要别的换基取值，只用迹范数误差就够了，(4) 的迹范数版本直接由极分解估计及 $\mathrm{Tr}|B_{ij}|\le1$ 得到，无需扩大 $D$。所以
$$
 D\sim c K,\qquad c=m|\mathcal B| . \tag{9}
$$

设 $F$ 是 $U_{kk}$ 的谱投影，选取 $[1/2,1]$。由于 $U_{kk}P_k\sim P_k$，$U_{kk}P_i\sim0$ 对 $i\ne k$ 成立，沿相应谱子空间取逆可知
$$
 FP_k\sim P_k,\qquad F(K-P_k)\sim0 .
$$
故 $K\sim FP_k F+(I-F)(K-P_k)(I-F)$。使用正半定矩阵的估计
$\|\sqrt A-\sqrt B\|_2^2\le\|A-B\|_1$，得到
$$
 \|\sqrt D F-\sqrt c\,\sqrt{P_k}\|_2=o(1) . \tag{10}
$$
该平方根估计可在 $\sqrt A-\sqrt B$ 的本征基中逐对角元比较 $A-B$ 与平方根差的平方，再对对角元取绝对值求和。

令 $M$ 的第 $i$ 行为 $U_{ki}$，故 $\|M\|_\infty\le\sqrt m$，置 $V=M\sqrt{P_k}$，$\rho=VV^*$。由 (8) 及 $R\sim0$，
$$
 W_{ij}=B_{ji}\sim U_{ki}B_{jk}
 \sim U_{ki}P_k U_{jk} .
$$
最后一步因为 $B_{jk}=B_{kj}^*\sim (U_{kj}P_k)^*=P_k U_{jk}$。所以 $W\sim\rho$。同样
$$
 L\sqrt D F\sim M P_k F\sim V\sqrt{P_k}.
$$
对任意正交投影 $P$，写 $x=\mathrm{Tr}(P\rho)=\|PV\|_2^2$。由 (10) 和迹的循环性，
$$
\begin{aligned}
 x&=\mathrm{Tr}(M^*P V\sqrt{P_k})
 =\mathrm{Tr}(M^*P L\sqrt D F)+o(1)\\
 &=\sqrt c\,\mathrm{Tr}(V^*P L)+o(1)
 \le\sqrt{c x}\,\|P L\|_2+o(1) .
\end{aligned}
$$
末行对复数取实部。全部误差对 $P$ 一致，因为只使用了 $\|P\|_\infty\le1$。由算术几何平均得 $x\le c\|PL\|_2^2+o(1)$，即 (1)。
