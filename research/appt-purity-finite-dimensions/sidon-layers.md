# 用 Sidon 集选取投影秩，量化绝对可分最大纯度的逼近误差

本稿将[多层绝对可分构造](as-asymptotic.md)改成随维数增多的显式层数。原先通过固定层数再取极限得到首项，未给出收敛速度。这里对块正算符直接作有限分块，用 Sidon 集限制三角形数，再用矩阵的三次迹控制最大本征值。书面推导，未经独立同行评议或形式化核验，不主张优先权。

## 1. 结论

令 $m\le n,\ N=mn,\ \rho=n/m$，对两种优化分别令
$$
 V_{\mathcal C}=N^2(P_{\mathcal C}-1/N),\qquad
 \mathcal C=\mathrm{AS},\mathrm{APPT}.
$$
存在绝对常数 $C$，使充分大 $m$ 及全部 $m\le n\le4m$ 满足
$$
 8-C\left(\frac{\log\log m}{\log m}\right)^{1/4}
 \le V_{\rm AS}\le V_{\rm APPT}\le 8+O(1/m). \tag{1}
$$
若 $1\le\rho\le C_0<4$，则由[全局上界](linear-optimizer.md)第 7 节，
$$
 \frac{32-o(1)}{\log m}\le8-V_{\rm APPT}
 \le8-V_{\rm AS}\le C\left(\frac{\log\log m}{\log m}\right)^{1/4}. \tag{2}
$$
上下误差阶仍有距离。以下证明 (1) 左边。右边由[首项证明第 7 节](as-asymptotic.md)的有限估计，或 [长宽比稿](linear-optimizer.md) 式 (7) 及其下一式给出。

## 2. 无需完全无环的图估计

有限简单图的每条边有且只有一个标号 $j\in\{1,\ldots,J\}$，并假设每条边至多属于 $b$ 个三角形。给每个顶点质量 $p_i\ge0$，令 $s=\sum_i p_i$，
$$
 Q_j=\sum_{\{i,k\}\text{ 标号为 }j}p_i p_k .
$$
则
$$
 \frac1{\sqrt J}\sum_{j=1}^J\sqrt{Q_j}
 \le \frac s2\left(1+\frac{2b}{\sqrt J}\right). \tag{3}
$$

证明。对 $Q_j>0$，将该标号的边赋权 $A_{ik}=A_{ki}=\sqrt{p_i p_k/(JQ_j)}$，其余矩阵元为零。于是 $\mathrm{Tr}\,A^2\le2$，每个矩阵元至多 $1/\sqrt J$，并且
$$
 0\le\mathrm{Tr}\,A^3
 =6\sum_{\text{三角形}}\!A_{ik}A_{kl}A_{li}\le 2b/\sqrt J .
$$
这里三边权重之积不超过三边权重平方均值除以 $\sqrt J$。若最大本征值 $\lambda\ge1$，其余本征值的三次幂和至少为 $-(2-\lambda^2)^{3/2}\ge-1$。故 $\lambda\le1+2b/\sqrt J$。对坐标为 $\sqrt{p_i}$ 的向量应用 Rayleigh 商即得 (3)。

## 3. 标号与投影秩

记 $L=\log m,\ H=100\log L$。取奇素数 $J\asymp\sqrt{L/H}$，满足 $64HJ^2\le L/4$。例如由 Bertrand 定理，对充分大 $L$ 可在 $\sqrt{L/(256H)}$ 的一半与该数之间选取。对 $0\le j<J$，置
$$
 s_j=2Jj+(j^2\bmod J),\quad
 \delta_j=L/4+32H s_j,\quad
 r_j=\lfloor m^2 e^{-\delta_j}\rfloor .
$$
这里采用 [Erdős–Turán 的 Sidon 集构造，见 Cilleruelo 与 Lê 第 6 页](https://home.olemiss.edu/~leth/papers/Sarkozy_CRM.pdf#page=6)。其所需性质可直接验证。若两个非零有序差 $s_i-s_j=s_k-s_l$，余数的四项差绝对值小于 $2J$，故 $i-j=k-l$。再将平方差模 $J$，因该差非零可约去 $i-j$，得 $i+j\equiv k+l$，从而 $i=k,\ j=l$。因此不同的非零有序差 $\delta_i-\delta_j$ 之间至少相距 $32H$。

全部 $\delta_j\in[L/4,L/2]$，相应秩满足 $\lfloor m^{3/2}\rfloor\le r_j\le m^{7/4}$。添上一个秩一方向 $v$，并取任意秩 $r_j$ 的正交投影 $P_j$。投影既可嵌套也可不嵌套。

## 4. 同时估计各层

设 $W$ 块正且 $\mathrm{Tr}\,W=1$，令 $D=\mathrm{Tr}_A W$，在第二因子的本征基下把 $D$ 的本征值 $\lambda$ 按下列实数归组，
$$
 t=\max(0,\log(m\lambda)),\qquad i=\lfloor t/H\rfloor.
$$
零本征值可忽略，相应块全零。记组投影为 $E_i$（省略第一因子的单位阵），$p_i=\mathrm{Tr}(DE_i)$，带省略记号时此式指在第二因子上取迹。下面对每个 $j$ 单独估计 $|\mathrm{Tr}(P_j W)|/\sqrt{r_j}$。

若 $(i+k)H\le\delta_j-4H$，则
$r_j\|E_i D E_i\|_\infty\|E_k D E_k\|_\infty\le e^{-2H}$。由[矩形块引理](as-asymptotic.md)式 (6)，
$$
 \frac{|\mathrm{Tr}(P_j E_i W E_k)|}{\sqrt{r_j}}
 \le C_1\left((m/r_j)^{1/6}+e^{-H}\right)=O(L^{-100}).
$$
若 $(i+k)H\ge\delta_j+4H$，用同稿式 (4) 中的迹范数界。第 $i$ 组平方根本征值的和至多 $2\sqrt{m e^{-iH}}$。当 $i>0$ 按组内每项大小下界和总迹计算，当 $i=0$ 用 $n\le4m$ 及 Cauchy–Schwarz。因此该块贡献为 $O(e^{-2H})$。所有远离带的有序块数为 $O(L^2)$，合计贡献为 $O(L^{-98})$。

在 $|(i+k)H-\delta_j|<4H$ 的带内，先处理 $|i-k|\le10$ 的块。两个下标都在 $|2iH-\delta_j|<15H$ 的范围内。令 $a_j$ 为此范围内的总质量，因标号间隔，$\sum a_j\le1$。由同稿式 (4) 的分块 Hilbert–Schmidt 范数界，所有这些块拼成的矩阵平方范数至多 $a_j^2$，所以归一化贡献至多 $a_j$。

其余带内块构成第 2 节所需的图。连接 $i<k$，若 $k-i>10$ 且 $|(i+k)H-\delta_j|<4H$，将这条边的标号定为 $j$。标号唯一。每条边至多有 9 个共同邻点。事实上若 $l$ 同时与 $i,k$ 相邻，标号分别为 $u,v$，则
$$
 |(i-k)H-(\delta_u-\delta_v)|<8H.
$$
由于 $|i-k|>10$，有 $u\ne v$，而差的分离性保证至多有一对 $(u,v)$。固定 $u$ 后 $l$ 的允许区间长度为 8，因而至多有 9 种可能。

每个固定标号的边都从 $iH<\delta_j/2$ 的一侧连到 $kH>\delta_j/2$ 的一侧。相应的单向块的平方 Hilbert–Schmidt 范数和至多为 $Q_j$。秩 $r_j$ 投影在这两侧之间的非对角块的平方 Hilbert–Schmidt 范数至多为 $r_j/4$，因为它乘其伴随为 $P_{11}-P_{11}^2$，秩至多 $r_j$，算符范数至多 $1/4$。故连同反向块，归一化配对绝对值至多 $\sqrt{Q_j}$。

只用 $iH\le L/2+4H$ 的顶点，它们的总质量记为 $s$。设 $\mu=\max(0,-\lambda_{\min}(W))$，由[边际单项估计](as-asymptotic.md)式 (5)，
$$
 2\mu\le (1-s)+2e^{L/2+5H}/m .
$$
因为纳入的各个本征值都至多为 $e^{L/2+5H}/m$。将各层相加，应用 (3) 得
$$
 2\mu+\frac2{\sqrt J}\sum_{j=0}^{J-1}
 \frac{|\mathrm{Tr}(P_jW)|}{\sqrt{r_j}}
 \le 1+\frac{20}{\sqrt J}+o(1/\sqrt J) . \tag{4}
$$
这里 $2\sqrt J\,O(L^{-98})$ 和 $2e^{L/2+5H}/m$ 都是 $o(1/\sqrt J)$。估计对每个迹一块正算符和任意这些投影同时成立。

## 5. 可分态及其纯度

取 $c=(1+21/\sqrt J)^{-1}$，令
$$
 X=2c\,vv^*+\sum_{j=0}^{J-1}\frac{2c}{\sqrt{Jr_j}}P_j .
$$
由 (4) 和可分锥对偶性，充分大 $m$ 时 $I+X$ 绝对可分。每个系数均非负，投影的两两迹配对非负，故 $\mathrm{Tr}\,X^2\ge 8c^2$。而 $T=\mathrm{Tr}\,X\le2+2\sqrt J\,m^{7/8}$。于是
$$
 N^2\left(\frac{\mathrm{Tr}(I+X)^2}{(N+T)^2}-\frac1N\right)
 =\frac{\mathrm{Tr}\,X^2-T^2/N}{(1+T/N)^2}
 \ge8-O(1/\sqrt J),
$$
其中分子的记号 $\mathrm{Tr}(I+X)^2$ 表示矩阵平方后取迹。由 $J$ 的选择即得 (1)。

这里的收敛率来自一个具体的投影族和对所有块正算符成立的矩形估计。没有把固定层数时的极限论证直接套到增长的层数上。
