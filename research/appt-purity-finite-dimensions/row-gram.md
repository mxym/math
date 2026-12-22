# 秩一行压缩下的 Gram 恒等式与角度判据

考虑 $\mathbb C^3\otimes\mathbb C^n$ 上的 $T\succeq0$。本文在
$$
 \|T\|_{\rm F}^2=\mathrm{Tr}(T^2)=4
$$
的定标下给出 $I+T$ 可分的充分条件。一般的非零 $T$ 可先除以 $\|T\|_{\rm F}/2$。当 $T$ 的秩至多二，写其两个非零本征值（不足补零）为 $\alpha,\beta$，这恰给出[两个上偏差的 APPT 边界](two-spikes.md#4-可分谱及尚未覆盖的范围)。以下不要求本征向量具有低 Schmidt 秩，也不要求 $T$ 的秩至多二。书面证明稿，未经独立评审或形式化核验。

## 1. 提取一行

假设在某个局部基中第一行压缩 $T_{11}$ 的秩至多一。取 $T=XX^*$，设 $X_i$ 为 $X$ 的第 $i$ 个行块。对 $X$ 的列作酉变换后有
$$
 X_1=[\sqrt p f,\ 0],\quad X_i=[y_i,\ Z_i]\ (i=2,3),\qquad \|f\|=1 .
$$
记 $E=ff^*,\ b_2=u=\|y_2\|^2,\ b_3=v=\|y_3\|^2,\ b=u+v$。可以交换后两行使 $u\le v$。写
$$
 C=T_{23}=X_2 X_3^*,\quad G_i=X_i^*X_i,\quad K=G_2+G_3 .
$$
注意列之间未必正交。由 $\mathrm{Tr}((G_1+K)^2)=4$ 和 $G_1$ 只有左上角的 $p$ 可以非零，得到
$$
 4=p^2+2pb+\|K\|_{\rm F}^2,\qquad (p+b)^2\le4.
$$
又 $\|C\|_{\rm F}^2=\mathrm{Tr}(G_2 G_3)$，所以
$$
 \boxed{\,4(1-\|C\|_{\rm F}^2)
  =p^2+2pb+\|G_2-G_3\|_{\rm F}^2
  \ge p^2+2pb+(v-u)^2.\,} \tag{1}
$$
上述恒等式对后两行的任一酉基成立。

若 $p=0$，则 $\|C\|_\infty\le1$，由[二行收缩分解](rank-two-row.md#1-行压缩判据)可知 $I+T$ 可分。对 $p>0$，暂取后两行的基使 $(I-E)y_2$ 与 $(I-E)y_3$ 正交。因为 $pv\le pb\le1$，由同一链接中的引理，充分条件为
$$
 \|C\|_\infty^2\le (1-pu)(1-pv).
$$
利用 (1)，只需
$$
 (p-b)^2\ge 4(1-p^2)uv . \tag{2}
$$
这在 $p\ge1$ 时自动满足。若 $p<1$，则 $|p-b|\ge b\sqrt{1-p^2}$ 是一个无需挑选后两行基的充分条件。

## 2. 对单个矩阵元保留方向信息

取任意单位向量 $R,S\in\mathbb C^n$，令
$$
 A=X_2^* RR^* X_2,\qquad B=X_3^* SS^* X_3,\qquad
 a=|R^* y_2|^2,\quad d=|S^*y_3|^2,\quad m=\min(a,d).
$$
有 $A+B\preceq K$，且 $|R^* C S|^2=\mathrm{Tr}(AB)$。因此
$$
 \|K\|_{\rm F}^2-4|R^* C S|^2
 =\|K-2A\|_{\rm F}^2+4\mathrm{Tr}(A(K-A-B))\ge (b-2a)^2 .
$$
另一个下界为 $(b-2d)^2$。取对应较小参数 $m$ 的那个下界后得
$$
 1-|R^* C S|^2\ \ge\ p(b-m)+\frac{(p-b+2m)^2}{4}. \tag{3}
$$
尤其 $m\le u$，故 $\|C\|_\infty^2\le1-pv$。式 (3) 与后两行的基无关。

## 3. 更换后两行基

以下设 $0<p<1$。令 $Q=I-pE$，另取后两行的基使
$$
 y_2^*Q y_3=0 . \tag{4}
$$
这是对一个二阶 Hermitian 矩阵作酉对角化。此后 $u,v$ 按新基计算，仍设 $u\le v$。若 $u=0$，此时也有 $(I-E)y_2=0$，可用 (2)。以下设 $u>0$。定义
$$
 U_i=y_i/\sqrt{b_i},\qquad h_i=|f^*U_i|^2,\qquad
 w_i=\frac{(I-U_iU_i^*)f}{\sqrt{1-ph_i}},\qquad
 k_i=\frac{(1-p)h_i}{1-ph_i}.
$$
于是 $\|w_i\|^2=1-k_i$。两个向量 $Q^{1/2}U_i/\sqrt{1-ph_i}$ 正交归一，在 $f$ 上的投影长度平方是 $k_i$，故 $k_2+k_3\le1$。

令
$$
 D_i=p b_i w_i w_i^*,\qquad M_i=y_i y_i^*+D_i,\qquad
 H_i=pE+\frac{Q U_i U_i^*Q}{1-ph_i}.
$$
可知 $H_2+H_3\preceq2pE+Q=I+pE$，且 $H_i\succeq pE,\ H_i U_i=U_i$，后者给出 $H_i\succeq U_i U_i^*$。另有 $M_i\succeq p b_i E$，因为
$$
 \sqrt{p b_i}\,f
   =\sqrt p\,(U_i^* f)y_i+\sqrt{1-p h_i}\,\sqrt{p b_i}\, w_i ,
$$
右侧两个系数的模平方和为 1。于是支撑在第 $1,i$ 两行的
$$
 \begin{pmatrix} H_i&\sqrt p f y_i^*\\
                    \sqrt p y_i f^*&M_i \end{pmatrix}
$$
半正定且 PPT。原方向可扣除由 $(\sqrt p f,y_i)$ 构成的秩一正项，第一因子转置后可扣除由 $(U_i,\sqrt{p b_i}f)$ 构成的秩一正项，所余对角块均半正定。因第二因子只用到 $f,y_i$，由[两比特 PPT 充分性](https://arxiv.org/abs/quant-ph/9605038)知该块可分。

扣除这两个可分块，再分离剩余第一行和两个 $Z_i Z_i^*$ 对角项。只需处理
$$
 L=\begin{pmatrix}I-D_2&C\\C^*&I-D_3\end{pmatrix}. \tag{5}
$$
两对角块均正定，因为 $p b_i<p b\le1$。对上节的 $R,S$ 有
$$
 R^*D_2 R+S^*D_3 S\le p(u-a+v-d)\le p(b-m),
$$
这是因为 $w_i\perp U_i,\ \|w_i\|\le1$。由 (3) 立刻得
$$
 |R^* C S|^2\le (1-R^*D_2R)(1-S^*D_3 S).
$$
故 (5) 总是半正定。

## 4. 一个保证部分转置半正定的角度条件

**命题。** 在第 3 节的基中，以下任一条件足以保证 (5) 为 PPT，
$$
 (1-p h_2)(1-p h_3)\le1-p,\qquad\text{或}\qquad h_2=h_3=0 . \tag{6}
$$
故 $n=3$ 时，满足 (2) 或 (6) 都能推出 $I+T$ 可分。条件 (2) 与 (6) 分别使用第 1 节与第 3 节的基。对 $n>3$，(2) 仍直接给出可分性，但不能只靠 (5) 的 PPT 性断定可分。

**证明。** 令
$$
 F=\frac{(1-p h_2)(1-p h_3)}{1-p},\qquad r_i=F k_i .
$$
从 (4) 得 $U_2^*U_3=p\,U_2^*E U_3$，从而
$$
 |w_2^*U_3|^2=(1-p h_2)h_3=r_3,\qquad |w_3^*U_2|^2=r_2 .
$$
(6) 使 $r_i\le k_i$，故 $r_0=1-r_2-r_3\ge0$。设
$$
 x=a/u,\qquad z=d/v,\qquad \sigma=|S^* w_2|^2,\quad \tau=|R^*w_3|^2 .
$$
在 $U_3$ 及其正交补上分解 $w_2,S$，用 $1-k_2-r_3\le r_0$，再对 $w_3,R$ 作同样处理，得到
$$
 \sqrt\sigma\le\sqrt{r_3 z}+\sqrt{r_0(1-z)},\qquad
 \sqrt\tau\le\sqrt{r_2 x}+\sqrt{r_0(1-x)} .
$$
令 $l=(\sqrt{r_0},\sqrt{r_2},\sqrt{r_3})^t$，它是单位向量。上式右侧是 $l$ 分别与单位向量
$$
 g=(\sqrt{1-z},0,\sqrt z)^t,\qquad j=(\sqrt{1-x},\sqrt x,0)^t
$$
的内积。故
$$
\begin{aligned}
 u\sigma+v\tau
 &\le \lambda_{\max}(ugg^*+vjj^*)\\
 &=\tfrac12\big[b+\sqrt{(v-u)^2+4(u-a)(v-d)}\big]\le b-m .
\end{aligned}
$$
最后一步以 $m$ 同时代替 $a,d$。这时根号变为 $b-2m$。结合 (3) 得到
$$
 |R^* C S|^2\le (1-S^*D_2 S)(1-R^*D_3 R).
$$
这是 (5) 在第一因子转置后半正定的充要检验。对 $n=3$ 再用 [Horodecki 的 $2\times3$ 定理](https://arxiv.org/abs/quant-ph/9605038)，得到可分性。

## 5. 与两个不等高上偏差的关系

在 $3\times3$ 上，若 $T$ 的秩为二，则总能提取第 1 节中的行。事实上把 $X$ 的两列视为两张三阶矩阵，其线性组合的行列式是齐次二元三次式。在复射影直线上有零点，恒为零时任意点均可。将单位长度的零点系数作为列酉矩阵的第二列。所得第二张矩阵有非零左零向量，选它为第一行基向量即得。这里旋转的是 $T=XX^*$ 的因子，保持了整个 $T$。

只需某一选择满足上述充分条件。取行的论证本身无法保证 (6)。例如当 $0<h_2<1,\ h_3=0$ 时，(6) 的两款都不成立。第 3 节已经保证了正性，还可把第 3 节分离的 $Z_iZ_i^*$ 放回 (5) 再测 PPT。
