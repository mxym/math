# Positive eigenvalue sums and the concentration of both marginals

**Yongxian Zhang** · AI-assisted research draft. These analytic estimates concern possible witnesses for [two-level spectra](en/extrema.md) with few copies of the low value. The three-slot inequality for arbitrary marginals remains open here.

Let $W$ be a trace-one block-positive operator on finite complex bipartite spaces with local dimensions at least two. Put
$$
 H=\mathrm{Tr}_B W,\quad K=\mathrm{Tr}_A W,\qquad
 z=\mathrm{Tr}\,W^2\le1,\quad h=\mathrm{Tr}\,H^2,\quad u=\mathrm{Tr}\,K^2 .
$$
We use [the row norm and Frobenius bounds](en/triangular.md#1-local-marginals). Write $\lambda_1\ge\lambda_2\ge\cdots$ for the eigenvalues of $W$ and $J_r=r(r+1)/2$.

**Theorem 1.** If either marginal has operator norm at most $1/21$, then
$$
 \lambda_1+\lambda_2+\lambda_3<3/2.
$$
Consequently a zero or negative pairing with $I-(2/3)E$ for a rank-three orthogonal projection $E$ requires both marginal norms to exceed $1/21$. This is the exact APPT endpoint for that family. A maximally entangled pure state on two rows gives a partial transpose attaining the sum $3/2$ with both marginal norms $1/2$.

**Theorem 2.** Let $W$ maximize the sum $V$ of the $k$ largest positive eigenvalues over the trace-one block-positive section, padding by zeros. If $V>1/2$, then
$$
 \boxed{\quad (2V-1)^2(1+u-kh)\le kz,\qquad
 (2V-1)^2(1+h-ku)\le kz .\quad} \tag{1}
$$
If $k=J_r$, $2\le r\le\min(\dim A,\dim B)$, and $V>(r+1)/2$, then
$$
 \min(h,u)>\frac{1-kz/r^2}{k-1}\ge\frac1{r(r+2)} .
$$
For three slots, both purities would have to exceed $1/8+3(1-z)/8$. Only Theorem 2 assumes a maximizer.

## 1. A reflection and its Gaussian compression

Select at most $k$ strictly positive eigenvalues $x_i$ and orthonormal eigenvectors $v_i$. Let $E$ be their projection, $R=WE=\sum_i x_i v_i v_i^*$ and $V=\mathrm{Tr}\,R$. Reflect the rest of the spectrum by setting
$$
 F=2R-W,\qquad F^2=W^2,\qquad \mathrm{Tr}\,F=2V-1 .
$$
Write $H_F,K_F$ for its marginals. For a standard circular complex Gaussian $g$ on the second factor use $F_g=(I\otimes g^*)F(I\otimes g)$, and similarly for other operators. By block positivity $W_g\succeq0$, so $F_g=2R_g-W_g$ has at most $k$ positive eigenvalues. Thus
$$
 k\mathrm{Tr}\,F_g^2\ge(\mathrm{Tr}\,F_g)_+^2 .
$$
The two complex Gaussian pairings give
$$
 \mathbb E\,\mathrm{Tr}\,F_g^2=z+\mathrm{Tr}\,H_F^2,\qquad
 \mathbb E(\mathrm{Tr}\,F_g)^2=(2V-1)^2+\mathrm{Tr}\,K_F^2.
$$
In fact $\mathbb E[\bar g_i g_j\bar g_l g_p]=\delta_{ij}\delta_{lp}+\delta_{ip}\delta_{jl}$. When $V>1/2$, putting $n=\dim B$, we obtain
$$
 k(z+\mathrm{Tr}\,H_F^2)\ge
 \begin{cases}
 (1+1/n)(2V-1)^2 &\text{always},\\
 (2V-1)^2+\mathrm{Tr}\,K_F^2 &\text{if }K_F\succeq0 .
 \end{cases} \tag{2}
$$
For the first bound write $g$ as its independent length and uniform direction. Apply Jensen to the square of the positive part in the direction variable and use $\mathbb E\|g\|^4=n(n+1)$. For the second bound use $\mathrm{Tr}\,F_g=g^*K_Fg\ge0$.

## 2. An arbitrary witness

Set $H_i=\mathrm{Tr}_B v_i v_i^*$, $H_R=\sum_i x_i H_i$ and $a=\|H\|_\infty$. The [domination of the marginals of the square](hyperplane-ball.md#2-compression-of-arbitrary-witnesses) gives $\sum_i x_i^2 H_i\preceq H$. Since $\mathrm{Tr}(H_iH_j)\ge0$, use $2x_i x_j\le x_i^2+x_j^2$ in the double sum to get
$$
 \mathrm{Tr}\,H_R^2\le\sum_i\mathrm{Tr}(H_i H).
$$
Therefore, using $x_i\le1$ and $h\le a$,
$$
 \mathrm{Tr}\,H_F^2\le h+4\sum_i(1-x_i)\mathrm{Tr}(H_i H)
 \le h+4(k-V)a .
$$
For $k=3$ take all strictly positive terms among the three largest eigenvalues. If $V\ge3/2$, the first inequality in (2) gives
$$
 4(1+1/n)\le 3(z+h+4(3-V)a)\le3(1+7a).
$$
Thus $a\ge (1+4/n)/21>1/21$. Exchange the factors to finish Theorem 1. $\square$

## 3. At an extremum

At the maximum in Theorem 2 choose the corresponding projection $E$. For every block-positive $Y$,
$$
 \mathrm{Tr}(YE)\le V\mathrm{Tr}\,Y
$$
with equality at $W$. Differentiate both sides at equality after applying local congruences to $W$, as in the [negative sum argument](en/triangular.md#2-why-the-two-marginals-agree-at-the-extremum). This yields $H_R=V H$ and $K_R=V K$. Hence $H_F=(2V-1)H$ and $K_F=(2V-1)K$ are positive semidefinite. Apply the second inequality in (2) and its version with the factors exchanged. This gives (1).

If $h\le u$, take the first inequality in (1) and use $1+u-kh\ge1-(k-1)h$. It gives
$$
 h\ge\frac{1-kz/(2V-1)^2}{k-1}\qquad(k>1).
$$
The other ordering uses the second inequality. Inserting $k=J_r$ and $2V-1>r$ proves the stated strict bound. $\square$

## 4. Choosing different scales on the two spectral subspaces

Still at a maximizer in Theorem 2, suppose $V>1$ and put $s=\mathrm{Tr}\,R^2$. The positive and residual parts here refer to the selected subspace and its orthogonal complement. We have $0<s<z$ since the complementary trace is $1-V<0$. Set
$$
 D=\frac{V^2}{s}+\frac{(V-1)^2}{z-s}.
$$
A stronger version of (1) is
$$
 D(1+u-kh)\le k,\qquad D(1+h-ku)\le k .
$$
Indeed put $F'=\alpha R+\beta(R-W)$ with $\alpha=V/(sD)$, $\beta=(V-1)/((z-s)D)$. The two summands are orthogonal in Frobenius inner product. This operator has trace one, squared norm $1/D$ and marginals $H,K$. Each product compression $F'_g=(\alpha+\beta)R_g-\beta W_g$ has at most $k$ positive eigenvalues. The Gaussian calculation in Section 1 gives the claim. In particular
$$
 \min(h,u)\ge\frac{1-k/D}{k-1}\qquad(k>1).
$$
The gain can be read off from
$$
 D=\frac{(2V-1)^2}{z}+\frac{[Vz-(2V-1)s]^2}{z s(z-s)} .
$$
For $k=3$, $V>3/2$ forces $s\ge V^2/3>V/(2V-1)\ge Vz/(2V-1)$, so the improvement over (1) in the lower bound on the smaller purity is strict.

Finally, [the support theorem](positive-inertia.md) excludes every witness with at most three strictly positive eigenvalues from detecting a PPT operator. A possible violation at $k=3$ must have further positive eigenvalues beyond the selected ones.
