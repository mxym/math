# A first-prime subtraction uniform in a selected multiplier

Use the quantities $X_a,Q_\eta$ of [Theorem 45](FourPrimeVariance.md), $t_a=1-\log a/\log N$, $H_\eta=e^{-\gamma_E}/\eta$. Thus $X_a$ is the normalized count of primes $q,p$ with $aq+p=N$, and $Q_\eta$ counts ordered pairs of such representations with the same $a>1$ and different $q$. We use the same inputs [Lichtman, Propositions 3.2 and 5.2](https://arxiv.org/html/2309.08522v1#S5) as [Proposition 101](SelectedFourUpper.md).

**Proposition 108.** Uniformly in the even targets,
$$
 \limsup_{\eta\downarrow0}\limsup_{N\to\infty} Q_\eta/H_\eta < 3.457 . \tag{1}
$$
For
$$
 R_1(t)=\max(1-t,6t/5),\qquad
 R_2(t)=\max(1-t/2,2t/3),\qquad R=\min(R_1,R_2),
$$
the following stronger form holds on any fixed closed set $K$ where $R>.598$. At fixed $\eta$,
$$
       \sum_{a\in\mathcal A_\eta,\ t_a\in K}
                      \frac{(X_a-3.441)_+}{a}=o_\eta(1).              \tag{2}
$$
The proof keeps an arbitrary selection of $a$ during the subtraction. A bound for smooth angular sources alone would not justify the choice of the exceptional $a$ in (2).

The former coefficient in (1) was $3.59904$. To apply [Proposition 107](ResidualMarks.md) we would still need coefficient 1 with additive control of $Q_\eta-H_\eta$.

## 1. Level chosen from the length of the selected prime

Fix $.556\le d\le .598$ and take $K$ compact in $\{R>d\}$. In the sieve on the complement $N-aq$ set $X=N/3$, $z=X^\xi$ and use the construction in [Proposition 106, Section 1](CommonPrimeWeight.md). Make the following changes, using exact cubic comparisons. Write
$$
 E=.5558,\quad u=.1125,\quad h=.00005,\quad
 A_j=u+jh,\quad B_j=A_j+h,\quad 0\le j<1710,
$$
$$
 e_j=\min\left(d,\tfrac{1+A_j}2-.00001,\,
                         1-\tfrac{\theta+3B_j}{2}-.00001\right),
 \quad \theta=7/32,\qquad r_j=e_j-B_j .
$$
Keep only $j$ with $e_j>3B_j$. The upper base list runs to $X^u$ at level $X^E$. Each subtracted list has one marked prime $\ell\in(X^{A_j},X^{B_j}]$ and the residual lower list runs to $X^{B_j}$ at level $X^{r_j}$. The lists start above $z$. Use the true indicator of survival through $z$ with these lists. For all kept bands
$$
 E\le e_j\le d,\qquad 2<r_j/B_j<4 .
$$
Indeed $5B_j>(1+A_j)/2$ on this range. The smallest value of either affine level before the cap exceeds $E$. On rows coprime to $N$, all label primes may be restricted to primes missing $N$. Positivity follows exactly as for (4) there. In particular omitting bands is harmless since the true events removed are disjoint. The mark is a genuine prime factor of the number being sieved.

Define
$$
 \begin{split}
 C_d={}&\frac{2}{E}\left(1+\int_3^{E/u}
                     \frac{\log(v-2)}{v-1}\,dv\right)\\
      &-\sum_{j\ {\rm kept}}\frac{2}{r_j}
                  \log(r_j/B_j-1)\log(B_j/A_j).
 \end{split}                                                         \tag{3}
$$
We claim that (2) holds with this $K$ and $C_d$ in place of $3.441$.

## 2. The progression estimate for each list

Use the source $B(j')$, discrepancy $\Delta_{j'}$ and small label $c\le N^\omega$ of [Proposition 101, (3)](SelectedFourUpper.md), with arbitrary $|b_a|\le1$ on $K$, using $z=X^\xi$. We prove its (3) with each new list, including its absolute terms before collecting equal divisors. Write $e$ for $E$ or $e_j$.

Every descending list obeys the prefix inequalities
$$
                 \sum_{i<k}s_i+2s_k\le e
$$
for the lower endpoint logarithms $s_i$ of its dyadic prime ranges in base $N$. For marked terms this follows by inserting $\ell$ into the residual list. At an old position the prefix has increased by at most $B_j$. At the inserted position, if there is a predecessor of exponent $s$, use $s+2\log_N\ell\le 2s+\log_N\ell$. If the inserted position is first, $2B_j<e_j$ suffices. The lower list's own first square bound follows from $2B_j<r_j$. A repeated mark in the residual costs a power by counting multiples of $\ell^2$ on the physical side and summing $1/\phi$ over these multiples on the principal side. The source has at most divisor multiplicity. Split by the position of the mark and subdivide its dyads and the residual dyads at band endpoints, so the largest exponent belongs to $[A_j,B_j]$ up to $O(1/L)$. Use the Perron separations of Proposition 101 for the comparisons, retaining the chosen position and the original parity of the residual cubic tests. Thus the groupings below can be decided on the boxes before applying the progression bounds.

As there, dispose of lists of total exponent below $b_0=25/224$ by convolution Bombieri–Vinogradov. Expand the source prime by the same three-pair identity. A factor with exponent
$$
                  \epsilon_0\le v\le 1-e-\epsilon_0                    \tag{4}
$$
can be used as the Siegel–Walfisz variable. Keep the arbitrary $a$-selection in the other coefficient. For the base list the proof of Proposition 101, Section 2 applies verbatim with $E<249/448$. For the marked lists put the largest prime alone in group two, of exponent $s\in[A_j,B_j]+O(1/L)$. When $v\le e-s$, pack the suffix in groups one and three with capacities $v,e-s-v$ using the prefix inequalities. The last three left sides of Lichtman Proposition 5.2 in exponent form are bounded by
$$
             2e-s,\qquad 2e+3s+\theta,\qquad
                                 2e+3s+2\theta(e-2s).
$$
They lie strictly below $1,2,2$ respectively by the two affine levels and $e-2s<1/2$. The actual residue $N=3X$ contributes $\theta+o(1)$. For $v\ge e-s$, use the full list with capacities $v,e-v,0$. The corresponding bounds are
$$
             v+e,\qquad 5e-3v+\theta,\qquad
                                   (5-2\theta)e-(3-4\theta)v .
$$
Use (4) for the first, and monotonicity from $v=e-s$ for the other two. Decrease the first capacity by a small fixed amount, increasing its partner accordingly, and attach $c$ to the third group. All four inequalities are strict for sufficiently small $\omega>0$, chosen before $\xi$. This deals with (4).

In the absence of (4), every Möbius slot is short. Take $\epsilon_0$ sufficiently small relative to $\eta$ and the margin in $R>d$. The support $q\ge N^\eta/3$ ensures at least one long free slot, and $3(1-e-\epsilon_0)>1$ ensures at most two.

* Two long slots imply $t_a\ge2(1-e-\epsilon_0)-o(1)$. Then $1-t_a/2\le e+\epsilon_0+o(1)$, so $R_2(t_a)>d$ with a fixed margin forces $2t_a/3>e$ with a fixed margin. Their product has exponent at least $t_a-4\epsilon_0-o(1)$. Hence the modulus exponent $e+\omega$ is less than $(2/3-3\epsilon)(t_a-4\epsilon_0)$ for sufficiently small $\epsilon_0,\omega,\epsilon$. This is exactly the use of Proposition 3.2 in Proposition 101, Section 2.
* One long slot implies $1-t_a\le e+\epsilon_0+o(1)$. The condition on $R_1$ gives $1-t_a<1-5e/6$ with a fixed margin. Apply the Poisson and fourth-moment argument of [Proposition 101, Section 3](SelectedFourUpper.md#3-one-long-free-slot-with-a-possibly-large-multiplier) with two capacities $e/2,e/2$. The first exponent of (6) there is negative by this margin. The other three are bounded above, up to arbitrarily small losses, by $3e/2-1,\ 1-11e/6,\ -e/3$, all negative for $E\le e\le .598$. This argument only requires the prefix-square grouping, independent bounded group coefficients after separation and a small label $c$. It applies also to the marked lists.

The estimates give arbitrary log savings, with the small level $\omega$ fixed before $\xi$. This proves the required centered progression estimate.

## 3. Summing the subtractions

Take $0\le b_a\le1$. Majorize the prime indicator by the weight of Section 1 on unit rows, using $\log p/L\le1$. Keep the indicator of survival through $z$ until this point. Dropping the restrictions $q>N^\eta,(a,q)=1$ is allowed for this nonnegative weight. The added $q\mid N$ terms can also be ignored at power cost by the divisor bound. In the signed expansion replace the survival indicator by a small-prime upper sum. Its error is bounded by the difference of upper and lower fundamental-lemma sums times the sum of the absolute large list contributions. Section 2 applies to each of these terms. The total absolute harmonic cost of the large lists is $O(1/\xi)$ as in [Proposition 106, (5)](CommonPrimeWeight.md), so the normalized small-prime error is $O_A(\xi^{A-2})$ times the normalized source mass. The harmonic cost of excluding prime divisors of $N$ and of $aq$ from large labels and replacing $1/\phi$ there by $1/r$ for label $r$ is power-small at fixed $\xi,\eta$.

The principal term is now as in Proposition 101, Section 4 with the new signed list. By the dimension-one sieve calculation of [Proposition 106, (7)](CommonPrimeWeight.md), the upper base has ratio $3<E/u<5$ and each residual lower has ratio $2<r_j/B_j<4$. The mark gives its harmonic sum $\log(B_j/A_j)$. Thus (3) is an upper bound on the total model coefficient in the successive limits. We obtain
$$
       \limsup_N\sup_{0\le b_a\le1}\sum_{a:\,t_a\in K}
                      (b_a/a)(X_a-C_d)\le0
$$
at fixed $\eta$. Select the positive excess. The bound $C_{.598}<3.441$ below proves (2).

## 4. Combining the two ranges of distribution

Divide $[0,1]$ into 20000 equal cells, choosing a single cell for each endpoint. On a cell with closure $[l,r]$ the minima of $R_1,R_2$ are
$$
      m_1=\max(1-r,6l/5,6/11),\qquad m_2=\max(1-r/2,2l/3,4/7).
$$
Start with cap $2/\min(m_1,249/448)$ by Proposition 101. If possible, take the largest $d$ on the grid $.556,.55625,\ldots,.598$ **strictly below** both minima and also use (3), keeping the smaller cap. Denote the resulting upper step function (rounded up as below) by $C(t)$. The selected excess on all cells combined tends to zero at fixed $\eta$.

Use the measures $\pi,\nu$ of [Theorem 46](FourPrimeUpper.md), including $a=1$. At fixed $\eta$, $X_a\ll_\eta 1$, so
$$
    Q_\eta/H_\eta\le\int C(t)\,d\pi+o_\eta(1),\qquad
            \pi(J)\le\int_J C(t)\,d\nu+o_\eta(1)
$$
for any cell $J$. In the successive limits the mass of $\pi$ tends to 1, $\nu$ tends to Lebesgue measure, and $\pi$ tends to Lebesgue measure below $1/2$. The cell endpoints carry no limiting mass by the second inequality. For a reference constant $B$ we therefore have the upper bound
$$
    B+\int_0^{1/2}(C-B)_+\,dt
        +\int_{1/2}^1 (C-B)_+ C\,dt .                                \tag{5}
$$

The [integer calculation](check_selected.py) uses scale $10^{17}$ and the series for $2\operatorname{arctanh}((x-1)/(x+1))$ for $1\le x\le3$. All operations in the lower and upper sums are rounded outwards. After 18 terms the upper adds the geometric tail starting with exponent 37. The integrand of (3) increases since $1+1/(v-2)-\log(v-2)>0$ up to 5, so 16384 right rectangles suffice. The base upper is $5.00100036661319464$. Take $B=3.44010144846947999$, the computed upper for $C_{.598}$. In (5) the two integrals are less than $.008212$ and $.008504$ respectively, and the exact outward sum is below $3.457$. Run `python3 -B check_selected.py`. This verifies the scalar bounds. The progression inputs and their use in Sections 1–3 are analytic.
