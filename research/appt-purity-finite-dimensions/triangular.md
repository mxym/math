# 任意三角数秩的精确门槛和一般正扰动

研究 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。下列证明只用有限维矩阵的解析不等式，不依赖数值检验、区间程序、极射线枚举或预先解决的低秩个案。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

## 1. 结论

取 $m,n\ge2$，$d=\min(m,n)$。对 $\mathbb C^m\otimes\mathbb C^n$ 上迹一块正算符 $W$，记 $\mu_1\ge\mu_2\ge\cdots$ 为严格负本征值的绝对值，不足补零。写
$$
 N_k=\sum_{i=1}^k\mu_i,\qquad v=\sum_i\mu_i^2=\mathrm{Tr}\,W_-^2 .
$$

**定理 1。** 有
$$
 N_k\le\frac{\sqrt{1+8k}-1}{4},\qquad
 v\le\frac{d-1}{2d} . \tag{1}
$$
对 $k=r(r-1)/2$、$2\le r\le d$，第一式的最优常数为 $(r-1)/2$，取等当且仅当 $W$ 是 Schmidt 系数为 $1/\sqrt r$ 重复 $r$ 次的纯态投影的部分转置，允许局部酉和补零。第二式的取等者对应 $r=d$。对于正整数 $k$，若它不具有上述形式，则第一式严格。

**定理 2。** 设 $X\succeq0$，本征值为 $b_1\ge\cdots\ge b_{mn}\ge0$。以下任一条件保证 $I+X$ 绝对可分，
$$
 \boxed{\qquad \sum_i\frac{b_i^2}{2+b_i}\le1
 \qquad\text{或}\qquad
 \sum_i b_i^2\le\frac{2d}{d-1} .\qquad} \tag{2}
$$
第二式给出所有正半定扰动的精确 Frobenius 半径。第一式不使用局部维数。

**推论 3。** 对 $2\le r\le d$，$P$ 为任意秩 $r(r-1)/2$ 正交投影，$b\ge0$，
$$
 \boxed{\quad I+bP\ \text{为 APPT}
 \quad\Longleftrightarrow\quad b\le \frac2{r-1}
 \quad\Longleftrightarrow\quad I+bP\ \text{绝对可分}.\quad} \tag{3}
$$
条件只涉及较高本征值的重数。这里说正算符绝对可分时，默认除以自身的迹。较低本征值重数为三角数是另一道问题。

当 $k$ 是一般正整数，(1) 给出 $I+bP$ 的充分范围 $b\le4/(\sqrt{1+8k}-1)$。例如 $k=2$ 时，本文不能推出最优的 $\sqrt2$，该问题另见[双上偏差等高稿](sharp-two.md)。

## 2. 局部变分与共同边际

取权 $b_1\ge\cdots\ge b_{mn}\ge0$，记 $V=\sum_i b_i\mu_i$。在迹一块正截面上，可以对 $V$ 或 $v$ 取极大值。该截面由[基本块估计](joint-bound.md#1-联合界)有界且闭，下文只讨论最大值为正的情形。

**引理 4。** 在 $V$ 的极大者 $W$ 处有
$$
 2v+\frac{\sum_i b_i\mu_i^2}{V}\le1 . \tag{4}
$$
在 $v$ 的极大者 $W$ 处有
$$
 2v+\frac{\sum_i\mu_i^3}{v}\le1 . \tag{5}
$$
任一式取等都迫使 $W$ 是纯态投影的部分转置。

证明。先在 $V$ 的极大者处取严格负本征值的单位正交本征向量 $x_i$，按幅度降序排列，置
$$
 B=\sum_{\mu_i>0}b_i x_i x_i^*,\qquad
 R=-WB/V=\sum_{\mu_i>0}\frac{b_i\mu_i}{V}x_i x_i^*.
$$
则 $R$ 半正定且迹一。对任意块正 $Y$，由反序配对或 Ky Fan 变分原理，
$$
 -\mathrm{Tr}(YB)\le\sum_i b_i\mu_i(Y)\le V\mathrm{Tr}\,Y .
$$
在 $Y=W$ 时两步都取等。略去 $W$ 的非负本征方向不会改变这个论证，因为右侧定义使用补零，所有权非负。

设 $A$ 是任意局部 Hermitian 矩阵 $A_1\otimes I$ 或 $I\otimes A_2$。代入 $Y=(I+tA)W(I+tA)$ 保持块正。上式两端在 $t=0$ 相等，故导数相等。由 $WB=BW=-VR$，得 $\mathrm{Tr}(AR)=\mathrm{Tr}(AW)$。这说明 $R,W$ 具有相同的两个边际。现在[边际平方根稿定理 1](marginal-roots.md#1-两个不同方向的结论)直接给出
$$
 2v-\mathrm{Tr}(WR)\le\|W\|_{\rm F}\le1 .
$$
而 $-\mathrm{Tr}(WR)=\sum b_i\mu_i^2/V$，得 (4)。

若 $W$ 是 $v$ 的极大者，取 $B=W_-$，则
$$
 -\mathrm{Tr}(YB)\le\|Y_-\|_{\rm F}\|W_-\|_{\rm F}
 \le v\,\mathrm{Tr}\,Y .
$$
同样在 $W$ 处取等。重复变分，得 $R=W_-^2/v$ 与 $W$ 具有相同边际。于是得 (5)。两种情形取等都要求 $\|W\|_{\rm F}=1$，由[取等分类](marginal-roots.md#5-最后一项取等的刚性)及 $W$ 有负本征值，$W$ 必为纯态投影的部分转置。

**使用范围。** (4)、(5) 只在相应优化问题的极大者处断言。证明没有将它们当成一般 $W$ 的逐点估计。

## 3. 负谱和及其取等者

取前 $k$ 个权为 1，其余为零。在极大者处 $V=N_k>0$。由 (4) 与 Cauchy–Schwarz，
$$
 1\ge 2v+\frac{\sum_{i\le k}\mu_i^2}{N_k}
 \ge (2+1/N_k)\sum_{i\le k}\mu_i^2
 \ge\frac{2N_k^2+N_k}{k}.
$$
解出 (1) 首式。若取等，恰有 $k$ 个严格负幅度，全部相等，且 $W$ 为纯态投影的部分转置。设非零 Schmidt 系数为 $q_1,\ldots,q_r$，则负幅度为全体 $q_iq_j$，$i<j$，从而 $k=r(r-1)/2$。$r\ge3$ 时所有乘积相等即迫使 $q_i$ 全相等。$r=2$ 时由 $q_1q_2=N_1=1/2$ 也有相同结论。反向取均匀 Schmidt 系数即得取等。

再取使 $v$ 极大的 $W$，记 $h=\sum_i\mu_i$。由[总负幅度界](joint-bound.md#1-联合界)，$h\le(d-1)/2$。式 (5) 给出
$$
 1\ge 2v+\frac{\sum_i\mu_i^3}{v}
 \ge 2v+\frac v h\ge\frac{2d}{d-1}v ,
$$
其中用了 $v^2\le h\sum_i\mu_i^3$。取等时 $W$ 是纯态投影的部分转置，且 $h=(d-1)/2$。由于 $2h+1=(\sum_i q_i)^2\le d$，只有 $d$ 个相同非零 Schmidt 系数可以取等。反向由直接计算成立。

## 4. 正扰动谱判据

在 $V$ 的正极大值处，由 (4)，
$$
 V^2\le\left(\sum_i(2+b_i/V)\mu_i^2\right)
 \left(\sum_i\frac{b_i^2}{2+b_i/V}\right)
 \le V\sum_i\frac{b_i^2}{2V+b_i}.
$$
若 (2) 的第一式成立，则 $V>1$ 与此矛盾。第二式的情形，由 $V\le\sqrt{v}\,\|X\|_{\rm F}$ 和 (1) 也有 $V\le1$。因此对每个迹一块正 $Y$ 和整体酉 $U$，
$$
 \mathrm{Tr}\,Y(I+UXU^*)\ge1-\sum_i b_i\mu_i(Y)\ge0 .
$$
由可分锥对偶性证明定理 2。

对于推论 3，(1) 立刻给出充分性。反过来，取定理 1 所述的均匀 Schmidt 秩 $r$ 纯态部分转置 $W$，把 $P$ 旋到其整个负空间上，配对恰为 $1-b(r-1)/2$。APPT 要求此值非负。取 $r=d$，临界扰动的 Frobenius 范数恰为 $\sqrt{2d/(d-1)}$，故正半定扰动的半径不能增大。

由相同的配对论证，若 $0\preceq Y\preceq I$ 且 $\mathrm{Tr}\,Y\le r(r-1)/2$，则 $I+2Y/(r-1)$ 也绝对可分。

## 5. 负部的其他幂次和

**后续结果。** [全部实指数的精确负谱幂次和](negative-moments.md)给出了下述未覆盖指数的锐界、取等谱和相应的正扰动半径。

**定理 5。** 对同一迹一块正算符，令 $S_p=\sum_i\mu_i^p$，$1\le p<\infty$。则下列范围有精确最大值，
$$
 \max S_p=
 \begin{cases}
 \binom d2 d^{-p}, &1\le p\le 2+1/(d-1),\\
 \binom r2 r^{-p}, &p=2+1/(r-1),\quad 2\le r\le d,\quad r\text{ 为整数},\\
 2^{-p}, &3\le p<\infty .
 \end{cases} \tag{6}
$$
特别地，$\sum_i\mu_i^3\le1/8$。在 $2+1/(d-1)<p<3$ 中其余指数处，本文给出上界
$$
 S_p\le\frac{(p-2)^{p-2}}{2(p-1)^{p-1}},
$$
且这个上界在这些其余指数处不能取等。

**证明。** $1\le p\le2$ 时，由 Hölder 及第 3 节，
$$
 S_p\le S_1^{2-p}S_2^{p-1}
 \le ((d-1)/2)^{2-p}((d-1)/(2d))^{p-1}.
$$
端点直接读作相应一项。对 $p>2$，在 $S_p$ 的极大者处令 $b_i=\mu_i^{p-1}$。由 Hölder，
$$
 \sum_i b_i\mu_i(Y)\le S_p(W)^{(p-1)/p} S_p(Y)^{1/p}\le S_p(W)
$$
对每个迹一块正 $Y$ 成立，故可用引理 4 的 (4)。置 $a=S_{p+1}/S_p$，则 $0<a\le1/2$ 且 $2v+a\le1$。以 $\mu_i^p/S_p$ 为概率，只取严格正的幅度，由 $x^{2-p}$ 的凸性，
$$
 v/S_p\ge a^{2-p},\qquad
 S_p\le\tfrac12 a^{p-2}\min\{1-1/d,1-a\}.
$$
当 $a\le1/d$，右端随 $a$ 递增。当 $a\ge1/d$，函数 $a^{p-2}(1-a)$ 在 $(p-2)/(p-1)$ 之前递增、之后递减。因此在 $[1/d,1/2]$ 内取离此点最近的数即可得到所列上界。若是内部极值，则取等迫使 (4) 取等且所有非零幅度相等。按第 3 节，只可能有均匀的 Schmidt 系数，幅度为整数的倒数，这里 Schmidt 秩二只会有一项负幅度，(4) 取等还要求 $2\mu_1^2+\mu_1=1$。最后，取均匀 Schmidt 秩依次为 $d,r,2$ 的纯态投影部分转置即在 (6) 各行取等。

**推论 6。** 任意 $X\succeq0$，若 $\|X\|_{3/2}\le2$，则 $I+X$ 绝对可分，半径 2 最优。这里 $\|X\|_q=(\mathrm{Tr}\,|X|^q)^{1/q}$ 是 Schatten 范数。更一般地，取 (6) 中任意 $p>1$ 和 $q=p/(p-1)$，对应的最优半径为 $(\max S_p)^{-1/p}$。事实上，按谱配对和 Hölder 即得充分性。在达到上界的纯态部分转置的负空间上，取与 $\mu_i^{p-1}$ 成比例的本征值，便在该半径达到零配对，稍增大即失去 PPT。特别地，$1\le q\le3/2$ 的正扰动半径均为 2，其中 $q=1$ 可由范数单调性和秩一例子得到。
