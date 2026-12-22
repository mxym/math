# 两个上偏差的投影估计与精确圆弧

**后续结果。** [所有比例的圆盘判据](upper-disk.md)使用本篇前三节的投影估计和第 4 节首段。下文的小比例判据也可独立使用。

本篇把[此前的端弧存在性结论](boundary-consequences.md#1-两个上偏差的圆周端弧)推进到显式区间。主要工具是[多行分解](multirow-coupling.md)和在负谱子空间内更换一个方向。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

**定理 1。** 设 $m,n\ge3$，$x,y$ 为 $\mathbb C^m\otimes\mathbb C^n$ 中的正交单位向量，$\alpha\ge0,\ 0\le\beta\le16\alpha/25$。则
$$
 \boxed{\quad I+\alpha xx^*+\beta yy^*\text{ 为 APPT}
 \quad\Longleftrightarrow\quad \alpha^2+\beta^2\le4
 \quad\Longleftrightarrow\quad
 I+\alpha xx^*+\beta yy^*\text{ 绝对可分}.\quad}
$$

**定理 2。** 对迹一块正算符 $W$，设最大的两个负幅度为 $M\ge N$（不足补零）。那么
$$
 M\ge41/100\quad\Longrightarrow\quad M^2+N^2\le1/4 .
$$
另外，
$$
 M+sN\le \frac{\sqrt{1+s^2}}2,\qquad 0\le s\le 16/25 . \tag{1}
$$
定理 2 的第一项及 (1) 中 $s\le8/15$ 的部分有独立的代数证明，用到低次多项式的系数比较。将范围推到 $16/25$ 的最后一步另用[接近等高时的区间证明](upper-arc.md)。

定理 1 由 (1)、可分锥对偶性和[反序配对](two-spikes.md#4-可分谱及尚未覆盖的范围)得到。确实，在 $\alpha>0$ 时取 $s=\beta/\alpha$，$S=\sqrt{1+s^2}$。取有三个 Schmidt 系数 $(1,1/S,s/S)/\sqrt2$ 的纯态投影作部分转置，便达到 (1) 右端。故圆盘外不可能 APPT。$\alpha=0$ 时结论显然。以下所有有限小数均表示精确有理数。

## 1. 将第一负方向投影到前两行

取 $H=\mathrm{Tr}_2 W$ 的降序本征基，按第一因子分块。令
$$
 d_i=\mathrm{Tr}\,W_{ii},\quad a=d_1,\quad b=d_2,\quad t=1-a-b,\quad P=\sqrt{ab}.
$$
记前两行所在的局部空间为 $A$，其余为 $B$，也用这两个下标表示压缩或投影。由[基本块估计](joint-bound.md#1-联合界)，$\|W_{ij}\|_1\le\sqrt{d_i d_j}$，故 $\|W_{BB}\|_\infty\le\|W_{BB}\|_{\rm F}\le t$。若 $t=0$，则只剩前两行，去掉正的两个对角块后，非对角部分的全部负幅度和是 $\|W_{12}\|_1\le P\le1/2$，结论显然。以下设 $t>0$，因此 $b>0$。令 $R=\sqrt{a/b}$。由[局部缩放引理](two-spikes-all/README.md#2-局部变换给出的一族算符不等式)，
$$
 \begin{aligned}
 Z&=W+\mathrm{diag}(P,P,Rd_3,Rd_4,\ldots)\otimes I\succeq0,\qquad
 W+H\otimes I\succeq0,\\
 M&\le P\le(1-t)/2,\qquad Rt=at/P\le(1/4-P^2)/P .
 \end{aligned} \tag{2}
$$
最后一步用 $at+P^2=a(1-a)\le1/4$。

以下第 1 至 3 节假定
$$
 M>1/\sqrt8,\qquad \sqrt{1/4-M^2}\le w\le N\le M. \tag{3}
$$
特别地 $M>Rt$，而且
$$
 w/t\ \ge\ \frac{\sqrt{1/4-M^2}}{1-2M}
 =\frac12\sqrt{\frac{1+2M}{1-2M}}\ >\ \frac{1+\sqrt2}2>6/5 .
$$
以 $x,y$ 表示 $-M,-N$ 对应的正交单位本征向量。置 $g=\|x_B\|^2$。在 $Z$ 定义的半内积里，对 $x$ 与补零后的 $x_B$ 作 Cauchy–Schwarz，得
$$
 (M-Rt)^2g^2\le [P-M-(P-Rt)g]\,(1+R)t g .
$$
确实，$Zx$ 在余行等于 $(\mathrm{diag}(R d_i)_{i\ge3}\otimes I-MI)x_B$，故左侧不超过配对的模平方。右侧用 $Z_{BB}\preceq(1+R)t I$。因此 $g<1$，整理得
$$
 \frac{g}{1-g}\le \frac{(P-M)(1+R)t}{(M-Rt)(M+t)} .
$$
记 $\widehat x=x_A/\sqrt{1-g}$，$\widehat M=-\langle\widehat x,W\widehat x\rangle$。由本征方程，
$$
 (1-g)\widehat M=M(1-2g)-\langle x_B,W_{BB}x_B\rangle .
$$
于是
$$
 P-\widehat M\le P-M+(M+t)\frac{g}{1-g}
 \le(P-M)\frac{M+t}{M-Rt} . \tag{4}
$$

## 2. 在负谱子空间内更换第二方向

取单位向量 $v\in\mathrm{span}\{x,y\}$ 使 $v\perp\widehat x$，记 $k=\|v_B\|^2$。有 $-\langle v,Wv\rangle\ge N$。且 $k<1$，否则 $N\le t<w$。当 $k>0$，记 $h$ 为 $v_B/\sqrt k$ 的最大 Schmidt 系数平方。

在 $A$ 内选基使 $v_1,v_2$ 正交。记此时 $H|_A$ 的两个对角元为 $a'\ge b'$，令 $P'=\sqrt{a'b'}$。于是 $a'\le a,\ a'+b'=1-t,\ P'\ge P$。断言
$$
 N\le (1-k)(P'-\widehat M+a'/\lambda)+\lambda tk \tag{5}
$$
对每个 $\lambda\ge l=7/4$ 成立，若 $h\ge17/20$ 则只须 $\lambda\ge6/5$，若 $k=0$ 则只须 $\lambda>0$。

写 $L(v)=-2\mathrm{Re}\,\langle v_1,W_{12}v_2\rangle$，对 $\widehat x$ 同样定义。$k>0$ 时将[多行分解](multirow-coupling.md)中的 (2) 取 $c=\lambda k$ 与 $W$ 配对，有
$$
 N\le L(v)+\frac1\lambda\sum_{i=1}^2\|v_i\|^2\mathrm{Tr}\,W_{ii}+\lambda tk
 \le L(v)+a'(1-k)/\lambda+\lambda tk .
$$
当 $k=0$ 时，直接由两个对角块半正定得 $N\le L(v)$。另一方面 $\widehat M\le L(\widehat x)$，且
$\widehat x\widehat x^*+v_Av_A^*/(1-k)$ 是正交投影，减去 $I/2$ 后范数为 $1/2$，故其 $(1,2)$ 块的范数至多 $1/2$。于是
$$
 L(\widehat x)+L(v)/(1-k)\le\|W_{12}\|_1\le P'.
$$
合并即得 (5)。

## 3. 消去分解的参数限制

在 (3) 下必有
$$
 P^2+w^2-1/4\ \le\ w(P-\widehat M). \tag{6}
$$
若 (6) 取等，则 $a=1/2$ 且 $N=w$。

**直接选择参数。** 若在 (5) 中可以取 $\lambda=w/t$，则因 $k<1$，
$$
 w^2\le a't+w(P'-\widehat M).
$$
再用恒等式
$$
 w(P'-\widehat M)+a't-w^2
 =w(P-\widehat M)-(P^2+w^2-1/4)
 -(1/2-a')^2-(P'-P)(P'+P-w)
$$
即得 (6)。取等要求 $N=w,\ a'=1/2,\ P'=P$，故 $a=1/2$。

**剩余情形。** 此时 $k>0,\ h<17/20,\ lt>w$。尽管 $v$ 一般并非本征向量，写 $v=\alpha_0 x+\beta_0 y$，由 $\langle v_A,x_A\rangle=0$ 仍有
$$
 \langle v_B,W v\rangle=-Nk-(M-N)|\alpha_0|^2\le-wk .
$$
由于 $v_B v_B^*$ 的第一边际至多为 $kh I$，
$\langle v_B,(H\otimes I)v_B\rangle\le h t k$。在 $W+H\otimes I$ 给出的半内积中对 $v,v_B$ 作 Cauchy–Schwarz，
$$
 (w-h t)^2 k^2
 \le [a-w-(a-h t)k]\,(1+h)t k .
$$
故
$$
 \frac{k}{1-k}\le \frac{(a-w)(1+h)t}{(w-h t)(w+t)}
 \le \frac{(1-u)(1+h)}{(1-hu)(1+u)}
 \le\frac1{lu},\qquad u=w/a\le1 . \tag{7}
$$
第二个不等式用 $at\le w^2$，因为 $t/[(w-ht)(w+t)]$ 在这里递增。最后一步只须
$$
 1-[l(1+h)+h-1]u+[l(1+h)-h]u^2\ge0,
$$
其二次项系数为正，判别式为 $(1+h)(121h-103)/16<0$。

此外 $P'+a'/l\le P+a/l$。事实上
$$
 P'-P=\frac{(a-a')(a'-b)}{P'+P},
$$
而 $a-b\le 2P/l$。为见后者，置 $w_0=\sqrt{1/4-M^2}\le1/\sqrt8$。由 $t>w_0/l$，
$$
 (a-b)^2=(1-t)^2-4P^2\le(4+l^{-2})w_0^2-2w_0/l\le \frac1{2l^2}\le 4P^2/l^2 .
$$
中间一步用凸性在 $0,1/\sqrt8$ 处检验。现在在 (5) 取 $\lambda=l$，再用 (7)，得到
$$
 w\le P-\widehat M+a/l+(lt-w)k/(1-k)
 \le P-\widehat M+at/w .
$$
结合 $at+P^2=a(1-a)$ 得 (6)，取等仍须 $a=1/2,\ N=w$。

## 4. 两个负幅度的标量限制

由 (4)、(6) 得
$$
 (P^2+w^2-1/4)(M-Rt)\le w(P-M)(M+t). \tag{8}
$$
它对满足 (3) 的每个 $w$ 成立，不需要 $W$ 达到某个极值。

先证定理 2 第一项。当 $M\ge0.41$ 且 $N\ge w_0=\sqrt{1/4-M^2}$，取 $w=w_0$。有
$$
 (P+M)(M-Rt)\ge 2M(M-w_0^2/M)
 =4M^2-1/2>w_0(1-M)\ge w_0(M+t).
$$
严格不等式在 $M=0.41$ 平方可验，之后左升右降。于是 (8) 强制 $P=M$。由 (4)、(6) 可知 (6) 取等，故 $N=w_0$ 且 $a=1/2$。

现在只须处理 $M\le0.41$。以下三行分别给出三段证明。第一行独立，第二行用[等高锐界](sharp-two.md)，第三行用[接近等高的锐界](upper-arc.md)在 $s=19/20$ 的结论。

| 目标 $s_*$ | $L\le\sqrt{1+s_*^2}/2$ | $M$ 的下界 $m_0$ | 先前的上界 |
|---|---:|---:|---|
| $8/15$ | $17/30$ | $17/46$ | $N\le M$ |
| $0.63$ | $0.59095$ | $0.393$ | $M+N\le1/\sqrt2$ |
| $0.64$ | $0.59363$ | $0.395$ | $M+0.95N\le\sqrt{1+0.95^2}/2$ |

反设 $M+s_*N\ge\sqrt{1+s_*^2}/2$。将 $M+s_*N\ge L$ 与表中最后一列合并，分别得到 $M\ge m_0$。置 $w=(L-M)/s_*$，则 $w\le N$。在 $m_0\le M\le0.41$ 上，$M^2+w^2>1/4$，因为二次式在此区间递减且在右端严格大于 $1/4$。于是 (3) 成立。

在 (8) 中用 (2) 及 $t\le1-2P$，必要条件为
$$
 J=(P^2+w^2-1/4)[P(M+P)-1/4]-wP(P-M)(1+M-2P)\le0 .
$$
然而置 $d=P-M\ge0$，展开为
$$
 \begin{aligned}
 J&=C_0+C_1d+C_2d^2+(5M+2w)d^3+d^4,\\
 C_0&=(8M^2-1)(4M^2+4w^2-1)/16,\\
 C_1&=M(28M^2+4Mw+12w^2-4w-5)/4,\\
 C_2&=(18M^2+6Mw+2w^2-2w-1)/2 .
 \end{aligned} \tag{9}
$$
三行的 $C_2$ 和 $D=4C_0 C_2-C_1^2$ 均严格为正。下面给出短证书。对 $C_2,D$ 分别取 $k=2,6$，代入 $M=m_0+(0.41-m_0)X$。若展开为 $\sum e_i X^i$，其在基底 $\binom kj X^j(1-X)^{k-j}$ 下的系数为 $\sum_{i\le j}e_i\binom ji/\binom ki$。这些基函数在 $[0,1]$ 上非负且和为 1。下表按 $j$ 递增列出各系数乘指定倍数再向下取整的结果。

| $s_*$ | $10^8 C_2$ | $10^9 D$ |
|---|---|---|
| $8/15$ | 90595463, 103072010, 116675156 | 67151, 1112213, 1896180, 2378088, 2525430, 2316115, 1740457 |
| $0.63$ | 104500956, 110225716, 116145771 | 160697, 287763, 370891, 408431, 399000, 341504, 235163 |
| $0.64$ | 105796442, 110883049, 116121619 | 116286, 212220, 274369, 301681, 293267, 248414, 166591 |

所以 (9) 中的二次部分严格为正，矛盾。对 $0<s\le s_*$，因 $M\le0.41<1/(2\sqrt{1+s_*^2})$，函数
$(\sqrt{1+s^2}/2-M)/s$ 递减。故每行证明的严格上界也适用于更小的正比例。$s=0$ 时 (1) 显然。定理 2 证毕。

## 5. 取等的两个方向

当 $0<s\le16/25$ 且 (1) 取等，第 4 节排除了 $M\le0.41$，故通过圆盘界和 Cauchy–Schwarz 必有
$$
 S=\sqrt{1+s^2},\qquad M=1/(2S),\qquad N=s/(2S),\qquad
 a=1/2,\qquad P=M.
$$
此时 $t>0$。接下来只为分类取等方向使用一次局部变分。记 $\nu=M+sN=S/2$，令
$$
 V=[x,y],\quad D=\mathrm{diag}(1,s),\quad T=VDV^*,\quad
 \rho=(Mxx^*+sNyy^*)/\nu .
$$
有 $WT=-\nu\rho$，且两个边际分别相同，
$$
 H=\mathrm{Tr}_2 W=\mathrm{Tr}_2\rho,\qquad
 K=\mathrm{Tr}_1 W=\mathrm{Tr}_1\rho . \tag{10}
$$
事实上，若 $L$ 是任一因子上的局部 Hermitian 算符，$W_u=(I+uL)W(I+uL)$ 块正。由极大性和反序配对，$-\mathrm{Tr}(W_u T)\le\nu\,\mathrm{Tr}\,W_u$ 在 $u=0$ 取等，求导即得。

在原来的第一行基下，置 $X_i=[x_i,y_i],\ D_i=X_i^* X_i$，则 $\sum D_i=I_2$。第一行用 $W_{11}\succeq0$，再用 $\|W_{1j}\|_1\le\sqrt{a d_j}$ 和 Cauchy–Schwarz 得
$$
 \begin{aligned}
 \nu a&\le\sqrt{a(1-a)}
 \left(\sum_{j>1}\|X_1 D X_j^*\|_\infty^2\right)^{1/2},\\
 \sum_{j>1}\|X_1 D X_j^*\|_\infty^2
 &\le\mathrm{Tr}\,D_1D(I-D_1)D\\
 &=S^2/4-\|D^{1/2}(D_1-I/2)D^{1/2}\|_{\rm F}^2 .
 \end{aligned} \tag{11}
$$
第二行将算符范数换成 Frobenius 范数。于是 (11) 的全部估计都取等，$D_1=I_2/2$。在任意保持第一行不变的基下，(11) 仍取等，因此每个 $X_1D X_j^*$ 的算符范数等于 Frobenius 范数，故 $j>1$ 时 $X_j$ 秩至多一。这说明这些行块的任意线性组合秩至多一。它们必有公共像直线。事实上，两张非零秩一矩阵之和秩仍至多一时，它们的像或其伴随的像相同。固定一张与其余各张比较，若两种仅有一侧相同的类型都出现，则这两种相加会产生秩二。公共伴随像直线的情形由 $\sum_{j>1}X_j^*X_j=I_2/2$ 排除。

因此可在余下行中旋转使 $x$ 在第一行外只有第二行，$y$ 在第一行外只有第三行。它们在各自余行的第二因子方向相同，且由 (10) 和原来 $H$ 的第一行没有非对角元，公共方向与 $x_1,y_1$ 都正交。故在局部酉和相位变换后，恰有
$$
 x=(|12\rangle-|21\rangle)/\sqrt2,\qquad
 y=(|13\rangle-|31\rangle)/\sqrt2 .
$$
反向的见证已在开头给出。这只分类了对应负本征向量，没有分类见证的全部正谱。

## 6. 可选的有理数复算

[复算程序](upper-end-check.py)只用 Python 3.10 以上标准库。执行 `python3 -B upper-end-check.py` 可复算[多行分解](multirow-coupling.md)中的式 (7)、(8) 和本篇式 (9) 后的系数表。程序使用有理插值求系数，不核验矩阵估计，也不替代[等高](sharp-two.md)及[接近等高](upper-arc.md)两篇各自的区间证明。
