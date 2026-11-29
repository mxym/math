# Finding the finest compatible phase-and-check direct sum

A way to handle a large global variation rank without sequentially peeling checks. A full third-level phase can split into independent components in binary coordinates unrelated to the supplied qubit labels. The standard center of a multilinear form exposes its primitive components. After correcting the actual cross-component Clifford phase, a second linear algebra test identifies exactly which components can be separated while also factoring the **signed** Pauli projector. This gives a polynomial-time decomposition and lets one simulate only the resulting component widths.

## Setup and algorithmic claim

In intrinsic phase-basis coordinates let
\[
 |\chi_p\rangle=2^{-n/2}\sum_{y\in Y=\mathbb F_2^n}\zeta_8^{p(y)}|y\rangle
\]
be a full-support commuting phase state, with \(p\) of the third-level weighted polynomial form. Let \(H\) be a signed commuting Pauli check group with no \(-I\), specifying a syndrome, and \(O\) a Pauli readout. The preceding [support and stabilizer reduction](FactorProjectedPhaseCore.md) can be used first so that the full moment tensor has zero radical, as assumed here. Any decoder and selection factors from that reduction are tracked.

We compute in polynomial bit time a finest **compatible** direct sum of binary coordinate spaces, along with the corresponding factorization of the exact projected phase state. “Compatible” is limited to the following model: an invertible affine change of the phase-basis labels, followed by removal of a diagonal Clifford phase (with its conjugation applied to \(H,O\)), makes the unprojected phase state a product and the signed projector a product across the same blocks. Every other such decomposition can be obtained by grouping our resulting coordinate blocks, up to bases and Clifford changes local to the groups. We do not claim to recover every tensor-product decomposition of the *already projected* state or to optimize over arbitrary nonmonomial transformations.

On the resulting groups \(i\), apply the [variation-rank algorithm](FactorVariationRankProjectedState.md) with local variation rank \(k_i\), or directly expand the local Pauli projector of rank \(d_i\). This gives an exact global probability and Pauli readout in time at most
\[
  \operatorname{poly}(N)\sum_i \min\{2^{d_i},\,2^{O(k_i^2)}\},
\]
with preprocessing included. The number of global checks or the maximum rank of a global contraction can grow linearly even when each local contribution is constant. No general BQP low-block-width guarantee follows.

## 1. Recover the phase atoms by the multilinear center

The full third-derivative tensor \(T\) of \(p\) is the symmetric trilinear form specified by
\[
 4T(u,v,w)=\Delta_u\Delta_v\Delta_w p(y)\pmod8.
\]
It is constant in \(y\), includes repeated arguments, and is computable in polynomial time from the parity list or the weighted coefficients. For a lifted parity this triple difference is exactly four times the product of its three direction bits. Clifford phases have no such derivative. The radical is \(\{a:T(a,\cdot,\cdot)=0\}\).

The center is the linear space of matrices
\[
 \mathcal C=\{A:T(Ax,y,z)=T(x,Ay,z)=T(x,y,Az)
                       \text{ for all }x,y,z\}.
\]
Test only basis triples, so binary Gaussian elimination gives a basis. Nondegeneracy makes this a commutative unital algebra. For instance moving \(A,B\) between the three arguments in two orders shows \(T(x,(AB-BA)y,z)=0\) for every basis triple, so \(AB=BA\); this also shows closure under products. A center idempotent \(E\) yields the direct sum \({\rm im}(E)\oplus\ker(E)\), with all mixed tensor entries zero, because \(E(I-E)=0\) and \(E\) moves between arguments of the tensor. Conversely the projections of any orthogonal direct sum for \(T\) satisfy the center equations. These are the standard multilinear center facts (see Huang, Lu, Ye and Zhang, [arXiv:2110.07915](https://arxiv.org/abs/2110.07915)).

Here over \(\mathbb F_2\) the Frobenius map \(A\mapsto A^2\) is linear **on this commutative algebra**. Thus the idempotents form the explicitly computable fixed subspace of that map. Given a basis of this fixed subspace, start with the identity block and repeatedly split an existing idempotent \(f\) into \(ef\) and \((1-e)f\) for each basis element \(e\), discarding zeros. The resulting mutually orthogonal idempotents are primitive: they have a fixed zero/one profile on that basis, hence cannot be split by any idempotent, which is a linear combination of the basis elements. Their sum is the identity. Every other idempotent is a sum of some of them. Thus one obtains the intrinsic phase atoms \(Y_\alpha={\rm im}(E_\alpha)\) and bases of them, without factoring a polynomial or guessing a coordinate partition.

## 2. Remove the actual cross-block Clifford phase

Take coordinates adapted to these atoms. The mixed cubic terms of \(p\) vanish because for distinct coordinate indices the cubic coefficient is \(4T(e_i,e_j,e_k)\). A mixed quadratic coefficient \(c_{ij}\) is already even, and
\[
 -2c_{ij}=4T(e_i,e_i,e_j)\pmod8
\]
since \(\Delta_{e_i}^2=-2\Delta_{e_i}\) for binary translations. The repeated tensor entry vanishes across atoms, so each remaining mixed quadratic coefficient is a multiple of four. Thus *all* cross-atom phase is a known diagonal Clifford (not an ignored phase). Subtract it to obtain a sum of phases supported on the individual atoms, retaining any global constant separately. Conjugate all actual signed check generators and \(O\) by the same affine coordinate change and inverse diagonal Clifford. This step can change their support, and cannot be replaced by testing the original labels against the atom decomposition.

After this fixed transformation the unprojected state factors as \(\bigotimes_\alpha \chi_\alpha\). The atom phase is the original \(p\) restricted to those coordinates, including any atom-local Clifford factors, and thus is still an explicit commuting parity layer. Signed global scalar phases are tracked if one wants a vector equality; they cancel in probabilities.

## 3. Find the finest grouping compatible with the whole Pauli projector

Every further tensor direct sum must group phase atoms, by the idempotent correspondence. In the fixed atom coordinates let \(\mathcal L\le Y^*\oplus Y\) be the binary label space of the **conjugated** check group. A binary indicator \(b\in\mathbb F_2^{\#\text{atoms}}\) picks a set of whole atoms. Let \(P_b\) be the coordinate projection of both halves of a Pauli label onto that set. The selected union is permissible exactly when
\[
 P_b\,\mathcal L\subseteq\mathcal L .
\]
This is a linear test in \(b\): for each supplied generator label and each row of an annihilating matrix for \(\mathcal L\), impose that row's pairing with its projection is zero. It is unnecessary to enumerate the group or test only individual displayed generator supports. Conversely a product of local signed Pauli projectors has Cartesian product support in the unique global Pauli expansion, with each local identity present; hence its label space must obey the same closure condition.

The allowed indicators form a Boolean subalgebra: they contain the all-one indicator, sums still preserve the labels, and \(P_{ab}=P_aP_b\) for componentwise product. Compute its linear basis. Split atom indices into equivalence classes with the same bits on every basis indicator. Equivalently, take all nonzero intersections of each basis set or its complement. Each class indicator belongs to the Boolean subalgebra, is minimal nonempty therein, and the allowed sets are precisely their unions. This is the finest grouping compatible with the labels.

On any class, recover the subgroup supported wholly there by elimination. A Pauli label in \(H\) has a **unique actual sign**, because \(-I\notin H\). Use that sign, not an unsigned projection of a check. The product of the signed local elements with component labels of any \(h\in H\) equals \(h\), since both the product and \(h\) belong to \(H\) with the same global label. Thus the signed subgroup is a direct product and its projector is exactly the tensor product of the local signed projectors. There is no residual sign constraint linking factors. Transport \(O\) as one signed Pauli and distribute its scalar sign to one block while factoring its local Pauli labels.

For completeness of the grouping, consider any permissible splitting after some affine change and diagonal Clifford removal. Its tensor decomposition gives center idempotents and hence grouping of the same intrinsic atoms. In coordinates adapted to that grouping, the cross-group diagonal Clifford to be removed is unique modulo block-local phases: the difference between two removals leaves the difference between two sums of group-local phases, and if both removals are Clifford that difference is block-local Clifford. Affine translations and changes of basis within groups are also block-local coordinate operations for this comparison. Therefore changing the choices of local bases or local phase removals cannot change whether the check group splits between the proposed groups. It suffices to test the conjugated label space in the one fixed atom frame from Section 2. This proves the advertised fineness **in the stated processing model**.

## 4. Factor the selected scale and read locally

After aligning the signed groups and phases, the unnormalized projected vector is a tensor product of the unnormalized local projected vectors. Its squared norm is the product of their success probabilities. If a factor is zero, the specified global syndrome is impossible. Otherwise the normalized expectation of the factored Pauli is the product of the normalized local expectations. There is no exponential relative-precision request; each probability and readout is computed exactly in a fixed cyclotomic field with polynomial bit length, and multiplying all factors preserves this bit bound. One can use either direct expansion (each commuting-layer Pauli coefficient is one signed Clifford overlap) or the local variation bound. If previous normalization steps have an overall known Clifford decoder, transport the desired readout through that decoder before the factorization.

For a family not covered by local rare-check peeling, take \(m\) disjoint CCZ phase states \((-1)^{abc}\), each with the **positive** \(a\)-translation as its check. Each tensor block has zero radical and its check is not diagonal. The selected support condition is \(bc=0\), of size three on \((b,c)\), not an affine rare slice; products of checks on several blocks have rank at least four. The raw variation maximum is \(2m\). After any invertible dense binary coordinate scramble, and any added diagonal Clifford with corresponding conjugation of the checks, the procedure recovers the \(m\) independent three-coordinate factors. Each local rank is two and each success probability is \(3/4\). The diagonal Pauli \((-1)^b\) in one block has conditional expectation \(1/3\) (two plus points and one minus point), giving a true constant-gap readout. The family is easy when the blocks are known; the result supplies their uniform discovery even from mixed coordinates. If instead the only supplied group condition links blocks through a product check, the compatibility filter need not separate them, which is why it is tested explicitly.

This normalization is not a promise that a general source circuit has many factors, nor that correlated check groups can all be split. The already-known center method is used here to find phase atoms; the added part is combining exact Clifford-phase removal and **signed projector compatibility** to obtain the finest usable split and an exact local readout cost. No proof of P=BQP is claimed.

Replay: run python3 verify_factor_phase_check_decomposition.py in normal mode with the earlier finite algebra helpers. It scrambles independent phase blocks, adds cross-coordinate Clifford phases, forces some check groups to merge phase atoms, and compares exact projected probabilities and Pauli readouts with the product answers.
