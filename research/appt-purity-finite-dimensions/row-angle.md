# 双 qutrit 上任意两个上偏差的精确可分门槛

**定理 1。** 设 $T\succeq0$ 作用在 $\mathbb C^3\otimes\mathbb C^3$。若第一因子有某一单位方向使得 $T$ 的行压缩秩至多为一，则
$$
 \boxed{\ \tfrac12\|T\|_{\rm F} I+T\quad\text{可分}.\ }
$$
不限制 $T$ 本身的秩。

**定理 2。** 在同一空间内，设 $\alpha,\beta\ge0$，$x_1,x_2$ 为任意正交单位向量。以下三项等价。

1. $I+\alpha x_1 x_1^*+\beta x_2 x_2^*$ 为 APPT。
2. $\alpha^2+\beta^2\le4$。
3. 该算符绝对可分。

第一、二项的等价性见[纯态部分转置的反序配对](two-spikes.md#4-可分谱及尚未覆盖的范围)。任意秩至多二的 $T$ 都有定理 1 所需的压缩，见[矩阵束的论证](row-gram.md#5-与两个不等高上偏差的关系)。这里可以酉旋转 $T$ 的因子分解，不改变不同高度的两个本征值。于是定理 1 对所有酉方向适用，在圆盘内部再加上非负倍数的单位阵即可。第三项总是推出第一项。

**对偶形式。** 对每个 $3\times3$ 的块正算符 $W$，记负本征值的最大两个绝对值为 $\mu_1,\mu_2$，不足两项补零。则
$$
 \boxed{\qquad 2\sqrt{\mu_1^2+\mu_2^2}\le\mathrm{Tr}\,W.\qquad}
$$
用负本征向量及相应幅度构造 $T$，与定理 1 配对即得。该常数对所有幅度比例同时最优，取 Schmidt 系数 $(1,\cos t,\sin t)/\sqrt2$ 的纯态部分转置，其中 $0\le t\le \pi/4$。

等高边界 $\alpha=\beta=\sqrt2$ 已见 [Kocupyr 的稿件](https://hexagonmath.org/2612.02322v2) 和[两行分块法](https://isitsolved.com/journal/2612.01686/absolute-separability-for-singular-spectra-and-a-sharp-two)。本稿处理任意高度的两项。只涉及 $3\times3$ 中七个最小谱值相等的这类谱，未解决一般 APPT 与绝对可分性是否等价的问题。

本文接续 [Gram 恒等式](row-gram.md) 和[对角块分配](row-shift.md)。定理 1 在 $T=0$ 时显然，以下通过齐次性定标。证明使用可复算的有限整数检验，未经独立评审或形式化核验，不作优先权主张。

## 1. 参数与分配判据的补充

设 $T\succeq0$，$\mathrm{Tr}(T^2)=4$，且在第一行有秩至多为一的压缩。采用[分配判据第 1 节](row-shift.md#1-判据和参数)中的基与分解。只需处理 $0<p<1$ 及 $0<u\le v$。沿用记号
$$
 a=pu,\quad c=pv,\quad r=u/v,\quad L=1-c,\quad b=u+v,\quad
 J=\|C\|_\infty^2,\quad C=XY^*,\quad P=p/v .
$$
另设
$$
 s=\sqrt{4-(p+b)^2},\quad e=\frac{(p+u-v)^2}{4pv}\le \frac{L-J}{c}=e_*,
 \quad k=k_2,\quad j=1-k,\quad l=k_3
$$
其中 $k_i$ 是[前稿第 3 节](row-gram.md#3-更换后两行基)的角度参数。

下设 $I+T$ 不可分。由分配判据有 $r-e_*>13L/20$。还可以保留该证明中途的估计，得到
$$
 e<L r j,\qquad
 (1+2\sqrt L)\eta_0\ge 2c\sqrt L\ \Longrightarrow\ r\left[L(1+L/K_0)+c n\right]>L,\quad
 n=\sqrt{4-p^2-2p b}, \tag{1}
$$
其中可用
$$
 \eta_0=1-r+e+r k,\qquad
 K_0=L+\frac{2\eta_0((1+2\sqrt L)\eta_0-c\sqrt L)}{1+2c}.
$$

具体地，取[分配判据第 2 节](row-shift.md#2-对角块需要满足什么条件)中的 $\delta$。因 $pu w_2w_2^*\succeq aE-XX^*$ 且 $\|w_2\|^2=j$，只需考虑 $0<t=\delta/a\le j$。记 $d=r(1-t)$，则 $1-r+e_*+d\ge\eta_0$。这里需注意，前稿只在 $r-e_*\le13L/20$ 时选定了 $\sigma$。要在更大的范围里用 (7)，还需要检查前稿第 3 节中的 $s$（此处记作 $s'$）的上界。取 $B=1+2\sqrt L$。当 $B\eta_0\ge2c\sqrt L$ 时，用 $\eta=1-r+e_*+d\ge\eta_0$ 和 $n_2\le2\sqrt L$ 得 $s'=c n_2/(\eta B)\le1$，所以 $s'+B\le2+2\sqrt L$。前稿的 $K=1-\delta+\eta(2B\eta-c n_2)/(n_2 n_3)$ 满足 $K\ge K_0$，因为 $1-\delta\ge L$，$n_2 n_3\le2-J\le1+2c$，且括号非负。

若 $e_*\ge Lrt$，则 $J\le L(1-\delta)$，在第 3 行取 $D_3=cI$ 即可，故 $e\le e_*<Lrt\le Lrj$。在 $(1+2\sqrt L)\eta_0\ge 2c\sqrt L$ 时沿用前稿的 (6)、(7)，不可分性要求
$$
 Lrt-e_* > t\theta(L-ce_*-c n_3 d),\qquad
 \theta=K/(K+J),\quad n_3=\|Y\|_\infty^2\le n.
$$
用 $e_*\ge t\theta c e_*$，再用 $d\le r$ 及 $1/\theta\le 1+L/K_0$，即得 (1)。

## 2. 保留非对角块的方向

取任意单位向量 $R,S$，记
$$
 x=|R^*U_2|^2,\quad z=|S^*U_3|^2,\quad
 \sigma=|S^* w_2|^2,\quad \tau=|R^* w_3|^2 .
$$
这里 $U_i,w_i$ 如 [Gram 稿第 3 节](row-gram.md#3-更换后两行基)。令
$$
 A=X^*RR^*X,\quad B=Y^*SS^*Y,\quad K=X^*X+Y^*Y,\quad D=K-A-B .
$$
有 $D\succeq0$。记 $U=u x+v z,\ W=b-U$。下界为
$$
\begin{aligned}
 \Delta&=\|K\|_{\rm F}^2-4|R^* C S|^2\\
 &\ge\max\left\{(b-2u x)^2,(b-2v z)^2,
 (u x-v z)^2+W^2\left(1+\frac{2U}{W+s}\right)\right\}. \tag{2}
\end{aligned}
$$
分母为零时含分母的整项按连续延拓取零。前两项见 [Gram 稿第 2 节](row-gram.md#2-对单个矩阵元保留方向信息)。第三项使用
$$
 \Delta=\|A-B\|_{\rm F}^2+\|D\|_{\rm F}^2+2\mathrm{Tr}(D(A+B)).
$$
设 $D$ 的第一列为 $(W,h)^t$，其中 $h$ 可以是列向量。若 $W=0$，结论直接成立。否则 $D$ 不小于由这一列产生的秩一矩阵除以 $W$。$A+B$ 的左上角为 $U$，删去第一行列所得的压缩的算符范数不超过 $s$，因为它被 $K$ 的对应压缩控制，后者的 Frobenius 范数至多为 $s$。于是
$$
 \Delta\ge (ux-vz)^2+W^2+2\|h\|^2+
 2\left(\sqrt{WU}-\sqrt{s/W}\,\|h\|\right)_+^2 .
$$
对 $\|h\|$ 取最小值得 (2)。

由 Gram 稿的构造，原方向已经半正定。若不可分，则存在 $R,S$ 使部分转置方向的检验失败。因 $4(1-|R^*CS|^2)=p^2+2pb+\Delta$，写
$$
 H=r(1-\sigma)+1-\tau+c r \sigma\tau,\qquad X_0=rx,\quad Y_0=z,
$$
由 (2) 可得
$$
 H < X_0-\frac{(P-1-r+2X_0)^2}{4P},\qquad
 H < Y_0-\frac{(P-1-r+2Y_0)^2}{4P}. \tag{3}
$$
第三条下界给出
$$
 H<\frac{X_0+Y_0}{2}\left(1-\frac{p}{s+b+U}\right). \tag{4}
$$
事实上对任意实数 $q$，将 $W^2(1+2U/(W+s))$ 下界为
$2qpW-q^2p^2(1-2U/(s+b+U))$，在 (2) 的第三项里再丢掉 $(ux-vz)^2$，取 $q=1$ 即得 (4)。这是二次式配方，分母退化时同样可取极限。

## 3. 当 $L\le 1/256$ 时的排除

仍假设不可分。记
$$
 A_0=1-p,\qquad m=1-v,\qquad D_0=2-p-b .
$$
于是
$$
 a=L-A_0^2-pD_0,\quad A_0=L-pm,\qquad p+u-v=2m-D_0 .
$$
先设 $L\le1/256$。本节有限小数均为精确有理数。由 $r\le L/c$ 得 $\eta_0\ge1-r>0.99$，所以 (1) 适用，且 $K_0>1/2$。又 $A_0\le\sqrt L,\ p\ge15/16$，有
$$
 n=\sqrt{(1+A_0)^2+2p D_0}\le1+A_0+p D_0 .
$$
代入 (1)，得到
$$
 p D_0(1-a)< A_0(a-A_0)+r L(1+2L).
$$
用 $A_0(a-A_0)\le L^2/4$ 得 $D_0\le 1.5 L^2$。用 $A_0(A_0-L)<r L(1+2L)\le1.02 L^2$ 得 $A_0\le1.7L$。特别地
$$
 p\ge0.99,\quad 0.98 L\le a\le L,\quad u,r\le 1.01L,\qquad
 s\le2.45L . \tag{5}
$$

令 $y=1-x,\ D_1=1-\tau$。由 (3) 的第一式，
$$
 c(1-a\sigma)D_1+a y+(m-D_0/2-u y)^2<a L\sigma . \tag{6}
$$
有 $\sigma\le j$，$\tau\le1-l$。利用 $|U_2^*w_3|^2=(1-p h_3)h_2\le h_2$，其中 $h_i=|f^* U_i|^2$，得到
$$
 \sqrt{\alpha}\le\sqrt y+\sqrt{D_1},\qquad
 \alpha=1-h_2=\frac{A_0 j}{1-pj}.
$$
这是对 $\sqrt{I-w_3w_3^*}$ 作用于 $U_2$ 的三角不等式，先把 $U_2$ 分解到 $R$ 和 $R^\perp$ 上。

因 $m\le L/p$，将 (6) 中的平方下界为 $(m-D_0/2)^2-2(L/p)u y$，利用上式和加权 Cauchy–Schwarz 可得
$$
 (m-D_0/2)^2 + a(1-4L)\alpha < a L\sigma . \tag{7}
$$
具体地，$y$ 的系数还至少为 $a(1-2L/p^2)$，$D_1$ 的系数至少为 $c(1-a)$。两个系数倒数之和乘以 $a$，至多为 $(1-2L/p^2)^{-1}+a/[c(1-a)]\le(1-4L)^{-1}$，在 (5) 的范围内直接交叉相乘可验。

下面证明 $m\le 11L^2$。只需考虑 $m>0$。注意
$$
 aL-(m-D_0/2)^2
  = A_0 v(L+m)-A_0^2 L+(m-pL)D_0-D_0^2/4\le A_0 v(L+m).
$$
这里 $m-pL=A_0(L-v)\le0$。用 (7)、$\sigma\le 1-k$ 得
$$
 L k+(1-4L)\alpha < 2.1 A_0 .
$$
故 $k>0.3$，否则 $(1-4L)j/(1-pj)>2.1$。置 $M=m/L$，$\delta_0=D_0/(2L)\le0.75L$。由 (7) 得
$$
 \frac{(M-\delta_0)^2}{j}+
 \frac{(1-4L)(1-pM)}{1-pj}<1 .
$$
于是 $M<0.85$，再用 Cauchy–Schwarz 得
$$
 \sqrt p\,(M-\delta_0)+\sqrt{1-4L}\sqrt{1-pM}<1 .
$$
由 $1-\sqrt{1-pM}\le0.73M$ 和 $1-\sqrt{1-4L}\le2.03L$ 可得 $M<11L$。这完成所需估计。

现在对 $m$ 的两种符号都有 $A_0\ge L(1-11L)$。由 (7) 得
$$
 \sigma/j\ge1-15L,\qquad p j\le15L .
$$
由 (6) 得 $l\le D_1\le aLj/[c(1-a)]\le1.02L^2j$。按 Gram 稿的恒等式，记
$$
 F=\frac{1-p}{(1-p+p k)(1-p+p l)}\le(1-pj)^{-1}\le1.1,
 \qquad |U_3^* w_2|^2=F l .
$$
将 $S$ 分解到单位向量 $w_2/\sqrt j$ 及其正交补，得到
$$
 \sqrt z\le\sqrt{F l/j}+\sqrt{1-\sigma/j}\le4\sqrt L .
$$
最后 $H\ge r(1-Lj)\ge0.97L$，而 $X_0+Y_0\le17.01L$。由 (5) 和 $b\le1+A_0$，
$$
 1-\frac{p}{s+b+U}\le24 L .
$$
这里用到 $v\le2-p\le1+1.7 L$ 及 $U\le u+16v L$。于是 (4) 给出 $H<205L^2$，矛盾。

## 4. 检验范围与额外排除式

以下设 $L>1/256$。仍由 (6) 得到必要条件。本节先按 $u\le v$ 排序，后面会明确哪些步骤交换两行后也能使用。

把 (6) 中的平方展开，用 $(2m-D_0)/p=(P+r-1)/P$，得到
$$
 aLk+c(1-aj)D_1+\frac aP[(1-r)y+r y^2]
 < aL-(m-D_0/2)^2\le 2A_0 v L . \tag{8}
$$
这里 $A_0,m,D_0,y,D_1$ 的定义与第 3 节一致，不需要 $L$ 小。第一步用了 $\sigma\le j$。第二步由恒等式
$$
 aL-(m-D_0/2)^2=
 2 A_0 vL - A_0^2(v^2+L)+A_0(L-v)D_0-D_0^2/4
$$
及 $(L-v)^2\le v^2+L$ 得到。这个差同样等于 $aL-ce$。

**交换两行时的处理。** 因 $D_1\ge l$，(8) 左端至少为 $aLk+c(1-a)l$，且 $c(1-a)\ge aL$。故 $e<Lr(1-l)$ 也成立。并且
$$
 a L-(p+u-v)^2/4=c(1-a)-(p+v-u)^2/4 .
$$
对等式右侧用上一段同一估计可得 $c(1-a)l< 2A_0 u(1-a)$。因此不论是否交换两行，只要按所选顺序重新计算所有符号，均有
$$
 2(1-p)> p r k. \tag{9}
$$
若交换了两行，(8) 中含有 $(1-r)y$ 的项不再保证非负，后面的两个直接推论只在原顺序下使用。

**原顺序下的两个推论。** 对 $\alpha=A_0j/(1-pj)$，有 $\sqrt\alpha\le\sqrt y+\sqrt{D_1}$。设 $r<1$，将 (8) 左边只保留 $y,D_1$ 的一次项。用加权 Cauchy–Schwarz，再约去 $A_0$，得到
$$
 2L(1-pj)\,[P(1-aj)+r(1-r)]>pr(1-r)(1-aj)j . \tag{10}
$$
当 $r=1$ 该式直接成立。其次，由 (9) 得 $\alpha\ge r j/(r+2)$，又有 $\alpha^2\le 8(y^2+D_1)$。在 (8) 左边只保留 $y^2,D_1$ 的项，得
$$
 \min\{r^2,\ P(1-aj)\}\,p r^2 j^2 < 16(1-p)L(r+2)^2 P . \tag{11}
$$

**角度及上界。** $F$ 仍按第 3 节定义。由 [Gram 稿第 4 节](row-gram.md#4-一个保证部分转置半正定的角度条件)，只需处理 $F>1$。写 $l=j h$，则 $0\le h<(1-p)/(1-pj)$。以下用 $\mu\in[0,1]$ 将 $h$ 写作
$$
 h=\mu\,\frac{1-p}{1-pj},\qquad Z=\frac{1-\mu}{1-pj(1-\mu)},\qquad F=1+pjZ .
$$
因 (6) 本身对交换后的次序仍成立，以下各式都可用在两种次序下（参见 (2)、(3) 的对称性）。先用 $D_1\ge l$，再只保留 $y,D_1$ 项应用加权 Cauchy–Schwarz，得到
$$
 h(1-aj)<rL,\qquad G=\frac{(1-p)(1-aj)}{(1-pj)(1-aj+r)}
                  < L\sigma/j\le L. \tag{12}
$$
因此，按第 3 节对 $S$ 作正交分解的一步，有
$$
 z\le z_*=\min\{1,(\sqrt{1-G/L}+\sqrt{F h})^2\}.
$$
取 $B_*\ge s+b+v(r+z_*)$，特别地 $B_*\ge s+b+U$。由 (4) 和 $H\ge r(1-Lj)$ 还要有
$$
 (r+z_*)(B_*-p)>2 r(1-Lj)B_* . \tag{13}
$$

## 5. 同时消去两个方向

本节允许任一行次序。记 $T_0=1+r$。取任意 $w>0$，$B_*$ 如上，假定 $\lambda=pw/B_*\le1$。令
$$
 J_0=\frac{(1-w)(2T_0-P-wP)}4 .
$$
在 (2) 中对前两项分别用 $q^2\ge 2wpq-w^2p^2$，对第三项用 (4) 下方所述的配方，参数取 $w$。与第 2 节的推导一样，得到
$$
 H<J_0+wX_0,\quad H<J_0+wY_0,\quad
 H<J_0+w(1-\lambda)(X_0+Y_0)/2 . \tag{14}
$$
对 $0\le\beta\le1$ 记 $\beta_0=\min(\beta,1-\beta)$。将三个式子以 $1-\beta-\beta_0,\ \beta-\beta_0,\ 2\beta_0$ 加权，给出
$$
 H<J_0+w(1-\beta-\lambda\beta_0)r x+w(\beta-\lambda\beta_0)z .
$$
另一方面 $\sigma\tau\ge\sigma+\tau-1$，所以
$$
 H\ge T_0-r c-r(1-c)\sigma-(1-r c)\tau . \tag{15}
$$

取实数 $\omega,\xi$，使得
$$
\begin{aligned}
 w&=1+p j\omega>0,\qquad M=1+p\xi>0,\\
 D&=(T_0-P)/2-pj\omega P/4,\qquad B=rv(1-h)+\omega D-\xi h,\\
 d_2&=M l,\qquad d_3=r k+pjB>0 .
\end{aligned}
$$
令
$$
 q_2=r(1-c)j+d_2,\qquad q_3=(1-r c)(1-l)+d_3,\qquad
 A_*=\frac{q_2 M}{M+r(1-c)F},\qquad
 C_*=\frac{q_3 d_3}{r[d_3+(1-r c)F k]}.
$$
则 $q_2+q_3=T_0-r c-J_0$，并且
$$
 r(1-c)\sigma + A_* z\le q_2,\qquad
 (1-rc)\tau + C_* r x\le q_3 . \tag{16}
$$
事实上 $q_2 I-r(1-c)w_2w_2^*$ 在 $w_2$ 方向有本征值 $d_2$，其余为 $q_2$。当 $l>0$ 时正定，其逆在 $U_3$ 上的二次型为 $[1+r(1-c)Fl/d_2]/q_2=1/A_*$，因为 $|U_3^*w_2|^2=F l$。所以可扣除 $A_*U_3U_3^*$，用 $S$ 测试即得第一式。当 $l=0$ 时 $U_3\perp w_2$ 且 $A_*\le q_2$，仍成立。第二式完全相同，利用 $|U_2^*w_3|^2=F k$。

因此，若有
$$
 (1+\lambda)A_*+(1-\lambda)C_*\ge w(1-\lambda),\qquad
 (1-\lambda)A_*+(1+\lambda)C_*\ge w(1-\lambda), \tag{17}
$$
即得矛盾。为看清这一点，若 $A_*\le C_*$ 且 $\lambda<1$，取 $\beta=\min(1/2,A_*/[w(1-\lambda)])$。则 $A_*\ge w(\beta-\lambda\beta_0)$，(17) 给出 $C_*\ge w(1-\beta-\lambda\beta_0)$。若 $A_*> C_*$，交换两者并用 $1-\beta$。若 $\lambda=1$，取 $\beta=1/2$。合并 (15)、(16) 可见，$H$ 至少为 (14) 加权所得的严格上界。

## 6. 证书与复算

### 6.1. 避免两个小量相减

为了在 $p$ 或 $j$ 很小时仍能判定符号，把 (17) 先代数化简。记
$$
\begin{aligned}
 U_0&=(r+h)/T_0,\qquad V_0=1-jU_0,\qquad d=d_3,\\
 A_1&=\frac{(\xi h-rv)M+rU_0(\xi+v-jLZ)}{M+r L F},\\
 N_1&=B(d+V_0-c r(1-jh))+r k[rv(h-U_0)-V_0 Z(1-r c)],\\
 D_1'&=r[d+(1-r c)F k],\qquad C_1=N_1/D_1'.
\end{aligned}
$$
由 $F=1+pj Z$ 和 $d=r k+pj B$，通分后得到
$$
 A_*=jU_0+pj A_1,\qquad C_*=V_0+pj C_1 .
$$
例如第二式通分时用到 $q_3=T_0V_0+p[j B-rv(1-l)]$。令 $Q=B_*(A_1-\omega)+p w\omega$。将 (17) 分别乘以 $B_*D_1'/(pj)$ 和 $B_*D_1'/p$，移到左边即得
$$
\begin{aligned}
 (Q+p w A_1+2wU_0)D_1'+(B_*-pw)N_1&\ge0,\\
 [j(Q-p w A_1)+2wV_0]D_1'+j(B_*-pw)N_1&\ge0 .
\end{aligned}\tag{18}
$$
所有实际需要的点上 $p,j,r,d$ 严格为正。检验时允许长方体接触这些变量的零平面。当区间无法直接证明 $d>0$ 而 $B>0$ 时，使用 $d=rk+pjB$。

### 6.2. 长方体如何覆盖参数

[复算程序](row-angle-check.cpp) 使用五个坐标。第三坐标总是交换前的 $r$。先取下表三类区域。第 0、1 类只需覆盖 $L>1/2$，第 2 类覆盖 $1/256\le L\le1/2$。

| 类别 | 第一坐标 | 第二坐标 | 还原关系 |
|---|---|---|---|
| 0 | $P\in[0,1]$ | $v\in[0,2]$ | $p=Pv$ |
| 1 | $P\in[1,4]$ | $p\in[0,1]$ | $v=p/P$ |
| 2 | $L\in[1/256,1/2]$ | $p\in[1/4,1]$ | $v=(1-L)/p$ |

这里 $v\le2$，且 $r-e>0$ 给出 $P<(1+\sqrt r)^2\le4$。类别 2 的 $c\ge1/2$ 要求 $p\ge1/4$。

* 程序的模式 0、1、2 分别处理上述三类中 $l<1/2$ 的部分。按原顺序，第三至第五坐标为 $r,k,\mu\in[0,1]$。
* 模式 3、4、5 处理 $l\ge1/2$ 的部分。由 (12) 得 $l<r(1-k)$，所以原来的 $r>1/2$。第三坐标取 $[1/2,1]$。交换两行，第四坐标取交换后的 $k\in[1/2,1]$，第五坐标为交换后的 $\mu\in[0,1]$。此时新 $r$ 是原来的倒数，新 $v$ 是原来的 $u$。程序在交换后还检查原来的 $l<r(1-k)$，用新符号即 $1-j h>r k$。

每个长方体先用第 1 节的约束、(8) 至 (13) 的推论及参数范围排除。程序中的 $e4$ 是原顺序下的 $4Pe$。在交换之前，(1) 的第一式以 $4Prj L>e4$ 检验，这里 $j$ 可取任一顺序下的值，由第 4 节对交换的说明可知。只有模式 2 使用 (1) 的第二个排除式，在整个长方体上满足其前提时才使用。模式 3 至 5 不使用 (10)、(11)。其余条件不需要每项都检验，只要有一项严格必要条件被排除就可以停止处理该盒。

为方便检查边界，所有排除式都按严格方向检验。例如条件要求某个量为正时，只有其上界严格小于零才据此排除。若还不能排除，程序试取有理数对 $\omega,\xi$，用 (18) 检验，要求两项的区间下界均严格为正。$B_*$ 取 $s+b+v(r+z_*)$ 在当前长方体上的向上舍入界。试取失败时，将按权重计最长的一条边在中点等分。证明只用到每次成功检验时所取的有理数对，无须证明候选集在每一点都包含最优选择。达到深度上限仍未通过的长方体会导致整个复算失败。

### 6.3. 数值表示

每个量保留在标准化盒子上的仿射式及误差界
$$
 2^{-40}\left(u+\sum_{i=1}^5 l_i t_i+[-e',e']\right),\qquad |t_i|\le1,
$$
式内的常数、系数和误差半径均为整数。程序中的 $e'$ 存在成员变量 $e$ 中。两数相乘时保留常数项与线性项，误差包括各项舍入、常数乘另一数的误差，以及两个非常数部分半径的乘积。除法只在分母的下界为正时使用，先选一个一次近似 $q$，再用分子减去分母乘 $q$ 的绝对值上界除以分母下界包住误差。平方根的最终上下界用整数平方比较。

程序用 64 位整数储存系数和 128 位整数处理中间乘积。每次有效操作后的常数绝对值加半径最多为 $2^{59}$。乘法先检查两个该上界的乘积，除法单独检查商的系数及余项。越界或分母下界不够时该次检验不产生肯定结论。浮点运算仅用于为整数平方根提供初值及挑选候选有理数，选中后要通过完整的整数检验。

在本目录下，可用支持 128 位整数的 C++20 编译器复算。

~~~sh
clang++ -std=c++20 -O3 row-angle-check.cpp -o /tmp/appt-row-angle-check
/tmp/appt-row-angle-check
~~~

六个区域均通过。此次计算有 5,819,842 个叶盒，最大二分深度为 69，见[输出](row-angle-check.txt)。不同平台选择候选数对的顺序可能影响计数。每个叶盒或排除了必要条件，或给出了 (18) 的证书，均与不可分的假设矛盾。结合第 3 节和前两篇的其余范围，得到本文定理。
