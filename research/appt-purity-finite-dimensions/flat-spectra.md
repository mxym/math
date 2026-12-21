# 接近平坦谱时 APPT 到绝对可分的距离

这是对[块正算符的有限秩逼近](gaussian-witness.md)的进一步应用。下文去掉了对扰动平方和的一致有界假设。书面证明稿，未经独立评审或形式化认证，不作优先权主张。

## 1. 定理

在 $\mathbb C^m\otimes\mathbb C^n$ 上取 $2\le m\le n,\ N=mn$。正算符若在所有全局酉共轭后均为 PPT，称为 APPT，若在所有全局酉共轭后均可分，称为 AS。以下均允许迹尚未归一化。记 $\Gamma$ 为第一因子的部分转置。

**定理 1**　存在与两个维数均无关的非减函数 $\omega(t)$，$\lim_{t\downarrow0}\omega(t)=0$，使对任意迹为 1 的 APPT 态 $\rho$，
$$
 t=\|N\rho-I\|_\infty\quad\Longrightarrow\quad
 N\rho+\omega(t)I\ \text{为 AS}. \tag{1}
$$
等价地，足以混入比例 $\omega(t)/(1+\omega(t))$ 的完全混合态。这里 $\|\cdot\|_\infty$ 为算符范数。即使 $n/m$ 任意大，也不需要假定 Hilbert–Schmidt 范数 $\|N\rho-I\|_2$ 有界。

**推论**　若一列 APPT 态的 $t\to0$，且存在与序列指标无关的 $\gamma>0$，使对每个全局酉 $U$ 都有
$$
 (UN\rho U^*)^\Gamma\succeq\gamma I,
$$
则从某一项起，每个 $\rho$ 本身都是 AS。特别地，若存在越来越平坦的 APPT 非 AS 态，最坏酉共轭下部分转置的最小本征值在上述尺度上必须趋于零。

**证明推论。** 可取 $\gamma\le1$。将 $N\rho$ 换成 $(N\rho-\gamma I/2)/(1-\gamma/2)$。在 $t$ 充分小时它正定，迹为 $N$，所有酉共轭后仍为 PPT，且算符范数偏差趋零。用 (1)，再乘回 $1-\gamma/2$。当所需单位阵系数小于 $\gamma/2$ 时，补足即得原态的 AS 性质。若上述最小本征值未趋零，在具有固定正下界的子列上应用刚才的结论即可。

## 2. 只在谱的两端保留偏差

取 $R=m(m-1)/2,\ J=m(m+1)/2$。对非零 APPT 正算符，降序谱第 $N-J+1$ 项为正，因为 Schmidt 向量 $(1,1)$ 的反序配对给出最大项至多为最小三项之和。用该项作单位，记缩放后的算符为 $Z$，谱为 $\lambda$，$d=\|Z-I\|_\infty$。则 $0\le\lambda_N\le\lambda_1\le3$。由全一 Schmidt 向量的检验，
$$
 R\lambda_R\le\sum_{i=1}^R\lambda_i\le
 \sum_{i=N-J+1}^N\lambda_i\le J .
$$

**引理 1**　令 $c_m=2/(m-1)$。在 $Z$ 的本征基中，把 $\lambda_i-1$ 截到 $[0,c_m]$ 得算符 $C$，写
$$
 Z=I+C+Y,\qquad 0\preceq C\preceq c_m I.
$$
则 $I+C$ 为 AS，且
$$
 \|C\|_\infty,\|Y\|_\infty\le d,\qquad
 \|Y\|_2^2\le 8(1+m/R)\le24. \tag{2}
$$

**证明。** $I+C$ 的结论来自[联合负谱界定理 2](joint-bound.md)。令 $\Delta_i=\lambda_i-\lambda_{N+1-i}$，$1\le i\le R$。把这些数任意放到 $m$ 阶实对称零对角矩阵 $M$ 的上三角位置，总有 $\|M\|_\infty\le 2$。事实上取非负单位 Schmidt 向量 $x$，将各对谱值按边放入相应的负、正特征方向，另将最小的 $m$ 个未用谱值放入对角方向。后者全不超过 1。故 $x^TMx/2\le1$。矩阵逐项非负即给出范数界。

这里使用[平方和估计第 7 节](as-asymptotic.md)中两种排列，直接作用于 $\Delta_i$。把最大的 $m-1$ 项放在第一行，用第一坐标向量得 $\sum_{i<m}\Delta_i^2\le4$。再把上三角逐行降序填满，取常数单位向量 $e$。若第 $j$ 行上三角最小值为 $v_j$，该顶点的加权度至少为 $(m-1)v_j$，下一行上三角的平方和至多为 $(m-j-1)v_j^2\le(m-1)^2v_j^2/m$。求和得 $\sum_{i=m}^R\Delta_i^2\le\|Me\|^2\le4$。

每个配对中的两项跨过 1，截断后其两项剩余偏差绝对值之和至多为 $\Delta_i$。其余位置因 $\lambda_R\le J/R=1+c_m$ 不会向上超出，向下超出的至多 $J-R=m$ 项，每项绝对值至多为 $\Delta_R$。使用 $R\Delta_R^2\le8$ 得 (2)。证毕。

## 3. 选取一个局部子空间

对迹为 1 的任意块正算符 $W$，下面同时利用一个局部支撑和一个小平方误差。$\|\cdot\|_1$ 表示迹范数。

**引理 2**　任取 $0<\epsilon<1$，存在只依赖于 $\epsilon$ 的整数 $M_\epsilon,r$，使得可取 $1\le L\le M_\epsilon$、第二因子上的投影 $P$ 及分解
$$
 Q=I_m\otimes P,\quad 1\le\mathrm{rank}\,P\le mL,\qquad
 W=D_0+F+G,\quad D_0=QD_0Q ,
$$
$$
 \|F\|_1\le2\sqrt r,\qquad
 \|G\|_2\le (1+\sqrt 2)\epsilon/\sqrt L. \tag{3}
$$

**证明。** 取 $h=\lceil 2/\epsilon^2\rceil,\ M_\epsilon=2^h,\ \theta=\epsilon/\sqrt{M_\epsilon}$。由[有限秩逼近定理 2](gaussian-witness.md)写 $W=A+B^\Gamma+F+E$，其中 $A,B$ 正半定，迹之和至多为 1，$\|E\|_2\le\theta$，$\|F\|_2\le2$ 且秩至多为 $r=r_\theta$。这已给出 $F$ 的迹范数界。

将 $A,B$ 的本征值一起降序排为 $\alpha_i$，末尾补零。利用 $i\alpha_i\le1$，得
$$
 \sum_{j=0}^{h} 2^j\sum_{i>2^j}\alpha_i^2
 \le 2\sum_i i\alpha_i^2\le2 .
$$
故存在 $L=2^j$，使 $\sum_{i>L}\alpha_i^2\le\epsilon^2/L$。仅在 $A,B$ 中保留这份合并列表前 $L$ 项，得 $A_0,B_0$。取 $D_0=A_0+B_0^\Gamma$。因部分转置保持 Hilbert–Schmidt 范数，两份被删部分连同 $E$ 的和满足 (3) 的 $G$ 界。令 $P$ 的像为这至多 $L$ 个本征向量全部第二因子 Schmidt 向量的线性张成，若为空补一个单位向量。每个本征向量至多用 $m$ 个方向，且第一因子的转置保持这种局部支撑，故结论成立。证毕。

## 4. 局部用 PPT，补空间用可分性

固定一个 $Z$ 的酉共轭，仍记作 $Z$。用引理 1、2 的分解。写 $\bar Q=I-Q$，将 $QZQ$ 视为 $Q$ 的像上的矩阵。它是 PPT，因为 $Q$ 只压缩第二因子。且
$$
 \|Q(Z-I)Q\|_\infty\le d,\qquad
 \|Q(Z-I)Q\|_2\le\sqrt{24}+c_m m\sqrt L
 \le H_\epsilon:=\sqrt{24}+4\sqrt{M_\epsilon}.
$$
$QWQ$ 和 $\bar QW\bar Q$ 在相应张量积子空间上均块正，迹非负且迹之和为 1。由[一般 PPT 白噪声界定理 3](gaussian-witness.md)取精度 $\epsilon/H_\epsilon$，得
$$
 \mathrm{Tr}(WQZQ)\ge-\epsilon-2\sqrt{r_{\epsilon/H_\epsilon}}\,d. \tag{4}
$$
另一方面，$I+C$ 可分，局部压缩保持可分，故
$\mathrm{Tr}(W\bar Q(I+C)\bar Q)\ge0$。

尚未计算的部分为
$$
 U=Y-QYQ+QC\bar Q+\bar QCQ .
$$
有 $QUQ=0$，所以 $\mathrm{Tr}(WU)=\mathrm{Tr}((F+G)U)$。由 (2) 以及 $\mathrm{rank}\,Q\le m^2L$，
$$
 \|U\|_\infty\le4d,\qquad
 \|U\|_2\le\sqrt{24}+\sqrt{2}c_m m\sqrt L\le\sqrt{24}+4\sqrt{2L}.
$$
其中 $Y-QYQ$ 删去一块矩阵元，不增加平方范数。由 (3) 和 (4)，
$$
 \mathrm{Tr}(WZ)\ge
 -\big[1+(1+\sqrt2)(\sqrt{24}+4\sqrt2)\big]\epsilon
 -\left(2\sqrt{r_{\epsilon/H_\epsilon}}+8\sqrt{r_\theta}\right)d . \tag{5}
$$
选取 $L$ 时同时控制了 $G$ 的误差与 $Q$ 的维数，故上界中不再有 $\sqrt{n/m}$ 因子。对一切迹为 1 的块正 $W$ 使用 (5)，可分锥对偶性给出对所有酉共轭都适用的加噪上界。

回到 $N\rho$ 的尺度。若 $t<1/2$，缩放单位在 $[1-t,1+t]$ 内，故 $d\le2t/(1-t)$。对固定 $\epsilon$ 先令 $t\to0$，再令 $\epsilon\to0$，所需加噪系数一致趋零。严格地，可定义 $\omega(t)$ 为所有满足偏差至多 $t$ 的 APPT 态所需最小系数的上确界。这个量也在大 $t$ 时有限，因为 (5) 可固定 $\epsilon=1/2$，总有 $d\le2$，而缩放单位至多为 $1+t$。AS 锥闭保证在最小系数处取到。定理 1 得证。

## 5. 限制

当 $m\to\infty$ 且 $n/m\to\infty$ 时，取秩约 $N/2$ 的投影 $P$，把 $I+2P/(m-1)$ 归一化成态。此时 $t=O(1/m)$，但 $\|N\rho-I\|_2$ 与 $\sqrt{n/m}$ 同阶。这个例子本身已由联合负谱界给出 AS，说明 (1) 所允许的范数范围确实扩大。证明中的秩界很大，(5) 未给出适于小维数的数值精度。以上结果也没有令边界 APPT 谱所需的加噪系数恒等于零，因而仍未解决[一般谱可分性问题](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)。
