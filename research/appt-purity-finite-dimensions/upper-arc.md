# 任意维数下不等高双上偏差的等号圆弧

[等高锐界](sharp-two.md)的极值分析可以给出一段不等高的精确判据。这里需要同时控制两个行向量的夹角，以及在权重区间的端点取极值时产生的单侧导数。本文含计算机辅助的整数区间证明，未经独立评审或形式化验证，不作优先权主张。

**定理。** 设 $m,n\ge3$，$x,y$ 为正交单位向量，$\alpha\ge\beta\ge0$。若
$$
 \beta\ge\sqrt{237/263}\,\alpha ,
$$
则 $I+\alpha xx^*+\beta yy^*$ 是 APPT 当且仅当 $\alpha^2+\beta^2\le4$，也当且仅当它绝对可分。特别地，$\beta/\alpha\ge0.95$ 的整段都适用。对 $3\times3$，另有[覆盖所有比例的证明](row-angle.md)。

等价的见证上界对 $m,n\ge2$ 都成立。令 $\mu_1\ge\mu_2$ 为迹一块正算符的两个最大负幅度，不足补零。记
$$
 e_0=13/500,\qquad q=\sqrt{1/2+e},\quad p=\sqrt{1/2-e},\quad 0\le e\le e_0 .
$$
则
$$
 q\mu_1+p\mu_2\le1/2. \tag{1}
$$
矩阵谱的结论由对偶性、凸性和[反序配对](two-spikes.md#4-可分谱及尚未覆盖的范围)得到。下文还证明 (1) 的取等方向。

## 1. 同时对权重和见证取极值

在固定维数对 $W,e$ 同时最大化 $\nu=q\mu_1+p\mu_2$，假设 $\nu\ge1/2$。若 $\mu_2=0$，由单项界立刻矛盾。以 $x,y$ 为相应正交单位本征向量，取
$$
 V=[x,y],\quad D=\mathrm{diag}(q,p),\quad T=VDV^*,\quad
 v=q\mu_1/\nu,\quad w=p\mu_2/\nu,\quad
 L=\mathrm{diag}(v,w),\quad \rho=VLV^*.
$$
若 $0<e<e_0$，对 $e$ 求导得 $\mu_1/q=\mu_2/p$。在 $e=0$，右导数非正迫使 $\mu_1=\mu_2$。若 $e=e_0$，左导数非负。于是
$$
 v=q^2+r=\tfrac12+d,\quad w=p^2-r=\tfrac12-d,\quad
 r\ge0,\quad d=e+r,\quad r=0\ \text{或}\ e=e_0 .
$$
置 $M=v/(2q),\ N=w/(2p)$，有 $\mu_1\ge M,\ \mu_2\ge N$。由 $\mu_1\le1/2$ 得 $v\le q$，故 $0\le d\le0.24$。

沿用[等高稿第 1 节](sharp-two.md#1-变分与记号)。极大性下局部变分仍然适用，因为 $WT=-\nu\rho$，且对固定的 $q,p$，用 $T$ 与任一块正算符的负配对都不超过相应自行排序的加权负幅度。故 $W,\rho$ 的两个边际相同，记作 $H,K$，交换因子使 $\mathrm{Tr}\,H^2\ge\mathrm{Tr}\,K^2$。在 $H$ 的降序本征基中记行块 $X_i=[x_i,y_i],\ D_i=X_i^*X_i$，$d_i=\mathrm{Tr}(LD_i)$，并置
$$
 a=d_1=\tfrac12-h,\quad b=d_2,\quad t=\sum_{i\ge3}d_i,\quad
 z=(b-t)/2,\quad P=\sqrt{ab},\quad Q=\sqrt{at}.
$$
由[局部缩放不等式](sharp-two.md#1-变分与记号) (5) 得 $P\ge M\ge q/2$，从而 $a\ge 0.353$，$t\le1-1/\sqrt2$。

## 2. 任意后续行基下的范数损失

令 $J_i=\mathrm{Tr}(W_{ii}T_{ii}),\ j_i=\mathrm{Tr}(W_{ii}\rho_{ii})$，$u=\lambda_{\min}(D_1)$。在第一行不变、其余行任意酉变换后，记
$$
 \mathcal L=\sum_{i>1}\lambda_{\min}(D_i).
$$
仍然有
$$
 \frac{(\nu a+J_1)^2}{a(1-a)}
 \ \le\ \frac14-p^2\big[(u-1/2)^2+u\mathcal L\big]. \tag{2}
$$
事实上，和[等高稿第 2 节](sharp-two.md#2-第一行及尾部的预算)同样地，左侧至多为 $\sum_{i>1}\|X_1 D X_i^*\|_\infty^2$。每项取 $D_1^{1/2}D D_iD D_1^{1/2}$ 的最大本征值，比取迹至少少 $p^2u\,\lambda_{\min}(D_i)$。迹的和为
$$
 \mathrm{Tr}(D_1D(I-D_1)D)
 =\tfrac14-\|D^{1/2}(D_1-I/2)D^{1/2}\|_{\rm F}^2
 \le\tfrac14-p^2(u-1/2)^2 .
$$
由此 $h\ge0,\ J_1\le h/2$，并且
$$
 g=\frac h{2(1-a)},\qquad
 (u-\tfrac12)^2+u\mathcal L\le g/p^2,\qquad
 u\ge (\tfrac12-\sqrt g/p)_+. \tag{3}
$$

在原本征基，若 $t>0,\ z>0$，在等高稿 (5) 中取缩放参数 $\sqrt{a/t}$ 并压到 $V$ 的像，有
$$
 N I_2\preceq Q I_2+\sqrt{a/t}\,(b-t)D_2,\qquad
 \mathcal L\ge\ell=\frac{(N-Q)Q}{2az}. \tag{4}
$$
下面将看到 $N\ge Q$。所以 $\ell\le1$，由 (3) 配方得
$$
 \ell(2-\ell)\le4g/p^2,\qquad
 u\ge\frac{1-\ell}2-\sqrt{g/p^2-\ell(2-\ell)/4}. \tag{5}
$$
(5) 也适用于 $\ell$ 的任一非负下界。当 $u>0$，由 (3) 对任意后续行基还有
$$
 \mathcal L\le g/(p^2 u). \tag{6}
$$

## 3. 相位平均的限制

置
$$
 s=Mv+Nw,\quad f=\big[(1-2t)/2-qP\big]_+,\quad
 F=wf/p,\quad G=\frac{(M+N+a-1)_+^2 w u}{1-a}.
$$
有
$$
 F\le t^2,\qquad
 F+G\le a^2+b^2+t^2-s,\qquad
 s+G\le a^2+b^2+t d_3 . \tag{7}
$$
若只有两行，取 $d_3=0$，或在开始时给见证补零行。为使变分不受影响，可在整个证明开始固定两因子维数均至少为三，较小尺寸的结论由补零得到。

逐项说明与[等高稿第 2、3 节](sharp-two.md#3-相位平均的矩阵余量)的对应关系。用 $T$ 替代该稿的 $P$，$T_{12}$ 范数至多为 $q/2$，且 $\rho\succeq(w/p)T$。由 $WT=-\nu\rho$，尾部同样满足
$$
 F\le t^2,\qquad F\le\sum_{i\ge3}j_i+t^2-\sum_{i\ge3}d_i^2 .
$$
相位平均给出的 $Z\succeq0$ 不变。取 $U=X_1L^{1/2}$，仍有 $U^*U\succeq wuI$。同样的逆矩阵检验给出 $\mathrm{Tr}(Z\rho)+j_1\ge G$，此处负配对为 $-\mathrm{Tr}\,\mathrm{diag}(\mu_1,\mu_2)\le-(M+N)$。用到 $(M+N+a-1)_+\le1-a$，因 $M+N\le\mu_1+\mu_2\le1$。若括号为负，直接用零下界。最后将 $\mathrm{Tr}\,K^2$ 上界取为 $a^2+b^2+\sum_{i\ge3}d_i^2$，用 $-\mathrm{Tr}(W\rho)\ge s$ 合并，得 (7)。

## 4. 适应两个系数的行缩放

记 $g_x=\|x_1\|^2,\ g_y=\|y_1\|^2$。在[等高稿第 4 节](sharp-two.md#4-两次改变第一行)的第一步，第一行乘 2 的检验给出
$$
 g_x-\tfrac12\le(P-M)/M+h/(4qM),
$$
因为 $x_1^*W_{11}x_1\le J_1/q\le h/(2q)$。若 $\alpha=\sqrt{b/a}<1$，对 $x$ 的第一行乘 $\alpha$ 后在缩放参数为 1 的等高稿 (5) 中检验。此时对角费用至多为 $b=\alpha P$，故
$$
 \tfrac12-g_x\le \frac{\alpha(P-M)}{2(1-\alpha)M}
                   +\frac{(1-\alpha)h}{4qM}. \tag{8}
$$

再分别将 $x,y$ 的第一行乘 $q,p$，在同一参数为 1 的矩阵不等式中检验，以 $v,w$ 加权相加。因 $p>1/2$，负本征值幅度以 $M,N$ 代替仍是必要条件。置
$$
 A=(1-q)v/q+a q^2,\quad B=(1-p)w/p+a p^2,\quad
 J=\tfrac12\max\big\{v(1-q)^2/q,\ w(1-p)^2/p\big\}.
$$
展开得
$$
 s-A v g_x-Bw g_y\le b^2+t^2+Jh .
$$
其中首行 $W_{11}$ 的额外费用由 $J_1\le h/2$ 得到上界 $Jh$。用
$$
 \delta=A-B=q-p-2e(1-a)+r(1/q+1/p-2)\ge0
$$
和 $vg_x+wg_y=a$，再代入 $v(g_x-1/2)\le 2q(P-M)+h/2$。这里 $\delta\ge0$ 来自 $q-p=2e/(q+p)$ 和 $a\ge0.353$。整理得
$$
 (B-\tfrac14+de-J-\delta/2-h/2)h
 \le 2z^2-d^2+ed/2+2q\delta(P-M). \tag{9}
$$
具体可用 $s-(A v+B w)/2=(v^2+w^2)/2-a(vq^2+wp^2)/2$ 及 $b^2+t^2=(1/2+h)^2/2+2z^2$ 展开。

## 5. 将接近取等的情形一起定标

置 $X=z-e/2$。因 $P\ge M$，
$$
 P^2-M^2=(X-r)/2-hz-h^2/2-r^2/(4q^2)\ge0,\qquad
 N^2-Q^2=P^2-M^2+h^2+r^2/(4p^2q^2). \tag{10}
$$
从 $ab\ge M^2\ge1/8+e/4$ 先得 $az\ge h^2/2+e/4$，所以 $z\ge0$。故 $0\le r\le X,\ h^2\le X$。若 $X=0$，则 $h=r=0,\ P=M$，这时 $\mu_1\le P$ 强制 $\nu=1/2$。下面排除 $X>0$。

令
$$
 Y=h/X,\qquad \lambda=1-r/X,\qquad
 R=(P^2-M^2)/X,\qquad B_1=R/(P+M).
$$
由 $b\le a$ 可知 $X\le1/4$，且 $\lambda\in[0,1]$。断言 $Y\le10$。当 $X\ge1/100$，由 $h^2\le X$ 成立。否则 $h\le0.1,\ z\le0.023,\ d\le0.036,\ w\ge0.464,\ r\le0.01$。直接代入有 $B>0.379,\ J<0.04,\ \delta<0.022$，例如 $B\ge(\sqrt2-1)0.464+0.4\cdot0.474$，$\delta=2e[1/(q+p)-(1-a)]+r(1/q+1/p-2)$。由 $P+M>0.7$ 及 $R\le1/2$ 得 $B_1<0.72$。将 (9) 除以 $X$ 得
$$
 (B-\tfrac14+de-J-\delta/2-h/2)Y\le
 2e+2X-3e(1-\lambda)/2-X(1-\lambda)^2+2q\delta B_1 . \tag{11}
$$
此时左侧系数大于 $0.028$，右侧小于 $0.1$，足够了。

## 6. 两次旋转控制第二行

这一节只在使用的分母严格为正时应用。记 $m_x=\sum_{j>2}\|x_j\|^2$。在等高稿 (5) 中取参数 $\sqrt{a/b}$，由 $d_j\le t$ 得 $M\le P-(b-t)\sqrt{a/b}\,m_x$。置
$$
 g_0=\frac{P B_1}{2az},\quad
 u_-=\frac{\alpha B_1}{2(1-\alpha)M}+\frac{(1-\alpha)Y}{4qM},\quad
 u_+=B_1/M+Y/(4qM).
$$
则 $m_x\le Xg_0$，且由第 4 节
$$
 B_-=\tfrac12-X(u_++g_0)\le\|x_2\|^2\le
 B_+=\tfrac12+X u_-,\qquad
 \|y_2\|^2\le Y_2=(b-vB_-)/w.
$$
由 (6)，对所有后续行基有 $\mathcal L\le X L_0$，其中
$$
 L_0=\frac{Y}{2(1-a)p^2u}.
$$
以下设 $B_->0$。记 $\Pi$ 为到 $x_2^\perp$ 的正交投影。由 $\|x_2\wedge y_2\|^2=\det D_2\le X L_0\mathrm{Tr}\,D_2$ 得
$$
 \|\Pi y_2\|^2\le X C_2,\qquad C_2=L_0(B_++Y_2)/B_- .
$$

将第二、三行变换为和、差各除以 $\sqrt2$，记相应的矩阵为 $D_+,D_-$。由 $H_{23}=0$，两者的迹都至多为 $(b+d_3)/(2w)$。再用 $\mathcal L\le X L_0$ 和外积的平行四边形恒等式，
$$
 \|x_2\wedge y_3+x_3\wedge y_2\|^2
 \le 2(\det D_++\det D_-)\le (1-a)X L_0/w .
$$
故
$$
 \|\Pi y_3\|^2\le X C_3,\qquad
 C_3=\frac{(\sqrt{(1-a)L_0/w}+\sqrt{g_0Y_2})^2}{B_-}.
$$
由 (7)，沿 $x_2$ 直线的 $y_3$ 分量模平方至少为
$$
 \theta=\frac{(s+G-a^2-b^2)/t-vX g_0}{w}-X C_3 .
$$
若 $\theta>0$，再用 $H_{23}=0$，即 $w|y_2^* y_3|=v|x_2^*x_3|$。置 $m=m_x/X\le g_0,\ \tau=v/w,\ C=\sqrt{X C_2 C_3}$，得到
$$
 \|(I-\Pi)y_2\|^2/X\le
 \frac{(\tau\sqrt{B_+m}+C)^2}{\theta}.
$$
为保留第一本征向量尾部的贡献，减去 $\tau m$ 再取上界，得
$$
 \|(I-\Pi)y_2\|^2/X-\tau m\le C_4,\qquad
 C_4=\left(\frac{\tau^2 B_+}{\theta}-\tau\right)_+g_0
 +\frac{2\tau\sqrt{B_+g_0}\,C+C^2}{\theta}.
$$
现在将 $\|y_2\|^2\le X(C_2+C_4+\tau m)$ 和 $\|x_2\|^2\le B_+-Xm$ 代入 $b=v\|x_2\|^2+w\|y_2\|^2$，减去 $v/2$ 后除以 $X$。得到
$$
 1+Y/2\le(1-\lambda)/2+v u_-+w(C_2+C_4). \tag{12}
$$

## 7. 整数区间检验

[程序](upper-arc-check.cpp)检查两个三维长方体。两者的前两个坐标都是 $0\le X\le1/4,\ 0\le Y\le10$。第 0 种取 $\lambda=1$，第三坐标是 $0\le e\le e_0$。第 1 种取 $e=e_0$，第三坐标是 $0\le\lambda\le1$。这些闭盒覆盖了第 1 节的全部选择，包含 $X$ 趋于零的情形。$X=0$ 本身已单独处理。

程序用 $10^{-10}$ 为端点单位。每次加、减、乘、除均向外取整，除法只在分母有严格正下界时使用。所有区间端点的绝对值限制在 $2^{59}$ 以内，乘法和取整除法的中间量用有符号 128 位整数。开方用浮点数猜一个起点，然后用整数平方比较调整到正确的整数下取整。算术保护失效会强制细分，不会排除盒子。

下面是六个检验编号的含义，任一式在整个盒子违反必要条件即可排除。

1. 检查 $a\ge b,\ a\ge0.353,\ d\le0.24,\ v\le q,\ R\ge0$。用 (10) 给出 $R=\lambda/2-Yz-XY^2/2-X(1-\lambda)^2/(4q^2)$。
2. 检查 (11)。
3. 检查 $F\le t^2$。为减少区间误差，用 $f=X[(1+\lambda-Y)/2-q B_1]_+$。
4. 检查 (7) 第二项。计算 $s$ 时使用 $(q+p)(1-pq)/2+r(q-p)+r^2(q+p)/(2pq)$。先用 (3) 给出的 $u$ 下界，经检验 5 后还可用 (5) 提高下界。
5. 令 $n=Q[R+XY^2+X(1-\lambda)^2/(4p^2q^2)],\ l=2az(N+Q)$。则 $\ell=Xn/l$。检验 $\ell\le1,\ \ell(2-\ell)\le4g/p^2$ 及较弱的 $\ell\le4g/p^2$ 时清除分母，后两项再约去一个 $X>0$。$t=0$ 早由 $F\le t^2$ 排除，因为此时 $qP\le q/2<1/2$。
6. 在第 6 节所用分母都有严格正下界时，检验 (12)。用 $u$ 的正下界计算 $L_0$，用 $G$ 的下界估计 $\theta$，所有开方和正部的单侧估计都朝放宽必要条件的方向取。

未排除的盒子分成两个覆盖原盒的闭子盒。复算命令如下。

```sh
clang++ -std=c++20 -O3 upper-arc-check.cpp -o /tmp/appt-upper-arc
/tmp/appt-upper-arc
```

[输出](upper-arc-check.txt)为第 0 种 62,537 个叶盒、第 1 种 436,056 个叶盒，全部排除。故 $X>0$ 不可能，(1) 得证。

## 8. 取等

取等时极大者满足 $X=h=r=0$，从而 $a=1/2,\ \mu_1=q/2,\ \mu_2=p/2$。由 (2) 的证明，$D_1=I_2/2$，所有后续行基都有 $\mathcal L=0$。沿用[等高稿取等分类](sharp-two.md#7-取等方向与绝对可分性)，所有后续行块有公共像直线，$H_{12}=H_{13}=0$ 和 $v,w>0$ 使它与两个第一行向量都正交。因此在局部酉和相位变换后，两个方向为 $a_{12},a_{13}$。反过来，取 Schmidt 系数 $(1,q,p)/\sqrt2$ 的纯态部分转置，恰好给出所述负本征值和方向。
