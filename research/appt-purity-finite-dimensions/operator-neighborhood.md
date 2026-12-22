# 固定较小局部维数的算符范数可分邻域

本文研究 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。在算符范数给出的可分球之外，加入 PPT 条件后可以把半径增大一个只依赖于较小局部维数的正数。证明允许趋于零的本征值的个数没有上界。使用[接近取等的能量估计](operator-rigidity.md)。本篇为解析研究稿，未经独立评审或形式化验证，不作优先权主张。

**上界。** [对称张量构造](operator-counterexample.md)表明 $m\ge3$ 时保证半径至多为 $1/(m-1)$，相对余量随 $m$ 增大会趋零。所构造的 PPT 纠缠算符均不具有 APPT 性质。

## 1. 结论

固定整数 $m\ge2$，允许 $n\ge m$ 任意大。$\Gamma$ 表示第一因子部分转置，$\|\cdot\|_\infty$ 为算符范数，$\|\cdot\|_1$ 为迹范数，$\|\cdot\|_2$ 为 Hilbert–Schmidt 范数。

**定理 1。** 存在 $\eta_m>0$ 使得对所有上述尺寸，
$$
 S\succeq0,\qquad
 \|S^\Gamma-I\|_\infty\le (1+\eta_m)/m
 \quad\Longrightarrow\quad S\ \text{可分}. \tag{1}
$$
可以取 $\eta_m<m-1$。等价地，若 $Z$ 是 PPT 且 $\|Z-I\|_\infty\le(1+\eta_m)/m$，则 $Z$ 可分。

**推论 2。** 对 APPT 正定算符 $Z$，若
$$
 \frac{\lambda_{\max}(Z)}{\lambda_{\min}(Z)}
 \le\frac{m+1+\eta_m}{m-1-\eta_m},
$$
则 $Z$ 绝对可分。只需将 $Z$ 除以两端本征值的平均值，对所有整体酉方向使用 (1)。

取 $\eta_m=0$ 时连 PPT 条件都不需要，因为每个块正 $W$ 满足 $\|W^\Gamma\|_1\le m\,\mathrm{Tr}\,W$，见[行块界](joint-bound.md#1-联合界)。本文证明 $\eta_m$ 严格为正，没有给出数值或对 $m\to\infty$ 的下界。与[长矩形稿](flat-rectangular.md)不同，这里固定 $m$，不控制扰动的平方范数。

## 2. 小本征值子空间

反设存在一列反例，
$$
 S\succeq0,\qquad S=I-U^\Gamma/m+E,\qquad
 U=U^*,\quad \|U\|_\infty\le1,\quad \|E\|_\infty\le\epsilon,\qquad
 0<\epsilon\to0 .
$$
事实上可将 $m(I-S^\Gamma)$ 除以 $1+\epsilon$ 得到 $U$，使用部分转置的算符范数放大至多为 $m$ 即得。取块正见证 $W$ 满足 $\mathrm{Tr}(WS)<0$。以下使用的常数仅依赖于 $m$，与 $W$ 的归一化无关。正的常数 $c,C$ 可随行改变。

对任意 $\epsilon\le t\to0$，令 $P=\mathbf1_{[0,t)}(S)$，$Q=I-P$，$\mathcal L=\mathrm{ran}\,P$，$r=\dim\mathcal L$。把从 $\mathbb C^r$ 到该子空间的等距映射记为 $V$，分行写作 $V_i$。我们说明第二因子有一个 $mr$ 维子空间 $A$，它包含这些行的像。适当识别 $A=\mathbb C^m\otimes\mathbb C^r$ 后，令
$$
 \omega=m^{-1/2}\sum_i |ii\rangle,\qquad
 V_0 a=\omega\otimes a,\quad P_0=V_0V_0^* .
$$
用 $A,B=A^\perp$ 也表示与第一因子张量积后的空间。则
$$
 \|V-V_0\|_\infty=O(\sqrt t),\quad
 \|S_{AA}-(I_A-P_0)\|_\infty+\|S_{AB}\|_\infty=O(\sqrt t) . \tag{2}
$$
$r=0$ 时 $A$ 为空间零，相关断言省去。

证明。$\mathcal L$ 中的任一单位向量 $z$ 的 Schmidt 系数 $s_i$ 满足
$$
 m(1-2t)\le \mathrm{Tr}\,[U(zz^*)^\Gamma]
 \le \|(zz^*)^\Gamma\|_1=(\textstyle\sum s_i)^2 .
$$
于是 $\sum(s_i-1/\sqrt m)^2=O(t)$。对 $z=Va$，其第一边际的每个矩阵元与 $I/m$ 的对应元素相差 $O(\sqrt t)$，对单位 $a$ 一致。对 $a$ 极化得
$$
 \|V_i^*V_j-\mathbf1_{i=j} I_r/m\|_\infty=O(\sqrt t).
$$
因此从 $\mathbb C^m\otimes\mathbb C^r$ 出发、各列块为 $\sqrt m\,V_i$ 的矩阵，其 Gram 矩阵与单位阵的算符范数距离是 $O(\sqrt t)$。用极分解的等距部分来识别其像 $A$，即得第一式。

对所有 $a$ 还有
$$
 \sum_{i,j}\| U(e_i\otimes V_j a)-e_j\otimes V_i a\|^2
 \le 2m\langle Va,(I-U^\Gamma/m)Va\rangle
 \le4mt\|a\|^2 .
$$
将 $V_j$ 换成相应标准行，误差仍为 $O(\sqrt t)\|a\|$。按 $m^2$ 个坐标合并，得到 $U$ 在从 $A$ 出发的列上与交换前两个 $m$ 维因子的酉算符相差 $O(\sqrt t)$。交换算符的第一因子转置为 $m\omega\omega^*\otimes I_r$。按有限个块作转置后仍是同阶误差，(2) 得证。

## 3. 核正交补中的一致估计

记 $T=QWQ$，$D=T_{AA}$，$Y=T_{BB}=W_{BB}$，$F=T_{AB}$，并置
$$
 a=\|D\|_1,\qquad b=\|Y\|_1,\qquad M(t)=\|T\|_1 .
$$
我们证明
$$
 \mathrm{Tr}\,D\ge c a,\qquad
 \|F\|_1\le C\sqrt{ab},\qquad
 \|(V^* W V)_-\|_1\le C a . \tag{3}
$$
要点是 $r$ 可以增长。以下论证只在固定的 $m$ 维或 $m^2$ 维因子上选择有限组测试。若 $r=0$，三式都直接成立。

### 3.1. 第一式

先取标准情形 $V=V_0$。在 $\mathbb C^m\otimes\mathbb C^m$ 中，所有满足 $\langle\omega,g\otimes f\rangle=0$ 的单位乘积向量 $v=g\otimes f$ 的投影，实线性张成 $\omega^\perp$ 上的 Hermitian 算符。确实，在这些向量上二次型全为零的 Hermitian 算符，限制在 $\omega^\perp$ 后必为零，见[核超平面稿引理 2 的多项式论证](upper-stability.md#2-核超平面上的相对内部)。该链接中的引理还说明，若这些期望值非负，则迹非负，且零迹迫使算符为零。

选取有限个上述 $v$，使投影成为一组基。取其迹内积对偶基 $L_v$。标准情形下 $D$ 消灭 $\mathrm{ran}\,P_0$，在 $\omega^\perp\otimes\mathbb C^r$ 上有
$$
 D=\sum_v L_v\otimes D_v,\qquad
 D_v=(\langle v|\otimes I_r)D(|v\rangle\otimes I_r)\succeq0 .
$$
这里半正定性来自 $v\otimes z$ 是与核正交的乘积向量，且对所有 $z$ 成立。偏迹 $D'=\mathrm{Tr}_{\mathbb C^r}D$ 在全部这类 $v$ 上非负。由上一段的零迹结论，在固定维的迹范数单位球面上取紧性，有 $\|D'\|_1\le C\mathrm{Tr}\,D'$。因此
$$
 \|D\|_1\le\sum_v\|L_v\|_1\,\mathrm{Tr}D_v
 \le C\|D'\|_1\le C\mathrm{Tr}\,D .
$$

一般情形，由第 2 节知存在仅作用在第二因子 $A$ 上的可逆矩阵 $J$，满足 $(I\otimes J)V_0=V$ 且 $\|J-I\|_\infty=O(\sqrt t)$。具体取极分解前的矩阵在所选识别下的表示。把 $D$ 换成
$$
 \widetilde D=(I\otimes J^{-1})D(I\otimes J^{-*}) .
$$
这一合同先保证测试方向正确，随后还要作一次压缩。对与 $\mathrm{ran}\,V_0$ 正交的乘积向量 $x$，$(I\otimes J^{-*})x$ 与 $\mathrm{ran}\,V$ 正交。因此取
$$
 D_0=(I_A-P_0)\widetilde D(I_A-P_0)
$$
即可应用标准情形。由于 $D$ 消灭 $\mathrm{ran}\,V$，且 $\|P-P_0\|_\infty=O(\sqrt t)$，有 $\|D_0-D\|_1=O(\sqrt t)a$，所以第一式成立。

### 3.2. 非对角块

对第一因子的单位向量 $g$，记 $\mathcal E_g$ 为 $A$ 中形如 $g\otimes f$ 且与 $\mathcal L$ 正交的向量空间，记 $E_g$ 为其正交投影。存在固定有限组 $g$，使
$$
 \sum_g E_g\succeq c (I_A-P). \tag{4}
$$
在标准情形，取上一小节中测试向量用到的第一因子即可，因为这些乘积向量张成 $\omega^\perp$，再张量上 $I_r$ 不改变正的谱下界。一般情形下，标准空间由 $I\otimes J^{-*}$ 送到 $\mathcal E_g$，两侧投影的算符范数差为 $O(\sqrt t)$。例如两个空间中的单位向量到另一个空间的距离均为 $O(\sqrt t)$，即可得到该估计。故 (4) 由连续扰动得出。

在 $B$ 中令 $G_g$ 投到第一因子固定为 $g$ 的空间。把 $W$ 压到 $\mathcal E_g\oplus\mathrm{ran}\,G_g$，由于全部向量都是乘积向量，压缩半正定，且与 $T$ 的同一压缩相等。故
$$
 \|E_g F G_g\|_1\le\sqrt{\mathrm{Tr}(E_g D)\,\mathrm{Tr}(G_gY)}
 \le\sqrt{ab}.
$$
还须控制两侧第一因子方向不同的项。标准情形下，取 $F$ 的每个辅助坐标矩阵元，得到从 $\mathbb C^m$ 到 $\omega^\perp$ 的矩阵 $F'$。若 $v^*F'g=0$ 对所有 $v=g\otimes f\perp\omega$ 成立，则对每个 $g$，$(g^*\otimes I)F'g$ 都平行于 $\bar g$。写 $F'g$ 在 $|ij\rangle$ 处的分量为 $\sum_k b_{ijk}g_k$，则
$$
 \bar g_l\sum_{i,k}\bar g_i b_{ijk} g_k
 =\bar g_j\sum_{i,k}\bar g_i b_{ilk} g_k .
$$
按 $g_k$ 取系数可知每个矩阵 $(b_{ijk})_{i,j}$ 的转置把每个向量送到其自身的直线上，故为标量矩阵。又 $F'$ 的像垂直于 $\omega$，所以 $F'=0$。

因此可选有限个 $(g,f)$，使上述取值线性确定 $F'$。以固定的左逆重构矩阵，在辅助坐标上张量恒等映射，便得标准情形 $\|F\|_1\le C\sqrt{ab}$。具体地，重构是有限个固定标量矩阵与取值所得的辅助矩阵的张量积之和，每个辅助矩阵是 $E_gFG_g$ 的收缩压缩。一般情形对 $(I_A-P_0)(I\otimes J^{-1})F$ 作同样重构，各取值的左测试向量由 $I\otimes J^{-*}$ 送到 $\mathcal E_g$，范数一致有界。与原 $F$ 的迹范数差为 $O(\sqrt t)\|F\|_1$，由此得 (3) 第二式。

### 3.3. 低本征值子空间的负迹

置 $H=V^*WV$，$N$ 为 $H$ 的严格负谱投影，$B_0=V^*W(I_A-P)$。对 (4) 中的每个 $g$，取映射 $R_g$ 从 $\mathbb C^r$ 到 $A$ 中第一因子固定为 $g$ 的空间，满足 $V^*R_g=I_r$ 且算符范数一致有界。这是因为若 $\Pi_g$ 表示该空间的投影，则 $V^*\Pi_g V=I_r/m+O(\sqrt t)$，可取 $R_g=\Pi_g V(V^*\Pi_g V)^{-1}$。写 $R_g=V+T_g$，则 $T_g$ 的像垂直于 $\mathcal L$。

令 $l=\|N B_0\|_1$。压到第一因子固定为 $g$ 的空间后 $W$ 半正定，故
$$
 0\le\mathrm{Tr}(N R_g^* W R_g)
 \le -\|H_-\|_1+C l+C a .
$$
在同一半正定矩阵上对 $R_g N,E_g$ 作 Cauchy–Schwarz，得到
$$
 \|N R_g^* W E_g\|_1\le C\sqrt{(l+a)a}.
$$
又 $N R_g^* W E_g=N B_0 E_g+N T_g^* D E_g$。在 (4) 的支撑上取逆并求和，得
$l\le C[\sqrt{(l+a)a}+a]$，从而 $l\le C'a$。代回第一式得 (3) 末式。

## 4. 任意低谱截断后的配对

定义实数 $A(t)=\mathrm{Tr}(P W S)$。由于 $P$ 是谱投影，
$$
 A(t)\ge-t\|H_-\|_1\ge-Cta,\qquad
 A(t)+\mathrm{Tr}(TS)=\mathrm{Tr}(WS)<0 . \tag{5}
$$
$M(t)>0$，否则 $a=0$ 与 (5) 矛盾。由 (2)、(3) 及 $D=(I_A-P)D(I_A-P)$，
$$
 \mathrm{Tr}(TS)
 \ge c a-C\sqrt{tab}+\mathrm{Tr}(Y S_{BB})
 \ge c'a-C't b+\mathrm{Tr}(Y S_{BB}) .
$$
这里 $Y$ 是块正算符，$S_{BB}$ 是第二因子上的局部压缩，故由第 1 节的球界有 $\mathrm{Tr}(Y S_{BB})\ge-\epsilon b$。于是 (5) 给出
$$
 a\le C t b,\quad \|F\|_1\le C\sqrt t\, b,\quad
 b\le M(t)\le(1+C\sqrt t)b,\quad
 -Ct^2 M(t)\le A(t)\le Ct M(t) . \tag{6}
$$
特别地 $b>0$。同一计算还给出
$$
 0\le\mathrm{Tr}\,[Y(I_B-U_{BB}^\Gamma/m)]\le C t b . \tag{7}
$$

现在对 $Y/\mathrm{Tr}\,Y$ 和 $U_{BB}$ 用[能量估计 (1)](operator-rigidity.md#1-目标和余量)。该引理只用到第一因子的维数，允许第二因子比第一因子小。注意 $b/m\le\mathrm{Tr}\,Y\le b$。将结论中的矩阵在 $A$ 上补零，并分别按 $\mathrm{Tr}\,Y/M(t)$ 和其平方根缩放，仍记作 $\rho,L$。由 (6)、(7) 有
$$
 \rho\succeq0,\qquad \left\|T/M(t)-\rho\right\|_1=o(1),
 \qquad \mathrm{Tr}\rho=1+o(1),
$$
$$
 \mathrm{Tr}(L^* S L)\le C t,\qquad
 \mathrm{Tr}(P'\rho)\le C\|P' L\|_2^2+o(1) \tag{8}
$$
对全空间任意正交投影 $P'$ 成立。最后一式在补零后仍成立，因为对压到 $B$ 后的正收缩，可用谱投影在 $[0,1]$ 上的积分表示。能量中 $E$ 的贡献至多为 $\epsilon\|L\|_2^2$ 的绝对值。上述 $o(1)$ 只需沿任意选取的 $\epsilon\le t\to0$ 成立。

## 5. 比较不同尺度

对任何固定 $K>1$，在 (8) 取 $P'=\mathbf1_{[Kt,\infty)}(S)$。因为 $S\succeq0$，$\|P'L\|_2^2\le C/K$，故有常数 $C_0$ 与 $K$ 无关，满足
$$
 M(Kt)\le(C_0/K+o(1))M(t) . \tag{9}
$$
这里 $M(Kt)$ 正是 $P'TP'$ 的迹范数。另一方面，在 $[t,Kt)$ 上用 $\rho$ 替换 $T/M(t)$，配对误差至多为 $Kt\cdot o(1)$。由 (8)、(9) 所用的投影估计以及 $\rho$ 在 $[0,t)$ 上的迹为 $o(1)$，得到
$$
 A(Kt)-A(t)\ge t M(t)(1-C_0/K-o(1)). \tag{10}
$$
这里 $o(1)$ 允许依赖所固定的 $K$。式 (9) 的 $1/K$ 与 (10) 的正增量将互相矛盾。

具体地，固定 $B_1>2C_0+2$。令 $s_i=B_1^i\epsilon$，只考虑有限个固定的 $i$。所有 (6)、(9)、(10) 都适用。取 $\epsilon$ 足够小，由 (10) 对 $K=B_1$ 的估计，
$$
 A(s_{i+1})\ge A(s_i)+s_i M(s_i)/2 .
$$
首步结合 (6) 得 $A(s_1)\ge \epsilon M(\epsilon)/4$。由 (6) 的上界 $A(s_i)\le C s_i M(s_i)$，此后每步至少乘 $1+1/(2C)$。然而直接从 $\epsilon$ 跳到 $s_j$，即在 (9) 中取固定 $K=B_1^j$，又有
$$
 A(s_j)\le C s_j M(s_j)
 \le C(C_0+o(1))\epsilon M(\epsilon).
$$
先选固定 $j$ 使 $(1+1/(2C))^{j-1}/4>C(C_0+1)$，再令 $\epsilon\to0$，得到矛盾。证明没有交换无限次迭代和极限，也没有限制小本征值的个数。定理 1 得证。
