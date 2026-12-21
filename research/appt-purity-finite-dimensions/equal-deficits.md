# 任意维数下等深的两个下偏差

令 $m,n\ge2$。以下用 $\Gamma$ 表示部分转置，块正指在所有乘积向量上的二次型非负。正算符说成态时默认先除以自身的迹。本文研究 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 的一个谱族。以下为解析证明稿，未经外部评审或形式化验证。

在 $3\times3$，等深结论已有[SuEgg1207 的公开稿](https://isitsolved.com/journal/2612.01697/a-sharp-separability-bound-for-rank-two-subtractions-on-two)。本文用块正矩阵的方向角估计处理全部有限维数，不作优先权主张。

**定理。** 设 $W$ 是 $\mathbb C^m\otimes\mathbb C^n$ 上的块正算符，$\lambda_1\ge\lambda_2$ 是最大的两个本征值。则
$$
  \lambda_1+\lambda_2\le c\,\mathrm{Tr}\,W,\qquad c=\frac{1+\sqrt2}{2}.
  \tag{1}
$$
常数在每个尺寸都最优。特别地，对秩二正交投影 $P$ 和 $0\le b\le1$，
$$
  I-bP\ \text{为 APPT}
  \ \Longleftrightarrow\ b\le 2(\sqrt2-1)
  \ \Longleftrightarrow\ I-bP\ \text{绝对可分}.
  \tag{2}
$$

由[非对角块迹范数界](joint-bound.md)，在第一因子任一行基下，
$$
 W_{ii}\succeq0,\quad d_i=\mathrm{Tr}\,W_{ii},\quad
 \|W_{ij}\|_1\le\sqrt{d_i d_j}.
 \tag{3}
$$
故只需处理 $\mathrm{Tr}\,W=1$。将证明对每个 $P$ 都有 $\mathrm{Tr}(WP)\le c$。相对于[双下偏差的初步估计](two-deficits.md)，这里还需要保留非对角块和两个对角块的相容性。

## 1. 单个矩阵元和两个对角块

**引理。** 对 $i\ne j$，若 $d_i d_j>0$，任取第二因子的单位向量 $u_i,u_j$，置
$$
 a_i=\frac{\langle u_i,W_{ii}u_i\rangle}{d_i},\qquad
 a_j=\frac{\langle u_j,W_{jj}u_j\rangle}{d_j}.
$$
则
$$
 |\langle u_i,W_{ij}u_j\rangle|
 \le\frac{\sqrt{d_i d_j}}2
 (1+\sqrt{a_i a_j}+\sqrt{(1-a_i)(1-a_j)}).
 \tag{4}
$$

**证明。** 先把第二因子压到包含 $u_i,u_j$ 的二维空间，第一因子只留 $i,j$。由[两比特 PPT 充要定理](https://arxiv.org/abs/quant-ph/9605038)及锥对偶，压缩后的块正矩阵为正半定矩阵加上另一正半定矩阵在第一因子上的转置。这里和锥闭，因为收敛列的迹有界，两个正半定矩阵各自的迹也有界，可取收敛子列。作谱分解后只需处理纯态投影和其部分转置，允许向量不归一。

对一个纯态项，设两行的长度为 $s_i,s_j$，单位方向为 $v_i,v_j$。长度为零时此项的目标矩阵元为零。设
$\cos\theta_k=|\langle u_k,v_k\rangle|$，角度均取 $[0,\pi/2]$。未转置时，目标矩阵元绝对值除以 $s_i s_j$ 为 $\cos\theta_i\cos\theta_j$。转置后为 $\cos\phi\cos\psi$，其中
$\cos\phi=|\langle u_i,v_j\rangle|,\ \cos\psi=|\langle u_j,v_i\rangle|$。
由单位方向角距离的三角不等式，
$$
  \phi+\psi\ge|\theta_i-\theta_j|.
$$
三角不等式可直接把两个端点向量沿中间向量及其正交补展开，再用 Cauchy–Schwarz 得到。两种乘积都至多
$\cos^2((\theta_i-\theta_j)/2)$，转置情形用
$\cos\phi\cos\psi\le\cos^2((\phi+\psi)/2)$。
所以每一项的上界为
$$
 \tfrac12(s_i s_j+s_i\cos\theta_i\,s_j\cos\theta_j+
                      s_i\sin\theta_i\,s_j\sin\theta_j).
$$
对这三项分别求和并用 Cauchy–Schwarz，得到 (4)。压缩时丢掉的对角迹只增加第一项和第三项的上界。证毕。

## 2. 将秩二投影分成两组行

以 $P$ 的两个正交单位列向量构成等距映射 $V$，使 $VV^*=P$。可选择两侧所需的基，使行块 $X_i=(\langle e_i|\otimes I)V$ 满足
$$
 X_1^*X_1=X\,\mathrm{diag}(1,t^2),\quad
 X_2^*X_2=X\,\mathrm{diag}(t^2,1),\quad
 X_j^*X_j=g_j I_2\quad(j\in T=\{3,\ldots,m\}).
 \tag{5}
$$
这里 $0\le t\le1,\ g=\sum_{j\in T}g_j,\ X=(1-g)/(1+t^2)$。

事实上，只要剩余行空间的维数至少三，两列在其上的 Gram 矩阵是标量阵，故两个对角元之差和非对角元的实、虚部对应三个无迹 Hermitian 二次型。用 [Au-Yeung 与 Poon 的联合数值域凸性](https://faculty.sites.iastate.edu/ytpoon/files/inline-files/02.pdf)取共同零点作为一行。归纳到最后两行。这两行的 Gram 矩阵之和为 $(1-g)I_2$。将两行的迹取成相等，只需对相应的二维 Hermitian 型先取本征基，再作归一化的和、差。最后作一次列酉变换同时对角化两个 Gram 矩阵。若 $g=1$ 取 $t=1$ 即可。整个过程只改变 $P$ 的表示。

设 $A=d_1+d_2,\ h=1-A$。将第一行的两列单位方向记作 $u_1,v_1$，第二行按倒序记作 $v_2,u_2$，即 $u_1,u_2$ 都对应较长的列。每行内部正交，零列的方向可补齐。对 $j\in T$ 按原次序记 $u_j,v_j$。令
$$
 e_i=1-\langle u_i,W_{ii}u_i\rangle/d_i\quad(i=1,2),\qquad
 e=(d_1e_1+d_2e_2)/A .
$$
分母为零的比例可任取 $[0,1]$ 中的值。置 $D=1+t^2$，
$$
 U=\sqrt{A(1-g)},\quad V_0=\sqrt{hg},\qquad U+V_0\le1 .
$$

**前两行内部。** 对角项之和至多 $XA[1-(1-t^2)e]$，因为每行短列方向的贡献至多取完剩余迹。又 $\|X_1 X_2^*\|_\infty=t X$，由 (3) 非对角项之和至多 $2tX\sqrt{d_1 d_2}\le t XA$。故这一部分至多 $U^2 B$，其中
$$
 B=\frac{1+t-(1-t^2)e}{D}.
$$

**其余行内部。** 由 (3) 至多
$\sum_{j,k\in T}\sqrt{g_j d_j g_k d_k}\le gh=V_0^2$。

**两组之间。** 固定 $j\in T$，记
$$
 b_1=\langle u_j,W_{jj}u_j\rangle/d_j,\qquad
 b_2=\langle v_j,W_{jj}v_j\rangle/d_j .
$$
它们非负且 $b_1+b_2\le1$，$d_j=0$ 时令二者为零。在 $i=1,2$ 与 $j$ 间，按两列展开 $\mathrm{Tr}(W_{ij}P_{ji})$。两个矩阵元的绝对值之和不超过 $\sqrt{d_i d_j}$，因为两端均是正交方向，可用相位校正后和一个范数为 1 的部分等距映射配对。短列系数是长列的 $t$ 倍。对长列多出的 $1-t$ 部分用 (4)，于是
$$
 |\mathrm{Tr}(W_{ij}P_{ji})|
 \le\frac{\sqrt{Xg_j d_i d_j}}2
 \left[1+t+(1-t)
 \left(\sqrt{(1-e_i)b_i}+\sqrt{e_i(1-b_i)}\right)\right].
$$
对 $i=1,2$ 求和。常数部分用 $\sqrt{d_1}+\sqrt{d_2}\le\sqrt{2A}$。令 $s=b_1+b_2$，后两项按 Cauchy–Schwarz 合计至多为 $\sqrt A$ 乘
$$
 \sqrt{(1-e)s}+\sqrt{e(2-s)}
 \le 1+\min\{\sqrt e,\sqrt2-1\}.
$$
左边总不超过 $\sqrt2$。当 $e\le1/2$ 时它在 $0\le s\le1$ 上非减，故也不超过 $\sqrt{1-e}+\sqrt e$。再对 $j$ 求和，用 $\sum_j\sqrt{g_jd_j}\le\sqrt{gh}$（仅对 $T$ 求和），计入共轭项。两组之间至多为 $2UV_0 F$，其中
$$
 r=\sqrt2-1,\quad z=\min\{\sqrt e,r\},\qquad
 F=\frac{\sqrt2(1+t)+(1-t)(1+z)}{2\sqrt D}.
$$
合起来，
$$
 \mathrm{Tr}(WP)\le B U^2+2 F U V_0+V_0^2 . \tag{6}
$$

## 3. 一个标量不等式

对上面的全部参数有
$$
  B\le c,\qquad F\le c+\sqrt{(c-B)(c-1)}. \tag{7}
$$
以下小数均为精确有理数。令 $p=c-1=r/2$，则 $cp=1/4$，
$$
 D(c-B)=c(t-r)^2+(1-t^2)e,\qquad
 \sqrt D(F-c)=\delta+(1-t)z/2,\quad
 \delta=pt-\frac{ct^2}{1+\sqrt D}.
$$
由于 $e\ge z^2$，只需证明
$$
 \delta_++(1-t)z/2\le
 \sqrt{(t-r)^2/4+p(1-t^2)z^2},\qquad \delta_+=\max(0,\delta).
 \tag{8}
$$

当 $t\ge0.355$ 时 $\delta\le0$，因为 $p t\le c(\sqrt D-1)$ 等价于 $t=0$ 或 $t\ge2cp/(c^2-p^2)=1/(2\sqrt2)$。同时 $(1-t)^2/4\le p(1-t^2)$。于是 (8) 成立。

当 $0\le t\le0.355$，有 $0.207<p<0.208,\ 0.414<r<0.415$ 及 $c/(1+\sqrt D)>0.58$。故 $\delta\le0.208t-0.58t^2<0.019$。

* 若 $0\le t\le0.2$，将 (8) 左端平方减去 $p(1-t^2)z^2$。所得至多为
  $$
   0.019^2+0.019\cdot0.415+
   \left((1-t)^2/4-p(1-t^2)\right)z^2.
  $$
  在 $t\le0.1$ 时括号至多为 $0.043$，所以上界小于 $0.314^2/4$。在 $0.1\le t\le0.2$ 时括号非正，所以上界小于 $0.214^2/4$。两者都足够。
* 若 $0.2\le t\le0.355$，则 $(1-t)/(4p(1+t))<0.81$。当 $t\le0.3$ 有 $2\delta_+/(r-t)<0.038/0.114$。当 $t\ge0.3$，二次上界降到 $0.0102$ 以下或等于此数，故 $2\delta_+/(r-t)<0.0204/0.059$。这两个比值均小于 $0.35$。将 (8) 左端写作向量
  $$
   \left(\frac{2\delta_+}{r-t},\frac{1-t}{2\sqrt{p(1-t^2)}}\right)
  $$
  与 $((r-t)/2,\sqrt{p(1-t^2)}z)$ 的内积。前一个向量的范数平方小于 $0.35^2+0.81<1$，故得 (8)。

由此证得 (7)。把它代入 (6)，得到
$$
 \mathrm{Tr}(WP)\le c(U+V_0)^2-
 \left(\sqrt{c-B}\,U-\sqrt{c-1}\,V_0\right)^2\le c.
$$
对 $P$ 取最大即为 (1)。

## 4. 达界和谱判据

纯态部分转置最大的两个本征值为 $q_1^2,q_1q_2$，其中 $q_1,q_2$ 为前两个 Schmidt 系数。两者之和最大为 $c$，在 $q_2=r q_1,\ q_1^2+q_2^2=1$ 取到。这给出块正见证的等号例子。

对 $I-bP$ 的任意酉共轭，PPT 要求其与所有纯态部分转置的配对非负。全局酉共轭让 $P$ 遍历全部秩二投影，故恰要求 $bc\le1$。由 (1)，此时与每个块正算符配对都非负，由可分锥对偶性得到绝对可分性。反向由可分必为 PPT 即得。这证明 (2)。

[不等深的两个下偏差](deficit-arc/README.md)已有一段精确判据。与本稿的端点作凸组合可给出其间的充分条件，凸组合本身不能推出整段曲线。

随后用不同的行基选取和有理数区间检验，得到[全部比例的精确解](deficit-disk/README.md)。
