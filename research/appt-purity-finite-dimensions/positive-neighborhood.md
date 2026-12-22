# 正扰动谱判据外的全维数 PPT 可分邻域

**后续结果。** [有符号扰动的显式余量](signed-margin.md)的 $\theta=1$ 情形对正扰动给出 $10^{-9}$ 的 PPT 邻域。只要求正扰动的平方范数至多 2.04 时，见[新的显式邻域](frobenius-204.md)。

本篇使用[共同边际估计](marginal-roots.md)、[正扰动谱判据](triangular.md)与[统一可分球稿](uniform-ball.md)中关于一般块正算符的估计。这里的 PPT 只检验给定算符的部分转置。全文为解析证明，未经独立评审或形式化验证，不作优先权主张。

**定理。** 取 $\delta=10^{-256}$。在任意有限维复双体空间取
$$
 X\succeq0,\qquad \mathrm{Tr}\,[X^2(2I+X)^{-1}]\le1+\delta,\qquad
 E=E^*,\quad\|E\|_{\rm F}\le\delta . \tag{1}
$$
若 $Z=I+X+E$ 为 PPT，则 $Z$ 可分。若为 APPT，则绝对可分。

这里允许 $X,E$ 不对易。取 $X$ 为相对于单位阵的正偏差，$E$ 为负偏差即可得到仅依赖本征值的条件。常数只用来证明存在统一的正余量，未作优化。另见[两种范数的联合余量](rectangular-margin.md#4-显式邻域中允许高秩误差)中推论 4，允许秩不受限的小算符范数误差。

**特别情形。** 对任何 $r\ge2$ 和秩 $r(r-1)/2$ 的投影 $P$，在 $I+2P/(r-1)$ 的闭 Frobenius 半径 $\delta$ 内，每个 PPT 算符都可分。因为该中心的正扰动在 (1) 的迹式中正好给出 1。这一结论同时允许两个局部维数和 $r$ 增长。

## 1. 从任意方向的反例得到近似共同边际

反设 $Z$ 不可分。取迹一块正算符 $W$ 满足 $\mathrm{Tr}(WZ)<0$。设 $X$ 的降序本征值为 $b_i$，$W$ 的升序本征值为 $\lambda_i$，本征向量为 $x_i$，$\mu_i=(-\lambda_i)_+$。记
$$
 X'=\sum_i b_i x_i x_i^*,\quad B=\sum_{\mu_i>0} b_i x_i x_i^*,\qquad
 V=\sum_i b_i\mu_i,\quad v=\sum_i\mu_i^2,\quad z=\mathrm{Tr}\,W^2.
$$
有 $z\le1$，且 (1) 给出 $b_i\le3,\ \|X\|_{\rm F}\le3$。由反序配对和 (1)，
$$
 1-\delta<-\mathrm{Tr}(WX)\le \mathrm{Tr}(W_- X)\le V\le1+\delta . \tag{2}
$$
末步用[正扰动稿第 4 节](triangular.md#4-正扰动谱判据)的加权上界。具体而言，若加权极大值 $V_*$ 大于 1，则 $V_*\le\sum b_i^2/(2V_*+b_i)\le1+\delta$。故对所有块正 $Y$，都有 $-\mathrm{Tr}(YB)\le(1+\delta)\mathrm{Tr}\,Y$。

令 $R=W_- X'/V=-WB/V$，它半正定且迹一。若 $A$ 为局部 Hermitian 算符 $A_1\otimes I$ 或 $I\otimes A_2$，$\|A\|_\infty\le1$，则
$$
 \mathrm{Tr}\,(I+tA)W(I+tA)[(1+\delta)I+B]\ge0
$$
对所有实 $t$ 成立。常数项至多为 $2\delta$。二次项系数至多为 $5$，这里 $\mathrm{Tr}(WA^2)\le1$，而 $\|AWA\|_{\rm F}\le1,\ \|B\|_{\rm F}\le3$。一次项系数为 $2\mathrm{Tr}\,A[(1+\delta)W-VR]$，故其绝对值至多 $2\sqrt{10\delta}$。由迹范数对偶，
$$
 \|H_W-H_R\|_1,\ \|K_W-K_R\|_1\le10\sqrt\delta .
$$
边际和 $D_W,D_R$ 沿用[平方根稿](marginal-roots.md)的记号。对半正定 $S,T$，
$\|\sqrt S-\sqrt T\|_{\rm F}^2\le\|S-T\|_1$。事实上将 $S-T$ 与 $\mathrm{sign}(\sqrt S-\sqrt T)$ 配对，在差的本征基中逐项使用两平方根的对角元之和不小于对角元差的绝对值即可。两边际分别应用，再对张量积作差，得 $\|D_W-D_R\|_{\rm F}\le2\sqrt{10\sqrt\delta}<10^{-62}$。

记 $s=-\mathrm{Tr}(WR)=\sum_i b_i\mu_i^2/V$，有 $0\le s\le1$。由[平方根稿式 (1)](marginal-roots.md#1-两个不同方向的结论)，
$$
 2v+s\le\mathrm{Tr}(D_W|W|)+\mathrm{Tr}\,W(D_R-D_W)
 \le\sqrt z+10^{-62}. \tag{3}
$$

## 2. 同时控制见证和原来的 $X$

置 $\phi(b)=b/(2+b)$，$g(u)=2u/(1-u)$。由 (1)–(3)，
$$
 \sum_i(2+b_i)(\mu_i-\phi(b_i))^2
 =2v+Vs-2V+\sum_i b_i^2/(2+b_i)
 \le \sqrt z-1+10^{-62}+4\delta .
$$
左边非负。因此
$$
 z\ge1-10^{-60},\qquad \|W_- -\phi(X')\|_{\rm F}\le10^{-30},
 \qquad\|X'-g(W_-)\|_{\rm F}\le 10^{-28}. \tag{4}
$$
最后使用 $\mu_i\le1/2$、$\phi(b_i)\le3/5$ 和 $g$ 在 $[0,3/5]$ 上的导数至多 $25/2$。

还要把 $X'$ 换回原来的 $X$，整体酉变换可能破坏 PPT。因 $\phi(b)-2b/25$ 在 $[0,3]$ 单调不减，由同序配对有
$$
 \tfrac1{25}\|X'-X\|_{\rm F}^2\le\mathrm{Tr}\,\phi(X')(X'-X)
 \le2\delta+10^{-30}\|X'-X\|_{\rm F}.
$$
这里用了 (2) 与 $\mathrm{Tr}(W_- X')=V$。因此 $\|X'-X\|_{\rm F}<10^{-28}$，且
$$
 \|X-g(W_-)\|_{\rm F}<10^{-27},\qquad
 \|R-W_-g(W_-)\|_1<2\cdot10^{-28}. \tag{5}
$$
第二式由 $\|R-W_-X'\|_1=|1-V|$ 和两个 Frobenius 范数相乘控制乘积的迹范数得到。

## 3. 选出实际本征项

令 $p$ 为 $W$ 的最大单位乘积向量期望。我们需要 $W$ 或 $W^\Gamma$ 的实际本征值 $\lambda$ 满足
$$
 1\ge\lambda\ge
 \begin{cases}
  1-10^{-7},&p<10^{-8},\\
  1-3\cdot10^{-43},&p\ge10^{-8}.
 \end{cases} \tag{6}
$$
取两者中最大的本征值。下面只引用[统一可分球稿第 4 节](uniform-ball.md#4-平方范数接近-1-时提取纯态方向)中依赖 $1-z\le10^{-60}$ 的估计，不使用该稿对扰动的大小要求。

* 当 $p<10^{-8}$，由该稿式 (5)，$\|H_W\|_\infty,\|K_W\|_\infty\le p+10^{-30}=:p_0$。以 $s_0$ 表示 $W,W^\Gamma$ 的全部正本征值的立方和。该稿第 4.1 节式 (13) 及其下的 Cauchy–Schwarz 估计给出
  $s_0\ge(3z-1)/2-2p_0^2$，
  $s_0^2\le z(\lambda s_0+2p_0)$，故 $\lambda\ge1-10^{-7}$。
* 当 $p\ge10^{-8}$，用该稿第 4.2 节与第 4.3 节的分块估计，将亏损上界换为 $\xi=10^{-60}$。为明确参数范围，在该稿记号下有 $m_0\le\xi/p$，且由 (14)、(16) 有 $ab/4\le\xi/2+\sqrt{p\gamma}\,m_0+m_0^2/4\le2\xi/p$。于是 $M=\max(a^2,b^2)\ge p(1-p)-9\xi/p$，且 $M\le1$。由 (17)，所选方向的 $11$ 块与相应外积的距离至多 $12\xi/p^2$。压缩到 $00\oplus11$，得 $\lambda\ge p+M/p-12\xi/p^2\ge1-21\xi/p^2$。这些步骤对 $p\ge0.98$ 也适用，本篇不用该稿接下来的 $h$ 估计。

设 $Q=\psi\psi^*$ 为相应的单位本征向量投影，$t=1-\lambda$。去掉 $\lambda Q$ 后余项 Frobenius 范数至多 $\sqrt{1-\lambda^2}$。由 (2)，$\|W_-\|_{\rm F}\ge(1-\delta)/3$，所以该本征项不可能取自 $W$。故可写
$$
 W^\Gamma=\lambda Q+Y,\qquad YQ=0,\qquad \mathrm{Tr}\,Y=t,\qquad M=Q^\Gamma .
$$
此后 $M$ 不再表示上面引用的分块参数。设 $\psi$ 的 Schmidt 系数平方为 $h_1=h\ge h_2\ge\cdots$。若 $p<10^{-8}$，由 $\lambda^2 h\le\|H_W\|_\infty$ 得 $h<10^{-7}$。若 $p\ge10^{-8}$，由 (6)，$\|W-M\|_{\rm F}\le t+\sqrt{1-\lambda^2}<10^{-20}$。由于负部是到半正定锥的正交投影作用于相反数，关于 Frobenius 范数不扩张，故
$$
 (1-h^2)/2\ge\|M_-\|_{\rm F}^2\ge(\|W_-\|_{\rm F}-10^{-20})^2>1/10 .
$$
于是 $h<0.9$。两种情形均可应用[统一可分球稿引理 1](uniform-ball.md#3-去掉正本征项后的线性估计)，
$$
 \|Y\|_{\rm F}\le C t,\qquad
 \|W-M\|_{\rm F}\le (1+C)t,\qquad
 C=\begin{cases}40,& h\le1/8,\\ 70000,& h>1/8.\end{cases} \tag{7}
$$
并且 $Y$ 在与 $\psi$ 正交的每个乘积向量上非负。

对谱在 $[0,1/2]$ 的半正定 $A,B$，$\|g(A)-g(B)\|_{\rm F}\le8\|A-B\|_{\rm F}$，这由 $g(A)=2(I-A)^{-1}-2I$ 的逆矩阵差公式得到。结合 (5) 即有
$$
 \|X-g(M_-)\|_{\rm F}\le10^{-27}+8(1+C)t . \tag{8}
$$

## 4. 分散的 Schmidt 系数

取局部 Schmidt 基，并在被转置因子上相应地共轭选基。下面要证
$$
 \mathrm{Tr}(Y^\Gamma X)\ge -t/2 . \tag{9}
$$
先设 $h\le10^{-5}$。由于 $\|M_-\|_\infty\le h$，$\|g(M_-)-2M_-\|_{\rm F}\le2h/(1-h)$。由 (6)–(8) 得
$$
 \|X-(|M|-M)\|_{\rm F}\le10^{-4}.
$$
又 $\mathrm{Tr}(Y^\Gamma M)=0$。在此基中 $|M|$ 是对角阵，对角项为 $\sqrt{h_i h_j}$，补齐的系数为零。每个 $i\ne j$ 的基向量都与 $\psi$ 正交，因而 $Y$ 在这些向量上非负。于是
$$
 \mathrm{Tr}(Y^\Gamma X)
 \ge-\left(10^{-4}+\sqrt{\sum_i h_i^2}\right)\|Y\|_{\rm F}
 \ge -40(10^{-4}+\sqrt h)t\ge-t/2 .
$$

## 5. 其余情形的边际方程

令 $h>10^{-5}$。必有 $p\ge10^{-8}$，由 (6)、(7) 得
$t\le3\cdot10^{-43}$，$\|W-M\|_{\rm F}<10^{-37}$。写 $R_0=M_-g(M_-)$。由 (5)、负部不扩张和 (8) 中用到的逆矩阵差估计，
$$
 \|R-R_0\|_1
 \le2\cdot10^{-28}+(\|g(W_-)\|_{\rm F}+8\|M_-\|_{\rm F})\,\|W-M\|_{\rm F}
 <3\cdot10^{-28}.
$$
这里 $\|g(W_-)\|_{\rm F}\le4$。另由[统一可分球稿式 (10)](uniform-ball.md#3-去掉正本征项后的线性估计)，$\|\mathrm{Tr}_B Y\|_1\le3t$，故 $\|H_W-H_M\|_1\le4t$。再用第 1 节的边际距离，得到
$$
 \|H_M-H_{R_0}\|_1\le10^{-27}=:\epsilon .
$$
在 Schmidt 基下，$M$ 的每一负方向是对应两个指标的单位反对称向量，幅度为 $\sqrt{h_i h_j}$。看第一边际的首个对角项，有
$$
 \left|h-h\sum_{j>1}\frac{h_j}{1-\sqrt{h h_j}}\right|\le\epsilon .
$$
因 $\sum_{j>1} h_j/(1-h)=1$，逐项相减得
$$
 \sum_{j>1} h_j(h-\sqrt{h h_j})\le\epsilon/h . \tag{10}
$$
各项同号。这里从分母 $(1-h)(1-\sqrt{h h_j})$ 中舍去了至多为 1 的因子。

取 $S=\{i:h_i\ge h/4\}$，$r=|S|$。由 (10)，
$$
 \sum_{i\notin S}h_i\le2\epsilon/h^2,\qquad
 \sum_{i\in S}(h-h_i)\le8\epsilon/h^2 .
$$
第二式用 $h-h_i\le2(h-\sqrt{h h_i})$ 及 $h_i\ge h/4$。因此
$$
 \sum_i|h_i-\mathbf1_{i\in S}/r|\le20\epsilon/h^2 .
$$
由 $h<0.9$ 得 $r\ge2$。置 $\psi_*=\sum_{i\in S}|ii\rangle/\sqrt r$，$Q_*=\psi_*\psi_*^*$，$M_*=Q_*^\Gamma$。用 $(\sqrt a-\sqrt b)^2\le|a-b|$ 得
$$
 \|Q-Q_*\|_{\rm F}\le 2\|\psi-\psi_*\|< 3\cdot10^{-8},
 \qquad \|X-g((M_*)_-)\|_{\rm F}<3\cdot10^{-7}. \tag{11}
$$
后式再用 (8) 和部分转置保持 Frobenius 范数。

## 6. 在选出的局部空间内配对

记 $P_S$ 为两侧都限制在 $S$ 中的乘积投影，$Q_S$ 为 $P_S\psi$ 归一化后的投影。直接计算得
$$
 g((M_*)_-)^\Gamma=\frac{P_S-r Q_*}{r-1}.
$$
算符 $P_S-Q_S$ 在该子空间中可分，例如用[核超平面引理的高斯分解](upper-stability.md#2-核超平面上的相对内部)。它的可分分解中的每个乘积向量都垂直于 $P_S\psi$，因而也垂直于 $\psi$。故 $\mathrm{Tr}\,Y(P_S-Q_S)\ge0$。又
$$
 \|Q_S-Q\|_{\rm F}=\sqrt{2\sum_{i\notin S}h_i}<10^{-8}.
$$
由 $YQ=0$ 和 (11)，
$$
 \begin{aligned}
 \mathrm{Tr}(Y^\Gamma X)
 &\ge -\left(3\cdot10^{-7}
  +\frac{\|Q_S-Q\|_{\rm F}+r\|Q_*-Q\|_{\rm F}}{r-1}\right)\|Y\|_{\rm F}\\
 &\ge-4\cdot10^{-7}\cdot70000t\ge-t/2 .
 \end{aligned}
$$
这就证明了 (9)。

最后由 $Z^\Gamma\succeq0$，
$$
 \mathrm{Tr}(WZ)=\lambda\mathrm{Tr}(QZ^\Gamma)
 +t+\mathrm{Tr}(Y^\Gamma X)+\mathrm{Tr}(Y^\Gamma E)
 \ge (1/2-70000\delta)t\ge0 ,
$$
与反设矛盾。对 APPT 的结论只需将同一证明用于每个全局酉方向。
