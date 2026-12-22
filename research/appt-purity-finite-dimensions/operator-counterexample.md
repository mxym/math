# 普通 PPT 可分邻域的上界

本篇给出显式的 PPT 纠缠构造，用来检验[算符范数邻域](operator-neighborhood.md)的维数依赖性。与[通常的谱范数可分球](https://arxiv.org/abs/quant-ph/0204159)相比，这里的半径只对 PPT 输入提出保证。全文使用未归一化的正算符，未经独立评审或形式化验证，不作优先权主张。

## 1. 结论

固定 $m\ge3$。定义 $r_m$ 为所有半径 $r$ 的上确界，使对所有 $n\ge m$ 和 $m\times n$ 系统上的 PPT 算符 $Z$，$\|Z-I\|_\infty\le r$ 均保证可分。则
$$
 \boxed{\qquad \frac1m<r_m\le\frac1{m-1},\qquad
               \lim_{m\to\infty}m r_m=1 .\qquad} \tag{1}
$$
左侧严格性见[固定小边的邻域定理](operator-neighborhood.md#1-结论)。下面证明右侧。反例都不是 APPT。因此本构造不反驳一般的 APPT 与绝对可分性猜想。

具体地，任取整数 $k\ge2$，置
$$
 d=\binom{m+k-1}{k},\qquad
 s=\binom{m+k}{k+1},\qquad n=md-s+1,\qquad h=\frac{(m-1)k}{k+1}.
$$
有 $m\times n$ 上的正定 PPT 纠缠算符 $Z$ 满足
$$
 \|Z-I\|_\infty\le \frac1h,\qquad Z^\Gamma\ \text{为余秩 }d\text{ 的正交投影}. \tag{2}
$$
给 $Z$ 加足够小的正倍数单位阵，仍然纠缠，并可使 $Z^\Gamma$ 也正定。令 $k\to\infty$ 即得 (1)。

## 2. 从对称张量删去一个方向

令 $A=\mathbb C^m,\ D=\mathrm{Sym}^k A$，将 $G=\mathrm{Sym}^{k+1} A$ 看成 $A\otimes D$ 的子空间。$d,s$ 是 $D,G$ 的维数。记 $e=e_1$，$y=e^{\otimes k}$，$f=e\otimes y$。令
$$
 B=G^\perp\oplus\mathbb C f\subset A\otimes D,\qquad
 \Pi=I-P_G+ff^* .
$$
$\Pi$ 为到 $B$ 的正交投影，$\dim B=n$。定义
$$
 L:D\longrightarrow A\otimes B,\qquad
 L x=\sum_{i=1}^m e_i\otimes\Pi(e_i\otimes x).
$$
有
$$
 L^*L=\mathrm{Tr}_A\Pi=h I_D+yy^*. \tag{3}
$$
事实上 $\mathrm{Tr}_A P_G=(s/d)I_D$。可在归一化的占据数基 $|\alpha\rangle$ 上验证，$\sum_i\alpha_i=k$。$P_G(e_i\otimes|\alpha\rangle)$ 是占据数 $\alpha+e_i$ 的单位对称张量乘 $\sqrt{(\alpha_i+1)/(k+1)}$，由等权排列求内积即得。对 $i$ 求和得到 $(m+k)/(k+1)=s/d$，不同 $\alpha$ 无交叉项。因此 (3) 成立。

令 $P=L(L^*L)^{-1}L^*$，是秩 $d$ 的正交投影。对第一因子取部分转置，$P^\Gamma$ 是下列算符在 $A\otimes B$ 上的正交压缩，
$$
 F_{A,A}\otimes(h I_D+yy^*)^{-1} ,
$$
其中 $F$ 交换两个 $A$ 因子。这是因为 $L$ 在压缩前是将 $x$ 送入 $\sum_i e_i\otimes e_i\otimes x$ 的映射。由 $F$ 酉知 $\|P^\Gamma\|_\infty\le1/h$。由于 $h>1$，取
$$
 S=I-P,\qquad Z=S^\Gamma=I-P^\Gamma ,
$$
就得到 (2) 的正定和 PPT 条件。

## 3. 像空间里的乘积向量不足

取任意乘积向量 $a\otimes b\in\mathrm{ran}\,S$。它与 $L$ 的像正交。测试 $L(\bar a^{\otimes k})$，用 $\bar a^{\otimes(k+1)}\in G$ 得
$$
 0=\langle L(\bar a^{\otimes k}),a\otimes b\rangle
  =\langle\Pi(\bar a^{\otimes(k+1)}),b\rangle
  = a_1^{k+1}\langle f,b\rangle .
$$
因此所有这样的乘积向量都与 $u=e\otimes f$ 正交。可是 $L^*u=y$，故
$$
 \langle u,Su\rangle=1-\frac1{h+1}>0 .
$$
若 $S$ 可分，则其像由像中的乘积向量张成，因为正半定秩一项之和的核是各核的交。与上式矛盾。部分转置保持可分锥，所以 $Z$ 同样纠缠。由[奇异部分转置定理](singular-transpose.md#1-结论)，这种 $Z$ 不可能 APPT。可分锥和 APPT 锥均闭，因而小正扰动保留这一反例的两项严格排除性质。

## 4. 两个具体尺度

* 取 $m=3,\ k=2$，得 $d=6,\ n=9,\ h=4/3$，产生 $3\times9$ 的例子。
* 取 $k=m$，有 $m\|Z-I\|_\infty\le(m+1)/(m-1)\to1$。这里长边随小边迅速增长。因此不能在[长矩形 PPT 定理](flat-rectangular.md#1-命题)中将任意固定 $c<1$ 改为某个与维数无关的 $c>1$，即便另一个扰动为零。

本篇没有确定各固定 $m$ 的 $r_m$ 精确值，也没有排除在 APPT 前提下得到更大的一致邻域。
