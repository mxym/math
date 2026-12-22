# 最大本征值与迹范数的锐界，及只有一项位于下端的谱

本篇研究 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。[联合负谱稿](joint-bound.md)给出了头部有一个例外大值的判据。这里处理另一端，除了两档平台及其之间可以自由变化的中段，允许再有一个更低的谱值。证明是有限维解析论证，不使用数值程序。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

## 1. 结论

设 $2\le m\le n$，$N=mn$，$R=m(m-1)/2,\ J=m(m+1)/2$。对迹一块正算符 $W$，记 $\lambda=\lambda_{\max}(W)$，$\nu=\mathrm{Tr}\,W_-$ 为所有负本征值的绝对值之和。写 $\mathbf1$ 为 $m$ 维全一列向量，$e_1$ 为第一坐标向量。

**定理 1。** 对每个 $t\ge0$，
$$
 \boxed{\quad
 1+2\nu+t\lambda=\|W\|_1+t\lambda
 \ \le\ C_m(t):=\lambda_{\max}(\mathbf1\mathbf1^*+t e_1e_1^*)
 =\frac{m+t+\sqrt{(m-t)^2+4t}}{2}.
 \quad} \tag{1}
$$
当 $t>0$，取等当且仅当 $W$ 是纯态投影的部分转置，该纯态的 Schmidt 系数是右端矩阵最大本征值的正单位本征向量。这里允许局部酉变换。$t=0$ 的锐性由 $m$ 个相同的 Schmidt 系数给出，未在该端点断言取等者唯一。

等价地，置 $a=\max(1/m,\lambda)$，则
$$
 1+2\nu\le(\sqrt a+\sqrt{(m-1)(1-a)})^2 . \tag{2}
$$
由此，同一组 Schmidt 系数可以同时控制最大正本征值和全部负幅度之和。

**定理 2。** 取 $b\ge0,\ 0\le p\le1$，考虑降序谱
$$
 (1+b)^{[R]},\qquad c_1,\ldots,c_{N-m^2},\qquad
 1^{[J-1]},\qquad 1-p,\qquad 1\le c_i\le1+b . \tag{3}
$$
上标表示重数，判定前可除以迹。下列三件事等价。

* 该谱为 APPT。
* 参数满足
$$
 \boxed{\quad b\le\frac2{m-1},\qquad
 p\le 1-\frac{(m-1)b^2}{2(2-(m-2)b)}.\quad} \tag{4}
$$
* 该谱绝对可分。

实际上，(4) 保证 $I+bX-B$ 绝对可分，其中 $0\preceq X\preceq I,\ B\succeq0,\ \mathrm{Tr}\,B\le p$，不要求二者对易。中段不存在时 (3) 也适用。因此对 $R\le k\le N-J$，这给出 $I+bP-pzz^*$ 的完整判据，其中 $P$ 是秩 $k$ 的正交投影，$z$ 是其核中的单位向量。

## 2. 一个带两个矩的标量上界

对 Hermitian 收缩 $T$ 和单位向量 $z$ 写
$$
 c=z^*Tz,\qquad h=z^*T^2z .
$$
令 $s>0,\ 0<\theta<1$，定义
$$
 y_0=\frac{s-1+\sqrt{(1-s)^2+4s\theta}}2,\quad
 D=2y_0+1-s,\quad \tau=s/(1+y_0).
$$
于是 $0<y_0<s$，$D>0$，$s-y_0=\tau(1-\theta)$。

**引理 3。** 有
$$
 \lambda_{\max}(T+szz^*)\le
 1+y_0+\frac{(s-\tau)(c-\theta)+\tau(h-\theta)}D . \tag{5}
$$
取等要求 $c=h=\theta$。

证明。令 $G=I-T\succeq0$。当 $c<1$，由 Cauchy–Schwarz，
$$
 T\preceq I-\frac{Gzz^*G}{1-c}=:T_0 .
$$
右侧算符在直线 $\mathbb C Gz$ 上的本征值为 $r=(c-h)/(1-c)$，在其正交补上为 1，且 $z^*T_0 z=c$。因此在需要时补一个本征值 1 后，$\lambda_{\max}(T_0+szz^*)=1+y$，其中 $y$ 是
$$
 y^2+(1-r-s)y=s(c-r)
$$
的较大根。确实，沿 $Gz$ 和正交方向，$z$ 的分量模平方依次为 $(1-c)/(1-r)$ 和 $(c-r)/(1-r)$，写出二阶特征方程即得。若 $c=1$，直接取 $r=0,\ y=s$，满足同一方程且 $c-h=r(1-c)$。总有 $0\le y\le s$。

置 $\delta=y-y_0$。从两条根方程相减得到
$$
 s(c-\theta)=D\delta+\delta^2+r(s-y).
$$
用 $c-h=r(1-c)$ 和 $\tau=s/(1+y_0)$，整理得恒等式
$$
 (1+y_0)[s(c-\theta)-\tau(c-h)-D\delta]
 =(1+y_0)\delta^2-(s-y)r(\delta-r).
$$
由 $r(\delta-r)\le\delta^2/4$ 及 $s<1+y_0$，右端非负，等号要求 $\delta=0$。此时 $s>y_0$，还须 $r=0$，所以 $c=h=\theta$。这就证明 (5)。

## 3. 同时均匀化两条对角线

取 $u$ 为 $W$ 对应 $\lambda$ 的单位本征向量，$U=\mathrm{sign}(W)$，在核上取 $+1$。第一因子可以选一组正交基，使
$$
 \mathrm{Tr}\,W_{ii}=1/m,\qquad \|u_i\|^2=1/m\qquad(1\le i\le m). \tag{6}
$$
下标 $i$ 表示行，$ij$ 表示分块。为说明 (6)，取 $W,uu^*$ 的第一边际各减去 $I/m$，得到两个无迹 Hermitian 矩阵。它们的联合数值域是凸集，所以包含任一正交基所给各点的均值零点。选出一个共同零方向，压到其正交补后仍无迹，归纳即得。这里的凸性也可直接看出。任取两个单位向量，只需限制到它们张成的至多二维空间。二维时两个期望值是三维单位球面的仿射像，因线性部分有非零核，球面和实心球的像相同。球面参数可取 $2\mathrm{Re}(\bar x y),2\mathrm{Im}(\bar x y),|x|^2-|y|^2$，其中 $|x|^2+|y|^2=1$。

记 $f_i=\sqrt m\,u_i$。由[非对角块迹范数界](joint-bound.md#1-联合界)，每块 $\|W_{ij}\|_1\le1/m$，包括对角块。因此对 $t>0,\ s=t/m$，
$$
 \|W\|_1+t\lambda=\mathrm{Tr}\,[W(U+tuu^*)]
 \le\frac1m\sum_{i,j}\|U_{ij}+s f_i f_j^*\|_\infty . \tag{7}
$$
这里 $\|\cdot\|_1$ 是迹范数，$\|\cdot\|_\infty$ 是算符范数。逐块取 Hermitian 扩张
$$
 T_{ij}=\begin{pmatrix}0&U_{ij}\\U_{ij}^*&0\end{pmatrix},\qquad
 z_{ij}=2^{-1/2}\binom{f_i}{f_j},\qquad
 w_{ij}=2^{-1/2}\binom{f_i}{-f_j}.
$$
每个 $T_{ij}$ 都是收缩。(7) 右侧各项为
$\lambda_{\max}(T_{ij}+s z_{ij}z_{ij}^*-s w_{ij}w_{ij}^*)$，删去负的秩一项后可用 (5)。相应的两个矩为
$$
 c_{ij}=\mathrm{Re}\,f_i^*U_{ij}f_j,\qquad
 h_{ij}=(\|U_{ij} f_j\|^2+\|U_{ij}^* f_i\|^2)/2.
$$
因为 $Uu=u$，有 $\sum_{ij} c_{ij}=m$。又因为 $U$ 酉，按行或列求和给出 $\sum_{ij}h_{ij}=m$。故取 $\theta=1/m$，(5) 在全部 $m^2$ 个块上求和时两个修正项都消失。由 (7)，
$$
 \|W\|_1+t\lambda\le m(1+y_0)= C_m(t) .
$$
$t=0$ 由连续性得到。

## 4. 锐性和取等

若 $t>0$ 时在 (1) 取等，则所有块都必须在引理 3 取等，(7) 右侧的每个算符范数都恰为 $1+y_0>1$。矩阵 $U_{ij}+s f_i f_j^*$ 的第二奇异值至多为 1，因为在 $f_j^\perp$ 上它是收缩。因此迹范数对偶取等迫使 $W_{ji}$ 秩一且迹范数为 $1/m$。更具体地，在 $W_{ji}$ 的奇异分解中，每个非零奇异值对应的项必须选取另一个矩阵的最大奇异向量，而这个方向单重。故 $\|W\|_{\rm F}^2=\sum_{ij}\|W_{ij}\|_{\rm F}^2=1$。

由[平方范数取等分类](marginal-roots.md#5-最后一项取等的刚性)，$W$ 为纯态投影或其部分转置。前者给出 $1+t<C_m(t)$。对后者，若 Schmidt 系数为 $q_1\ge\cdots\ge q_m$，则 (1) 左端为
$$
 (\textstyle\sum_i q_i)^2+tq_1^2 .
$$
单位向量 $q$ 的 Rayleigh 商达到最大值当且仅当它是定理中的最大本征向量。由本征方程，后 $m-1$ 项相等，首项与任一后项之比为 $C_m(t)/(C_m(t)-t)>1$。这同时证明了可取等性。

若 $\lambda\le1/m$，(2) 来自 $t=0$。若 $1/m<\lambda<1$，取 $q_1=\sqrt\lambda$，$q_j=\sqrt{(1-\lambda)/(m-1)}$，令 $t=(\sum_i q_i)(1/q_2-1/q_1)>0$，那么 $q$ 恰为上面的最大本征向量。代入 (1) 即得 (2)。$\lambda=1$ 时由 $\|W\|_{\rm F}\le1$ 直接成立。(2) 反推 (1) 只需用同一个 $q$，把 $\lambda$ 放宽到 $a$。

## 5. 转化为可分谱

对任意迹一块正 $W$，
$$
 \mathrm{Tr}\,[W(I+bX-B)]\ge1-b\nu-p\lambda .
$$
由 (1) 或 (2)，$b\nu+p\lambda$ 的最大值可由纯态部分转置取得，且至多为 1 的充要条件是
$$
 \tfrac b2\,\mathbf1\mathbf1^*+p e_1e_1^*\preceq(1+b/2)I.
$$
最大 Rayleigh 商可在非负单位向量上取得，且其最大坐标可放到首位。先取均匀向量检验有 $b\le2/(m-1)$。在 $e_1$ 及后 $m-1$ 个坐标的均匀方向上，对应的差矩阵为
$$
 \begin{pmatrix}1-p&-b\sqrt{m-1}/2\\
 -b\sqrt{m-1}/2&1-(m-2)b/2\end{pmatrix}.
$$
第二对角元严格为正，故由行列式就得到 (4)。正交补上没有附加限制。由块正对偶，(4) 给出定理 2 所述充分性，且对任意整体酉共轭成立。

反之，纯态部分转置至多有 $R$ 个负本征值和 $J$ 个正本征值。对 (3) 取反序配对，可把所有负方向放在 $1+b$ 上，最大正方向放在 $1-p$ 上，其余正方向放在 $1$ 上。因而 APPT 强制上述二阶检验。可分蕴含 PPT，定理 2 得证。
