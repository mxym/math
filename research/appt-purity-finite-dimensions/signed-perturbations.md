# 同时含上偏差和下偏差的谱判据

**后续结果。** [有符号扰动的显式余量](signed-margin.md)将 APPT 条件下的门槛提升到 $1.0001$。给定方向只检验 PPT 时，若 $\theta\ge0.004$，则门槛可取 $1+10^{-9}$，还允许独立的 Frobenius 范数误差 $10^{-9}$。

设局部维数的较小者为 $d\ge2$。将正算符按同一正数缩放后，写成 $Z=I+A-B$，其中 $A,B\succeq0,\ AB=0$，即相对单位阵的正负两部分。记两者的降序本征值分别为 $a_i,b_i$，按需要补零。给定 $0\le\theta\le1$，置
$$
 \begin{aligned}
 G_\theta&=\sum_i\frac{a_i^2}{1+\theta(1+a_i)}
 +\sum_i\frac{b_i^2}{1-\theta+\theta b_i/d},\\
 F_\theta&=\sum_i\frac{a_i^2}{1+\theta(1+a_i)}
 +\frac{\sum_i b_i^2}{1-\theta}.
 \end{aligned}
$$
零分子项记零，正分子除以零记正无穷。本文为解析证明稿，未经独立评审或形式化验证，不作优先权主张。

**定理 1。** 若对某个 $\theta$ 有 $G_\theta\le1$，则 $Z$ 绝对可分。这个充分条件还允许 $A,B$ 的支撑重叠，此时按给定分解计算判据。

**定理 2。** 若对某个 $\theta$ 有 $F_\theta\le1+10^{-400}$，则 APPT 蕴含绝对可分。若 $\theta\ge10^{-30}$，则只需给定的 $Z$ 满足 PPT 就能推出可分。

$\theta=0$ 时两式给出单位阵周围的 Frobenius 球条件，$\theta=1,\ B=0$ 时为[正扰动谱判据](triangular.md)。定理 2 的数值只用于展示维数无关的正余量。本文不主张这些谱条件是 APPT 的必要条件。带额外误差的形式见[显式邻域推论 5](rectangular-margin.md#4-显式邻域中允许高秩误差)。

## 1. 两种符号共用局部边际

在迹一块正截面取 $W$。分别以 $\mu_i,\lambda_i$ 表示严格负本征值的绝对值和严格正本征值，均降序排列并补零。置
$$
 V=\sum_i a_i\mu_i+\sum_i b_i\lambda_i,\qquad
 v=\sum_i\mu_i^2,\qquad z=\mathrm{Tr}\,W^2 .
$$
由谱配对，$-\mathrm{Tr}\,W(A-B)\le V$。以 $A_0$ 表示将 $a_i$ 放到严格负方向上所得的算符，未用的项舍去。以 $B_0$ 表示将 $b_i$ 同样放到严格正方向上所得的算符。则 $V=-\mathrm{Tr}\,W(A_0-B_0)$。若 $V>0$，记
$$
 R_- = W_- A_0/V,\qquad R_+ = W_+ B_0/V,\qquad R=R_-+R_+ .
$$
这里 $W_\pm$ 表示两个半正定谱部分，而下标用于 $R$ 时标明它来自哪组方向。$R$ 是迹一半正定算符。

若 $W$ 是 $V$ 的正极大者，则 $W,R$ 具有相同的两个边际。确实，任意块正 $Y$ 都满足 $-\mathrm{Tr}\,Y(A_0-B_0)\le V\mathrm{Tr}\,Y$，在 $W$ 处取等。由 $W(A_0-B_0)=-VR$，按[局部变分](triangular.md#2-局部变分与共同边际)对两侧局部合同求导即可。固定维数时最大值存在。

使用[边际平方根稿](marginal-roots.md)的 $D$ 记号。由 $W+D_W\succeq0$ 和 $D_{R_-}+R_-$ 可分，加上 $D_R-D_{R_-}-D_{R_+}$ 可分，得到
$$
 2v+\frac{\sum_i a_i\mu_i^2}{V}+\mathrm{Tr}\,W D_{R_+}
 \le\mathrm{Tr}(D_W|W|)+\mathrm{Tr}\,W(D_R-D_W). \tag{1}
$$
这一步不要求 $W$ 已取极大。左侧最后一项非负，且有
$$
 \mathrm{Tr}\,W D_{R_+}\ge\frac1{dV}\sum_i b_i\lambda_i^2 . \tag{2}
$$
事实上由超可加性，只需证明对单位向量 $x=\sum_{i=1}^r s_i e_i f_i$ 的 Schmidt 分解，
$x^*Wx\le d\,\mathrm{Tr}\,W D_{xx^*}$。用独立的三次单位根 $\zeta_i$ 对乘积向量 $(\sum_i\sqrt{s_i}\zeta_i e_i)\otimes(\sum_j\sqrt{s_j}\bar\zeta_j f_j)$ 检验。设 $Z_{ij}=\langle e_i f_i,W e_j f_j\rangle$。再在第一因子的各分量乘任意相位 $u_i$，则
$$
 \sum_{ij} s_i s_j\bar u_i u_j Z_{ij}
 +\sum_{i\ne j}s_i s_j\langle e_i f_j,W e_i f_j\rangle\ge0 .
$$
让 $u$ 轮流取 $r$ 阶离散 Fourier 矩阵的未归一化各列，求和后首项中的非对角部分消失，得到的总和恰为 $r\,\mathrm{Tr}\,W D_{xx^*}$。每一列的结果都非负，全一列的结果不小于 $x^*Wx$。故 (2) 成立。

当 $W$ 取极大时 (1) 右侧至多为 $\sqrt z$。将 (1)、(2) 与 $z\le1$ 按权重 $\theta,1-\theta$ 合并，得
$$
 \sum_i [1+\theta+\theta a_i/V]\mu_i^2
 +\sum_i [1-\theta+\theta b_i/(dV)]\lambda_i^2\le1 .
$$
若 $V>1$，对定义 $V$ 的和用 Cauchy–Schwarz 并除以 $V$，就有
$$
 V\le \sum_i\frac{a_i^2}{(1+\theta)V+\theta a_i}
    +\sum_i\frac{b_i^2}{(1-\theta)V+\theta b_i/d}\le G_\theta .
$$
因此 $G_\theta\le1$ 足以保证所有配对非负，定理 1 得证。

## 2. 邻域证明的参数

下设 $\eta=10^{-400}$ 且 $F_\theta\le1+\eta$。于是 $a_i\le3$，$\|A\|_{\rm F}^2\le5(1+\eta)$，$\|B\|_{\rm F}^2\le(1-\theta)(1+\eta)$，$\|A-B\|_{\rm F}\le3$。若 $\theta<10^{-30}$，则
$$
 \|A-B\|_{\rm F}^2\le (1+4\theta)(1+\eta)<1+10^{-26}
$$
并可用[统一可分球定理](uniform-ball.md)的 APPT 结论。

以下取 $\theta\ge10^{-30}$，设 $Z$ 为 PPT 却不可分。取迹一块正 $W$ 使 $-\mathrm{Tr}\,W(A-B)>1$，保留第 1 节的全部记号。由定理 1 证明中极大值的估计，
$$
 1<-\mathrm{Tr}\,W(A-B)\le V\le1+\eta.
$$
注意 $W$ 未必取到极大。对局部合同作[正扰动邻域稿第 1 节](positive-neighborhood.md#1-从任意方向的反例得到近似共同边际)中的二次估计，将该处固定的 $B$ 换成 $A_0-B_0$，其 Frobenius 范数仍至多为 3，且 $W(A_0-B_0)=-VR$。得
$$
 \|H_W-H_R\|_1,\ \|K_W-K_R\|_1\le10\sqrt\eta,\qquad
 \|D_W-D_R\|_{\rm F}<10^{-98}.
$$
令 $s_-=\sum_i a_i\mu_i^2/V,\ L=\mathrm{Tr}\,W D_{R_+}\ge0$。于是
$$
 2v+s_-+L\le\sqrt z+10^{-98} . \tag{3}
$$

## 3. 近似取等迫使两个谱端同时对齐

置 $\omega=1-\theta$，$\phi(a)=a/(1+\theta+\theta a)$，$g(u)=(1+\theta)u/(1-\theta u)$。若 $\omega=0$，则 $B=0$，由[正扰动邻域定理](positive-neighborhood.md)已经成立。设 $\omega>0$。配方并使用 (3) 得
$$
 \begin{aligned}
 &\sum_i(1+\theta+\theta a_i)(\mu_i-\phi(a_i))^2
       +\omega\sum_i(\lambda_i-b_i/\omega)^2\\
 &=\omega z+\theta(2v+V s_-)-2V+F_\theta\\
 &\le\sqrt z-1-\theta L+10^{-98}+4\eta ,
 \end{aligned} \tag{4}
$$
其中 $s_-\le3v\le3$。故
$$
 z\ge1-10^{-96},\quad L\le10^{-67},\quad
 2v+s_-\ge1-10^{-66},\quad v>1/6 .
$$
第三式直接由 (4) 中的等式、左侧非负、$z\le1$ 和 $\theta\ge10^{-30}$ 得到。第四式用 $s_-\le3v$。

令 $A',B'$ 是将 $A,B$ 的全部本征值分别按 $W$ 的升序、降序放置的算符。相同本征值内固定一个次序，反序时连同该次序一起反转。由于 $AB=0$，两组非零位置不相交。由 (4)，
$$
 \|W_--\phi(A')\|_{\rm F},\
 \|B'-\omega W_+\|_{\rm F}\le10^{-48}.
$$
在 $\phi([0,3])$ 和 $[0,1/2]$ 的并集上，$g$ 的导数至多为 50，因为 $1-\theta\phi(a)=(1+\theta)/(1+\theta+\theta a)$。另 $\phi'(a)\ge1/25$ 在 $[0,3]$ 成立。像[正扰动邻域稿第 2 节](positive-neighborhood.md#2-同时控制见证和原来的-x)一样，由 $\mathrm{Tr}\,W_-(A'-A),\mathrm{Tr}\,W_+(B'-B)$ 均非负且和小于 $\eta$，得
$$
 \begin{aligned}
 \|A'-A\|_{\rm F}^2/50
 &\le\eta+10^{-48}\|A'-A\|_{\rm F},\\
 \|B'-B\|_{\rm F}^2/2
 &\le\omega\eta+10^{-48}\|B'-B\|_{\rm F}.
 \end{aligned}
$$
第二行使用 $\mathrm{Tr}\,B'(B'-B)=\|B'-B\|_{\rm F}^2/2$。综上，
$$
 \|A-B-[g(W_-)-\omega W_+]\|_{\rm F}<10^{-44}. \tag{5}
$$

## 4. 大的正本征值会令下偏差的权重缩小

第 3 节的 $z\ge1-10^{-96}$ 和 $v>1/6$ 足以应用[正扰动邻域稿第 3 节](positive-neighborhood.md#3-选出实际本征项)的证明。保留该处的 $p$ 和 $h$，得到
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\quad YQ=0,\quad
 t=1-\lambda=\mathrm{Tr}\,Y,\quad M=Q^\Gamma .
$$
有 $h<0.9$，$Y$ 在与 $\psi$ 正交的乘积向量上非负，且
$$
 t\le10^{-7},\quad \|Y\|_{\rm F}\le Ct,\quad
 \|W-M\|_{\rm F}\le(1+C)t,\quad C=\begin{cases}40,& h\le1/8,\\70000,& h>1/8.\end{cases}
$$
当 $h>10^{-5}$ 时 $p\ge10^{-8}$，该证明给出的较强数字为 $t\le3\cdot10^{-43}$。下文在这种情形中用到 $\|W-M\|_{\rm F}<10^{-37}$。

**先设 $h\le10^{-5}$。** 由 (5)，负部与正部的非扩张性以及 $g$ 在 $[0,1/2]$ 上的矩阵 Lipschitz 常数至多为 8（直接取逆矩阵差），
$$
 \|A-B-[g(M_-)-\omega M_+]\|_{\rm F}
 \le10^{-44}+9\cdot41\cdot10^{-7}.
$$
又 $\|M_-\|_\infty\le h$，$g(M_-)$ 与 $(1+\theta)M_-$ 相差的 Frobenius 范数至多为 $2h/(1-h)$。故
$$
 \|A-B-[\theta|M|-M]\|_{\rm F}<10^{-4}.
$$
按[正扰动邻域稿第 4 节](positive-neighborhood.md#4-分散的-schmidt-系数)，有 $\mathrm{Tr}(Y^\Gamma M)=0$ 及 $\mathrm{Tr}(Y^\Gamma|M|)\ge-\sqrt h\,\|Y\|_{\rm F}$。从而 $\mathrm{Tr}\,Y^\Gamma(A-B)\ge-t/2$。

**再设 $h>10^{-5}$。** 断言 $\omega<10^{-30}$。否则由 (4)，$\|W_+-B'/\omega\|_{\rm F}\le10^{-48}/\sqrt\omega\le10^{-33}$。用 $R_+=W_+ B'/V$，两次 Frobenius 范数的乘积控制迹范数，故
$$
 \|R_+/\omega-(M_+)^2\|_1<10^{-32}.
$$
注意 $R_+/\omega$ 和 $(M_+)^2$ 迹都至多为 2。用边际迹范数收缩和平方根差估计得
$\|D_{R_+/\omega}-D_{(M_+)^2}\|_{\rm F}<10^{-15}$。
另一方面在 Schmidt 基中，设 Schmidt 系数平方为 $h_i$，则 $(M_+)^2$ 的两边际都在该基对角化，各对角项是 $h_i^2+\sum_{j\ne i}h_i h_j/2=h_i(1+h_i)/2$。于是
$$
 \mathrm{Tr}\,M D_{(M_+)^2}=\sum_i h_i^2(1+h_i)/2>5\cdot10^{-11}.
$$
由 $\|W-M\|_{\rm F}<10^{-37}$，可得 $L/\omega>10^{-11}$，与 $L\le10^{-67}$ 矛盾。这证明断言。

## 5. 回到均匀 Schmidt 子空间

仍取 $h>10^{-5}$。令 $g_1(u)=2u/(1-u)$，则在 $0\le u\le1/2$ 时 $|g_1(u)-g(u)|\le6\omega u$。由 (5) 和 $\omega<10^{-30}$，
$$
 \|A-B-g_1(M_-)\|_{\rm F}<10^{-28}.
$$
在 (4) 的第一个平方项中使用 $g$，还有
$\|A'-g(W_-)\|_{\rm F}\le50\cdot10^{-48}$。因 $R_- = W_- A'/V$，$\|R_+\|_1\le\|B'\|_{\rm F}\le\omega+10^{-48}$，故
$$
 \|R-M_-g_1(M_-)\|_1<10^{-28}.
$$
用第 2 节边际误差以及 $\|H_W-H_M\|_1\le4t$，可见 $H_M$ 与 $M_-g_1(M_-)$ 的第一边际之迹范数距离小于 $10^{-27}$。这些正是[正扰动邻域稿第 5 至 6 节](positive-neighborhood.md#5-其余情形的边际方程)的估计所需条件。选取 $S=\{i:h_i\ge h/4\}$，在其中用均匀 Schmidt 向量的投影近似 $Q$，该稿 (10)、(11) 和最后的配对证明给出
$\mathrm{Tr}\,Y^\Gamma(A-B)\ge-t/2$。这里 (11) 对扰动的使用只有与 $g_1(M_-)$ 的范数距离，已在上面得到。

两个情形下，均由 $Z^\Gamma\succeq0$ 得
$$
 \mathrm{Tr}\,WZ=\lambda\mathrm{Tr}(Q Z^\Gamma)
       +t+\mathrm{Tr}\,Y^\Gamma(A-B)\ge t/2,
$$
矛盾。定理 2 的 APPT 部分由对每个全局酉方向应用同一结论得到。

## 6. 常数 1 的一个极限例子

在 $r\times r$ 上，固定 $0\le\theta\le1$。取重数 $k=r(r-1)/2$ 的上偏差 $a=(1+\theta)/(r-\theta)$，以及重数 $l=r(r+1)/2$ 的下偏差 $b=(1-\theta)/(r-\theta)$。这给出一个 APPT 和绝对可分的边界谱。事实上，除以 $1-b$ 后上偏差恰为 $2/(r-1)$，由[三角数秩判据](triangular.md#1-结论)得证。在原定标下，
$$
 F_\theta=1+\frac{l(1-\theta)\theta}{r(r-\theta)^2}\ \longrightarrow\ 1 .
$$
将原定标下的两个偏差同时乘任一固定 $\gamma>1$，当 $r$ 充分大时算符仍正定，但用均匀 Schmidt 秩 $r$ 的纯态部分转置反序配对得到 $1-\gamma<0$，此时 $F_\theta\to\gamma^2$。故在不加入 PPT 或 APPT 条件时，不能将 $F_\theta\le1$ 的充分门槛统一增大。
