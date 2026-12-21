# 一个上偏差和一个下偏差的 APPT 谱恰好绝对可分

本文给出块正算符最大与最小本征值的联合界，并据此完全判定一类三值谱。在两个局部因子均至少二维的任意有限复系统中都适用。本文为书面研究稿，未经独立评审或形式化核验，不作优先权主张。

## 1. 结论

**定理 1**　设 $W$ 为迹一块正算符，记
$$
 \lambda=\lambda_{\max}(W),\qquad
 \mu=\max(0,-\lambda_{\min}(W)).
$$
则 $0<\lambda\le1,\ \mu\le1/2$，且
$$
 \boxed{\quad \lambda\ge1/2\quad\Longrightarrow\quad
       \mu^2\le\lambda(1-\lambda).\quad} \tag{1}
$$
对每个 $1/2\le\lambda\le1$，Schmidt 系数为 $\sqrt{\lambda},\sqrt{1-\lambda}$ 的纯态部分转置都给出等号。

**定理 2**　令 $x,y$ 为任意正交单位向量，$p\ge0,\ 0\le q\le1$。下列三项等价，绝对可分性及 APPT 均允许先除以迹。

1. $I+p xx^*-q yy^*$ 为 APPT。
2. $p^2+4q\le4$。
3. $I+p xx^*-q yy^*$ 绝对可分。

这给出 [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum) 在谱 $(1+p,1,\ldots,1,1-q)$ 上的答案。作为较强的充分条件，2 推出 3 时不需 $x\perp y$。同号的两个上偏差见[另一份研究](two-spikes-all/README.md)。

### 定理 1 如何推出定理 2

取 Schmidt 系数 $s_1\ge s_2\ge\cdots$ 的单位向量，令 $M$ 为它的投影的部分转置。$M$ 的最小、最大本征值分别是 $-s_1s_2,s_1^2$，见[联合界](joint-bound.md)。对所有整体酉方向检验 PPT，可以让 $x,y$ 同时取到这两个本征方向。反之它们在任何方向的期望都在这个区间中。因此 APPT 等价于
$$
 1\ge\max_{s}(p s_1s_2+q s_1^2)=\frac{q+\sqrt{q^2+p^2}}2.
$$
最后的最大值是实对称矩阵 $\left(\begin{smallmatrix}q&p/2\\p/2&0\end{smallmatrix}\right)$ 的最大本征值，可用前两个 Schmidt 系数取得。这恰好给出 2。

若 2 成立，对任意迹一块正算符，当 $\lambda\ge1/2$ 时由 (1) 在上述最大式中取 $s_1=\sqrt\lambda,\ s_2=\sqrt{1-\lambda}$，得 $p\mu+q\lambda\le1$。当 $\lambda<1/2$ 时用 $s_1=s_2=1/\sqrt2$ 和 $\mu\le1/2$ 同样成立。所以对任意这两条单位向量，
$$
 \mathrm{Tr}\big[W(I+p xx^*-q yy^*)\big]\ge1-p\mu-q\lambda\ge0 .
$$
可分锥与块正锥对偶，故得 3。3 到 1 来自可分态必为 PPT。

**推论。** 对任意正半定 $A,B$，令 $p=\mathrm{Tr}\,A,\ q=\mathrm{Tr}\,B$。若 $p^2+4q\le4$，则 $I+A-B$ 绝对可分。将 $A,B$ 分别谱分解并对所有方向取独立凸组合即得，任一迹为零时直接删去该项。此条件在只知道 $p,q$ 时是最优的，因为可取正交秩一方向。具体到任意非零正算符 $Z$，只要某个 $c>0$ 使
$$
 \big(\mathrm{Tr}(Z-cI)_+\big)^2+4c\,\mathrm{Tr}(cI-Z)_+\le4c^2 ,
$$
对 $Z/c$ 应用本推论就足够。这里下标 $+$ 表示正部。

## 2. 极值见证的局部边际

在第一因子任意正交基下写 $W=(W_{ij})$，$d_i=\mathrm{Tr}\,W_{ii}$。由[非对角块估计](joint-bound.md)及该稿定理 1，
$$
 W_{ii}\succeq0,\qquad \|W_{ij}\|_1\le\sqrt{d_i d_j},\qquad \mu\le1/2 .
$$
平方相加得 $\|W\|_2\le1$，所以 $\lambda\le1$，且迹一块正截面紧。记 $H=\mathrm{Tr}_B W$。若 $h=\|H\|_\infty\ge1/2$，则
$$
 \mu\le\sqrt{h(1-h)} .\tag{2}
$$
事实上在 $H$ 的本征基下，[两上偏差稿第 2 节引理 1](two-spikes-all/README.md)给出 $\mu\le\sqrt{h h_2}$，其中 $h_2$ 为第二大本征值。这只用到该引理中的相位平均，不依赖那份稿件中的数值界。秩一边际时所有其他行列均为零，$\mu=0$。

反设 (1) 不成立。在固定维数下，取使
$$
 F=\lambda+\mu^2/\lambda
$$
于 $\lambda\ge1/2$ 区域达到最大值的见证 $W$。此时 $F>1,\ \lambda>1/2,\ 0<\mu\le1/2$。令 $u,v$ 为本征值 $\lambda,-\mu$ 的正交单位本征向量。定义
$$
 L=\lambda/F,\quad M=\mu/F,\quad \delta=1-L,\quad D=2\delta .
$$
由 $\mu<\lambda$ 知 $1/2<L<1$，并有
$$
 M=\sqrt{L\delta},\qquad \lambda>L,\qquad\mu>M.
$$
由 (2)，$h\ge L$ 将导致 $\mu\le M$，故
$$
 d_i\le h<L\quad\text{对任意行基均成立}. \tag{3}
$$

**局部驻点恒等式。** 记 $r_i=\|u_i\|,\ s_i=\|v_i\|$，其中 $u_i,v_i$ 是两向量的第 $i$ 行。则
$$
 d_i=(1-D)r_i^2+D s_i^2 .\tag{4}
$$
为证此式，将第 $i$ 个块行和块列同时乘以 $1+\epsilon$，再除以迹，得到 $W(\epsilon)$。这是局部合同和正缩放，保持块正性。置 $a(\epsilon)=u^*W(\epsilon)u,\ b(\epsilon)=-v^*W(\epsilon)v$。零附近 $a>1/2,\ 0<b<a$，故 $a+b^2/a$ 不超过 $W(\epsilon)$ 对应的极值目标，且在零取等。这里用到目标对 $0<b<a$ 的两个变量都递增。因此无需本征值单重，直接在零求导即可。代入 $a'(0)=2\lambda(r_i^2-d_i)$ 和 $b'(0)=2\mu(s_i^2-d_i)$，得到
$$
 Fd_i=(\lambda-\mu^2/\lambda)r_i^2+(2\mu^2/\lambda)s_i^2 ,
$$
即 (4)。

## 3. 同时选行基和共用迹范数界

可选第一因子正交基，使得每行 $u_i\perp v_i$，而且除最后两行外均有 $r_i=s_i$。

确实，对单位方向 $f$ 取相应行 $u_f,v_f$。取 $\langle u_f,v_f\rangle$ 的实部和虚部以及 $\|u_f\|^2-\|v_f\|^2$。它们为三个 Hermitian 二次型，沿任意正交基的和分别为零。剩余维数至少为 3 时，由 [Au-Yeung 与 Poon 的三矩阵联合数值域凸性定理](https://faculty.sites.iastate.edu/ytpoon/files/inline-files/02.pdf)，三者可同时取零。每次选出一个这样的单位方向后，三个二次型在正交补的迹仍为零，因此可继续。剩下二维时只需使前两个量为零。直接将无迹 Hermitian 二阶矩阵写成三个 Pauli 矩阵的实线性组合，选单位球面上同时垂直两个系数向量的方向。该方向的两个对跖点对应一组正交单位基，两矩阵的对角线均为零。这也处理最初只有二维的情形。

对每个有 $r_i>0$ 的行，特征方程给出，对 $0\le z'\le1$，
$$
 \lambda r_i+z'\mu s_i\le
 \sqrt{d_i}\sum_j\sqrt{d_j}\max(r_j,z's_j). \tag{5}
$$
说明其中共用一个上界的原因。用 $\widehat u_i,\widehat v_i$ 表示各行的单位方向。零向量可补选正交方向。将正本征方程第 $i$ 行与 $\widehat u_i$ 配对，将负本征方程第 $i$ 行与 $-z'\widehat v_i$ 配对。第 $j$ 项是 $W_{ij}$ 与
$$
 r_j\widehat u_j\widehat u_i^* - z's_j\widehat v_j\widehat v_i^*
$$
的迹配对。两端各有一对正交向量，故该矩阵的算符范数是两系数的较大者。与 $\|W_{ij}\|_1\le\sqrt{d_i d_j}$ 合用即得 (5)。

若所有行均有 $r_i=s_i$，由 (4)、(5) 在任一非零行取 $z'=1$ 得 $\lambda+\mu\le1$，与 $F>1$ 矛盾。因此给最后两行编号 $a,b$ 后可设
$$
 r_a=R,\quad s_a=tR,\quad r_b=wY,\quad s_b=Y,\qquad
 R,Y>0,\quad 0\le t,w<1 .
$$
记其他各行的总平方和为 $g$，两列相同。由归一化和 (4)，
$$
\begin{gathered}
 z=Y^2,\quad K=\frac{1-w^2}{1-t^2},\quad R^2=K z,\quad
 g=1-(1+t^2 K) z,\\
 d_a=\alpha^2 K z,\quad d_b=\beta^2 z,\qquad
 \alpha=\sqrt{1-D+Dt^2},\qquad \beta=\sqrt{D+(1-D)w^2}.
\end{gathered}
$$
其他各行有 $d_i=r_i^2=s_i^2$。我们只需要在行 $a$ 用两次 (5)。分别取 $z'=1,w$，除以 $R$，由 $\lambda>L,\ \mu>M$ 得
$$
 L+M t<\alpha(g+\alpha K z+\beta z),\qquad
 L+M wt<\alpha(g+\alpha K z+w\beta z).
$$
这里的两个严格号都来自正本征值。因此即使 $w$ 或 $t$ 为零，仍然严格。

## 4. 最后两个不等式不能同时成立

记
$$
 E=1+t^2 K-\alpha K
   =w^2+(1-\alpha)K=\frac{\beta^2+\alpha w^2}{1+\alpha} .
$$
因为 $\beta\ge w,\ \alpha,\beta\le1$，有 $w\beta\le E\le\beta$。上两式及 (3) 成为
$$
\begin{aligned}
 L&<\alpha+\alpha(\beta-E)z-Mt,\\
 L&<\alpha-\alpha(E-w\beta)z-Mwt,\qquad
 \alpha^2 K z<L .
\end{aligned}\tag{6}
$$
第一个右端随 $z$ 非减，第二个非增。在 $z=Mt/(\alpha\beta)$ 时两者相等。因此
$$
 L<\alpha-Mt\,E/\beta\le\alpha-\frac{Mt\beta}{1+\alpha}.\tag{7}
$$

令 $s=\sqrt2\,t,\ A=\sqrt L,\ p_0=\sqrt{2\delta}$。于是
$$
 \alpha^2=L+\delta(s^2-1),\qquad
 (1+\alpha)(\alpha-L)=\delta(s^2-1+\alpha).
$$
由 (7) 和 $\beta\ge p_0$ 得
$$
 s^2-1+\alpha>\frac{A s\beta}{p_0}\ge A s .\tag{8}
$$
若 $s\le1$，则 $\alpha\le A$，左端减 $A s$ 至多为 $(s-1)(s+1-A)\le0$。故 $s>1$。

写 $h_0=s^2-1\in(0,1)$。另一方面，(6) 的第一式和最后一式给出
$$
 \alpha(L+Mt)<\alpha^2+L(\beta-E)/K .
$$
代入 $E=w^2+(1-\alpha)K$ 并约去 $\alpha L$，再乘 2，得到
$$
 p_0 A\alpha s<p_0^2 h_0+
 A^2(1-h_0)\frac{\beta-w^2}{1-w^2}
 =p_0^2 h_0+A^2(1-h_0)\frac{\beta+p_0^2}{1+\beta}. \tag{9}
$$
最后一式用了 $\beta^2=p_0^2+(1-p_0^2)w^2$。分式随 $\beta$ 递增，由 (8) 可用 $\beta\le p_0(h_0+\alpha)/(A s)$ 给右端作上界。于是 (9) 要求
$$
 (A\alpha s-p_0h_0)\big(A s+p_0(h_0+\alpha)\big)
 <A^2(1-h_0)(h_0+\alpha+p_0 A s).
$$
但左边减右边，展开并用 $\alpha^2=A^2+\delta h_0$，恰为
$$
 h_0\left[A^2(2\alpha-1+h_0)+p_0 A s\alpha-p_0^2(h_0+\alpha)\right].
$$
由于 $A^2s^2-\alpha^2=(1-p_0^2)h_0\ge0$，方括号内至少为
$$
 (1-p_0)\big(2(1+p_0)\alpha-A^2\big)
 +\left(1-\tfrac32p_0^2+\tfrac12p_0^3\right)h_0 >0 .
$$
这里 $0<p_0<1,\ \alpha>A$，且第二项系数在 $[0,1]$ 非负。矛盾。这完成 (1) 的证明。

## 5. 范围

整个结论对 $\min(m,n)=2$ 的情形也成立，该维数的一般谱问题已有[Johnston 的证明](https://arxiv.org/abs/1309.2006)。这里两个例外项分居平台两侧，所有其他本征值均等。尚不能把中间部分任意变化的 APPT 谱全都归约到此情形。

若其余谱值偏差一致充分小，在范数和最低谱值条件下可应用[两例外稳定性定理](two-outlier-stability.md)。
