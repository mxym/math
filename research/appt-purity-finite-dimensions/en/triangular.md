# Triangular multiplicities and the negative spectrum of a block-positive operator

English proof guide to [the marginal argument](../marginal-roots.md) and [the spectral bounds](../triangular.md). All spaces are finite-dimensional over $\mathbb C$.

## The statement

Write $d=\min(m,n)$. Suppose $P$ is an orthogonal projection on $\mathbb C^m\otimes\mathbb C^n$ of rank $k=\binom r2$ for $2\le r\le d$. For $b\ge0$,
$$
 I+bP\text{ is APPT}\quad\Longleftrightarrow\quad
 b\le\frac2{r-1}\quad\Longleftrightarrow\quad I+bP\text{ is AS}.
$$
The rank restriction concerns the multiplicity of the larger eigenvalue. The proof uses a bound on all block-positive operators, without an assumption of decomposability.

A Hermitian operator $W$ is block-positive if it is nonnegative on product vectors. Let $W_-$ be its positive semidefinite negative part and $\mu_i(W)$ its eigenvalues in decreasing order, including zeros. At trace one, for every $1\le k\le mn$ we will show
$$
 N_k(W)=\sum_{i=1}^k\mu_i(W)\le \frac{\sqrt{1+8k}-1}{4}.
$$

## 1. Local marginals

For a block-positive $W$, let $H_W=\operatorname{Tr}_B W$, $K_W=\operatorname{Tr}_A W$ and $D_W=\sqrt{H_W}\otimes\sqrt{K_W}$. Both marginals are positive semidefinite.

Write $W_{ij}$ for its row blocks in a local orthonormal basis. Positivity on product vectors gives
$$
 |z^*W_{ij}z|\le\sqrt{(z^*W_{ii}z)(z^*W_{jj}z)}.
$$
Sum over an eigenbasis of an arbitrary unitary, use Cauchy–Schwarz and maximize the absolute trace pairing over unitaries. This gives $\|W_{ij}\|_1\le\sqrt{\operatorname{Tr}W_{ii}\operatorname{Tr}W_{jj}}$ for the trace norm. Squaring and summing shows $\|W\|_{\mathrm F}\le\operatorname{Tr}W$. The trace-one section is therefore compact.

We need the two assertions
$$
 W+D_W\succeq0,\qquad R+D_R\text{ is separable for every }R\succeq0. \tag{1}
$$

For the first, suppose the marginals are invertible, write $S=\sqrt{H_W}$, $T=\sqrt{K_W}$ and put
$$
 Z=(S^{-1/2}\otimes T^{-1/2})W(S^{-1/2}\otimes T^{-1/2}).
$$
Define the positive linear map $\Phi_Z$ by $\operatorname{Tr}[\Phi_Z(A)B]=\operatorname{Tr}[Z(A\otimes B)]$. It satisfies $\Phi_Z(S)=T$ and $\Phi_Z^*(T)=S$. Therefore $\Phi_Z^*\Phi_Z$ is order preserving and fixes $S$. For every Hermitian $A$, the inequalities $-cS\preceq A\preceq cS$ hold for some $c$, and remain true for all iterates. This bounds every eigenvalue of the self-adjoint positive operator $\Phi_Z^*\Phi_Z$ by one. Hence $\Phi_Z$ is a Frobenius contraction on Hermitian matrices.

For a Schmidt decomposition $x=\sum_i s_i e_i\otimes f_i$, take independent uniform cube roots of unity $\zeta_i$. The expected outer product of
$$
 \left(\sum_i\sqrt{s_i}\zeta_i e_i\right)\otimes
 \left(\sum_i\sqrt{s_i}\overline{\zeta_i} f_i\right)
$$
is $xx^*+\sum_{i\ne j}s_i s_j |e_i f_j\rangle\langle e_i f_j|$. Pairing with $Z$ and adding the nonnegative diagonal terms bounds $-x^*Zx$ by the pairing of $\Phi_Z(\sum_i s_i e_i e_i^*)$ with $\sum_j s_j f_j f_j^*$. This is at most $\sum_i s_i^2$ by contraction, so $Z+I\succeq0$. Undo the congruence. Singular marginals follow by applying the result to $W+\epsilon I$ and taking a limit.

For $R_j=x_jx_j^*$ the same average, with the diagonal terms added, is $R_j+D_{R_j}$, hence separable. For every positive linear map $\Phi$, the function
$$
 (A,B)\longmapsto\operatorname{Tr}\big[\Phi(\sqrt A)\sqrt B\big]
$$
is jointly concave and homogeneous of degree one by [Hiai, Theorem 2.1](https://arxiv.org/pdf/1507.00853#page=3). A finite-dimensional proof is in [Section 3 of the accompanying note](../marginal-roots.md#3-正映射的平方根迹凹性). It follows that the function is superadditive. Apply it to $\Phi_W$ and the marginal pairs of $R_j$ in a rank-one decomposition $R=\sum_j R_j$. Then
$$
 \operatorname{Tr}(W D_R)\ge\sum_j\operatorname{Tr}(W D_{R_j})
 \ge-\operatorname{Tr}(WR).
$$
Duality of the separable cone and the block-positive cone proves the other assertion of (1).

## 2. Why the two marginals agree at the extremum

Let $W$ maximize $N_k$ at trace one, with value $V>0$. Let $B$ project onto the chosen strictly negative eigenvectors, omitting any padded zeros. Thus $-\operatorname{Tr}(WB)=V$, and $R=-WB/V$ is positive semidefinite of trace one. For every block-positive $Y$,
$$
 -\operatorname{Tr}(YB)\le N_k(Y)\le V\operatorname{Tr}Y .
$$
There is equality throughout for $Y=W$. Substitute $Y=(I+tA)W(I+tA)$, where $A$ is either $A_1\otimes I$ or $I\otimes A_2$ with Hermitian local factor. This congruence preserves block positivity. Differentiation at zero, using $WB=BW=-VR$, gives $\operatorname{Tr}(AR)=\operatorname{Tr}(AW)$. Hence both local marginals agree.

With $D=D_R=D_W$, (1) now implies
$$
 \begin{aligned}
 2\operatorname{Tr}W_-^2-\operatorname{Tr}(WR)
 &\le 2\operatorname{Tr}(DW_-)+\operatorname{Tr}(DW)\\
 &=\operatorname{Tr}(D|W|)\le\|D\|_{\mathrm F}\|W\|_{\mathrm F}\le1 .
 \end{aligned}
$$
Since $-\operatorname{Tr}(WR)=\sum_{i\le k}\mu_i^2/V$, Cauchy–Schwarz gives
$$
 1\ge(2+1/V)\sum_{i\le k}\mu_i^2\ge(2V^2+V)/k .
$$
Solving this quadratic proves the bound.

## 3. Sharpness and the spectrum

When $k=\binom r2$, the bound becomes $(r-1)/2$. For every rank-$k$ projection $P$ and every trace-one block-positive $W$, we thus have
$\operatorname{Tr}[W(I+bP)]\ge1-b(r-1)/2$. Duality proves separability for every orientation up to the stated threshold.

Conversely, take $\psi=r^{-1/2}\sum_{i=1}^r |ii\rangle$. The partial transpose of $\psi\psi^*$ is the swap divided by $r$ on this local support and is zero outside it. Its negative eigenspace is exactly the antisymmetric space of dimension $\binom r2$. Rotate $P$ onto this space by a global unitary. The resulting partial transpose of $I+bP$ has expectation $1-b(r-1)/2$ on $\psi$. Thus larger $b$ is incompatible with APPT. Since AS implies APPT, the equivalence follows.


## 4. The case of Frobenius norm one

Here is the equality argument used in the subsequent [moment estimate](moments.md). If $W$ is block positive of trace one with $\|W\|_{\rm F}=1$, then $W$ is a pure projector or its partial transpose.

Use an eigenbasis of $H_W$ and write $d_i=\mathrm{Tr}\,W_{ii}$. All inequalities $\|W_{ij}\|_{\rm F}\le\|W_{ij}\|_1\le\sqrt{d_i d_j}$ are equalities since the sum of squares is one. Delete zero rows. Each $W_{ii}=d_i f_i f_i^*$ with $\|f_i\|=1$, and $W_{ij}=\sqrt{d_i d_j}\,uv^*$ for unit vectors $u,v$ depending on the pair. For every $z$,
$$
 |z^*u|\,|z^*v|\le |z^* f_i|\,|z^* f_j| .
$$
Testing $z\perp f_i$ shows that one of $u,v$ is collinear with $f_i$, since a vector space cannot be the union of two proper subspaces. Similarly one is collinear with $f_j$. If $f_i,f_j$ were collinear, cancellation of one factor and continuity would force both $u,v$ to be collinear with that line, contradicting $\mathrm{Tr}\,W_{ij}=0$. Thus $u,v$ are $f_i,f_j$ up to ordering and phase, and these directions are orthogonal by the same trace constraint.

Test with $z=\sum_i z_i f_i$, $|z_i|=1$. After dividing the rows and columns by $\sqrt{d_i}$, the compression is positive semidefinite with unit diagonal and off-diagonal entries of modulus one, so is rank one. The product around each oriented triangle is one. The phase on each edge depends on the variables as $\bar z_i z_j$ or $z_i\bar z_j$. Independence of the phases forces the same choice on every edge of the triangle, hence on all edges. The constant phases at $z_i=1$ form another rank-one matrix and can be absorbed by a local change of basis. A single edge poses no consistency condition and with only one row the claim is immediate.

Consequently equality in the bound for $N_k$ forces a pure partial transpose since $N_k>0$, and exactly $k$ equal nonzero negative magnitudes. For Schmidt rank $r\ge3$ equality of the pair products forces equal Schmidt coefficients, so $k=\binom r2$. In rank two the product must be $1/2$ and the two coefficients are equal as well.
