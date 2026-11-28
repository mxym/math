# Weighted-minority classical estimation beyond uniformly bounded angles

Let \(G\) be an arbitrary simple phase-interaction graph on \(n\) bits \(X_i\) with independent rational \(\Pr(X_i=1)=p_i\le1/2\). Give each vertex and edge a specified Gaussian rational \(\beta_i,\omega_{ij}\) in the closed unit disk. Consider
\[
 A=\mathbb E\left[\prod_i\beta_i^{X_i}
           \prod_{ij\in E(G)}\omega_{ij}^{X_iX_j}\right],\qquad
 \mu=\sum_{ij\in E(G)}p_ip_j .
\tag{1}
\]
Every zero to exponent zero is interpreted as one.

**Additive theorem.** For requested rational \(0<\varepsilon<1\), \(A\) can be approximated deterministically to complex absolute error \(\varepsilon\) in time
\[
 (n+2)^{O(1+\mu+\log(1/\varepsilon))}\operatorname{poly}(N),
\tag{2}
\]
where \(N\) is total input bit length. This is polynomial-time at fixed absolute error when \(\mu\) is bounded, even with arbitrarily small rational \(p_i\) and arbitrarily large ordinary phase-graph degrees. It is not an FPTAS in inverse precision in that generality.

**Local relative theorem.** If \(\max_v\sum_{j\sim v}p_j\le1/256\), either an isolated one-bit factor is zero, which is detectable exactly, or \(A\ne0\). There is a deterministic relative approximation in time \(n^{O(\log((n+1)/\varepsilon))}\operatorname{poly}(N)\); for bounded ordinary phase-graph degree this is a relative FPTAS. This part does not require \(\mu\) to be bounded. The hypotheses and positivity of absolute precision are unrelated to using a particular real sign convention.

For the Pauli application below, \(\omega=-1\) on the phase edges and the \(\beta_i\)'s are fourth roots of unity. This is a regime complementary to [bounded-away-from-zero block masses](FactorPauliDoubleEdges.md). Neither result asserts an estimator for unrestricted circuits or settles \(\mathsf P=\mathsf{BQP}\).

## 1. Condition only the high-weighted-neighborhood vertices

Set \(\tau=1/256\) and \(H=\{i:\sum_{j\sim i}p_j>\tau\}\). Then
\[
 \mathbb E\sum_{i\in H}X_i=\sum_{i\in H}p_i\le2\mu/\tau.
\tag{3}
\]
For the additive algorithm let \(\ell=\lceil\log_2(8/\varepsilon)\rceil\), \(K=\lceil 4\mu/\tau\rceil+\ell\). The probability of more than \(K\) ones in \(H\) is at most \(2^{-\ell}\): use
\(\mathbb E 2^{\sum_{i\in H}X_i}=\prod_{i\in H}(1+p_i)\le e^{2\mu/\tau}\le2^{4\mu/\tau}\) and Markov's inequality. Enumerate the assignments to \(H\) with at most \(K\) ones. The omitted contribution has modulus at most its probability because the integrand in (1) has modulus at most one.

For a fixed retained branch, keep its exact real product probability and its constant complex phase factor (modulus at most one). Absorb an interaction with an active fixed vertex into the \(\beta_i\) of its residual neighbor. The residual probabilities do not change and its weighted-neighborhood maximum is at most \(\tau\). If a residual vertex has \(p_i>\tau\) then it is isolated, since any residual neighbor would have weighted degree at least \(p_i>\tau\). For the local relative theorem skip the conditioning entirely, since the preceding weighted-neighborhood property already holds.

Remove isolated vertices, multiplying out their exact factors \(f_i=(1-p_i)+\beta_i p_i\). A zero such factor makes the branch zero. On the remaining graph every \(p_i\le\tau\), so \(f_i\ne0\) and with \(u_i=\beta_i p_i/f_i\) one has \(|u_i|\le2p_i\). Denote
\[
 \alpha=\max_i\sum_{j\sim i}|u_j|\le 1/128,\qquad
 \mu_u=\sum_{ij\in E}|u_i u_j|\le4\mu.
\tag{4}
\]
Products of the \(f_i\)'s have modulus at most one. In the remainder of the argument all symbols refer to the residual graph; use the original \(\mu\) as a valid bound in (4).

## 2. Controlling the entire support series by connected sets

Expanding the edge factors of (1), and dividing by \(\prod_i f_i\), gives the value at \(z=1\) of the polynomial
\[
 Z(z)=\sum_{F\subseteq E}\left(\prod_{e\in F}(\omega_e-1)\right)
              \left(\prod_{i\in V(F)}u_i\right)
               z^{|V(F)|}.
\tag{5}
\]
In particular \(Z(0)=1\), and its degree is at most \(n\). Group each nonempty \(F\) into its connected components on the vertices it touches. This is a disjoint-set partition function whose components \(S\) have size \(k\ge2\) and activity
\[
 w(S)=\left(\prod_{i\in S}u_i\right)
       \sum_{\substack{F\subseteq E(G[S])\\(S,F)\ {\rm connected}}}
                \prod_{e\in F}(\omega_e-1).
\tag{6}
\]
Collections of component vertex sets are allowed exactly when they are disjoint. There is no additional prohibition against an ambient edge joining two components because such edges are absent in \(F\).

For a finite totally ordered edge set, partition the connected \(F\)'s by their Kruskal tree \(T\). The inputs giving \(T\) consist of \(T\) plus any subset of the extra edges later than every edge on their path in \(T\): a violating extra edge would improve the tree, while an allowed one is skipped by the greedy procedure. Summing each interval multiplies its tree weight by a product of some \(\omega_e\)'s (each is \(1+(\omega_e-1)\)). This is the standard [Penrose tree inequality](https://arxiv.org/abs/0810.4703), here with the elementary spanning-tree partition. Since \(|\omega_e|\le1\) and \(|\omega_e-1|\le2\), it gives
\[
 |w(S)|\le 2^{k-1}\,t(G[S])\prod_{i\in S}|u_i|,
\tag{7}
\]
where \(t\) counts spanning trees. In particular one should not replace the connected sum by the absolute sum of all its connected edge sets before this step.

Sum (7) over size \(k\) by rooting each tree and ordering its children (a canonical root and order suffice to inject into the resulting count). The number of plane rooted shapes on \(k\) vertices is at most \(4^{k-1}\), for example by their contour walks. Allow repeated graph vertices when summing embeddings for an upper bound. Sum the root and its first child as an oriented edge for \(2\mu_u\), then each remaining node at cost at most \(\alpha\) by repeatedly summing leaves of the remaining branches. Consequently
\[
 \sum_{|S|=k}|w(S)|\le16\mu_u(8\alpha)^{k-2}.
\tag{8}
\]
If instead the root is a specified vertex \(v\), the same reasoning, now summing each of \(k-1\) children at cost \(\alpha\), gives
\[
 \sum_{S\ni v,\ |S|=k}|w(S)|\le |u_v|(8\alpha)^{k-1}.
\tag{9}
\]

For (2), the generating coefficients of (5) obey \(\sum_j|[z^j]Z|2^j\le e^{512\mu}\). Indeed from (8),
\[
 \sum_S 2^{|S|}|w(S)|
       \le64\mu_u/(1-16\alpha)<512\mu,
\]
where one may use \(\le\) for \(\mu=0\). Remove the disjointness constraint for the upper bound on the absolute coefficient sum, then use \(\prod_S(1+2^{|S|}|w(S)|)\le\exp(\sum_S2^{|S|}|w(S)|)\). Thus the tail beyond \(L=\lceil1024\mu\rceil+\ell\) at \(z=1\) has modulus at most \(2^{-\ell}\). For this argument no zero-free assertion is needed.

## 3. Exact coefficients and additive bit bounds

The coefficient for a fixed support \(S\) in (5) can be computed directly by inclusion–exclusion:
\[
 \sum_{F:V(F)=S}\prod_{e\in F}(\omega_e-1)
       =\sum_{B\subseteq S}(-1)^{|S|-|B|}
               \prod_{e\in E(G[B])}\omega_e .
\tag{10}
\]
This follows by first allowing support contained in \(B\), in which case the edge sum is exactly the displayed product. Enumerate all vertex subsets of size at most \(L\), using (10) for each. If a bound \(K\) or \(L\) exceeds the number of available bits one simply enumerates the whole corresponding cube. The work per branch is at most \((n+2)^{O(L+1)}\operatorname{poly}(N)\); conditioning costs at most \((n+2)^{O(K+1)}\) branches. The truncated physical-scale terms can be evaluated without dividing by the \(f_i\)'s: \(\prod_i f_i\prod_{i\in S}u_i=\prod_{i\in S}\beta_i p_i\prod_{i\notin S}f_i\). Across all terms and branches one can take a common Gaussian rational denominator consisting of the product of the original input denominators, including those of all vertex and edge phases. The original factors appear at most once per term and different phases absorbed into a residual vertex arose from different original edges. Numerator bit lengths grow only by the logarithm of the number of summed terms and the total input bit length. Alternatively generic rational arithmetic on these factored expressions gives the same polynomial bit bound. Thus the estimate is in the usual uniform bit model, not an exact-real model.

Each residual estimation error is weighted by its branch probability times a coefficient of modulus at most one. Summing errors costs at most \(2^{-\ell}\), not the number of branches times that bound. The discarded branches add at most \(2^{-\ell}\), proving the additive theorem with room for rounding the output.

## 4. Zero-freeness under the local weighted condition

For the local theorem (9) gives, for every \(v\) and \(|z|\le2\),
\[
 \sum_{S\ni v} |w(S)|\, |z|^{|S|}\,2^{|S|-1}
 \le 2|u_v|\frac{32\alpha}{1-32\alpha}<1/2.
\tag{11}
\]
Indeed \(|u_v|\le1/128\) at every nonisolated vertex. Let \(Z_W(z)\) restrict to component sets inside \(W\). Partition its configurations by whether \(v\) belongs to a component. For every nonempty \(W\) and \(v\in W\),
\[
 Z_W=Z_{W\setminus\{v\}}+
              \sum_{S\subseteq W,\ v\in S} w(S)z^{|S|}Z_{W\setminus S}.
\]
By induction on \(|W|\), assume all smaller \(Z\)'s nonzero and that each ratio for deleting one vertex has modulus at least \(1/2\). Then
\(|Z_{W\setminus S}/Z_{W\setminus\{v\}}|\le2^{|S|-1}\) by sequential deletion. Equation (11) bounds the modulus of the new ratio minus one by \(<1/2\) and establishes the induction. Thus \(Z\) is zero-free on \(|z|\le2\).

The analytic logarithm with value zero at zero now has tail at \(1\) bounded by \(n2^{-L'}\) beyond order \(L'\), by factoring its at most \(n\) roots. Its coefficients can be computed by formal division of \(Z'/Z\) and integration using (10), then exponentiating to relative error and multiplying the exact product of \(f_i\)'s. The elementary inequalities \(|\log Z(1)|\le n\sum_{j\ge1}2^{-j}/j\) and \(|e^w-1|\le e^{|w|}-1\) ensure polynomial numerical precision in the exponential step for \(L'=O(\log((n+1)/\varepsilon))\), even if \(|A|\) is small.

For bounded ordinary phase degree one computes the same log coefficients only on connected supports. Restrict \(Z\) to a downward-closed vertex subset on the phase graph, expand its formal log, and use ordinary Boolean-lattice inversion over the vertices. The coefficient assigned to support \(S\) is zero below degree \(|S|\), because \(z\) counts all occupied vertices, including repetitions in products of lower coefficients. It vanishes altogether on disconnected \(S\) because the restricted partition splits and its log adds. Enumerate connected supports by graph tree walks, at most \(n\max(1,\Delta)^{2(L'-1)}\) possible walks up to polynomial factors. Applying (10) and local formal arithmetic on each support gives polynomial time in \(N\) and \(1/\varepsilon\) for fixed \(\Delta\). No bound on \(\mu\) is used here.

## 5. Finite blocks with a designated reference symbol

Both theorems also hold for independent bounded-size alphabets instead of single bits. In each alphabet designate a symbol \(0\), set \(p_i=1-\Pr(X_i=0)\), and assume \(\beta_i(0)=1\), \(\omega_{ij}(0,x)=\omega_{ij}(x,0)=1\), and all the specified potential values have modulus at most one. In this version \(p_i\) need not be at most one half. The complexity constants may depend on the fixed alphabet bound; the score is still \(\mu=\sum_{ij}p_ip_j\).

Indeed the hub cutoff now counts nonreference symbols, and each chosen position has at most a fixed multiplicity of possible nonreference symbols. When a hub is fixed, the normalized potential leaves each residual reference unary equal to one. Replace the local tilt by \(f_i=\sum_x\Pr(X_i=x)\beta_i(x)\) and \(u_i(x)=\Pr(X_i=x)\beta_i(x)/f_i\) for nonreference symbols, so \(\sum_{x\ne0}|u_i(x)|\le2p_i\) for nonisolated vertices. Edge factors minus one vanish if either endpoint is reference. In (6), sum over the nonreference values on \(S\), and apply the tree bound for each fixed assignment; absolute summation then substitutes \(\sum_{x\ne0}|u_i(x)|\) for each \(|u_i|\), giving all the same estimates. For (10) evaluate the right side for each nonreference assignment to \(S\), multiply the local tilt weights, and sum. This adds only an exponential in the support size with fixed base. For the exact bit bound use the product of the input table denominators. The local nonvanishing recursion and connected-support proof apply to these same support coefficients.

A modulus-one pair potential can always be normalized as above by dividing out its reference row and column and absorbing the two factors into the unaries and a global phase. In particular one may use any most likely word of an affine Pauli selector block as the reference, applying translation of its free binary coordinates before reading the quadratic phase. No block law is assumed close to uniform in this section.

## 6. Application to arbitrary rational angles

A loopless Pauli flip multigraph of maximum degree two is a disjoint union of paths, simple cycles, doubled pairs (two-edge cycles), and isolated vertices. After deleting identity gates, an admissible computational transition has forced selectors on paths and exactly two complementary selector assignments on every cycle. Inadmissibility is detected by the binary incidence equation. For a cycle the sum of its two normalized positive branch weights is at most one: choose two distinct gate positions, drop the other factors which are at most one, and use Cauchy–Schwarz between the two probability columns whose selector bits are complements. The two normalized cycle probabilities themselves are rational because the common product square root cancels. Write a free bit for each cycle and complement its labeling to arrange \(p_i\le1/2\). Neither that complementation nor interleaving between different cycles changes the fact that the Pauli phase is quadratic modulo 4 in the free bits. Its even cross coefficients give \(\omega=-1\) on a phase-interaction graph, and linear factors give \(\beta_i\in\{1,i,-1,-i\}\), up to a constant phase.

The circuit amplitude is therefore (1) times a scalar of modulus at most one from forced selectors and cycle mass, and the scalar can be approximated to the needed absolute precision using elementary rational square-root bounds. If the weighted quantity \(\mu\) is bounded, this proves a fixed-accuracy deterministic polynomial-time algorithm for these Pauli circuits, with **no lower or upper angle bound**. For example \(n\) doubled pairs with minority probabilities \(O(1/\sqrt n)\) and \(O(n)\) phase interactions are allowed, however dense the individual vertex degrees may be. The result does not provide a fixed-accuracy polynomial bound for inputs of arbitrarily large \(\mu\).

There is also a conditional extension to the subcubic multigraphs with no triple edge. Run the contraction and packed-core reduction of [the double-edge theorem, Sections 3–4](FactorPauliDoubleEdges.md), retaining every selected heavy core branch. Up to that theorem's normalization of the remaining law, the contraction, positive mass bounds and core enumeration do not impose the angle bounds. For each retained core branch there are independent normalized laws on its affine blocks (ordinary doubled pairs, isolated quotient parallel pairs with any attached doubled pairs, and the original \(K_4\) blocks), with at most eight words per block. Choose a most likely word of each block; its minority probability and the phase-interaction graph between blocks can be computed exactly from their rational laws and the restricted quadratic phase. If the resulting score is bounded by a fixed \(M\) on each retained core branch, Section 5 gives a fixed-accuracy deterministic polynomial-time estimate even with arbitrary rational angles, for this additional certified range. Use the additive weighted error accounting of the double-edge theorem to combine the retained branches and omitted core mass. This is a per-branch score requirement, not a claim for unbounded scores or arbitrary triple edges.

Weighted cluster methods and connected-support enumeration have classical precedents in [Jackson, Procacci and Sokal](https://arxiv.org/abs/0810.4703) and [Patel and Regts](https://arxiv.org/abs/1607.01167). The bound (2) uses rare active hubs and a phase-edge-weight budget rather than ordinary graph degree or a uniform lower bound on input randomness. Run [verify_factor_weighted_quadratic_phase.py](verify_factor_weighted_quadratic_phase.py) in ordinary Python for exact finite checks.
