# Deterministic additive approximation for subcubic Pauli flip multigraphs with double edges

**Scope.** Fix rational constants \(0<\ell\le U<\infty\). Let \(V\) be an ordered circuit of gates
\[
G_e=(I+i\tau_e P_e)/\sqrt{1+\tau_e^2},
\]
where \(P_e\) is a signed Hermitian Pauli and \(\tau_e\) is rational. Remove identity gates \(\tau_e=0\). Assume the binary flip support of every remaining \(P_e\) consists of two distinct qubits. The loopless multigraph with these edges has maximum degree three, counting multiplicity, and every pair has multiplicity at most two. Assume \(\ell\le|\tau_e|\le U\) only on the original double edges and on the single edges forming parallel classes after contracting all double pairs (defined in Section 3). Every other edge may have an arbitrary rational tangent. Given two computational basis strings \(a,b\) and rational \(0<\varepsilon<1\), there is a uniform deterministic algorithm that approximates \(\langle b|V|a\rangle\) in complex absolute error at most \(\varepsilon\), in time polynomial in the bit length of the circuit and endpoints and in \(1/\varepsilon\), for the fixed \(\ell,U\). The gate order and all \(Z\) masks are arbitrary. The algorithm does not assert efficient approximate sampling, relative precision, or any result for unrestricted \(\mathsf{BQP}\).

This specializes to the unrestricted angles of [the simple subcubic theorem](FactorPauliAllSubcubic.md) when there are no double edges. Here an arbitrary number of double edges are allowed, including pairs integrated into a connected cubic component. In particular, there is no angle bound on the packed core, bridges or original \(K_4\) components. The new ingredient is a deterministic estimate of quadratically phased, independent, nonuniform constant-sized blocks. It does not require their joint law to be close to uniform.

## 1. Selector formula and normalized masses

Write \(D=\prod_e(1+\tau_e^2)\). In the expansion by gate choices, \(s_e=1\) means select the \(i\tau_e P_e\) term. The admissible selectors are \(Xs=a+b\) over \(\mathbb F_2\), where \(X\) is the flip graph's binary incidence matrix. Their terms are
\[
D^{-1/2}i^{Q(s)}\prod_e|\tau_e|^{s_e}.
\]
Here and below a quadratic modulo 4 means \(Q(s)=c+\sum_j a_j s_j+2\sum_{j<k}b_{jk}s_js_k\), with \(a_j\) taken modulo 4 and \(b_{jk}\) modulo 2. Each gate's intrinsic \(i\) and Pauli sign and its \(Z\) action on \(a\) contribute linear terms, and its \(Z\) mask on prior selected flips contributes an even quadratic term. Absorb a negative tangent by adding \(2s_e\). This class of phases is closed under substitution of affine binary forms: modulo 4 the integer representative of an XOR is the linear sum minus twice the pairwise products (and the analogous complement for a constant 1), and it suffices to do the even quadratic part modulo 2.

For a set of edges \(F\), its **mass** on a selector \(s_F\) means
\[
W_F(s_F)=\prod_{e\in F}\sqrt{\mu_e(s_e)},\qquad
\mu_e(0)=\frac1{1+\tau_e^2},\quad \mu_e(1)=\frac{\tau_e^2}{1+\tau_e^2}.
\]
The factor \(\prod_{e\in F}(1+\tau_e^2)^{-1/2}\) is independent of \(s_F\), so a normalized conditional law obtained from these masses by dividing by their local sum is exactly rational.

## 2. A masking lemma for independent blocks

Let \(x=(x_j)\) range over independent blocks of \(1\le d_j\le d\) binary coordinates each (empty blocks may be discarded), with rational laws \(\nu_j(x_j)\ge\theta\,2^{-d_j}\) on every word. Here \(d\) is a positive integer and \(0<\theta\le1\) is a fixed rational constant. For a quadratic \(q\) modulo 4, define its symmetric polar matrix \(B\) over \(\mathbb F_2\) by
\[
[q(x+y)-q(x)-q(y)+q(0)]/2=x^TBy\pmod2
\]
where the sum in \(x+y\) is binary. In particular \(B_{jj}=a_j\bmod2\), and \(B_{jk}=b_{jk}\) for \(j\ne k\). Write \(r=\operatorname{rank} B\). Then
\[
\left|{\mathbb E}_{\prod_j\nu_j}i^{q(x)}\right|
\ \le\ \exp\!\left(-\theta^2r/(32d)\right).
\tag{1}
\]

Indeed, write each law as a mixture of weight \(\theta\) of its uniform law and weight \(1-\theta\) of a residual law (ignore the residual if \(\theta=1\)). Conditional on the set \(S\) of uniform blocks and all nonuniform symbols, the conditional expectation has modulus at most \(2^{-\operatorname{rank}(B_{S,S})/2}\), indexing by *all coordinates* of the chosen blocks. This is the usual quadratic Gauss-sum identity: square the modulus, translate by \(h\), and sum the linear character in \(x\); it vanishes unless \(h\) lies in the kernel of the restricted polar matrix. The sum over the kernel is at most its size times the normalization.

Generate \(S=S_1\cup S_2\), with both independent masks selecting each block with probability \(p=1-\sqrt{1-\theta}\ge\theta/2\). Fix a nonsingular \(r\times r\) minor, with row and column sets \(I,J\); they need not agree. Given \(S_1\), let \(k\) be the number of rows from \(I\) in its blocks. These \(k\) rows restricted to \(J\) remain independent, and a choice of \(k\) pivot columns in \(J\) gives an invertible minor. Among these columns, let \(k'\) have their blocks in \(S_2\). They remain independent on the \(k\) chosen rows, so the principal matrix on the union has rank at least \(k'\). For a pivot block with \(m\ge1\) of the chosen columns,
\[
{\mathbb E}_{S_2} 2^{-m\,1_{\rm selected}/2}
 =1-p+p2^{-m/2}\le \exp(-pc),\qquad c=1-2^{-1/2}>1/4.
\]
There are at least \(k/d\) pivot blocks. Averaging over \(S_2\) costs at most \(\exp(-pck/d)\). Next let \(r_j\) be the number of rows from \(I\) in block \(j\). Average this bound over \(S_1\) and use \(1-e^{-t}\ge t/2\) for \(0\le t\le1\), here \(t=pc\,r_j/d\le1\). The result is at most
\[
\prod_j\big(1-p+p e^{-pc r_j/d}\big)
 \le \exp(-p^2c\sum_jr_j/(2d))\le\exp(-\theta^2 r/(32d)),
\]
as required. The masks are only an estimate in the proof; the algorithm uses no randomness.

For rational \(0<\eta<1\), output zero when \(r\ge(32d/\theta^2)\lceil\log_2(1/\eta)\rceil\), since \(\exp(-t)\le2^{-t}\) for \(t\ge0\). Otherwise \(r=O_{\theta,d}(\log(1/\eta))\) and we compute the expectation exactly in rational real and imaginary parts. For completeness, on \(K=\ker B\) the function \(q(h)-q(0)\) is additive modulo 4, hence even. The Walsh coefficients of \(i^q\) vanish unless the Walsh frequency agrees on \(K\) with the character \((q(h)-q(0))/2\); there are exactly \(2^r\) such frequencies. A complementary linear space of dimension \(r\) suffices to compute every surviving coefficient, since the sum over the kernel equals its size. For each frequency, the expectation of its character under the product law is the product of the local rational expectations. The cost is at most \(4^r\) times a polynomial in input length, with exact Gaussian rational arithmetic. To see the bit bound directly, take in each block a common denominator of its \(2^{d_j}\) probabilities, and then multiply these denominators across blocks. This common denominator, times \(2^r\), works for the whole computation and has polynomial bit length. Rank and support are computed by ordinary binary elimination. 

## 3. Contract double pairs, and pack the remaining single-edge core

Two distinct original double pairs cannot share a vertex since each requires two incidences. Contract the two endpoints of every original double pair to a marker vertex and remove its two edges, preserving every original single edge as a separately indexed edge of a quotient \(H\). The resulting marker degree is at most two, and all other degrees at most three. There is no self-loop: a further edge between the two original endpoints would be a triple. Set the syndrome at a marker equal to the XOR of the two original syndrome bits. 

Every parallel class of \(H\) meets a marker (two uncontracted vertices have at most one edge between them) and hence has exactly two members. A marker in the class has no other incident edge, and the other vertex has at most one extra edge. This extra edge, if present, is the unique edge out of that two-vertex set and is a bridge. A bridge of \(H\) has a uniquely forced selector, namely the XOR of syndrome over one side of its cut within the original quotient component. After first verifying each quotient component's syndrome XOR is zero, delete all bridges and subtract their forced columns. Then each parallel class is an isolated two-edge component. Keep track of their endpoint markers, and remove these isolated components, as well as every \(K_4\) component, from the quotient for packing purposes. A \(K_4\) has no marker, by degree. All remaining singles constitute a simple subcubic graph with no \(K_4\) component. Empty edge sets and isolated quotient vertices are harmless: their binary constraints must still hold. 

For this remaining simple graph use [the affine information-set packing lemma](FactorPauliInformationPacking.md) with nine sets and coordinate multiplicity four. It returns, in deterministic polynomial time in input size and \(1/\varepsilon\), a list of remaining single selectors \(u\) satisfying the adjusted syndrome, with total omitted mass at most \(\varepsilon/4\) and retained mass at most one. The mass here includes only the remaining single edges, not hidden double pairs, bridge factors or removed components. For an inconsistent syndrome the amplitude is zero. All affine reconstruction and thresholds are rational as in that lemma.

## 4. Product law after the core is fixed

Fix a returned core selector \(u\). Every original double pair outside a removed isolated parallel component now has a fixed parity: at either original endpoint, XOR its syndrome with the known original single-edge selections there. The two formulas agree, precisely because the quotient syndrome constraint at the marker was satisfied. Its two possibilities for the double selectors have total mass at most one:
\[
\sum_{s+t=v}\sqrt{\mu_e(s)\,\mu_f(t)}\le1
\tag{2}
\]
for either parity \(v\), by Cauchy–Schwarz. These are independent one-bit blocks at the level of positive masses; their phases may still couple.

An isolated quotient parallel component has two core-excluded original singles whose XOR is determined by the quotient syndrome. Its two assignments have mass at most one by (2). Include both original double pairs whose markers belong to the component, or the one pair if only one marker belongs. Given the two singles, each original pair again has a fixed parity, and each parity choice contributes mass at most one by (2). Thus the whole combined block has mass at most one, with at most three free binary bits and at most six original edges. The declaration of this entire component as one block is needed: for a marker its parity can depend on the choice of the singles. 

On a removed \(K_4\), the incidence rank is three and its affine selector space has dimension three. Its six edges partition into two paths of length three, each a spanning tree. The three coordinates along either path determine the remaining three by solving on the complementary tree. Apply Cauchy–Schwarz to the product of square roots of the two path product probability masses, whose individual sums over this selector space are one. The resulting positive mass is at most one. The \(K_4\) is one three-bit block with six edges. Its vertices have no bridge attachment as they already have degree three. A quotient-isolated marker not in one of these components belongs to the individual double-pair case. 

All choices not fixed as bridges or core single selectors are therefore given by independent affine blocks of dimension at most three in the mass formula. Specifically, write the allowed selectors of each block as affine functions of its free bits; independent choices exhaust the original vertex constraints. Different blocks are edge-disjoint; a fixed bridge is removed once and its endpoint contribution enters each adjoining syndrome. Restrict the circuit phase to these coordinates using affine substitution, without factorizing it. This retains all Pauli phase couplings.

Set \(M=\max(1,U,1/\ell)\). In any non-\(K_4\) block the quotient of any two positive masses is at most \(M^6\), since the only differing factors are \(|\tau_e|^{s_e}\) on at most six edges, and precisely those tangents satisfy the hypothesis. Consequently each normalized probability is at least \(M^{-6}2^{-d_j}\) where \(d_j\le3\). We deal with the unconstrained \(K_4\) angles before applying the masking lemma.

Use the local dichotomy in [the simple subcubic theorem, Sections 2–3](FactorPauliAllSubcubic.md). In the notation there, for each original \(K_4\) block let \(\gamma_j\le1\) be its mass, \(d_j^*=1-\gamma_j^2\) its defect, and \(\nu_j\) its normalized law on three bits. If any mass is zero, the circuit amplitude is zero. If \(\prod_j\gamma_j\le\varepsilon/8\), the total circuit mass is at most \(\varepsilon/8\) and we return zero. Otherwise
\[
\sum_j d_j^*\le -2\log\prod_j\gamma_j <2\log(8/\varepsilon).
\]
At most \(10^{10}\sum_j d_j^*\) blocks have \(d_j^*>10^{-10}\); enumerate and condition on all their eight-way choices, a polynomial in \(1/\varepsilon\). Every remaining \(K_4\) is either uniform-type, with \(|8\nu_j(x)-1|\le30\sqrt{d_j^*}\), or deterministic-type, with \(\sum_x\nu_j(x)^{2/3}\le1+40d_j^*\). The uniform-type laws dominate half the uniform mass pointwise. The product of the deterministic-type laws has \(2/3\) moment bounded by
\[
\prod_j(1+40d_j^*)\le e^{40\sum_jd_j^*}\le(8/\varepsilon)^{80}.
\]
For that Cartesian product, enumerate only words of product probability at least \(\delta=(\varepsilon/8)^{243}\) by testing rational prefix products; since every marginal sum is one, at most \(1/\delta\) prefixes per level survive. Omitted words have total probability at most \(\delta^{1/3}(8/\varepsilon)^{80}\le\varepsilon/8\). Condition on each enumerated word. The complete fixed choices (the bad blocks and retained deterministic-type words) have summed normalized mass at most one.

At this point the remaining independent blocks all dominate a fixed fraction of their uniform law, with common \(\theta=\min(M^{-6},1/2)\) and block bound three. Their remaining phase is still quadratic modulo 4. Apply Section 2 with error \(\varepsilon/8\) to each conditional phase expectation. The omitted deterministic-type choices cause total error at most \(\varepsilon/8\). The prefactor for a conditional expectation is the core selector mass, times the fixed bridges, all local sums and the probability of the fixed \(K_4\) choices. These nonnegative factors sum to at most one over all retained outer choices, since the summed probability of those fixed choices is at most one and every bridge/block sum is at most one. Consequently the total conditional estimation error is at most \(\varepsilon/8\), and the omitted core incurred at most \(\varepsilon/4\). No error is multiplied by the number of child evaluations.

All computations besides the final common multiplier \(D^{-1/2}\) can be carried out exactly in rationals. More explicitly, each term's unnormalized bridge/core weight is a product of \(|\tau_e|\), and each unnormalized block sum is a sum of at most eight such products with edges in its own block. Multiply also the exactly rational probability of the fixed (K_4) words. Their product replaces the normalization in Section 1; the remaining rational expectation is the Section 2 computation (or zero). Denominator lengths are polynomial: products over disjoint blocks add lengths, and summing polynomially many retained terms does so again. \(D\) is positive rational of polynomial bit length; binary square-root approximation (or bisection comparing exact squares) at polynomial precision gives the remaining additive error at most \(\varepsilon/2\), even if unnormalized intermediate values are large, since their bit lengths bound their logarithmic magnitudes. This proves the theorem.

## 5. Boundary and comparison

The bounded-angle hypothesis prevents arbitrarily singular block laws. Already disjoint double pairs with identical tangents in each pair can realize independent bits with probabilities \(\tau_j^2/(1+\tau_j^2)\) in the return-selector law, each with total mass one. Their likelihood can be very far from both uniform and deterministic and change independently of the total mass loss. For example a fixed tangent \(1/2\) at every doubled edge gives identical probability \(1/5\) for the bit 1 and zero mass loss, regardless of the number of pairs. Thus the near-extremizer classification of a \(K_4\) does not imply the present result. Triple edges are also not covered: three equal tangent-1 gates on a pair have parity-conditioned mass \(4/2^{3/2}=\sqrt2>1\). This is a limitation of the bound, not a hardness claim.

There is substantial earlier literature on pseudorandom approximation of quadratic functions of uniform bits and fixed special bias. For example [E. Viola, *The Sum of D Small-Bias Generators Fools Polynomials of Degree D*](https://www.cs.columbia.edu/~viola/papers/d.pdf) gives uniform low-degree pseudorandomness, and [C. H. Lee and E. Viola, *Pseudorandom Bits for Non-Commutative Programs*](https://doi.org/10.4230/LIPIcs.CCC.2025.9), Corollary 17, obtains the independent \(1/p\) bias for a fixed prime \(p\) and low-degree tests over \(\mathbb F_p\). The estimate in (1) concerns arbitrary small-block rational distributions uniformly dominating the uniform law, under the binary polar rank of a modulo-four phase, and uses no PRG hypothesis. Related deterministic approximation for complex Ising partition functions has a different normalization and parameter regime; see [R. L. Mann and M. J. Bremner, *Approximation Algorithms for Complex-Valued Ising Models on Bounded Degree Graphs*](https://arxiv.org/abs/1806.11282). Here bounded degree is on the flip graph, not the graph of phase interactions, which may be dense.

The neighboring script [verify_factor_pauli_double_edges.py](verify_factor_pauli_double_edges.py) gives exact finite checks of the masking and quotient arguments and of their signed circuit assembly. Run it from this directory with ordinary Python 3, not optimized mode.
