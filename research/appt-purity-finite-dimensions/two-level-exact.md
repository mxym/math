# 所有二值 APPT 谱、每个有序本征值和每个前缀和的极值

**结论。** 在任意有限双体尺寸中，给定两个重数，APPT 的精确比例门槛由一个至多三阶矩阵给出。它也决定任意 APPT 态的相应谱间隙比、前缀和及单个有序本征值的锐界。每个界都有唯一的有序取等谱。绝对可分（AS）达到同一界的充要条件就是这个二值取等谱属于 AS。第 4 节列出已能确认的范围。

本篇使用 [Hildebrand 的部分转置谱检验](https://arxiv.org/abs/quant-ph/0502170)、[Rowlinson 的普通图定理](https://www.sciencedirect.com/science/article/pii/0024379583901313)及第 2 节对含对角项的极值问题的证明。普通图定理适用于无自环图，第 2 节另行处理每个对角项代价为一、对角元为 2 的矩阵。全文为书面研究稿，未经独立同行评议或形式化验证，不作优先权主张。

## 1. 只需三阶矩阵的公式

设 $2\le m\le n,\ N=mn$，记
$$
 K_r=r(r-1)/2,\quad J_r=r(r+1)/2,\quad R=K_m,\quad J=J_m .
$$
对 $0\le s\le r$、$\sigma=\pm1$，定义 $L_\sigma(r,s)$ 为以下对称矩阵的最大本征值。
在前 $r$ 个指标上取 $\mathbf1\mathbf1^t+\sigma I$，另加一个对角元为零的指标，以 1 连接前 $s$ 个位置，其他项均为零。$s=0$ 时可省去最后一个指标，$L_\sigma(r,0)=r+\sigma$。$s>0$ 时按前 $s$ 项、余下 $r-s$ 项和新增的一项分组，只须求
$$
 \begin{pmatrix}
 s+\sigma&r-s&1\\
 s&r-s+\sigma&0\\
 s&0&0
 \end{pmatrix} \tag{1}
$$
的最大实本征值。若 $s=r$，删去第二行列。确实，最大本征向量可取非负，并在每个非空组内平均。下文下标 $-,+$ 分别取 $-1,+1$。

固定 $1\le k<N$，写 $l=N-k$。按下表定义 $c_k$。

| 范围 | 选取整数 | $c_k$ |
|---|---|---|
| $k<R$ | $k=K_r+s$，$0\le s<r$ | $L_-(r,s)/(L_-(r,s)+2)$ |
| $R\le k\le N-J$ | 无 | $(m-1)/(m+1)$ |
| $l<J$ | $l=J_r+s$，$0\le s\le r$ | $1-2/L_+(r,s)$ |

**定理 1。** 非零二值谱 $(a^{[k]},b^{[l]})$，$a\ge b\ge0$，为 APPT 当且仅当 $b\ge c_k a$。这里方括号表示重数，可以先不归一化。

**定理 2。** 设 $\lambda_1\ge\cdots\ge\lambda_N$ 是迹一 APPT 态的有序本征值，令 $A_k=1/(k+l c_k)$，$B_k=c_k A_k$。则
$$
 \boxed{\quad
 \lambda_{k+1}\ge c_k\lambda_k,\qquad
 \sum_{i\le k}\lambda_i\le k A_k,\qquad
 \lambda_k\le A_k,\qquad
 \lambda_{k+1}\ge B_k .
 \quad} \tag{2}
$$
其中任一个等号均等价于
$$
  (\lambda_i)=(A_k^{[k]},B_k^{[l]}). \tag{3}
$$
另有 $\lambda_1\ge1/N,\ \lambda_N\le1/N$，等号只在均匀谱成立。因此所有位置的上下界均已给出。最低位置 $k=N-1$ 对应 $c_k=0$，(2) 不需除以零。

## 2. 纯态部分转置最大的若干个正项

**引理 3。** 对 $1\le l\le J_m$，写 $l=J_r+s,\ 0\le s\le r$。设 $x_i\ge0$，$\sum_{i=1}^m x_i^2=1$。从
$$
 x_i^2\ (1\le i\le m),\qquad x_i x_j\ (1\le i<j\le m)
$$
中取最大的 $l$ 项求和，再对 $x$ 取最大。结果恰为 $L_+(r,s)/2$。

将 $x$ 降序排列。选择最大的 $l$ 个乘积，并列时按指标对 $(i,j),\ i\le j$ 的字典序。选中的位置只要降低一个指标仍被选中。若选中了 $t$ 个对角位置，则它们恰为前 $t$ 个，前 $t$ 个指标之间的乘积全被选中，其余指标之间的乘积都未选中。总和的两倍是一个对称矩阵的二次型，其矩阵为
$$
 D=\begin{pmatrix}
 I+\mathbf1\mathbf1^t&C\\ C^t&0
 \end{pmatrix}.
$$
$C$ 的每列由开头的 $a_j$ 个 1 和随后的零组成，$0\le a_j\le t$，$e=\sum_j a_j=l-J_t$，$1\le t\le r$。反过来，按定义 $L_+(r,s)$ 所用的位置给出可达下界。当 $r=m$ 时必有 $s=0$，无须增加指标。

写 $\lambda=\lambda_{\max}(D)$。若 $e>0$ 则 $\lambda>t+1$，由在核心常数向量后增加一个足够小的正坐标即得。消去前 $t$ 个坐标，得到
$$
 \lambda(\lambda-1) y
   =\big[C^t C+aa^t/(\lambda-t-1)\big]y,\qquad a=(a_j)_j,
$$
其中 $y\ne0$ 是最大本征向量在余下指标上的部分。由于 $\|C^tC\|_\infty\le e$（这里矩阵范数取算符范数），有
$$
 (\lambda-t-1)[\lambda(\lambda-1)-e]\le\sum_j a_j^2 . \tag{4}
$$
令 $\Lambda=L_+(r,s)=r+1+u$。当 $s>0$ 时只有一列，(4) 对该候选取等，故
$$
 u[\Lambda(\Lambda-1)-s]=s^2.
$$
$s=0$ 时 $u=0$，等式仍成立。令 $h=r-s,\ z=s/(r+u),\ v=(s+u)/(r+u)$，直接由上式得
$$
 \Lambda u=s v,\qquad 1-u=(1-z)(1+v),\qquad 0\le v\le1. \tag{5}
$$

若 $e=0$，已得 $\lambda\le\Lambda$。否则只须在 (4) 左边代 $\Lambda$ 后证明它不小于右边，因为该左边在两个因子均为正时严格递增。记
$$
 b=r-t,\qquad H=b(b+1)/2,\qquad e=bt+H+s .
$$
将代入后的左边减去 $te$，由 (5) 得
$$
 \begin{aligned}
 &(\Lambda-t-1)[\Lambda(\Lambda-1)-e]-te\\
 &=(r+u)[\Lambda(b+u)-e]\\
 &=(r+u)[H+bu-zh]\\
 &=(r+u)[b+H-h+(h-b-bv)(1-z)]. \tag{6}
 \end{aligned}
$$
分两种情形。

* 若 $h\le b+H$，方括号最后一式等于 $z(b+H-h)+(1-z)(H-bv)$，非负，因为 $H\ge b$。用 $\sum a_j^2\le te$ 即可。
* 若 $h>b+H$，则 $H+s<t$。固定和及每项上界时，把两项中较小者向较大者转移直到其中一项为零或为 $t$，平方和不减。因此 $\sum a_j^2\le b t^2+(H+s)^2$。令 $w=h-b-H=t-H-s>0$，在 (6) 右边加回 $te-b t^2-(H+s)^2=(H+s)w$，得
$$
 H w+(h+u)(H-bv)\ge0 .
$$
故两种情形均有 $\lambda\le\Lambda$，引理证毕。

## 3. 反序配对和唯一性

设 $x_i$ 是纯态的 Schmidt 系数，允许补零。相应纯态投影的部分转置 $W$ 有 $J$ 个正向槽位 $x_i^2,x_i x_j$，$R$ 个负向槽位 $-x_i x_j$，以及 $N-m^2$ 个零。这里槽位可以取零值。整体酉轨道上与 $W$ 配对的最小值是谱的反序配对。对一切这样的 $W$，配对非负即为 APPT。

当 $k\le R$，二值谱的最小配对是 $b$ 减去 $(a-b)$ 乘最大的 $k$ 个非对角乘积之和。将该和对 $x$ 取最大，即求 $k$ 条边的普通图最大谱半径的一半。由 [Rowlinson 定理](https://www.sciencedirect.com/science/article/pii/0024379583901313)，$k=K_r+s$ 时极图可取 $r$ 点完全图和一个新顶点连接的 $s$ 条边，故得到表中第一行，$k=R$ 时也得到第二行的值。

当 $R\le k\le N-J$，用尽全部负向槽位后剩余高项均可放在零槽位。全部非对角乘积之和至多 $(m-1)/2$，均匀 Schmidt 系数取等，给出第二行。若 $l<J$，最小配对则为 $a$ 减去 $(a-b)$ 乘最大的 $l$ 个正项之和。由引理 3 得到第三行。这证明定理 1。

对一般有序谱，把前 $k$ 项和后 $l$ 项分别在各组内作全部置换的平均，记平均值为 $a,b$。所得矩阵仍属于凸且酉不变的 APPT 集合。由定理 1，
$$
 \lambda_{k+1}\ge b\ge c_k a\ge c_k\lambda_k,\qquad ka+lb=1.
$$
于是 (2) 全部成立，其中任意取等都要求 $a=A_k,\ b=B_k$，包括 $c_k=0$ 的情形。

若 $c_k=0$，则 $l=1$，谱奇异，秩二检验 $\lambda_1\le\lambda_{N-1}+2\sqrt{\lambda_N\lambda_{N-2}}$ 直接给出 (3)。以下设 $c_k>0$。在两组平均谱上取使配对为零的 $W$ 并排好其本征基。这样的 $W$ 由上述证明中的极图或均匀向量给出，且有正、负本征值，因为平均谱正定。把原谱在同一基下分别作组内置换，所得每一项与 $W$ 的配对非负，而平均为零，因此每一项的配对均为零。

任一组内若 $W$ 有两个不同的本征值，交换得到零配对的两个谱项，就说明组内所有谱值相同。若 $W$ 在该组恒定，该常数必非零，因为第一组含负本征值、第二组含正本征值。由[奇异部分转置稿引理 3](singular-transpose.md#2-零配对确定的矩阵块)，与 $W$ 零配对的 APPT 算符在对应非零本征空间内必为标量。故这组也只含一个值。这就证明 (3)。反向由定理 1 立得。

## 4. AS 的已知可达范围

令 $Z_k$ 具有 (3) 的谱。每条 (2) 对 AS 都成立，且在 AS 中能达到其中一条界，当且仅当 $Z_k$ 绝对可分，此时同样能达到其他三条界。由唯一性可知，若有一个 $Z_k$ 不能达到，则该位置对 AS 的相应极值全部严格。这也使用 AS 态集合的紧性。

以下任一条件足以保证达到。

1. $R\le k\le N-J$。用[联合负谱界](joint-bound.md#2-单个较大特征值与有界其余谱)。
2. $k<R$，且 $k$ 是三角数、$k=2$，或 $4k/L_-(r,s)^2\le2.04$。后一条件特别包括全部 $k\ge11325$。这是[带秩限制的半径定理](rank-moments.md#1-结论)在 $q=\infty$ 的应用。进一步由[迹与平方范数判据](trace-radius.md)推到全部 $k\ge1035$，还包括某些更小的 $k$。具体令 $\Lambda=L_-(r,s)$。此处 $Z_k$ 正比于 $I+2P_k/\Lambda$，故可用该文定理 1 检验 $\epsilon=1-\Lambda^2/(2k)$ 和 $\Delta=1-(\Lambda^2+\Lambda)/(2k)$。
3. $l=1$ 或 $l=2$。用[两个下偏差](deficit-disk/README.md)。
4. $799980000\le l<J$。用[下偏差定理](flat-subtractions.md#4-two-levels-and-the-positive-eigenvalues-of-witnesses)。
5. $m=2$。这里也可直接由第 1、3 项覆盖全部位置。

这里没有证明一般 APPT 与 AS 等价，也没有证明所有剩余二值谱的等价性。例如 $m\ge4,\ k=4$ 尚不能直接应用上述各项。

## 5. 计算某一个位置

[计算脚本](two-level-extrema.py)只依赖 Python 3.10 以上标准库。执行 `python3 -B two-level-extrema.py 4 7 4 --digits 15`，输入依次为两个局部维数和从 1 开始的位置。这个例子返回 $0.060644846240811\le A_4\le0.060644846240812$，以及 $c_4,B_4$ 和前四项和的界。AS 输出只使用第 4 节中第 1 至 4 项的充分条件，其中对 $\epsilon,\Delta$ 的检验用 64 次有理数二分得到的 $\Lambda$ 下界。未命中时表示脚本尚不能判定。

当 $s>0$ 时，(1) 的最大本征值是 $[r+\sigma,r+\sigma+1]$ 内下式的唯一根，
$$
 (x-r-\sigma)[x(x-\sigma)-s]-s^2=0.
$$
这是对 $x I-(\mathbf1\mathbf1^t+\sigma I)$ 作 Schur 补得到的。右端点的上界也可由最大行和看出。在该区间两个因子非负并随 $x$ 严格递增。程序用有理数二分，并把最终区间向外舍入。执行 `python3 -B two-level-extrema.py --self-test` 可以检查三次式、归一化及部分已知的特殊值。
