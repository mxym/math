# A cubic estimate for positive perturbations and rank-restricted Schatten radii

**Yongxian Zhang** · AI-assisted research draft. This proof combines a cancellation in the two cubic traces, the [uniform hyperplane bound](hyperplane-uniform.md), and a [separable compression](projected-marginals.md). All finite decimals are rational. A [short arithmetic check](cubic-radii-check.py) is included. The hyperplane bound has its own [integer verification](hyperplane-uniform-check.py).

Use complex bipartite dimensions $2\le m\le n$, first-factor partial transpose $\Gamma$, and $K_j=j(j-1)/2$.

## 1. Main results

**Theorem 1.** Suppose
$$
 Z=I+X+E,\quad X\succeq0,\quad \|X\|_{\rm F}^2\le 2.10,\quad
 E=E^*,\quad \|E\|_{\rm F}\le0.0005 .
$$
Then PPT implies separability. Every trace-one block-positive $W$ with $\mathrm{Tr}(W Z)=0$ at a PPT point is a pure partial transpose $(\psi\psi^*)^\Gamma$ with $Z^\Gamma\psi=0$. In particular APPT implies AS throughout this family. This strengthens the [squared radius 2.04 theorem](en/frobenius.md).

**Theorem 2.** Consider the largest radii guaranteeing APPT and AS, respectively, for the entire family
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R .
$$
Here $1\le k\le mn$ and $1\le q\le\infty$. The two radii coincide in the following ranges, with the [known formulas in terms of moments and graphs](en/rank.md#1-results).

* For $1\le q\le2$ they coincide for every $k$ except possibly $4,5,9$.
* For all $q$ they coincide if $k\ge51$ or
  $k\in\{20,22,27,29,34,35,37,38,42,43,44,46,47,48\}$.
* The earlier cases $k\ge K_m$, $k=K_j$ with $j\le m$, and $k=2$ continue to hold for all $q$.

For $q=2$ the value in the first range is $\sqrt{2r/(r-1)}$, where $r=\max\{2\le j\le m:K_j\le k\}$. For $q=\infty$ the statement gives APPT equivalent to AS for the associated two-level spectra with $k\le K_m$ copies of the high level. In that application the maximizing graph for the PPT test can use exactly $k$ edges since adding an edge cannot decrease its value. The rank restriction concerns the perturbation. The operators $I+X$ themselves are full rank.

## 2. Extracting an eigenvalue above 4/5

For a trace-one block-positive $W$ put
$$
 H=\mathrm{Tr}_B W,\quad K=\mathrm{Tr}_A W,\quad D=\sqrt H\otimes\sqrt K,\quad
 v=\mathrm{Tr}\,W_-^2,\quad d=1-\mathrm{Tr}\,W^2\ge0,
$$
where $W_+,W_-$ are positive semidefinite and $W=W_+-W_-$. Recall the [marginal bounds](en/triangular.md#1-local-marginals) $W+D\succeq0$ and $\|W\|_{\rm F}\le1$.

Assume for some $c,\alpha\ge0$ that
$$
 v\ge c,\qquad \mathrm{Tr}(WD)\ge\alpha,\qquad
 \mathrm{Tr}\,W_-^3\ge c\alpha,\qquad \Delta=1-2c-\alpha . \tag{1}
$$
For extraction we assume $c\ge3/8,\ \Delta\le0.046$, or $c\ge0.475,\ \Delta\le0.05$. We claim that
$$
 \lambda=\lambda_{\max}(W^\Gamma)>4/5 . \tag{2}
$$

First $\mathrm{Tr}(D|W|)\ge 2v+\alpha$ since $W+D\succeq0$. As $\|D\|_{\rm F}=1$, this yields
$$
 2v+\alpha\le\sqrt{1-d},\qquad
 0\le d\le2\Delta,\qquad e^2:=\||W|-D\|_{\rm F}^2\le2\Delta-d . \tag{3}
$$
Both marginal purities are bounded by $\epsilon=1-2c\le1/4$ by [the two-marginal estimate](en/frobenius.md#1-large-negative-part-implies-low-marginal-purities). To include $v=3/8$, observe that in the proof there, a largest marginal eigenvalue at least $1/2$ gives a strict bound $v<3/8$ since the normalized marginal after the scaling has purity strictly above $1/4$ when the complementary trace is positive. If it vanishes, $W$ is positive. Hence we can apply the [half-marginal theorem](en/half.md) also at this endpoint.

Write
$$
 P_2=\tfrac12(\mathrm{Tr}\,H^2+\mathrm{Tr}\,K^2),\quad
 P_3=\tfrac12(\mathrm{Tr}\,H^3+\mathrm{Tr}\,K^3),\quad A=\mathrm{Tr}(WD^2).
$$
We need the following cancellation between the cubic terms,
$$
 P_3-A\le\eta d,\qquad \eta=\frac{2\epsilon}{1+\sqrt\epsilon}. \tag{4}
$$
Diagonalize $H$ and take a positive row trace $h_i=H_{ii}$. Set
$$
 a=\|W_{ii}\|_{\rm F}/h_i,\quad b=(1-h_i)/h_i,\quad
 o=\mathrm{Tr}[W_{ii}(K-W_{ii})]/h_i^2,\quad
 \ell_i=h_i-\sum_j\|W_{ij}\|_{\rm F}^2 .
$$
By [the row calculation](en/moments.md#2-a-fractional-power-estimate-in-a-row),
$$
 \ell_i/h_i^2\ge 1-a^2+(b(1-a)-o)_+ .
$$
This is at least $(1+b/2)(1-a^2-o)$ since $1-a\ge(1-a^2)/2$ and $o\ge0$. The contribution to $\mathrm{Tr}\,H^3-A$ is $h_i^3(1-a^2-o)$, bounded by $2h_i^2\ell_i/(1+h_i)$. Zero rows vanish. Now $h_i\le\sqrt\epsilon$, $\sum_i\ell_i=d$, and the other marginal gives the same estimate, proving (4).

To estimate the cube of $W$ itself use
$$
 \mathrm{Tr}(D W^2)\le P_2,\qquad \mathrm{Tr}(D^2 W^2)\le P_3 .
$$
These follow by the arithmetic-geometric mean bound on the entries of $D$ or $D^2$ in local eigenbases and the [domination of the marginals of the square](hyperplane-ball.md#2-compression-of-arbitrary-witnesses). Let $\rho=\|W_+\|_\infty\le\sqrt{1-c}<0.8$. Then
$$
 \|W_+^2\|_{\rm F}\le\|D W_+\|_{\rm F}+e\rho\le\sqrt{P_3}+e\rho .
$$
Since $\mathrm{Tr}(D W_-^2)\ge\mathrm{Tr}\,W_-^3$, we obtain
$$
 \mathrm{Tr}\,W^3
 \le P_2-2c\alpha+e\sqrt{P_3}+\rho e^2 .
$$
Apply [the cubic inequality (4)](en/frobenius.md#2-extracting-a-pure-direction-from-a-cubic-inequality) to $W$. In the resulting lower bound use
$3A-2P_3\ge P_3-3\eta d$ and $P_3-e\sqrt{P_3}\ge-e^2/4$. Thus
$$
 \mathrm{Tr}[(W^\Gamma)^3]\ge
 1-(\epsilon-2c\alpha)-2.1\Delta-(0.45+3\eta)d . \tag{5}
$$

In the first range $\epsilon-2c\alpha=\epsilon^2+(1-\epsilon)\Delta\le0.097$ by convexity in $\epsilon$ on $[0,1/4]$, and $3\eta\le1$. Hence (5) is at least $0.8064-1.45d$ for $d\le0.092$. In the other range $\epsilon\le0.05$, so (5) is at least $0.845-0.75d$ for $d\le0.10$. In both cases the lower bound exceeds both $0.71(1-d)$ and $0.728-0.6d$.

As $\mathrm{Tr}[(W^\Gamma)^3]\le\lambda(1-d)$, we have $\lambda>0.71>\sqrt{(1-d)/2}$. If $\lambda\le0.8$, the cubic trace is at most
$$
 \lambda^3+(1-d-\lambda^2)^{3/2}
 \le 0.8^3+(0.36-d)^{3/2}\le0.728-0.6d,
$$
since the first expression increases on this interval. This contradiction proves (2).

## 3. Testing against the partial transpose

**Lemma 3.** Assume (1) and both bounds from any one row below. If $I+Z$ is PPT, $\mathrm{Tr}(W Z)\le-1$ and for some $0<w\le1$
$$
 \mathrm{Tr}(W_- Z)\ge w,\qquad \|Z\|_{\rm F}^2\le w^2/c, \tag{6}
$$
then $W$ is a pure partial transpose with zero pairing against $I+Z$.

| Lower bound $c_0$ for $c$ | Upper bound $\Delta_0$ for $\Delta$ |
|---:|---:|
| $0.375$ | $0.038$ |
| $0.4$ | $0.0415$ |
| $0.42$ | $0.044$ |
| $0.43$ | $0.045$ |
| $0.475$ | $0.0495$ |

**Proof.** With $\lambda$ from (2) write
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\quad
 \|\psi\|=1,\quad Y\psi=0,\quad M=Q^\Gamma,\quad t=1-\lambda,\quad y=\|Y\|_{\rm F}.
$$
The marginals of $W^\Gamma$ dominate $\lambda^2$ times those of $Q$ by the square estimate. Thus the largest squared Schmidt coefficient of $\psi$ is at most $(1/2)/\lambda^2<4/5$. Applying the [uniform hyperplane bound](hyperplane-uniform.md) to $Y=(I-Q)W^\Gamma(I-Q)$ gives
$$
 y^2\le L t^2,\quad L=25/4,\qquad
 d=2t-t^2-y^2\ge2t-(1+L)t^2 . \tag{7}
$$
When $t=0$ this gives the claim by PPT. Suppose $t>0$.

By [the separable compression, Corollary 2](projected-marginals.md), $\mathrm{Tr}(Y^\Gamma M_-)\ge0$. The negative part map is Frobenius nonexpansive, since it is the metric projection of the negative of the argument onto the positive semidefinite cone. Thus
$$
 -\mathrm{Tr}(Y^\Gamma W_-)\le y\|W_- -\lambda M_-\|_{\rm F}\le y^2 .
$$
On the other hand $\mathrm{Tr}(M Z)\ge-1$ by PPT, so $-\mathrm{Tr}(Y^\Gamma Z)\ge t$. Project both $W_-$ and $-Y^\Gamma$ orthogonally onto the line spanned by $Z$ in the real Frobenius space of Hermitian matrices. The coefficient of $Z$ in $W_-$ is at least $c/w\ge c$. The two squared residual norms are at most $v-c$ and $y^2-ct^2$, by (6). It follows that
$$
 c t\le y^2+\sqrt{v-c}\sqrt{y^2-ct^2},\qquad
 c\le L t+\sqrt{(v-c)(L-c)} . \tag{8}
$$

By (3), $2(v-c)\le\Delta-d/2$. Also (7) gives
$t-(1+L)t^2/2\le\Delta$. This concave quadratic exceeds $\Delta_0$ at $t=0.2$ and at $t=c_0/L$ in the indicated row. Since $t<0.2$, we have $t<c_0/L$. Replace $c$ by $c_0$ on the left of (8) and in the factor $L-c$. Squaring and using (7) now yields
$$
 \Delta_0\ge t-\tfrac12(1+L)t^2+\frac{2(c_0-Lt)^2}{L-c_0}. \tag{9}
$$
In each row the quadratic on the right has positive leading coefficient and minimum strictly larger than $\Delta_0$, as is verified by [rational arithmetic](cubic-radii-check.py). This contradiction proves Lemma 3.

**Proof of Theorem 1.** Suppose $W$ has nonpositive pairing. Apply Lemma 3 to the perturbation $X+E$. With $w=1-0.0005$,
$$
 \mathrm{Tr}[W_-(X+E)]\ge1+\mathrm{Tr}[W_+(X+E)]\ge w
$$
since $\|W_+\|_{\rm F}\le1$. Furthermore $(\sqrt{2.10}+0.0005)^2\le w^2/0.4753$. Thus (6) holds with $c=0.4753$, and Cauchy–Schwarz gives $v\ge c$. Use $\alpha=0$ in (1), noting $D$ is separable. This gives $\Delta=0.0494$, within the last row. Lemma 3 excludes negative pairing and identifies all equality witnesses. Duality and application to all global orientations prove the theorem.

## 4. An ordered negative moment with a rank constraint

Recall [the support formulas](en/rank.md#2-duality-and-graphs). For $2\le q\le\infty$ let $1/p+1/q=1$. Write $\mu_i$ for the negative magnitudes of $W$ in decreasing order, padded by zeros. Let $F$ be the maximum of $(\sum_{i\le k}\mu_i^p)^{1/p}$ over the trace-one block-positive section and $F_*$ the maximum restricted to pure partial transposes. Then $F\ge F_*>0$ and their reciprocals are the AS and APPT radii.

Suppose a lower bound of the following form is available,
$$
 F_*\ge k^{1/p-1/2}\sqrt c,\qquad
 \alpha=\sqrt{c/k},\qquad\Delta=1-2c-\alpha . \tag{10}
$$
If $c,\Delta$ fit one row in Lemma 3, then $F=F_*$ and **every maximizer is a pure partial transpose**.

Indeed fix a maximizer and use $S_j=\sum_{i\le k}\mu_i^j$ for $j>0$. Take $X$ on the selected strictly negative directions with eigenvalues $\mu_i^{p-1}/S_p$ there and zero elsewhere. This includes the trace norm case $p=1$. Then
$$
 \mathrm{Tr}(W X)=-1,\qquad \mathrm{Tr}(W_- X)=1,\quad
 \|X\|_q=1/F,\qquad \|X\|_{\rm F}^2\le k^{1-2/q}/F^2\le1/c .
$$
Thus $I+X$ is APPT. By monotonicity of power means,
$$
 v\ge S_2\ge c,\quad \mathrm{Tr}\,W_-^3\ge S_3\ge c\alpha,\quad
 S_{p+1}/S_p\ge (S_p/k)^{1/p}\ge\alpha .
$$
By [the local congruence variation](en/triangular.md#2-why-the-two-marginals-agree-at-the-extremum) the positive $R=-WX$ and $W$ have the same marginals, since $-\mathrm{Tr}(W' X)\le\mathrm{Tr}\, W'$ for every block-positive $W'$ with equality at $W$. Hence $R+D$ is separable by [the marginal result](en/triangular.md#1-local-marginals), giving $\mathrm{Tr}(WD)\ge-\mathrm{Tr}(WR)=S_{p+1}/S_p$. This proves (1), so Lemma 3 at $w=1$ proves the assertion.

When $q=2$ take $c=(r-1)/(2r)$ by the uniform Schmidt rank $r$ example. Assume $k<K_m$ as the larger ranks are already settled. For $r\ge5$,
$$
 \Delta\le1/r-1/\sqrt{r(r+2)}<1/[r(r+1)]\le1/30 .
$$
For $r=4$ and $k\le8$ we have $\Delta\le1/4-\sqrt{3/64}<0.038$. These cases fit Lemma 3. The equality classification by [complete multipartite graphs](en/rank.md#4-equality-and-splitting-a-mass) now applies to these additional rank limits. The smaller $q$ follow by [interpolation to the next switch exponent](en/rank.md#3-from-all-magnitudes-to-the-first-k) and the full moment bound. Combining with triangular ranks and $k=2$ gives the first assertion of Theorem 2.

## 5. All exponents

Suppose $K_r<k<K_{r+1}$ and $r<m$. Write $s=k-K_r$. Use the clique on $r$ vertices and one additional vertex adjacent to $s$ of them. For its adjacency spectral radius $\lambda$ the unit Perron vector as a list of Schmidt coefficients gives
$$
 F_*\ge k^{1/p-1}\lambda/2
$$
by the power mean inequality on the $k$ selected products. Hence we may use
$$
 c=\lambda^2/(4k),\qquad \Delta=1-\frac{\lambda^2+\lambda}{2k}
$$
in (10). This uses only a test graph, with no requirement that it optimize the graph problem for $p$.

For $r\ge14$ put $a=r-1,\ x=s/r$. The Rayleigh quotient at $(1,\ldots,1,x)$ gives $\lambda\ge a+x^2$. It follows that
$$
 \begin{aligned}
 c&\ge\frac{(r-1)^2}{2r(r+1)}\ge0.4,\\
 \Delta&\le\frac{2r x(1-x)+x^2(1-x^2)}{r(a+2x)}
        \le\frac{1/2+1/(4r)}{r-1}<0.0415 .
 \end{aligned}
$$
This gives the comparison for all such $r$.

For the remaining nontriangular ranks in Theorem 2 with $6\le r\le13$, the eigenvalue satisfies
$$
 (\lambda^2+\lambda-s)(\lambda-r+1)=s^2 .
$$
Indeed $\lambda>r-1$ by adding a small positive coordinate to the clique vector. Invert $(\lambda+1)I-\mathbf 1\mathbf 1^t$ on the clique in the eigenvalue equation, pairing with the indicator of the $s$ neighbors. This gives $\lambda=s/(\lambda+1)+s^2/[(\lambda+1)(\lambda-r+1)]$.

To test a row $(c_0,\Delta_0)$ put
$$
 u=2k(1-\Delta_0),\qquad l=r-1+s^2/(u-s) .
$$
If $l^2+l\ge u$ then $\lambda^2+\lambda\ge u$, since otherwise the exact equation gives $\lambda>l$. If also $u\ge4k c_0$ and $(u-4k c_0)^2\ge4k c_0$, then $\lambda\ge\sqrt{4k c_0}$. Thus both row requirements hold. The [rational check](cubic-radii-check.py) finds a row for all 51 required nontriangular ranks in this finite range. The comparison in Section 4 completes the proof.
