# 以可分解算符和有界局部维数的块正算符逼近一般见证

本文把[高斯压缩与有限秩逼近](gaussian-witness.md)中的有限秩项加强为块正项，并同时控制两个主要项的迹之和。关键是把两种部分转置方向的交叉块用同一个乘积向量检验。书面证明草稿，未作独立评审或形式化核验，不作优先权主张。

## 1. 结论

称 Hermitian 算符块正，若在所有乘积向量上的二次型均非负。用 $\|\cdot\|_2$ 表示 Hilbert–Schmidt 范数。$\Gamma$ 为第二因子上的部分转置。两个因子维数可任意。

**定理 1**　对每个 $\epsilon>0$，有可有效选取、与维数无关的正整数 $k(\epsilon)$，使每个迹为 1 的块正算符 $W$ 都能写为
$$
 W=A+B^\Gamma+V+E,\quad A,B\succeq0,\qquad
 V\ \text{块正},\qquad E=E^*,
$$
$$
 \mathrm{Tr}(A+B)+\mathrm{Tr}\,V\le1,\qquad
 \|E\|_2\le\epsilon. \tag{1}
$$
此外，存在各自维数至多为 $k(\epsilon)$ 的局部子空间 $S,T$，使 $V$ 仅支撑在 $S\otimes T$。

与只控制有限秩项的秩和范数相比，(1) 可以直接在局部子空间中使用可分锥的对偶性，见[局部可分性检验](local-separability.md)。不能由 (1) 删除 $V$，也不假定 $V$ 可分解。

## 2. 准备及记号

沿用[高斯稿第 2 至 5 节](gaussian-witness.md)的块估计和引理 1。这里列明所需输入，以便区分新步骤。取两个边际的降序本征基，任取 $1\le k<l$。每边把前 $k$ 个方向记作 0，把第 $l$ 个以后的方向记作 1，删去中段。超出维数的部分为空。令两个中段的边际质量之和为 $\eta$，$s=1/l\le4^{-12}$。在这些基中取第二因子的部分转置，若需改回原来的基，只改变 $B$ 的局部酉表示，仍保持其正性和迹。

保留的局部压缩嵌回原空间记为 $W'$，则
$$
 \|W-W'\|_2\le\sqrt{2\eta}.
$$
两个 1 部分的边际均至多为 $sI$。在 $00,01,10,11$ 四个子空间中记
$$
 C=W'_{00,00},\quad Z=W'_{11,11},\quad
 R=W'_{00,11},\quad S_1=((W')^\Gamma)_{00,11}.
$$
除了 $C,Z,R$、$01$ 到 $10$ 的块及相应的共轭转置外，还有两种块。

* $01,10$ 各自的对角块及它们与 $11$ 的交叉块，合计平方范数开方至多为 $4(ks)^{1/4}$，由高斯稿第 5 节第一步。
* $00$ 与 $01,10$ 的交叉块，合计平方范数开方至多为 $4k^{3/2}\sqrt s$。事实上，在第一因子 0 部分按 $i,j$ 分块，若第二因子的 $f,g$ 分别为 0 和 1 部分的单位向量，则
$$
 |f^*W'_{ij}g|\le
 \sqrt{(f^*W'_{ii}f)(g^*W'_{jj}g)}
 +\sqrt{(f^*W'_{jj}f)(g^*W'_{ii}g)}\le2\sqrt s.
$$
这是[矩形块估计](as-asymptotic.md)的式 (7)。先对 $g$ 取上确界，再按 $i,j,f$ 的基指标求平方和，至多为 $4k^3s$。交换因子并加上转置方向共四块即得所述界。

令 $c=\mathrm{Tr}\,Z,\ \sigma=s^{1/12}$。由高斯稿第 5 节第二步，存在只支撑在 $11$ 上的正半定 $A_1,B_1$ 满足
$$
 \mathrm{Tr}(A_1+B_1)\le c+4\sigma,\quad
 \|Z-A_1-B_1^\Gamma\|_2\le4\sigma^{1/4},\quad
 Z\preceq A_1+\sigma I,\quad Z^\Gamma\preceq B_1+\sigma I. \tag{2}
$$
最后两式同时成立，因为引理 1 对两个矩阵都保留了高于截点的正本征值。当 $c<\sqrt s$ 时两者都取零，由 $\|Z\|_2\le c$ 可得所有式子。

## 3. 同时控制两种交叉块的迹

以下用 $u=e\otimes f$ 表示 $00$ 中任意单位乘积向量，$u'=e\otimes\bar f$。取任意 $v,w\in11$，按第二因子为行指标、第一因子为列指标，把它们的系数写成矩阵 $L,M$。取第一因子 1 部分的标准圆对称复高斯向量 $g$，置
$$
 y=L\bar g+\overline{M\bar g},\qquad
 \lambda=s^{-1/4}.
$$
对单个乘积向量
$$
 (\lambda e+g)\otimes(\lambda^{-1}f+y)
$$
检验 $W'$ 并取期望。其四块分别为 $u,\lambda e\otimes y,\lambda^{-1}g\otimes f,g\otimes y$。一次及三次项期望为零。其余交叉项有两类。

* $\mathbb E(g\otimes y)=v$，故 $00,11$ 给出 $2\mathrm{Re}(u^*Rv)$。
* 因
$$
 \langle e\otimes y,W'(g\otimes f)\rangle
 =\langle e\otimes\bar f,(W')^\Gamma(g\otimes\bar y)\rangle,
 \qquad \mathbb E(g\otimes\bar y)=w ,
$$
$01,10$ 给出 $2\mathrm{Re}((u')^*S_1w)$。

两项可以独立指定 $v,w$。$01$ 与 $10$ 的对角期望分别至多为 $\sqrt s(\|v\|^2+\|w\|^2)$ 和 $\sqrt s$。前者用 $\mathbb E\|y\|^2=\|v\|^2+\|w\|^2$ 和第二因子 1 部分的边际上界，后者用对第一因子 1 部分求迹后在 $f$ 上的二次型至多为 1。

在 $11$ 的对角期望中，$g\otimes L\bar g$ 与 $g\otimes\overline{M\bar g}$ 的交叉项因 $g$ 的共同相位而消失。第一部分由高斯配对给出
$$
 v^*Zv+\mathrm{Tr}[(\mathrm{Tr}_A Z)(\mathrm{Tr}_A vv^*)]\le
 v^* A_1 v+(\sigma+s)\|v\|^2.
$$
第二部分先把第二因子共轭、矩阵换为 $Z^\Gamma$，同理至多为 $w^*B_1 w+(\sigma+s)\|w\|^2$。

合并并令 $\omega=\sigma+s+\sqrt s$，得到
$$
\begin{aligned}
 0\le{}&u^*Cu+\sqrt s+
 2\mathrm{Re}\{u^*Rv+(u')^*S_1w\}\\
 &+v^*(A_1+\omega I)v+w^*(B_1+\omega I)w.
\end{aligned} \tag{3}
$$
定义
$$
 G=R(A_1+\omega I)^{-1/2},\qquad
 H=S_1(B_1+\omega I)^{-1/2}.
$$
在 (3) 中分别对 $v,w$ 取最小值得
$$
 V_0=C+\sqrt s I_{00}-GG^*-(HH^*)^\Gamma
 \quad\text{块正}. \tag{4}
$$
这里用到 $u^*(HH^*)^\Gamma u=(u')^*HH^*u'$。在整个空间中补零仍块正，因为局部投影把乘积向量映为乘积向量或零。因而
$$
 \|G\|_2^2+\|H\|_2^2\le \mathrm{Tr}\,C+k^2\sqrt s. \tag{5}
$$
两个交叉块合计只计一次 $\mathrm{Tr}\,C$。若 $11$ 为空，直接令这两个算符为零。

## 4. 正半定补全与最终误差

在 $00\oplus11$ 上取正半定矩阵
$$
 A_0=\binom{G}{A_1^{1/2}}
       \begin{pmatrix}G^*&A_1^{1/2}\end{pmatrix},
 \qquad
 B_0=\binom{H}{B_1^{1/2}}
       \begin{pmatrix}H^*&B_1^{1/2}\end{pmatrix}.
$$
其余位置补零。则 $D_0=A_0+B_0^\Gamma+V_0$ 在 $00$ 块为 $C+\sqrt s I_{00}$，误差范数至多 $k\sqrt s$。在 $11$ 块用 (2)。两个交叉块分别由 $GA_1^{1/2}$ 及 $HB_1^{1/2}$ 部分转置后相应的矩阵元拟合。利用 $\sqrt{x+\omega}-\sqrt x\le\sqrt\omega$ 及 (5)，连同其共轭转置块，合计误差范数至多 $2\sqrt{\omega(1+k^2\sqrt s)}$。部分转置在这些块之间仅重排矩阵元。

由 (4) 和 $\mathrm{Tr}\,C+c\le1$ 有
$$
 \mathrm{Tr}\,D_0\le1+\zeta,\qquad \zeta=4\sigma+k^2\sqrt s .
$$
三个加项都块正。将它们同时除以 $\max(1,\mathrm{Tr}\,D_0)$，得到 $A,B^\Gamma,V$。因为块正算符的平方范数开方至多为迹，改动至多为 $\zeta$。综上，
$$
\begin{aligned}
 \|W-A-B^\Gamma-V\|_2
 \le{}&\sqrt{2\eta}+4(ks)^{1/4}+4k^{3/2}\sqrt s+k\sqrt s\\
 &+4\sigma^{1/4}+2\sqrt{\omega(1+k^2\sqrt s)}+\zeta . \tag{6}
\end{aligned}
$$

最后给出有限选取过程。可先用更小的正有理数替代 $\epsilon$，令 $J\ge16/\epsilon^2$ 为整数，取 $k_0=1$。依次固定 $k=k_i$，取 $l=k_{i+1}>k$ 足够大，令 $s=1/l\le4^{-12}$ 且 (6) 除首项之外的和严格小于 $\epsilon/2$。例如逐次加倍，使用有理根式上界检查即可，因为这些项随 $l$ 增大趋于零。两个边际的迹之和为 2，$J$ 个互不重叠的中段中至少有一段的质量和 $\eta\le2/J$。取这组 $k,l$，则 $\sqrt{2\eta}\le\epsilon/2$，以 $k(\epsilon)=k_J$ 即得 (1)。证毕。
