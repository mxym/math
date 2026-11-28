# A CRT factorization of forward convolution: peak versus unit-point approximation

**Scope.** We evaluate a fully given law on a finite ring. There is no hidden input, key, deployed parameter set, or search problem. The source model is a point mass mixed with a uniform ideal law, not a general Ring-LWE noise model.

Let
\[
 R=\mathbb F_q[T]/(f),\qquad f=\prod_{j=1}^n P_j^{e_j},\qquad Q_j=q^{\deg P_j},
\]
with a dense polynomial representation and the labeled factorization supplied as part of the input. The statements also apply to a given product of finite chain rings (in a representation of size at least the total chain length and bit length of the residue sizes) with residue-field sizes \(Q_j\), where the ideals form the same chains. Write the \(j\)-th chain by exponents \(0,\ldots,e_j\), where 0 is the whole component and \(e_j\) is its zero ideal. The ideal \(I_i=(a_i)\) of a known \(a_i\) has exponent \(s_{ij}\) at the \(j\)-th component; use truncated valuations. Given independent
\[
 X_i\sim\rho_i\delta_0+(1-\rho_i)U_{I_i},\qquad
 0<\rho_i<1 \text{ rational},
 \qquad Y=\sum_{i=1}^m X_i,
\]
write \(L(x)=|R|\Pr(Y=x)\). This also describes the forward sum \(\sum_i a_i W_i\) of known multiplication maps and independent given atom/uniform mixtures on \(R\), since a uniform law maps to a uniform law on its image. Everything below can be computed from the valuations, residue sizes, and weights; no conversion from a nonuniform unknown law is assumed.

We use the usual approximation-preserving (AP) reducibility for relative approximation, with error factors \(e^{\pm\epsilon}\); a zero output is returned as zero. #BIS is unweighted counting of independent sets in a bipartite graph; #SAT counts satisfying assignments to a Boolean formula. The statements compare approximation complexities. They do not assert that #BIS and #SAT are strictly separated.

**Theorem.** On these explicit inputs:

1. Relative approximation of the peak \(L(0)=\max_x L(x)\) is AP-equivalent to #BIS.
2. Relative approximation of \(L(1)\) is AP-equivalent to #SAT. This upper bound applies to any specified \(x\).
3. Both lower bounds hold already for \(q=2\), squarefree \(f\), and identical \(\rho_i=1/2\) for every factor. The lower bound at \(1\) uses only graphs represented by ideals whose residue degree is common to all CRT factors.
4. For every specified \(x\) the problem has an exact positive graph representation. A supplied bounded-treewidth decomposition of that graph gives bit-polynomial exact evaluation, independently of \(|R|\). If \(x\) is nonzero in at most \(k\) components, its mass has a nonnegative decomposition into at most \(m^k\) weighted bipartite independent-set partition functions. This yields a #BIS-oracle relative approximation on every fixed-\(k\) class, without subtracting nearly equal counts.

The distinction comes from the type of constraint at a CRT layer: the peak rewards absence of active incident ideals, while a nonzero point imposes coverage.

## 1. Condition on activations

Activate each ideal independently with probability \(1-\rho_i\), drawing uniform on it when active and zero otherwise. Denote the active set by \(A\). Conditional on \(A\), the sum is uniform on \(J_A=\sum_{i\in A}I_i\): the product-to-sum homomorphism has constant-size fibers. Its \(j\)-th exponent is
\[
 u_j(A)=\min(\{e_j\}\cup\{s_{ij}:i\in A\}),\qquad
 |R|/|J_A|=\prod_jQ_j^{u_j(A)}.
\]
For the specified point, let \(v_j\) be its truncated valuation, with \(v_j=e_j\) when its component is zero. Thus
\[
 L(x)=\mathbb E_A\left[\prod_j Q_j^{u_j(A)}
                   1_{\{u_j(A)\le v_j\ \forall j\}}\right].
 \tag{1}
\]
The indicator can only decrease the peak, and it is always 1 at zero.

## 2. Exact graph at zero and at nonzero points

Make one left vertex for each ideal, with activity \(\lambda_i=(1-\rho_i)/\rho_i\). At zero, make one right vertex \((j,r)\) for each \(1\le r\le e_j\), with activity \(Q_j-1\). Put an edge \(i\sim(j,r)\) exactly when \(s_{ij}<r\). If the chosen left independent set is \(A\), the right vertices free to be chosen in component \(j\) are exactly \(r=1,\ldots,u_j(A)\). Summing their weights gives \((1+(Q_j-1))^{u_j(A)}\). The factor \(C=\prod_i \rho_i\) accounts for the activation law, proving the exact identity
\[
 L(0)=C\,Z_{\mathrm{IS}}(G;\lambda,Q-1).
 \tag{2}
\]
This construction uses one binary vertex per chain **layer**, not one state per ring element. In particular nilpotents do not require additional-sided graph constraints.

At a point \(x\), keep the reward vertices with \(r\le v_j\). If \(v_j<e_j\), also add a demand vertex for layer \(r=v_j+1\), with the same neighbors as in the original graph. A demand vertex is not chosen into the independent set: instead, it requires that at least one of its left neighbors is active. This enforces precisely \(u_j(A)\le v_j\). When the demand holds, all originally free right vertices belong to \(r\le v_j\), so removing the other layers does not change the free-layer weight. Thus the representation at any point is exact, with binary pair exclusions on reward edges and existential coverage at demand vertices. When \(x\) is a unit there are no reward vertices and \(L(x)=\Pr(J_A=R)\).

For the bounded-treewidth consequence, pass a bag state with one selection bit per left or reward vertex and one bit per demand vertex indicating whether a processed incident edge has witnessed an active left endpoint. Use a rooted nice tree decomposition including an edge-processing step for each edge. At edge processing enforce the reward exclusion or OR the witnessing bit of the demand. When forgetting a vertex, multiply its activity if selected (only once) or require its demand bit if compulsory. Combine children by matching selection bits and OR-ing demand bits; edges and forgotten vertices are assigned to disjoint child subtrees. Induction on the rooted decomposition proves that every partial state is the sum over precisely its consistent restrictions. There are constantly many states per bag vertex and \(2^{O(b)}\) work per bag of width \(b\). Integer or rational bit lengths are polynomial: a common denominator is a product of input activity denominators, and the absolute sums are bounded by products of \(1+\text{activity}\).

Alternatively, order each demand's left neighbors. Enumerate the choice of its first active neighbor, with at most \(m\) choices per demand. A choice forces selected witnesses and forces all earlier candidates inactive. Conflicts give zero, and every feasible assignment yields exactly one consistent choice. Once forced statuses are set, remove those left vertices, and remove reward vertices adjacent to any forced selection. Multiply by the product of the forced activities. Each summand is now a positive weighted independent-set count on a bipartite graph. For fixed \(k\), the sum of multiplicative approximations is multiplicatively accurate, boosting success probability per call by repetition and a union bound. This argument does not claim fixed-parameter rather than \(m^k\) complexity.

## 3. Relative complexity of the peak

### Eliminating vertex activities

For completeness, weighted bipartite independent-set counting with positive rational activities AP-reduces to its unweighted version. Replace each original vertex by clones on its original side, and replace every original edge by all edges between its clone groups. A clone with \(s\) private leaves on the opposite side has relative selection activity \(2^{-s}\) once the factor \(2^s\) from its unselected case is divided out. A nonempty selection among otherwise independent clones thus has effective activity
\[
 \lambda'=\prod_j(1+2^{-s_j})-1.
\]
The clone groups preserve exactly the allowed nonempty-group choices, so the unweighted count after dividing by the known product of leaf normalizations is the weighted count at \(\lambda'\).

To approximate a desired \(\lambda>0\) from below with \(\lambda'\ge (1-\delta)\lambda\), greedily multiply factors \(D_s=1+2^{-s}\) for \(s=0,1,\ldots,S\) without exceeding \(1+\lambda\). At \(s=0\) there are at most \(O(1+\log_2(1+\lambda))\) factors. For \(s\ge1\) at most one is needed at each step since \(D_{s-1}<D_s^2\). After stage \(S\), if \(P\) is the product, the ratio \((1+\lambda)/P\) is \(<1+2^{-S}\). Taking \(2^{-S}\le \delta\lambda/(1+\lambda)\) proves the desired bound. All arithmetic is rational with polynomial bit lengths; there are \(O(S^2+\log(1+\lambda))\) gadget vertices per original vertex. On a graph of \(N\) vertices choose \(\delta\le\epsilon/(8\max(1,N))\) for \(0<\epsilon\le1\); every independent-set weight then changes by a factor between \(e^{-\epsilon/4}\) and 1. Combined with (2) this gives the AP upper bound.

### Realizing #BIS with a fixed ring characteristic and activation weight

Given a bipartite graph \(G=(U,V,E)\), take one distinct monic irreducible \(P_j\) of common degree \(\ell\) over \(\mathbb F_2\) per right vertex, and put \(f=\prod_jP_j\). Choose \(\ell=O(\log((|V|+1)/\epsilon))\) large enough for \(|V|\) distinct irreducibles and \(2^{-\ell}|V|\le\epsilon/16\). Indeed the number of irreducibles of degree \(\ell\) is at least \((2^\ell-2^{\lfloor \ell/2\rfloor+1})/\ell\); enumerate candidates and test irreducibility, still polynomial in the instance size and \(1/\epsilon\). The empty-right case is known directly.

Any prescribed incidence to the right vertices is realized by an ideal: take the product of those \(P_j\) *not* in the chosen support. Its exponent is 0 exactly on the prescribed support, which by Section 2 is its set of neighbors. Create one such ideal per left vertex; put \(\rho_i=1/2\) for each. This realizes left activity 1 and a common right activity \(2^\ell-1\). To make the right activities nearly 1, add \(\ell\) private left leaves per right vertex, all also with \(\rho_i=1/2\), by singleton supports. Summing the leaves when the right vertex is absent gives \(2^\ell\) and when present gives 1. Factoring out \(2^\ell\) per right vertex, the effective right activity is therefore \(1-2^{-\ell}\). Accounting for these factors in \(C\), the presented instance has
\[
 L(0)=2^{-|U|}\,Z_{\mathrm{IS}}(G;\ 1\text{ on }U,\ 1-2^{-\ell}\text{ on }V).
 \tag{3}
\]
Every weight relative to all activities 1 is between \((1-2^{-\ell})^{|V|}\) and 1, within the required error budget. Take an oracle approximation with error parameter \(\epsilon/2\) and scale by \(2^{|U|}\). This is an AP reduction with one peak approximation. In particular it does not use adjustable activation probabilities or a large field characteristic.

## 4. Relative complexity of the unit point

Start from an arbitrary (not necessarily bipartite) graph \(H=(W,E_H)\). Pick a squarefree binary polynomial with one distinct irreducible of common degree for each edge, as in Section 3 at fixed tolerance; \(\ell=O(\log(|E_H|+1))\) suffices. For each vertex \(i\in W\), its ideal is supported on exactly the residue factors corresponding to its incident edges. Set all \(\rho_i=1/2\). To have \(J_A=R\), each edge must meet an active vertex. This is exactly the event that \(A\) is a vertex cover, and the complement map bijects vertex covers and independent sets. Hence the reduction has the exact formula
\[
 L(1)=2^{-|W|}\,\#\mathrm{IndependentSet}(H).
 \tag{4}
\]
Zero ideals for isolated vertices are harmless; they record an unconstrained binary choice. Edgeless graphs require no oracle. Dyer–Goldberg–Greenhill–Jerrum, Theorem 3, show general-graph #IndependentSet is AP-equivalent to #SAT.

For the #SAT upper bound at any point, write \(\rho_i=a_i/b_i\) (here \(a_i,b_i\) are integers; they need not have any relation to the ideal generators). Multiplying (1) by \(\prod b_i\) gives an exact nonnegative integer sum over binary activation masks. For each mask its contribution \(N_A\) is computed in polynomial bit complexity, as a product of activation numerators and \(Q_j^{u_j}\) times the indicator. Choose a polynomial bit length \(B\) with \(N_A<2^B\) for every mask. Nondeterministically pick \(A\) and an integer \(0\le z<2^B\); accept when \(z<N_A\). A Boolean circuit computing this test can be made into a CNF with uniquely fixed auxiliary wire values given the inputs, so the number of satisfying assignments is exactly \(\sum_A N_A\). The scaling factor \(\prod b_i\) is known. This gives AP membership, including correctly representing zero values.

## 5. What changes and what is already known

The layer graph has two distinct roles for CRT constraints: vacant layers contribute independent-set weights, whereas a nonzero point demands witnesses. Both reductions arise from exactly the same positive join of activated ideals and the same fixed atom/uniform factors. For a local ring with only one chain, (1) also gives a direct polynomial computation by telescoping its minimum over depth; the dimension alone does not account for the difficulty. On unrestricted graphs the theorem identifies two standard approximation classes, without declaring either a distinct complexity class from the other or assuming an FPRAS for #BIS. If arbitrary point evaluation had an FPRAS on this entire family, #SAT would have one as well.

* [Dyer, Goldberg, Greenhill and Jerrum, *On the relative complexity of approximate counting problems*](https://algorithms.leeds.ac.uk/wp-content/uploads/sites/117/2017/09/dggj04.pdf) is the primary prior source for the AP reductions and general independent sets versus #BIS. [Dyer, Goldberg and Jerrum, *An approximation trichotomy for Boolean #CSP*](https://arxiv.org/abs/0710.4272) provides the corresponding constraint-language viewpoint. The present factorization does not prove a new approximation dichotomy for arbitrary graphs or constraints; it identifies and realizes both types inside a specified forward ring law.
* [Barg, *On Some Polynomials Related to Weight Enumerators of Linear Codes*](https://doi.org/10.1137/S0895480199364148) treats related subspace-rank/weight/Potts formulas. The [principal-density forward convolution note](principal-density-forward-convolution.md) treats heterogeneous subspace rank envelopes, relative compression and exact hardness even near uniform. Here the CRT ideal lattice gives a different, exact **relative-approximation** representation and a reverse realization at fixed activation probability.
* The conclusions do not apply to arbitrary correlated CRT noise, a known law specified only by its second moments, unknown ring multipliers, or any actual scheme. The key hypothesis for the positive graph representation is the uniform law on the join conditional on the activation mask.
