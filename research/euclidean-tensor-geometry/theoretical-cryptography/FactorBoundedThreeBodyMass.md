# Fixed-error estimation under bounded true three-body probability mass

Consider independent finite-alphabet symbols \(X_i\), each with at most \(K\) possible values and an explicitly given rational law. Choose a most probable reference in each block. Local and pair phases may be arbitrary explicit tables of roots of unity of a fixed order \(m\). The ternary phase is given by explicit tables of the same order, **normalized to one when any of the three symbols is its reference**. Equivalently one may first normalize general ternary tables by moving their lower-order faces into the pair and unary terms, then measure the condition below on the remaining tables.

A nonreference *type* \(u=(i,x)\) has occurrence indicator \(I_u=\mathbf1_{\{X_i=x\}}\) and probability \(p_u\). For each ternary table and each choice of three nonreference types in its three blocks, represent its nonidentity entry as \(w_e^{\prod_{u\in e} I_u}\), with \(w_e\) an \(m\)-th root. Merge duplicates and remove identities. Let \(E_3\) be the resulting typed three-edges. The *true* weighted mass is
\[
                        \mu=\sum_{e\in E_3}\prod_{u\in e}p_u .
\tag{1}
\]
This is the expected number of nontrivial ternary factors activated under the original product law. It does **not** count each two-coordinate co-incidence as active. No bound is imposed on the number, degree, bias, or weighted mass of the pair interactions.

**Theorem.** For fixed \(m,K\), any fixed upper bound on \(\mu\), and any fixed rational additive error \(0<\varepsilon<1\), there is a uniform deterministic polynomial-time algorithm to estimate the mean of the full complex phase. It can in fact output a sparse table simultaneously estimating every unnormalized phased fiber over an additive label \(\sum_i h_i(X_i)\) in any explicitly given finite abelian product of cyclic groups. The entries are pointwise additive estimates, with absent labels interpreted as zero. The exponent depends on the fixed parameters and is computable; this is not an FPTAS.

For example, with \(n\) one-bit blocks of minority probability \(1/n\) and a nonidentity entry on every triple, (1) is at most \(1/6\), while the weighted two-coordinate co-incidence sum **with each triple's pairs counted separately** grows linearly in \(n\). The theorem also permits many triples sharing a tiny-probability pair, even when their conditional expected count given that pair is large.

This is an extension from [arbitrary modular pair phases](FactorModularResidueDescent.md) with a bounded **higher-order occurrence** assumption. It neither estimates arbitrary-mass cubic phases in polynomial time nor addresses the potentially exponential normalization of unrestricted quantum paths. Standard \(\mathsf P\) versus \(\mathsf{BQP}\) remains open.

## 1. Normalize and split the large conditional codegrees

If needed, write a ternary exponent table \(q(x,y,z)\in\mathbb Z/m\) as a sum of its mixed inclusion–exclusion difference from reference and an exponent depending on at most two symbols in each term. This is ordinary Möbius inclusion–exclusion on the three positions: the full mixed difference vanishes on a reference slice. Absorb the other terms into the dense pair/unitary background. References have probability at least \(1/K\). Delete probability-zero types. A hyperedge uses three distinct blocks, and no duplicated typed edge remains.

For a proper nonempty type subset \(S\) of a possible edge, define its weighted conditional degree by
\[
       d(S)=\sum_{e\supseteq S}\prod_{u\in e\setminus S}p_u .
\]
In any current product branch this notation uses its current type probabilities and current ternary edge set. The identities \(\sum_{|S|=j} p_Sd(S)=\binom3j\mu\) for \(j=1,2\) follow by counting each edge. Here \(p_S=\prod_{u\in S}p_u\).

Choose an integer \(M\ge K^6\mu+1\), a dyadic error budget \(2^{-\ell}\) with \(\ell=\lceil\log_2(64/\varepsilon)\rceil\), and a rational \(\tau>0\) with
\[
   \tau\le1/64,\qquad
   \tau\le \frac{\varepsilon}{128(M+1)\,2^{4M+128}}.
\tag{2}
\]
Their values can be computed from the input masses; under the fixed-parameter hypotheses these are bounded parameters independently of input size.

First let \(H_1\) contain the types \(u\) with \(d(\{u\})>\tau/K^4\). Their total probability mass is at most \(3\mu K^4/\tau\). For each block reveal whether one of its \(H_1\)-types is chosen, and which if so. This is a product restriction: a chosen type fixes that block, and a block with no chosen hub is conditioned to avoid its hub types. For a set \(H\) of such types of total probability \(\lambda_H\), the number of chosen hubs has \(\mathbb E 2^{\mathrm{count}}\le e^{\lambda_H}\). Thus one may enumerate only compatible assignments with at most \(\lceil2\lambda_H\rceil+\ell\) chosen types and drop probability at most \(2^{-\ell}\). Existing lower-order phases and output tags are retained throughout. In a conditioned branch a ternary factor touching a fixed block vanishes as an interaction if the type is not selected, and becomes a phase of order at most two otherwise. Absorb these into the pair/unary background when appropriate. Unfixed blocks keep the reference, so their type probabilities are at most \(K\) times the previous probabilities.

In an \(H_1\)-branch denote the new masses by \(q_u\) and the remaining ternary mass by \(\mu_1\le K^3\mu\). Call a pair of types \(a\) high if its conditional degree in this branch exceeds \(\tau/K\). The graph of high pairs has weighted mass
\[
            \lambda=\sum_{a\ {\rm high}}q_a\le 3K\mu_1/\tau.
\tag{3}
\]
Assign every remaining three-edge containing a high pair to one of its high pairs, in a fixed canonical order. For the edges assigned to \(a=\{u,v\}\) their combined phase is
\[
           1+I_u I_v\big(g_a(X)-1\big),\qquad
           g_a(X)=\prod_{e\ {\rm assigned}\ a}
                           w_e^{I_{e\setminus a}} .
\tag{4}
\]
The third-type product \(g_a\) has modulus one and is a product of unary phase factors of the original symbols. Call the unassigned edges **stable**.

Next reveal the high-pair graph's hub types \(H_2\) with weighted neighbor mass (using \(q\)) exceeding \(1/(256K)\). Their total mass is at most \(512K\lambda\). Use the same compatible assignment cutoff and drop another probability at most \(2^{-\ell}\), now in each \(H_1\)-branch. When conditioning a trigger in (4), if an unavailable type is required it disappears. If one endpoint is fixed and matches, each original factor in the trigger becomes at most pairwise; if both endpoints match, it becomes unary at most. If both endpoints remain live, any fixed third symbol just contributes a constant multiplier to \(g_a\) or no multiplier. Thus the remaining trigger edges retain form (4), as well as any dense pair background. Bounds only improve if a constant trigger is absorbed as pairwise.

In each retained \(H_2\)-branch the remaining (4) graph has weighted mass at most \(K^2\lambda\) and max weighted neighbor mass at most \(1/256\). For stable three-edges whose blocks all remain live, their total mass is at most \(K^6\mu\le M\), and every proper nonempty conditional degree is at most \(\tau\). For singleton degrees use their original bound \(\tau/K^4\) off the \(H_1\)-types and two conditioning multipliers, each at most \(K\) for the probability of each of the other two types. For pair degrees the unassigned criterion gives \(\tau/K\) in the \(H_1\)-branch, and the last conditioning costs at most \(K\). Deleting edges, fixing blocks or excluding types causes no additional increases beyond these multipliers. Stable edges touching fixed blocks have already been handled as lower order.

## 2. A block-disjoint expansion for the stable terms

Work in one retained branch, now with its current product law. Let \(\Phi_0\) denote **all** the other phase factors, including the trigger product, and optionally multiply by one label indicator. Then \(|\Phi_0|\le1\). For stable three-edges \(e\), set \(I_e=\prod_{u\in e}I_u\) and \(a_e=w_e-1\), so \(|a_e|\le2\). Consider
\[
    P_{\rm match}(X)
         =\sum_{\mathcal A\ \rm block\text{-}disjoint}
                    \prod_{e\in\mathcal A}a_e I_e .
\tag{5}
\]
The empty collection contributes one. Here block-disjoint—not merely type-disjoint—ensures ordinary independence of a collection of occurrences from the product law.

On every assignment where no two active edges share a block, (5) equals the full stable multiplier \(\prod_e(1+a_e I_e)\) exactly. Let \(B\) be the bad event of an overlapping active pair. Incompatible types on a common block cannot occur simultaneously. For compatible distinct active edges with shared blocks, their common types form a proper nonempty subset of each. Thus summing their pair occurrence probabilities over unordered pairs is at most \(6M\tau\): for each first edge, sum the conditional probabilities for each of its at most six possible proper nonempty intersections. This estimate also bounds \(\Pr(B)\).

It is important that merely dropping \(\Pr(B)\) is insufficient: (5) is not pointwise bounded by one on that event. For a fixed compatible overlapping pair let \(U\) be its union of types, and condition on all types in \(U\) occurring. This fixes at most six blocks. The sum of conditional stable-edge occurrence probabilities is at most \(M+20+64\tau\). Indeed edges disjoint from those blocks contribute at most \(M\); edges contained in \(U\) contribute at most \(\binom63=20\); all others with positive conditional probability intersect \(U\) in at most two types, and each such intersection subset contributes at most its conditional-degree bound \(\tau\). Edges inconsistent with the fixed values have conditional probability zero. Under this conditioning, the occurrence indicators of any block-disjoint collection are still independent, as its unfixed variable sets are disjoint. Hence
\[
 \mathbb E[|P_{\rm match}|\mid U]
          \le \prod_e(1+2\Pr[I_e=1\mid U])
          \le \exp(2M+40+128\tau).
\]
The parenthesized notation means the event that all types in \(U\) occur. Combining the bad-event bounds, for *any* \(|\Phi_0|\le1\),
\[
  \left|\mathbb E\big[\Phi_0\big(\prod_e(1+a_eI_e)-P_{\rm match}\big)\big]\right|
       \le 6M\tau\big(1+\exp(2M+40+128\tau)\big)
       <\varepsilon/16 .
\tag{6}
\]
The constants follow from (2) and \(e^x\le2^{2x}\) for \(x\ge0\).

A block-disjoint \(j\)-edge collection has occurrence probability \(\prod_e p_e\). Therefore the absolute weights of the \(j\)-edge conditions after averaging are bounded by \((2M)^j/j!\). Summing with a factor \(2^j\) is at most \(e^{4M}\le2^{8M}\). Truncate (5) to collections of at most \(8M+\ell\) edges, incurring at most \(2^{-\ell}\) additional error. Enumerate those collections and condition on their types, factoring out their exact occurrence probabilities. The sum of the absolute averaged weights of the retained collections is at most \(e^{2M}\le2^{4M}\). We need an additive estimator of the remaining phases to accuracy \(2^{-\ell-4M}\) per conditioned collection. Fixing such blocks does not alter other blocks' type probabilities; it deletes trigger edges or turns incident ones into lower-order phases by the same rules as before. Its trigger graph consequently retains the weighted mass and neighbor bounds.

This step is performed **before** approximating the trigger product. That gives (6) with an actual unit-modulus background, avoiding any dependence of \(\tau\) on the potentially large trigger expansion error multiplier. The overlap estimate is similar in spirit to a dependency-graph calculation in [Arratia–Goldstein–Gordon](https://doi.org/10.1214/aop/1176991491); the substitution here approximates a product of arbitrary complex factors against a potentially correlated bounded background, and does not replace that background by an independent Poisson law.

## 3. Pointwise tree control for the trigger product

For the remaining graph \(G_2\) let \(\rho\) be its weighted edge sum and \(\alpha\le1/256\) its max weighted neighbor mass. Write its product from (4) as
\[
          \sum_W I_W\,\gamma_W(X),\qquad
  \gamma_W(X)=\sum_{B'\subseteq W}(-1)^{|W|-|B'|}
                     \prod_{a\in E(G_2[B'])}g_a(X).
\tag{7}
\]
This is the exact support expansion by inclusion–exclusion. Its coefficients are **functions of the full word**, not independent constants. For each fixed word, connected edge sets with the same spanning tree contribute the product of tree factors \(g_a-1\) times optional factors \(g_a\); use the [Kruskal interval/tree argument](FactorWeightedSchurDichotomy.md). The connected coefficient on \(C\) has absolute value at most \(2^{|C|-1}\) times the number of spanning trees of \(G_2[C]\). In particular there is a uniform **per-support** majorant \(\Gamma_W\) for \(|\gamma_W(X)|\): sum the products of these connected bounds over partitions of \(W\) into connected sets of size at least two, taking \(\Gamma_\varnothing=1\). It is independent of \(X\). The entire weighted majorant obeys
\[
           \sum_W 2^{|W|}\Gamma_W \prod_{u\in W}p_u\le2^{150\rho}.
\tag{8}
\]
Indeed the sum of connected \(k\)-type majorants after weighting is at most \(16\rho(8\alpha)^{k-2}\) by rooting and ordering trees, charging the first oriented edge to \(2\rho\) and each later vertex to \(\alpha\), as in the binary weighted phase theorem. To get (8) sum \(2^k\) times this bound and relax component disjointness, majorizing by the exponential of the connected sum. This bound applies even before incompatible supports are removed, since their weight terms are nonnegative in the majorant.

For a compatible \(W\), the expected absolute tail contribution is at most \(\Gamma_W p_W\), including any other bounded background and label indicator. Fix \(\ell'=\ell+4M\) and truncate to \(|W|\le\lceil150\rho\rceil+\ell'+2\). The tail is at most \(2^{-\ell'-2}\) by (8). Skip incompatible \(W\) and skip a nonempty \(W\) if \(G_2[W]\) has an isolated vertex: its coefficient vanishes identically by (7). On all other \(W\), \(\Gamma_W\ge1\), by partitioning \(W\) into its connected components. This last observation matters for numerical error: the retained \(2^{|W|}\) inclusion–exclusion summands need not inherit cancellations of \(\gamma_W\), but
\[
          \sum_{W\ \rm used}2^{|W|}p_W
                       \le \sum_W2^{|W|}\Gamma_W p_W\le2^{150\rho}.
\tag{9}
\]

Condition on the symbols of each used \(W\), factor out \(p_W\), and evaluate every retained summand of (7). Each product of \(g_a\)'s is a product of unary phases, which may be absorbed into the local factors. The background is now purely pairwise and local, with exactly the situation of [the modular pair estimator](FactorModularResidueDescent.md). Fixed symbols and additive output tags cause only specified shifts. Use accuracy \(\eta=2^{-\ell'-\lceil150\rho\rceil-2}\) in every such pair-estimator call. Equation (9) amplifies their error by at most \(2^{150\rho}\); combined with the trigger tail this is at most \(2^{-\ell'}\) per conditioned stable collection. This applies to all output labels simultaneously, and one merges only the sparse tables. All trigger and background roots stay of order dividing the fixed \(m\).

## 4. Error and complexity

The two hub conditioning tails each cost at most \(2^{-\ell}\) by averaging branches with probability weights. The stable replacement incurs \(<\varepsilon/16\), truncating its matchings costs at most \(2^{-\ell}\), and its absolute weight bound \(2^{4M}\) on the remaining estimates costs at most \(2^{-\ell}\) more. Thus the final error is less than \(\varepsilon\). Each of these bounds is uniform in the requested label, not a claim of total variation distance over a large group. There is no division by the probability of any output label.

Under the promised fixed parameters, the two types of hub cutoffs, the stable matching size cutoff, the trigger support cutoff, and the recursion parameters of the pair estimator depend only on those parameters. In particular the after-conditioning weighted trigger mass has upper bound \(K^2\lambda\le3K^3\mu_1/\tau\) from (3). Each family at fixed cutoff is enumerated in a polynomial in the input bit length. Branch probabilities and conditional laws require only products or ratios of rational table entries and sums. Fixed-order roots can be represented in a fixed cyclotomic field as in the pair estimator. There are only polynomially many exact operations and polynomially many retained estimates at fixed parameters; their denominators and numerators have polynomial bit length. Incompatible type sets never enter a probability product. This establishes the promised uniform deterministic fixed-error bound.

## 5. Why a simple triple-axis Gaussian pivot does not settle arbitrary mass

For comparison, over \(\mathbb F_2\) put \(F(i,j)=\mathbf1_{\{i\le j\}}\) for \(1\le i,j\le n\), and define
\[
                 T(i,j,k)=F(i,j)+F(j,k)+F(k,i).
\]
On the diagonal it is one; whenever exactly two indices coincide it is zero, since \(F(i,i)=1\) and \(F(i,j)+F(j,i)=1\) for \(i\ne j\). Hence a simultaneous three-axis scalar pivot method which picks coordinate \(i,i,i\), and on each axis zeros the contraction with the other two pivot coordinates, merely deletes that coordinate on each axis and performs \(n\) pivots. Nevertheless \(T\) has slice rank at most three: each displayed summand is constant in the remaining index. Its trilinear fair-input bias is at least \(1/8\) uniformly in \(n\). Indeed set \(s(x)=\sum_i x_i\). On \(s(x)=s(y)=0\) the trilinear expression equals \(s(z)x^T F y\); the event of these two parities is of probability \(1/4\), and conditional on them \(x^TFy\) vanishes with probability at least \(1/2\). For each \(x,y\) the average over \(z\) is the \(0/1\) indicator that the linear form vanishes. There is no off-event negative contribution. In fact the bias tends to \(1/8\): the form \(F\) restricted bilinearly to the two even-parity hyperplanes has rank \(n-1\), because \(F\) is invertible and the only nonzero vector mapped by \(F^T\) into the span of the all-ones vector is its inverse image \(e_1\), of odd parity. Thus the two-even event contributes \(1/8+2^{-n-2}\). On either mixed-parity event the linear vanishing condition forces at most one word on the even side (since \(F\) and \(F^T\) are invertible and the nonzero inverse images of the all-ones vector are odd). On the two-odd event, for each \(x\) the allowed \(y\)'s lie in at most two translates specified by \(F^T y=Fx+A\mathbf1\), \(A\in\mathbb F_2\); at most one is odd because their difference is \(e_1\). Hence all three remaining cases contribute at most \(3\cdot 2^{-n-1}\).

This rules out only the naïve scalar three-axis pivot-count inference, not genuine tensor rank methods. See [Moshkovitz–Zhu's differential Schur complement](https://arxiv.org/abs/2603.11038) and [the recent finite-field partition/analytic rank result](https://arxiv.org/abs/2611.30721) for other rank notions under uniform evaluation. Neither the counterexample nor our bounded-mass algorithm gives a structural dichotomy for arbitrary biased cubic phases.

Run [verify_factor_bounded_three_body_mass.py](verify_factor_bounded_three_body_mass.py) in ordinary Python for finite exact checks of type conditioning, overlap bounds, trigger expansion with signed phases, and the scalar-pivot counterexample.
