# Relative evaluation of read-twice Boolean phase sums by a weighted Lee–Yang reduction

**Theorem.** Given an explicit square-free Boolean ANF \(f\) in which each variable occurs in at most two nonconstant monomials, the exact sign and vanishing of
\(\beta=\mathbb E_{x\in\mathbb F_2^n}(-1)^{f(x)}\)
can be decided deterministically in polynomial bit time. A nonzero \(\beta\) has a deterministic **relative** FPTAS. There is no bound on a monomial's size, no treewidth hypothesis, and the tolerance is relative to the actual signed bias, even if it is exponentially small. Applied to a genuine normalized physical term \(\Gamma\beta\) of magnitude at most one, relative error \(\varepsilon\) gives physical additive error at most \(\varepsilon\) without precision \(\varepsilon/\Gamma\) in the raw scale.

We use the [multivariate Lee–Yang zero-free theorem](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.114/LIPIcs.ITCS.2026.114.html) for ferromagnetic Ising with fields strictly inside the unit disk and the classical connected Taylor strategy of [Liu–Sinclair–Srivastava](https://arxiv.org/abs/1704.06493). The additional reduction is to handle all quadratic sites on the unit-circle boundary exactly and to use **weighted** connected enumeration even when contraction creates high-degree vertices and original monomials are large. This is not a general relative estimator for cubic echo path sums.

## 1. Eliminate linear monomials exactly

If \(x_i\) occurs linearly, it appears in at most one other monomial. If none exists, the whole uniform average is zero. Otherwise the entire dependence on \(x_i\) is
\[
 x_i\left(1+\prod_{j\in J}x_j\right),\qquad J\ne\emptyset .
\]
Averaging \(x_i\) gives exactly the indicator that all \(x_j,\ j\in J\), are one. Fix those variables, account for the physical factor \(2^{-|J|}\), and update the other monomials and the constant, cancelling duplicates. The condition "at most two occurrences" cannot worsen because every surviving monomial is a restriction of a previous one. This removes variables until there are no linear monomials (or an exact zero has been detected). Constant terms give an overall sign, and variables absent from the ANF are immaterial. The remaining problem has monomial arities \(k_v\geq2\).

## 2. The monomial dual graph and its neutral quadratic sites

Make a dual multigraph \(G\) with one vertex \(v\) for each remaining monomial and one edge for each variable shared by two distinct monomials. Let \(d_v\leq k_v\) be the degree, counting parallel edges. Variables appearing only once do not create edges. Expanding \((-1)^{\prod_i x_i}=1-2\prod_i x_i\) and averaging the independent bits gives
\[
 \beta_{\rm rem}=\sum_{S\subseteq V(G)}\prod_{v\in S}(-2)2^{-k_v}\,2^{e_G(S)},
\]
where \(e_G(S)\) counts dual edges with both endpoints in \(S\). A shared variable is counted only once, which accounts exactly for the factor two on each such edge.

Put \(B=\sqrt2\). For spins \(x_v=1_{v\in S}\),
\[
 2^{x_vx_u}=B^{-1}B^{1_{x_v=x_u}}B^{x_v+x_u}.
\]
Thus this is \(B^{-|E|}\) times a ferromagnetic Ising partition function with equal-spin edge factor \(B\), unequal-spin factor one, and site fugacity
\[
 \lambda_v=(-2)2^{-k_v} B^{d_v},\qquad
 |\lambda_v|=2^{1-k_v+d_v/2}.
\]
A quadratic site of degree two has \(\lambda_v=-1\) and is called neutral. Every other site, called strong, has \(|\lambda_v|\leq B^{-w_v}\) for the positive integer weight
\[
 w_v=\max(1,k_v-2).
\]
For \(k_v=2\) this follows from \(d_v\leq1\); otherwise \(d_v\leq k_v\) suffices. In particular the strong site's degree is at most \(3w_v\), even if its arity is unbounded.

## 3. Exactly remove the unit-circle sites and identify equality clusters

In spin order \(0,1\), write
\[
 T=\begin{pmatrix}B&1\\1&B\end{pmatrix},\qquad
 F=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
A path with \(\ell\) consecutive neutral sites between two strong endpoints has effective transfer \(T(FT)^\ell\). Since \(B^2=2\), \((FT)^2=I\) and \(TFT=F\). An even neutral path therefore becomes an ordinary \(T\) edge, and an odd path becomes an equality edge with the sign \((-1)^x\) on its common spin \(x\). These identities also cover an endpoint repeated at both ends of a path: an even path gives constant \(B\) and an odd path just multiplies the site's fugacity by \(-1\). Components consisting entirely of neutral sites are cycles, including the multigraph case; their sum is \(\operatorname{Tr}((FT)^\ell)\), exactly zero for odd length and two for even length. Handle these factors exactly. No approximation runs near \(\lambda=-1\) at a neutral site.

Keep the resulting skeleton \(H\) on the original strong sites, with both ordinary and equality edges. Its degrees, after removing any loops, are still at most \(3w_v\), since a path uses the same endpoint incidences as before. Multiply the equality edge's sign into one endpoint's fugacity, then contract every connected component of equality edges to one spin. For a contracted vertex \(C\), its fugacity is the product of the original ones with those signs, with
\[
 \Lambda_C=\prod_{v\in C}(\pm\lambda_v),\qquad
 W_C=\sum_{v\in C}w_v,\qquad |\Lambda_C|\leq B^{-W_C}.
\]
Ordinary edges between clusters still have factor \(T\), including parallel ones. Ordinary loops created in this contraction are positive constant \(B\), and are recorded. The equality components are connected in \(H\), even though the contracted graph can have large unweighted degree.

## 4. Weighted zero-freeness and efficient connected coefficients

In the remaining ferromagnetic multigraph replace every field \(\Lambda_C\) by \(z^{W_C}\Lambda_C\), and divide by the known positive all-zero-spin term. This yields a polynomial \(P(z)\) with constant one and degree at most \(\sum_v w_v=O(n)\). It is explicitly
\[
 P(z)=\sum_{S\subseteq V} z^{\sum_{C\in S} W_C}
                  \prod_{C\in S}\Lambda_C\,B^{-|\delta S|},
\]
where \(\delta S\) is the edge cut of \(S\), counting multiplicities. For \(|z|<B\) all fields lie strictly inside the unit disk, so \(P\) is nonzero by multivariate Lee–Yang. Parallel equal-spin factors can be combined into \(B^a\geq1\), still ferromagnetic. In particular \(P(1)>0\), since it is real, starts at one and has no real zero on \([0,1]\). All other factors after Section 1 are positive or the already detected exact zero cycles. This proves the exact sign and zero decision without expansion in the number of variables.

The branch \(\log P(0)=0\) has logarithmic coefficients \(-\sum_j r_j^{-k}/k\) for roots \(r_j\) with \(|r_j|\geq B\), so the tail at \(1\) after order \(m\) is \(O(n B^{-m})\). Let \(P_U(z)\) be the same polynomial restricted to selections \(S\subseteq U\). All boundaries to vertices outside \(U\) are counted in \(|\delta S|\), equivalently their spins are fixed to zero. If \(U\) is disconnected in the contracted graph, \(P_U\) factors over its components: both the cut size and the fugacity are additive/multiplicative, respectively. Use the connected-support identity
\[
 \log P(z)=\sum_U\sum_{V\subseteq U}(-1)^{|U|-|V|}
                  \log P_V(z).
\]
It follows by ordinary subset inversion. Disconnected \(U\) cancel by factorization, while the \(U\) term cannot start before degree \(\sum_{C\in U}W_C\), because a product of selection monomials covering \(U\) pays at least that weight. Thus only connected sets of weight at most \(m=O(\log(n/\varepsilon))\) need be considered.

**Why there are not too many such sets.** Lift a connected set of contracted vertices to the union of its equality components in \(H\); it is connected there. Replace each strong vertex \(v\) of \(H\) by a path of \(\max(1,\deg_H v)\) proxy vertices, putting its different incident ports on different proxies. This auxiliary graph has degree at most three and each \(v\) uses at most \(3w_v\) proxies. The whole proxy union for any desired connected support has at most \(3m\) vertices and is connected. Enumerate proxy connected sets of this size by depth-first walks of length at most \(6m\) from all starting proxies. Keep only full proxy unions for their original vertices, and only unions of complete equality components, then project and remove duplicates. This takes \(n\,3^{O(m)}\) elementary steps. It avoids relying on bounded degree *after* contraction or bounded arities *before* it.

For each retained \(U\), only \(2^{|U|}\leq2^m\) subsets are needed. Explicitly compute the small polynomials and their logarithm truncations by \((\log P_U)'=P_U'/P_U\) at zero, and Möbius-sum them. The coefficients are in the fixed real field \(\mathbb Q(\sqrt2)\) with polynomial bit length: their cut/field powers and denominator sizes are bounded by the written incidence and interpolation order, and formal logarithms introduce only products of at most \(m\) coefficients and divisors from \(m!\). A polynomial number of precision bits suffices for exponentiation because \(|\log P(1)|=O(n)\) from the same root bound. Choose truncation and rounding to give relative output error \(\varepsilon\); multiply the explicit scalar factors with their known exact sign. This proves the fully polynomial scheme with no absolute-bias lower bound.

## 5. Physical scope and the open reduction

This applies to a whole normalized physical signed term once its **entire** reduced ANF is read twice, including quadratic and linear monomials. It is considerably stronger than requiring a large raw normalized bias or estimating it to ordinary constant error. Some true H\(/\)phase\(/\)H all-zero amplitudes are immediate examples, since their amplitude is precisely the normalized uniform phase sum. It does not solve a decomposition with exponentially large cancellation between different raw terms unless a physical absolute error budget for those terms has also been certified.

The earlier regular echoes are *not* claimed to fall inside the theorem. For the [asymmetric twelve-wire physical echo](FactorAsymmetricRegularEcho.md) the common-radical residual has 31 cubic terms but also 76 quadratic and three linear terms; including all monomials, the occurrence histogram is \(26,50,5,4,1\) coordinates of multiplicity \(2,3,4,5,6\) respectively. The symmetric nine-wire residual likewise has 49 coordinates occurring more than twice. Sparse **cubic-only** incidence does not justify using this estimator. Neither a general physical compilation to total read-twice nor a solution of \(P=BQP\) is obtained.

**Checks.** Run `python3 verify_factor_read_twice_phases.py` normally. The standalone standard-library checker compares 200 read-twice ANFs against exact exhaustive biases, detects 37 exact zero cases, tests odd and even neutral cycles, explicitly contracts a chain to a degree-12 equality cluster, and tests a 13-variable monomial and the weighted proxy enumeration. It uses exact rational arithmetic in the fixed quadratic field.
