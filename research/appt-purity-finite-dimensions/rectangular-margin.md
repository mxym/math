# 最低谱值的显式门槛与两种范数的联合余量

设 $2\le m\le n$，$N=mn$。以下 $\|\cdot\|_{\rm F},\|\cdot\|_1,\|\cdot\|_\infty$ 分别为 Frobenius 范数、迹范数和算符范数。本文给出[端点稳定性推论 2](edge-stability.md#1-判据)中一个可直接代入的数值，并推广[统一球稿](uniform-ball.md)等文的显式邻域。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

## 1. 一个只需两个谱值的充分条件

**定理 1。** 设非零 APPT 算符的本征值为 $\lambda_1\ge\cdots\ge\lambda_N$。则
$$
 \boxed{\qquad m\lambda_N\le10^{-11}\lambda_1
        \quad\Longrightarrow\quad\text{绝对可分}.\qquad} \tag{1}
$$
这里不限制两个局部维数的增长方式。数值很保守，尤其不主张 $1/m$ 的量级最优。

我们先把 (1) 化到如下更灵活的结论。

**定理 2。** 设 $Z$ 为 APPT 算符，按比例缩放后，除去一个最小本征值 $a\in[0,1]$，其余本征值可写成 $1+d_i+e_i$，其中
$$
 \left(\sum_i d_i^2\right)^{1/2}+m\max_i|e_i|\le10^{-5}. \tag{2}
$$
则 $Z$ 绝对可分。允许 $a$ 有重数，除去其中一项即可。

**定理 2 推出定理 1。** 先将 $\lambda_1$ 归一到 1，令 $u=\lambda_N$，$g_i=\lambda_i-\lambda_{N-i}$，$1\le i\le m-1$。有
$$
 \sum_{i=1}^{m-1}g_i^2\le4u . \tag{3}
$$
事实上使用 Schmidt 系数与 $(1,s_1,\ldots,s_{m-1})$ 成比例的纯态，$s_i\ge0$。其投影的部分转置按相同比例还原后，有对角值 $1,s_i^2$，正负对 $\pm s_i$ 和 $\pm s_i s_j$（$i<j$）。将 1 配到 $u$，将 $-s_i,s_i$ 配到 $\lambda_i,\lambda_{N-i}$。剩余正负对都可使负项配较大谱值，余下对角项所配的谱值至多为 1。由 APPT，任意这种排列的配对非负，因此
$$
 0\le u-\sum_i s_i g_i+\sum_i s_i^2 .
$$
取 $s_i=g_i/2$ 即得 (3)。

去掉 $u$，把其余本征值截到区间 $[L,H]=[\lambda_{N-m+1},\lambda_{m-1}]$。对 $i<m-1$，两端被截掉的长度之和不超过 $g_i$，故截断误差的平方和至多 $4u$。截断后的值离中点 $c=(L+H)/2$ 至多
$g_{m-1}/2\le\sqrt{u/(m-1)}$。由 (3) 有 $c\ge1-2\sqrt u$。取 $c$ 为新的单位，将截断误差和离中点的差分别除以 $c$ 作 $d_i,e_i$，则 (2) 左端至多
$$
 \frac{2\sqrt u+m\sqrt{u/(m-1)}}{1-2\sqrt u}
 \le \frac{2\sqrt{2mu}}{1-2\sqrt u}<10^{-5}
$$
（$mu\le10^{-11}$）。且 $u/c\in[0,1]$，得证。

## 2. 小迹余项的迹范数

以下 $W$ 为迹一块正算符。由[统一球稿式 (2)](uniform-ball.md#基本估计)对块的迹范数求和，$\|W\|_1\le m,\ \|W\|_{\rm F}\le1$。局部压缩仍块正，因而其迹范数至多为迹的 $m$ 倍。

若 $Y=W-D$，$\|Y\|_{\rm F}\le Ct$，$t\ge0$，设 $P=I_m\otimes P_B$ 是支撑 $D$ 的投影，$\mathrm{rank}\,P_B\le l m$，$P'=I-P$。若 $\mathrm{Tr}(P' W)\le bt$，则
$$
 \|Y\|_1\le(\sqrt{2l}\,C+b)mt . \tag{4}
$$
因为 $Y-P'YP'=PY+P'YP$ 的秩至多 $2lm^2$，Frobenius 范数至多 $Ct$，而 $P'YP'=P'WP'$。

**纯态项。** 对 $W$ 或 $W^\Gamma$ 中的一个本征项 $\lambda Q$，$Q=\psi\psi^*$ 为单位向量的投影，$0<\lambda\le1$，令 $D=\lambda Q$ 或 $\lambda Q^\Gamma$，即回到 $W$ 的原方向。取 $t=1-\lambda$。由[统一球稿式 (10)](uniform-ball.md#3-去掉正本征项后的线性估计)，$Y=W-D$ 的两个边际的迹范数至多 $3t$，部分转置至多使一个边际转置。取 $P_B$ 投影到 $\psi$ 的第二因子 Schmidt 支撑，按转置方向作相应共轭。于是 (4) 可用 $l=1,\ b=3$。

**经整体酉旋转的项。** 记 $p$ 为 $W$ 的最大单位乘积期望，$z=\mathrm{Tr}\,W^2$。若 $p\ge0.98,\ \xi=1-z\le2\cdot10^{-5}$，使用[统一球稿第 4.2 节](uniform-ball.md#42-一个达到最大乘积期望的方向)和[第 5 节](uniform-ball.md#5-大乘积期望与两个交叉块)的分块及旋转。那里只关于 $W$ 的式 (14)–(19) 和第 5.2 节估计可用 $\delta=\xi$，其中 $t\le\delta$ 来自 $t\le0.02$ 和 $t\le\delta/(2p)+16t^2/q$。保留该稿 $D_0,D_1,R_0,R_1$ 等记号，有
$$
 \begin{gathered}
 D_0=U_0(\chi_0\chi_0^*)^\Gamma U_0^*,\qquad R_i=W-D_i,\qquad
 0\le t=\mathrm{Tr}\,R_i\le\xi,\\
 \|R_0\|_{\rm F}\le302t,\quad
 \|R_0-R_1\|_{\rm F}\le2t,\quad
 |\langle00|(R_0-R_1)|00\rangle|\le17t^2 .
 \end{gathered} \tag{5}
$$
这里 $\chi_0$ 是该稿第 5.2 节记作 $\xi$ 的未归一化向量。

取 $P_B$ 的像由第二因子首方向、$v,w$ 的第二因子各行向量及其共轭张成，维数至多 $1+4(m-1)\le4m$。它使 $P$ 支撑 $D_0$，因为 $U_0$ 只在 $|00\rangle,v$ 的平面内旋转。由该稿 (17) 的证明，在 $11$ 块上，$C-C_0$ 只需加上迹至多
$$
 m_0(M/p+1/(4p))\le t
$$
的半正定项便块正，此处先取 $a^2=M$ 的方向，用 $m_0\le5t/4,\ M/p\le0.02$。若 $m_0=0$ 不必加项。因 $P_B$ 共轭不变，压到 $P'$ 的迹在两个方向相同。$P$ 支撑 $C_0$，所以上述 $11$ 块在补空间的压缩迹至多 $\gamma-M/p+t\le6t$。再加 $01$ 块的迹至多 $m_0$，可在 (4) 取 $l=4,\ b=8$，故
$$
 \|R_0\|_1\le 1000mt . \tag{6}
$$

## 3. 证明定理 2

若有一个不可分方向，可取迹一块正 $W$，再按相反顺序排列两者的本征值，使 $\mathrm{Tr}(WZ)<0$。此时可写
$$
 Z=I-(1-a)Q+T+E,\qquad
 \|T\|_{\rm F}+m\|E\|_\infty\le\epsilon=10^{-5},
$$
其中 $Q=xx^*$ 是 $W$ 的一个最大本征向量投影，$T,E$ 的谱由 (2) 的两组数各补零得到。由 $\mathrm{Tr}(WZ)<0$ 和第 2 节的范数界，
$$
 \lambda=x^*Wx>1-\epsilon,\qquad 1-z\le1-\lambda^2\le2\epsilon .
$$

若 $p<0.98$，令 $Y=W-\lambda Q,\ t=1-\lambda$。因 $\|Y\|_{\rm F}\le\sqrt{2\epsilon}$，$x$ 的最大 Schmidt 系数平方至多 $(p+\sqrt{2\epsilon})/\lambda<0.99$。由[统一球稿引理 1](uniform-ball.md#3-去掉正本征项后的线性估计)和 (4)，
$$
 \|Y\|_{\rm F}\le70000t,\qquad
 \|Y\|_1\le(70000\sqrt2+3)mt\le99000mt .
$$
由于 $YQ=0$，$\mathrm{Tr}(YZ)\ge(1-99000\epsilon)t\ge0$。又 $\mathrm{Tr}(\lambda QZ)\ge0$，矛盾。

若 $p\ge0.98$，使用 (5) 的记号。下面直接估计 $x^*R_0 x$，以避免 $t^2$ 项的系数过大。置
$$
 s^2=1-|\langle00|x\rangle|^2,\qquad y=\|x_{01\oplus10}\|.
$$
因 $p\le\lambda(1-s^2)+\sqrt{2\epsilon}\,s^2$，有 $s^2\le0.021$。在 $01\oplus10$ 上，$W$ 的压缩的算符范数至多 $m_0+\sqrt{0.02}<0.15$，其中用了 $b^2/p\le0.02$。此块与 $00$ 的交叉块为零，与 $11$ 的交叉块的范数至多 $66\sqrt2\,t\le94t$，见[统一球稿第 5.1 节](uniform-ball.md#51-单边交叉块)。将 $Wx=\lambda x$ 投影到此处，
$$
 y\le94ts/(\lambda-0.15)\le115ts .
$$
$R_1$ 在 $00$ 的行列为零，在 $01\oplus10$ 上仅有两个对角块，在 $11$ 上的范数至多 $13t$。故
$$
 \begin{aligned}
 x^*R_1 x&\le m_0 y^2+188t ys+13t s^2\le0.29t,\\
 x^*(R_0-R_1)x
 &\le17t^2+\|Q-|00\rangle\langle00|\|_{\rm F}\,2t
 =17t^2+2\sqrt2\,s t\le0.42t .
 \end{aligned}
$$
这里只用了 $t\le2\epsilon,\ m_0\le5t/4$。由 (5)、(6)，
$$
 \mathrm{Tr}(R_0 Z)\ge t(1-0.71-1000\epsilon)\ge0 .
$$
$Z$ 为 APPT 保证 $\mathrm{Tr}(D_0Z)\ge0$，再次矛盾。定理 2 得证。

## 4. 显式邻域中允许高秩误差

仍用 (4)–(6)，可使已有的几个邻域结论容许一个算符范数小而 Frobenius 范数未必小的误差。以下所有输入矩阵均为 Hermitian，不要求误差与主项对易。

**推论 3。** 设 $Z=I+X+E$ 为 APPT，$\|X\|_{\rm F}^2\le1+10^{-28}$ 且 $m\|E\|_\infty\le10^{-28}$，则 $Z$ 绝对可分。若同时 $\|X\|_\infty\le0.9$，只需 $Z$ 为 PPT 即有可分性。

证明。令 $\delta=10^{-28}$。反设存在不可分方向，以 $W$ 作严格分离。由 $-\mathrm{Tr}(WX)>1-\delta$，
$$
 z\ge(1-\delta)^2/(1+\delta)\ge1-3\delta,\qquad
 \|W+X\|_{\rm F}\le\sqrt{3\delta}.
$$
在[统一球稿](uniform-ball.md)中式 (4) 所需的两个界都成立，取该稿参数 $10^{-26}$。先设 $p<0.98$。在该稿第 4.4 节最后的配对之前，回到原方向，写成第 2 节的纯态项 $D$ 和余项 $Y$。有
$$
 \mathrm{Tr}(WY)=\|Y\|_{\rm F}^2,\qquad
 \|Y\|_{\rm F}\le Ct,\qquad
 (C,t)\ \text{满足}\quad
 \begin{cases}
 C=40,\ t\le3\cdot10^{-5},\ \text{或}\\
 C=70000,\ t\le10^{-13}.
 \end{cases}
$$
第一式由所选方向的本征项和余项正交以及部分转置保内积得到。故
$$
 \mathrm{Tr}(YZ)\ge
 t\left(1-C^2t-C\sqrt{3\delta}-(\sqrt2 C+3)\delta\right)\ge0 .
$$
$\mathrm{Tr}(DZ)\ge0$ 由 PPT 性质成立。若 $\|X\|_\infty\le0.9$，则 $p\le0.9+\sqrt{3\delta}$，到此即得矛盾。

对 $p\ge0.98$，由该稿第 5.2 节 $\mathrm{Tr}(WR_0)\le90017t^2+0.66t$。由 (5)、(6)，
$$
 \mathrm{Tr}(R_0Z)\ge t(0.34-90017t-302\sqrt{3\delta}-1000\delta)\ge0 .
$$
由 APPT，$\mathrm{Tr}(D_0 Z)\ge0$，矛盾。

**推论 4。** 设 $Z=I+X+T+E$ 为 PPT，$X\succeq0$ 且
$$
 \mathrm{Tr}\,[X^2(2I+X)^{-1}]\le1+10^{-256},\qquad
 \|T\|_{\rm F}+m\|E\|_\infty\le10^{-256}.
$$
则 $Z$ 可分。特别地，这给出[三角数秩](triangular.md)所有临界中心 $I+2P/(r-1)$ 处的算符范数半径 $10^{-256}/m$。

证明。在[正扰动邻域稿](positive-neighborhood.md)中，将原来的误差换成 $T+E$。式 (2) 只需 $|\mathrm{Tr}\,W(T+E)|\le10^{-256}$。其后直到最后的配对均无需误差估计，故 $W=\lambda Q^\Gamma+Y^\Gamma$ 且
$$
 \mathrm{Tr}\,Y=t,\qquad \|Y\|_{\rm F}\le70000t,\qquad
 \mathrm{Tr}(Y^\Gamma X)\ge-t/2.
$$
用 (4) 得 $\|Y^\Gamma\|_1\le99000mt$。因此
$\mathrm{Tr}(Y^\Gamma Z)\ge(1/2-99000\cdot10^{-256})t\ge0$，照旧得证。

**推论 5。** 在[两种符号的谱判据](signed-perturbations.md)中，若 $A,B\succeq0,\ AB=0$，且对某个 $0\le\theta\le1$，
$$
 F_\theta(A,B)\le1+10^{-401},\qquad
 \|T\|_{\rm F}+m\|E\|_\infty\le10^{-405},
$$
则 $Z=I+A-B+T+E$ 若为 APPT 即绝对可分。若 $\theta\ge10^{-30}$，则 $Z$ 为 PPT 就有可分性。

证明。$\theta<10^{-30}$ 时，按该稿第 2 节估计，
$\|A-B\|_{\rm F}^2\le(1+4\theta)(1+10^{-401})$，推论 3 可用于 $X=A-B+T$。$\theta=1$ 时 $B=0$，用推论 4。

其余情形，取严格分离的 $W$。令 $\alpha=1+3\cdot10^{-405}$。有
$$
 -\mathrm{Tr}\,W\alpha(A-B)>1,\qquad
 F_\theta(\alpha A,\alpha B)\le\alpha^2 F_\theta(A,B)\le1+10^{-400}.
$$
把该稿第 2 至 5 节用于这两个放大后的偏差和这个 $W$。这些估计在最后的配对之前仅需上述两个条件和 $A,B$ 的符号及正交支撑，不用 $I+\alpha(A-B)$ 的 PPT 性质。得到与推论 4 同样的余项估计，其中 $X=\alpha(A-B)$。由于 $\|A-B\|_{\rm F}\le3$，相应新误差满足
$$
 \|T-(\alpha-1)(A-B)\|_{\rm F}+m\|E\|_\infty\le10^{-404} .
$$
对原来的 $Z$ 作最后配对，仍非负，矛盾。三个推论中的绝对可分性均由对所有酉方向应用同一证明得到。

## 5. 只有线性多个偏差时可以去掉最低谱值下界

**推论 6。** 令 $b$ 为 $\lambda_1,\ldots,\lambda_{N-1}$ 的一个中位数，$l$ 为这组数中不等于 $b$ 的个数。非零 APPT 算符满足
$$
 (1+l/(m-1))\,\lambda_N/\lambda_1\le10^{-11}
 \quad\Longrightarrow\quad\text{绝对可分} . \tag{7}
$$
若有多个中位数，可以选其中重数最大的一项。

证明。沿用第 1 节 $\lambda_1=1$ 的定标。对 $1\le i\le m-1$，配对的两个谱值在中位数两侧，故其到中位数的距离平方和至多 $g_i^2$。其余各项离中位数的距离至多 $g_{m-1}$。由 (3)，
$$
 \sum_{i<N}(\lambda_i-b)^2\le4u(1+l/(m-1)),\qquad b\ge1-2\sqrt u .
$$
除以 $b$ 定标即满足 (2)，取 $e_i=0$。

**推论 7。** 固定 $M<\infty$。存在只依赖 $M$ 的 $\epsilon>0$。若 APPT 谱按同一比例缩放后满足以下两点，则绝对可分。

* 除至多 $M m$ 项外，其余全等于 1。
* 除至多两项外，其余都在 $[1-\epsilon,1+\epsilon]$ 内，且最多只有一项超过 $1+\epsilon$。

这里两条例外可重叠，对最低本征值无额外下界。

证明。否则令 $\epsilon\to0$ 取反例列。若 $m$ 有界，取子列固定它。由定理 1，反例的 $\lambda_N/\lambda_1$ 有固定正下界。又因 $N\ge4$，至少两个谱值趋于 1，故相对单位阵有统一的正下界和有限上界。于是偏差的平方和有界。

若 $m\to\infty$，则 $N\ge m^2$，最终中位数等于 1 且 $l\le M m$。由推论 6，$\lambda_N/\lambda_1$ 有仅依赖 $M$ 的正下界。又由秩二 APPT 检验，$\lambda_1\le3$，因为末三项均至多为 1。按推论 6 证明中的平方和估计，再乘回 $\lambda_1^2$，得到全部偏差的平方和仍有统一上界。

因此两种情形都满足[两个例外项稳定性定理](two-outlier-stability.md#1-结论)所需的最低谱值及范数条件。以落在小区间外的项为例外，若有两项，其中至少一项低于区间。该定理排除反例列，得证。
