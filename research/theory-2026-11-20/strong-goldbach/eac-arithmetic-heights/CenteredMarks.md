# A variance bound from simultaneously centered prime factors

Use [Theorem 45](FourPrimeVariance.md) throughout. In particular $N$ tends to infinity through even integers, $L=\log N$, $W=w^2$ is fixed and symmetric on the central third, $M=M_w=SN\int W/L^2$, and
$$
 X_a=\frac aM\sum_{q,\,p=N-aq\ \mathrm{prime}}
                      W(aq/N)\frac{\log q\log p}{L^2}.
$$
Here $q$ is prime, $q>N^\eta$, $(aq,N)=(a,q)=1$, and $a\in\mathcal A_\eta$ is squarefree with prime factors $>N^\eta$ and $a\le N^{1-\eta}$. Write $g_N=X_1$. Both $V_\eta=\sum_{a>1}(X_a-1)^2/a$ and the off-diagonal four-prime statistic $Q_\eta$ of that note omit $a=1$.

**Proposition 100.** On any sequence with $g_N\to g$ finite,
$$
 \begin{aligned}
 \liminf_{\eta\downarrow0}\liminf_N V_\eta
   &\ge 1.007(1-g)^2,\\
 \liminf_{\eta\downarrow0}\liminf_N (Q_\eta-e^{-\gamma_E}/\eta)
   &\ge 1-2g+1.007(1-g)^2 .
 \end{aligned}                                                     \tag{1}
$$
Thus absence of central prime pairs forces the second lower bound to be at least $2.007$. The previous value was $2.000014$. We use [Lichtman, Propositions 3.2 and 5.2](https://arxiv.org/html/2309.08522v1#S5), including the uniformity in the residue. No hypothesis about a zero-free half-plane is needed. We do **not** have the upper bound $<2.007$ for the iterated lower limit on such a sequence.

## 1. Which prime factors can be used together

Set $h=.06$. A box has $r\in\{3,4,5\}$ labelled exponent intervals $I_i\subset (h,.34]$ and one number $0<U\le h$. Write $y_i=\sup I_i$ and require $\sum_i y_i\le1/2$. We impose the following finite covering condition. For every $0<v\le 1/3$, distribute the $r+1$ lengths
$$
                         y_1,\ldots,y_r,U
$$
among three labelled groups of totals $a,b,c$ (empty groups allowed), so that, with $\theta=7/32$,
$$
 \begin{aligned}
 a&<v, & 2v+b+2c&<1,\\
 v+a+5b+2c+1.001\theta&<2, &
 (1+2\theta)v+a+(5-2\theta)b+(2+2\theta)c&<2 .
 \end{aligned}                                                     \tag{2}
$$
The assignment may depend on $v$. The boxes below cover a right neighborhood of zero using $a=0$ with strict margins in the last three inequalities at zero. Shrinking any lengths, keeping the same assignment, preserves the inequalities.

Let $\psi$ be smooth, constant near zero and zero before reaching $U$ from the left, with the regularity in [Theorem 20](BothComposite.md). We allow an arbitrary constant at zero. Write $S_\psi(n)=\sum_{d\mid n}\mu(d)\psi(\log d/L)$. For $B\subseteq\{1,\ldots,r\}$ let $D_B(n)$ count injective choices of primes $\ell_i\mid n$, $\log\ell_i/L\in I_i$, $i\in B$, with $D_\varnothing=1$. Then
$$
 \frac1M \sum_{\substack{p\ \mathrm{prime},\ n=N-p\\(n,N)=1}}
 W(n/N)\frac{\log p}L\,D_B(n) S_\psi(n)=o(1).                        \tag{3}
$$

Indeed the moduli are $d\prod_{i\in B}\ell_i$. The two kinds of factors are disjoint since $d\le N^U$ and $\ell_i>N^h$. Require every factor to be coprime to $N$. Dropping $p\mid N$ costs $N^{o(1)}$ in the unnormalized sum. If any label is omitted, the total exponent is strictly less than $1/2$, and ordinary prime Bombieri–Vinogradov suffices. For all labels present use (2) as follows.

* Use the prime-source decomposition in [Lichtman, proof of Theorem 1.7 in §3](https://arxiv.org/html/2309.08522v1#S3) on scale $x=N/3$. Retain roughness above $z_0=x^{1/(\log\log x)^3}$ before expanding the von Mangoldt function by Heath-Brown with three pairs of slots. Proper powers cost $O(N^{1/2+o(1)})$ after summing the modulus weights by divisor multiplicity. The residue $N$ is $<x^{1+\epsilon}$ for every fixed $\epsilon>0$ eventually.
* A slot of dyadic length $x^v$ with $\delta\le v\le 1/3+\delta$ is used as the first convolution variable of Proposition 5.2. Take $\delta$ small depending on the finite cover. The strict cover extends past $1/3$ and gives a positive uniform margin on this compact interval. Choose the $\epsilon$ of that proposition sufficiently small afterwards. Equations (2) imply its four conditions, allowing dyadic factors and the constant $N/x=3$. Each group coefficient is an independent convolution, bounded in terms of $r,\psi$ by unique factorization. The $d$ slot is recovered from the small primes. To make the groups independent allow repeated large primes in the product modulus temporarily. Such moduli have harmonic mass $O(N^{-h}\log N)$ by summing over square divisors, so integer progression counts and the principal terms both give $O(N^{1-h+o(1)})$. Only distinct labels are counted in (3).
* The chosen slot has the auxiliary coprimality Siegel–Walfisz property, and the complementary divisor-bounded coefficient can be trimmed at a sufficiently large log power. The details for these same slots are in [the angular estimate, §2](../AngularPrimeDomination.md#2-the-true-source-and-the-uniform-progression-hypotheses). In particular the roughness restriction on a free or Möbius slot is retained. For trimming, bound the sum over moduli at source integer $j$ by a fixed divisor power of $N-j$ on the physical side and a log power on the principal side. Cauchy and fixed divisor moments absorb the exceptional coefficient tail to arbitrary log accuracy. Smooth central product weights separate by Mellin inversion with rapidly decaying tails.
* If there is no medium slot, all Möbius slots are short. One long free slot has length $\gg x^{1-5\delta}$ and can be summed by Lemma 3.4 of the same paper. With two long slots use Proposition 3.2 there, since the other slots have product $\ll x^{4\delta}$ and all moduli are $\le N^{.56}$. These are the two remaining cases of the cited proof of Theorem 1.7, with bounded weights on the moduli. There cannot be three slots above $x^{1/3+\delta}$.

This gives a total progression error $O_A(NL^{-A})$ for every fixed $A$. In the principal term the coprimality of the central prime to the modulus is automatic. The sum over $d$ factors off as
$$
       \sum_{(d,N)=1}\frac{\mu(d)}{\phi(d)}\psi(\log d/L)
                        \ll_{\psi,A} L^{-A}
$$
by [Theorem 20, (4)](BothComposite.md). The other harmonic sums are bounded by Mertens. This proves (3).

## 2. Removing lower-order contributions from the marked test

Let $\lambda_T$ be the sum of the measures $dt_1\cdots dt_{k-1}/(k!\prod_i t_i)$ on lists of positive entries of total $T$, including mass $1/T$ in rank one. Write $\lambda=\lambda_1$. Use the alternating subset sum $J_{\mathbf t}$ of [Theorem 45, §1](FourPrimeVariance.md#1-an-identity-for-projecting-the-deficit). We need its two identities at $T>0$,
$$
 \int J(f)\,d\lambda_T=-f'(0),\qquad
 \int J(f)J(g)\,d\lambda_T=\int_0^T f'(v)g'(v)\,dv.                \tag{4}
$$
They follow by scaling and polarization of (6) there.

For each $r$ choose a finite disjoint union $\mathcal E_r$ of boxes, invariant under permutations with $U$ also invariant. Put
$$
  d\nu_r(\mathbf x)=\frac1{r!}\prod_{i=1}^r\frac{dx_i}{x_i},
  \qquad s=\sum x_i,\qquad w_{\mathbf x}=(s+U-1/2)_+.
$$
On each box use $\psi_{\mathbf x}(u)=(U-\max(u,1/2-s))_+$ for $u\ge0$. Start with smooth tests constant near zero, identical on each of a finite number of smaller boxes. We pass to these displayed functions only in the limiting inner products. Define
$$
 C_r(\mathbf t)=\frac1{r!}\sum_{B\subseteq[r]}(-1)^{|B|}
 \sum_{\iota:B\hookrightarrow[k]}
 \int_{\mathbf x\in\mathcal E_r}
        J_{\mathbf t}(\psi_{\mathbf x})
        \prod_{i\in B}\delta_{t_{\iota(i)}}(dx_i)
        \prod_{i\notin B}\frac{dx_i}{x_i}.                          \tag{5}
$$
Thus each matched slot is evaluated at a separate actual prime factor. All unfilled slots are integrated. Every matched entry exceeds $h$, so removing matched entries from $\mathbf t$ has no effect on the subset sum in (5).

Use the list $\mathbf t(a)$ of Theorem 45, with final coordinate $1-\log a/L$. For fixed smooth tests as above,
$$
 \lim_{\eta\downarrow0}\limsup_N
 \left|\sum_{a\in\mathcal A_\eta}\frac{(X_a-1)C_r(\mathbf t(a))}{a}\right|=0 .
                                                                    \tag{6}
$$
Indeed (3) applies after integrating out the unfilled slots. There are at most $1/h$ possible distinct large factors in a central integer. The absolute bounds of Theorem 20 therefore still allow removal of nonsquarefree integers and of factors $\le N^\eta$ at normalized cost $O_\psi(\eta)+o_\psi(1)$. Insert $\sum_{q\mid n}\log q/L=1+O(1/L)$ as in Theorem 45. Replacing $\log q/L$ by the final coordinate of $\mathbf t(a)$ causes $o_\eta(1)$ error. At fixed $\eta$ only finitely many ranks occur. For the interval endpoints use $X_a\ll_\eta 1$ by [Theorem 46, (3)](FourPrimeUpper.md) and (4) of Theorem 45 on shrinking neighborhoods of the boundary, taking fixed widths first. Rank one avoids every endpoint. This proves that the $X_a$ term tends to zero in (6).

For the ordinary harmonic term use (4) of Theorem 45 and then (4) above. Removing the matched slots leaves total $1-\sum_{i\in B}x_i\ge1/2$. The integral of the remaining $J(\psi_{\mathbf x})$ is zero since $\psi_{\mathbf x}'(0)=0$. The factor from choosing labelled entries cancels the corresponding ratio of factorials in $\lambda$ and leaves $dx_i/x_i$ for each matched slot. Absolute convergence follows from (4) and the absolute first-moment argument of Theorem 45, §2, with a bounded number of choices of large entries. This gives (6).

Let $F(v)=(1-2v)_+$ on $v\ge0$ and $A=J(F)$. Use smooth strict approximations as in Theorem 45, §3. Equations (5)–(6) of that note give (6) above with $A$ in place of $C_r$ before passing to the ramp. In the limiting geometry,
$$
  A((1))=1,\quad \|A\|_2^2=2,\quad
  C_r((1))=m_r:=\int_{\mathcal E_r}w_{\mathbf x}\,d\nu_r,\quad
  \langle A,C_r\rangle=0 .                                         \tag{7}
$$
Only unfilled slots contribute at the prime atom. To see orthogonality write $\tau_x F(v)=F(v+x)$. For matched $B$ remove the matched entries in both factors. This changes the test $F$ to $\prod_{i\in B}(1-\tau_{x_i})F$. The upper limit in the second integral of (4) is at least $1/2$, larger than the support of $\psi_{\mathbf x}'$. Summing with the signs in (5) leaves $\tau_s F$. Its derivative has disjoint support up to endpoints from $\psi_{\mathbf x}'=-\mathbf1_{(1/2-s,U)}$. This proves (7).

## 3. Exact covariance and the cost of mixing parities

Put $n_r=\nu_r(\mathcal E_r)$. For two ranks $r,j$ and two lists $\mathbf x,\mathbf y$ of marks with respective sums $s,t$ we claim
$$
 \langle C_r,C_j\rangle=\mathbf1_{r=j}m_r-
  (-1)^{r+j}\iint_{\mathcal E_r\times\mathcal E_j}
      \int_{1-s-t}^\infty\psi_{\mathbf x}'(v)\psi_{\mathbf y}'(v)\,dv\,
         d\nu_r(\mathbf x)d\nu_j(\mathbf y).                         \tag{8}
$$
Expand both copies of (5). Classify terms by the partial bijection of slots which use the **same** actual entry. Remove the union of the actual entries. The residual total $R$ is $1$ minus the sum of the removed entries counted once. Every removed entry exceeds $h$, so both residual tests in (4) are unchanged. A term with no residual entries would require two disjoint complete assignments each of sum $1/2$, a null set on the original simplex. For positive residual total the factorial cancellation described after (6) gives one copy of $dx/x$ for each distinct removed entry. Each shared pair has positive sign and uses one common variable in the two box conditions.

First replace the upper limit $R$ of (4) by infinity. The result no longer depends on whether **any slot outside the partial bijection** is filled or integrated. The two choices have opposite signs and cancel. Only complete bijections survive. They require $r=j$. There are $r!$ choices, cancelling one of the two prefactors, and the integral is $\int w_{\mathbf x}\,d\nu_r$ by symmetry of the boxes and $\int|\psi_{\mathbf x}'|^2=w_{\mathbf x}$.

For the correction, if even one slot is unfilled, or a pair is shared, then $R\ge 1-s-t+h\ge h$. No correction arises in those cases. For disjoint complete assignments $R=1-s-t$, and the sign of the omitted tail is exactly the second sign in (8).

For precision on the limiting procedure, subdivide boxes symmetrically into smaller boxes, choose the lower endpoint of the derivative interval from the smallest sum in each subbox, and approximate the interval indicator from within by smooth functions between zero and one supported strictly inside the interval. A convolution on a slightly shrunken interval with the kernels of Theorem 20 suffices. Integrate the negative derivative from infinity to obtain the test, flat near zero, and extend smoothly to the left. For each finite choice all first moments are used **before** taking this refinement limit. The covariance calculation for the smooth tests gives $\int |\psi'|^2$ on the diagonal. The integrals converge to (7)–(8) by bounded convergence on the finite mark measures, and by convergence of the approximating derivatives of $F$ in $L^2$. In the calculation before cancellation all shared-slot integrals are also finite, since each slot is $>h$ and (4) with Cauchy bounds the absolute residual product independently of $R>0$.

Set $C_o=C_3+C_5$, $C_e=C_4$, and use $m_o=m_3+m_5$, $n_o=n_3+n_5$ and $m_e=m_4,n_e=n_4$. For nonnegative $c_o,c_e$, (8) gives
$$
 \|c_o C_o+c_e C_e\|^2
       \le c_o^2 m_o(1+n_e)+ c_e^2m_e(1+n_o).                       \tag{9}
$$
Indeed terms of the same parity only decrease the squared norm. Bound the mixed integrand by $2c_oc_e\psi_{\mathbf x}'\psi_{\mathbf y}'\le c_o^2|\psi_{\mathbf x}'|^2+c_e^2|\psi_{\mathbf y}'|^2$.

Take $c_o=1/(1+n_e)$ and $c_e=1/(1+n_o)$, and put $m'=c_om_o+c_em_e$. For $P=A+2(c_oC_o+c_eC_e)$,
$$
            P((1))=1+2m',\qquad \|P\|^2\le 2+4m'.                    \tag{10}
$$
Use (6) for the smooth versions of $P$, remove $a=1$ and apply Cauchy on $a>1$ with measure $1/a$. Use (4) of Theorem 45 for the second moment of the test. First take the two lower limits of (1), then refine and smooth as above. With $p_0=P((1))$ this gives
$$
      \left(\liminf_{\eta\downarrow0}\liminf_N V_\eta\right)
          (\|P\|^2-p_0^2)\ge (1-g)^2p_0^2 .
$$
If the lower limit is infinite the conclusion is immediate without this product. In the finite case (10) gives a factor of at least $(1+2m')/(1-2m')$ on $(1-g)^2$ since $m'<1/2$ by the elementary box bounds below. The last identity of Theorem 45 now yields the corresponding inequality for $Q_\eta$.

## 4. Integer certificate for the boxes

Run [check_centered_marks.cpp](check_centered_marks.cpp) with the command at its top. The following are outward-rounded bounds.

| $r$ | grid denominator $d$ | accepted sorted boxes | $10^{12}m_r$ at least | $10^{12}n_r$ at most |
|---:|---:|---:|---:|---:|
| 3 | 1800 | 971922 | 927680789 | 55581311954 |
| 4 | 1000 | 4864597 | 842121764 | 32402931772 |
| 5 | 500 | 638052 | 73584104 | 2824511599 |

Here a sorted box has intervals $((x_i-1)/d,x_i/d]$ with nondecreasing integer $x_i$ and $\sum x_i\le d/2$. Include all its distinct permutations. For the last length try integers $q$ with $U=q/d\le h$. Only boxes with a tested successful $q$ and $2(\sum x_i+q)>d+r$ are used. The search need not be exhaustive.

In integer units let $(a,b,c)$ now denote sums of the $x_i$ and $q$ assigned to each group. Each assignment certifies the open interval for $46dv$ with left endpoint $46a$ and right endpoint
$$
 \min\{23(d-b-2c),\ 46(2d-a-5b-2c)-10d-\lceil .08d\rceil,\
                      32(2d-a-5b-2c)-14(c-b)\}.
$$
These are (2) rounded inward, using $46\cdot1.001\cdot7/32<10.08$. The program keeps the greatest right endpoint at each left endpoint and checks strict overlap all the way from zero past $46d/3$. Discarding candidate assignments can only remove boxes.

If $b_j$ are the multiplicities of repeated intervals in a sorted box, the upper contribution to $n_r$ and lower contribution to $m_r$ are
$$
  \frac{1}{\prod_j b_j!\prod_i(x_i-1)},\qquad
  \frac{2(\sum x_i+q)-d-r}{2d\prod_j b_j!\prod_i x_i}.
$$
For the lower bound use the minimum density and integrate the affine part of $w_{\mathbf x}$ over the box, using $z_+\ge z$. The program rounds each term outwards on scale $10^{24}$. Denominator products before multiplication by $2d$ are at most $5!\cdot612^5<2^{64}$. The number of sorted boxes of each rank is at most $612^5$, each scaled contribution at most $10^{24}$, so even this crude bound fits the unsigned 128-bit accumulators. The displayed table gives
$$
 m_o\ge .001,\quad m_e\ge .000842,\quad n_o\le .060,\quad n_e\le .034 .
$$
Thus $m'\ge (.001/1.034)+(.000842/1.060)$, while $m'\le h(n_o+n_e)$. These bounds prove $(1+2m')/(1-2m')>1.007$, completing (1).
