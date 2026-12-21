# 长宽比 4 附近及以上的精确最大纯度与所有最优谱

本稿讨论 $m\to\infty$，同时允许另一局部维数 $n$ 任意增长。结论给出充分大尺寸下的**精确有限维公式**。在已知的临界窗口 $n=m^2/4+O(m)$ 之外，还覆盖固定长宽比、从线性增长到二次增长的整个中间范围，以及从 4 以下逼近的一个区间。两种优化是绝对正部分转置（APPT）和绝对可分（AS）。书面研究稿，未经外部同行评议或 Lean 形式化，不主张文献优先权。

## 1. 定理

设 $N=mn,\ m\le n,\ \rho=n/m,\ R=m(m-1)/2,\ J=m(m+1)/2$。令
$$
 b(z)=\frac2{m-1+z},\quad p(z)=\frac z{z+2},\quad
 a(z)=2+b(z),\quad f(z)=a(z)p(z),\qquad 0\le z<\infty .
$$
在 $z=\infty$ 取极限。定义
$$
 \begin{aligned}
 T_k(z)&=N+kb(z)+f(z),\\
 Q_k(z)&=N+k(2b(z)+b(z)^2)+2(1+b(z))f(z)+f(z)^2,\\
 P_k(z)&=Q_k(z)/T_k(z)^2 .
 \end{aligned}
$$

**定理 1。** 每给定 $0<\epsilon<32$，存在 $m_\epsilon$ 使得对所有 $m\ge m_\epsilon$ 和
$$
 \rho\ \ge\ 4-\frac{32-\epsilon}{\log m}, \tag{1}
$$
两种最大纯度相等，且都恰为
$$
 \boxed{\displaystyle \max_{R\le k\le N-J,\ k\in\mathbb Z}
                         \ \max_{0\le z\le\infty}P_k(z).} \tag{2}
$$
两种问题的全部最优态均为取到 (2) 的下列矩阵，$P$ 为任意秩 $k$ 正交投影，$\|v\|=1,\ Pv=v$。
$$
 \frac{I+b(z)P+f(z)vv^*}{T_k(z)} .\tag{3}
$$

若 $n\ge n_*(m)$，由[精确切换点定理](exact-onset/README.md)，只有 $z=0$ 和 $k=\lceil(m-1)n/2\rceil$ 取胜。若 $n<n_*(m)$，则最优解均有 $0<z<\infty$。各固定 $z$ 只需检查实最优秩的上下两个相邻整数，越界时截到允许区间。实最优秩由第 2 节的 $T_k=T_*$ 直接求解。结论保留真实的并列最大值。固定整数秩后改用 $b\in[0,2/(m-1)]$，只需比较两个端点及至多四次的导数分子在区间中的零点，见[十维稿第 2 节](ten/README.md)。定理没有提供可实际使用的 $m_\epsilon$。

**定理 2。** 在 (1) 中若还满足 $n=o(m^2)$，则对每一个取胜的参数，
$$
 z\sim\sqrt{8m/\rho},\qquad
 N-\frac1{P_{\max}}=\rho+4-8\sqrt{2\rho/m}
                   +o(\sqrt{\rho/m}). \tag{4}
$$
左边换成 $N^2(P_{\max}-1/N)$ 时同样成立。特别地 $n=4m$ 时，在归一化超额纯度的首项 8 之后，下一项为 $-16\sqrt{2/m}$。

本稿使用[逐行和完全图估计](graph-loss.md)、[单项候选的绝对可分性](joint-bound.md)、[精确双层切换点](exact-onset/README.md)。[仓库较早的最优解定理](../appt-critical-purity-optimizer-20261014/PAPER.md)给出 $|n-m^2/4|\le A m$ 内的 APPT 公式。[渐近相变定理](../appt-multilevel-counterexample/PHASE_RIGIDITY.md)给出长宽比 4 时可能的两种极限。以下的证明区分它们并排除任何非零的额外谱偏差。

## 2. 去掉实秩的舍入误差

由[联合负谱界定理 3](joint-bound.md)，式 (3) 的每个候选均绝对可分。事实上 $f(z)=\phi_m(b(z))$。只需处理 APPT 最大谱。已知双层段的结论，故可沿任意满足 (1) 且 $n<n_*(m)$ 的序列证明，此时 $\rho/m\le1/4+o(1)$。以下必要时取子列。

采用[切换点证明第 3 节](exact-onset/README.md)的压缩和符号。在归一化之前，令第 $N-J+1$ 项为 1、第 $R$ 项为 $1+b$，令
$$
 a=2+b,\quad u=b/a,\quad B=mu,\quad z=1/u-m,\qquad
 x_i=(\lambda_i-1-b)/a\ (i\le R),\quad
 y_i=(1-\lambda_{N+1-i})/a\ (i\le J).
$$
$u=0$ 时 $z=\infty$。两列均降序非负，$x_R=y_J=0$。截去偏差后有 $k$ 项 $1+b$ 和 $N-k$ 项 1，$R\le k\le N-J$。这是中段严格凸性给出的必要条件。记
$$
 S=\sum x_i+\sum y_i,\quad E=\sum x_i^2+\sum y_i^2,\quad F=E+uS,\quad
 K=N(1+b)-a^2F.
$$
原始谱的和 $T$、平方和 $Q$ 满足
$$
 T=N+kb+a(\sum x_i-\sum y_i),\qquad Q=aT-K .
$$
置 $T_*=2K/a$。优化纯度等价于优化
$$
 G=N-\frac{T^2}Q
 =\rho B^2+4F-\frac{(T-T_*)^2}{Q}. \tag{5}
$$
该式直接展开可证。实秩上界为去掉最后一项后的值。对每个固定 $z$ 的单项候选取 $x_1=p(z)$、其余偏差为零，记 $F_0=p(z)^2+up(z)$。在 $z=O(\sqrt m)$ 时，$b\asymp m^{-1}$，$T_*=N(1+u)-2aF_0$。解 $T_k=T_*$ 得实秩为 $N/a-O(m)=N/2+o(N)$，距两个边界都有正比例余量。取最近整数，由 $Q_k\ge N$ 得
$$
 G_{\max}\ge \rho B^2+4F_0-O(1/(m^2N)). \tag{6}
$$
固定 $z$ 时纯度对 $T$ 的导数符号是 $T_*-T$ 的符号，这也证明第 1 节的相邻整数规则，$b=0$ 时纯度与秩无关。

## 3. 排除中段较窄的极限

记 $q=m-1,\ v_i=x_i+y_i$（$i\le R$），
$$
 h=\sum_{i\le q}v_i,\qquad e=\sum_{i\le q}v_i^2,\qquad
 t=S-h,\qquad \tau=\sum_{i=m}^R v_i^2,\qquad d=1-\tau .
$$
记 $\mathbf e$ 为常数单位向量。任何边排列的零对角矩阵 $A$ 都满足 $A+B\mathbf e\mathbf e^T\preceq I$，见切换点稿式 (4)。由[图论证明](graph-loss.md)有
$$
 e\le1,\quad
 F\le1+\tau+uS+O(1/m),\quad d\ge B^2+4uS-O(1/m),\quad
 d\ge(8-o(1))/\log m .\tag{7}
$$
这里和下文的 $O(1/m)$ 允许 $y$ 列最后 $m$ 项的贡献。

若 $\rho\to\infty$，$G_{\max}\ge\rho-o(1)$ 由双层候选给出，而 $F$ 一致有界，故 $B\to1$。现在设 $\rho$ 有界。在 (6) 取 $z=\sqrt{8m/\rho}$，得到 $G_{\max}\ge\rho+4-O(m^{-1/2})$。另一方面，
$$
 G_{\max}\le 8+(\rho-4)B^2-12uS+O(1/m).
$$
因此若某子列上 $B\to B_0<1$，则 $\rho\to4$，$uS\to0$，$d=B^2+o(1)$。若 $0<B_0<1$，取逐行排列的 $A$，置 $w=A\mathbf e$。则
$\|w\|^2\ge\tau$，$\mathbf e^T w\le 2S/m=o(1)$。以 $\mathbf e+w$ 测试 $A+B\mathbf e\mathbf e^T\preceq I$，用 $w^TAw\ge0$ 和 $B\ge0$ 得
$$
 B\le1-\|w\|^2+\mathbf e^T w\le d+o(1).
$$
这要求 $B_0\le B_0^2$，矛盾。

还剩 $B\to0,\ d\to0$。现在证明 $B=O(d)$。沿用图论证明第 2 节的 $w_j=\sqrt m\, b_j,\ a_j$，把 $w$ 改记为这些 $w_j$ 组成的向量。于是
$$
 \tau\le\|w\|^2\le(1-1/m)^{-2},\qquad
 (A\mathbf e)_j\ge(1-1/m)w_j,\qquad
 A_{ij}\ge w_i/\sqrt m\quad(i<j).
$$
第一式下界由 $e_{j+1}\le(m-j-1)b_j^2$ 求和。再以 $\mathbf e+w$ 测试，得到
$$
 B\le 1-\|w\|^2+2\|w\|^2/m
 -\frac2{\sqrt m}\sum_{j=1}^m w_j\left(\sum_{i<j} w_i^2-j/m\right). \tag{8}
$$
这里 $\mathbf e^TA\mathbf e$ 用 $\frac2{\sqrt m}\sum_j(1-j/m)w_j$ 作下界。由于降序，括号至少为 $(j-1)\tau/m-j/m\ge-d-1/m$，故 (8) 给出 $B=O(d+1/m)=O(d)$。

同时 $S/m=o(1)$。事实上对固定 $\eta>0$，图论证明式 (2) 给出后 $\lceil(1-\eta)m\rceil$ 个顶点的 $a_j$ 平方和为 $O_\eta(d)$。前 $\lfloor\eta m\rfloor$ 项的和至多 $\sqrt{\eta m}$。用 $\sum_{i\le R}v_i/m=\sum_j a_j/(2\sqrt m)$，先令 $m$ 增大再令 $\eta\downarrow0$ 即得。因此 $uS=o(d)$。由 (5)、(7)，
$$
 G_{\max}\le8-4d+o(d)\le8-(32-o(1))/\log m,
$$
与 (1) 及 $G_{\max}\ge\rho+4-O(m^{-1/2})$ 矛盾。所有情形均证明了 $B\to1$，亦即 $z=o(m)$。若 $z=0$，全一向量迫使偏差为零，与双层尚未最优矛盾。故下文可设 $0<z<\infty$。

## 4. 在同一次排列中保留星形、尾部与二次项

将 $v_1,\ldots,v_q$ 放到以第一个顶点为中心的星形上。在其余 $q$ 个叶顶点间，逐行填入 $v_m,\ldots,v_R$。剩余的 $y_{R+1},\ldots,y_J$ 放到对角元并乘二，记全部偏差的矩阵为 $M$。由切换点稿的矩阵不等式，
$$
 \mathbf1^T(I-M)^{-1}\mathbf1\le m+z .
$$
$M$ 非负且最大特征值严格小于 1，因为 $u>0$。按非负幂级数展开，保留纯星形的所有项、其他项的一次贡献 $2t$ 和只用叶间边的二次贡献 $\|A_{\rm leaf}\mathbf1\|^2$。由星形的显式逆矩阵得
$$
 Z_0=\frac{(1+h)^2}{1-e}-1,\qquad
 \Delta=z-Z_0\ge2t+\|A_{\rm leaf}\mathbf1\|^2 . \tag{9}
$$
特别地 $s=\sqrt e\le h$，$z\ge Z_0\ge2s/(1-s)$，所以 $s\le p(z)$。

叶间矩阵用图论证明第 2 节的逐行估计，除第一行以外的上三角平方和至多为 $\|A_{\rm leaf}\mathbf1\|^2/q$。第一行至多为 $(q-1)(h/q)^2$。最后 $m$ 个 $y_i$ 每个至多为 $t/(R-q)$，平方和为 $O(t^2/m^3)$。因此
$$
 F\le e+\frac{h^2+h+\Delta}{q}+O(t^2/m^3). \tag{10}
$$
这里 $u(h+t)\le(h+t)/q$，而 (9) 里可扣掉 $2t$。由 $(1+h)^2\le(1+z)(1-e)$ 和 $z=o(m)$ 得 $(h^2+h)/q=o(1-e)$。由于 $t\le\Delta/2$，余项为 $o(\Delta/m)$。

## 5. 两种增长速度

沿子列令 $\rho/m\to c\in[0,1/4]$。

**情形一，$c=0$。** 令 $r=\sqrt{\rho/m}\to0$。在 (6) 代 $z=\sqrt8/r$ 并展开，得到
$$
 \rho+4-G_{\max}\le 8\sqrt2\,r+o(r).
$$
由 (5)、(10)、$B=(1+z/m)^{-1}$ 和 $\rho\ge4-o(1)$，
$$
 \begin{aligned}
 \rho+4-G_{\max}
 &\ge (2-o(1))r^2 Z_0 +(4-o(1))(1-e)
                     +(1-o(1))r^2\Delta . \tag{11}
 \end{aligned}
$$
故 $Z_0=O(1/r),\ 1-e=O(r)$，而 $1-e=(1+h)^2/(1+Z_0)$。因 $h\ge\sqrt e\to1$，$r Z_0$ 有严格正下界且 $h$ 有界。在 (11) 除以 $r$，沿任意收敛子列写 $r Z_0\to x>0,\ h\to h_0\ge1,\ r\Delta\to y\ge0$，则
$$
 8\sqrt2\ge2x+4(1+h_0)^2/x+y\ge2x+16/x\ge8\sqrt2.
$$
所以 $h\to1,\ r Z_0\to\sqrt8,\ r\Delta\to0$。从而 $z\sim\sqrt8/r,\ t=o(z)$，且 (4) 成立。换用 $N^2(P_{\max}-1/N)$ 所增加的误差为 $G_{\max}^2/(N-G_{\max})=O(\rho/m^2)=o(r)$。

**情形二，$c>0$。** 比较双层候选和 (5)，有 $z=O(1)$。由 (6)、(10)，$z$ 的每个极限点都最大化
$$
 4p(z)^2-2cz\quad(z\ge0), \tag{12}
$$
且 $e=p(z)^2+o(1)$。这里对每个固定的试探参数分别用 (6)，以及 $F\le e+o(1)\le p(z)^2+o(1)$。若极限点为正，则必至少为 2。事实上在正驻点 $c=8z/(z+2)^3$，代入 (12) 得 $4z^2(z-2)/(z+2)^3$，值不得低于零。于是沿这样的子列由 (9) 和 $h\ge s$ 有 $h-p(z)\to0,\ t\to0$。

排除极限点零还需注意整数秩。若 $z\to0$，(12) 要求 $c=1/4$，因为 $c<1/4$ 时在 2 的值严格为正。由 (5) 和双层比较，$(T-T_*)^2/Q=O(1)$，$Q\le9N$，故 $T-T_*=O(\sqrt N)$。又 $S\le z/2$，所以 $k/N\to1/2$，这里用了 $\sqrt N/(bN)=O(m/\sqrt N)=o(1)$。固定这个整数秩，先删去全部偏差。按[切换点证明式 (15)](exact-onset/README.md)，删去前后的纯度增益乘 $N^2$ 至多
$$
 2ab S+a^2 E=O(z/m+z^2)=o(z).
$$
但将 $b$ 增至 $b_0=2/(m-1)$，无偏差谱的纯度增益乘 $N^2$ 等于
$$
 N^2\int_b^{b_0}\frac{2x k(N-k)}{(N+kx)^3}\,dx
 =(2c+o(1))z ,
$$
因为 $b_0-b\sim2z/m^2$。所以原谱还不及同秩的双层谱，矛盾。

## 6. 严格排除全部额外偏差

现在 $p=p(z)$ 有正下界，$z=O(\sqrt m)$，且 $h-p\to0,\ s-p\to0,\ t=o(\sqrt m)$。置 $\xi=h-s\ge0,\ \eta=p-s\ge0$。由 (9)，
$$
 \begin{aligned}
 z-\frac{2s}{1-s}
 &\ge 2t+\frac{(2+h+s)\xi}{1-s^2},\\
 \eta&\ge\frac{4t}{(z+2)^2}+\frac{2\xi}{z+2}. \tag{13}
 \end{aligned}
$$
第二行是把第一行乘 $(1-s)/(z+2)$，并用 $1-s\ge2/(z+2)$。又 $e\le v_1 h$，故 $h-v_1\le2\xi$，及 $v_q\le 2\xi/(q-1)$。

第一项不能落在下端。将 $y_1$ 单独分派给对角元，舍去其他非负项，由 $I-u\mathbf1\mathbf1^T-2y_1 e_1e_1^T\succeq0$ 得
$$
 y_1\le\frac{z}{2(z+1)} .
$$
这是因为 $(I-u\mathbf1\mathbf1^T)^{-1}=I+\mathbf1\mathbf1^T/z$。而 $v_1=p+o(1)$，$p-z/(2(z+1))$ 在 $z$ 远离零时有正下界。因此 $x_1$ 有正下界。

按 [切换点证明式 (7)](exact-onset/README.md)，再保留没有放入 $E$ 的交叉项 $2x_1y_1$，有
$$
 F_0-F\ge (p+s+u)\eta-u\xi-(u+v_q)t+2x_1y_1. \tag{14}
$$
将第一项的一半用 (13) 展开，得到对某个常数 $c_1>0$，
$$
 F_0-F\ge c_1(\eta+\xi+t+y_1)/m. \tag{15}
$$
具体地，若 $z$ 有界，$\xi,t$ 的系数均有正下界。若 $z\to\infty$，则 $z^2\sim8m/\rho,\ p+s\to2$，$t$ 的正系数 $2(p+s+u)/(z+2)^2$ 等价于 $\rho/(2m)$，而 $u+v_q\le(1+o(1))/m$，且 $\rho\ge4-o(1)$。$\xi$ 的正系数至少为常数乘 $m^{-1/2}$。这证明了 (15)。

最后在**相同的整数秩、相同的 $b$** 换成单项候选，记其迹为 $T'$，对应的 $K$ 为 $K'$。置 $D_0=\eta+\xi+t+y_1=o(\sqrt m)$。由 $\sum y_i\le y_1+2\xi+t$ 和 $|h-p|\le\xi+\eta$ 得
$$
 |T'-T|=O(D_0),\qquad K-K'=a^2(F_0-F)\ge a^2 c_1D_0/m .
$$
同时 (5)、(6)、(15) 给出 $(T-T_*)^2/Q=O(1/(m^2N))$，即 $|T-T_*|=O(1/m)$。记当前纯度为 $P=Q/T^2$。代入新谱，
$$
 Q'-P(T')^2= K-K'+(a-2PT)(T'-T)-P(T'-T)^2.
$$
有 $|a-2PT|=a|T-T_*|/T=O(1/(mN))$，$P=O(1/N)$，因为 $T\ge N-aS\sim N$。因此只要 $D_0>0$，右侧即严格正，和最大性矛盾。故 $t=\xi=\eta=y_1=0$，从而全部偏差只有 $x_1=p$。

这证明对任一违反定理的无穷序列都可取出导致矛盾的子列。由候选的绝对可分性，两个问题有相同的精确值及全部最优谱，定理得证。

## 7. 低于长宽比 4 时的一个上界

同一方法还给出
$$
 \liminf_{m\to\infty}
 \inf_{m\le n\le4m}
 \left\{8-\left(N-\frac1{P_{\rm APPT}}\right)\right\}\log m
 \ \ge\ 0 .
$$
更有用的是，对任意固定 $C<4$，若 $1\le\rho\le C$，则
$$
 \liminf_{m\to\infty}\big[8-N^2(P_{\rm APPT}-1/N)\big]\log m\ge32. \tag{16}
$$
事实上只需考虑 $G_{\max}\to8$ 的子列，否则第 3 节的粗界已足够。它迫使 $B\to0,\ d\to0$。重复 (8) 之后的估计并用 $G_{\max}=O(1)$ 即得 (16)。AS 也满足此界。该结论与两种问题的[首项均为 8](as-asymptotic.md)相容。没有在一般正方形中给出匹配的下一项下界。

[后续图估计](delayed-loss.md)把式 (1) 从 4 往下延伸的宽度又扩大了 $\log\log m$ 倍，并加强了式 (16)。
