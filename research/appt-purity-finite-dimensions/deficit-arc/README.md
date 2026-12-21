# 两个下偏差在一段完整比例区间上的精确判据

本稿沿用[一上一下的证明](../opposite.md)中的行基选择与变分方法，改为处理两个正本征方向。文末一个三实变量的有理检验用到 [Python 标准库程序](boxes.py)。本文是研究稿，未经外部同行评议或形式化核验，不作优先权主张。

## 1. 定理

在任意有限复系统 $\mathbb C^m\otimes\mathbb C^n,\ m,n\ge2$ 中，设 $W$ 块正，$\mathrm{Tr}\,W=1$，$\lambda\ge\mu$ 是最大的两个特征值。则
$$
 \boxed{\quad \lambda+z\mu\le c(z):=\frac{1+\sqrt{1+z^2}}2
       \qquad(0\le z\le8/15).\quad} \tag{1}
$$
每个 $z$ 均有等号例子。等价的谱结论如下。设 $x,y$ 为正交单位向量，$0\le p\le1,\ 0\le q\le8p/15$。下列三项等价，正矩阵可先除以迹。

1. $I-pxx^*-qyy^*$ 为 APPT。
2. $4p+q^2\le4$。
3. $I-pxx^*-qyy^*$ 绝对可分。

确实，单位向量的投影作部分转置，最大的两个特征值为 $s_1^2,s_1s_2$，其中 $s_1,s_2$ 是前两个 Schmidt 系数。于是 APPT 恰好要求
$$
 1\ge\max_s(p s_1^2+q s_1s_2)=\frac{p+\sqrt{p^2+q^2}}2.
$$
最后一步是二阶实对称矩阵的最大特征值。令 $p=1,q=z$，相同计算给出 (1) 的等号见证。对任意块正见证，$p>0$ 时由 (1) 及有序配对，
$$
 \mathrm{Tr}\,[W(I-pxx^*-qyy^*)]\ge1-p\lambda-q\mu\ge1-pc(q/p).
$$
可分锥对偶性给出绝对可分，$p=0$ 平凡。超出本稿比例区间时，APPT 计算只需 $q\le p$，但可分性另需论证。等高的通用估计见[较早的双下偏差稿](../two-deficits.md)。

## 2. 取支持函数的最大值

按[联合负谱界第 1 节](../joint-bound.md)，任意行基下
$$
 W_{ii}\succeq0,\quad d_i=\mathrm{Tr}\,W_{ii},\quad
 \|W_{ij}\|_1\le\sqrt{d_i d_j}.
$$
从而 $\|W\|_2\le1$，迹一截面紧。反设 (1) 有反例。固定维数，同时在 $W$ 和 $z\in[0,8/15]$ 上最大化
$$
 F=(\lambda+z\mu)/c(z).
$$
则 $F>1,\ z>0,\ \mu>0$。取正交单位本征向量 $u,v$。记
$$
 L=\lambda/F,\quad M=\mu/F,\quad
 D=\frac{z\mu}{\lambda+z\mu},\qquad
 r_i=\|u_i\|,\quad s_i=\|v_i\|.
$$
在任意行基下都有
$$
 d_i=(1-D)r_i^2+D s_i^2. \tag{2}
$$
事实上，将第 $i$ 行列同时乘 $1+\epsilon$ 再除以迹，得到块正 $W(\epsilon)$。因 $0<z\le1$，固定向量上的 $u^*W(\epsilon)u+zv^*W(\epsilon)v$ 不超过相应有序本征值的加权和，故在零取极大。求导即得 (2)。此法允许重根。

在第一边际的支撑上限制 $W$。由非对角块界，支撑外的行列全零，故正特征值和迹不变。支撑维数为一时 $W$ 半正定。为二时 [Johnston 的 qubit–qudit 定理](https://arxiv.org/abs/1309.2006) 和第 1 节的 APPT 计算给出 (1)，只需在这个子系统上把 $p=1/c(z),q=z/c(z)$ 的绝对可分算符与 $W$ 配对。故可设第一边际正定且维数至少三。

## 3. 三组行的共同约束

如[相反符号稿第 3 节](../opposite.md)，用 [Au-Yeung 与 Poon 的联合数值域定理](https://faculty.sites.iastate.edu/ytpoon/files/inline-files/02.pdf) 逐行选基，令每行 $u_i\perp v_i$，除最后两行外全部满足 $r_i=s_i$。与前稿的区别在于，现有至少一行满足 $r_i=s_i>0$，这是由正定性和 (2) 保证的。

对任意 $h,k\ge0$，将两个本征方程的第 $i$ 行分别与该行单位方向配对，共用迹范数上界，得
$$
 h\lambda r_i+k\mu s_i
 \le\sqrt{d_i}\sum_j\sqrt{d_j}\max(h r_j,k s_j). \tag{3}
$$
两行向量中有零项时可补选正交单位方向。这里用于迹配对的矩阵在两端均有正交方向，故两项的系数给出其奇异值。若每行均有 $r_i=s_i$，取 $h=k=1$ 得 $\lambda+\mu\le1$，矛盾。

将最后两行记为 $a,b$，设
$$
 (r_a,s_a)=(\sqrt X,t\sqrt X),\qquad
 (r_b,s_b)=(w\sqrt Y,\sqrt Y),\qquad
 X,Y>0,\quad 0\le w,t<1.
$$
余行的共同平方和记为 $g$。归一化给出
$$
 X=(1-g)\frac{1-w^2}{1-w^2t^2},\quad
 Y=(1-g)\frac{1-t^2}{1-w^2t^2}.
$$
置
$$
 \alpha=\sqrt{1-D+Dt^2},\quad\beta=\sqrt{D+(1-D)w^2},\quad
 C=g+\alpha X+\beta Y,\quad
 U=g+\alpha X+w\beta Y,\quad V=g+t\alpha X+\beta Y.
$$
在等长行用 $(h,k)=(1,1),(1,w),(t,1)$ 代入 (3)。在 $a$ 行用前两组权重，在 $b$ 行用第一组和第三组。因 $\lambda>L,\mu>M$，得到
$$
 \begin{aligned}
 L+M&<C,&L+wM&<U,&tL+M&<V,\\
 L+tM&<\alpha C,& L+wtM&<\alpha U,\\
 wL+M&<\beta C,& wtL+M&<\beta V .
 \end{aligned}\tag{4}
$$
其中 $U,V\le1$ 也由 Cauchy–Schwarz 直接得到。

## 4. 内部参数的解析排除

记 $v_0=\mu/\lambda$。微分 $(1+zv_0)/c(z)$，导数的符号等于 $v_0-z/(1+\sqrt{1+z^2})$ 的符号。若最优 $z<8/15$，则 $v_0=z/(1+\sqrt{1+z^2})<1/4$，于是
$$
 L=\frac1{1+v_0^2},\qquad
 \delta=1-L\le1/17,\quad M=\sqrt{L\delta},\quad D=2\delta .
$$
这里仅用 (4) 的第二行。设 $K=(1-w^2)/(1-t^2),\ X=KY$，
$$
 E_0=w^2+(1-\alpha)K=\frac{\beta^2+\alpha w^2}{1+\alpha}.
$$
由 $w\beta\le E_0\le\beta$ 得
$$
 L<\min\{\alpha+\alpha(\beta-E_0)Y-Mt,\quad
          \alpha-\alpha(E_0-w\beta)Y-Mwt\}
 \le\alpha-Mt E_0/\beta .
$$
最后一步取两条相反单调性的直线的交点。令 $s=\sqrt2\,t,\ A=\sqrt L,\ p_0=\sqrt{2\delta}$。由 $E_0/\beta\ge\beta/(1+\alpha)$ 和
$(1+\alpha)(\alpha-L)=\delta(s^2-1+\alpha)$，
$$
 s^2-1+\alpha>A s\beta/p_0\ge A s. \tag{5}
$$
若 $s\le1$，则 $\alpha\le A$，左侧减 $A s$ 至多为 $(s-1)(s+1-A)\le0$。故 $h_0=s^2-1\in(0,1)$。

由 $C=1+(\beta-E_0)Y$，在 $L+Mt<\alpha C$ 的右侧可将 $Y$ 增大到 $(1-t^2)/(1-w^2t^2)$，即取 $g=0$。代入后得
$$
 L+Mt<\alpha^2+
 \alpha(1-t^2)\frac{\beta-\alpha w^2}{1-t^2w^2}
 \le \alpha^2+\alpha(1-t^2)\beta .
$$
最后一步用 $\alpha\ge t\ge t^2\beta$。再由 $\alpha^2=A^2+\delta h_0$ 和 (5)，
$$
 p_0 A s<p_0^2 h_0+(1-h_0)\alpha\beta
 \le p_0^2 h_0+(1-h_0)\alpha p_0(h_0+\alpha)/(A s).
$$
然而
$$
 A^2s^2-p_0 h_0 A s-(1-h_0)\alpha(h_0+\alpha)
 =h_0[2A^2-\delta(1-h_0)-(1-h_0)\alpha-p_0 A s]
 \ge h_0(1-3\delta-2\sqrt\delta)>0.
$$
矛盾。

## 5. 右端点

若 $z=8/15$，左导数非负，故 $1/4\le v_0\le1$。此时
$$
 2/17\le D\le8/23,\qquad L=16(1-D)/15,\qquad M=2D.
$$
把 (4) 中的 $g$ 消去。令
$$
 K_0=\frac{(1-w^2)(1-t^2)}{1-w^2t^2},\qquad k=(1-g)K_0 .
$$
直接展开得 $C=1+k B_0,\ U=1-kE,\ V=1-kH$，其中
$$
 \begin{aligned}
 B_0&=\frac{\beta+D}{1+\beta}-\frac{D}{1+\alpha},\\
 E&=\frac{D^2(1-w^2t^2)}{(1+\alpha)(w+\beta)(\beta+\alpha w)},\\
 H&=\frac{(1-D)^2(1-w^2t^2)}{(1+\beta)(t+\alpha)(\alpha+\beta t)} .
 \end{aligned}
$$
例如 $E=D/(1+\alpha)-Dw/(w+\beta)$，再有理化即得。由 (4) 必须有
$$
 \begin{gathered}
 C_*=\max\{L+M,(L+tM)/\alpha,(wL+M)/\beta\}>1,\qquad
 B_0>0,\qquad k_*=(C_*-1)/B_0<K_0,\\
 \max\{L+wM,(L+wtM)/\alpha\}+E k_*<1,\\
 \max\{tL+M,(wtL+M)/\beta\}+H k_*<1.
 \end{gathered}\tag{6}
$$
这是关于 $D,w,t$ 的检验。

[检验器](boxes.py)用公分母 $S=2^{36}$ 向外扩大上述 $D$ 区间，与两个 $[0,1]$ 组成初始盒。每次沿最长边二分。所有比较使用整数。

* 以 $D$ 上端估计 $L$ 的下界，以其下端估计 $M$ 和 $L+M=16/15+14D/15$ 的下界。对 $\alpha,\beta$，各平方在相应的有利端点取值，向上取整平方后再取整数平方根加一。故两者都得到上界。
* 计算 $C_*$ 下界及 $B_0$ 上界。$B_0$ 的第一项对 $\beta,D$ 均非减，第二项被减去，分别用 $D$ 上下端。由此得到 $k_*$ 下界。$K_0$ 随 $w,t$ 各自非增，故检验上界时用两者下端并交叉相乘。
* 最后两式的每个正项均向下估计。对 $E,H$ 取分子下界和分母上界，未用到接近零的差的浮点计算。代码中的量除交叉相乘时外均按 $S$ 缩放。任何检验失败即排除整盒。

共检查 73,949 个盒子，36,975 个叶盒全部排除，见[记录](verification.txt)。在此目录执行以下命令即可复算。

~~~sh
python3 -B boxes.py
~~~

两种参数情形都矛盾，故 (1) 成立。原始的双下偏差问题还剩 $8/15<q/p\le1$ 这段比例未由此证明覆盖。

[完整双下偏差证明](../deficit-disk/README.md)另用一组行基和新的不等式覆盖了全部比例。
