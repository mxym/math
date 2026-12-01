# Multiplicity profile of smooth parts in an Erdős–Graham window

Research supplement with a complete written argument and exact finite checks; not independently reviewed. It adds multiplicity laws to the [mean and concentration note](https://github.com/mxym/math/blob/ecc93666b78c80271bfa9481f794ef7b431c72fb/research/distinct-smooth-parts-erdos-461/README.md). The earlier three-term mean and concentration results are not reproved here. Like that note, this is a complete-period result, not a pointwise lower bound for [Erdős problem 461](https://www.erdosproblems.com/461).

For integers $t\ge3$ and $m\ge1$, let $s_t(m)=\prod_{p<t}p^{v_p(m)}$, with strict prime cutoff. Put
$$
P=P_t=\prod_{p<t}p,\qquad V=V_t=\frac{\varphi(P)}P,\qquad A=A_t=tV.
$$
For an integer $n\ge0$ define $M_d=\#\{1\le i\le t:s_t(n+i)=d\}$ and $D_r=\{d\ge1:M_d\ge r\}$. Unless otherwise stated, expectation and probability use $n$ uniform modulo $P\operatorname{lcm}(1,\ldots,t)$. For $r\ge2$ all labels in $D_r$ are $d<t$, since $d$ must divide the difference of two positions. The displayed modulus is a period for these observables; no claim on the minimal period is needed.

**Theorem.**

1. For each fixed integer $r\ge2$, the finite measures
   $$
     \frac1A\,\mathbb E\sum_{d:M_d=r}\delta_{d/A}
   $$
   converge weakly on $(0,\infty)$ to the measure with density $e^{-1/z}z^{-r}/r!$. In particular
   $$
   \mathbb E|D_r|\sim \frac{A}{r-1},\qquad
   \mathbb E|\{d:M_d=r\}|\sim \frac{A}{r(r-1)}.
   $$
   These are averaged counts, not a claim that the fixed-$r$ multiplicity distribution of each random window converges in probability.
2. Uniformly for integers $2\le r\le A$,
   $$
    \mathbb E\left|D_r\mathbin{\triangle}[1,A/r]_{\mathbb Z}\right|
      \ll \frac{A}{r\sqrt r}+1.                         \tag{1}
   $$
   In particular, if $r\to\infty$ and $r=o(A)$, the relative symmetric difference tends to zero in probability. More strongly, for any $R=R(t)\to\infty$ with $R^2\le A$, outside a set of starts of complete-period proportion $O(R^{-1/4})$,
   $$
   \left|D_r\mathbin{\triangle}[1,A/r]_{\mathbb Z}\right|
        \ll R^{-1/8}\frac A r
        \quad\text{simultaneously for every integer }R\le r\le A/R. \tag{2}
   $$
   All constants in (1)–(2) can be taken absolute. This gives label-level agreement away from a small relative set, not just a count of the high-multiplicity labels.

There is also an exact finite transfer formula in terms of spans between cyclic reduced residues, given in section 2 below.

## 1. One-label reduction, variance and the Poisson window

For any $1\le d<t$ every prime dividing $d$ is included in $P$, so $s_t(n+i)=d$ exactly when $d\mid n+i$ and $( (n+i)/d,P)=1$. This predicate has period $dP$, which divides the indicated complete period. Write $t=kd+s$ with $0\le s<d$. First condition on $n\bmod d$; then the multiples of $d$ in the block yield $K=k$ or $k+1$ consecutive quotient positions, with respective probabilities $1-s/d$ and $s/d$. Indeed the length is one of these integers and its mean is $t/d$ by uniformity modulo $d$. If $n=a+dW$ with $0\le a<d$, then conditional on $a$ the quotient phase $W\bmod P$ is uniform because $n\bmod dP$ is uniform. Thus, conditional on each residue, the law of $M_d$ is the number $X_K$ of reduced residues modulo $P$ in $K$ consecutive positions at uniform phase.

Here is an elementary proof of the needed classical variance bound, included to make its uniformity transparent. For primes dividing $P$ write
$$
a_p=\frac{p(p-2)}{(p-1)^2},\qquad b_p=\frac{p}{(p-1)^2}.
$$
CRT gives the probability that positions separated by $h$ are both reduced as $V^2\prod_{p\mid P}(a_p+b_p\mathbf1_{p\mid h})$, including $h=0$. Expand by the subset of primes contributing the second term. For $e\mid P$, the number of ordered pairs $(i,j)\in[1,K]^2$ with $e\mid i-j$ is
$$
  \frac{K^2}{e}+e\,\{K/e\}(1-\{K/e\}).
$$
This follows by squaring the residue class occupancies, which are $\lfloor K/e\rfloor$ or one higher. The terms $K^2/e$ sum, after multiplication by the prime weights, to $K^2$ because $a_p+b_p/p=1$. Subtract $(VK)^2$ to obtain
$$
 \operatorname{Var}(X_K)=V^2\sum_{e\mid P}
 \left(\prod_{p\mid e}b_p\right)\left(\prod_{p\mid P/e}a_p\right)
 e\,\{K/e\}(1-\{K/e\}).                                    \tag{3}
$$
All terms are nonnegative, even at $p=2$. Since $e\{K/e\}(1-\{K/e\})\le K$ and $\prod_{p\mid P}(a_p+b_p)=1/V$, we get $\operatorname{Var}(X_K)\le VK$ for every $K$. This is the Hausman–Shapiro variance identity and the Montgomery–Vaughan upper bound in this notation.

Write $\lambda_d=A/d$. Taking the above mixture, using $\operatorname{Var}(K)\le1/4$, gives
$$
  \mathbb E M_d=\lambda_d,\quad
  \operatorname{Var}(M_d)\le\lambda_d+V^2/4,\quad
  \mathbb E(M_d)_2\le\lambda_d^2+V^2/4.                    \tag{4}
$$
For the last bound use the inequality for the variance and $\mathbb E(M_d)_2=\operatorname{Var}(M_d)+(\mathbb E M_d)^2-\mathbb E M_d$. In particular the last two upper bounds are $O(\lambda_d)$ and $O(\lambda_d^2)$ respectively, since $\lambda_d\ge V$ for $d<t$.

For fixed integer $j\ge1$, CRT gives the ordered factorial moment of $X_K$ as
$$
  V^j\sum_{\substack{1\le h_1,\ldots,h_j\le K\\\text{distinct}}}
       \prod_{p<t}\frac{1-\nu_p(\mathbf h)/p}{(1-1/p)^j},
$$
where $\nu_p$ is the number of occupied residues of the tuple mod $p$. If $VK$ stays in a fixed compact subinterval of $(0,\infty)$, Mertens gives $K\asymp\log t$. The omitted factors for $p\ge t$ then have $\nu_p=j$ uniformly, and their product is $1+O_j(1/t)$, the same for every tuple. A zero caused by a smaller prime is a zero in both versions. Gallagher's unconditional mean of the full singular series over ordered distinct tuples is $(1+o_j(1))K^j$. Consequently $\mathbb E(X_K)_j=(VK)^j(1+o_j(1))$ uniformly on the compact interval. For any $r\ge0$, upper and lower Bonferroni bounds for $\Pr(X_K=r)$ are given by consecutive truncations of $\sum_{j\ge r}(-1)^{j-r}\binom jr\mathbb E\binom{X_K}j$: for $X_K=x\ge r$ the corresponding alternating sum factors as $\binom xr$ times a truncation of $(1-1)^{x-r}$. For a fixed truncation the displayed factorial moment estimates apply uniformly. Letting the truncation length tend to infinity gives the Poisson probability, since the limiting series is absolutely and uniformly convergent for $VK$ in the compact interval. The two mixture lengths change $VK$ from $\lambda_d$ by at most $V=o(1)$. Thus, uniformly for $\lambda_d$ in any such compact interval,
$$
  \Pr(M_d=r)=e^{-\lambda_d}\frac{\lambda_d^r}{r!}+o(1)
$$
for each fixed $r$. No conjecture about primes in short intervals is used.

## 2. Exact transfer using higher spans

List the reduced residues as an increasing doubly infinite sequence $(a_j)$ satisfying $a_{j+\varphi(P)}=a_j+P$. For each index let
$$
 G_j=a_j-a_{j-1},\qquad S_{r,j}=a_{j+r-1}-a_j .
$$
If the first reduced residue strictly after the starting point is $a_j$, then the available distances to it are exactly $1,\ldots,G_j$. To see at least $r$ reduced residues in $K$ positions, the distance plus $S_{r,j}$ must be at most $K$. Hence, with $J$ uniform among the indices in one cycle,
$$
 \Pr(X_K\ge r)
 =V\,\mathbb E_J\big[(K-S_{r,J})_+-(K-S_{r,J}-G_J)_+\big].
$$
This argument allows $K$ to span multiple cycles. Both breakpoints are integers, so the expression is affine between each pair of consecutive possible lengths. Averaging the mixture for $M_d$ replaces $K$ by $t/d$ exactly. If $r\ge2$, $S_{r,J}\ge1$, so no summand with $d\ge t$ contributes. Defining
$$
 B(y)=H_{\lfloor y\rfloor}-\lfloor y\rfloor/y\quad(y>0),\qquad H_0=0,
$$
we have $\sum_{d\ge1}(t/d-S)_+=t B(t/S)$ for integers $S\ge1$. It follows that for every $r\ge2$,
$$
 \boxed{\quad
 \mathbb E|D_r|=A\,\mathbb E_J\!\left[
 B(t/S_{r,J})-B(t/(S_{r,J}+G_J))
 \right].\quad}                                                \tag{5}
$$
The gap and the forward span in (5) are taken at the **same** index $J$; replacing them by independent cyclic quantities would not give this identity.

## 3. Fixed multiplicities

For $d/A\in[\eta,L]$, where $0<\eta<L<\infty$ are fixed, the Poisson estimate of section 1 and a Riemann sum give the limiting density on that compact interval. For $d<\eta A$ there are at most $\eta A$ labels. For $d>LA$, (4) implies $\Pr(M_d\ge r)\ll_r (A/d)^2$ for $r\ge2$, giving a total $O_r(A/L)$; only $d<t$ need be counted, but one may extend this last bound to infinity. Letting $\eta\downarrow0$ and $L\uparrow\infty$ after $t\to\infty$ proves the asserted weak convergence and total mass convergence. The integral of the limiting density is
$$
 \frac1{r!}\int_0^\infty e^{-1/z}\frac{dz}{z^r}
 =\frac{\Gamma(r-1)}{r!}=\frac1{r(r-1)} .
$$
The same bounds apply to $\Pr(M_d\ge r)$, with limit $\Pr(\operatorname{Pois}(1/z)\ge r)$ on the compact intervals (subtract the first $r$ point probabilities from one). Integrating this last probability amounts, by Tonelli, to $\sum_{j=r}^\infty 1/[j(j-1)]=1/(r-1)$.

## 4. Growing multiplicities in one window

Put $U=A/r\ge1$. By (4), for every $d<t$ a Chebyshev bound with variance $O(A/d)$ is available; for all $d\ge t$ both the threshold event and its proposed ideal indicator are false. The expected symmetric difference in (1) is the sum of the probabilities of disagreement.

* For $d<U/2$, the mean is at least $2r$, so the failure probability is $O(1/\lambda_d)=O(1/r)$. Their total is $O(U/r)$.
* For $U/2\le d\le2U$, the mean is between $r/2$ and $2r$. Away from $d=U$, its distance from $r$ is $r|d-U|/d\ge r|d-U|/(2U)$. At each $d$ the error probability is then at most $\min(1,CU^2/[r(d-U)^2])$, taking the bound $1$ at zero distance. Summing this over integer $d$ is $O(U/\sqrt r+1)$: count the nearest integers up to distance $\max(1,U/\sqrt r)$ directly, and sum inverse squares outside.
* For $d>2U$ the mean is less than $r/2$, so Chebyshev gives $O(U/(rd))$, while the second factorial moment gives $O((U/d)^2)$ since $r\ge2$. Use the first up to $rU$, and the second beyond it, for a total $O(U\log(2+r)/r)$. This is $O(U/\sqrt r)$, with an absolute constant.

Together these prove (1). For (2), set $\eta=R^{-1/8}$ and choose a grid of integer thresholds in $[R,A/R]$, starting at $\lceil R\rceil$ and growing by increments $\lfloor\eta r\rfloor$ until the final threshold $\lfloor A/R\rfloor$ is reached; include the endpoint even if the final increment is shorter. There is nothing to show if this interval contains no integers. For large $R$, successive nonfinal grid points differ by a ratio between $1+\eta/2$ and $1+\eta$. At each grid point Markov's inequality and (1) bound the chance that the error exceeds $\eta A/r$ by
$$
 \ll\eta^{-1}(r^{-1/2}+r/A).
$$
Both terms sum geometrically, from opposite ends: the two sums over grid points are $O(\eta^{-1}R^{-1/2})$ and $O(\eta^{-1}R^{-1})$, respectively, including the possible extra endpoint. Thus the exceptional proportion is $O(\eta^{-2}R^{-1/2})=O(R^{-1/4})$. Both $D_r$ and $[1,A/r]_{\mathbb Z}$ are nested decreasing sets in $r$. Between two adjacent grid points, the symmetric difference is bounded by the sum of the two grid errors and the number of labels between the two ideal endpoints. The latter is $O(\eta A/r+1)=O(\eta A/r)$ since $A/r\ge R$. This proves (2).

## Provenance and checks

* Erdős and Graham formulate the uniform problem in [*Old and New Problems and Results in Combinatorial Number Theory*](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf), printed pp. 92–93. The earlier [mean and concentration note](https://github.com/mxym/math/blob/ecc93666b78c80271bfa9481f794ef7b431c72fb/research/distinct-smooth-parts-erdos-461/README.md) already contains the period and one-label transfer, the unconditional CRT Poisson input at the logarithmic window scale, and a single-gap identity for the total number of distinct labels. This supplement uses that input for the exact and asymptotic multiplicity profile, and separately uses an all-length variance bound for the growing multiplicity thresholds.
* P. X. Gallagher, [*On the distribution of primes in short intervals*](https://doi.org/10.1112/S0025579300016442), *Mathematika* 23 (1976), pp. 4–9, p. 5, equation (3), proves the unconditional singular-series average in the increasing-tuple normalization; its ordered version is also explicit in [Goldston–Pintz–Yıldırım, §3, Theorem 4](https://personal.science.psu.edu/rcv4/GPY01.pdf#page=12). Nearby classical reduced-residue spacing work includes [Hooley II](https://publi.math.unideb.hu/paper/2953) and the discussion in [Granville–Kurlberg](https://arxiv.org/abs/math/0412135). Here the Poisson law is used for a random starting phase among all residues. The variance identity (3) and bound are attributed respectively to [Hausman–Shapiro](https://doi.org/10.1002/cpa.3160260407) and [Montgomery–Vaughan](https://annals.math.princeton.edu/1986/123-2/p04); they are recorded in [Gorodetsky, §1.6.1](https://doi.org/10.1007/s00209-024-03601-w). Equation (3) is reproved here. No direct earlier exact smooth-label multiplicity profile or simultaneous high-multiplicity threshold was found in these and the checked problem sources; this is a limited literature comparison, not a priority assertion.
* Exact finite checks compared all label-count distributions for $3\le t\le10$, across 1,249,644 full-period windows and 44 pairs $(t,d)$. Separately checked 1,891 exact variance identities, for the 31 nonempty subsets of $\{2,3,5,7,11\}$ and every $0\le K\le60$. The cyclic-span transfer was checked on 902 triples $(t,r,K)$ and 726 label mixtures for $3\le t\le13$, including empty windows, wrapping cycles and unattainable thresholds. These checks cover finite identities, not the asymptotic statements.

The full-period averaging in every probabilistic statement is essential to the argument. The original uniform-in-start question is not settled here.
