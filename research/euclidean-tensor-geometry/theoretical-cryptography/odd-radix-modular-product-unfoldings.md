# Exact and approximate ranks of the two-digit modular product tensor

Fix an odd prime $\ell$ and an integer $N$ with $\ell\nmid N$. The four digit positions $u,v,x,y$ range over $\{0,\ldots,\ell-1\}$. Consider the finite tensor
$$
T(u,v,x,y)={\bf 1}\{(u+\ell x)(v+\ell y)\equiv N\pmod{\ell^2}\}.
$$
A two-against-two cut reshapes this array to a matrix without changing its entries. There are three such cuts of the **four digit sites**, up to transposition. Define $r_\epsilon(A)$ as the minimum ordinary rank of a real matrix $B$ satisfying $\|A-B\|_{\mathrm F}\le\epsilon\|A\|_{\mathrm F}$. This error is measured against the full, original matrix, with all its zero entries, and imposes no support constraint on $B$.

Let $K$ be the unique odd integer with $-\ell^2<K<\ell^2$ congruent to $4N\bmod\ell^2$. Define $D$ as the number of **ordered** positive pairs $(s,t)$ with $st=|K|$ and $s,t\le\ell-2$. Set $R=\ell-1$.

**Theorem.** For the low-against-high cut $(u,v)\mid(x,y)$,
$$
\operatorname{rank}(T)=R-D,\qquad
(1-\epsilon^2)R-D-1\ \le\ r_\epsilon(T)\
\le\ (1-\epsilon^2)R+5 \qquad (0\le\epsilon\le1).
$$
In particular $D\le \tau(|K|)=\ell^{o(1)}$ uniformly in $N$. The other two cuts are permutation matrices of size $\ell R$ after zero rows and columns are removed; for them $r_\epsilon(T)=\lceil(1-\epsilon^2)\ell R\rceil$.

There is also a nonnegative approximation bound in a different error model. Let $P$ be the probability matrix given by uniform mass on the $\ell R$ ones of a cut. For any nonnegative probability matrix $Q$ of the same shape with $\frac12\sum|P-Q|\le\epsilon$, its nonnegative rank is at least
$$
\frac{R}{2}\bigl(1-\epsilon-\sqrt{2\epsilon}\bigr)
$$
on the low-against-high cut, and at least $(1-2\epsilon)\ell R$ on each permutation cut. The first bound is positive when $\epsilon<2-\sqrt3$. Here nonnegative rank counts the number of nonnegative rank-one terms, not signed terms, and $Q$ may put mass outside the support of $P$.

## 1. The four-digit cuts and the duplicate rows

On the low-against-high cut there is one nonzero row for each $u\in\mathbb F_\ell^\times$, because the corresponding $v$ is the representative of $Nu^{-1}\bmod\ell$. Using the canonical integer representatives $u,v$, set $c=(N-uv)/\ell\in\mathbb Z$. The row in the column coordinates $(x,y)$ is the indicator of the affine line
$$
uy+vx=c\pmod\ell,\qquad y=-Nu^{-2}x+u^{-1}c\pmod\ell .
$$
Each row therefore has exactly $\ell$ ones, and each column is on at most $R$ of the row lines.

The equal-slope classes are the pairs $u,\ell-u$: two nonzero values have the same square exactly when they are equal or opposite. For the opposite row the lower digit pair is $(\ell-u,\ell-v)$, and its $c$ is $c+u+v-\ell$. Comparing the two intercepts, the row lines are equal if and only if $2c+u+v\equiv0\bmod\ell$, equivalently
$$
(2u-\ell)(2v-\ell)\equiv4N\pmod{\ell^2}.
$$
The product on the left is odd and has absolute value at most $(\ell-2)^2$. The residue $4N\bmod\ell^2$ is nonzero, so it has exactly two representatives in $(-\ell^2,\ell^2)$, one of them odd. Hence the product must be exactly $K$.

An unordered duplicate **row pair** corresponds to the two simultaneous choices of signs of $(2u-\ell,2v-\ell)$, whose magnitudes give one ordered factor pair $(s,t)$ of $|K|$. Conversely, for such an ordered pair choose $2u-\ell=s>0$ and $2v-\ell=\operatorname{sgn}(K)t$. The factors are odd, so these give valid digits, and reducing their product modulo $\ell$ gives $uv\equiv N$. The opposite row supplies the other sign choice. Swapping the two factors is generally a different row pair, since the operands are labeled. This proves the count $D$. The standard divisor bound gives $D\le \tau(|K|)=\ell^{o(1)}$ uniformly since $1\le |K|<\ell^2$.

For the cut $(u,x)\mid(v,y)$, every unit first operand determines exactly one second operand modulo $\ell^2$, and conversely. On the remaining cut $(u,y)\mid(v,x)$, each row with $u\ne0$ determines $v=Nu^{-1}\bmod\ell$ and then uniquely determines $x$ from $uy+vx=c\bmod\ell$. The reverse determination also holds. Thus the last two cuts have exactly one one in every active row and column and $\ell R$ such rows.

## 2. Rank and relative Frobenius error on the low-against-high cut

Remove the zero rows for this proof; doing so does not change the exact rank, and optimal approximation can always be taken to be zero on those rows. Call the remaining original matrix $A$, with $\|A\|_{\mathrm F}^2=\ell R$. Subtract the constant mean $1/\ell$ in each row to obtain $C$. For any two valid rows the centered inner product equals the uncentered intersection size minus one.

Different-slope lines intersect at exactly one point, so the Gram matrix $CC^\top$ splits into $2$-by-$2$ blocks. A duplicate block has diagonal and off-diagonal entries $\ell-1$, hence eigenvalues $2(\ell-1),0$. A distinct parallel block has diagonal $\ell-1$ and off-diagonal $-1$, hence eigenvalues $\ell,\ell-2$. Thus $CC^\top$ has precisely $D$ null directions, each a difference between two duplicate rows. Now $AA^\top=CC^\top+J$, where $J$ is the all-ones matrix of size $R$. Those null directions are also killed by $J$, and adding a positive semidefinite matrix introduces none. This proves the exact rank and shows every positive eigenvalue of $AA^\top$ is at least $\ell-2$.

For any $k$, the sum of the largest $k$ eigenvalues of $CC^\top$ is at most $k\ell+D(\ell-2)$, since only a duplicate block has an eigenvalue exceeding $\ell$. Adding $J$ increases that sum by at most $\operatorname{tr}J=R$, by the variational characterization as a maximum trace on a $k$-dimensional subspace. The rank-$k$ relative error bound requires capturing at least $(1-\epsilon^2)\ell R$ in those top eigenvalues, by [Eckart and Young](https://doi.org/10.1007/BF02288367). This gives the lower bound in the theorem, with the normalization of $A$, not $C$.

Conversely, each nonzero eigenvalue of $AA^\top$ contributes at least $\ell-2$. Thus the rank $\lceil(1-\epsilon^2)\ell R/(\ell-2)\rceil$ suffices unless using the entire rank $R-D$ is cheaper, which also suffices. The proposed rank is at most $(1-\epsilon^2)R+5$ for $\ell\ge3$. For a permutation cut every nonzero squared singular value equals one, giving the exact error formula there. In particular for fixed $\epsilon<1$ all three cuts require rank of order at least $\ell$, and the least of the three ranks is $(1-\epsilon^2)(\ell-1)+O(D+1)$.

An approximation represented as a tensor train in any order of the four sites has a middle bond at least as large as the rank of the associated two-site-versus-two-site unfolding: contracting all internal indices to either side of the bond is an ordinary matrix factorization through that bond. Frobenius error is invariant under the reshaping. The conclusion is for those four entire digit sites, not for arbitrary cuts obtained by splitting the digits into smaller sites.

## 3. Total variation with nonnegative rank

Write $E$ for the set of ones. A nonnegative rank-$k$ probability matrix $Q$ is a mixture
$$
Q=\sum_{i=1}^k w_i\,\alpha_i\otimes\beta_i,
\qquad w_i\ge0,\quad\sum_i w_i=1,
$$
where $\alpha_i,\beta_i$ are probability distributions on rows and columns. This follows by normalizing each nonzero rank-one term. Let $\delta_i$ be the probability outside $E$ of its product distribution; then $\sum_i w_i\delta_i=Q(E^c)\le\epsilon$.

For the low-against-high cut, consider one component $\alpha\otimes\beta$ with off-support probability $\delta\in(0,\frac12)$. Set $\theta=\sqrt{\delta/2}$ and call a row heavy if its support line has $\beta$-mass greater than $1-\theta$. The $\alpha$-mass of other rows is at most $\delta/\theta$. If all heavy rows have the same line, at most two such rows occur, and these two rows capture all but at most $\delta/\theta$ of the product distribution. If two heavy rows have distinct lines, the intersection of their supports has $\beta$-mass greater than $1-2\theta>0$. That intersection is a single column, which captures all but at most $2\theta$ of the product distribution. Empty rows are never heavy. For $\delta=0$, positive-$\alpha$ rows all have $\beta$-mass one on their lines, so the same choice captures the whole component. For $\delta\ge\frac12$ taking no rows or columns loses at most $1\le\sqrt{2\delta}$. This covers all cases: one can select at most two rows or one column with omitted component mass at most $\sqrt{2\delta}$.

Let $S$ be the union of the selected strips over all $k$ components. Then $Q(S^c)\le\sum_i w_i\sqrt{2\delta_i}\le\sqrt{2\epsilon}$. Under the uniform edge distribution $P$, any two rows have mass at most $2/R$, and any one column has mass at most $1/\ell$. Thus
$$
1-\epsilon-\sqrt{2\epsilon}\le P(S)\le \frac{2k}{R},
$$
where the first inequality uses total variation. This proves the claimed nonnegative-rank bound without assuming that $Q$ preserves the support.

For a permutation cut, label its matched active pairs with common indices. In a product component choose an active row index $i$ with maximum row mass $\alpha_i$. Its mass on all other matched entries is $\sum_{j\ne i}\alpha_j\beta_j\le \alpha_i\sum_{j\ne i}\beta_j$, the latter being off-support mass. Thus, omitting the at most $k$ matched entries chosen by the mixture, the remaining $E$ has $Q$-mass at most $\epsilon$ and hence $P$-mass at most $2\epsilon$. Uniformity of $P$ gives $k\ge(1-2\epsilon)\ell R$.

## Scope and references

[Mata Ali et al., §4.2](https://arxiv.org/html/2508.00907v2#S4.SS2) examine approximate compression in a binary multiplication tensor network. The tensor here instead isolates one two-digit modular relation at an odd prime radix and uses full-matrix Frobenius or normalized total-variation error, **not** the correctness of a selected output or scalar. The connection between unfolding ranks and tensor-train bonds is standard; see [Oseledets, Theorem 2.1](https://doi.org/10.1137/090752286). The specific assertions are the divisor-count formula for duplicate rows and the exact and approximate cut ranks proved above.

The final integer equality tensor can have a much smaller support: for $N$ the product of two distinct primes there are at most four ordered positive integer factor pairs in any digit box, and therefore at most four ones in that tensor. Its ranks are bounded by four, regardless of the modular intermediate. Nothing here forces a method to materialize or approximate that intermediate, or bounds the complexity of finding integer factors.

In an independent finite check, direct enumeration of the original modular predicate covered all 948 unit residues $N\bmod\ell^2$ for $\ell=3,5,7,11,13,17,19$. It checked the two permutation cuts, 100,968 row intersections, and the ordered-factor-pair count of duplicate rows for every residue.
