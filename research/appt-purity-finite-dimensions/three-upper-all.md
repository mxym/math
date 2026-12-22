# 任意维数下三个上偏差的精确判据

**定理 1。** 设 $m,n\ge3$，$v_1,v_2,v_3$ 为 $\mathbb C^m\otimes\mathbb C^n$ 中任意正交单位向量，$\alpha,\beta,\gamma\ge0$。令
$$
 Z=I+\alpha v_1v_1^*+\beta v_2v_2^*+\gamma v_3v_3^* .
$$
则
$$
 \boxed{\quad Z\text{ 为 APPT}
 \quad\Longleftrightarrow\quad
 \alpha^2+\beta^2+\gamma^2+\alpha\beta\gamma\le4
 \quad\Longleftrightarrow\quad Z\text{ 绝对可分}.\quad} \tag{1}
$$
没有等高要求，也没有 Schmidt 秩条件。本文给出[三行系统的证明](three-upper.md)在余下行数任意时的扩展。核心是第 2 节把任意多行合成一组时保留的估计。证明用到[双上偏差圆盘](upper-disk.md)的整数区间证明，第三项的扩展是解析的。本文为书面研究稿，未经独立评审或形式化核验，未给出一般谱的 APPT 与绝对可分等价性。

## 1. 见证极值及行迹

设 $W$ 是迹一块正算符，$M\ge N\ge L$ 为其最大的三个负幅度，不足补零。由[三行稿第 1 节](three-upper.md#1-参数空间及极值)，只须证明
$$
 \nu=\alpha M+\beta N+\gamma L\le1
$$
对降序非负且满足 (1) 标量条件的系数成立。APPT 的必要条件仍由只取三个非零 Schmidt 系数的纯态部分转置得到。

在给定尺寸对 $W$ 和系数同时取极大。零系数由双上偏差圆盘处理，最大值至少为 1。以下讨论三个系数均正的极大者。三行稿第 1 节的乘子和局部变分不依赖行数。沿用其符号，存在
$$
 \tfrac12>A\ge B\ge C>0,\qquad A+B+C=1,
$$
使
$$
 \begin{aligned}
 (M,N,L)&=\nu(\sqrt{AB},\sqrt{AC},\sqrt{BC}),\\
 \alpha\sqrt{AB}&=1-2C,\quad
 \beta\sqrt{AC}=1-2B,\quad \gamma\sqrt{BC}=1-2A .
 \end{aligned} \tag{2}
$$
令 $V$ 的三列为相应正交单位负本征向量，$T=V\mathrm{diag}(\alpha,\beta,\gamma)V^*$，$E=VV^*$。则
$$
 H=\mathrm{Tr}_2 W=-\mathrm{Tr}_2(WT)/\nu. \tag{3}
$$

取 $H$ 的降序本征基，记 $d_i=H_{ii},\ a=d_1$。注意 $a\le1/2$。确实，沿[双上偏差稿式 (3)](upper-disk.md#1-极大者和第一行)的证明，用三列行块和三阶对角阵替换两列行块和二阶对角阵即得
$$
 \nu a \le \tfrac12 \sqrt{a(1-a)(\alpha^2+\beta^2+\gamma^2)}
 \le \sqrt{a(1-a)} .
$$
由 $AB\ge A(1-A)/2\ge1/9$ 及[局部缩放界](two-spikes-all/README.md#2-局部变换给出的一族算符不等式)，
$a\ge\sqrt{a d_2}\ge M\ge1/3$。定义
$$
 b=\max(d_2,(1-a)/2),\qquad c=1-a-b .
$$
则 $a\ge b\ge c$。记
$$
 P=\sqrt{ab},\quad S=\sqrt{ab}+\sqrt{ac}+\sqrt{bc},\quad
 F=\frac{1-2c}{\sqrt{ab}}+\frac{1-2b}{\sqrt{ac}}+\frac{1-2a}{\sqrt{bc}},
$$
其中 $F$ 只在 $c>0$ 时使用。$(A,B,C)$ 对应的量加下标 0，故 $F_0=\alpha+\beta+\gamma$。已有 $P\ge\nu P_0$。若 $c=0$ 则只有两行，全部负幅度和至多 $1/2$，与 $M+N+L=\nu S_0>1/2$ 矛盾。

## 2. 保留前三个负幅度总和中的余量

本节证明
$$
 S\ge M+N+L=\nu S_0 . \tag{4}
$$
同时还将估计 (4) 的两边之差。记 $\mathcal B$ 为余行的指标集。若 $d_2\ge(1-a)/2$，则前两行单独列出，$\mathcal B=\{3,\ldots,m\}$。否则仅第一行单独列出，$\mathcal B=\{2,\ldots,m\}$，此时 $b=c$。

对每一单独行 $i$ 取缩放系数 $d_i^{-1/2}$，在 $\mathcal B$ 上取 $c^{-1/2}$。相应局部对角阵记作 $D$，张量积的单位因子省略。置
$$
 W'=DWD,\qquad u=\sqrt{a/c},\quad v=\sqrt{b/c},\qquad h_j=d_j/c\quad(j\in\mathcal B).
$$
$W'$ 迹为 3，单独行的行迹为 1，$0\le h_j\le1$。由 $W'+(DHD)\otimes I\succeq0$（此处 $DHD$ 仅在第一因子计算）得
$$
 D_0=3+\mathrm{Tr}(W'E)\ge \Lambda=\sum_{j\in\mathcal B}(1-h_j)\,\mathrm{Tr}\,E_{jj}\ge0 .
$$
设
$$
 J_i=\mathrm{Tr}(W'_{ii}E_{ii}),\qquad
 B_{ij}=-2\mathrm{Re}\,\mathrm{Tr}(W'_{ij}E_{ji}),\qquad
 B_{i\mathcal B}=\sum_{j\in\mathcal B}B_{ij}.
$$
对每个单独行，
$$
 B_{i\mathcal B}\le \sum_{j\in\mathcal B}h_j+\Lambda . \tag{5}
$$
确实，$\|W'_{ij}\|_1\le\sqrt{h_j}$。令 $s$ 为 $E_{jj}$ 的某个本征值，使 $s(1-s)$ 最大。由于 $E_{ji}E_{ij}\preceq E_{jj}-E_{jj}^2$，
$$
 B_{ij}\le2\sqrt{h_j s(1-s)}\le h_j(1-s)+s\le h_j+(1-h_j)\mathrm{Tr}\,E_{jj}.
$$

**仅列出第一行。** 此时 $v=1,\ 1\le u\le\sqrt2$。记 $\Delta=(S-\nu S_0)/c$，利用 (5) 展开，
$$
 \Delta=D_0+(u-1)(2-B_{1\mathcal B})+(u^2-1)J_1
 \ge(2-u)\Lambda+(u^2-1)J_1\ge0 . \tag{6}
$$

**列出前两行。** 此时 $\sum_{j\in\mathcal B}h_j=1$。因 $a\le1/2$，有 $u^2\le v^2+1$，所以
$$
 0\le w=u-v\le\sqrt2-1 .
$$
置 $l=\lambda_{\min}(V_{\mathcal B}^* V_{\mathcal B})$，其中 $V_{\mathcal B}$ 表示限制到余行。还有
$$
 B_{12}\le1-l,\qquad B_{1\mathcal B}+B_{2\mathcal B}\le2(1+l). \tag{7}
$$
第一个不等式因为 $E$ 在前两行的压缩介于 $0$ 与 $(1-l)I$ 之间，非对角块范数至多 $(1-l)/2$。第二个是[三项联合界](three-joint.md#1-固定两行后的三项负幅度)中的 Hilbert–Schmidt 估计。具体地，记前两行为 $\mathcal A$，$G=V_{\mathcal B}^*V_{\mathcal B}$，则
$$
 \|W'_{\mathcal A\mathcal B}\|_{\rm F}^2\le2,\qquad
 \|E_{\mathcal B\mathcal A}\|_{\rm F}^2=\mathrm{Tr}(G-G^2)
 \le1/2+l(1-l)\le(1+l)^2/2 .
$$
再令 $e=\min(l,\Lambda)$。由 (5)、(7)，有
$B_{1\mathcal B}+B_{2\mathcal B}\le 2+2e$。故
$$
 \begin{aligned}
 \Delta={}&D_0+(uv-1)(1-B_{12})+w(1-B_{1\mathcal B})\\
 &+(v-1)(2-B_{1\mathcal B}-B_{2\mathcal B})
 +(u^2-1)J_1+(v^2-1)J_2\\
 \ge{}&(1-w)\Lambda+(u-1)(v-1)e\ge0. \tag{8}
 \end{aligned}
$$
这也完成了 (4)。

余部的整体压缩 $W'_{\mathcal B\mathcal B}$ 未必半正定。但令
$$
 R=W'_{\mathcal B\mathcal B}+\mathrm{diag}(1-h_j)_{j\in\mathcal B}\otimes I ,
$$
则 $R\succeq0$。事实上，在任意行分量 $\xi_j$ 上，非对角项的绝对值之和不超过
$$
 \left(\sum_j\sqrt{h_j}\|\xi_j\|\right)^2-\sum_j h_j\|\xi_j\|^2
 \le\sum_j(1-h_j)\|\xi_j\|^2 .
$$
因此以下量非负，且展开 $\Delta$ 可得
$$
 \begin{aligned}
 J_*&=u^2J_1+v^2J_2+\mathrm{Tr}(R E_{\mathcal B\mathcal B})\\
 &=\Delta+\Lambda-uv(1-B_{12})-w(1-B_{1\mathcal B})
             -v(2-B_{1\mathcal B}-B_{2\mathcal B})\\
 &\le\Delta+(1+w)\Lambda+v(2-u)e .
 \end{aligned}
$$
由 (8) 和 $0\le e\le\Lambda$，得到
$$
 J_*\le K_*\Delta,\qquad
 K_*=\max\left\{\frac2{1-w},\frac{3-w}{1-w+(u-1)(v-1)}\right\}. \tag{9}
$$
这里将 $J_*-\Delta$ 的上界和 $\Delta$ 的下界写成 $\Lambda-e,e$ 的线性组合，分别比较两个系数即可。

## 3. 对称函数的增长

由 (4) 和 $P\ge P_0$，可用[三行稿比较引理](three-upper.md#2-三个行迹与两个对称函数)。于是 $a\le A$，只要 $P>P_0$ 或 $S>S_0$ 就有 $a<A$。我们还要用到
$$
 F-F_0\ge k(S-S_0),\qquad
 k=\begin{cases}
 4.1 & c\le0.17,\\
 4   & 0.17<c\le0.18,\\
 3   & c>0.18 .
 \end{cases} \tag{10}
$$
若 $P>P_0$，这里严格。

最后一档已证。为证前两档，回忆比较引理中先固定 $P_0$ 增加 $S$ 的一段。令沿途三个平方根为 $x\ge y\ge z$，$s=x+y+z,\ U=x+y$。该引理中 $dF/dS$ 的分子随 $U$ 递减，而正分母 $s(U-z)P_0z^2=(U^2-z^2)(U^2+z^2-1)z^2/2$ 随 $U$ 递增。固定 $z$，代入 $U=\sqrt{2-2z^2}$ 得到
$$
 \frac{dF}{dS}\ge\Phi(r)=\frac{2(1+2r^2)(3-4r-r^2)}{1-r^2},
 \qquad r=\frac z{\sqrt{2-2z^2}}\in[0,1/2].
$$
$\Phi$ 递减。导数的符号是 $r^3(r^2+2r-2)-7r^2+4r-1$ 的符号，显然严格负。

当 $c\le0.17$，有 $S\le(1-c)/2+\sqrt{2c(1-c)}<0.947$，故第一段始终有 $z^2<0.2$。否则沿途的三个平方被 $(0.5,0.3,0.2)$ 主序，因 $x^2\le A<1/2$。由平方根的凹性，其两两平方根乘积和至少为 $S(0.5,0.3,0.2)>0.948$，矛盾。在 $z^2=0.2$ 有 $\Phi>4.1$。同理当 $c\le0.18$，有 $S<0.9534$，而 $S(0.5,0.28,0.22)>0.954$，故 $z^2<0.22$，此时 $\Phi>4$。第二段固定 $S$ 增加 $P$ 时 $F$ 严格增加，这就证明了 (10)。

## 4. 余部迹至少为 $0.16$ 时的加权界

先看列出前两行的情形。将前两行、余行视为三组，令 $r_1=1/\sqrt a,\ r_2=1/\sqrt b,\ r_3=1/\sqrt c$，记 $I_1,I_2,I_3$ 为相应组的指标集，写
$$
 K_i=\mathrm{Tr}(W_{I_i I_i}T_{I_i I_i}) .
$$
由于 $DHD\preceq I$，有 $W'+I\succeq0$。用 (3) 在每组上求迹，完全同[三行稿式 (9)](three-upper.md#3-第三行迹至少为-320)，
$$
 \nu F-F_0\le\sum_i (r_i-r_j)(r_i-r_k)K_i ,
 \qquad \{i,j,k\}=\{1,2,3\}. \tag{11}
$$
这里 $K_2\ge0$，其系数非正。$K_1\le\alpha a J_1$，而 $K_3\le\alpha c\,\mathrm{Tr}(R E_{\mathcal B\mathcal B})$，因为 $T\preceq\alpha E,\ R\succeq W'_{\mathcal B\mathcal B},\ R\succeq0$。令
$$
 H_*=\max\left\{(1-1/u)(1/v-1/u),\ (1-1/u)(1-1/v)\right\}.
$$
由 (9) 及 $\alpha=(1-2C)/P_0\le4P_0\le4P=4cuv$，其中 $1-2C\le4AB$ 来自 $(1-2A)(1-2B)\ge0$，得到
$$
 \nu F-F_0\le \alpha H_* J_*
 \le4uv H_*K_* (S-\nu S_0). \tag{12}
$$

**检查标量系数。** 我们证明
$$
 4uv H_*K_*\le k . \tag{13}
$$
置
$$
 V_*=\frac{4uv H_*}{1-w},\qquad
 V_1=\frac{4(1-1/u)w}{1-w},\qquad
 V_3=\frac{4(u-1)(v-1)}{1-w}.
$$
有 $V_*=\max(V_1,V_3)$。若取第一项，利用 $K_*\le (3-w)/(1-w)$，只须验证 $(3-w)V_1<3$。当 $w\le0.38$ 时用 $u\le\sqrt{0.5/0.16}<1.77$，当 $0.38<w\le\sqrt2-1<0.415$ 时用 $2u\le1/w+w$ 得 $u<1.51$。将相应的 $u,w$ 上界代入即可，因为 $w(3-w)/(1-w)$ 在此递增。

若取第三项，则
$$
 4uv H_*K_*\le \max\{2 V_3,\ 3 V_3/(1+V_3/4)\}.
$$
下面给出 $V_3$ 的上界。对任意 $c\ge c_0$，令
$$
 u_0=\sqrt{1/(2c_0)},\quad v_0=\sqrt{1/(2c_0)-1},\quad w_0=u_0-v_0,\quad
 K=2/c_0-2 .
$$
对表中三个 $c_0$ 均有 $w_0\le1/3$ 且
$$
 V_3\le\frac{4(u_0-1)(v_0-1)}{1-w_0}.
$$

| $c_0$ | 右端上界 | $\max\{2V_3,3 V_3/(1+V_3/4)\}$ 上界 |
|---|---:|---:|
| $0.16$ | $2.04$ | $4.1$ |
| $0.17$ | $1.66$ | $4$ |
| $0.18$ | $4/3$ | $3$ |

为证此，置 $s=u+v$，有 $s^2+w^2=2/c-2\le K,\ sw\le1$，且
$$
 V_3=((s-2)^2-w^2)/(1-w).
$$
若 $0\le w\le w_0$，代入上界 $s=\sqrt{K-w^2}$，分子成为
$G(w)=K+4-2w^2-4\sqrt{K-w^2}$。
它递减且 $G(w)\ge G(w_0)=4(u_0-1)(v_0-1)\ge8/9$。所以
$$
 G(w)+(1-w)G'(w)\ge8/9-4w(1-w)\ge0.
$$
故该上界随 $w$ 递增。若 $w\ge w_0$，代入 $s=1/w$，上界成为
$(1-2w)^2/[w^2(1-w)]-w^2/(1-w)$，在这里递减。两者在 $w_0$ 处相等，证毕。表中常数直接由平方比较得到。这就证明了 (13)。

**仅列出第一行时。** 此时 $c=b=(1-a)/2\ge1/4$。因后续行缩放系数相同，可把后续指标任意分成两组。在 (11) 的展开中，无论这两组的行迹如何分配，$r_2=r_3$ 都使合计结果只与总和 $1-a$ 有关，后两组的 $K_i$ 系数也均为零。因此
$$
 \nu F-F_0\le \alpha (u-1)^2J_1
 \le 2\frac{u-1}{u+1}\Delta\le3(S-\nu S_0),
$$
中间一步由 (6)，$u=1$ 时直接成立。最后一步用 $u\le\sqrt2,\ c\ge1/4$。

综上两种情况都有
$$
 \nu F-F_0\le k(S-\nu S_0)\le k(S-S_0).
$$
结合 (10) 和 $F>0$，必有 $\nu=1,\ P=P_0$。还可得 $S=S_0$，因为 $c>0.18$ 时 (10) 在 $S>S_0$ 时也严格（增长路径上除单个端点外 $\Phi>3$），其余档次的增长率严格大于表中所取的 $k$。

## 5. 余部迹小于 $0.16$ 时的投影

此时一定列出了前两行，$b=d_2$，$c$ 是第三行起的总迹。由
$$
 S\le(1-c)/2+\sqrt{2c(1-c)}<0.939
$$
得 $P_0>0.401$。否则由 $C\ge1/2-2P_0^2$ 及 $A\le1/2$，三元组 $(A,B,C)$ 被 $(0.5,2\cdot0.401^2,0.5-2\cdot0.401^2)$ 主序。于是
$$
 S_0\ge0.401+1.802\sqrt{1/4-0.401^2}>0.939,
$$
与 (4) 矛盾。

若 $\nu>1$ 或 $a<A$，则由 (2) 及 $a\le A<1/2$，
$$
 M^2+N^2=\nu^2 A(1-A)>a(1-a).
$$
置 $w_*=\sqrt{a(1-a)-M^2}$。有 $N>w_*\ge\sqrt{ac}$，$w_*/c\ge\sqrt{a/c}\ge\sqrt{(1-c)/(2c)}>6/5$。前两行和余行之间可使用[投影估计第 1 至 3 节](upper-end.md#1-将第一负方向投影到前两行)。令 $\widehat M$ 为第一负方向投影到前两行再归一化后的负二次型。所需的结论为
$$
 w_*^2-ac<w_*(P-\widehat M)
 \le w_*(P-M)\frac{M+c}{M-ac/P}. \tag{14}
$$
这里 $w_*$ 可低于该稿式 (3) 的下限，具体说明如下。

* 因 $a\le1/2,\ a+b=1-c$，有 $P\ge\sqrt{1/4-c/2}>0.412$。从而 $M-ac/P>0.401-0.08/0.412>0$，投影估计式 (4) 直接给出第二步。
* 在前两个负方向的张成空间取垂直于第一方向归一化投影的单位向量，记其余行长度平方为 $k'$。因 $N>w_*>c$，有 $k'<1$。如投影估计式 (5)，在前两行换基后，有
$$
 w_*<N\le(1-k')(P'-\widehat M+a'/\lambda)+\lambda ck'.
$$
这里 $a'\ge b'$ 为换基后的行迹，$P'=\sqrt{a'b'}$。若可用 $\lambda=w_*/c$，则由 $a-b\le c,\ w_*\le P$，
$$
 P'-P=(a-a')(a'-b)/(P'+P)\le(a-a')c/w_* ,
$$
故得 (14) 的第一步。
* 余下 $k'>0$，归一化余部的最大 Schmidt 系数平方小于 $17/20$，且 $w_*<lc$，$l=7/4$。由 $ac\le w_*^2$ 和 $w_*>c$，投影估计式 (7) 的相同计算给出 $k'/(1-k')\le a/(l w_*)$。又 $a'-b\le c<0.16$ 及 $P>0.412$ 保证 $P'+a'/l\le P+a/l$。所以用 $\lambda=l$ 得
$$
 w_*< P-\widehat M+a/l+(lc-w_*)k'/(1-k')
 \le P-\widehat M+ac/w_* .
$$

然而
$$
 \begin{aligned}
 (P+M)(M-ac/P)&>0.813(0.401-0.08/0.412)\\
 &>0.299\cdot0.561>\sqrt{1/4-M^2}\,(M+c)\ge w_*(M+c).
 \end{aligned}
$$
这里 $M\mapsto\sqrt{1/4-M^2}(M+0.16)$ 在 $[0.401,0.5]$ 上递减。因此 (14) 与 $w_*^2-ac=P^2-M^2$ 矛盾，连 $P=M$ 也排除。于是 $\nu=1,\ a=A$。由比较引理中的严格性，$P=P_0,\ S=S_0$。至此定理 1 得证。

## 6. 取等见证

**定理 2。** 当三个系数都正且满足 (1) 时，若 $\alpha M+\beta N+\gamma L=1$，则 $W$ 为 Schmidt 系数 $\sqrt A,\sqrt B,\sqrt C$ 的纯态投影的部分转置，允许局部酉和补零。反过来，(1) 的标量条件取等时，这样的见证达到 1。

事实上，上述极值分析仍然适用。$P=P_0,\ S=S_0$ 给出 $(a,b,c)=(A,B,C)$，且 $\Delta=0$。若只列出第一行，由 (6) 及 $u<2$ 得 $\Lambda=0$，再由 (5)、(6) 的展开得 $D_0=0$。若列出前两行，由 (8) 得 $\Lambda=0$，再由 (5)、(7) 及 (8) 的展开得 $D_0=0$。故
$$
 -\mathrm{Tr}(W'E)=3=\mathrm{Tr}\,W'.
$$
由[三项总和取等分类](triangular.md#3-负谱和及其取等者)，$W'$ 是三个 Schmidt 系数均为 1 的未归一化纯态投影的部分转置。特别地其第一边际恰有三个非零本征值，均为 1。因此 $H$ 恰有三条非零本征值，必为 $a,b,c$。撤销合同即得结论。反向直接由 (2) 给出。
