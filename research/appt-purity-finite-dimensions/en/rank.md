# Sharp Schatten radii with a rank limit on the perturbation

**Current coverage.** For every rank limit $k$ the two sharp radii coincide for $1\le q\le18/7$. For $18/7<q\le\infty$ they coincide unless $k=4$ and $m\ge4$, which remains open in these drafts. See [the proof guide](rank-guide.md) for the additional arguments. The formulas below are unchanged.

**Yongxian Zhang** · AI-assisted research draft. This is an English version of the [rank-restricted argument](../rank-moments.md). The [negative moment theorem](moments.md) uses the [disk bound](disk.md), including a finite coefficient calculation.

Let $2\le m\le n$, $1\le k\le mn$, $1\le q\le\infty$ and $1/p+1/q=1$. For
$$
 Z=I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R,
$$
write $R_{\rm PPT}$ for the largest $R$ guaranteeing APPT for all such $Z$, and $R_{\rm AS}$ for the corresponding absolute separability radius. $Z$ itself always has full rank. Set
$$
 K_j=\binom j2,\qquad r=\max\{2\le j\le m: K_j\le k\}.
$$

## 1. Results

**Theorem 1.** For $1\le q\le2$,
$$
 \boxed{\quad R_{\rm PPT}=\min_{2\le j\le r}\frac{j}{K_j^{1/p}}.\quad} \tag{1}
$$
Use $K_j^{1/\infty}=1$. In particular, $R_{\rm PPT}=\sqrt{2r/(r-1)}$ for $q=2$.

For a simple graph $G$ with adjacency matrix $A_G$ write $L_\alpha(G)=\max\{x^t A_G x:x\ge0,\ \|x\|_\alpha=1\}$. For $2\le q\le\infty$,
$$
 \boxed{\quad R_{\rm PPT}=
 \left(\frac12\max_{|V(G)|\le m,\ |E(G)|\le k} L_{2/p}(G)\right)^{-1/p}.\quad} \tag{2}
$$
When $k\ge K_m$ or $k=K_r$, this is $r/K_r^{1/p}$. For $k=K_r+s<K_m$ with $0<s<r$, the clique on $r$ vertices with one additional vertex of degree $s$ suffices when $r\ge10^6$ or $m=r+1$, by the [graph argument](../colex-radius.md). For $q=\infty$ it suffices for all $r$ by [Rowlinson's theorem](https://www.sciencedirect.com/science/article/pii/0024379583901313).

**Theorem 2.** In each row of the table $R_{\rm AS}=R_{\rm PPT}$, with $p_r=\log((r+1)/(r-1))/\log((r+1)/r)$.

| Rank condition | Range of $q$ |
|---|---|
| $k\ge K_m$, or $k=K_r$, or $k=2$ | $1\le q\le\infty$ |
| Any $k$ | $1\le q\le 1+1/(p_r-1)$ |
| $r\ge51$ | $1\le q\le2$ |
| $k<K_m$ and $k^{1-2/q}R_{\rm PPT}^2\le2.04$ | $2\le q\le\infty$ |
| $r\ge151$ | $1\le q\le\infty$ |

These are the original sufficient conditions. In particular they give $k\ge11325$ for every exponent and $k\ge1275$ at $q=2$. The [trace and Frobenius criterion](../trace-radius.md) improved those cutoffs to $1035$ and $91$. The [subsequent results](rank-guide.md) remove both cutoffs with the single remaining range indicated above. The proof of those results uses Sections 2–4 of this note.

## 2. Duality and graphs

Let $\mu_i(W)$ be the negative eigenvalue magnitudes in decreasing order, padded with zeros, of a block-positive $W$ with trace one. Write $F_{p,k}(W)=\|(\mu_1,\dots,\mu_k)\|_p$. Then
$$
 R_{\rm AS}^{-1}=\max_W F_{p,k}(W),\qquad
 R_{\rm PPT}^{-1}=\max_{\|\psi\|=1}F_{p,k}((\psi\psi^*)^\Gamma). \tag{3}
$$
Indeed, maximizing $-\mathrm{Tr}(WX)$ places the perturbation on the largest available negative directions. Hölder gives exactly $R F_{p,k}(W)$, using fewer than $k$ directions if necessary. This family of perturbations is closed under unitary conjugation. Duality with block positivity and testing partial transpose on pure projectors give (3).

If the squared Schmidt coefficients of $\psi$ are $h_i$, the magnitudes are $\sqrt{h_a h_b}$ for $a<b$, with additional zeros. Selecting the leading $k$ amounts to selecting at most $k$ edges. For $1\le p\le2$ put $x_i=h_i^{p/2}$ to obtain (2). For a triangular edge count the corresponding clique is optimal by [the interpolation bound](../colex-radius.md#1-an-interpolation-bound). For $k\ge K_m$ we may use the full clique.

For $2\le p<\infty$ fix a graph. If two nonadjacent vertices have positive mass, fix their sum and redistribute between them. The objective $\sum_{ab\in E}(h_a h_b)^{p/2}$ is convex in this split, so one endpoint is at least as good. Repeat until the positive support is a clique of size at most $r$. The [full moment theorem](moments.md) with smaller dimension $r$ now gives (1), with attainable values at each uniform Schmidt rank $j$. For $p=\infty$ take two squared coefficients equal to $1/2$.

## 3. From all magnitudes to the first k

For $k\ge K_m$ every optimal uniform rank in the full moment theorem fits in the first $k$ terms. The same is true for some optimal rank $j\le r$ whenever $p\ge p_r$, by the switch formula there. This proves the corresponding cases of Theorem 2, including $p=\infty$. For $k=2$ use the [disk result](disk.md) since there are at most two upper deviations. If $m=2$, $k\ge K_m$ already covers this.

Assume $k<K_m$. We will need the sharp bound
$$
 F_{2,k}(W)^2\le (r-1)/(2r). \tag{4}
$$
The full moment bound gives $(m-1)/(2m)$, which is larger. When $k=K_r$, the switch exponent already gives $F_{p_r,k}\le K_r^{1/p_r}/r$. Thus for all $1\le p\le p_r$,
$$
 F_{p,k}(W)\le K_r^{1/p-1/p_r}F_{p_r,k}(W)\le K_r^{1/p}/r.
$$
This includes (4) and completes the triangular case.

When $r\ge51$, (1) gives $R_{\rm PPT}^2=2r/(r-1)\le2.04$ at $q=2$. By the [squared norm 2.04 theorem](frobenius.md), every PPT orientation in this ball is separable. This proves (4) for the specified ranks. For $2\le p\le p_r$, $F_{p,k}$ is log convex in $1/p$, and $\log(K_r^{1/p}/r)$ is affine in that variable. The endpoint bounds therefore cover the interval. Together with (3) and the uniform rank-$r$ example this proves the range $1\le q\le2$.

For $q\ge2$ we have $\|X\|_{\rm F}^2\le k^{1-2/q}R_{\rm PPT}^2$ at the PPT radius. This proves the fourth row by the same theorem. Moreover the uniform rank-$r$ example gives
$$
 \begin{aligned}
 k^{1-2/q}R_{\rm PPT}^2
 &\le\frac{2r}{r-1}(k/K_r)^{1-2/q}\\
 &\le\frac{2r}{r-1}\frac{K_{r+1}-1}{K_r}
 =\frac{2(r+2)}{r-1}\le2.04\qquad(r\ge151).
 \end{aligned}
$$
Substitute $K_{151}=11325,\ K_{51}=1275$ and include the already settled range $k\ge K_m$ to obtain the dimension-independent thresholds.

## 4. Equality and splitting a mass

The [five-edge argument, Section 4](../five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) extends the following classification to every $k<K_m$.

**Theorem 3.** Let $k<K_m$ and suppose $r\ge51$ or $k=K_r$ or $k=2$. Every equality case in (4) is a pure partial transpose. Up to local unitaries the positive squared Schmidt coefficients are exactly the following lists.

* $r$ entries equal to $1/r$.
* Only for $k=K_{r+1}-1$, one may also split one entry $1/r$ into two arbitrary positive parts.

For $r\ge51$ place $X$ on the first $k$ negative directions of an equality witness, with eigenvalues $\mu_i/F_{2,k}^2$ there and zero elsewhere. Then $\|X\|_{\rm F}^2=2r/(r-1)$, $I+X$ is APPT and the witness pairing vanishes. The equality result of the [squared norm theorem](frobenius.md) gives a pure partial transpose. For $k=K_r$ equality in the argument at $p_r>2$ gives the same conclusion by the full moment theorem.

For $k=2$ with a single nonzero magnitude use [triangular equality](triangular.md) at $K_2$. When both are nonzero, take $X$ as above. The squared deviations sum to four. By [disk equality](disk.md), the eigenvectors can be taken to be the normalized antisymmetric vectors on pairs $12,13$. The same equality argument identifies the witness as a pure partial transpose.

It remains to classify the optimal mass assignments in the graph. Restrict to vertices of positive mass. Two nonadjacent vertices must have identical neighborhoods. Otherwise, for nonadjacent $a,b$ let $c$ be adjacent to $a$ alone among the two. Changing these masses in the direction $(1,-2,1)$ preserves their sum and gives a strictly positive quadratic coefficient in $\sum_{ij\in E} h_i h_j$, impossible at an interior maximum. The graph is therefore complete multipartite. If the part masses are $b_i$, the objective is $(1-\sum_i b_i^2)/2$, so there must be exactly $r$ parts of mass $1/r$ each. Starting with one vertex per part, adding one vertex costs at least $r-1$ edges and adding two costs at least $2(r-1)$. Since $k-K_r\le r-1$, only the stated possibilities remain. Conversely, each list attains equality by using just the corresponding graph.

For instance $r=51$ gives only the uniform list for $1275\le k\le1324$. At $k=1325$ a split is allowed with the same maximal truncated squared norm.
