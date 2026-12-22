# 三个上偏差中后两项相等的全维数判据

任意三个非负高度的充要条件见[一般三上偏差](three-upper-all.md)。本篇从[前三个负幅度的总和界](triangular.md)推出一个联合界，在两个局部维数都可以很大的情形下，只对最大的三个负幅度作限制。与[较小维数为三时的联合界](joint-bound.md)相比，前三项不再需要容纳所有负本征值。全文为解析推导，未经独立评审或形式化验证，不作优先权主张。

**定理 1。** 设 $W$ 是迹一块正算符，$\mu_1\ge\mu_2\ge\mu_3$ 是三个最大负幅度，不足补零，$m,n\ge2$。令 $s=\max\{\mu_1,1/3\}$。则
$$
 \boxed{\quad\mu_1+\mu_2+\mu_3
 \le s+2\sqrt{s(1-2s)} .\quad} \tag{1}
$$
当 $m,n\ge3$，每个 $s\in[1/3,1/2]$ 都可以由 Schmidt 系数为 $(\sqrt s,\sqrt s,\sqrt{1-2s})$ 的纯态投影的部分转置取到。

**定理 2。** 在 $m,n\ge3$ 时，给定 $\alpha\ge\beta\ge0$ 及三个正交单位向量 $x,y,z$。下列条件等价，

* $I+\alpha xx^*+\beta(yy^*+zz^*)$ 满足 APPT。
* $\alpha+\beta^2\le2$。
* 该算符绝对可分。

## 1. 固定两行后的三项负幅度

[三角数项与尾质量](triangular-tail.md)已包括此处的两行界。下面给出只需三项总和界的短证，并记录最小本征值带来的余量。

取第一因子的一个二维子空间，将行分成这两行 $A$ 和剩余行 $B$。记 $1-t=\mathrm{Tr}\,W_{AA}$，$t=\mathrm{Tr}\,W_{BB}$。我们证明当 $0\le t\le1/3$ 时有
$$
 \nu=\mu_1+\mu_2+\mu_3
 \ \le\ f(t)=(1-t)/2+\sqrt{2t(1-t)} . \tag{2}
$$
取秩不超过三的正交投影 $P$，投到所选的负本征空间，故 $\nu=-\mathrm{Tr}(WP)$。置
$$
 A_0=-\mathrm{Tr}(W_{AA}P_{AA}),\quad
 B_0=-\mathrm{Re}\,\mathrm{Tr}(W_{AB}P_{BA}),\quad
 C_0=-\mathrm{Tr}(W_{BB}P_{BB}).
$$
零秩只需检验零值，以下设 $P=VV^*$ 且 $V$ 为等距映射。记 $L=V_B^*V_B$，其中 $V_B$ 是落在 $B$ 部分的行块。令 $\ell=\lambda_{\min}(L)$，有
$$
 A_0\le(1-\ell)(1-t)/2,\qquad
 B_0\le (1+\ell)\sqrt{t(1-t)/2}. \tag{3}
$$

第一项使用 $\|P_{AA}\|_\infty=\|I-L\|_\infty=1-\ell$，以及二行块正算符的负幅度之和不超过迹的一半，见[基本块估计](joint-bound.md#1-联合界)。第二项用
$$
 \|W_{AB}\|_{\rm F}^2\le\sum_{i\in A,\,j\in B}d_i d_j=t(1-t),
 \qquad
 \|P_{BA}\|_{\rm F}^2=\mathrm{Tr}(L-L^2)
 \le 1/2+\ell(1-\ell)\le(1+\ell)^2/2 .
$$
这里 $d_i=\mathrm{Tr} W_{ii}$，每个行块的 Frobenius 范数不超过迹范数。除最小本征值外，$L$ 至多还有两项，各自贡献至多 $1/4$。于是由 Cauchy–Schwarz 得 (3)。

当 $t=0$，其余行列都为零，(2) 已由二行界成立。以下取
$$
 r=\sqrt{2t/(1-t)}\in(0,1].
$$
将 $W$ 在第二组行上作放大 $1/r$ 的局部合同。所得矩阵仍块正，故[三项总和界](triangular.md)给出
$$
 r^2 A_0+2r B_0+C_0\le r^2(1-t)+t .
$$
将这条不等式和 (3) 相加，后两项分别乘 $1-r^2,2(1-r)$，得
$$
 \begin{aligned}
 \nu&\le r^2(1-t)+t+(1-r^2)(1-\ell)(1-t)/2\\
 &\hspace{18mm}+2(1-r)(1+\ell)\sqrt{t(1-t)/2}\\
 &= f(t)-\ell(1-t)(1-r)^2/2 .
 \end{aligned}
$$
得到 (2)。尤其在 $0<t\le1/3$ 且 (2) 取等时，局部合同后的矩阵必在三项总和界中取等，因而是纯态投影的部分转置的正倍数。

## 2. 与最大负幅度联合使用

若 $\mu_1\le1/3$，(1) 即[总和界](triangular.md)。设 $\mu_1>1/3$。取 $A$ 为第一边际的两个最大本征值 $a\ge b$ 对应的行。由[局部缩放引理](two-spikes-all/README.md#2-局部变换给出的一族算符不等式)，取缩放参数 $\sqrt{a/b}$，有
$$
 \mu_1\le\sqrt{ab}\le(a+b)/2=(1-t)/2 .
$$
这里 $b>0$，否则块正见证为正半定。因此 $t\le1-2\mu_1<1/3$。函数 $f$ 在 $[0,1/3]$ 递增，由 (2) 得
$$
 \nu\le f(1-2\mu_1)=\mu_1+2\sqrt{\mu_1(1-2\mu_1)}.
$$
若 $1/3<\mu_1<1/2$ 且取等，必有 $a=b=\mu_1$ 及 $t=1-2\mu_1$。由第 1 节合同后的取等结论，$W$ 本身是纯态投影的部分转置，Schmidt 系数即定理 1 中的形式。

## 3. 谱的充要条件

任意迹一块正见证对定理 2 中算符的配对至少为
$$
 1-(\alpha-\beta)\mu_1-\beta\nu
 \ge 1-\alpha s-2\beta\sqrt{s(1-2s)}.
$$
写 $u=\sqrt{(1-2s)/s}$，则最右式等于
$$
 \frac{(u-\beta)^2+2-\alpha-\beta^2}{2+u^2},
 \qquad 0\le u\le1 .
$$
故 $\alpha+\beta^2\le2$ 时由对偶性得所有方向均可分，当然也 APPT。反之，APPT 要求对所有 $u\in[0,1]$，选取 Schmidt 系数 $(1,1,u)/\sqrt{2+u^2}$ 的纯态部分转置作反序配对，所得上式必须非负。先取 $u=1$ 得 $\alpha+2\beta\le3$，因此 $\beta\le1$。再取 $u=\beta$ 得必要条件。上述论证也适用于缺少某个非零上偏差的端点。

另一个不要求三个方向正交的充分形式为
$$
 I+(\alpha-\beta)xx^*+\beta X,\qquad
 0\preceq X\preceq I,\qquad\mathrm{Tr}\,X\le3,\qquad\|x\|=1.
$$
在 $\alpha\ge\beta\ge0,\ \alpha+\beta^2\le2$ 时它绝对可分。只需在见证本征基中使用 $X$ 的对角项在 $[0,1]$ 内，且其和至多为三，即可沿用相同的配对下界。
