# Deterministic signed estimation of bounded-interaction phases with arbitrary weights

**Theorem.** Fix a local alphabet bound \(K\), maximum phase-factor arity \(d\), and maximum interaction-graph degree \(D\). Given arbitrary rational complex one-block weights of total absolute weight at most one per block, and an XOR of Boolean phase factors on the blocks meeting those arity and degree bounds, the normalized signed phase average has a deterministic additive FPTAS. There is **no** positive lower bound on a nonzero weight, no lower bound on the answer, and no common-sign assumption. The result yields a different extension of the [stable framed simulator](FactorCubicFrameRounding.md), retaining physically normalized amplitudes on fixed-size blocks through arbitrary weak or complex local coordinates when the induced phase factors have bounded interaction degree.

The zero-free/connected coefficient method is classical; see [Mann–Bremner on complex Ising approximation](https://arxiv.org/abs/1806.11282) (using Barvinok and Patel–Regts), and our [signed two-partition contraction](FactorSignedBlockOverlaps.md). Unlike a near-zero interaction condition, the present phase interactions have signs of full strength. [Coudron et al.](https://arxiv.org/html/2610.02146v1) estimate output probabilities of all shallow circuits, and their Sec. 1.2 distinguishes signed estimates as a separate question. Our setting is the special case of a bounded-interaction diagonal phase with locally normalized product weights. The result is additive on that product normalization, not a multiplicative approximation to an arbitrary complex spin partition function.

## 1. Reveal the heavy-support interactions

Let the contraction be
\[
 \mathcal A=\sum_x (-1)^{q(x)}\prod_{i\in V}\nu_i(x_i),\qquad
 \sum_{x_i}|\nu_i(x_i)|\leq1 .
\]
Remove zero table entries, and return zero if a table is empty. One may first divide the table by the positive rational factor
\(U_i=\min\{1,\sum_{x_i}(|\Re\nu_i(x_i)|+|\Im\nu_i(x_i)|)\}\),
remembering the global physical factor \(\prod U_i\leq1\). Now each table has total absolute weight in \([1/\sqrt2,1]\). In the following use only these rescaled tables.

Let \(G\) join blocks that appear together in some phase factor. Its maximum degree is \(D\). Put \(\Delta=\max(2,D^2)\) and \(c_0=(\Delta+2)^2\). Fix a small rational \(\lambda>0\), depending only on \(D,K,d\), with
\[
 \lambda<1/(2K),\quad
 r_0=K\lambda\leq 1/[4(D+1)],\qquad
 s=2^{D+1}r_0\leq1/(100c_0).
\]
Define the heavy symbols \(H_i=\{x:|\nu_i(x)|\geq\lambda\}\), a nonempty set because of the rescaling, and the rare symbols to be the other listed symbols. The total absolute rare weight \(r_i\) at a block is at most \(r_0\). Under the normalized absolute probability law \(p_i=|\nu_i|/\sum|\nu_i|\) its actual rare probability is at most \(2r_0\). Each heavy symbol has \(p_i\geq\lambda\). No algorithmic operation needs the generally irrational \(p_i\); heavy membership is a rational squared-norm comparison.

Choose a heavy anchor \(o_i\) on each block. Expand \(q\) in anchored interactions:
\[
 q(x)=q_\emptyset+\sum_i q_{\{i\}}(x_i)+\sum_{\substack{B\subseteq V\\|B|\geq2}}q_B(x_B),
\]
where \(q_B\) is zero if any argument is that block's anchor. This is inclusion–exclusion over subsets of the scope of each original factor, adding all contributions with the same scope modulo two. It takes polynomial time since \(K,d\) are fixed. Each resulting nonzero scope lies in an original scope and hence in a clique of \(G\). Let \(\mathcal M\) consist of the inclusion-maximal scopes \(B\) of size at least two whose anchored function is not identically zero on the product of its heavy supports. Every nonzero heavy-only multi-block interaction is contained in some \(B\in \mathcal M\).

## 2. Large numbers of heavy interactions force small physical magnitude

For \(B\in\mathcal M\), find one tuple \(x_B\) of heavy symbols where \(q_B=1\), necessarily with no anchor symbol. On the cube using \(o_i\) or \(x_i\) at each \(i\in B\), the full Boolean difference of the conditional phase \(q\), with other symbols fixed, is one whenever every outside neighbor of \(B\) is heavy. In fact a scope not containing \(B\) vanishes in the cube difference; \(B\) itself has difference one by anchoring; any strict superset of \(B\) has zero restriction to heavy symbols by maximality. Symbols outside its neighborhood never occur in a phase factor containing \(B\).

Multiply the conditional phase by the local unit complex phases of the weights on \(B\). The alternating multiplicative product of these complex numbers on the cube is still \(-1\): each one-block phase cancels from such a difference because \(|B|\geq2\). For clarity, if their full conditional mean over \(p_i\), \(i\in B\), is \(m\ne0\), then
\[
 \mathbb E|Z-m/|m||^2=2(1-|m|).
\]
Every designated cube point has probability at least \(\lambda^{|B|}\). If all cube values lie within distance \(u\) of one common unit phase, their alternating product differs from 1 by at most \(2^{|B|}u\), by telescoping. Since it is \(-1\), these facts give
\[
 |m|\leq1-2^{1-2|B|}\lambda^{|B|}\leq1-c,\qquad c=(\lambda/4)^d .
\]
The conclusion is also true if \(m=0\). It is uniform in all other phase factors and arbitrary local complex weight phases.

Greedily choose a subcollection \(I\subseteq\mathcal M\) with the closed \(G\)-neighborhoods of its scopes pairwise disjoint. Each scope has at most \(d\) vertices, \(G\) has bounded degree, and each vertex belongs to at most \(2^D\) scopes of this type (all other vertices must be its neighbors). Thus this greedy choice covers the input scopes to within a fixed multiplicative factor depending only on \(D,d\). After conditioning on the complement of the chosen scopes, the conditional expectation over them factors because no phase factor couples distinct chosen scopes. For each, the event that its outside neighbors are all heavy has probability at least \(1-2dD r_0\). Shrink \(\lambda\) further from Section 1 so this is at least \(1/2\). Those events are independent on the complement, by disjoint neighborhoods. Take absolute values of the unconditioned sum, discard the product of local absolute normalizations which is at most one, and apply the conditional bound above. The result is
\[
 |\mathcal A|\leq(1-c/2)^{|I|}.
\]
If this is at most the requested additive tolerance, return zero. Otherwise the union \(J_0=\bigcup_{B\in\mathcal M} B\) has size \(O_{D,d,K}(\log(1/\varepsilon))\), and **every** heavy-only multi-block interaction is confined to \(J_0\). The calculation did not condition \(J_0\) itself to be heavy.

## 3. Screen small scalar baselines and keep their vertices marked

For each block \(i\notin J_0\) compute the complex scalar
\[
 a_i=\sum_{x_i\in H_i}\nu_i(x_i)(-1)^{q_{\{i\}}(x_i)}.
\]
Call it bad when \(|a_i|<1/2\). Select greedily a collection \(I'\) of bad vertices with pairwise disjoint closed \(G\)-neighborhoods. Suppose the rare/ heavy status on every block is fixed in the expansion of \(\mathcal A\). For a selected bad vertex whose closed neighborhood has no rare status, all multi-block interactions containing it vanish: its neighboring variables are heavy and it is not in \(J_0\). It can therefore be summed out with factor \(a_i\), regardless of any phases elsewhere. The other terms are bounded by the product of their local absolute masses. Put independent indicator probabilities \(r_i\) on rare status, and \(1-r_i\) on heavy status; these upper bound the corresponding local absolute masses. For the above rare-free selected bad vertices, the additional penalty is at most \((1/2)/(1-r_i)\leq2/3\). For each neighborhood the event of any rare choice has probability at most \((D+1)r_0\leq1/4\). Independence of the chosen neighborhoods now shows
\[
 |\mathcal A|\leq (3/4)^{|I'|}.
\]
Again return zero if the bound suffices. Otherwise there are \(O_{D,K}(\log(1/\varepsilon))\) bad vertices. Let \(J\) be their union with \(J_0\); in what follows all blocks in \(J\) remain unrestricted and are never divided by a scalar baseline. Let \(V_{\rm good}=V\setminus J\) and \(\Lambda=\prod_{i\in V_{\rm good}}a_i\), so all of its factors have magnitude at least \(1/2\) and at most one.

## 4. Pure and attached rare components with their true scale

Use the square graph \(G^{(2)}\), joining vertices at \(G\)-distance at most two, of degree at most \(\Delta\). In the sum choose the set \(X\subseteq V_{\rm good}\) whose symbols are rare, keeping the other good symbols heavy and all of \(J\) free. Components of \(G^{(2)}[J\cup X]\) have disjoint closed **\(G\)** neighborhoods. Every potentially nonvanishing multi-block phase either lies wholly in \(J_0\) (if all its arguments are heavy), or contains a rare-symbol vertex and thus lies wholly in the closed \(G\)-neighborhood of that vertex. It follows that the local sums factor across the mentioned neighborhoods and the remaining singletons. Here it matters that \(G\) is the block incidence graph for whole phase scopes, not just a graph linking some selected pairs.

For a pure good connected component \(C\), form its activity \(w(C)\) by fixing the good symbols on \(C\) to range over rare symbols, the other symbols in \(N_G[C]\) to range over heavy symbols, summing the phases and weights in that neighborhood, and dividing the result by \(\prod_{i\in N_G[C]}a_i\). Pure components used below are disjoint from the \(G^{(2)}\)-neighborhood of \(J\), so no marker is involved. For computation of pure activities one may simply fix all markers to their heavy anchors and drop their weights. The activity's magnitude is at most
\[
 r_0^{|C|}2^{|N_G[C]|}\leq s^{|C|}.
\]
Singleton phases are included and the original constant sign is kept separately. The pure partition polynomial \(Z_W(z)\) is the sum over disjoint and nonadjacent pure connected components in \(G^{(2)}[W]\) of products of \(w(C)z^{|C|}\), for eligible good sets \(W\). The rescaled physical contraction obeys
\[
 |\Lambda Z_W(1)|\leq1:
\]
it is exactly a contraction with marked sites fixed at their anchors with weights removed, good sites in \(W\) unrestricted, and other good sites fixed to heavy **supports** (not to a single symbol). This explains why an exponentially small \(\Lambda\) does not cause a loss of physical precision.

For completeness the approximation of \(Z_W\) is the same explicit zero-free lemma as for [two-block signed overlaps](FactorSignedBlockOverlaps.md). Delete a vertex or sum its selected connected component. Inductively bound every deletion ratio on \(|z|\leq2\) within \(1/(\Delta+1)\) of one: the quotient of the deleted complement partition functions is at most \(5^{|C|}\) for component \(C\), and the number of connected \(\ell\)-sets through a vertex is at most \(\Delta^{2(\ell-1)}\). Thus the deviation is bounded by \(10s/(1-10s\Delta^2)\leq1/(\Delta+1)\). Roots lie outside radius two. The degree-\(m\) Taylor logarithm at zero has tail at most \(|V|2^{-m}\) at one, and its coefficients can be obtained by inclusion–exclusion on only connected supports of size at most \(m\); disconnected supports cancel, and a support of size \(\ell\) starts at degree \(\ell\). Each coefficient on a small set is computed from its residual subsets and literal local sums on at most \((D+1)m\) symbols. This gives relative error \(\eta\) in \(Z_W(1)\) in \(\operatorname{poly}(|V|,1/\eta)\) for fixed \(D,K\). All activities and log coefficients can be maintained as rational complex numbers of polynomial bit length as in the cited construction; \(O(|V|+\log(1/\eta))\) output precision bits suffice for the final exponential because the logarithm has absolute value \(O(|V|)\).

If \(J\ne\emptyset\), group every \(X\) by the part \(Q\) of its rare set in components of \(G^{(2)}[J\cup X]\) meeting \(J\). The remaining pure components may be selected arbitrarily outside the closed \(G^{(2)}\)-neighborhood of \(J\cup Q\); call that eligible set \(W(Q)\). Define \(e(Q)\) as the exact local sum on \(N_G[J\cup Q]\), with \(Q\) rare, markers unrestricted, and other local symbols heavy, divided only by the good scalars in that neighborhood. Then, after the constant sign,
\[
 \mathcal A=\sum_Q\Lambda\,e(Q)\,Z_{W(Q)}(1),\qquad
 |e(Q)|\leq 2^{D|J|}s^{|Q|}.
\]
Indeed there are at most \(D|J|+(D+1)|Q|\) good normalization factors, all at most two in inverse absolute value, and every \(Q\) site has absolute mass at most \(r_0\). This identity also allows arbitrary rare choices in \(J\); in particular a marked rare symbol may re-enable interactions on nearby heavy sites, which are all included in its actual neighborhood calculation. If \(J=\emptyset\) use the single pure partition formula.

For \(J\ne\emptyset\), add a path through \(J\) just for enumeration. Every possible \(J\cup Q\) is connected in that graph of degree at most \(\Delta+2\). Depth-first walks from a fixed marker bound the number of size-\(t\) choices of \(Q\) by \(c_0^{|J|+t}\). Restrict \(|Q|\leq r=O_{D,K,d}(\log(1/\varepsilon))\) so that
\[
 2^{D|J|}c_0^{|J|}(c_0s)^{r+1}/(1-c_0s)\leq\varepsilon/4 .
\]
The physical scale inequality bounds the omitted tail by this expression. Enumerate the retained choices and compute each local marked sum by brute force. If there are \(M\) such choices, choose relative pure-factor precision \(\varepsilon/(8M\,2^{D|J|})\), giving total additive error at most \(\varepsilon/8\) before the reserved final numerical rounding. This is inverse polynomial in \(\varepsilon\), since \(|J|=O(\log(1/\varepsilon))\), and there is no division by a small marked baseline or by the output answer. Restore the discarded product \(\prod U_i\) and constant sign. This completes the deterministic additive FPTAS.

## 5. Physical use in the stable monomial-frame route

A transition in a supplied monomial affine frame with fixed-degree Boolean phase, as in the cubic-frame proof, expresses every local Pauli moment as a constant-weight sum of normalized shift-times-phase expectations. The phase polynomial there has degree at most the frame degree minus one, and the amplitude weights are \(\nu_i(x)=\overline{w_i(x+a)}w_i(x)\) with absolute sum at most one per block. For fixed block size and fixed arity/degree of the **induced block interaction graph of each moment term**, the present theorem removes the earlier fixed nonzero-amplitude floor and the accompanying support recovery. Use the same principal-marginal stable rounding and charge inverse-polynomial precision at every true physical step. This is complementary to the cubic-frame rank result which allows dense graphs but needs floored weights. No bounded-interaction promise, frame finder, or trajectory representation is proved for unrestricted \(BQP\), and no equality or separation of the complexity classes follows.

**Checks.** Run `python3 verify_factor_rare_signed_phases.py` normally next to the cubic-frame checker from which it uses rational complex arithmetic. The checker independently compares all 54,675 words of 25 interacting ternary instances with the exact marked grouping; it exercises heavy interaction screening, three small-baseline markers, 1,442 normalized pure activities, connected logarithm coefficients, and actual rare-controlled three-block phases in a marked neighborhood. All 25 physical answers are nonreal. It is a finite regression check of the identities and bounds, not a substitute for the convergence proof.
