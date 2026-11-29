# Short signed integer realizations on the square-moment lattice

This note gives a deterministic constructive lemma for integer moments on square nodes, followed by a bounded-degree application to a classical number-theoretic representation. The application examines what can and cannot be inferred by treating unknown Hurwitz class numbers as weights. It is not a general integer factorization algorithm or a complexity lower bound for unrestricted algorithms.

## 1. Exact lattice and low-mass realization

For integers $B\ge D\ge 1$ define the lattice
$$
\Lambda_D(B)=\operatorname{span}_{\mathbf Z}
\{(1,r^2,\ldots,r^{2D}):0\le r\le B,\ r\in\mathbf Z\}.
$$
Define
$$
g_0=1,\qquad g_s=(2s)!/2\ (s\ge1),\qquad
Q_s(t)=\prod_{j=0}^{s-1}(t-j^2),\qquad Q_0(t)=1.
$$
If $Q_s(t)=\sum_j q_{s,j}t^j$, then $b=(b_0,\ldots,b_D)\in\mathbf Z^{D+1}$ belongs to $\Lambda_D(B)$ if and only if
$$
\sum_{j=0}^s q_{s,j}b_j\equiv0\pmod{g_s}
\qquad(0\le s\le D).                                                \tag{1}
$$
In particular the lattice is independent of $B$ once $B\ge D$.

**Constructive bound.** Given a vector passing (1), one can compute signed integer weights $w_r$ on the same range with
$$
\sum_{r=0}^B w_r r^{2s}=b_s
\qquad(0\le s\le D),                                                \tag{2}
$$
writing $r^0=1$ also at zero. The algorithm takes time polynomial in $D$, the binary length of $B$, and the bit lengths of the entries of $b$. It produces at most $O(D^2\log(2B))$ listed support entries before combining duplicates. For each fixed $D$, their total variation is bounded by
$$
\sum_r |w_r|
\ll_D (1+\|b\|_{B})\log(2B),
\qquad
\|b\|_{B}=\max_{0\le s\le D}|b_s|/B^{2s}.                           \tag{3}
$$
A lattice basis on the first $D+1$ nodes alone does not give (3): its integer coefficients can grow with the unscaled highest moment. The purpose of the larger, still short support is to control the coefficient sizes relative to the natural scale of each moment.

**Lattice proof.** For $r\ge0$, the usual convention makes the following formula integral:
$$
Q_s(r^2)/g_s=\binom{r+s}{2s}+\binom{r+s-1}{2s}\qquad(s\ge1).
$$
For $r<s$ both sides vanish. Otherwise the numerator is $r(r+s-1)!/(r-s)!$, and the equality follows by putting the two binomials over a common denominator. The evaluation array $Q_s(r^2)/g_s$ on $r=0,\ldots,D$ is triangular in $s,r$ with diagonal one. Thus its columns span $\mathbf Z^{D+1}$, and every other column maps into the same integral lattice. The change from power moments to these evaluations is invertible over $\mathbf Q$. This proves (1).

**Construction.** Start with $b_0$ at node zero. Successively fix moments $2s$ for $s=1,\ldots,D$, subtracting the already represented vector each time. At step $s$ all earlier residual moments are zero, so (1) implies that the current residual $z_s$ is an integer multiple of $g_s$. For every positive integer $h$ with $sh\le B$, let
$$
\Xi_{s,h}
=\frac{(-1)^s}{2}\binom{2s}{s}\delta_0
+\sum_{j=1}^s (-1)^{s-j}\binom{2s}{s-j}\delta_{jh}.
$$
These are integer weights because $\binom{2s}{s}=2\binom{2s-1}{s-1}$. On an even polynomial, $\Xi_{s,h}$ applies half of the centered forward difference of order $2s$. It therefore vanishes on the lower even powers and takes value $g_s h^{2s}$ on $r^{2s}$.

Use the powers of two $h=1,2,4,\ldots,h_{\max}\le B/s$. Expand $|z_s|/g_s$ in base $2^{2s}$ up to the largest such $h$, leaving all remaining leading digits in the final coefficient. Apply the resulting nonnegative digits with the common sign of $z_s$ to the corresponding $\Xi_{s,h}$. This fixes the current moment without changing any earlier moment. The final coefficient need not be less than the base and is handled as a binary integer, not by duplicating its support points.

All calculations are integer arithmetic. Every step uses at most $O(s\log(2B))$ incidences to update $D+1$ moments. Binomial coefficient bit lengths are $O(D)$, and integer powers of the nodes have bit length $O(D\log(2B))$. The update can add at most a polynomial in these lengths to the bit length of the current residual, per stage, so the claimed binary time holds even when $D$ varies.

To check (3), inductively the residual $|z_s|$ is $O_D((1+\|b\|_B)B^{2s})$. The leading digit has size at most $|z_s|/(g_s h_{\max}^{2s})$, which is $O_D(1+\|b\|_B)$ since $h_{\max}>B/(2s)$. Other digits have size at most $2^{2s}-1$. For a later moment $2t$ the contribution of the stage is bounded by a constant depending on $D$ times $(1+\|b\|_B)\sum_h h^{2t}=O_D((1+\|b\|_B)B^{2t})$, a geometric sum. This proves the induction rather than paying a logarithm at every stage. The variation of the stage is its digit bound times $O_D(\log(2B))$ stencils of bounded variation. Sum the fixed number of stages.

## 2. What a bounded trace panel does not isolate

Consider a nonsquare $N=pq$ with distinct primes $p<q$, and put $B=\lfloor\sqrt N\rfloor$. This section uses those factors only to state a mathematical property of the true class-number profile; they are not provided to an algorithm. Put $H_r=H(4N-r^2)$ for $|r|<2\sqrt N$, where $H$ is the Hurwitz class number. The Eichler–Selberg trace formula in weight $2s+2$ is
$$
\sum_r H_r P_{2s}(r,N)+2(1+p^{2s+1})
  =-2\,\operatorname{Tr}(N;2s+2),\qquad
P_{2s}(r,N)=[X^{2s}](1-rX+NX^2)^{-1}.                              \tag{4}
$$
The factor term uses $\lambda_{2s+1}(N)=\tfrac12\sum_{d\mid N}\min(d,N/d)^{2s+1}=1+p^{2s+1}$. Formula (4) is confined to $s\ge1$; we do not impose a weight-two identity after a trial substitution.

Fix $D\ge1$ and any $0<\eta<1$. For all sufficiently large $N$ in this family, the following is possible for **every** trial integer $x$ with
$$
2\le x\le B,\qquad x\equiv p\pmod{g_D},\qquad |x-p|\le B^{1-\eta}.
$$
One can replace the array $H_r$ by another symmetric nonnegative array of the same fractional parts, and of the same total mass, so that all $D$ equations (4) hold with $x$ substituted for $p$ and the traces unchanged. The substitute array is not asserted to be a class-number array. In particular these conditions alone, even with all the named exact traces supplied, cannot isolate the true correction term among the relaxed trial integers.

Here is the construction of the perturbation, as an existence argument. Let $w_r$ be weights for $0\le r\le B$. Add $w_r$ to each of $H_r,H_{-r}$ if $r>0$, and add $2w_0$ at zero. The required equations on the weights are
$$
\sum_r w_r=0,\qquad
\sum_r w_r P_{2s}(r,N)=-(x^{2s+1}-p^{2s+1})\quad(1\le s\le D).
$$
The polynomial $P_{2s}$ is monic in $r^{2s}$, with lower coefficients at $r^{2j}$ that are integer multiples of $N^{s-j}$. These equations therefore determine ordinary power moments $b_s$ by integral triangular substitution. Each $b_s$ is a multiple of $g_D$: the right sides are, and the substitution is integral. Because $g_s\mid g_D$ for $s\le D$, (1) holds. The mean-value bound for the integer powers and $N=O(B^2)$ give $|b_s|=O_D(|x-p|B^{2s})$ inductively. By (3) the sum of the absolute changes to the original array is $O_D((1+|x-p|)\log(2B))$.

For completeness this variation is small enough to retain positivity. Every affected argument $4N-r^2$ is at least $3N$ and has a valid discriminant congruence. Uniformly over positive $d$ with $-d$ an imaginary quadratic order discriminant, one has $H(d)\gg_\varepsilon d^{1/2-\varepsilon}$ for every fixed $\varepsilon>0$, with the usual ineffective constant. Indeed for $-d=f^2\Delta$ with fundamental $\Delta<0$, the primitive class term is bounded below, up to a unit constant, by $h(\Delta) f\prod_{\ell\mid f}(1-1/\ell)$. By Siegel $h(\Delta)\gg_\varepsilon|\Delta|^{1/2-\varepsilon}$; the finite-small-prime split gives $\prod_{\ell\mid f}(1-1/\ell)\gg_\varepsilon f^{-\varepsilon}$. The primitive term is included in $H(d)$. Choosing $\varepsilon<\eta/2$ makes every original affected weight larger than the total size of the correction for sufficiently large $N$. Integer perturbations preserve the original individual fractional parts. These observations prove the stated compatibility, but yield no effective threshold for this positivity statement. The signed moment realization itself is effective.

## 3. Scope and checks

The polynomial-time step reads the full integer bound (in the application $B$ comes from the full $N$) and actually constructs an exact sparse integral witness for a **supplied** moment vector. It is not an algorithm that obtains the genuine class-number vector or the traces at general composite indices from $N$. Known fast prime-index Hecke coefficient results cannot be substituted for arbitrary composite-index traces. The compatibility result is only for fixed $D$ with the weight constraints in (4) and the stated relaxed class-weight conditions. It does not impose primality or divisibility on the trial integer, does not model correlations of genuine class numbers, and is not an obstruction to other methods of using arithmetic input.

Sources: the square-node lattice fits the classical theory of integer-valued polynomials and generalized factorials; compare [*On the Bhargava factorial of polynomial maps*, §4, Example 4.1](https://arxiv.org/abs/2304.02946). For sparse integer lattice representations with explicit general generators, compare [*Sparse representation of vectors in lattices and semigroups*](https://doi.org/10.1007/s10107-021-01657-8); here the generators are implicit square nodes, and the point is a scaled variation bound as well as a construction. The trace normalization and divisor correction are [Deng–Matsusaka–Ono, equations (1.3)–(1.4)](https://arxiv.org/pdf/2406.14280v1). The lower bound uses [Siegel (1935)](https://doi.org/10.4064/AA-1-1-83-86) and the quadratic order class-number formula, e.g. [Cox, Theorem 7.24](https://www.math.utoronto.ca/~ila/Cox-Primes_of_the_form_x2%2Bny2.pdf). For the explicitly factored composite input requirement of the prime-index methods, see [Couveignes–Edixhoven et al., composite-index summary in the introduction](https://arxiv.org/pdf/math/0605244v3). This note does not claim novelty for the classical ingredients.

Exact finite checks covered 1,680 square-node basis identities, 2,400 signed realizations at exact integer moments, and 40 direct reduced-form comparisons of (4) at no-cusp weights. The proof, not these finite checks, supplies the growth and bit bounds.
