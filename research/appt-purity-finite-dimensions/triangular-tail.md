# 三角数项负谱和与局部边际的尾质量

本篇从[三角数秩与负部平方和](triangular.md)推出对任意行子空间的精确上界。这一结论可用于[三个上偏差](three-joint.md)。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

令 $k=r(r+1)/2$，$N_k(W)$ 表示最大的 $k$ 个负本征值幅度之和，不足补零。对任意有限维双体块正算符有
$$
 N_k(W)\le(r/2)\mathrm{Tr}\,W . \tag{0}
$$
这是[三角数秩定理 1](triangular.md#1-结论)取参数 $r+1$ 的情形。

**定理。** 设 $r$ 为任意正整数。给定迹一块正算符 $W$，在任一局部因子取一个 $r$ 维子空间 $A$，记
$p=\mathrm{Tr}\,W_{AA}=1-t$，下标表示该子空间与另一因子全空间的张量积。在 $0\le t\le1/(r+1)$ 时，
$$
 \boxed{\quad N_k(W)\le \frac{r-1}2(1-t)+\sqrt{rt(1-t)} .\quad} \tag{1}
$$
当两局部维数至少为 $r+1$，取 Schmidt 系数为 $\sqrt{p/r}$ 重复 $r$ 次、再加 $\sqrt t$ 的纯态投影的部分转置，以前 $r$ 个 Schmidt 方向张成 $A$，即可取等。

## 1. 投影的行压缩

按 $A$ 和其正交补 $B$ 分行。取任意秩不超过 $k$ 的正交投影 $P$，记
$$
 M=-\mathrm{Tr}(W_{AA}P_{AA}),\quad
 N=-\mathrm{Re}\,\mathrm{Tr}(W_{AB}P_{BA}),\quad
 h=\mathrm{Tr}(W_{AA})_-,\quad v=\mathrm{Tr}(W_{AA})_-^2 .
$$
由[总负幅度界](joint-bound.md#1-联合界)、[负部平方和界](triangular.md#1-结论)及行块迹范数估计，
$$
 h\le(r-1)p/2,\qquad v\le(r-1)p^2/(2r),\qquad \|W_{AB}\|_{\rm F}^2\le pt . \tag{2}
$$
若另一因子维数小于 $r$，前两界仍由更强的小维数界给出。$r=1$ 时 $W_{AA}$ 半正定。

令 $\lambda_i$ 为 $P_{AA}$ 的非零本征值，取 $0<q\le1,\ \eta=1/(1+q)$，记
$$
 D_\eta=\sum_i(\lambda_i-\eta)_+^2,\qquad C=\sum_i\lambda_i(1-\lambda_i).
$$
将 $P_{AA}$ 在 $\eta$ 截断，截断部分用 $h$，正的余项用 Frobenius 范数，于是
$$
 M\le\eta h+\sqrt{vD_\eta},\qquad
 N\le\sqrt{ptC},\qquad
 \frac{D_\eta}{(1-\eta)^2}+4C\le k . \tag{3}
$$
第二步用了 $P^2=P$ 给出的 $\|P_{BA}\|_{\rm F}^2=C$。第三步因 $\eta\ge1/2$，逐项有 $(\lambda-\eta)_+/(1-\eta)\le |2\lambda-1|$，非零本征值至多 $k$ 个。于是当 $t=q^2p/r$ 时，由 Cauchy–Schwarz 与 (2)、(3)，
$$
 (1+q)M+2N\le h+\sqrt{k(q^2v+pt)}
 \le (r-1)p/2+qp(r+1)/2 . \tag{4}
$$

## 2. 局部合同与结论

若 $t=0$，由块估计，$B$ 上的行列全零，直接用 (2) 的第一式。否则取 $q=\sqrt{rt/p}\in(0,1]$，并记 $C_0=-\mathrm{Tr}(W_{BB}P_{BB})$。将 $A$ 中各行乘 $q$ 并在列上作相同变换，块正性保持。用 (0) 得到
$$
 q^2 M+2q N+C_0\le r(q^2p+t)/2 .
$$
加上 $(1-q)$ 倍的 (4)，得
$$
 -\mathrm{Tr}(WP)=M+2N+C_0\le (r-1)p/2+qp.
$$
取 $P$ 投到相应负本征方向即得 (1)。

若 $t>0$，则 (1) 取等也只可能来自定理中的例子。此时合同后的见证在 (0) 取等。其第一边际归一化后是一个秩 $r+1$ 投影除以 $r+1$，且在 $A$ 中迹为 $r/(r+1)$。故 $A$ 包含于该投影的像。逆合同即给出断言。

## 3. 可分性推论

任意 $0<u\le1$，令 $\Pi_A$ 是第一因子到 $A$ 的正交投影，$0\preceq X\preceq I$，$\mathrm{Tr}\,X\le k$。在上述定理的假设下，
$$
 \left[\frac{r-1+u}2\,\Pi_A+
 \frac{r}{2u}(I-\Pi_A)\right]\otimes I+ X
$$
可分。证明只需在 (1) 用 $\sqrt{rpt}\le(up+rt/u)/2$。当 $t\ge1/(r+1)$，所得线性上界随 $t$ 不减，且在接点已不小于 $r/2$，此时可用 (0)。最后在 $W$ 的本征基中对 $X$ 作对角配对即可。这里结论是给定局部基准算符的可分性，$u=1$ 时才直接给出绝对可分性。
