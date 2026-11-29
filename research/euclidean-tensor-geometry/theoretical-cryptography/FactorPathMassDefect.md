# Exact path-mass defect and certified simulation beyond simple flip patterns

Consider an explicitly ordered Pauli rotation circuit
\[
           U=\prod_e (I+i t_e P_e)/\sqrt{1+t_e^2},
\]
with Hermitian signed Pauli strings and arbitrary rational \(t_e\). Each gate's flip mask \(x_e\) is its vector of \(X/Y\) positions; masks of any weight, including zero, are allowed. Put these columns in a binary matrix \(A\) on the gate coordinates \(E\). For the computational transition from \(a\) to \(b\), the selector fiber is
\[
 S=\{s:As=a+b\},\qquad C=\ker A,\quad k=\dim C.
\]
An empty fiber has amplitude zero. Otherwise \(S\) is an affine coset of \(C\). Write the positive normalized branch weights
\[
 a_e(0)=\frac1{\sqrt{1+t_e^2}},\qquad
 a_e(1)=\frac{|t_e|}{\sqrt{1+t_e^2}},\qquad
 s_e=a_e(0)+a_e(1).
\]
We keep the use of \(s_e\) as a real normalization distinct from a whole selector word \(s\) and its bits \(s(e)\). The amplitude has path expansion
\[
                 \sum_{s\in S} i^{Q(s)}\prod_e a_e(s(e)),
\tag{1}
\]
where \(Q\) is explicitly quadratic modulo four (the cross coefficients are even). In the standard \(i^{\#Y}X^{x_e}Z^{z_e}\) convention the \(Z\)-sign of an active gate is the parity of its \(Z\)-mask evaluated at the input plus all earlier active flips. This yields just unary and pair terms; the selected \(i\)'s and the signs of \(t_e,P_e\) give unary terms. No commutativity or small Pauli weight is assumed.

The following three results distinguish different normalization promises.

* The exact worst-case **positive path mass** for a nonempty fiber, over all normalized magnitude pairs, is \(2^{D/2}\), where
\[
              D=\max_{R\subseteq E}\{|R|-2\operatorname{rank} A_R\}.
\tag{2}
\]
\(D\) is polynomially computable and is also the sharp worst-case exponent for a normalized single-path importance sample's second moment.
* Deleting a set of coordinates so that the remaining flip columns split into two independent sets gives a gate-specific weighted substitute for (2). In particular, on **subcubic two-flip multigraphs with arbitrarily many triple edges**, fixed-accuracy deterministic estimation is possible whenever the product of the smallest \(s_e\) in each triple bundle stays bounded. No lower bound on individual tangent magnitudes is required.
* A separate deterministic certificate works for **any** flip matrix, with a polynomially recognizable angle/matroid promise. For a fixed integer \(q\ge1\) and a coordinate information set \(I\) of \(C\), set
\[
 b_e=\begin{cases}
       2^{-1/2}, & |t_e|=1,\\
       \big(a_e(0)^q+a_e(1)^q\big)^{1/q}, & |t_e|\ne1,
      \end{cases}\qquad
              K_q(I)=\prod_{e\in I}s_e\prod_{e\notin I} b_e .
\tag{3}
\]
If \(\min_I K_q(I)\) is bounded by a fixed constant, the complex amplitude has a uniform deterministic polynomial-time estimator at every fixed requested additive error. The minimizing \(I\) comes from a minimum-weight basis, without searching angle patterns.

These are restrictions on a given circuit representation, not a proof that all circuits can be reduced to one of them. In particular, the zero-defect promise by itself is **not** shown to give deterministic simulation for all angles. Standard \(\mathsf P\) versus \(\mathsf{BQP}\) remains open.

## 1. An exact matroid/normalization identity

For coordinate set \(J\), write \(r_C(J)\) for the dimension of the projection of \(C\) on \(J\). This is the rank oracle of the coordinate linear matroid \(M_C\); an independent set gives a surjective projection, and a basis \(I\) is an information set, determining the selector uniquely in every nonempty fiber. Let \(C_R\) be the subcode supported inside \(R\). Then
\[
        k-r_C(E\setminus R)=\dim C_R
                 =|R|-\operatorname{rank} A_R .
\]
By the [Edmonds–Fulkerson matroid union theorem](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf), the maximum size of a union of two independent sets of \(M_C\) is
\[
    u=\min_{J\subseteq E}(|E\setminus J|+2r_C(J))
      =2k-\max_R(2\dim C_R-|R|)=2k-D .
\tag{4}
\]
Choose the two sets disjoint; overlap can be removed without changing their union. Ignoring all other factors, which each lie in \([0,1]\), apply Cauchy–Schwarz to their products on \(S\). The sum of the squared product on either independent set \(I_i\) is exactly \(2^{k-|I_i|}\), because every projected word occurs that many times and each coordinate squared pair sums to one. Hence for any normalized magnitudes
\[
                 \sum_{s\in S}\prod_e a_e(s(e))
                             \le 2^{k-u/2}=2^{D/2}.
\tag{5}
\]
Conversely fix an \(R\) attaining (2) and a selector \(s_0\in S\). Outside \(R\) concentrate each magnitude pair at \(s_0(e)\); on \(R\) take the balanced pair. This leaves precisely the \(2^{\dim C_R}\) words in \(s_0+C_R\), all of weight \(2^{-|R|/2}\). Equality in (5) follows. For finite rational tangents this is a supremum, since a point mass at one may require \(|t_e|\to\infty\); for the return fiber \(As=0\) use \(s_0=0\), so \(t_e\in\{0,1\}\) attains it.

This is a coordinate-map case of the known [sharp discrete Hölder–Brascamp–Lieb theorem of Christ](https://arxiv.org/abs/1307.8442). The short matroid proof also gives the information sets used below. On the primal column matroid of \(A\), the same union formula says \(D\) is the minimum number of coordinates to delete before the remaining columns can be partitioned into two independent sets. Both union witnesses can be found in polynomial time by matroid partition with a Gaussian-elimination independence oracle. In particular \(D\) is invariant under a time-independent change of computational basis by an invertible binary linear map of the flip masks.

For two-flip masks the rank oracle is graphic, so \(D=0\) exactly when the edge multiset can be partitioned into two forests. An isolated triple edge contributes \(D=1\) (a double contributes zero), and a \(K_5\) component contributes \(D=2\). Defects add across matroid direct summands. A subcubic loopless graph with no triple edge has \(D=0\): each connected edge subgraph on \(v\) vertices has at most \(2(v-1)\) edges, from degree counting for \(v\ge4\), and directly for \(v=2,3\). More generally a 3-edge-connected loopless graph of maximum degree four has \(D\le2\): on each proper connected vertex set its cut consumes at least three degrees, so the induced edge count is at most \(2v-2\); on the full graph the bound is \(2v\). The component-wise rank formula then gives the claim for all edge subsets \(R\). These observations are about normalization, not deterministic simulation of every graph in those classes.

## 2. Sharp importance bounds, and angle-weighted deletions

Take disjoint independent sets of \(M_C\) attaining union size \(2k-D\). Extend the first to an information set \(I\). Any basis extension must use coordinates in the second set: an extension outside their union would contradict maximality of the union. Thus there is an independent set \(J\) disjoint from \(I\) of size \(k-D\) leftover from the second set. Draw bits on \(I\) independently with probabilities \(a_e(\cdot)^2\), and recover the unique selector in the fiber by Gaussian elimination. The usual importance sample for (1) is
\[
       i^{Q(s)}\frac{\prod_{e\notin I}a_e(s(e))}
                          {\prod_{e\in I}a_e(s(e))}.
\]
Never divide by zero: a zero probability bit value is not sampled, and paths excluded in this way have zero amplitude. Its second moment is at most \(\sum_{s\in S}\prod_{e\notin I}a_e(s(e))^2\le2^D\), using only the factors in \(J\). This permits additive error \(\varepsilon\) with failure \(\delta\) in \(O(2^D\varepsilon^{-2}\log(1/\delta))\) samples by Chebyshev and real/imaginary median of independent means. The rational draws \(a_e(\cdot)^2\) can be made by rejection on integer intervals with polynomially bounded failure cutoffs. Sample ratios can be computed to the desired additive precision using polynomial bit length: all input factors are rational times square roots of rationals, with numerator and denominator scales at most singly exponential in input bit length. Thus \(D=O(\log N)\) gives randomized polynomial time at inverse-polynomial precision.

This is a sharp second-moment bound, not a universal variance lower bound for all algorithms. For any proposal law producing an unbiased single-path ratio estimator, its second moment is at least the square of the positive mass by Cauchy–Schwarz, with equality for probabilities proportional to absolute path weights if they could be sampled efficiently. By (5), even this optimum has worst-angle second moment \(2^D\). Also for a particular basis \(I\), the exact worst-angle second moment of the squared-product proposal is \(2^{k-r_C(E\setminus I)}\), since each value on the complement projection has that multiplicity. Attain it by concentrating complementary weights on one projected value and keeping the proposal weights on \(I\) strictly positive. Minimizing this bound over \(I\) recovers (4). This is ordinary importance sampling in the spirit of [Van den Nest's computationally tractable-state overlaps](https://arxiv.org/abs/0911.1624); the role of (4) is to identify a sharp, computable flip-matrix parameter for these paths.

A different, angle-dependent bound can be much smaller. Choose a deletion set \(R\) such that the remaining primal columns split into two independent sets. Condition on the selector values on \(R\). The remaining fiber, if nonempty, has zero defect, for every conditioned choice. Draw the removed selectors independently with probabilities \(a_e(\cdot)/s_e\), then use the zero-defect squared-product estimator in the residual fiber. Multiply the result by \(S_R=\prod_{e\in R}s_e\), putting any fixed-path phase in that result. Its second moment is at most \(S_R^2\). Thus \(S_R\le\operatorname{poly}(N)\) is another randomized polynomial-time certificate, even for large \(D\).

The minimum \(S_R\) is computable without approximating logarithms: the complementation of \(R\) should be a maximum-weight independent set of the union of two copies of the primal column matroid, with weights \(\log s_e\ge0\). The matroid greedy algorithm uses just the order of those weights. Compare \(s_e^2=(1+|t_e|)^2/(1+t_e^2)\) exactly. Feasibility of a set in the union is checked by matroid partition. This optimizes the certified product, not the actual instance-wise optimal variance or normalization.

## 3. Deterministic use of a bounded deletion product

Suppose the residual simulation after fixing the deletion selectors is known to be deterministic polynomial time at fixed error uniformly over each conditioned fiber. Then \(S_R\) bounded by a fixed constant suffices to do the outer averaging deterministically **even if \(|R|\) is not bounded**. Write \(p_e=\min(a_e(0),a_e(1))/s_e\) for the minority choice probability on \(R\), so \(p_e\le1/2\). Squared normalization gives
\[
          \log s_e=-\tfrac12\log(1-2p_e(1-p_e))
                      \ge p_e(1-p_e)\ge p_e/2 .
\]
Consequently \(\lambda=\sum_{e\in R}p_e\le2\log S_R\). The number of minority choices has exponential moment \(\mathbb E2^{\mathrm{count}}\le e^\lambda\). Enumerate only assignments with at most \(\lceil2\lambda\rceil+\lceil\log_2(8\max(1,S_R)/\varepsilon)\rceil\) minorities. The omitted normalized mass is at most \(\varepsilon/(8\max(1,S_R))\), while each conditioned physical amplitude has modulus at most one. Under the fixed-constant promise the cutoff and the residual accuracy \(\varepsilon/(4\max(1,S_R))\) are fixed constants. Scale by \(S_R\) and average the retained probabilities; the error is less than \(\varepsilon\). A supplied constant upper bound on \(S_R\) gives conservative rational cutoffs instead of taking numerical logarithms.

For the subcubic loopless two-flip class, a triple bundle is isolated in the flip multigraph (its gates may still have off-component \(Z\)-masks). Remove one gate of smallest \(s_e\) from each triple. Their product is the minimum deletion product, since the flip matroid splits by components and each triple must lose a column. Every residual graph now has no triple edge. Conditioning any removed selector either replaces its gate by an identity or a fixed Pauli monomial with known scalar. Move the fixed Paulis to the end by conjugating remaining rotations, which only changes their tangent signs, then adjust the target basis word and coordinate phase. Equivalently fix these variables in (1); its quadratic phase and affine selector structure persist. The conditional result is a computational transition of a circuit covered by [the fixed-error no-triple theorem](FactorWeightedSchurDichotomy.md). This proves the stated deterministic extension to arbitrarily many triple bundles with bounded deletion product. The [PromiseBQP-complete triple family](FactorPauliTripleBoundary.md) uses tangents of magnitudes \(1\) or \(1/2\), whose deletion factors are all bounded away from one; when the number of bundles grows, that family does not satisfy this bounded product promise.

## 4. Deterministic angular certificates without a graph

Let \(I\) be any information set. Draw its selector bits independently with probabilities \(a_e(\cdot)/s_e\). These are rational, with bit-one probability \(|t_e|/(1+|t_e|)\). The remaining coordinates are affine in the free bits. Split the outside coordinates into balanced \(B=\{e\notin I:|t_e|=1\}\) and the unbalanced set \(J=(E\setminus I)\setminus B\). The balanced factors are constant \(2^{-|B|/2}\). Let \(\Lambda\) be the vector of affine selector values on \(J\); its rank is arbitrary. Let
\[
        F(v)=\mathbb E\big[i^{Q(s)}\mathbf1_{\{\Lambda(s)=v\}}\big],
           \qquad w(v)=\prod_{e\in J}a_e(v(e)).
\]
Then (1) equals \(K_0\sum_v w(v)F(v)\), where \(K_0=2^{-|B|/2}\prod_{e\in I}s_e\), and \(\|F\|_1\le1\). The phase remains binary quadratic modulo four after affine substitution; a binary affine parity as a mod-four integer is a linear term plus even quadratic correction, and even cross terms only need the parity of each factor. Hence the [arbitrary-rank simultaneous fiber estimator](FactorWeightedSchurDichotomy.md) computes a sparse table \(T\) with pointwise accuracy \(\eta\) for a constant requested \(\eta\). An affine offset only relabels the output.

One must not sum the pointwise errors naively over every possible label. Instead discard entries of \(T\) whose modulus is below \(2\eta\). Every retained label has \(|F(v)|\ge\eta\), so their number is at most \(1/\eta\), and the retained table \(T'\) has \(\|T'\|_1\le2\). This filtering costs at most \(3\eta\) pointwise, including labels not present. Thus for dual exponents \(p,q\) (\(p=\infty\) when \(q=1\)),
\[
        \|F-T'\|_p\le
             \|F-T'\|_1^{1/p}\|F-T'\|_\infty^{1-1/p}
                  \le 3\eta^{1/q}.
\tag{6}
\]
By product factorization of the outside weight norm, \(K_0\|w\|_q=K_q(I)\) from (3). Hölder and (6) give amplitude error at most \(3K_q(I)\eta^{1/q}\), with no factor exponential in the number of outside labels. If \(q\) and a bound on \(K_q(I)\) are fixed, choose a constant \(\eta\) appropriate to the required error. The resulting amplitude calculation only sums over \(T'\)'s sparse support. The weights times \(K_0\) can be represented with common square-root normalization \((\prod_e(1+t_e^2))^{-1/2}\) and the rational numerator \(\prod_{e\in I}(1+|t_e|)\prod_{j\in J}|t_j|^{v(j)}\). Products, exact filtering comparisons, and final rounding therefore have polynomial bit complexity, not an exact-real cost. If \(K_q(I)\) is below the requested error, the true amplitude is already small by Hölder and \(\|F\|_1\le1\). With only a polynomial bound on \(K_q(I)\), this same reasoning using [the layered estimator](FactorLayeredProductPRG.md) gives quasipolynomial, not asserted polynomial, time.

To minimize \(K_q(I)\) note that (3) is \(\prod_e b_e\) times the product of \(s_e/b_e\) on the chosen basis. Use minimum-weight matroid basis greedy with weights \(\log(s_e/b_e)\). The order is exact for fixed integral \(q\): on balanced coordinates the ratio is 2; elsewhere its \(q\)-th power is \((1+|t_e|)^q/(1+|t_e|^q)\). One can compare \(K_q(I)^{2q}\) to a rational promised bound using rational products. In particular for \(q=2\) it suffices that \(2k-|E|\) and the number of outside unbalanced coordinates in this minimizing basis are bounded above by constants, using \(s_e\le\sqrt2\). This is only a simpler sufficient promise, not the general criterion (3). Near-balanced coordinates can also be rounded to signed tangents of magnitude one on a specified subset with \(\sum|t_e-t'_e|\le\varepsilon/4\): the corresponding operator angle errors are at most those tangent differences because \(\arctan\) is 1-Lipschitz, and a telescoping unitary norm bound controls the change in amplitude.

Even \(D=0\) does not force (3) for any fixed \(q\). For example take isolated doubled edges, both tangent magnitudes a common \(0<t<1\). Every information basis for the return fiber must take one selector from each pair. Its contribution to (3) is at least \((1+t)/(1+t^2)>1\) because an \(\ell_q\) norm is at least its maximum entry; hence (3) can grow exponentially. Those particular circuits can instead use the independent small-block estimator of the no-triple theorem. Thus the two deterministic routes use different factorizations; neither can be inferred from (5) alone.

Run [verify_factor_path_mass_defect.py](verify_factor_path_mass_defect.py) in ordinary Python for finite rank/union identities, sharp mass and second moment witnesses, the weighted deletion test, and exact normalized signed-fiber evaluation on assorted binary matrices.
