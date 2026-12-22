# A uniform margin for signed spectral perturbations

**Yongxian Zhang** · AI-assisted research draft. This strengthens the explicit constants in the [signed perturbation argument](signed-perturbations.md) and the [positive perturbation neighborhood](positive-neighborhood.md). The argument uses the [purity stability theorem](uniform-purity.md) and a variance estimate on the Schmidt coefficients.

Work in any finite complex bipartite dimensions at least two. Write $X=A-B$ with $A,B\succeq0$, $AB=0$ and let $a_i,b_i$ be the respective eigenvalues in decreasing order. For $0\le\theta\le1$ put $\omega=1-\theta$ and
$$
 F_\theta(X)=\sum_i\frac{a_i^2}{1+\theta+\theta a_i}
                 +\frac{\sum_i b_i^2}{\omega}.
$$
At $\omega=0$ the value is finite only for $B=0$ and then the second term vanishes.

**Theorem 1.** If $I+X$ is APPT and $F_\theta(X)\le1.0001$ for some $\theta\in[0,1]$, then $I+X$ is absolutely separable.

**Theorem 2.** If $0.004\le\theta\le1$, $F_\theta(X)\le1+10^{-9}$, $E=E^*$ and $\|E\|_{\rm F}\le10^{-9}$, then PPT of $I+X+E$ implies separability in the given orientation. The perturbation $E$ need not commute with $X$.

For instance at $\theta=1$ the positive perturbation statistic is $\mathrm{Tr}[A^2(2I+A)^{-1}]$. For a projection $P$ of rank $r(r-1)/2$, the perturbation $2P/(r-1)$ gives value one. Consequently every PPT operator within Frobenius distance $10^{-9}$ of $I+2P/(r-1)$ is separable. All constants are sufficient bounds. The [earlier argument](signed-perturbations.md#6-常数-1-的一个极限例子) gives a limiting obstruction to a margin above one without a PPT hypothesis.

## 1. A comparison with perturbed marginals

For a Hermitian operator $S$ with positive semidefinite marginals $H_S,K_S$ write $D_S=\sqrt{H_S}\otimes\sqrt{K_S}$. Use the [marginal inequalities](en/triangular.md#1-local-marginals) and fix a trace-one block-positive $W$. We need the following upper bound for any $R\succeq0$,
$$
 \mathrm{Tr}\,W(D_R-D_W)
 \le\tfrac12\mathrm{Tr}(H_R-H_W)_++\tfrac12\mathrm{Tr}(K_R-K_W)_+. \tag{1}
$$
Indeed $(H,K)\mapsto\mathrm{Tr}\,W(\sqrt H\otimes\sqrt K)$ is jointly concave by [Hiai, Theorem 2.1](https://arxiv.org/pdf/1507.00853#page=3), as also proved in [the marginal note](marginal-roots.md#3-正映射的平方根迹凹性). At a positive definite pair $(H_W,K_W)$ the first partial derivative is represented by the solution $P$ of
$$
 P\sqrt{H_W}+\sqrt{H_W}P=\Phi_W^*(\sqrt{K_W}),
 \qquad\mathrm{Tr}[\Phi_W(S)T]=\mathrm{Tr}[W(S\otimes T)].
$$
This follows by differentiating the square and using self-adjointness of the resulting linear map. The right side lies between zero and $\Phi_W^*(I)=H_W$. The inverse of $L\mapsto L\sqrt{H_W}+\sqrt{H_W}L$ preserves order by integration of $e^{-t\sqrt{H_W}}L e^{-t\sqrt{H_W}}$ over $t\ge0$. Thus $0\preceq P\preceq\sqrt{H_W}/2\preceq I/2$. The other derivative obeys the same bound. Apply the tangent inequality. Singular marginals follow by replacing $W$ throughout with a normalized mixture with the identity and passing to the limit.

## 2. Keeping the terms with the wrong sign

For a fixed spectrum of $X$, let
$$
 T_*=\max_{W,U}-\mathrm{Tr}(WUXU^*)
$$
over trace-one block-positive $W$ and unitaries $U$. Compactness follows from $\|W\|_{\rm F}\le1$. Write $X'=A'-B'$ for the rearrangement of $X$ opposite to $W$ in a common eigenbasis, and $T=-\mathrm{Tr}(WX')$. At a maximizing pair $T=T_*$. Denote the magnitudes of the negative eigenvalues by $\mu_i$ and the positive eigenvalues by $\lambda_i$, separately in decreasing order and padded with zeros. Define
$$
 R_g=(-WX')_+,\qquad R_b=(-WX')_-,\qquad \tau=\mathrm{Tr}\,R_b,\quad
 z=\mathrm{Tr}\,W^2,\qquad v=\sum_i\mu_i^2,\qquad s=\sum_i a_i\mu_i^2 .
$$
Here $R_g,R_b$ are positive semidefinite and
$$
 R_g=W_- A'+W_+ B',\qquad
 \mathrm{Tr}\,R_g=\sum_i(a_i\mu_i+b_i\lambda_i)=T+\tau.
$$
The first equality uses $AB=0$ and the ordering. In particular it is the actual pairing $T$, including any mismatched signs, which is maximized.

Suppose the two marginal differences from $W$ to $R_g$ have positive parts of trace at most $e+\tau$. Then
$$
 2v+s\le\sqrt z+e+\tau . \tag{2}
$$
Indeed $R_0=W_-A'$ has marginals dominated by those of $R_g$, so $D_{R_g}-D_{R_0}$ is separable by monotonicity of the square root and the tensor product difference. Also $R_0+D_{R_0}$ is separable by the marginal inequalities. Hence $s=-\mathrm{Tr}(W R_0)\le\mathrm{Tr}(W D_{R_g})$. Combine with $W+D_W\succeq0$ to obtain
$$
 2v+s\le\mathrm{Tr}(D_W|W|)+\mathrm{Tr}\,W(D_{R_g}-D_W).
$$
Equation (1) proves (2).

Let $c_i=1+\theta+\theta a_i$ and set
$$
 \begin{aligned}
 D&=\sum_i c_i(\mu_i-a_i/c_i)^2+\omega\sum_i(\lambda_i-b_i/\omega)^2,\\
 H_*&=\sum_i c_i\mu_i^2+\omega\sum_i\lambda_i^2=\omega z+\theta(2v+s).
 \end{aligned}
$$
Omit terms with denominator $\omega$ if $\omega=0$. For $F_\theta(X)\le1+\eta$, (2) yields
$$
 \begin{aligned}
 H_*&\le\sqrt z+\theta(e+\tau),\\
 D+1-\sqrt z+(2-\theta)\tau+2(T-1)&\le\eta+\theta e . \tag{3}
 \end{aligned}
$$
In fact $D=H_*-2(T+\tau)+F_\theta(X)$. This completion of squares includes weights beyond the numbers of strictly positive and strictly negative eigenvalues.

If $T=T_*\ge1$, local variation of $W$ gives identical marginals for $T W$ and $-WX'=R_g-R_b$. To see it, for a local Hermitian $L$ put $Y=(I+t L)W(I+t L)$. Differentiate $\mathrm{Tr}[Y(TI+X')]\ge0$ at its minimum at zero, using commutativity. Thus we may take $e=T-1$. By (3) this proves $T_*\le1+\eta$ for every $X$ with $F_\theta(X)\le1+\eta$.

For Theorem 1 suppose AS fails. We take a maximizing pair with $T=T_*>1$, $\eta=0.0001$, and work in the orientation $X=X'$, which is PPT by APPT. If $\theta<0.004$, each $a_i\le1.01$ since $a^2/(1+\theta+\theta a)$ increases for $a>0$. This gives $\|X\|_{\rm F}^2\le(1+0.004\cdot2.01)1.0001<1.01$ and [the purity theorem](uniform-purity.md) applies. Hence we may suppose $\theta\ge0.004$.

For Theorem 2 set $\eta=10^{-9}$. If separability fails, choose a separating trace-one block-positive $W$ in the **given** orientation. Then
$$
 1-\eta<-\mathrm{Tr}(WX)\le T\le T_*\le1+\eta .
$$
In both theorems $a_i\le2.01$, $c_i\le4.01$ and $\|X\|_{\rm F}\le2.01$, directly from $F_\theta(X)\le1.0001$. With the same local $Y$ as above and $\|L\|_\infty\le1$, nonnegativity of $\mathrm{Tr}[Y((1+\eta)I+X')]$ for all real $t$ gives
$$
 \big|\mathrm{Tr}\,L[(1+\eta)W+WX']\big|
 \le\sqrt{2\eta(1+\eta+2.01)} .
$$
Indeed the constant coefficient is at most $2\eta$ and the quadratic coefficient is at most $1+\eta+2.01$ by $\mathrm{Tr}(WL^2)\le1$ and $\|LWL\|_{\rm F}\le1$. Taking the supremum over local $L$ bounds the trace norm of either marginal difference. Thus $e=\eta+\sqrt{2\eta(1+\eta+2.01)}$ suffices in (2)–(3).

Consequently in both cases,
$$
 D\le0.0001,\quad d:=1-z\le0.0002,\quad
 1-0.000101\le H_*\le1.0002 . \tag{4}
$$
For clarity, in Theorem 1 use $e=T-1$ in (3) to get $D+1-\sqrt z+\tau+(T-1)\le\eta$. In Theorem 2 use $3\eta+e<0.00008$ there. The lower bound on $H_*$ follows from the exact square completion. Since $H_*\le1-\theta+4.01\,\theta v$ and $\theta\ge0.004$, we have $v\ge0.243$.

## 3. A pure direction and the scalar loss

For $0\le u\le1/2$ put $g(u)=(1+\theta)u/(1-\theta u)$ and define
$$
 f(W)=g(W_-)-\omega W_+ .
$$
The negative magnitudes are at most $1/2$ by [the triangular bound for one term](en/triangular.md). The scalar function defining $f$ decreases and is Lipschitz with constant eight throughout the spectral interval $[-1/2,1]$. Thus
$$
 \|f(W)-f(M)\|_{\rm F}\le8\|W-M\|_{\rm F}
$$
for Hermitian matrices with spectra there. Indeed expand both squared norms in the two eigenbases using the squared moduli of the overlaps. Also $\|f(W)\|_{\rm F}\le4$ since $g(u)\le4u$.

We have the exact identity $a_i-g(\mu_i)=c_i(a_i/c_i-\mu_i)/(1-\theta\mu_i)$. The two signs of $X'$ have disjoint supports, and those of $f(W)$ do too. If they have opposite signs on a slot, the squared error on that slot is larger than the sum of the two separate squared errors. We include this loss explicitly. The sum of the products of the opposite magnitudes is at most $4\tau$, since $g(\mu)\le4\mu$ and $\omega\le1$. Hence
$$
 \|X'-f(W)\|_{\rm F}^2\le16.04 D+8\tau .
$$
By (3), $D+\tau\le0.0001$. In the given orientation we also have
$$
 \|X-f(W)\|_{\rm F}^2
 \le\|X'-f(W)\|_{\rm F}^2+16[T+\mathrm{Tr}(WX)] .
$$
Indeed the difference of squares is $2\mathrm{Tr}[(X'-X)f(W)]$ and $8W+f(W)$ is an increasing spectral function of $W$, so it pairs least with $X'$. The bracket is zero in Theorem 1 and below $2\cdot10^{-9}$ in Theorem 2. It follows that
$$
 \|X-f(W)\|_{\rm F}\le0.0401 . \tag{5}
$$

There is a smaller bound on the scalar loss,
$$
 1+\mathrm{Tr}[W f(W)]\le1-T-\tau+2\sqrt{H_*D}\le0.02001 . \tag{6}
$$
Indeed subtract $\sum_i(\mu_i g(\mu_i)+\omega\lambda_i^2)$ from $T+\tau$ and apply Cauchy–Schwarz to the errors in $D$. The squared norm of their coefficient vector is
$\sum_i c_i\mu_i^2/(1-\theta\mu_i)^2+\omega\sum_i\lambda_i^2\le4H_*$.

By (4), the largest product expectation of $W$ has square at most $1-v\le0.757$. Apply [Theorem 2 of the purity proof](uniform-purity.md#1-a-stability-statement-and-its-consequences). The approximation with error $3.2d$ cannot be a pure projector, since $\|W_-\|_{\rm F}=\sqrt v$ is the distance to the positive semidefinite cone. Hence a pure partial transpose achieves this bound. Choosing the top eigenvector of $W^\Gamma$ minimizes the error among such approximants. Write
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\quad M=Q^\Gamma,\quad
 Y\psi=0,\quad t=1-\lambda,\quad y=\|Y\|_{\rm F} .
$$
Thus $t\le3.2d\le0.00064$ and $\|M_-\|_{\rm F}\ge\sqrt{0.243}-0.00064$. Write $h_i$ for the positive squared Schmidt coefficients of $\psi$ and $h=\max_i h_i$. Since $2\|M_-\|_{\rm F}^2=1-\sum_i h_i^2$, we have $h<0.72$. The [hyperplane bound](hyperplane-sharp.md) gives $y\le(17/4)t$. Hence
$$
 d=2t-t^2-y^2\ge t[2-(305/16)t],\qquad
 t\le0.51d,\qquad \|W-M\|_{\rm F}\le2.24d .
$$
By (5)–(6), taking $E=0$ in Theorem 1,
$$
 \|X+E-f(M)\|_{\rm F}\le0.044,\qquad
 \delta:=1+\mathrm{Tr}[M f(M)]\le0.026 . \tag{7}
$$
In the second inequality the change is at most $(4+8)\|W-M\|_{\rm F}$.

## 4. A variance estimate in Schmidt coordinates

In the relevant Schmidt bases write $s_i=\sqrt{h_i}$ and $\psi=\sum_i s_i|ii\rangle$. We use the corresponding conjugate basis on the transposed factor as needed. For real vectors in the space of square summable sequences define
$$
 l_i=(1,\sqrt{\beta_1}s_i,\sqrt{\beta_2}s_i^2,\ldots),\qquad
 \beta_k=\tfrac12(1+\theta)\theta^{k-1}\quad(k\ge1).
$$
They have Gram matrix
$$
 \alpha_{ij}=\langle l_i,l_j\rangle
 =\frac{1+\omega s_i s_j/2}{1-\theta s_i s_j}.
$$
All series converge since $h<0.72$. Put $c=\sum_i h_i\alpha_{ii}$ and let
$$
 K=\sum_i h_i\|l_i\|^2-\left\|\sum_i h_i l_i\right\|^2
   =\sum_{i<j}h_i h_j\|l_i-l_j\|^2 .
$$
On the negative eigenvector of $M$ for the pair $i,j$ the eigenvalue of $f(M)+\omega M$ is $g(s_i s_j)-\omega s_i s_j=2\theta s_i s_j\alpha_{ij}$. On all other nonnegative slots the value is zero. Thus
$$
 \begin{aligned}
 \delta&=\theta\left[1-\sum_{i\ne j} h_i h_j\alpha_{ij}\right]\\
 &=\theta\left[K+\frac{\omega}2\sum_i\frac{h_i^2(1+h_i)}{1-\theta h_i}\right]
 \ge\theta K . \tag{8}
 \end{aligned}
$$
Define $q_i=h_i\alpha_{ii}$ and $q_{\max}=\max_i q_i$. The identity uses $\|\sum_i h_i l_i\|^2=c-K$ and the diagonal formula for $\alpha_{ii}$.

We prove
$$
 \mathrm{Tr}[Y^\Gamma f(M)]\ge
 -y\left(\delta+\sqrt{2\delta q_{\max}}\right). \tag{9}
$$
Let $s=(s_i)$, $P=I-ss^*$ in the subspace spanned by $|ii\rangle$, and $D_0=\mathrm{diag}(h_i\alpha_{ii})$. In the partial transpose of $(f(M)+\omega M)/\theta$, the weight at $|ij\rangle$ for $i\ne j$ is $s_i s_j\alpha_{ij}$. Its matrix on the diagonal subspace is
$$
 D_0-L,\qquad L_{ij}=s_i s_j\alpha_{ij}.
$$
This follows by transposing the off-diagonal terms of the antisymmetric projectors. Since $YQ=0$, replace $L$ by $PLP$ in the pairing. The latter is positive semidefinite with trace $K$, giving a cost at most $K y$.

Likewise replace $D_0$ by $P D_0 P$. Let $d_i'$ denote its diagonal entries and set $m_q=\sum_j h_j q_j$. Since $\alpha_{ii}-1\le q_i$,
$$
 d_i'/h_i=1+(\alpha_{ii}-1)-2q_i+m_q\le1-q_i+m_q . \tag{10}
$$
Decompose $P D_0 P$ as a sum of rank-one terms with vectors perpendicular to $s$. For each term with vector $v$, add weight $|v_i v_j|$ at each $|ij\rangle,\ i\ne j$, and use the [phase average](en/triangular.md#1-local-marginals). This gives a separable sum of product projectors orthogonal to $\psi$. Indeed their projection onto the diagonal subspace is exactly the vector with coefficients $v_i$. All these products pair nonnegatively with $Y$ since $W^\Gamma$ is block positive and $Y=W^\Gamma-\lambda Q$. The total weight used at $|ij\rangle$ is at most $\sqrt{d_i'd_j'}$ by Cauchy–Schwarz.

Since $\alpha_{ij}\ge1$, by (10) and arithmetic-geometric mean the additional weight beyond the available $s_i s_j\alpha_{ij}$ is at most
$$
 s_i s_j \left(m_q-(q_i+q_j)/2\right)_+ .
$$
Any unused weight is nonnegative on $Y$. Summing the squares of the excesses over $i\ne j$ and extending the sum of the untruncated squares to all ordered pairs gives at most $\tfrac12\mathrm{Var}_h(q)$, where the variance uses probabilities $h_i$. The paired cost is at most $y\sqrt{\mathrm{Var}_h(q)/2}$.

To bound this variance, write $q_i=\|s_i l_i\|^2$. In the squared distance $\|s_i l_i-s_j l_j\|^2$, the coefficients of $(s_i^k-s_j^k)^2$ are one for $k=1$ and $\beta_{k-1}$ for $k\ge2$. After multiplication by $\theta$ they are bounded by $\beta_k$. Consequently
$$
 \begin{aligned}
 \theta\,\mathrm{Var}_h(q)
 &=\theta\sum_{i<j}h_i h_j(q_i-q_j)^2\\
 &\le4q_{\max}\sum_{i<j}h_i h_j\|l_i-l_j\|^2=4q_{\max} K .
 \end{aligned}
$$
Combining the two costs, using $\mathrm{Tr}(Y^\Gamma M)=0$ and $\theta K\le\delta$, proves (9).

## 5. Final comparison

The following bounds suffice.

| Range | Upper bound on $q_{\max}$ | Upper bound on $y/t$ for $t>0$ |
|---|---:|---:|
| $h\le0.3$ | $3/7$ | $4.25$ |
| $0.3\le h\le0.5$ | $1$ | $3.2$ |
| $0.5\le h\le0.6$ | $1.5$ | $2.6$ |
| $0.6\le h\le0.72$ | $1.5$ | $2.6$ |

For the first three rows use $q_{\max}\le h/(1-h)$. In the last row we must have $\theta<1/2$. To prove this, the off-diagonal $\alpha_{ij}$ increase with $\theta$, so by (8) we have $\delta\ge\theta K_1$ where $K_1$ is the variance $K$ at $\theta=1$. Take $h_1=h$. Keeping only pairs $(1,j)$ and using $h_j\le1-h$ there gives
$$
 K_1\ge h(1-h)\sum_{k\ge1}(h^{k/2}-(1-h)^{k/2})^2
 =1-\frac{2h(1-h)}{1-\sqrt{h(1-h)}}>0.052 .
$$
The last bound uses $h(1-h)\le0.24$. Thus (7) implies $\theta<1/2$, whence $q_{\max}\le0.72(1+0.72/4)/(1-0.72/2)<1.5$.

The first $y/t$ bound follows directly from the hyperplane estimate. For the others use its [quadratic coefficient table](hyperplane-sharp.md#3-comparing-the-quadratic-coefficients) with $x=\sqrt{(1-h)/h}$. On $1\le x\le1.53$ all ratios except the three mixed terms containing $g$ in that table are at most $3.5$ and the three exceptions are at most $16.5$, using monotonicity of $M(x)$ there. Since their combined fraction of $t^2$ is at most one half, we have $y^2\le10 t^2$. On $0.5\le x\le1$ the corresponding bounds are $4.125$ and $9$, giving $y^2\le6.5625 t^2$. These imply the entries above.

Let $Z=I+X+E$ in the orientation of the relevant theorem. By (7) and (9), and by $Z^\Gamma\succeq0$,
$$
 \begin{aligned}
 \mathrm{Tr}(WZ)
 &=\lambda\mathrm{Tr}(Q Z^\Gamma)+t+\mathrm{Tr}[Y^\Gamma(X+E)]\\
 &\ge t-y\left(0.044+0.026+\sqrt{0.052\,q_{\max}}\right)\ge0 .
 \end{aligned}
$$
In every row the factor in parentheses times the bound on $y/t$ is strictly below one. If $t=0$ we already have $y=0$. The resulting contradiction proves both theorems.
