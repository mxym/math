# Sharp harmonic-mass threshold for unit sums with rough semiprime denominators

Research note with a written proof and author checks. This version has not received independent whole-proof review or external peer review. The unrestricted squarefree-semiprime Egyptian-fraction problem (#306) already has proofs by Tang and Li; the theorem here concerns the sharp simultaneous size constraints on *both* prime factors and their product.

For fixed $C>1$ and $D>2$, put
$
 \mathcal A(C,D)=\frac12\int_1^C\int_1^C
   \mathbf1_{\{s+t\le D\}}\frac{ds\,dt}{st}.
$
Let $\mathcal E_y(C,D)$ consist of $pq$ with different primes $p,q$, both in $(y,y^C]$, and $pq\le y^D$.

**Theorem.** If $\mathcal A(C,D)>1$, then for every sufficiently large real $y$ there is a finite set of distinct $n\in\mathcal E_y(C,D)$ with $\sum_n1/n=1$. If $\mathcal A(C,D)<1$, there is no such set for any sufficiently large $y$. No assertion is made on the exact boundary $\mathcal A(C,D)=1$.

Consequently the minimum permitted largest prime factor $P(y)$, when both prime factors of every denominator must exceed $y$, satisfies
$
 \lim_{y\to\infty}\frac{\log P(y)}{\log y}=e^{\sqrt2}.
$
Here there is no separate cap on the product, and one applies the theorem with $D=2C$. Likewise the least possible largest denominator $N(y)$, with the same lower constraint on prime factors and no separate upper bound on either factor, satisfies
$
 \lim_{y\to\infty}\frac{\log N(y)}{\log y}=D_*,
 \qquad \frac12\int_1^{D_*-1}\frac{\log(D_*-s)}{s}\,ds=1,
 \qquad D_*\approx6.16118.
$
For this statement take $C=D$; the integral is continuous and strictly increasing for $D>2$, tends from 0 to infinity, and so has exactly one such root. The displayed decimal is only illustrative.

## 1. Mass and a small removed range

The unrestricted reciprocal mass under the displayed two caps tends to $\mathcal A(C,D)$. The measure $\sum_{y<p\le y^C}p^{-1}\delta_{\log p/\log y}$ converges weakly to $\mathbf1_{[1,C]}ds/s$, by prime Mertens applied on fixed subintervals. The product measures therefore give the ordered pair count, since the diagonal boundary $s+t=D$ has limiting measure zero; remove diagonal prime squares of total weight $O(1/y)$ and divide by two. This proves the negative half of the theorem. The same argument applies after excluding finitely many fixed intervals in the exponent variable.

Assume $\mathcal A(C,D)>1$. Necessarily $C>e^{\sqrt2}>4$ by the full-square mass bound; also $D>4$, since $D\le4$ would force both exponents $\le3$ and give at most $\tfrac12(\log3)^2<1$. Choose $a>1$ close enough to 1, $0<g<a-1$ small, and $b=2a+g/2$, with
$
 b<\min(C,D-a-g,e^{\sqrt2}).
$
Take the prime row set $V=\{p:y<p\le2y^a\}$ and the test rows $W=\{p:y^a<p\le2y^a\}$. The full candidate column set consists of primes $y^{a+g}<u\le y^{\min(C,D-a-g)}$. For every large $y$, these are all above $V$, and every row–column pair has product at most $2y^{D-g}<y^D$. Every pair within $V$ also has product at most $y^D$. We retain pairs within the columns only when their product is at most $y^D$.

Taking the full column set removes from the limiting exponent region only vertices in $(a,a+g)$ and, if within the original range, in $(D-a-g,D-1]$, up to endpoint differences tending to zero. The maximal original eligible prime exponent is $\min(C,D-1)$. The lost product mass is $O_{C,D}(a+g-1)$, so by making $a-1,g$ small the remaining mass still has limit strictly greater than 1. On the other hand, with column cap $2y^b$ the mass is at most $\tfrac12(\log b)^2+o(1)<1$. Choose a fixed $\kappa>0$ small enough that the full retained limiting mass exceeds $1+3\kappa$ and $1+2\kappa<2$. Increase the column cap until the mass first reaches $1+\kappa$. Adding one column $u>2y^b$ adds at most $u^{-1}\sum_{y<p\le y^C}p^{-1}=O_{C,D}(y^{-b})$. Thus the resulting set $U$ contains the full test columns $U_0=\{u:y^b<u\le2y^b\}$, and the final edge set $\mathscr E$ on primes $V\cup U$ has reciprocal mass
$
 B=\sum_{e\in\mathscr E}w_e\in[1+\kappa,1+2\kappa],
 \qquad w_{\{p,q\}}=(pq)^{-1}.
$
In particular $\mathscr E$ contains every cross edge $V\times U$ and every pair inside $V$.

## 2. Fourier reduction and single-column separation

Choose every edge independently with probability $\theta=B^{-1}$, in a compact subinterval of $(0,1)$. The random reciprocal sum $T$ has mean exactly 1 and lies in $[0,B]\subset[0,2)$. Write $L=\prod_{p\in V\cup U}p$, $e(x)=\exp(2\pi i x)$, and
$
 \Phi(h)=\prod_{e\in\mathscr E}(1-\theta+\theta e(h w_e)).
$
Finite Fourier inversion gives $\Pr(T\in\mathbb Z)=L^{-1}\sum_{h\bmod L}\Phi(h)$. We show the numerator is at least $1-o(1)$. Since $T$ is then 0 or 1 and $\Pr(T=0)=(1-\theta)^{|\mathscr E|}=o(1/L)$, the required event has positive probability. To see the last estimate, $\log L\le C\log y(|V|+|U|)$, whereas $|\mathscr E|\ge |V||U|$ and both sizes grow faster than $\log y$.

We use
$
 |1-\theta+\theta e(x)|\le \exp(-c_0\|x\|^2)
 \tag{3}
$
with a fixed $c_0>0$, from the squared modulus and $\sin(\pi\|x\|)\ge2\|x\|$. For $h\bmod L$, its row labels $\xi_v=h\bmod v$ and column labels $\zeta_u=h\bmod u$ are all independent CRT coordinates. The cross-edge product of absolute factors in column $u$ is denoted $F_u(\xi,\zeta_u)$, and $S_u(\xi)=\sum_{\zeta_u\bmod u}F_u(\xi,\zeta_u)$. The within-side edge factors have modulus at most 1. Therefore upper bounds for sums of absolute Fourier terms can use only the cross-edge product, and then summing the column labels factors into $\prod_u S_u(\xi)$ on any fixed row pattern.

If two column labels differ by $s\not\equiv0\bmod u$, for each test row $w\in W$ the corresponding phases differ modulo 1 by $s\bar w/u$, where $\bar w$ is the inverse of $w\bmod u$. This follows by dividing the difference of the two CRT representatives by $w$. For a sufficiently small constant $c_1>0$, let $\Delta=c_1/\log y$. At most half the test rows can have $\|s\bar w/u\|\le\Delta$. Indeed, choose balanced $s$, and for each such $w$ take the representative $|t|\le\Delta u$ with $tw=s+ku$. There are $O(\Delta y^a+1)$ integers $k$; each nonzero $s+ku$ has size $O(y^{C+a})$ and hence only $O_{C,a}(1)$ distinct prime divisors exceeding $y^a$. Since $|W|\gg y^a/\log y$ by the PNT, take $c_1$ small and then $y$ large.

On the remaining at least half the rows, at least one phase of the pair has distance $>\Delta/2$ from an integer. By (3) the product of the two column weights is at most $\varepsilon_y^2$, where we may take $\varepsilon_y=\exp(-c_2 y^a/(\log y)^3)$ with fixed $c_2>0$. Thus at most one label has weight $>\varepsilon_y$. Moreover, if one label has distance $\le\Delta/2$ in every test row, every *other* label has weight $\le\varepsilon_y$, by applying (3) directly to its own phases on the same visible rows. We use this stronger conclusion even if the first label also has small weight. The separation is valid for every $u\in U$, with the large cap $y^C$ entering only in fixed constants.

## 3. Row disagreement controls the minor arcs

Call a row pattern coherent if it agrees with one integer $M$ with $|M|\le y^b$ in every row, and for any pattern let $t(\xi)$ be the least number of disagreeing rows over these choices of $M$. An agreeing $M$ is unique when it exists, because $\prod_{v\in V}v>2y^b$.

Fix any test column $u\in U_0$ and one label. For row $v$, let $J_v$ be the balanced integer representative of this pair's CRT class modulo $uv$. If $\|J_v/(uv)\|\le(8y^a)^{-1}$, then $|J_v|\le u/4$. All rows passing this test must share one integer representative, since their $J_v$ are congruent modulo $u$ and differ by less than $u$. Its absolute value is at most $u/4\le y^b/2$, hence it is allowed in the minimum defining $t(\xi)$. Thus at least $t(\xi)$ rows fail the test, also if none passes. This argument applies to every possible label. By (3), $F_u\le \exp(-c_3 t(\xi)y^{-2a})$ for these columns. At most one label is heavy by §2, so
$
 S_u(\xi)\le e^{-c_3 t(\xi)y^{-2a}}+y^C\varepsilon_y
       \le e^{-c_4 t(\xi)y^{-2a}}
 \quad(u\in U_0,\ t(\xi)\ge1)
$
for some $0<c_4<c_3$ and all large $y$. The last comparison is uniform because $1\le t(\xi)\le|V|\le 2y^a$, the exponential gap is at least a fixed positive multiple of $y^{-2a}$, and the added error is superpolynomially small. For every other column use just $S_u(\xi)\le 1+y^C\varepsilon_y$; their joint loss factor is at most $\exp(y^{2C}\varepsilon_y)=1+o(1)$.

The number of row patterns at minimum disagreement $t$ is at most $(2\lfloor y^b\rfloor+1)\binom{|V|}{t}(2y^a)^t$: choose a witnessing $M$, its disagreement rows, and their arbitrary labels. Since $|U_0|\gg y^b/\log y$ and $b>2a$, summing all $t\ge1$ bounds the incoherent contribution by
$
 (1+o(1))(2\lfloor y^b\rfloor+1)
 \sum_{t\ge1}\left(4y^{2a}\exp\!\left[-c_5 y^{b-2a}/\log y\right]\right)^t=o(1).
$
This weighted disagreement sum, rather than bounding all row patterns by their product modulus, permits $b$ to approach $2a$.

For a coherent row pattern with integer $M$, the matching label $\zeta_u\equiv M\bmod u$ has phase distance at most
$
 |M|/(uw)\le y^{b-2a-g}=y^{-g/2}
$
in every test row $w$ and every column $u\in U$. It is eventually $<\Delta/2$. Thus other labels contribute at most $y^C\varepsilon_y$ per column; summing choices with at least one mismatch is at most $(1+y^C\varepsilon_y)^{|U|}-1$ for this $M$. Summing over $O(y^b)$ choices gives $o(1)$. All frequencies not represented by an ordinary integer $|M|\le y^b$ have now been bounded by $o(1)$ in absolute sum, because all matching row and column labels give exactly $h\equiv M\bmod L$.

## 4. Full-edge major arcs, with unequal Bernoulli weights

Here the within-side edges are useful. Put $\sigma^2=\sum_{e\in\mathscr E}w_e^2$ and $K=(\log y)/\sigma$. The pairs of distinct primes in $(y,2y]\subset V$ give $\sigma\gg (y\log y)^{-1}$, while $\sigma\ll 1/y$ by summing $p^{-2}$ over all integers $p>y$. Also $w_{\max}\le y^{-2}$. In particular $K\ll y(\log y)^2=o(y^2)$.

Uniformly for real $x$ near zero, the analytic logarithm of the single-edge factor, equal to zero at $x=0$, has imaginary part $2\pi\theta x+O(|x|^3)$. This follows by Taylor expansion: the next term is real since the factor at $-x$ is its complex conjugate. For $|M|\le K$,
$
 \arg\Phi(M)=2\pi\theta M B
           +O(|M|^3w_{\max}\sigma^2)
       =2\pi M+O((\log y)^3 w_{\max}/\sigma)
       =2\pi M+o(1)
$
in a continuous argument. The per-edge arguments are legitimate because $K w_{\max}=o(1)$. Hence every such $\Phi(M)$ has nonnegative real part for large $y$; $\Phi(0)=1$.

For $K<|M|\le y^2/4$, no edge phase wraps, so (3) gives $|\Phi(M)|\le \exp(-c_0 M^2\sigma^2)\le \exp(-c_0(\log y)^2)$. For $y^2/4<|M|\le y^{2a}/4$, use pairs of distinct primes in $(2\sqrt{|M|},4\sqrt{|M|}]\subset V$. There are $\gg |M|/(\log y)^2$ such edges, with $|M|/(pq)\in[1/16,1/4]$. For $y^{2a}/4<|M|\le y^b$, take instead
$
 u\in (y^{a+g},2y^{a+g}]\subset U,\qquad
 v\in(2|M|/y^{a+g},4|M|/y^{a+g}]\subset V .
$
The second inclusion uses $a-g>1$ at its left endpoint and $b-a-g=a-g/2<a$ at the right; the first uses the retained column cap beyond $2y^b$. There are again $\gg |M|/(\log y)^2$ cross edges, each with $|M|/(uv)\in[1/8,1/2]$. The prime counts in these moving dyadic intervals are uniform by the usual PNT, since the smaller endpoints tend uniformly to infinity as powers of $y$ and logarithms are comparable to $\log y$. In the last two ranges (3) bounds each product by $\exp(-c_6|M|/(\log y)^2)$. All three tails summed over $O(y^b)$ frequencies are $o(1)$.

Thus $\Re\sum_{|M|\le y^b}\Phi(M)\ge1-o(1)$. Adding the minor-arc estimates proves the claimed Fourier positivity after subtracting the empty set. The product cutoff, the omitted prime interval, and the biased coin enter the proof at different stages; the changes jointly let this construction approach the mass boundary. For instance a single rectangular graph and a fair coin demand extra harmonic mass in the preceding frameworks. The proof even gives many representations: the probability of one fixed subset is at most $\max(\theta,1-\theta)^{|\mathscr E|}$, so the lower bound $\gg1/L$ for $T=1$ shows at least $\exp(c_{C,D}|\mathscr E|)$ subsets for some $c_{C,D}>0$ and large $y$.

## 5. Attribution and limitations

- [Yuren Tang, Lean proof of Erdős #306, v0.0.3](https://github.com/Yuren-Tang/erdos-306) and [Shisheng Li, Unit fractions with semiprime denominators, Theorems 1.1 and 3.1 and §§5–9](https://arxiv.org/pdf/2609.32140) are the direct antecedents: finite Fourier inversion in CRT prime coordinates, coherence, and column separation via the divisor bound. Li's displayed theorem does not constrain all factors to exceed $y$, has a fixed small prime anchor, and uses a single bipartite graph with one narrow column scale for a small target. The present proof expressly reuses the framework; weighted Hamming disagreement, a movable Bernoulli mean, low test columns versus all columns, and all permitted within-side edges with separate frequency damping are the changes that reach the harmonic boundary.
- [Croot, On a coloring conjecture about unit fractions](https://annals.math.princeton.edu/2003/157-2/p04) is a broader antecedent of Fourier positivity under a total-mass cap and removal of the empty subset, but his smooth-denominator result does not specialize to this two-prime layer (one of the two prime factors is at least the square root of its denominator).
- Directed searches did not locate the two-cutoff phase boundary or the two limits stated here. No absolute priority claim, no fixed rational with a small prime in its reduced denominator can be represented under the all-large constraint, and no statement on equality at the mass boundary is used.
