# 三行系统中三个任意高度的上偏差

**定理。** 设 $n\ge3$，$v_1,v_2,v_3$ 是 $\mathbb C^3\otimes\mathbb C^n$ 中任意三个正交单位向量，$\alpha,\beta,\gamma\ge0$。令
$$
 Z=I+\alpha v_1v_1^*+\beta v_2v_2^*+\gamma v_3v_3^* .
$$
则下列三项等价，
$$
 \boxed{\quad Z\text{ 为 APPT}
 \quad\Longleftrightarrow\quad
 \alpha^2+\beta^2+\gamma^2+\alpha\beta\gamma\le4
 \quad\Longleftrightarrow\quad Z\text{ 绝对可分}.\quad} \tag{1}
$$

不要求后两项相等。此前[边际归约](two-marginal-reduction.md)将 (1) 列为一个更强候选不等式的推论。这里直接比较加权负谱，避开了对那个不等式的假设。本文处理一侧为三维且其余谱值相等的情形。论证用到[两个上偏差的整数区间证明](upper-disk.md)，下文增加的第三项只需解析估计。书面研究稿，未经独立评审或形式化验证，不作优先权主张。

## 1. 参数空间及极值

取迹一块正算符 $W$，令 $M,N,L$ 为三个最大的负幅度，降序排列，不足补零。用反序配对和可分锥的对偶性，只须对 $\alpha\ge\beta\ge\gamma\ge0$ 证明
$$
 \nu=\alpha M+\beta N+\gamma L\le1
 \quad\text{当}\quad
 \alpha^2+\beta^2+\gamma^2+\alpha\beta\gamma\le4. \tag{2}
$$
另一方面，纯态投影的部分转置给出的三个负幅度是三个 Schmidt 系数两两的乘积。因此 APPT 要求
$$
 K=\begin{pmatrix}
 1&-\alpha/2&-\beta/2\\
 -\alpha/2&1&-\gamma/2\\
 -\beta/2&-\gamma/2&1
 \end{pmatrix}\succeq0 .
$$
事实上在非负单位向量上检验二次型已足够，因为取坐标绝对值只会减小二次型。通过主子式判据，这等价于 (1) 的标量条件。

在固定尺寸下对 $W$ 和三个系数同时最大化 $\nu$。两部分都紧，前者见[基本块估计](joint-bound.md#1-联合界)。最大值至少为 1，可取 $\alpha=2,\beta=\gamma=0$ 并用秩二最大纠缠纯态投影的部分转置。若有零系数，(2) 由[双上偏差圆盘](upper-disk.md)成立。以下考察系数均正的极大者。此时系数必在 (1) 的边界，且 $L>0$，否则由 $M^2+N^2\le1/4$ 和 $\alpha^2+\beta^2<4$ 得 $\nu<1$。

因系数域对置换不变，降序的极大者同时是整个非负域的极大者，故有相等系数也可使用普通的拉格朗日乘子。此时 $K$ 秩二，有唯一的正单位核向量 $(x_0,y_0,z_0)$。秩二由所有系数严格小于 2 及行列式为零得到。把核向量逐项取绝对值得到非负核向量，再由核方程知每项都正。置
$$
 A=x_0^2,\quad B=y_0^2,\quad C=z_0^2 .
$$
行列式在该点的梯度与 $-(x_0 y_0,x_0 z_0,y_0 z_0)$ 成正比，因为伴随矩阵是核投影的正倍数。因此
$$
 (M,N,L)=\nu(\sqrt{AB},\sqrt{AC},\sqrt{BC}),\qquad
 A\ge B\ge C>0,\qquad A+B+C=1. \tag{3}
$$
比例因子由核向量的二次型为零确定。将三个核方程分别乘对应坐标，再两两相加减去另一项，得
$$
 \alpha\sqrt{AB}=1-2C,\qquad
 \beta\sqrt{AC}=1-2B,\qquad
 \gamma\sqrt{BC}=1-2A . \tag{4}
$$
特别地 $A<1/2$。

取三个对应负方向上的单位正交本征向量 $u_1,u_2,u_3$，置 $T=\alpha u_1u_1^*+\beta u_2u_2^*+\gamma u_3u_3^*$，$E=\sum u_i u_i^*$。如[双上偏差稿第 1 节](upper-disk.md#1-极大者和第一行)，在 $Y=W$ 处局部变分 $-\mathrm{Tr}(YT)\le\nu\,\mathrm{Tr}\,Y$ 得到
$$
 H=\mathrm{Tr}_2 W=-\mathrm{Tr}_2(WT)/\nu . \tag{5}
$$

## 2. 三个行迹与两个对称函数

对降序正三元组 $(a,b,c)$，$a+b+c=1$，定义
$$
 \begin{aligned}
 P(a,b,c)&=\sqrt{ab},\qquad S(a,b,c)=\sqrt{ab}+\sqrt{ac}+\sqrt{bc},\\
 F(a,b,c)&=\frac{1-2c}{\sqrt{ab}}+\frac{1-2b}{\sqrt{ac}}+\frac{1-2a}{\sqrt{bc}} .
 \end{aligned}
$$
记 $(A,B,C)$ 对应的量为 $P_0,S_0,F_0$，由 (4) 有 $F_0=\alpha+\beta+\gamma$。

取 $a\ge b\ge c$ 为 $H$ 的三个本征值，在该基中按第一因子分块。由[局部缩放界](two-spikes-all/README.md#2-局部变换给出的一族算符不等式)，$P\ge M=\nu P_0$。又投影 $E$ 的每个非对角块都有 $\|E_{ij}\|_\infty\le1/2$，因为 $\|E-I/2\|_\infty=1/2$。写 $d_1=a,d_2=b,d_3=c$，由 $\|W_{ij}\|_1\le\sqrt{d_i d_j}$，
$$
 \nu S_0=M+N+L=-\mathrm{Tr}(WE)\le S-\sum_i\mathrm{Tr}(W_{ii}E_{ii}). \tag{6}
$$
因此 $P\ge P_0,\ S\ge S_0$。$c=0$ 不可能，因为此时 $S\le1/2$，而 $A<1/2$ 给出 $\sqrt A+\sqrt B+\sqrt C>\sqrt2$（对 $A,B,C$ 分别用 $\sqrt A>\sqrt2 A$），即 $S_0>1/2$。

**比较引理。** 若 $P\ge P_0,\ S\ge S_0$，则
$$
 a\le A,\qquad F-F_0\ge 3(S-S_0). \tag{7}
$$
只要 $P>P_0$ 或 $S>S_0$，就有 $a<A$。若 $P>P_0$，第二条亦严格。

**证明。** 写 $x=\sqrt a,\ y=\sqrt b,\ z=\sqrt c,\ s=x+y+z,\ u=x+y$。直接展开得
$$
 s^2=1+2S,\quad P=S-sz+z^2,\qquad F+6=\frac{s(s^2-2)}{Pz}. \tag{8}
$$
我们从 $(A,B,C)$ 出发，先固定 $P_0$ 增加 $S$，然后固定 $S$ 增加 $P$。

先说明第一段可行。固定 $P$ 时 $u=\sqrt{1+2P-z^2}$，随 $z$ 增加，$s$ 递增，直到 $z=\sqrt{1-2P}$ 时 $x=y$。此处只用 $z\le1/\sqrt3$ 及 $P\ge P_0\ge1/3$，后者由 $AB\ge A(1-A)/2\ge1/9$ 得到。故
$$
 S\le P+2\sqrt{P(1-2P)}\le P_0+2\sqrt{P_0(1-2P_0)}
$$
因为中间函数在 $[1/3,1/2]$ 上递减。固定 $P_0$ 增加 $z$ 到相应的 $S$ 值，较大根 $x$ 严格减小，$y$ 增加，并且 $y\ge z$ 一直成立。确实，$b=P_0^2/a$，$c=1-a-P_0^2/a$，故 $b-c=a+2P_0^2/a-1$。若 $P_0^2\ge1/8$，则此式由算术几何平均非负。若 $P_0^2<1/8$，该式在 $a=1/2$ 时严格为负，初始 $A<1/2$ 且 $B-C\ge0$，所以从 $A$ 向下只能在二次式 $a^2-a+2P_0^2$ 的较小根以下（含等号）。

在这条路径上，$dF/dS\ge3$。由 (8) 和 $ds/dz=1-z/u$，把 $dF/dS-3$ 乘正数 $s(u-z)Pz^2$，得
$$
 -u^4+2u^2-4uz^3-3z^4+2z^2
 -\tfrac32 z^2(u^2-z^2)(u^2+z^2-1).
$$
固定 $z$ 时此式对 $u$ 递减，因 $u^2=1+2P-z^2\ge1+z^2$。用 $u^2\le2(1-z^2)$ 替换到右端点，写 $v=z/\sqrt{2(1-z^2)}\le1/2$，得到
$$
 \frac{2v^2(1-2v)(2v^3+9v^2-2v+3)}{(1+2v^2)^3}\ge0 .
$$

第二段固定 $s$，由 (8)，$P$ 严格增加时 $z$ 严格减小。此时
$$
 x,y=\frac{s-z\ \pm\sqrt{2-s^2+2sz-3z^2}}2 .
$$
根号内随 $z\le s/3$ 递增，两个端点都非负，故全段有实根。随 $z$ 减小，$y$ 增大，$y\ge z$ 保持。又 $dx/dz=(y-z)/(x-y)$，故 $x$ 在非平凡的第二段严格减小，端点按连续性理解。最后
$$
 \frac{d(Pz)}{dz}=S-2sz+3z^2=(x-z)(y-z)
$$
在非平凡路径内部为正。由 $S\ge S_0>1/2$ 和 (8)，此段 $F$ 严格增加。两段合并得到 (7)。

## 3. 第三行迹至少为 $3/20$

令 $r_i=1/\sqrt{d_i}$，$D=\mathrm{diag}(r_1,r_2,r_3)\otimes I$。由 $W+H\otimes I\succeq0$ 得 $DWD+I\succeq0$。置
$$
 J_i=\mathrm{Tr}(W_{ii}T_{ii}),\qquad B_{ij}=-\mathrm{Re}\,\mathrm{Tr}(W_{ij}T_{ji}).
$$
由 (5) 得 $\nu d_i+J_i=\sum_{j\ne i} B_{ij}$，故在 $\{i,j,k\}=\{1,2,3\}$ 时
$$
 2B_{ij}=\nu(1-2d_k)+J_i+J_j-J_k .
$$
于是
$$
 F_0=\mathrm{Tr}\,T
 \ge-\mathrm{Tr}(DWD\,T)
 =\nu F-\sum_i (r_i-r_j)(r_i-r_k)J_i . \tag{9}
$$
注意第二项中的每个 $i$ 都配以其余两个指标。又 $0\preceq T\preceq\alpha E$，$\alpha\le2$，故由 (6)、(7) 和 $a\le A<1/2$，
$$
 \nu F-F_0
 \le 2\big(\sqrt{20/3}-\sqrt2\big)^2 (S-\nu S_0)
 \le 2\big(\sqrt{20/3}-\sqrt2\big)^2 (S-S_0).
$$
这里的常数严格小于 3。由 $F>0$ 及 (7)，必有 $\nu=1,\ S=S_0$ 且 $P=P_0$。

## 4. 第三行迹小于 $3/20$

此时
$$
 S\le (1-c)/2+\sqrt{2c(1-c)}<0.93 .
$$
这是在固定 $c$ 下令 $a=b$，再用右端函数在 $[0,3/20]$ 递增。断言 $P_0>0.41$。否则由 $(1-2A)(1-2B)\ge0$，
$$
 C\ge1/2-2P_0^2\ge0.1638 .
$$
所以 $(A,B,C)$ 被 $(0.5,0.3362,0.1638)$ 主序，平方根的凹性及 (8) 给
$$
 S_0\ge0.41+1.82\sqrt{1/4-0.41^2}>0.93 ,
$$
矛盾。

若 $\nu>1$ 或 $a<A$，则由 (3) 及 $a\le A<1/2$，
$$
 M^2+N^2=\nu^2 A(1-A)>a(1-a).
$$
置 $w=\sqrt{a(1-a)-M^2}$，则 $N>w\ge\sqrt{ac}>0$。我们要用[投影估计](upper-end.md)的两条中间式。为明确这里的 $w$ 可以小于 $\sqrt{1/4-M^2}$，以下写出所需的替换。

把 $u_1$ 在前两行的投影归一化，记其负二次型为 $\widehat M$。由 $M\ge P_0>0.41$ 及 $ac/P\le(1/4-P^2)/P<M$，投影估计的式 (4) 给
$$
 P-\widehat M\le(P-M)\frac{M+c}{M-ac/P}.
$$
再在 $\mathrm{span}\{u_1,u_2\}$ 取垂直于上述投影的单位向量，记其第三行长度平方为 $k$。因 $N>w\ge\sqrt{ac}\ge c$，有 $k<1$。仅有一个余行，故 $k>0$ 时归一化的余部是乘积向量。由[集中情形的多行分解](multirow-coupling.md#5-最大-schmidt-权重很大时的改进)，投影估计式 (5) 适用于 $\lambda\ge6/5$。若 $k=0$，直接用对角块半正定。取 $\lambda=w/c\ge\sqrt{a/c}\ge\sqrt{(1-c)/(2c)}>6/5$，即得
$$
 w<P'-\widehat M+a'c/w ,
$$
其中 $a'\ge b'$ 是换基后前两行的行迹，$P'=\sqrt{a'b'}$。由于 $a-b\le c,\ w\le P$，有
$$
 P'-P=(a-a')(a'-b)/(P'+P)\le(a-a')c/w .
$$
合并可得
$$
 P^2-M^2=w^2-ac<w(P-\widehat M)
 \le w(P-M)\frac{M+c}{M-ac/P} . \tag{10}
$$
然而
$$
 (P+M)(M-ac/P)\ge4M^2-1/2
 >\sqrt{1/4-M^2}(1-M)\ge w(M+c).
$$
严格一步在 $M=0.41$ 成立，之后左升右降。这与 (10) 矛盾，包括 $P=M$。所以 $\nu=1,\ a=A$，由 (7) 的严格性必有 $S=S_0,\ P=P_0$。

两个范围都证明了 (2)，故定理得证。

## 5. 三个系数均正时的取等见证

若 (2) 在 $\alpha,\beta,\gamma>0$ 时取等，则仍适用上面的极值分析。由 $P=P_0,\ S=S_0$ 及引理中的参数化得 $(a,b,c)=(A,B,C)$。式 (6) 取等，所以每个对角费用 $\mathrm{Tr}(W_{ii}E_{ii})$ 为零，每个非对角行对的负配对为 $\sqrt{d_i d_j}$。用第 3 节的 $D$ 定标后，
$$
 -\mathrm{Tr}(DWD\,E)=3=\mathrm{Tr}(DWD).
$$
由[三项总和的取等分类](triangular.md#3-负谱和及其取等者)，$DWD$ 是三个 Schmidt 系数均为 1 的未归一化纯态投影的部分转置。撤销局部合同，得到 $W$ 是 Schmidt 系数为 $\sqrt A,\sqrt B,\sqrt C$ 的纯态投影的部分转置，允许局部酉变换及补零。反向由 (3)、(4) 直接得到。
