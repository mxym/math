# Sparse torsion-grid counting with a binary modulus

**Scope.** This is a theorem about complex roots of unity and explicit sparse rational Laurent equations. It needs no prime factorization of the modulus. Its equation system is additional, explicitly supplied input; the theorem does not construct a useful equation system from an otherwise arbitrary integer, and does not give a general integer-factorization algorithm.

For \(N\geq 1\), write \(\mu_N=\{z\in\mathbf C^*:z^N=1\}\). Let \(F=(F_1,\ldots,F_h)\) be a rational Laurent system in \(d\) variables, with \(K\) nonzero term occurrences in total. Coefficients, signed exponents and \(N\) are binary encoded, with dimension counted explicitly in the input size. Repeated monomials are allowed; zero equations can be discarded. Set
$$
 C_N=\#\{z\in\mu_N^d:F(z)=0\},\qquad
 P_N=\#\{z\in\mu_N^d:F(z)=0,\ {\rm ord}(z)=N\},
$$
where \({\rm ord}(z)\) is the least common multiple of the coordinate orders. The empty tuple has order one. Write \(S\) for the explicit input bit size, \(L\) for the bit length of \(N\), \(M=\prod_{p\leq K}p\), and \(m=\gcd(N,M)\).

**Theorem.**
1. \(C_N\) is computable exactly in \(m^K(K+2)^{O(K)}{\rm poly}(S)\) deterministic bit operations. In particular this is \(2^{O(K^2)}{\rm poly}(S)\), and if \(m=1\) the first exponential dependence drops to \((K+2)^{O(K)}\).
2. Given rational \(0<\epsilon<1\), a deterministic calculation returns \(\widetilde P_N\) with \((1-\epsilon)P_N\leq \widetilde P_N\leq P_N\), and \(\widetilde P_N=0\) if and only if \(P_N=0\). Its bit time is \(m^K(K+2)^{O(K^2)}{\rm poly}(S,\operatorname{bits}(\epsilon),1/\epsilon)\), with the degree of the polynomial independent of \(K,d\). Thus exact-order existence is fixed-parameter tractable in \(K\), and relative counting has a deterministic FPTAS for fixed \(K\).

The nontrivial issue in the second part is not approximating one multiplicative local factor: it is maintaining *relative* accuracy after subtracting intersecting affine constraints. We use a disjoint canonical decomposition and a positive-density bound inside each nonempty exact-order cell.

## 1. Canonical small-phase cells

Label all term occurrences by \(i\), so that each coefficient \(c_i\ne0\) and vector \(a_i\in\mathbf Z^d\) belongs to one indicated equation. For a grid point \(z\), partition the occurrences by \(i\sim j\) if \(z^{a_i-a_j}\in\mu_m\). This is an equivalence relation. Inside a block choose its least label \(j\) as anchor and set the uniquely determined phase offsets \(z^{a_i-a_j}=\zeta_m^{e_i}\) with \(0\le e_i<m\) and \(e_j=0\), using compatible \(\zeta_m=\zeta_N^{N/m}\).

The rational vanishing-sum theorem of [Mann](https://doi.org/10.1112/S0025579300005210) says that in an irredundant vanishing sum of at most \(K\) rational multiples of roots of unity, every pairwise ratio has order dividing \(M\). If one equation vanishes, successively remove inclusion-minimal nonempty vanishing subcollections of its terms. Every subcollection is contained in one canonical block: the ratios also belong to \(\mu_N\), and \(\mu_N\cap\mu_M=\mu_m\). For every equation and canonical block, its partial sum must therefore vanish. Conversely these partial vanishing conditions imply that all equations vanish.

Enumerate every set partition and every assignment of its within-block offsets \(e_i\). Check that for each block and each equation, \(\sum_i c_i\zeta_m^{e_i}=0\) for the occurrences in that intersection. An exact polynomial-bit test for the assignment is
$$
 {\rm Tr}_{\mathbf Q(\zeta_m)/\mathbf Q}\!\left(\left|\sum_i c_i\zeta_m^{e_i}\right|^2\right)
   =\sum_{i,j}c_i c_j\,c_m(e_i-e_j)=0,
$$
where \(c_m(t)\) is the Ramanujan sum. This trace is the sum of squared absolute values over all embeddings, so vanishes exactly at zero. Because \(m\) is squarefree and its primes are available from the sieve up to \(K\), the factor for \(p\mid m\) is \(p-1\) if \(p\mid t\), otherwise \(-1\). The identity follows by the Chinese remainder theorem and the sum of nontrivial \(p\)-th roots. Empty sums pass. No dense polynomial of degree \(m\) is constructed.

There are at most \(m^K(K+2)^K\) patterns, including the empty pattern if \(K=0\). The bound \(M\leq 2^{O(K)}\) follows by considering each dyadic block \((u,2u]\), whose primes divide \(\binom{2u}{u}\leq 2^{2u}\).

## 2. Exact counts without overlap enumeration

For an admissible pattern, let \(S_0\subseteq\mu_N^d\) be the solutions of the prescribed within-block ratios, without an inequality between distinct anchors. On it, the exact cell \(D\) excludes all events \(z^{m(a_i-a_j)}=1\) for distinct anchors \(i,j\). The anchors suffice: any two terms in different prescribed blocks have their ratio in \(\mu_m\) exactly when their anchors do.

Let \(b\) be the number of anchors. For a partition \(\theta\) of the \(b\) anchors let \(S_\theta\) add \(z^{m(a_i-a_j)}=1\) along one star in each part. On \(S_0\) these are the indicator conditions that \(\theta\) refines the actual partition of anchors. With \(\Pi_b\) the partition lattice and \(\hat0\) its discrete partition, Möbius inversion gives
$$
 {\bf1}_D=\sum_{\theta\in\Pi_b}\mu(\hat0,\theta){\bf1}_{S_\theta},
 \qquad
 \mu(\hat0,\theta)=\prod_{B\in\theta}(-1)^{|B|-1}(|B|-1)!.
$$
For completeness, on a set of size \(s\), a factor \((|B|-1)!\) counts cyclic orders on block \(B\). Thus the sum of the signed products over all partitions of that set is the sum of the signs of permutations, namely zero for \(s>1\) and one for \(s=0,1\). This gives the Möbius identity on blocks. It also shows \(\sum_\theta|\mu(\hat0,\theta)|=b!\). The identity remains true after restricting to primitive points. Distinct exact cells are disjoint by their definition in §1. This avoids inclusion–exclusion over an already enumerated collection of overlapping torsion cosets.

Use \(z_j=\zeta_N^{x_j}\), \(x_j\in\mathbf Z/N\mathbf Z\). Each \(S_\theta\) is specified by integer congruences \(A x=t\pmod{N}\); a row in an internal ratio has right-hand side \(Ne_i/m\), and an anchor merge has right-hand side zero. These are exact identities over the complex torus. Integer Smith normal form with the unimodular transformations is computable in polynomial bit time by [Kannan–Bachem](https://doi.org/10.1137/0208040). After transforming the right-hand side and coordinates, each nonzero diagonal entry \(s_i\) contributes either no solutions or \(\gcd(N,s_i)\) residues for \(y_i\). A zero row must have zero right-hand side modulo \(N\); free coordinates have \(N\) choices. Hence if consistent and the rank is \(v\),
$$
 |S_\theta|=N^{d-v}\prod_{i=1}^{v}\gcd(N,s_i).
$$
The rank and all transformations are over the integers, not over an assumed prime field. The signed sums require only \(O(d L + K^2 + K\log(K+2))\) bits beyond the input arithmetic. We can enumerate the two levels of partitions in \((K+2)^{O(K)}\) steps per bound \(m^K\), and each matrix and rational phase test has polynomial bit size. Summing the exact-cell sizes proves part 1. For \(N=1\) one can just evaluate at \((1,\ldots,1)\), and for \(d=0\) evaluate the constant equations, counting only the empty tuple.

## 3. Primitive counts in one affine set

Take any consistent \(S_\theta\). In Smith coordinates write the solution set as \(y_i\equiv y_i^0\pmod{m_i}\) for all \(i\), with \(m_i=N/\gcd(N,s_i)\) on pivot coordinates and \(m_i=1,y_i^0=0\) on free coordinates. Coordinate changes are unimodular modulo \(N\), preserving the additive order of the vector; it is \(N\) exactly if \(\gcd(N,y_1,\ldots,y_d)=1\).

For each \(p\mid N\), the local fraction of primitive candidates is 1 if some \(p\mid m_i\) has \(p\nmid y_i^0\). Otherwise it is \(1-p^{-f_p}\), where \(f_p=\#\{i:p\nmid m_i\}\). Indeed at \(p\) each fixed residue is prescribed and the remaining coordinates are independent and uniform modulo \(p\). The bad event is that all coordinates vanish modulo \(p\). These events at distinct primes are independent by the Chinese remainder theorem (prime powers in the coordinate congruences separate). The full product vanishes exactly when
$$
   \gcd(N,m_1,\ldots,m_d,y_1^0,\ldots,y_d^0)>1.
$$
This is an exact, factorization-free zero test on one affine set.

When this gcd is one, sieve only primes \(p\leq T\) and check \(p\mid N\) by division. Include those local factors and replace all remaining ones by 1. This gives a rational upper estimate \(\widehat P(S_\theta)\) with
$$
 0\leq\widehat P(S_\theta)-P(S_\theta)\leq \frac{L}{T}|S_\theta|.
$$
The inequality is \(1-\prod_j(1-t_j)\leq\sum_j t_j\), since there are at most \(L\) omitted primes and their nonzero \(t_j\) are at most \(1/T\). If the gcd test returns zero primitive points, use the exact zero, regardless of \(T\). The denominator of the estimate divides \(N^d\), and infeasible sets contribute zero.

## 4. A positive-density bound survives subtracting subcosets

Here is a general bound for the needed cancellation. Set
$$
 B=9\bigl(1+\lceil\log_2(L+1)\rceil\bigr)^3,\qquad
 \gamma_r=\bigl[2B(2\max(1,r)B)^r\bigr]^{-1}.
$$
Let \(A\) be any affine coset of an additive subgroup of \((\mathbf Z/N\mathbf Z)^d\), and remove at most \(r\) affine subcosets. If the remainder contains a point of order \(N\), then its number of order-\(N\) points is at least \(\gamma_r |A|\).

First, if an affine coset contains an order-\(N\) point, the fraction of its points of order \(N\) is at least \(\prod_{p\mid N}(1-1/p)\). Every additive subgroup splits over the prime powers of \(N\), because CRT idempotents act by multiplication by integers. In the \(p\)-component, reduction modulo \(p\) has uniform image in an affine subspace. If that subspace contains zero and is not the singleton zero, its uniform mass at zero is at most \(1/p\); the witness precludes the singleton zero. If the subspace does not contain zero the bad mass is zero. Multiplication over the distinct primes proves the product bound.

Here is an elementary uniform bound for its reciprocal. For \(L\geq2\), \(\sigma=1+1/\log L\) gives
$$
 \sum_{p\le L}p^{-1}\le e\sum_{p\le L}p^{-\sigma}
 \le e\log\zeta(\sigma)\le e\log(1+\log L).
$$
The middle bound follows by expanding the Euler product for \(\sigma>1\), and the last follows by integral comparison for the defining series. Also \(-\log(1-1/p)\le1/p+1/(p(p-1))\), with the correction summing to at most 1 over \(p\le L\). The contribution to the log reciprocal from \(p\mid N,p>L\) is at most \(L\cdot 1/L=1\), since \(-\log(1-1/p)\le1/(p-1)\). Thus the reciprocal is at most \(e^2(1+\log L)^e\le B\). The case \(L=1\) gives the same bound directly.

Retain one order-\(N\) witness in the remainder for the following argument, not as input to the calculation. For \(r=0\) the preceding primitive fraction is at least \(1/B\). Otherwise ignore empty exclusions. If all exclusions have index \(>2rB\) in \(A\) (index means the ratio of the sizes), their union removes less than \(|A|/(2B)\) points, leaving at least \(|A|/(2B)\) order-\(N\) points. In the other case there is an exclusion of index \(I\le2rB\). Restrict to the parallel coset of its subgroup through the witness, of size \(|A|/I\). It is disjoint from that exclusion, and the other intersections are empty or affine subcosets of the restricted base. Induct on \(r\). Because \(\gamma_{r-1}/(2rB)\ge\gamma_r\) for \(r\ge1\), the resulting primitive count is at least \(\gamma_r |A|\).

Apply this to \(A=S_0\) and \(r=\binom b2\). The excluded sets are intersections with anchor equalities, hence affine subcosets (or empty). Let \(\delta=\epsilon\gamma_r/(8b!)\), take \(T=\lceil L/\delta\rceil\), and use §3 on each affine constituent of the Möbius sum. The sum \(\widehat P(D)\) then has absolute error at most \(E=\delta b! |S_0|\). Output \(\max(0,\widehat P(D)-E)\) for this cell. It is zero on an empty primitive cell, and on a nonempty one is at least \(P(D)-2E\ge(1-\epsilon)P(D)>0\). The result for the union follows by summation; the empty-base case contributes zero immediately.

At first the threshold contains \((1+\log L)^{3(r+1)}\). The inequality \(u^j\le(j/e)^j e^u\) for \(u\ge0,j\ge1\), applied to \(u=\log(L+1)\), bounds it by \((O(r+1))^{O(r+1)}(L+1)\) with absolute constants (use \(1+\lceil\log_2(L+1)\rceil\le O(1)\log(L+1)\)). Hence \(T\le (K+2)^{O(K^2)}(L+1)^2/\epsilon\). A sieve and all modular and rational arithmetic are polynomial in the displayed input-and-threshold bound; rational denominators across the sums use the common divisors \(N^d\) and the explicit denominators in \(\delta\) and \(E\). This proves part 2 with parameter-independent polynomial degrees.

## 5. Relation to the arithmetic of the modulus

A precise separation illustrates what information this supplies. Let \(D_0\) be \(M\) times the product of the nonzero Smith invariants of the finitely many matrices used above. It is explicitly known from the equation data and the enumerated patterns. Put \(Q=\gcd(N,D_0^L)\) and \(R=N/Q\); here \(\gcd(Q,R)=\gcd(D_0,R)=1\), and the power for the gcd can be evaluated modulo \(N\). Each \(m\)-phase is in \(\mu_Q\). In the decomposition \(\mu_N^d\simeq\mu_Q^d\times\mu_R^d\), the \(R\)-side of every affine constituent is homogeneous: constants \(\zeta_m^{e_i}\) have trivial \(R\)-component. All its nonzero Smith entries are units modulo \(R\), so its \(R\)-factor is isomorphic to \((\mathbf Z/R\mathbf Z)^{d-v}\). For full-grid counts the \(R\)-factor contributes \(R^{d-v}\); for order-\(N\) counts it contributes \(J_{d-v}(R)\), the number of tuples of order \(R\) in that free module. The convention is \(J_0(1)=1\) and \(J_0(R)=0\) if \(R>1\). Only the explicitly supplied matrices and phase orders can create per-prime constraints on the linear systems; the remaining contribution is the ordinary primitive-tuple factor. No method of generating matrices that detect the unknown factors of an arbitrary input \(N\) is given. In the still narrower case of fixed coefficients and exponent vectors whose entries are fixed integer polynomials in \(N\), evaluation on \(\mu_N^d\) replaces each exponent by that polynomial's constant term modulo \(N\); this does not produce a novel grid dependence.

## Prior results and checks

- [Mann (1965)](https://doi.org/10.1112/S0025579300005210) supplies the irredundant rational vanishing-sum bound. [Leroux, arXiv:0911.2594v1](https://arxiv.org/pdf/0911.2594v1), Theorem 1.1 and Algorithm 2, already computes a cover by torsion cosets for sparse equations. [Amoroso–Leroux–Sombra](https://www.maia.ub.edu/~sombra/publications/Surdetermine/SparsePolys.pdf) treats efficient computations for sparse overdetermined systems, including torsion components.
- [Hironaka, alg-geom/9607014v1](https://arxiv.org/pdf/alg-geom/9607014v1), §§1 and 5, gives polynomial periodicity of bounded-order counts for fixed varieties and intersection formulas. [Rojas, math/0501388v4](https://arxiv.org/abs/math/0501388v4), Theorem 1.1, studies bounded-order torsion detection under a different complexity regime, without a fixed total term-count parameter. The result here concerns the uniform binary-modulus count with \(K\) explicit, the canonical partition-lattice calculation, and approximation and exact zero testing for *exact* order even with signed cancellations. It does not claim the older coset or periodicity results as new.
- Small exact regression controls compared 464 bounded-grid and 330 exact-order counts from the pattern/Möbius formula against direct finite-grid vanishing tests. A separate enumeration compared 2,200 small diagonal affine counts against the CRT product and checked the positive-density bound in 568 nonempty-base primitive exclusion cases. An additional direct finite-grid run checked 504 primitive anchor-exclusion Möbius sums and 8,604 affine CRT/truncated-product bounds with deliberately small cutoffs. These finite checks are sanity tests; the argument above supplies the general guarantee.
