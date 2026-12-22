# 两个重数均充分大时，二值谱的 APPT 与绝对可分性等价

**后续结果。** [所有重数的 APPT 精确比例](two-level-exact.md)、[秩受限半径](trace-radius.md)及[下偏差定理](flat-subtractions.md)进一步给出显式门槛。定理 2 的 $K_0$ 现在可取 $799980000$，较高值一端只需重数 $1035$。

本文针对 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。先证明一个只有普通 PPT 前提的可分性定理，再处理任意长宽比、任意重数比例的二值谱。结论在门槛处也成立。证明给出的重数界很大，不主张有数值实用性。书面研究稿，未作外部评审、形式化或优先权认证。

## 1. 结论

**定理 1**　存在一个与局部维数无关的 $\eta>0$，使以下命题成立。若 $X$ 半正定或半负定，
$$
 \|X\|_\infty\le\eta,\qquad \|X\|_2^2\le2+10^{-14},\qquad I+X\ \text{为 PPT},
$$
则 $I+X$ 可分。下标 2 表示 Hilbert–Schmidt 范数。这里对正负两个方向都允许取等，不要求部分转置有严格正的最小本征值。

**定理 2**　存在一个可有效指定的绝对整数 $K_0$。对所有复维数 $2\le m\le n$，若非负的谱有两个不同的值，重数分别为 $k,l\ge K_0$，则该谱 APPT 当且仅当该谱绝对可分。

[高斯压缩的渐近界](gaussian-witness.md)给出投影秩 $k$ 增长时保证绝对可分的统一系数渐近于 $\sqrt{2/k}$。这不能判断一个给定的有限尺寸在 APPT 等号处是否可分。定理 2 给出充分大重数下每个有限尺寸的精确等价。证明使用两个新步骤。接近违背可分性的见证至多有一个起主要作用的纯态部分转置；去掉相应的实际本征项后，剩余项的配对可以由其迹控制。

## 2. 接近取等的纯态方向

取 $\tau=10^{-14}$。先设 $\|X\|_\infty\le\tau,\ \|X\|_2^2\le 2+\tau$，且 $X=\sigma |X|,\ \sigma\in\{1,-1\}$。对单位向量 $\psi$，记
$$
 Q=\psi\psi^*,\qquad M=Q^\Gamma,\qquad f(Q)=-\mathrm{Tr}(MX),\qquad
 S=(-\sigma M)_+ .
$$
$\Gamma$ 为第二因子部分转置。$I+X$ 为 PPT 蕴含 $f(Q)\le1$。

**引理 1**　若 $f(Q)\ge1-\tau$，则 $\psi$ 的最大 Schmidt 系数平方 $h$ 小于 $10^{-6}$，并且
$$
 \|X-(\sigma |M|-M)\|_2\le10^{-6}. \tag{1}
$$
任意正交单位向量族中至多有一个向量满足上述 $f$ 下界。

**证明。** 写 Schmidt 系数为 $s_i$，平方和为 1，置 $d=\sum_i s_i^4$。$M$ 的谱由 $s_i^2$、成对的 $\pm s_i s_j$ 和补零组成。$S$ 来自这些对中的一侧，另在 $\sigma=-1$ 时包括 $s_i^2$。后者的迹为 1，对 $|X|$ 的配对至多为 $\tau$。于是
$$
 1-\tau\le f(Q)\le\mathrm{Tr}(S|X|)\le \tau+\sqrt{(1-d)(1+\tau/2)} .
$$
因此 $h^2\le d\le5\tau$。又有 $\sigma |M|-M=2\sigma S$ 且 $\|S\|_2^2\le(1+d)/2$，故 (1) 左端平方至多为
$2+\tau+2(1+d)-4(1-\tau)\le15\tau$。

若两个正交方向都满足下界，则 $\|S_1-S_2\|_2\le10^{-6}$，且 $\|S_i\|_2^2\ge(1-5\tau)/2$，从而 $\mathrm{Tr}(S_1 S_2)>0.49$。另一方面
$$
 4\mathrm{Tr}(S_1S_2)=
 \mathrm{Tr}(|M_1||M_2|)
 -\sigma\mathrm{Tr}(|M_1|M_2+M_1|M_2|)+\mathrm{Tr}(M_1M_2).
$$
第一项至多 1，末项为零。若 $U,V$ 为 $Q$ 的两个边际，则
$$
 |M|=\sqrt U\otimes\sqrt{\bar V}.
$$
这在 Schmidt 基下直接成立。把部分转置移到这个张量积上可见两项交叉迹都在 $[0,10^{-6}]$，因为每个乘积的算符范数为相应的 $h$。矛盾。证毕。

## 3. 从局部逼近到实际本征项

取 $\epsilon=10^{-32}$，用[块正局部逼近定理](local-witness.md)的 $k(\epsilon)$，令
$$
 \eta=\epsilon/(1+k(\epsilon)).
$$
假设定理 1 有反例。取迹一块正算符 $W$ 使 $-\mathrm{Tr}(WX)>1$。按上述逼近定理写
$$
 W=A+B^\Gamma+V_0+E,\quad A,B\succeq0,\quad
 V_0\ \text{块正},\quad
 \mathrm{Tr}(A+B+V_0)\le1,\quad\|E\|_2\le\epsilon ,
$$
且 $V_0$ 支撑在两个局部维数均不超过 $k(\epsilon)$ 的子空间。由 $\|V_0\|_2\le\mathrm{Tr}\,V_0$，它的迹范数至多为 $k(\epsilon)\mathrm{Tr}\,V_0$。因此 $A,V_0,E$ 与 $X$ 的配对绝对值合计至多为 $3\epsilon$。

写 $B=\sum_i\beta_i Q_i$ 为正交谱分解，则
$$
 \sum_i\beta_i f(Q_i)>1-3\epsilon,\qquad
 \sum_i\beta_i\le1,\qquad f(Q_i)\le1 .
$$
由引理 1，存在唯一一个 $f(Q_i)\ge1-\tau$ 的正权方向 $Q_0$。其余各项每单位迹至少损失 $\tau$，未用的迹每单位损失 1。因此 $\beta_0>1-3\epsilon/\tau$。由各项的 Hilbert–Schmidt 范数界得
$$
 \|W^\Gamma-Q_0\|_2\le2(1-\beta_0)+\epsilon<10^{-17}.
$$
现在取 $W^\Gamma$ 的实际最大本征值 $\lambda$ 及一个对应的单位本征向量投影 $Q$。有 $1-10^{-17}\le\lambda\le1$，写
$$
 W^\Gamma=\lambda Q+Y,\qquad YQ=0,\quad t=\mathrm{Tr}\,Y=1-\lambda .
$$
由 $W^\Gamma$ 在 $Q$ 上的期望和上述距离界可知 $\mathrm{Tr}(Q Q_0)\ge1-2\cdot10^{-17}$。所以 $\|Q-Q_0\|_2<10^{-8}$，最大 Schmidt 系数平方之差也小于 $10^{-8}$，因为该平方是乘积向量上的最大期望。于是 $Q$ 的最大 Schmidt 系数平方小于 $1/8$。对块正的 $W^\Gamma$ 使用[统一可分球稿引理 1](uniform-ball.md#3-去掉正本征项后的线性估计)，
$$
 \|Y\|_2\le40t,\qquad
 \|\mathrm{Tr}_A Y\|_1,\ \|\mathrm{Tr}_B Y\|_1\le3t. \tag{2}
$$
这时 $1<-\mathrm{Tr}(WX)\le\lambda f(Q)+80t$，故 $f(Q)\ge1-\tau$。引理 1 的全部估计对 $Q$ 本身成立。

## 4. 余项不能检出反例

取 $Q$ 的 Schmidt 基，令 $U,V$ 仍为它的边际，$s_i$ 为 Schmidt 系数。写 $y_{ij}=\langle ij,Y\,ij\rangle$，多出的 Schmidt 系数补零。除 $i=j$ 的共同支撑外，所有这些数都非负，因为相应乘积向量与 $Q$ 正交，且 $Y$ 在这类向量上的期望等于块正的 $W^\Gamma$ 的期望。记 $A_0=\mathrm{Tr}_B Y,\ B_0=\mathrm{Tr}_A Y$。于是
$$
\begin{aligned}
 |\mathrm{Tr}(Y^\Gamma |M|)|
 &=\left|\sum_{i,j}s_i s_j y_{ij}\right|\\
 &\le \tfrac12\big(\mathrm{Tr}(U A_0)+\mathrm{Tr}(V B_0)\big)
       +2\sum_i s_i^2 |y_{ii}|\\
 &\le 3h t+2\sqrt h\,\|Y\|_2 .
\end{aligned} \tag{3}
$$
第二行对非对角项使用 $2s_i s_j\le s_i^2+s_j^2$，对角项允许正负两种符号。末行使用 (2) 和 $\sum s_i^4\le h$。由于 $\mathrm{Tr}(Y^\Gamma M)=\mathrm{Tr}(YQ)=0$，由 (1) 至 (3) 得
$$
 |\mathrm{Tr}(Y^\Gamma X)|
 \le(3h+80\sqrt h+40\cdot10^{-6})t< t/10
$$
当 $t>0$ 时成立，$t=0$ 时配对为零。因此
$$
 \mathrm{Tr}\,W(I+X)\ge\lambda(1-f(Q))+9t/10\ge0 .
$$
与反例矛盾，定理 1 得证。

## 5. 从单侧扰动到所有二值谱

置 $R=m(m-1)/2,\ J=m(m+1)/2$，令
$$
 s_0=10^{16}+\lceil 2/\eta\rceil+2,\qquad K_0=(s_0+2)^2 .
$$
假设一个二值谱是 APPT，较大值重数为 $k$，较小值重数为 $l$，$k+l=mn$，两者均至少为 $K_0$。由 [Hildebrand 的反序配对](https://arxiv.org/abs/quant-ph/0502170)，可将部分转置纯态的所有负特征值配给最大谱端，或将所有正特征值配给最小谱端，只要分别有足够的位置。以下只用均匀的 Schmidt 系数，秩为 $s$ 时负特征值总绝对值为 $(s-1)/2$，正特征值总和为 $(s+1)/2$。

* 若 $k\ge R,\ l\ge J$，取 $s=m$。较小值必须为正，缩放后为 $I+bP$，且 $b\le2/(m-1)$。由[联合界定理 2](joint-bound.md)得绝对可分。
* 若 $k<R$，取最大的整数 $s$ 使 $s(s-1)/2\le k$，则 $s_0\le s<m$，且 $l\ge J$。同一配对得到谱可写为 $I+bP$，$\mathrm{rank}\,P=k$，$0<b\le2/(s-1)\le\eta$。又 $k<s(s+1)/2$，故
$$
 \|bP\|_2^2<2s(s+1)/(s-1)^2\le 2+\tau.
$$
* 若 $l<J$，取最大的整数 $s$ 使 $s(s+1)/2\le l$，有 $s_0\le s<m$，且 $k\ge R$。以较大值缩放写成 $I-bP$，$\mathrm{rank}\,P=l$。得 $0<b\le2/(s+1)\le\eta$，故
$$
 \|bP\|_2^2<2(s+2)/(s+1)\le2+\tau.
$$

在后两种情况下，对每一个酉共轭应用定理 1。反向由可分必为 PPT 得到。定理 2 得证。

## 6. 精确门槛及未覆盖的部分

在定理 2 的重数范围内，对 $I+bP$ 的最大允许 $b$ 可以只用 APPT 求解。具体地，令 $\psi$ 遍历单位向量，将 $(\psi\psi^*)^\Gamma$ 最小的 $k$ 个本征值之和取相反数，再对 $\psi$ 取最大，所得数的倒数即为绝对可分门槛。因为此时 $l\ge K_0$，上述三种配对也排除了较小谱值为零。对需要的上、下端单段常数增量，可用[谱检验中的图递推](spectral-test/README.md)做有理参数的精确判定。

证明还表明，任何二值谱反例都必须有一端的重数严格小于 $K_0$。这限制的是重数，不能由此把局部维数一并限制到一个已知有限集合。秩二投影在任意维数下的精确门槛后来已在[双上偏差稿](upper-disk.md)和[双下偏差稿](deficit-disk/README.md)处理。
