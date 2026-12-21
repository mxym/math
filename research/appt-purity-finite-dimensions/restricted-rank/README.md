# 用投影的秩约束改进绝对可分态的纯度反例

本文给出 29 个尺寸的绝对可分反例，以及一个控制块正见证的低端谱和的办法。它用到[联合负谱界](../joint-bound.md)及[可分球稿](../uniform-ball.md)中的矩估计。计算机辅助书面证明，未经独立同行评议，未作 Lean 形式化或优先权认证。

## 1. 结论

设 $2\le m\le n,\ N=mn$。令
$$
 M_0=\max\left(\frac{N+8}{(N+2)^2},
 \frac{(m-1)^2N+4mj}{((m-1)N+2j)^2}\right),\qquad
 j=\left\lceil\frac{(m-1)n}2\right\rceil .
$$
令 $n_*(m)$ 表示[双层谱精确切换点](../exact-onset/README.md)。下表各行均有 $n_*(m)=\lceil(m^2+5m+7)/4\rceil$。

**定理 1**　对于下表各行的 $\ell_m\le n<n_*(m)$，存在绝对可分态的纯度严格超过 $M_0$。

| $m$ | 36–39 | 40–44 | 45 | $\ge46$ |
|---|---:|---:|---:|---:|
| $\ell_m$ | 48 | 47 | 46 | $m$ |

特别地，**对每个 $m\ge46$，绝对可分态的最大纯度等于 $M_0$ 当且仅当 $n\ge n_*(m)$**。同样的充要条件对 APPT 已在[谱检验稿](../spectral-test/README.md)中推进至 $m\ge42$。未断言这些下界都是最小的适用维数。这里的反例针对 [AKW 猜想 6.7](https://arxiv.org/abs/2608.03390) 的最大纯度公式，与寻找 APPT 非绝对可分态是不同的问题。

由[原反例区间](../failure-band/README.md)的定理 1 和[双层谱精确切换点](../exact-onset/README.md)，只需补下列 29 个尺寸。

| $n$ | 46 | 47 | 48 | 49 |
|---|---:|---:|---:|---:|
| $m$ | 45–46 | 40–47 | 36–48 | 44–49 |

在每个尺寸取[数据及验证程序](check.py)中的 $k,b,D$，令
$$
 d=m-2,\quad L=dn,\quad
 a=2-\frac{db^2}{1-bD},\quad
 C=\frac{b}{1-a/2}.
$$
所有输入都有 $0<b<a<2,\ 0<D<1/b,\ k<m(m-1)/2$。构造秩 $k$ 正交投影 $P$ 和像内单位向量 $v_*$，取
$$
 Z_*=I+bP+(a-b)v_*v_*^* . \tag{1}
$$
例如 $46\times46$ 可取 $k=648,\ b=219/10000,\ D=17.47950$。本稿的主要工作是证明 (1) 对所有这些投影和向量均可分，故归一化后绝对可分。由于 $n<4m$，由[原反例区间第 2 节](../failure-band/README.md)知 $M_0=(N+8)/(N+2)^2$。置 $T=a+(k-1)b,\ S=a^2+(k-1)b^2$，程序直接交叉比较
$$
 \frac{N+2T+S}{(N+T)^2}>\frac{N+8}{(N+2)^2}.
$$

## 2. 分出两行

任取迹一块正算符 $W$。在第一因子上取其边际的前两个本征向量张成的空间，再取该空间及其正交补与第二因子的张量积，分别记为 $S_0,T_0$。下标简写为 $S,T$。令
$$
 s=\mathrm{Tr}\, W_{SS},\quad e_0=\mathrm{Tr}\,W_{TT},\qquad s+e_0=1 .
$$
由[联合界定理 1](../joint-bound.md)，$-\lambda_{\min}(W)\le s/2$。事实上该定理中的两个最大 $q_i^2$ 的和是某一基下两个边际对角元之和，至多为 $s$。又 $W_{SS}$ 块正且较小维数为 2，所以负谱总量至多 $s/2$。由同一稿件的非对角块估计，将 $2d$ 个块的迹范数界分别相加及平方相加，得
$$
 \|W_{ST}\|_1\le\sqrt{2dse_0},\qquad
 \|W_{ST}\|_2\le\sqrt{se_0}.
$$

记 $F=P_{TT}$，有 $0\preceq F\preceq I$。置
$$
 r=\mathrm{Tr}\,F,\quad x=k-r,\quad
 u=\mathrm{Tr}(F-F^2)=\|P_{ST}\|_2^2
  =\mathrm{Tr}(P_{SS}-P_{SS}^2),\qquad
 u_0=d/2,\quad w=\min(u,u_0),\quad h=u_0-w.
$$
$P^2=P$ 给出上述等式和 $\|P_{ST}\|_\infty\le1/2$。$P_{SS}$ 的维数是 $2n$，故 $u\le x-x^2/(2n)\le n/2$。取
$$
 v=\max\{-\mathrm{Tr}(ZF):Z\text{ 是 }d\times n\text{ 上的迹一块正算符}\}.
$$
最大值存在，因为 $\|Z\|_2\le\mathrm{Tr}\,Z=1$ 且可行集闭。由两种范数的对偶界，
$$
 -\mathrm{Tr}(WP)\le s/2+2\sqrt{se_0 w}+e_0v .
$$
当 $e_0=0$ 时，$W_{TT}=0$，不必归一化它。于是
$$
 \mathrm{Tr}(W Z_*)\ge(1-a/2)s+(1-bv)e_0-2b\sqrt{se_0 w}.
$$
右侧关于 $\sqrt s,\sqrt{e_0}$ 的二次型半正定的充分条件为
$$
 v\le D+Ch,\tag{2}
$$
因为 $D+Cu_0=1/b$。余下证明 (2)，从而由锥对偶性得到 (1) 的结论。

## 3. 最大见证的边际与平方范数

反设 $v>D+Ch$，取实现 $v$ 的 $Z$。按[联合界](../joint-bound.md)有 $v\le(d-1)/2$。记 $H_Z=\mathrm{Tr}_B Z,\ K_Z=\mathrm{Tr}_A Z$。以下 $H,K$ 表示两个标量上界。

**引理 1**　有
$$
 \|H_Z\|_\infty\le H=\frac{d-1}{4D^2+d-1},\qquad
 \|K_Z\|_\infty\le K=\frac{n-1}{4D^2+n-1}. \tag{3}
$$

**证明。** 在任意第一因子基中分块，记 $p_i=\mathrm{Tr}\,Z_{ii}$。将某一行和对应列同时乘 $1+t$，再除以迹。局部合同保持块正性，迹在零附近为正，故最优性要求目标在 $t=0$ 导数为零。这给出
$$
 vp_i=-\mathrm{Re}\sum_j\mathrm{Tr}(Z_{ij}F_{ji})
 \le\frac12\sum_{j\ne i}\sqrt{p_i p_j}
 \le\frac12\sqrt{(d-1)p_i(1-p_i)} .
$$
其中 $F_{ii},Z_{ii}\succeq0$，且 $i\ne j$ 时 $\|F_{ji}\|_\infty\le1/2$，因为 $\|F-I/2\|_\infty\le1/2$。任意单位向量均可取作这一行，故得第一式。交换两因子得第二式。证毕。

定义
$$
 \iota=1/L,\quad z=\mathrm{Tr}\,Z^2\le1,\quad
 A=r(1-r/L)-u,\quad y=v+r/L,\quad
 B=\sqrt{\frac{d-1}{2d}(r-u)}+r/L .
$$
$R=F-rI/L$ 满足 $\mathrm{Tr}\,R^2=A$ 且 $-\mathrm{Tr}(ZR)=y$。对任意单位向量 $\psi$ 和 $Q=\psi\psi^*$，有
$$
 -\mathrm{Tr}(Q^\Gamma R)\le B . \tag{4}
$$
事实上 $Q^\Gamma$ 的负部平方范数为 $\sum_{i<j}q_i^2 q_j^2\le(d-1)/(2d)$，其中 $q_i$ 是 $\psi$ 的 Schmidt 系数。再用 $F\succeq0$ 和 $\mathrm{Tr}\,F^2=r-u$ 即得 (4)。以下取第一因子部分转置。

### 把秩和非投影程度合并到常数中

取 $r_0\ge k-n+\sqrt{n(n-d)},\ p\ge\sqrt{n/(n-d)}$，仅向上舍入。由 $u_0-h\le u\le x-x^2/(2n)$，对平方根取切线得
$$
 r-r_0\le p h,\qquad r_1=k-2n\le r\le r_2=r_0+p\frac{(d-1)/2-D}{C} .
$$
$r_2$ 也允许向上舍入。程序检查 $0<r_1<r_0<r_2<L/2$。令
$$
\begin{aligned}
 A_0&=r_0(1-r_0/L)-u_0,\quad y_0=D+r_0/L,\\
 A_1&=r_1(1-r_1/L)-n/2,\qquad A_2=r_2(1-r_2/L),\\
 q&\ge\sqrt{(r_0-u_0)(d-1)/(2d)},\qquad B_0=q+r_0/L,\quad e=\frac{d-1}{4dq}.
\end{aligned}
$$
由上述范围知 $A_1\le A\le A_2$。程序检查 $0<A_1<A_0<A_2,\ 0<B_0<y_0$ 和
$$
\begin{aligned}
 0<&\left(1-2r_0/L-\frac{2A_0}{Ly_0}\right)p<2CA_0/y_0-1,\\
 0<&\left(e+(1-B_0/y_0)/L\right)p<CB_0/y_0-e .
\end{aligned}\tag{5}
$$
于是
$$
 A\le A_0(y/y_0)^2,\qquad B\le B_0 y/y_0 .\tag{6}
$$
确实，令 $\Delta r=r-r_0$。有
$$
 A-A_0\le (1-2r_0/L)\Delta r+h,\quad
 B-B_0\le e(\Delta r+h)+\Delta r/L,\quad
 y-y_0\ge Ch+\Delta r/L.
$$
第二式用 $\sqrt t\le q+(t-q^2)/(2q)$。由 (5) 和 $\Delta r\le p h$，前两式右端分别至多为 $2A_0(y-y_0)/y_0$ 和 $B_0(y-y_0)/y_0$。这就证明了 (6)。

**引理 2**　令 $\lambda=\lambda_{\max}(Z^\Gamma)$。则
$$
 z\ge z_0=\iota+y_0^2/A_0,\qquad
 \lambda\le\iota+\frac{y_0 B_0}{A_0}
   +\sqrt{(z-z_0)(1-\iota-B_0^2/A_0)} .\tag{7}
$$

**证明。** 在实 Hilbert–Schmidt 空间中，把向量 $-R y_0/y$ 补一个正交坐标，使其长度恰为 $\sqrt{A_0}$，这由 (6) 可行。把 $Z-\iota I$ 和 $Q^\Gamma-\iota I$ 的附加坐标取零。前者与所补向量的内积为 $y_0$，后者的内积 $b'$ 由 (4)、(6) 知至多为 $B_0$。Cauchy–Schwarz 先给出 $z\ge z_0$，再在所补向量的正交补上应用一次，得
$$
 \mathrm{Tr}(ZQ^\Gamma)\le \iota+\frac{y_0 b'}{A_0}+
 \sqrt{(z-z_0)(1-\iota-(b')^2/A_0)}.
$$
这个上界在 $b'\le B_0$ 的定义域中递增，因为无约束最大点是 $y_0\sqrt{(1-\iota)/(z-\iota)}\ge y_0>B_0$。取 $Q$ 为最大本征方向即得结论。证毕。

## 4. 由两种三阶矩限制 $\lambda$

令 $g=y/A,\ c=(1+gr)/L$，正交分解
$$
 Z=cI-gF+E_1,\quad
 \mathrm{Tr}\,E_1=\mathrm{Tr}(FE_1)=0,\quad
 \|E_1\|_2^2=z-\iota-y^2/A\le z-z_0 .
$$
由 (6) 和 Cauchy–Schwarz，
$$
 g_0=\frac{y_0}{\sqrt{A_0 A_2}}\le g\le\sqrt{z/A_1}.
$$
定义 $f(r)=r(1-r/L)(1-2r/L)$，程序检查
$$
 M_3=\min(f(r_1),f(r_2))-(2-3r_1/L)n/2>0.
$$
由 $\mathrm{Tr}\,F^3\ge(\mathrm{Tr}\,F^2)^2/r$ 和 $f$ 在 $[0,L/2]$ 上凹，有
$$
 \mathrm{Tr}\,R^3\ge f(r)-(2-3r/L)u+u^2/r\ge M_3 .
$$
将 $Z^3$ 展开。无 $E_1$ 的迹为 $\iota^2+3\iota g^2 A-g^3\mathrm{Tr}\,R^3$。一次项为 $3g^2\mathrm{Tr}((F^2-F)E_1)$，且 $\|F^2-F\|_2^2\le u/4$。二次项中 $-3g\mathrm{Tr}(F E_1^2)\le0$。故令 $E=z-z_0$，得
$$
 \mathrm{Tr}\,Z^3\le\iota^2+3\iota z-g_0^3 M_3+
 \tfrac32 g^2\sqrt{n E/2}+3c E+E^{3/2}.\tag{8}
$$

由[可分球稿第 4.1 节式 (13)](../uniform-ball.md)在使用任何小量假设以前的三阶矩不等式，
$$
 \mathrm{Tr}(Z^\Gamma)^3+\mathrm{Tr}\,Z^3
 \ge(3z-1)/2-\mathrm{Tr}\,H_Z^3-\mathrm{Tr}\,K_Z^3
 \ge(3z-1)/2-H^2-K^2 .\tag{9}
$$
所以 (8)、(9) 给出 $\mathrm{Tr}(Z^\Gamma)^3$ 的下界。另一方面，若 $\lambda\le t,\ z\le z_+$，则该迹至多为
$$
 U(t,z_+)=
 \begin{cases}
 t z_+,&2t^2\le z_+,\\
 \min\big(t z_+,\ t^3+(z_+-t^2)_+^{3/2}\big),&2t^2>z_+ .
 \end{cases} \tag{10}
$$
事实上总可用 $\lambda z_+$。当 $\lambda\ge\sqrt{z_+/2}$ 时，还可把最大本征值之外的三次和上界为 $(z_+-\lambda^2)^{3/2}$，加上 $\lambda^3$ 后关于 $\lambda$ 递增。若 $\lambda$ 小于该分界值，则 $\lambda z_+$ 已不超过后一个上界在分界点的值。

## 5. 最大正本征项的余量

本节证明在边际较平坦时，比[可分球稿第 3 节](../uniform-ball.md)的常数 40 更强的线性估计。这里 $Z^\Gamma$ 仍是迹一块正算符，且其边际算符范数的较小者至多为 $H$。

**引理 3**　已知 $\lambda\ge l>0$ 且 $h_1=H/l^2<1/2$。定义
$$
\begin{aligned}
 r_*&=\sqrt{4+h_1},\qquad p_*=1-2h_1,\\
 a_*&=1+2(2h_1-1/d-1/n)r_*^2+8h_1^2,\\
 b_*&=2r_*\left(\sqrt{h_1-1/d}+\sqrt{h_1-1/n}\right),\\
 M&=\frac{b_*+\sqrt{b_*^2+4p_*a_*}}{2p_*}.
\end{aligned}
$$
则
$$
 z\le\lambda^2+M^2(1-\lambda)^2 .\tag{11}
$$

**证明。** 取最大本征向量 $\psi$，记 $Q=\psi\psi^*,\ Y=Z^\Gamma-\lambda Q,\ t=1-\lambda,\ y_*=\|Y\|_2$。令 $U,V$ 为 $Q$ 的两边际，$A',B'$ 为 $Y$ 的两边际。$Y\psi=0$。由[可分球稿式 (3)](../uniform-ball.md)，分别对两个因子取部分迹时，$(Z^\Gamma)^2=Y^2+\lambda^2Q$ 的边际不超过 $Z^\Gamma$ 的对应边际。故 $\|U\|_\infty=\|V\|_\infty\le h_1$ 且
$$
 A'\succeq-\lambda t U,\qquad B'\succeq-\lambda t V .
$$
于是 $A'+\lambda t U$ 正半定，迹为 $(1+\lambda)t$。用这两个正半定项的差表示 $A'$，平方求迹，得
$\|A'\|_2^2\le ((1+\lambda)^2+\lambda^2 h_1)t^2\le r_*^2 t^2$。$B'$ 同理。

给第一因子取标准复高斯向量 $\xi$，下标 $\xi$ 表示在该向量上的压缩。由 $Y_\xi$ 在 $Q_\xi$ 的核上半正定，对该压缩用平方和不超过迹平方。置 $q_\xi=\mathrm{Tr}\,Q_\xi$，按秩一方向和其正交补写块得到
$$
 q_\xi\mathrm{Tr}(Y_\xi^2)
 \le q_\xi(\mathrm{Tr}\,Y_\xi)^2+
 2\mathrm{Tr}(Q_\xi Y_\xi^2)-
 2(\mathrm{Tr}\,Y_\xi)\mathrm{Tr}(Q_\xi Y_\xi).
$$
对四项取期望，并保留最后一项的符号。三阶复高斯配对给出
$$
\begin{aligned}
 \mathbb E q_\xi\mathrm{Tr}(Y_\xi^2)
 &=\mathrm{Tr}(B')^2+y_*^2+
 2\mathrm{Tr}[(U\otimes I)Y^2]+2\mathrm{Tr}[(U\otimes B')Y],\\
 \mathbb E q_\xi(\mathrm{Tr}\,Y_\xi)^2
 &=t^2+\mathrm{Tr}(A')^2+2t\mathrm{Tr}(U A')+2\mathrm{Tr}(U(A')^2),\\
 \mathbb E\mathrm{Tr}(Q_\xi Y_\xi^2)
 &=\mathrm{Tr}(V(B')^2)+\mathrm{Tr}[(I\otimes V)Y^2]
 +\mathrm{Tr}[Q^\Gamma(Y^\Gamma)^2],\\
 \mathbb E(\mathrm{Tr}\,Y_\xi)\mathrm{Tr}(Q_\xi Y_\xi)
 &=t\mathrm{Tr}(VB')+\mathrm{Tr}[Q(A'\otimes B')]
 +\mathrm{Tr}[(A'\otimes V)Y].
\end{aligned}
$$
前两种矩只需在二阶配对中插入 $\xi^*U\xi$。第三式见[同稿第 3.1 节](../uniform-ball.md)。末式六种置换中恒等及将 $\mathrm{Tr}\,Y_\xi$ 的位置与另两个位置分别互换给出所列三项，其余含 $YQ$ 或 $QY$ 而为零。

交换两个因子再作一次，取平均。转置第二因子的迹项等于转置第一因子的对应项，因为只相差全转置。得
$$
\begin{aligned}
 y_*^2\le{}&t^2+2\mathrm{Tr}[Q^\Gamma(Y^\Gamma)^2]
 +2\mathrm{Tr}\big(U(A')^2\big)+2\mathrm{Tr}\big(V(B')^2\big)\\
 &-2\mathrm{Tr}[(U\otimes B'+A'\otimes V)Y]-2\mathrm{Tr}[Q(A'\otimes B')].
\end{aligned}
$$
第二项至多为 $2h_1 y_*^2$。交叉项中分别减掉 $U,V$ 的常数部分 $I/d,I/n$，被减部分在带负号的式子里贡献 $-2\|B'\|_2^2/d-2\|A'\|_2^2/n$。余下交叉项按 Cauchy–Schwarz 至多为 $b_*t y_*$，因为 $\|U-I/d\|_2^2\le h_1-1/d$，$V$ 同理。

最后用 $A'+\lambda tU,B'+\lambda tV$ 的正性。对任意正半定 $D'$，$\mathrm{Tr}[Q(D'\otimes V)]=\mathrm{Tr}(D'U^2)\le h_1^2\mathrm{Tr}\,D'$，另一侧同理。故
$$
 -2\mathrm{Tr}[Q(A'\otimes B')]\le4\lambda(1+\lambda)h_1^2t^2\le8h_1^2t^2 .
$$
合并得到 $p_*y_*^2\le a_*t^2+b_*t y_*$，即 $y_*\le Mt$。代入 $z=\lambda^2+y_*^2$ 得证。

## 6. 有理数区间验证

在本目录用 Python 3.10 或更高版本标准库运行以下命令。

~~~sh
python3 -B check.py
~~~

[程序](check.py)中的每组数据依次是 $m,n,k,10^6 b,10^5 D$。所有检验用整数和有理数。函数 root 取 $\big(1+\lfloor 10^{12}\sqrt x\rfloor\big)/10^{12}$，用整数平方根实现。up 和 down 是同一精度的向上和向下舍入。程序将 (3) 的 $H,K$ 向上舍入，$z_0$ 中 $y_0^2/A_0$ 向下舍入，$g_0$ 向下舍入。(7) 的上界中常数项和乘 $z-z_0$ 的系数向上舍入。

从 $[z_0,1]$ 开始二分。对每个闭区间 $[z_-,z_+]$，在 (8) 取 $z_+,\ E=z_+-z_0,\ g\le\sqrt{z_+/A_1},\ c\le(1+r_2\sqrt{z_+/A_1})/L$，再由 (9) 取 $z_-$ 得到 $\mathrm{Tr}(Z^\Gamma)^3$ 的下界。用 (7) 在 $z_+$ 得到 $\lambda$ 的上界 $t_+$。

* 若 (10) 在 $t_+$ 处小于三次迹下界，直接排除此区间。
* 否则以 (10) 作 15 次二分。只有当某个试验值确实使 (10) 小于所需下界时，才用它更新 $\lambda$ 的下界。最后向下舍入为 $l$。若 $l^2>2H$，引理 3 给出 (11)，其中 $h_1,M$ 均可向上舍入。右端关于 $\lambda$ 凸，若两端 $l,t_+$ 的值均严格小于 $z_-$，区间同样被排除。其他情形继续二分 $z$，子区间共用端点。深度保护只会使程序报错。

[记录](verification.txt)列出每个尺寸所需叶区间数及 $10^9 N^2$ 乘纯度增量的下取整。合计 601 个叶区间全部严格排除，故 (2) 对全部输入成立。结合第 1、2 节即得定理 1。
