# 任意维数下两个上偏差的圆盘判据

**定理 1。** 对任意有限维双系统上的块正算符 $W$，记其负本征值中绝对值最大的两项为 $M\ge N$，不足补零。则
$$
 \boxed{\quad M^2+N^2\le \tfrac14(\mathrm{Tr}\,W)^2.\quad} \tag{1}
$$
当 $N>0$ 且取等时，相应两个正交单位负本征向量在局部酉和相位变换后为
$$
 (|12\rangle-|21\rangle)/\sqrt2,\qquad
 (|13\rangle-|31\rangle)/\sqrt2 .
$$

**定理 2。** 设 $m,n\ge3$，$x,y\in\mathbb C^m\otimes\mathbb C^n$ 为任意正交单位向量，$\alpha,\beta\ge0$。则
$$
 \boxed{\quad I+\alpha xx^*+\beta yy^*\text{ 为 APPT}
 \quad\Longleftrightarrow\quad \alpha^2+\beta^2\le4
 \quad\Longleftrightarrow\quad
 I+\alpha xx^*+\beta yy^*\text{ 绝对可分}.\quad}
$$
这里的两个上偏差不要求等高，向量没有 Schmidt 秩限制。定理只处理其余谱值全部相等的这一族。[一般的 APPT 与绝对可分问题](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)允许其余谱值彼此不同。

**证明的范围。** 本文是含整数区间检验的书面研究稿，未经独立同行评审或形式化核验。[双 qutrit 的证明](row-angle.md)与[等高证明](sharp-two.md)处理了部分情形。这里使用[多行分解](multirow-coupling.md)和[投影估计](upper-end.md)前四节中关于单个见证的结论，无须此前两个上偏差的区间检验结果。第 4 节的整数程序只核验本文的三个标量参数。所有有限小数均为精确有理数。

## 1. 极大者和第一行

按[基本块估计](joint-bound.md#1-联合界)，非零 $W$ 可归一化到迹一，任意固定尺寸下这个截面紧。取使 $\nu=\sqrt{M^2+N^2}$ 最大的见证，考虑 $\nu\ge1/2,\ N>0$。只有一个负幅度时 (1) 已由单项界得到。以下取 $x,y$ 为 $-M,-N$ 的正交单位本征向量，记
$$
 q=M/\nu,\quad p=N/\nu,\qquad m_0=q/2,\quad n_0=p/2,\qquad
 T=qxx^*+pyy^*,\qquad \rho=T^2.
$$
$WT=-\nu\rho$。由反序配对及 Cauchy–Schwarz，任意块正 $Y$ 都有 $-\mathrm{Tr}(YT)\le\nu\,\mathrm{Tr}\,Y$，在 $W$ 处取等。对任意局部 Hermitian $L$，取 $Y=(I+u L)W(I+u L)$ 在 $u=0$ 求导，得到
$$
 H=\mathrm{Tr}_2 W=\mathrm{Tr}_2\rho,\qquad
 \mathrm{Tr}_1 W=\mathrm{Tr}_1\rho . \tag{2}
$$

在 $H$ 的降序本征基中按第一因子分块。记 $a,b$ 为前两项，$t=1-a-b$，$P=\sqrt{ab},\ Q=\sqrt{at}$。若 $t=0$，由[两行总和界](upper-end.md#1-将第一负方向投影到前两行)有 $M+N\le1/2$，排除。局部维数为一时块正就是正半定，亦无需考虑。

置
$$
 u=\|x_1\|^2,\quad v=\|y_1\|^2,\quad
 J_x=x_1^*W_{11}x_1,\quad J_y=y_1^*W_{11}y_1 .
$$
由 (2)，$q^2u+p^2v=a$。第一行的迹恒等式给出
$$
 \nu a+qJ_x+pJ_y\le \sqrt{a(1-a)}/2\le1/4 . \tag{3}
$$
确实，记 $V_i=[x_i,y_i]$，$D=\mathrm{diag}(q,p)$，$G_i=V_i^*V_i$。左边为 $-\sum_{j>1}\mathrm{Re}\,\mathrm{Tr}(W_{1j}V_j D V_1^*)$。用 $\|W_{1j}\|_1\le\sqrt{a H_{jj}}$、Cauchy–Schwarz 和
$$
 \sum_{j>1}\|V_1D V_j^*\|_\infty^2
 \le\mathrm{Tr}\,G_1D(I-G_1)D
 =1/4-\|D^{1/2}(G_1-I/2)D^{1/2}\|_{\mathrm F}^2
$$
即得 (3)。因此
$$
 h=1/2-a\ge0,\qquad qJ_x+pJ_y\le h/2 .
$$
单独对 $y$ 的第一行有 $Nv+J_y\le\sqrt{a(1-a)v(1-v)}$，所以
$$
 \eta=v-1/2\ \le\ \frac{q^2}{2(1+p^2)} . \tag{4}
$$

## 2. 两个方向分别受到的限制

若 $M\ge0.41$，由[投影估计第 4 节的首段](upper-end.md#4-两个负幅度的标量限制)，已有 $\nu=1/2$ 且 $a=1/2$。以下设 $M\le0.41$。故
$$
 0.3276=1-0.82^2\le p^2\le1/2,\qquad q^2=1-p^2 .
$$
令
$$
 d=P^2-m_0^2,\qquad
 \Delta=d+h^2=n_0^2-Q^2,\qquad
 U=(d+q^2 h^2)/a .
$$
由[局部缩放界](two-spikes-all/README.md#2-局部变换给出的一族算符不等式)，$M\le P$，故 $d\ge0$。直接展开有
$$
 b=q^2/2+h q^2+U,\qquad t=p^2/2+h p^2-U,\qquad b\ge t .
$$
若 $d=h=0$，则 $M\le P=m_0$，已得 $\nu=1/2,\ a=1/2$。反设 $d+h>0$。

记 $g=\sum_{i\ge3}\|x_i\|^2$，$j=\|y_2\|^2$。以下三条是关键，
$$
 \begin{aligned}
 \Delta(m_0-Q^2/P)&\le n_0(P-m_0)(m_0+t), \tag{5}\\
 g&\ge \frac{B}{m_0+t+B},\qquad B=\frac{\Delta}{n_0}-(P-m_0), \tag{6}\\
 (b-t)j&\ge L_0=\frac{\Delta Q}{(n_0+Q)a}. \tag{7}
 \end{aligned}
$$

**前两条。** 按[投影估计第 1 至 3 节](upper-end.md#1-将第一负方向投影到前两行)，记 $\widehat x$ 为 $x$ 在前两行的投影归一化，$\widehat M=-\langle\widehat x,W\widehat x\rangle$。取该文的 $w=n_0$，有 $w\le N$，$w^2=1/4-m_0^2\ge1/4-M^2$。那里假定 $M>1/\sqrt8$，此处还可能有 $M=m_0=n_0=1/\sqrt8$。在等号情形，仍有 $Q^2/P=(n_0^2-\Delta)/P<m_0$ 以及 $w/t\ge(1+\sqrt2)/2>6/5$，故相同证明逐步适用。

那里的式 (6) 保留平方损失后给出
$$
 n_0^2-at\le n_0(P-\widehat M).
$$
具体地，能直接选择参数时有 $a'\le a\le1/2$，故可保留 $(1/2-a')^2\ge h^2$。剩余情形已经直接得到这条不等式。再用该文式 (4)，得到
$$
 \frac{\Delta}{n_0}\le P-\widehat M
 \le P-M+(M+t)\frac g{1-g}
 \le (P-M)\frac{M+t}{M-Q^2/P}.
$$
最右端在 $M>Q^2/P$ 上递减，降到 $m_0$ 即得 (5)。中间不等式给
$g\ge (\Delta/n_0-P+M)/(\Delta/n_0-P+2M+t)$。这个分式对 $M$ 递增，因其导数的分子为 $P+t-\Delta/n_0\ge P+t-n_0>0$，故有 (6)。注意 $B\ge0$，因为 $P-m_0=d/(P+m_0)$。

**第三条。** 在局部缩放界中取 $r=\sqrt{a/t}\ge1$，对角费用为第一行 $a/r=Q$，第二行 $rb$，其余各行至多 $rt=Q$。在 $y$ 上检验，有 $n_0\le N\le Q+r(b-t)j$，即 (7)。

## 3. 改变两个本征向量的第一行

置
$$
 X=1/q-1-2h-U/q^2,\qquad
 Y=1/p-1-2h+U/p^2,\qquad
 c_x=(1-q)^2/(2q),\quad c_y=(1-p)^2/(2p).
$$
在 $W+H\otimes I\succeq0$ 中检验第一行乘 $q$ 的 $x$，得到
$$
 0\le -M[1-2(1-q)u]+(1-q)^2J_x+a q^2u+b(1-u-g)+tg .
$$
第一、二项来自 $Wx=-Mx$，余行的对角费用用 $t$ 上界。因 $q,p>1/2$，分别把 $M,N$ 下调到 $m_0,n_0$ 只会放宽必要条件。对 $y$ 第一行乘 $p$ 同理，得到
$$
 0\le -n_0[1-2(1-p)v]+(1-p)^2J_y+a p^2v+bj+t(1-v-j).
$$
代入 $b,t$，用 $q^2(1/2-u)=h+p^2\eta$ 整理，
$$
 \begin{aligned}
 X(h+p^2\eta)+(b-t)g &\le U/2+(1-q)^2J_x,\\
 p^2Y\eta &\ge U/2+(b-t)j-(1-p)^2J_y .
 \end{aligned} \tag{8}
$$
当 $Y>0$，用 (4)、(7) 及 $pJ_y\le h/2$ 得
$$
 U/2+L_0-c_y h\le \frac{p^2Y q^2}{2(1+p^2)} . \tag{9}
$$
当 $X,Y>0$，用 $Y$ 乘 (8) 第一行，$X$ 乘第二行消去 $\eta$。由 $qJ_x+pJ_y\le h/2$、(6)、(7)，得到
$$
 XY h+(X-Y)U/2+Y(b-t)\frac{B}{m_0+t+B}+X L_0
 \le h\max(Yc_x,Xc_y). \tag{10}
$$
关键是同时保留投影产生的 $B$ 项及第二方向的 $L_0$ 项。

## 4. 三个标量参数的闭区间检验

另有一份独立的[固定多项式系数证明](upper-coefficients.md)，将 (5)、(9)、(10) 取非负加权组合，只须在八个固定盒上核算三个多项式。两种方法任选其一即可完成这一节，均使用前面的矩阵推导。

[核验程序](upper-disk-check.py)以整数端点做区间运算。待排除的三个参数为
$$
 p^2\in[0.3276,1/2],\qquad D=d+h\in(0,0.15],\qquad \theta=d/D\in[0,1] .
$$
确实，$a\ge P\ge1/\sqrt8$ 给出 $h<0.147$，故
$d+h\le a^2-1/8+h=1/8+h^2<0.15$。

为避免在 $D$ 趋于零时出现恒等式，置
$$
 \begin{gathered}
 r=1-\theta,\quad h=rD,\quad d=\theta D,\qquad
 G=\theta+hr,\quad \delta=\theta/(P+m_0),\\
 U'=(\theta+q^2hr)/a,\quad L'=GQ/[(n_0+Q)a],\quad
 B'=G/n_0-\delta .
 \end{gathered}
$$
即 $G,\delta,U',L',B'$ 分别等于 $\Delta,P-m_0,U,L_0,B$ 除以 $D$。约去公因子后，以下检验包括 $D=0$ 端点。程序以 $P^2=q^2/4+d,\ Q^2=p^2/4-DG,\ t=Q^2/a,\ b-t=(P^2-Q^2)/a$ 计算。每个闭盒满足下列任一条件即可排除。

1. $P^2>a^2$ 或 $Q^2<0$。若 $Q^2$ 的区间和负半轴相交，则仅保留非负部分。
2. $G(m_0-Q^2/P)>n_0\delta(m_0+t)$，违反 (5)。
3. $Y>0$ 且 $D(U'/2+L'-c_y r)>p^2Yq^2/[2(1+p^2)]$，违反 (9)。
4. $X,Y>0$ 且
$$
 XYr+(X-Y)U'/2+Y(b-t)B'/(m_0+t+DB')+XL'
 >r\max(Yc_x,Xc_y),
$$
违反 (10)。这里可用 $B'\ge0$，因为 $G\ge\theta$ 且 $P+m_0\ge n_0$。

程序以 $10^{-12}$ 为端点单位，使用 Python 任意精度整数，乘除均向外取整，开根用整数平方根向下取整并给上端加一个单位。无法排除时，将三个边长分别乘 $6,7,1$，取最大者对应的边在网格中点向下取整处分成两个闭区间。两者共享这个端点，覆盖原区间。任何未解决的末端盒或不合法的算术都会中止，不能产生通过结果。

在本目录用 Python 3.10 或以上版本运行，无第三方依赖，

```sh
python3 -B upper-end-check.py
python3 -B upper-disk-check.py
```

第一个程序复算[多行分解](multirow-coupling.md)的系数表及[端弧稿](upper-end.md)的可选系数表。第二个程序覆盖本文参数盒，最大深度 30，各项排除的末端盒数如下。

| 检验 1 | 检验 2 | 检验 3 | 检验 4 | 合计 |
|---:|---:|---:|---:|---:|
| 204 | 15844 | 8348 | 21931 | 46327 |

因此 $D>0$ 不可能，必有 $\nu=1/2,\ a=1/2$，定理 1 的不等式得证。该检验只负责第 4 节的标量结论，前面的矩阵论证仍须按书面证明阅读。

## 5. 取等及谱判据

当 $N>0$ 且 (1) 取等，归一化后的 $W$ 已经是极大者，故 $a=1/2$。于是 (3) 中的全部估计都取等，$G_1=I_2/2$。任意保持第一行的酉换基仍有取等，因此其余行块 $V_j$ 的任意线性组合秩至多一。由[投影估计的取等分类](upper-end.md#5-取等的两个方向)中相同的公共像直线论证，得到定理 1 的两个方向。反过来，对 Schmidt 系数为 $(1,q,p)/\sqrt2$ 的纯态投影作部分转置，负幅度为 $q/2,p/2,pq/2$，当 $q,p>0,\ q^2+p^2=1$ 时前两项取等，方向正如所述。

还可直接确定整个见证。令 $M_2=M,\ M_3=N$。由共同边际，第一边际为对角阵，$d_1=1/2,\ d_2=2M^2,\ d_3=2N^2$，其余行都消失。用两条反对称方向的期望及乘积对角非负性得到
$$
 M_j\le \mathrm{Re}\langle j|W_{1j}|1\rangle\le
 \|W_{1j}\|_{\rm F}\le\sqrt{d_1 d_j}=M_j,\qquad j=2,3.
$$
于是 $W_{1j}=M_j|j\rangle\langle1|$ 且 $\langle1|W_{jj}|1\rangle=0$。在 $|z^*W_{1j}z|\le\sqrt{(z^*W_{11}z)(z^*W_{jj}z)}$ 中取 $z=e_1+\zeta e_j$，$\zeta$ 为均匀相位。平均后用 Cauchy–Schwarz，$M_j$ 不超过两个对角块在 $\mathrm{span}(e_1,e_j)$ 上的迹的几何平均值。两个迹分别至多为 $d_1,d_j$，取等说明支撑均在该平面中。对 $W_{11}$ 取两个平面的交，对 $W_{jj}$ 用上述零对角元，得 $W_{ii}=d_i|i\rangle\langle i|$。对任意 $z$，正半定矩阵 $(z^*W_{ij}z)_{ij}$ 的包含第一行的所有二阶主子式都为零，故在 $z_1\ne0$ 时由第一行列确定。于是 $z^*W_{23}z=\sqrt{d_2d_3}\,\bar z_3 z_2$。由连续性和极化，$W$ 就是 $\sum_{i=1}^3\sqrt{d_i}|ii\rangle$ 对应的纯态投影的部分转置。

对定理 2，在 $\alpha^2+\beta^2\le4$ 时由 (1)、反序配对和 Cauchy–Schwarz，任一酉轨道方向与每个块正见证配对都非负，故绝对可分。反过来不妨设 $\alpha\ge\beta$。若 $\alpha^2+\beta^2>4$，取 $(q,p)=(\alpha,\beta)/\sqrt{\alpha^2+\beta^2}$，用上面的纯态部分转置见证（$p=0$ 也允许）。有某个酉方向的配对为 $1-\sqrt{\alpha^2+\beta^2}/2<0$，因此不能 APPT。绝对可分必为 APPT，证明完毕。
