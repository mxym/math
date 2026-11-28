# Deterministic Clifford product marginal estimates for magic inputs bounded away from stabilizers

This replaces the balance condition in the [binary Choi algorithm](./FactorBalancedMagicChoi.md) and its [mixed and fixed-prime extension](./FactorPrimeBalancedMagicChoi.md). For **qubits or qutrits**, let a supplied Clifford isometry have product one-site input densities together with arbitrary known stabilizer ancillas. For a fixed β<1, require of each non-ancillary factor ρ_i that
```
max_(nonidentity Weyl W) |Tr(ρ_i W)|² ≤ β .
```
A specified product of local positive trace-at-most-one effects on any subset of output sites, with identity on the others, has a deterministic additive ε estimator in poly(n, input bit length, 1/ε) bit time for fixed β. The gates may have arbitrary depth and the number of magic factors may be linear. Local matrix entries are assumed computable to the requested polynomial bit precision. Known pure one-site stabilizers themselves can be moved into the stabilizer ancilla; consequently **every fixed finite alphabet of qubit or qutrit input states** is allowed, including the usual equatorial π/4 T magic state that was outside the previous pure-state balance range.

For any other fixed prime p the same conclusion holds under the following sufficient line-envelope condition. For every data site choose, or know to exist, a probability distribution on the p+1 lines in F_p² with each probability ≤β<1, such that for every nonzero label x the squared Weyl weight is at most the probability of the line containing x. In dimensions 2 and 3 the squared Weyl bound above already implies the envelope, with β replaced by max(β,1/(p+1)). In larger prime dimension the two conditions are not identified.

The new ingredient is a symplectic rank-loss bound, not a better constant within the old threshold: a controlled way to expose random single-site axes makes the high-Choi-entropy probability decay for every fixed β<1. The downstream Choi tree and approximate stabilizer evaluation are those of the cited notes. This is additive estimation of a specified marginal, not relative estimation, sampling or a simulation of all adaptive magic circuits. It does not prove P=BQP.

## 1. Random axes and a rank potential

Work over the fixed field F_p. Write V_i=F_p² with its nondegenerate alternating form and W=⊕_i V_i with the orthogonal direct sum form. Let L≤W be any linear subspace, with dimension l and induced symplectic rank 2r. Put F(L)=l−r, the maximum dimension of an isotropic subspace of L. Let m(L) be the maximum number of independent coordinate functionals on L selected by taking at most one coordinate from each V_i. The fixed coordinate basis at each site can be used throughout, including after sites are removed.

Sample one line ℓ_i in V_i independently at every site, with each individual probability at most β<1. The following moment bound is the main lemma:
```
E[p^(dim(L ∩ ⊕_i ℓ_i))] ≤
p^F(L) q^ceil((m(L)−r)/4),
q = 1 − (1−1/p)(1−β)^2 .
```
Here m(L)≥r: intersect with the direct sum of the first coordinate lines. The intersection is isotropic and thus has dimension at most l−r, while its codimension is the rank of one of the allowable choices of coordinate functionals (or at least bounded above by the largest independent subset of that choice). This observation also applies to intermediate subspaces.

To prove the lemma, expose sites one at a time, permitting the choice of the next site to depend on previously exposed axes. At a current site i and sampled line ℓ, condition the current L on x_i∈ℓ, producing L_0. The condition is one linear functional f on L, its vanishing. Then project out site i to obtain L'. Let a_i=dim(ker(L_0→L')), either zero or one. Since all allowed coordinates at i lie on the same isotropic line, the projection preserves the induced alternating form and its kernel is radical. Thus
```
F(L') = F(L_0)−a_i,           r(L')=r(L_0)≤r(L).
```
At a nonzero restriction f, F(L_0)=F(L)−1 precisely if f is nonzero on the radical of L. If f is nonzero there, L_0 still projects onto the whole nonsingular quotient and shrinks the radical by one, so r does not change. If f is nonzero but vanishes on the radical, its hyperplane in the nonsingular quotient has the rank reduced by two, so F does not change. A zero f has no effect. Count a **loss** only in the first case.

There is an exact dimension accounting
```
dim(L_initial ∩ ⊕_i ℓ_i) = Σ_i a_i
                         = F(L_initial) − (# losses).
```
For the first equality, each projection is surjective onto its indicated image, and every discarded kernel vector is supported only on an already accepted line, so imposing any later conditions does not constrain that kernel. The equalities telescope down to the empty site set. The second equality is the preceding update for F. The accounting is pointwise even for an adaptive order; it does not require the final order to be independent of the axes.

## 2. Guaranteed exposure blocks

Let E(L)=m(L)−r(L). Conditioning and deleting one site reduces m by at most two: remove the one functional at that site from an optimal independent list, then restricting the remaining functionals to a hyperplane drops their rank by at most one. Their values on L_0 equal their values after projection, so no further rank is lost. Since r cannot increase, each actual step decreases E by at most two.

When E>0 we arrange active blocks of one or two steps with a probability at least (1−β)^2 of a loss in each block, conditional on the previous exploration.

* **A radical is already present.** Pick a site at which some vector in the radical is nonzero. Exactly its own line would preserve that nonzero coordinate, so with probability at least 1−β the new condition does not annihilate the radical. This is one step and incurs a loss with at least the required probability.
* **There is no radical.** One may first delete any entirely unused site (image zero), with no change to E. A site containing all of V_i inside L is also harmless: the alternating orthogonal direct sum is L=V_i⊕L_rest, m decreases by one and r decreases by one after its conditioning and deletion. Such peeling does not change E. If E>0, some remaining site has a nonzero image but not an entire local V_i summand.

For that remaining site in the second case, write p_i:L→V_i for coordinate projection and p_i^*:V_i→L for the symplectic adjoint, using the nonsingular form on L. Let U_i=L∩V_i, of dimension zero or one. The restriction for a line generated by σ_i is f(x)=⟨p_i^*σ_i,x⟩_L. For every vector of U_i the adjoint acts identically, so
```
(p_i^*)^(−1)(U_i) = U_i + ker(p_i^*) .
```
If U_i=0, the kernel has dimension at most one because p_i is nonzero. If dim U_i=1, the projection p_i is onto V_i: if its image were only U_i, any nonzero vector of this local line would be orthogonal to all of L, contrary to nonsingularity. Then the adjoint has zero kernel. In either case there is at most one bad line of σ_i whose adjoint lies in a local vector subspace.

Outside that bad line, f is nonzero, the conditioned hyperplane has radical spanned by p_i^*σ_i, and this radical has some other-site support. Its image after deleting site i remains a nonzero radical vector. This occurs with probability at least 1−β. In that event choose a second affected site, as in the first case; its still independent axis incurs a loss with probability at least 1−β. This completes the block (even if E has changed to zero after its first step). In the other event the block can end after its first step. All unrevealed axes have their prescribed distributions, since the exploration only used already revealed axes to decide which to visit.

After the active blocks and the harmless peels, the empty subspace has E=0. Every history must therefore have at least N=ceil(E(L_initial)/4) active blocks before it can first reach E=0, because each uses at most two steps and decreases E by at most four. No claim that E is monotone is needed. The conditional expected factor p^(−losses in block) is at most (1−(1−β)^2)+(1−β)^2/p=q. Applying the tower rule to the first N active blocks and ignoring any later losses bounds E[p^(−total losses)] by q^N. This proves the stated moment inequality. All its steps are finite rank statements; the proof is probabilistic but will be used only to bound an error in a deterministic algorithm.

## 3. Applying the lemma to Choi entropy

Use the notation of the prior Choi method. For an output subset A, let k_A count the supported code-stabilizer dimension, b=|A|−k_A, and let the Weyl-label image L of the commuting supported output Paulis on the data have dimension l and symplectic rank 2r. The image inherits the alternating form: pulling back through a Clifford preserves it, and removing factors in the ancillary stabilizer does not change it. The supported centralizer modulo its local code stabilizer embeds in a symplectic space of dimension 2b (the orthogonal complement of the local code stabilizer in the site space, modulo that stabilizer). Thus the maximum isotropic dimension F(L)=l−r is at most b. The earlier matroid intersection formula gives
```
e_A = b−l+m(L) = (b−F(L))+(m(L)−r).
```
The reduced output purity equals p^(−b) Σ_(x∈L) ∏_i |Tr(ρ_i W_(x_i))|². Under the line-envelope condition this is at most p^(−b) E[p^(dim(L∩⊕_i ℓ_i))], since the zero Weyl weight is one and an axis contains a nonzero x_i with exactly its stipulated probability. Consequently
```
Tr(ρ_A²) ≤ p^(F(L)−b) q^ceil((m(L)−r)/4) ≤ (q^(1/4))^e_A .
```
In the second inequality q^(1/4)≥1/p, sufficient to absorb the nonnegative b−F(L) term.

For p=2, each line has one nonzero label. For p=3, each line has two nonzero labels that are negatives of one another and hence have identical squared weights (the Weyl is adjoint up to a phase). In either case the sum of the p+1 line weights is at most one, since the line-weight sum is (p Tr(ρ_i²)−1)/(p−1)≤1. One may increase the individual line weights to a distribution with cap max(β,1/(p+1))<1, retaining the bound on every label. This is only a proof witness; the deterministic algorithm need not compute it. A pure nonidentity Weyl eigenstate is an allowed known stabilizer ancilla and need not meet the separation bound. With fixed prime p its eigenspaces are one-dimensional, so equality |Tr(ρW)|=1 occurs only on a pure such eigenstate; assume these identifications in a fixed input alphabet are supplied in its description.

Every local queried effect has norm at most one, and its tensor product on A has trace at most one. For any A inside the specified measured subset, the event is bounded by the probability for the A subquery, which in turn is at most ||ρ_A||≤sqrt(Tr ρ_A²)≤q^(e_A/8). Therefore, at every cut of the same proposed output tree, e_A=O_(p,β)(log(1/ε)) suffices unless the answer is already below ε. When all cuts are small, the rank-oracle submodular minimization, compatible reference sets, polynomial-width exact stabilizer Choi tree, and bounded-scale logical Weyl tomography of the unmeasured side are unchanged from the prior two proofs. The sole use of their former balance range was the purity bound replaced above. The resulting runtime is polynomial and deterministic at the promised fixed separation. The exponent may diverge as β approaches one; no uniform polynomial in 1/(1−β) is claimed.

For example, with no ancillas take parallel CNOTs on independent pairs and input cos θ|0⟩+sin θ|1⟩ on every site. The all-zero product probability tends to one if θ=o(1/sqrt(number of pairs)), because the circuit fixes the all-zero word; yet the Choi minimum entropy for the subset of all control outputs grows linearly in the number of pairs. For one control its image L has independent single-site Z on the control and X on the control-target pair, hence b=1,l=2,m=2. This illustrates why a universal δ-independent raw-Choi purity decay cannot be inferred by taking β=1, even though separately recognized stabilizer factors can be reclassified.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_symplectic_axis_exposure.py
```
The companion exhaustively computes the axis moment on small binary and ternary subspaces and checks the adaptive step accounting independently by rank enumeration. Uniform correctness follows from the symplectic proof above.
