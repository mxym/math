# A graph spectral bound on the omitted negative directions

**Yongxian Zhang** · AI-assisted research draft. We use the [cubic estimate](cubic-radii.md), [uniform hyperplane bound](hyperplane-uniform.md), and [separable compression](projected-marginals.md). A [short script](four-nine-check.py) verifies two scalar quadratics and the spectra of ten small graphs by rational arithmetic.

**Theorem 1.** For any trace-one block-positive $W$ on a finite-dimensional complex bipartite space, write $\mu_i$ for the absolute values of its negative eigenvalues in nonincreasing order, padded by zeros. Then
$$
 \boxed{\qquad \sum_{i=1}^4\mu_i^2\le\frac13,\qquad
                \sum_{i=1}^9\mu_i^2\le\frac38 .\qquad} \tag{1}
$$
Equality in either inequality requires a pure partial transpose. The squared Schmidt weights are $(1/3,1/3,1/3)$ for the first. For the second they are $(1/4,1/4,1/4,1/4)$, with the option to split one entry into two positive parts. The lists apply up to order and zero padding and give equality whenever the local dimensions accommodate them.

In particular, for positive perturbations of rank at most four or nine the sharp APPT and AS radii agree for $1\le q\le2$, by [the switch and interpolation argument](en/rank.md#3-from-all-magnitudes-to-the-first-k). The two new rank limits supplement [Theorem 2 of the cubic argument](cubic-radii.md#1-main-results).

## 1. The extremum and the largest marginal weight

Use the following rational parameters.

| $k$ | $r$ | $c$ | $\ell$ | $t_*$ |
|---:|---:|---:|---:|---:|
| 4 | 3 | $1/3$ | 2.171 | 0.055 |
| 9 | 4 | $3/8$ | 3.646 | 0.057 |

If the smaller dimension $m$ is at most $r$, use the [full squared moment theorem](en/moments.md#1-two-constraints-at-a-maximum). Suppose $m>r$. Maximize $S=\sum_{i\le k}\mu_i^2$ at trace one. Uniform Schmidt rank $r$ gives $S\ge c$. With $T$ the restriction of $W_-$ to the selected negative directions, the [maximization argument](cubic-radii.md#4-an-ordered-negative-moment-with-a-rank-constraint) gives (1)–(3) of the cubic proof where applicable, with
$$
 \alpha=\sqrt{c/k},\quad \Delta=1-2c-\alpha,\quad
 H=\mathrm{Tr}_B W=\mathrm{Tr}_B(T^2)/S,\quad
 K=\mathrm{Tr}_A W=\mathrm{Tr}_A(T^2)/S .
$$
In particular $d=1-\mathrm{Tr}\,W^2\le 1-(2c+\alpha)^2$. This last estimate follows directly from $\mathrm{Tr}[D|W|]\ge2c+\alpha$ for $D=\sqrt H\otimes\sqrt K$ and does not require $c\ge3/8$.

We record a bound available at any such squared moment extremum,
$$
 \|H\|,\ \|K\|\le1-\sqrt S . \tag{2}
$$
Use a local unit vector on the first factor and the corresponding row projection $R$, with $h=\mathrm{Tr}(R W)=\mathrm{Tr}(R T^2)/S$. The row block estimate gives $\|R W(I-R)\|_{\rm F}^2\le h(1-h)$. Also
$$
 (S h)^2=\mathrm{Tr}(T^{1/2}R T^{1/2} T)^2
 \le S\|R T R\|_{\rm F}^2
$$
by Cauchy–Schwarz, using equality of the nonzero spectra of $T^{1/2}R T^{1/2}$ and $RTR$. Here the square on the trace denotes the square of its scalar value. Thus $\|R T(I-R)\|_{\rm F}^2\le S h(1-h)$. Since $R W R,R T R\succeq0$ and $WT=-T^2$,
$$
 S h=-\mathrm{Tr}(R W T)\le\sqrt S\,h(1-h) .
$$
This proves (2) by considering both factors.

## 2. A pure partial transpose and its remainder

Put $\lambda=\lambda_{\max}(W^\Gamma)$, with unit eigenvector $\psi$, and write
$$
 W^\Gamma=\lambda Q+Y,\quad Q=\psi\psi^*,\qquad
 M=Q^\Gamma,\qquad t=1-\lambda,\qquad y=\|Y\|_{\rm F}.
$$
For $k=9$, $\Delta<0.046$ and the [extraction argument](cubic-radii.md#2-extracting-an-eigenvalue-above-45) gives $\lambda>0.8$ and largest squared Schmidt coefficient of $\psi$ less than $4/5$.

For $k=4$ the marginal norms are bounded by $0.423$ by (2), so their purities are at most $1-2c=1/3$ by the [half-marginal bound](en/half.md). In the row proof of (4) in the cubic argument use $2(0.423)^2/(1+0.423)<0.26$ for $\eta$. With $\|W_+\|\le\sqrt{2/3}<0.82$, the same expansion up to (5) there gives
$$
 \mathrm{Tr}[(W^\Gamma)^3]
 \ge1-(1/3-2c\alpha)-2.14\Delta-1.21d>0.762-1.21d .
$$
Here $d<0.088$. The last affine function exceeds both $0.71(1-d)$ and $0.78^3+(1-d-0.78^2)^{3/2}$ by the two endpoint comparisons and convexity of the latter function. Since the cubic trace is at most $\lambda(1-d)$, we have $\lambda>0.71>\sqrt{(1-d)/2}$. The estimate by the largest cube and the residual norm as in the cubic argument now gives $\lambda>0.78$. The largest squared Schmidt coefficient of $\psi$ is at most $0.423/0.78^2<4/5$.

Thus in both cases the uniform hyperplane bound gives $y\le (5/2)t$. In particular
$$
 2t-(29/4)t^2\le d\le 1-(2c+\alpha)^2 .
$$
The left side exceeds this upper bound at $t_*$ and at the preliminary upper bound $0.22$ or $0.2$ for $k=4$ or $9$, respectively. By concavity $0\le t<t_*$.

## 3. Using the graph twice

Take $R=T/\sqrt S$, of Frobenius norm one, and put
$$
 p=\mathrm{Tr}(M_- R),\quad a=\mathrm{Tr}\,M_-^2=(1-d_\psi)/2,\qquad
 d_\psi=\sum_i u_i^2
$$
where $u_i$ are the squared Schmidt coefficients of $\psi$. The pure partial transpose gives negative magnitudes $\sqrt{u_i u_j}$ for $i<j$. Therefore, by rearrangement and Cauchy–Schwarz,
$$
 p^2\le\max_{|E(G)|\le k}\sum_{ij\in E(G)}u_i u_j
       \le\min(c,\ell d_\psi/2). \tag{3}
$$
For the first upper bound on the graph sum, redistribute nonadjacent masses to a single endpoint without decreasing the sum. The eventual clique has size at most $r$. For the other bound use the Rayleigh quotient for the same graph with vector $u$. We justify the constants $\ell$ below.

The [separable compression](projected-marginals.md) gives $\mathrm{Tr}(Y^\Gamma M_-)\ge0$. Also $\mathrm{Tr}(M_+R)\ge0$. Subtract the projection of $R$ onto $M_-$ before estimating the error,
$$
 \sqrt c\le\sqrt S=-\mathrm{Tr}(WR)
 \le(1-t)p+y\sqrt{1-p^2/a}.
$$
Indeed $\|R-(p/a)M_-\|_{\rm F}^2=1-p^2/a$. We have $a>0$ by the strict Schmidt bound. Put $z=p/\sqrt c\in[0,1]$. Using the second bound in (3) to bound $a$ *above* gives
$$
 \sqrt c\le(1-t)\sqrt c\, z+\tfrac52 t
      \sqrt{1-\frac{2c z^2\ell}{\ell-2c z^2}} . \tag{4}
$$
For fixed $z$ the right side is affine in $t$, and at zero it is at most $\sqrt c$. We show that at $t=t_*$ it is strictly smaller than $\sqrt c$. With $m_*=(25/4)t_*^2$ it suffices after squaring to show
$$
 c(1-(1-t_*)z)^2(\ell-2c z^2)-m_*[\ell-2c(1+\ell)z^2]>0 .
$$
Decrease $\ell-2c z^2$ in the first term to $\ell-2c$. The result is a quadratic with positive leading coefficient and negative discriminant for both rows, as checked by the [rational calculation](four-nine-check.py). Thus (4) forces $t=0$. Then $Y=0$ and $\sqrt S=\sqrt c$. The equality lists follow by [the complete multipartite classification](en/rank.md#4-equality-and-splitting-a-mass).

## 4. The small graphs

For completeness, order the entries of $u$ decreasingly and take the $k$ largest edge products, padding the vertex set by zero weights if necessary. Break ties lexicographically. Decreasing either endpoint index to a distinct index preserves edge membership, with the new endpoints reordered. On any initial interval of vertices the last vertex is either isolated or the first vertex is adjacent to all the others. Removing the appropriate vertex and repeating, with the inherited order on the remaining interval, shows that the graph can be built by adding a vertex with no previous neighbors or one adjacent to all previous vertices. The same argument applies on every remaining interval.

Label the new vertices from zero in construction order. The positive labels of those adjacent to all their predecessors form a strict partition of $k$ since each contributes its label in edges. Remove final isolated vertices. The adjacency matrix $A$ then has off-diagonal entry one at $(i,j)$ exactly when $\max(i,j)$ is a part. There are two such partitions for $4$ and eight for $9$. The [script](four-nine-check.py) checks that $\ell I-A$ has strictly positive successive elimination pivots for all of them. Thus $\ell$ bounds the largest eigenvalue in the required Rayleigh quotients, without assuming any graph optimization theorem.
