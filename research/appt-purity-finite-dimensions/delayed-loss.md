# 在完全图之外使用全部外围顶点

本文加强[图损失定理](graph-loss.md)，并相应扩大[精确最优谱定理](linear-optimizer.md)的适用区间。关键是将完全图放在权重序列中部，留给外围顶点的不只是在它之前的权重。结果使每个尺度的平方和增长由更靠近终点的尺度控制。本文为书面推导，未经独立评审或形式化验证，不作优先权主张。对数均为自然对数。

## 1. 结论

令 $R=\binom m2,\ v_1\ge\cdots\ge v_R\ge0$。假设任意将这些权重放到 $m$ 个顶点的所有无向边上，所得对称零对角矩阵的最大本征值都至多为 1。则
$$
 \boxed{\displaystyle
 \liminf_{m\to\infty}\frac{\log m}{\log\log m}
  \left(1-\sum_{j=m}^{R}v_j^2\right)\ \ge\ 8.}
 \tag{1}
$$
这是对任意权重列成立的一致估计。

令 $\rho=n/m,\ N=mn$，记 $V_{\mathcal C}=N^2(P_{\mathcal C}-1/N)$，$P_{\mathcal C}$ 表示相应类别的最大纯度。这带来以下两个结论。

* 对任意固定 $C<4$，在 $1\le\rho\le C$ 且 $m\to\infty$ 时，
  $$
  (32-o(1))\frac{\log\log m}{\log m}
    \le8-V_{\rm APPT}\le8-V_{\rm AS}
    \le O\!\left(\frac{(\log\log m)^3}{\log m}\right). \tag{2}
  $$
  右端来自[随机分层](random-layers.md)。
* 对任意 $0<\epsilon<32$，对所有充分大的 $m$ 及
  $$
    \rho\ge4-(32-\epsilon)\frac{\log\log m}{\log m}, \tag{3}
  $$
  [长宽比稿](linear-optimizer.md#1-定理)的定理 1 和定理 2 都成立，包括两个最大纯度精确相同、所有取等谱的刻画以及在 $n=o(m^2)$ 时的第二项。没有给出可用的起始维数。

## 2. 旧估计与新的前缀和界

记
$$
 P_i=\sum_{j\le i}v_j,\qquad
 d_i=1-\sum_{j=m}^i v_j^2\quad(m-1\le i\le R),\qquad d=d_R.
$$
直接引用[图损失证明第 2 至 4 节](graph-loss.md)。所有 $d_i$ 都正。只需考虑 $d\to0$ 的序列。在这些序列上有以下事实。

1. 任意固定 $c>1$ 有 $d_{\lfloor cm\rfloor}\to1$。任意固定 $0<c<1$ 有 $d_{\lfloor cR\rfloor}/d\to1$。后一结论可由该稿 (3) 及 (8) 得到，先固定小的 $\eta$，对 $cR$ 至 $(1-\eta)R$ 求倒数增量和，总和为 $O_{c,\eta}(1)$，然后令 $\eta\downarrow0$。
2. 若 $m\le i\le R/2$ 且 $d_i\to0$，则 $i/m\to\infty$，对每个固定 $0<c<1$ 有 $d_{\lfloor ci\rfloor}/d_i\to1$ 和 $\sqrt i\,v_{\lfloor ci\rfloor}=o(1)$。这些结论也适用于比例趋于正常数的下标，只要取整后仍在相应范围内。
3. 对 $m\le i\le R/2$ 有 $\sqrt i\,v_i\le3d_i$。在 $d_i\to0$ 时还有 $P_i\le(1/\sqrt2+o(1))\sqrt i\,d_i$。

设 $m\le i\le b_0=\lfloor R/64\rfloor$。任意固定 $3/4<\alpha<1$，令
$$
 q=\lfloor\alpha\sqrt{2i}\rfloor,\qquad h=q(q-1)/2,\qquad
 T_\alpha(i)=q(m-q)+h,\qquad l=i-h .
$$
有 $T_\alpha(i)\le R/2$、$T_\alpha(i)>i$ 以及 $T_\alpha(i)\asymp\sqrt{iR}$，对充分大 $m$ 一致成立。取 $q$ 个点作中心，用第 $l+1$ 至 $i$ 项填满它们之间的完全图。从前 $T_\alpha(i)$ 项中删掉该段，把剩下的按降序分成 $m-q$ 组，各 $q$ 项。每组对应一个外围顶点与中心的连边。略去其余边。

像图损失证明 (4) 一样，压到中心常数单位向量及每个外围顶点，取单位阵减去压缩矩阵的 Schur 补。每组的和的平方除以 $q$ 至少覆盖后一组的平方和。由于 $q<m$，删段后的序列中原下标 $\ge m$ 的项除至多前 $q$ 个位置外都被覆盖。若有原下标 $\ge m$ 的保留项落到前 $q$ 位，则必有 $l<q$，而 $l/i\to1-\alpha^2>0$，对充分大 $m$ 不会出现这种情况。故
$$
 d_{T_\alpha(i)}
 \ge \left(2/q-v_{l+1}\right)(P_i-P_l).
 \tag{4}
$$
此式中的平方和扣除了对完全图段的重复要求，对该段用 $\sum_{j=l+1}^{i}v_j^2\le v_{l+1}(P_i-P_l)$ 即可。

因此在 $d_i\to0$ 的子列上，
$$
 P_i-P_l\le(\alpha/\sqrt2+o(1))\sqrt i\,d_{T_\alpha(i)}. \tag{5}
$$
这里只对差值作估计。下一步将从所需区间的左端开始累计，无须控制更早的权重。

## 3. 用幂函数控制全部剩余量

反设存在固定 $\gamma>0$，沿某子列有
$$
 d\le(8-\gamma)\frac{\log\log m}{\log m}.
$$
取足够小的固定 $\xi>0$ 使 $(1+\xi)^2(8-\gamma)<8$。置
$$
 D=(1+\xi)d,\quad \beta=(1+\xi)D/8,\qquad E(i)=D(R/i)^\beta .
$$
由于 $\log(R/m)\le\log m$，有 $E(m)=o(1)$。在 $b_0\le i\le R$ 有 $d_i\le d_{b_0}=(1+o(1))d<D$，但 $d_m\to1$。取最大的 $r$ 使 $m\le r<b_0$ 且 $d_r>E(r)$。对 $r<i\le b_0$ 便一致有 $d_i\le E(i)=o(1)$。同样
$$
 d_{T_\alpha(i)}\le E(T_\alpha(i))\le(1+o(1))D(R/i)^{\beta/2},
$$
因为 $T_\alpha(i)>i$ 且 $T_\alpha(i)\asymp\sqrt{iR}$。设 $p=(1-\beta)/2$，$H_0=D R^{\beta/2}$。式 (5) 给出
$$
 P_i-P_l\le(\alpha/\sqrt2+o(1))H_0 i^p .
$$
若 $l>r$，就在 $l$ 继续，直到下一下标不超过 $r$，末段只取需要的部分。各次下标比至多为 $1-\alpha^2+O(m^{-1/2})$。因此
$$
 U_i:=P_i-P_r\le C H_0 i^p,\qquad
 C=\frac{\alpha}{\sqrt2(1-\sqrt{1-\alpha^2})}+o(1).
 \tag{6}
$$
所有 $o(1)$ 都在该区间上一致，包括递推次数不固定的情形，因为累加的是几何级数上界。以下取固定的 $\alpha$ 足够接近 1，使 $2C^2<1+\xi/2$ 对充分大的 $m$ 成立。

设 $H=\sum_{i=r+1}^{b_0}v_i^2$。将 $U_i-U_{i-1}$ 与 $v_i$ 相乘，分部求和，用 (6) 及 $v_i$ 非增，得
$$
 H\le C H_0\left((r+1)^p v_{r+1}
           +\sum_{i=r+2}^{b_0}v_i(i^p-(i-1)^p)\right).
$$
首项中由 (5) 及 $h(i)\sim\alpha^2 i$ 可知
$v_{r+1}=O(H_0(r+1)^{p-1})$，因为所用完全图段的平均不小于末项。后一项用 $i^p-(i-1)^p\le p(i-1)^{p-1}$、Cauchy–Schwarz 及两倍乘积不超过平方和，得
$$
\begin{aligned}
 H &\le O(H_0^2 r^{-\beta})
     + C H_0 p\sqrt{H\sum_{j=r+1}^{b_0-1}j^{-1-\beta}},\\
 H &\le O(H_0^2 r^{-\beta})
     + C^2 H_0^2p^2\frac{r^{-\beta}-b_0^{-\beta}}{\beta}.
\end{aligned}
$$
第二行也可直接用递减函数在 $[r,b_0]$ 上的积分界。于是
$$
 d_r=d_{b_0}+H\le
 (1+o(1))d+O(D E(r))+
 \frac{8 C^2 p^2}{1+\xi}\big(E(r)-E(b_0)\big).
$$
最后一项的系数至多 $(1+\xi/2)/(1+\xi)<1$。又 $d/E(b_0)\le 1/(1+\xi)$，故充分大时 $d_r<E(r)$，矛盾。这证明了 (1)。

## 4. 转到纯度

在[长宽比稿第 3 节](linear-optimizer.md#3-排除中段较窄的极限)中取 $v_i=x_i+y_i$。式 (7) 的最后一项现在可直接换为
$$
 d\ \ge\ (8-o(1))\frac{\log\log m}{\log m}.
$$
其后证明 $B=O(d)$ 和 $S/m=o(1)$ 的部分不变，那里只需 $1/m=o(d)$。若 $B\to0,\ d\to0$，在该稿的符号下仍有
$$
 G_{\max}\le 8-4d+o(d)
       \le8-(32-o(1))\frac{\log\log m}{\log m}.
$$
因此在 (3) 的范围内与 $G_{\max}\ge \rho+4-O(m^{-1/2})$ 矛盾。该稿排除 $0<\lim B<1$ 只用到 $\liminf\rho\ge4$，第 4 至 6 节余下论证同样只需这个下界及 $B\to1$，故精确公式和第二项结论都保留。在 $1\le \rho\le C<4$ 时用该稿第 7 节的同一论证即得 (2) 左端，因为此时 $G_{\max}$ 有界，换为 $V_{\rm APPT}$ 的代价为 $O(1/N)$。

式 (2) 两端相差至多常数乘 $(\log\log m)^2$。更精确的误差与相变位置仍有待确定。

[带折点的标号分布](entropy-layers.md)进一步改进了式 (2) 的右端。
