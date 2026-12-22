# 两个局部边际的平方根与块正对偶

本篇给出一个矩阵估计，用于[任意三角数秩及一般正扰动](triangular.md)。全篇只用有限维复矩阵。我们给出所需迹凹性的自足证明，也注明已知文献出处。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

## 1. 两个不同方向的结论

设 $Y$ 作用在 $\mathbb C^m\otimes\mathbb C^n$，在两个边际半正定时记
$$
 H_Y=\mathrm{Tr}_B Y,\qquad K_Y=\mathrm{Tr}_A Y,\qquad
 D_Y=H_Y^{1/2}\otimes K_Y^{1/2}.
$$
称 Hermitian 算符 $W$ 块正，若它在每个乘积向量上取非负二次型。此时两个边际都半正定。记 $W_-$ 为半正定的负部，$|W|=W+2W_-$。下标 $\mathrm F$ 表示 Frobenius 范数。

**定理 1。** 对块正算符 $W$ 和半正定算符 $R$ 分别有
$$
 \boxed{\qquad W+D_W\succeq0,\qquad R+D_R\ \text{可分}.\qquad} \tag{1}
$$
因而若 $W,R$ 具有相同的两个局部边际，则
$$
 \boxed{\qquad 2\|W_-\|_{\rm F}^2-\mathrm{Tr}(WR)
 \le\mathrm{Tr}(D_W |W|)
 \le(\mathrm{Tr}\,W)\,\|W\|_{\rm F}\le(\mathrm{Tr}\,W)^2 .\qquad} \tag{2}
$$
这里 $R$ 可以是混态。证明中分别以 (1) 左侧控制 $W_-$，右侧控制 $-\mathrm{Tr}(WR)$。使用共同边际是让两次估计的中间项消去的关键。

## 2. 从正映射的范数得到 (1) 左侧

对双体块正算符 $Y$，定义线性映射
$$
 \Phi_Y(X)=\mathrm{Tr}_A[(X\otimes I)Y],
 \qquad \mathrm{Tr}\,\Phi_Y(X)Z=\mathrm{Tr}\,Y(X\otimes Z).
$$
该映射及其迹内积伴随均为正映射，这是直接在乘积向量上检验得到的。以下在 Hermitian 矩阵的实 Hilbert 空间上使用它们。

**引理 2。** 若正映射 $\Phi$ 满足 $\Phi(S)=T,\ \Phi^*(T)=S$，其中 $S,T$ 正定，则其 Frobenius 算符范数至多为 1。

证明。$\Phi^*\Phi$ 是保序的，且固定 $S$。对任意 Hermitian 矩阵 $X$ 都有 $-cS\preceq X\preceq cS$，其中 $c$ 可以依赖于 $X$。对该不等式反复应用 $\Phi^*\Phi$ 可知所有迭代有界。于是 $\Phi^*\Phi$ 的本征值至多为 1，其作为 Hilbert 空间算符又是半正定的，结论得证。

对 (1) 左侧，先设 $H=H_W,\ K=K_W$ 正定。令 $S=H^{1/2}, T=K^{1/2}$，并置
$$
 Z=(S^{-1/2}\otimes T^{-1/2})W(S^{-1/2}\otimes T^{-1/2}).
$$
则 $Z$ 仍块正，且 $\Phi_Z(S)=T^{-1/2}K T^{-1/2}=T$，$\Phi_Z^*(T)=S$。任取向量 $x=\sum_i s_i e_i\otimes f_i$ 的 Schmidt 分解，$s_i\ge0$。以独立均匀的三次单位根 $\zeta_i$ 在乘积向量
$$
 \left(\sum_i\sqrt{s_i}\,\zeta_i e_i\right)
 \otimes\left(\sum_j\sqrt{s_j}\,\overline{\zeta_j} f_j\right)
$$
上检验 $Z$ 并平均。只有两类相位配对保留，全同指标只计一次，故
$$
 \begin{aligned}
 -x^*Zx
 &\le\sum_{i\ne j}s_i s_j\langle e_i f_j,Z e_i f_j\rangle\\
 &\le\mathrm{Tr}\,\Phi_Z\Big(\sum_i s_i e_i e_i^*\Big)
                         \Big(\sum_j s_j f_j f_j^*\Big)
 \le\sum_i s_i^2 .
 \end{aligned}
$$
末步由引理 2 及 Cauchy–Schwarz 得到。于是 $Z+I\succeq0$，逆合同给出 $W+D_W\succeq0$。若边际奇异，先对 $W+\epsilon I$ 使用结论，再令 $\epsilon\downarrow0$。

## 3. 正映射的平方根迹凹性

下述凹性是 [Hiai, *Concavity of certain matrix trace and norm functions. II*, 定理 2.1](https://arxiv.org/pdf/1507.00853#page=3) 的特例，取 $p=q=1/2$，一个映射为恒等，$f(x)=x$。这里给出只用正映射和矩阵方程的证明。

**引理 3。** 若 $\Phi$ 是正线性映射，则
$$
 F_\Phi(A,B)=\mathrm{Tr}\,\Phi(\sqrt A)\sqrt B
$$
在半正定矩阵对上联合凹且一次齐次，故对有限个这样的矩阵对超可加。

证明。先将 $\Phi$ 替换成 $\Phi+\epsilon\mathrm{Tr}(\cdot) I$，使它和伴随都将正定矩阵送到正定矩阵。固定正定点 $(A,B)=(S^2,T^2)$，令 $P,Q$ 为
$$
 PS+SP=\Phi^*(T),\qquad QT+TQ=\Phi(S)
$$
的解。对正定 $C$，写 $\mathcal L_C(X)=CX+XC$。这是实 Hilbert 空间上自伴正定算符，且
$$
 \mathcal L_C^{-1}(Y)=\int_0^\infty e^{-tC}Y e^{-tC}\,dt
$$
保持半正定性及正定性。于是 $P,Q$ 正定。

赋予源和目标空间的内积分别为 $\langle X,Y\rangle_P=\mathrm{Tr}\,X\mathcal L_P(Y)$ 及其 $Q$ 版本。映射 $U=\mathcal L_Q^{-1}\Phi$ 在这两个空间之间的伴随是 $U^\dagger=\mathcal L_P^{-1}\Phi^*$。二者均保序，且 $U(S)=T,\ U^\dagger(T)=S$。引理 2 的有界迭代证明同样适用，故 $U$ 关于这两个内积是收缩。对任意 Hermitian 矩阵 $X,Y$ 得
$$
 \begin{aligned}
 \mathrm{Tr}\,\Phi(X)Y
 &=\langle UX,Y\rangle_Q\\
 &\le(\langle X,X\rangle_P+\langle Y,Y\rangle_Q)/2
 =\mathrm{Tr}\,P X^2+\mathrm{Tr}\,Q Y^2 .
 \end{aligned}
$$
在 $X=S,Y=T$ 时取等，因 $US=T,\ U^\dagger T=S$。所以在正定区域中，$F_\Phi$ 是这一族关于 $(X^2,Y^2)$ 的线性上界的逐点下确界，因此联合凹。连续延拓到半正定边界，再令 $\epsilon\downarrow0$。一次齐次性显然，与联合凹性合用便得超可加。

## 4. (1) 右侧与共同边际

对任意未归一的纯态项 $R_j=x_jx_j^*$，用第 2 节中的相位平均，取 $x_j$ 的 Schmidt 系数为 $s_i$。平均得到的乘积投影之和（带概率权）是
$$
 R_j+\sum_{i\ne h}s_i s_h\,|e_i f_h\rangle\langle e_i f_h|.
$$
再补上 $i=h$ 的正乘积项，得到 $R_j+D_{R_j}$ 可分。现在任取 $R=\sum_j R_j\succeq0$。对每个块正 $W$，用引理 3 有
$$
 \begin{aligned}
 \mathrm{Tr}\,W D_R
 &=F_{\Phi_W}(H_R,K_R)
 \ge\sum_j F_{\Phi_W}(H_{R_j},K_{R_j})\\
 &=\sum_j\mathrm{Tr}\,W D_{R_j}\ \ge-\mathrm{Tr}\,WR.
 \end{aligned}
$$
由有限维可分锥与块正锥对偶，得 (1) 右侧。这个论证也给出 $D_R-\sum_j D_{R_j}$ 可分。

若 $H_R=H_W,\ K_R=K_W$，记共同的平方根张量积为 $D$。由 (1)，
$$
 2\mathrm{Tr}\, W_-^2\le 2\,\mathrm{Tr}(D W_-)
 =\mathrm{Tr}(D|W|)-\mathrm{Tr}(DW),\qquad
 -\mathrm{Tr}(WR)\le\mathrm{Tr}(DW).
$$
相加得 (2) 首式。后两步分别使用 $\|D\|_{\rm F}=\mathrm{Tr}\,W$ 以及[基本块估计](joint-bound.md#1-联合界) $\|W\|_{\rm F}\le\mathrm{Tr}\,W$。

## 5. 最后一项取等的刚性

为说明谱界的取等情形，补充一个基本事实。若非零块正 $W$ 满足 $\|W\|_{\rm F}=\mathrm{Tr}\,W$，则它是纯态投影或纯态投影的部分转置的正倍数。

在 $H_W$ 的本征基中按第一因子分块，设 $d_i=\mathrm{Tr}\,W_{ii}$。由
$\|W_{ij}\|_{\rm F}\le\|W_{ij}\|_1\le\sqrt{d_i d_j}$ 的所有平方相加可知，每项均取等。删去零行列后，$W_{ii}=d_i f_i f_i^*$，且 $W_{ij}=\sqrt{d_i d_j}\,uv^*$，其中 $f_i,u,v$ 都是单位向量，$u,v$ 可以依赖于 $i,j$。对任意 $x$，
$$
 |x^*u|\,|x^*v|\le |x^*f_i|\,|x^*f_j| .
$$
取 $x\perp f_i$，由一个复线性空间不能是两个真子空间之并，$u,v$ 中至少一个与 $f_i$ 共线。对 $f_j$ 同理。若 $f_i,f_j$ 共线，约去一因子再连续延拓可知 $u,v$ 均与它共线，与 $\mathrm{Tr}\,W_{ij}=0$ 矛盾。因此每对 $f_i,f_j$ 正交，且 $u,v$ 忽略相位就是这两个向量的某种次序。

以 $x=\sum_i z_i f_i,\ |z_i|=1$ 在第二因子检验，第一因子上得到的矩阵除掉两侧的 $\mathrm{diag}(\sqrt{d_i})$ 后是对角为 1、非对角模长也为 1 的半正定矩阵，故秩一。于是沿任意三角形的三个有向矩阵元乘积恒为 1。每条边上的相位变量为 $\bar z_i z_j$ 或 $z_i\bar z_j$。要对独立的 $z_i$ 恒定，三条边必须采用同一种次序。因此全体边的次序一致，只有一条边时也成立。在 $z_i=1$ 时得到的常数相位矩阵亦为秩一，故可吸收入局部基。两种次序分别给出纯态投影和纯态投影的部分转置，唯一非零行的情形直接成立。
