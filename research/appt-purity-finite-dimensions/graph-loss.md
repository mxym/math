# 任意边排列下，星形以后至少有一个对数级的平方和损失

本文给出一个有限加权图问题的渐近上界，以及它在 APPT 最大纯度相变中的应用。思路来自仓库的[逐行排列](../appt-multilevel-counterexample/SHARP_ASYMPTOTIC.md)和[完全图加外围的构造](../appt-multilevel-counterexample/OPTIMAL_HIERARCHY.md)。这里处理任意降序权重，没有预设层数或层间比例。书面研究稿，未经独立同行评议或形式化验证。对数均为自然对数。

## 1. 图论定理

令 $R=\binom m2$，$v_1\ge\cdots\ge v_R\ge0$。将这些权重任意放在 $m$ 个顶点的所有无向边上，记所得对称零对角矩阵为 $A$。假设对每一种放法都有 $\lambda_{\max}(A)\le1$。则
$$
 \boxed{\displaystyle
 \liminf_{m\to\infty}\ (\log m)\left(1-\sum_{i=m}^R v_i^2\right)\ \ge 8 .} \tag{1}
$$
此式对任意一列这样的权重成立，因而是一致界。没有断言常数 8 最优。将最大的 $m-1$ 项放在同一顶点上可见它们的平方和至多为 1。于是全部权重的平方和至多为 $2-(8-o(1))/\log m$。

记 $d_r=1-\sum_{i=m}^r v_i^2$，$d_{m-1}=1$。先证明以下两类不等式。

## 2. 逐行排列与尾部

将上三角逐行填入降序权重。矩阵非负，故算符范数也至多为 1。记 $b_j$ 为第 $j$ 行上三角的最小值，$b_m=0$，$a_j$ 为顶点加权度除以 $\sqrt m$，$w_j=\sqrt m\, b_j$。于是
$$
 \sum a_j^2\le1,\qquad a_j\ge(1-1/m)w_j.
$$
第 $j+1$ 行的上三角平方和 $e_{j+1}$ 至多为
$$
 (m-j-1)b_j^2\le\frac{m(m-j-1)}{(m-1)^2}a_j^2 =: c_j a_j^2,\quad 1\le j\le m-2.
$$
$c_j<1$，故所有 $d_r>0$，而且
$$
 d_R\ge\sum_{j=1}^{m-2}(1-c_j)a_j^2 .\tag{2}
$$

以下只需考虑 $d_R\to0$ 的子列。另有 $e_{j+1}\le w_j a_{j+1}$，这是把该行的每个权重乘以上界 $b_j$ 后求和。由 Cauchy–Schwarz，
$$
 1-d_R\le(1-1/m)^{-1}\sqrt{1-a_1^2}.
$$
所以 $a_1=o(1)$，从而 $\sqrt m\,v_m=o(1)$。对每个固定的 $C>1$，$d_{\lfloor Cm\rfloor}\to1$。

若 $r\ge cR$，其中 $0<c<1$ 固定，则 $r$ 之后的边至少在第 $(c/3)m$ 行。由 (2) 可知 $d_r=O_c(d_R)$。而对
$r_\epsilon=\lfloor(1-\epsilon)R\rfloor$，$0<\epsilon<1/16$ 固定，在这些边所在的行有 $j\ge(1-\sqrt\epsilon)m-O(1)$，因为还剩下的完整行构成一个完全图。于是 $c_j\le\sqrt\epsilon+o(1)$，由 (2) 得
$$
 d_{r_\epsilon}\le\frac{d_R}{1-\sqrt\epsilon-o(1)}. \tag{3}
$$

## 3. 完全图与外围顶点

设 $m\le r\le R$，取 $2\le q\le m$，记 $h=q(q-1)/2,\ k=\lfloor(r-h)/q\rfloor,\ l=kq$。要求 $k\ge1,\ k+q\le m$。把前 $l$ 项按顺序分成 $k$ 组，每组 $q$ 项，分别用作一个外围顶点与同一组 $q$ 个中心顶点的连边。再把第 $l+1$ 至第 $l+h$ 项放到中心完全图上。其余边可忽略，因为非负。压缩到中心的常数单位向量和各个外围顶点坐标，取单位阵减压缩矩阵的 Schur 补，得
$$
 1\ \ge\ \frac2q\sum_{i=l+1}^{l+h}v_i+
 \sum_{j=1}^k \frac1q
       \left(\sum_{i=(j-1)q+1}^{jq}v_i\right)^2 . \tag{4}
$$
后面每组的平方和不大于前一组的和的平方除以 $q$。又 $q<m$，故第二项至少覆盖 $\sum_{i=m}^{l}v_i^2$，空和按零计。记 $P_r=\sum_{i=1}^r v_i$。后面不足 $q$ 项的平均不超过完全图那段的平均，所以
$$
 d_r\ \ge\
 \left(\frac{2h}{q(r-l)}-v_{l+1}\right)(P_r-P_l).
 \tag{5}
$$
即使 $l<m$，把部分本无需扣除的平方也扣了，仍是合法下界。

先取 $q=\lfloor\sqrt r\rfloor$，限于 $m\le r\le R/2$。当 $m$ 充分大，$q+k=(3/2+o(1))\sqrt r\le m$，$l=(1/2+o(1))r$。任取前 $l+1$ 项中的一个最大完整完全图并用常数向量检验，得
$v_{l+1}\le1/(\sqrt{2(l+1)}-2)$，这里只需用 $\lfloor\sqrt{2(l+1)}\rfloor$ 个顶点。因此 (5) 括号至少为 $(1-o(1))/\sqrt r$，而 $P_r-P_l\ge(r-l)v_r$。于是对该段全部 $r$ 一致有
$$
 \sqrt r\,v_r\le 3d_r,\qquad
 0\le d_r^{-1}-d_{r-1}^{-1}=\frac{v_r^2}{d_r d_{r-1}}\le \frac9r .\tag{6}
$$

## 4. 小剩余量下的前缀和

固定上面的 $\epsilon$。在 $r\le r_\epsilon,\ d_r\to0$ 的任何子列上，必有 $r/m\to\infty$。且对任一固定 $0<c<1$，
$$
 d_{\lfloor cr\rfloor}/d_r\to1\quad (r\le R/2),\qquad
 d_{\lfloor cr\rfloor}\to0\quad (r\le r_\epsilon).
$$
第一式将 (6) 求和即得，大于 $R/2$ 时第二式用第 2 节的固定比例估计。特别地，在 $r\le r_\epsilon$ 的整个范围，只要 $d_r\to0$，就有
$\sqrt r\,v_{\lfloor cr\rfloor}=o(1)$。这可由 $\lfloor cr/2\rfloor$ 之后至 $\lfloor cr\rfloor$ 的平方和看出。

取任一充分接近 1 的常数 $0<\alpha<1$ 使
$\sqrt{1-\epsilon}(\alpha+\alpha^{-1})/2<1$。在 (5) 取 $q=\lfloor\alpha\sqrt{2r}\rfloor$。此时 $k+q\le m$，且 $l/r\to1-\alpha^2=:\theta>0$。上段证明了 $\sqrt r\,v_{l+1}=o(1)$，所以
$$
 P_r-P_l\le(\alpha/\sqrt2+o(1))\sqrt r\,d_r. \tag{7}
$$
特别地 $\sqrt r\,v_r=O_\epsilon(d_r)$。对 $R/2<r\le r_\epsilon$，已知 $d_r\to0$ 一致成立，将这个估计代入 (6) 中的差分恒等式，得
$$
 d_r^{-1}-d_{r-1}^{-1}\le C_\epsilon/r
 \quad(m\le r\le r_\epsilon). \tag{8}
$$
故对所有 $r\le r_\epsilon,\ d_r\to0$，均有 $d_{\lfloor cr\rfloor}/d_r\to1$。

现在 $P_r/(\sqrt r\,d_r)$ 在 $m\le r\le r_\epsilon$ 一致有界。证明如下。若 $d_r$ 不小，由 $P_r\le\sqrt{2r}$ 即得。否则由 (7)，记 $A_r=P_r/(\sqrt r\,d_r)$，则
$$
 A_r\le\alpha/\sqrt2+o(1)+(\sqrt\theta+o(1))A_l .
$$
若最大值无界，在各尺寸取到最大值的指标上用此式，就与 $\sqrt\theta<1$ 矛盾，此时 $l\ge m$ 由 $r/m\to\infty$ 保证。再取 $d_r\to0$ 的所有子列中 $A_r$ 的上极限。因为 $d_l\to0$，上述递推给出该上极限至多为 $\alpha/(\sqrt2(1-\sqrt\theta))$。令 $\alpha\uparrow1$，得到
$$
 P_r\le(1/\sqrt2+o(1))\sqrt r\,d_r
 \quad\text{在 }r\le r_\epsilon,\ d_r\to0\text{ 时}. \tag{9}
$$

## 5. 分部求和保留系数

取 $b=r_\epsilon$。若 $d_b>1/\sqrt{\log m}$，由 (3) 已够。否则令 $a$ 为 $m$ 起首个满足 $d_a\le1/\sqrt{\log m}$ 的指标。由 (8) 有 $1/d_{a-1}\le\sqrt{\log m}$ 且 $1/d_b=O_\epsilon(\log m)$。置
$$
 H=\sum_{r=a}^b\frac{v_r^2}{d_r^2},\qquad C=1/\sqrt2+o(1)
$$
使 (9) 在 $[a,b]$ 一致成立。以下分部求和时临时把 $v_{b+1}$ 取成零。因 $d_r^{-2}$ 非减、$v_r$ 非增，
$$
 \begin{aligned}
 H&=\sum_{r=a}^b (P_r-P_{r-1})v_r/d_r^2\\
 &\le\sum_{r=a}^b P_r(v_r-v_{r+1})/d_r^2
 \le C\sum_{r=a}^b(v_r-v_{r+1})\sqrt r/d_r .
 \end{aligned}
$$
再次分部求和。首项 $v_a\sqrt a/d_a$ 至多为 $C$，因为 $a v_a\le P_a$。其余增量展开为
$$
 \frac{\sqrt r-\sqrt{r-1}}{d_r}
 +\sqrt{r-1}\left(\frac1{d_r}-\frac1{d_{r-1}}\right).
$$
乘上 $v_r$ 求和。第一部分由 Cauchy–Schwarz 至多为 $(1/2+o(1))\sqrt{H\log m}$，用到 $a\ge m,\ b\le m^2$。第二部分至多为
$$
 C\sum_{r=a+1}^b(1-d_r/d_{r-1})\le C\log(d_a/d_b)=O_\epsilon(\log\log m).
$$
于是 $H\le(1/8+o(1))\log m$。又
$$
 d_b^{-1}\le\sqrt{\log m}+H,
$$
故 $\liminf d_b\log m\ge8$。结合 (3) 并令 $\epsilon\downarrow0$ 即证 (1)。

## 6. 在谱端使用

在[双层谱切换点定理第 3 节](exact-onset/README.md)的记号下，取 $v_i=x_i+y_i,\ 1\le i\le R$。由该文 (4)，舍去 $u\mathbf1\mathbf1^T$ 和剩余对角项，所得边权满足本定理。另一方面，将 $v_i$ 按第 2 节逐行排列，保留 $u\mathbf1\mathbf1^T$。对常数单位向量应用算符范数界，得
$$
 \sum_{i=m}^{R}v_i^2+4u\sum_{i\le R}v_i+m^2u^2\le1. \tag{10}
$$
记 $\tau=\sum_{i=m}^{R}v_i^2,\ B=mu,\ S=\sum x_i+\sum y_i$。$R$ 之后至多有 $m$ 个 $y$ 项，各至多 $1/(m-1)$，这是因为 $S\le m/2$。于是
$$
 E+uS\le 1+\tau+uS+O(1/m),\qquad
 \tau\le 1-\max\{B^2+4uS,\,(8-o(1))/\log m\}+O(1/m).
$$
两式可用于比较不同长宽比下的精确纯度。此处 $E=\sum x_i^2+\sum y_i^2$。下一篇[长宽比 4 附近及以上的极值证明](linear-optimizer.md)给出应用。
