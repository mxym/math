# The deficit after projections across every split of the multiplier coordinates

The fixed-shift estimate used in [Proposition 109](PrimeIncidenceRank.md) allows separated weights on the multiplier and the remaining variable. We use it at several factorizations of the **same** entries. We assume the cited [Karalis–Cleveland preprint F, Corollary 2.4 and Proposition 6.1](https://doi.org/10.5281/zenodo.24925514) at the shift 1. We do not use its large-shift version or a hypothesis about zeros.

**Proposition 110.** Fix $s\ge1$ and $A>0$. For all sufficiently large even $N$ put $L=\log N$, $S=\mathfrak S(N)$. Section 1 gives independent uniform finite coordinates $a_1,\ldots,a_s,h$, with each $a_i$ of size a fixed power of $L$ and $h$ of size $N$ divided by a fixed power of $L$. For each tuple write
$$
       a=\prod_{i=1}^s a_i,\qquad n=1+ah,\quad m=N-1-ah.
$$
Both integers are in the central third. Set
$$
 P=\Lambda_*(n),\quad Q=\Lambda_*(m),\quad
 X=P-F_w(n),\quad Y=Q-F_w(m),\quad G_{\rm grid}=\mathbb E PQ
$$
where $\Lambda_*(p)=\log p$ on primes and zero elsewhere, and
$$
               F_w(v)=c_w\mathbf1_{P^-(v)>w},\qquad
               c_w=\prod_{\ell\le w}(1-1/\ell)^{-1}
$$
for a fixed large power $w$ of $L$. The inner product and all norms below use counting **probability** on the product. Choose any sequence of $J\le L^A$ orthogonal projections $\Pi_i$ as follows.

* Choose any nonempty proper subset of the $s+1$ coordinates. On these coordinates take any orthogonal projection of rank at most $L^A$.
* Extend it by the identity on the remaining coordinates. The chosen subset and subspace may change arbitrarily from one step to the next and may depend on the original data and on all previous steps.

Put $\mathcal T=(1-\Pi_J)\cdots(1-\Pi_1)$. There is no commutation requirement. Then uniformly in these choices
$$
 \begin{split}
       \|X\|_2^2,\ \|Y\|_2^2 &= L+O(\log L),\\
       \|X-\mathcal T X\|_2 &\ll L^{-A-2},\\
       \langle\mathcal T X,\mathcal T Y\rangle
                   &=G_{\rm grid}-S+O(L^{-A}),\\
       \langle\mathcal T X,\mathcal T Q\rangle
                   &=G_{\rm grid}-S+O(L^{-A}).
 \end{split}                                                         \tag{1}
$$
In particular absence of central prime pairs forces the last two correlations, before dividing by the norms, to equal $-S+O(L^{-A})$ for **every** such sequence. This includes removing the leading singular directions of the current residual of $Y$ or $Q$ across any chosen split at each step.

Another consequence involves the slice rank of an array $B$. Here slice rank at most $u$ means $B$ is a sum of at most $u$ functions, each a product of a function of one coordinate and a function of all the others, with the singled-out coordinate allowed to vary. If $G_{\rm grid}=0$ then
$$
       \inf_{\operatorname{slice\ rank} B\le L^A}
             \|Y-B\|_2\ \ge\ (1-o(1))\frac{S}{\sqrt L}.              \tag{2}
$$
The same bound holds with $Q$ in place of $Y$. These are necessary conditions, with a relative lower bound only of size about $S/L$. They do not establish a small slice rank approximation. In this note the constants defining the grid depend on the desired power $A$.

## 1. Bands and the estimate on every split

Fix an integer $D>20A+100$, $w=L^{100D}$. As in [Proposition 109, Section 1](PrimeIncidenceRank.md#1-a-two-variable-estimate-with-arbitrary-separated-coefficients), take $ks$ prime intervals with
$$
 Z_j=L^{7^{j-1}B},\qquad (Z_j,(1+\xi)Z_j],\qquad
         (1+\xi)^{ks}<1.01,\qquad Z=\prod_{j=1}^{ks} Z_j .
$$
Partition the intervals into $s$ blocks of $k$ intervals. Within a block take all products of one prime from each interval, excluding primes of $N-1$. Use these products as the coordinate $a_i$. Take $h\in(H,3H/2]$ with $H=N/(3Z)$. Every product over a subcollection of blocks has a unique labelling and is coprime to $N-1$. For any subcollection containing $j$ intervals with product of lower endpoints $Z'$, the size of the set of products is $\asymp Z'/(\log L)^j$.

Use the parameters in Proposition 109, Section 1 but with $E=400D$ in F. Take $k$ large for that value, then $B>300D$ larger than the finitely many thresholds for $k,2k,\ldots,sk$. Any nonempty union of blocks yields an admissible family upon extending its prime intervals to $(Z_j,Z_j^2]$ and setting the unused multiplier weights to zero.

For any split of the full coordinates into two nonempty sets, write $u,v$ for arbitrary functions, bounded in modulus by 1, on the two sides. We claim
$$
                        |\mathbb E Xuv|\ll L^{-D}.                    \tag{3}
$$
Choose the side missing $h$ as the domain of $u$. Write $a=a'a''$ for the product on this side and its complement. In the Type II argument of Proposition 109 use multiplier $a'$, with its weight $u$ since the labelling is unique. Its cofactor $t=a''h$ has weight
$$
                    c(t)=\sum_{a''h=t}v(a'',h),\qquad |c(t)|\le\tau(t),
$$
retaining only the allowed values. Truncate at $\tau(t)\le L^{40D}$. The cost of the tail before dividing by the product-space size is at most
$$
        L^{1-40D}\sum_{a'}\sum_{t\ll N/a'}\tau(t)^2\tau(1+a't)
                         \ll NL^{11-40D}.
$$
Here the Type II remainder is bounded by $L\tau(1+a't)$. Apply Cauchy, $\tau^4\le\tau_{16}$, and the progression divisor bound of [Proposition 95, (5)](LogQuotientLower.md), valid as $a'$ is polylogarithmic. The sum of $1/a'$ is bounded. The product-space size is $\asymp N/(\log L)^{ks}$. For the remaining terms F applies after scaling $c$ by $L^{-40D}$, with the indicated saving $L^{-E/2}$ more than sufficient even after restoring the $L^2$ cost of the dyads and the second coefficient. The prime-power error is negligible by counting at most $O(\sqrt N L)$ values per full multiplier.

For the short part one cannot simply put $v$ outside the $a$-sum. Fix $a''$ first and apply the covariance estimate of [Proposition 95, (6)](LogQuotientLower.md#3-dispersion-of-the-short-sum-in-the-long-variable) to the distinct **full** multipliers $a'a''$, averaging over $h$. The squared norm of the $u$-weighted average of the short differences is
$$
          \ll L^{-10D}+L^6/\#\{a'\}\ll L^{-10D}.
$$
This is uniform in $a''$, since all full multipliers and their differences are below the roughness threshold $\exp(L^{.4})$. Now apply Cauchy in $h$ and average over $a''$. This proves (3) for every split.

## 2. Arithmetic normalizations on the unchanged tuples

At each fixed $a$, uniformly in the choice,
$$
 \begin{split}
   \mathbb E_h P=\mathbb E_h Q+O(L^{-D})&=1+O(L^{-D}),\\
   \mathbb E_h F_w(n),\ \mathbb E_h F_w(m)&=1+O(L^{-D}),\\
   \mathbb E_h F_w(n)Q,\quad \mathbb E_h PF_w(m),\quad
              \mathbb E_h F_w(n)F_w(m)&=S+O(L^{-D}).                  \tag{4}
 \end{split}
$$
For the first line prime progression estimates at the fixed log-power range apply since $(a,N-1)=1$ and $a/\phi(a)=1+O_{k,s}(L^{-B})$. For the integer averages in the other two lines use the same truncated exclusion as in Proposition 109, Section 2. Each slope is a unit at the sieve primes. There is one root for a single form and $\nu_\ell=1+\mathbf1_{\ell\nmid N}$ for the pair. The normalized pair factors are $(1-\nu_\ell/\ell)/(1-1/\ell)^2$.

For a prime on one side sieve the other by the prime progression argument there. The permitted fraction at $\ell$ is $1-(\nu_\ell-1)/(\ell-1)$, giving the same normalized pair factor. In detail the moduli are $ad$ with $d\mid\prod_{\ell\le w}\ell$, truncated at order $C\log L$ so that $ad=N^{o(1)}$. Maximal prime Bombieri–Vinogradov absorbs the log powers from $N/H$, the sieve constants and the classes by taking an arbitrarily high fixed precision. Bonferroni remainders in the models are $O(L^{-2D})$ for sufficiently large $C$. The factors omitted above $w$ contribute $1+O(L/w)$ by separating primes of $N$ and summing $O(1/\ell^2)$ elsewhere. Since $S\ll\log L$, this proves (4). Also $\mathbb E_h P^2,\mathbb E_h Q^2=L+O(1)$, while $PF_w(n)=c_w P$, $F_w(n)^2=c_wF_w(n)$ and likewise on the other side. Use $c_w=O(\log L)$.

Consequently (1) holds for the identity operator and $\|Q\|_2^2=L+O(1)$. No prime pair count has been evaluated in (4).

## 3. Simultaneous deletion of directions

Regard $X$ as a kernel across one split, using probability norms. Its operator norm is $O(L^{1-D/3})$. Indeed truncate both unit $L^2$ test functions at modulus $L^{D/3}$. The bounded part costs $O(L^{-D/3})$ by (3). Each discarded part has $L^1$ norm at most $L^{-D/3}$, so the remaining cost is $O(L^{1-D/3})$ by $\|X\|_\infty\ll L$. The same bound holds for the transposed kernel.

Expanding in an orthonormal basis of the chosen range therefore gives
$$
             \|\Pi_i X\|_2\ll L^{A/2+1-D/3}.
$$
For contractions $B_i=1-\Pi_i$ use
$$
              1-B_J\cdots B_1
                   =\sum_{i=1}^J B_J\cdots B_{i+1}(1-B_i).
$$
Thus $\|X-\mathcal T X\|_2\ll L^{3A/2+1-D/3}$. The same bound with a factor 2 holds for $X-\mathcal T^*\mathcal T X$ by applying the argument to the doubled sequence. Taking inner products against $Y$ or $Q$ and using Section 2 proves (1).

To see (2), project on each coordinate onto the span of all its singled-out factors in the given slice representation. Projections on different coordinates commute and the product of the complementary projections kills $B$. If $G_{\rm grid}=0$, (1) and Cauchy therefore give
$$
      S-O(L^{-A})\le\|\mathcal T X\|_2\|\mathcal T(Y-B)\|_2
                      \le (L+O(\log L))^{1/2}\|Y-B\|_2 .
$$
The number of projections is at most $s+1$. Use $Q$ in place of $Y$ for the second claim.

For comparison, deleting directions does not require that both variables have small operator norm. We have proved that estimate for $X$ at all cuts using the fixed shift 1. The conclusion about $Y$ uses only its second moment and the mixed inner product at the **exact sum** $N$.
