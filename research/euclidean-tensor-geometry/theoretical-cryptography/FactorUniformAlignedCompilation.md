# Uniform aligned compilation, and a single-readout counting barrier

**Status.** This is a reduction and a representation-specific barrier, not an algorithm for general BQP and not a separation. Arbitrary bounded-error quantum decision circuits can be compiled uniformly into a specified **exactly uniform static Pauli record** on a linearly aligned cubic source, with the original accepting probability at the fixed all-plus branch. However even for a **single designated output bit** and normalized bias identically one, exact counting of the contributing shift keys of that construction is #P-hard. The latter statement concerns an intermediate count, not the computation decided by those hard-count instances (which is trivial).

## 1. Uniform, gap-preserving reduction

Take a circuit on \(k\) wires with gates \(H\), \(CCZ\), and, if desired, diagonal \(Z,CZ\). Hadamard and Toffoli are real-universal for quantum decision [Shi; Aharonov], and \(H\) conjugates the target of Toffoli to obtain \(CCZ\). The requisite polynomial overhead in uniform gate approximation is with respect to the original bounded-error decision gap; standard constant error reduction before gate approximation leaves constant margin. The circuit can start from \(|+\rangle^{\otimes k}\): for computational-basis input \(|x\rangle\), prepend \(HZ^{x_i}\) on each input wire, also using \(x_i=0\) for clean bits.

Make one physical site per wire initially, and a fresh \(|+\rangle\) site on a wire for each Hadamard, joining the old and new site by \(CZ\). Measure the old site in \(X\), and denote the outcome by \(s=0,1\) for plus/minus. The one-bit Kraus map is exactly
\[
 (\langle +_s|\otimes I)CZ(|\varphi\rangle\otimes|+\rangle)
     =2^{-1/2} X^s H|\varphi\rangle .
 \tag{1}
\]
This holds also on an entangled live input by linearity. Apply each original diagonal gate on the then-current physical sites of its operands. Immediately before an instance of \(CCZ\), insert \(HH=I\) on each of its operand wires whose current site has already been used for another \(CCZ\). Thus the set of cubic monomials in the physical diagonals consists of **vertex-disjoint triples**. The extra gates act as identity in the selected all-plus record.

All physical diagonals commute and can be done at the start, before any of the \(X\) measurements. To see equality of the experiment and the chronological description, commuting a later operation across an earlier measurement is valid: after measuring the old site, all later gates use only other sites. Likewise the order of preparations of fresh, disjoint sites is immaterial. The prepared source is \(|\psi_f\rangle\) for Boolean \(f=c+Q\), where \(c\) is a sum of disjoint cubic monomials and \(Q\) is quadratic-or-less. By the one-edge case of [aligned cubic support inventory](FactorAlignedCubicInventory.md) and direct sum, \(c\) is aligned with zero matrix, so \(f\) is aligned with the polar matrix \(B\) of \(Q\).

If \(g\) is the number of measured sites, each chronological conditional map has squared norm \(1/2\) at every outcome for every current normalized state, by (1). Thus the full static record is jointly uniform with probability \(2^{-g}\) for *every* outcome. The normalized all-plus state is exactly the original output. No acceptance-dependent conditioning, adaptive basis changes or probability loss enters the BQP-gap reduction. The construction is deterministic and uniform with \(O(k+\#H+\#CCZ)\) sites and polynomial bit complexity. Equivalently, the uniform conditional-bias promise problem of this compiled representation is PromiseBQP-hard; on input circuits with the given wiring/time certificate it is also in PromiseBQP by simply running the original gate list. For the \(P=BQP\) route, this provides the compilation and gap parts of a proposed classical algorithm, **not** the needed polynomial evaluation cost.

## 2. What the one-readout shift keys actually encode

Let \(O\) be a specified output Pauli. In the *selected* all-plus record its coefficient expansion uses \(O+G\) with \(G\) all \(X\) labels on measured sites. Hence \(a\) on the output sites and \(b\) on *all* sites are fixed throughout that coset (the measured coordinates of \(b\) are zero). Every shift \(a\) with those output coordinates occurs in exactly one word of the coset, so its contribution is nonzero precisely when that word has nonzero source expectation. Set
\[
 w=b+Ba .
\]
For a site outside cubic triples one must have \(w=0\). On a triple \(a=0\) permits only \(w=0\). If its three-bit \(a\ne0\), its alternating derivative rank is two with radical spanned by \(a\); the permitted \(w\)'s are the four vectors in \(a^\perp\), each with normalized Walsh coefficient of magnitude \(1/2\). These observations follow directly by differentiating \(u_1u_2u_3\); for example its polar matrix has off-diagonal entries \(a_3,a_2,a_1\), annihilates \(a\), and is nonzero for \(a\ne0\).

An exact bijection identifies the shift keys with backward Pauli histories which terminate on an \(X\)-only input Pauli in the chronological circuit (including inserted \(HH\)). Indeed, use each \(a_v\) for the \(X\) component at physical site \(v\), unchanged by its diagonal gates. The \(Z\) component just after the local diagonal gates is \(a_{\rm successor}\) if it has a successor along the wire, or the specified output \(b_v\) otherwise. Before local diagonal gates it is \(a_{\rm predecessor}\) if there is a predecessor, or zero at the initial plus-state termination. This follows by Hadamard's swap of \(X,Z\). Each ordinary \(CZ\) contributes the known linear shift of \(Z\) on its operand by the other's \(X\) bit. After taking these into account, the remaining \(Z\) change at the local cubic is exactly \(w_v\). Each valid choice therefore recovers one entire path, with no history multiplicity hidden by the projection to \(a\). Conversely, the local Walsh expansion of each cubic gate produces all and only those allowed histories.

The weights also agree, not just the supports. In ordered coordinates, the Hadamard conjugation sign is \((-1)^{a z}\) and the \(CZ\) sign is \((-1)^{a_i a_j}\); each diagonal \(Z\) contributes \((-1)^{a_i}\). Their product is \((-1)^{Q(a)+Q(0)}\). The remaining path factors are exactly the local real triple Walsh coefficients. In particular, for \(r(a)\) active (nonzero-\(a\)) triples each contributing shift has magnitude \(2^{-r(a)}\), with its signed coefficient obtained in polynomial time.

For the profile family \(D_\xi\) of the preceding inventory, a given key occurs for exactly a fraction \(4^{-r(a)}\) of all profiles: the equations on \(\xi\) are \(H(a)\xi=w\), independent across disjoint triples. A profile represents at most one key for this target, since two words in both the coset and \(D_\xi\) would give a nonidentity element of \(G\cap D_\xi\). Thus the hit probability is exactly
\[
 \rho(O)=\sum_{\text{target keys }a}4^{-r(a)}.
 \tag{2}
\]
It is not, under general wiring, supplied by the record-uniformity theorem. Record uniformity gives the whole-normalizer occupancy, not the occupancy of a single coset.

## 3. Exponentially many keys with unit bias; a variance test

Use \(r\) triples consisting of a shared target wire \(t\) and distinct control pairs \((u_j,v_j)\). Start all live inputs in \(|0\rangle\) (using initial H on plus states), then apply \(H_t\), the \(r\) distinct \(CCZ_{t,u_j,v_j}\), and \(H_t\), measuring \(Z_t\). The circuit's bias is one because the control pairs are all zero. In the backward expansion \(Z_t\) becomes \(X_t\). Every triple is active and independently branches into the four \(Z\)-label choices on its controls; all are accepted by the initial zero boundary. This gives exactly \(4^r\) distinct target keys, each with magnitude \(2^{-r}\); their signed sum is one and absolute sum is \(2^r\). The disjoint physical-site rule is still obeyed by the compiler, which inserts Hadamard identities.

Drawing one uniform \(\xi\), returning zero if no key, and otherwise returning that key's signed coefficient divided by its profile fraction in (2), is an unbiased importance sampler. Here there is always a hit and its magnitude is \(2^r\), so its variance is exactly \(4^r-1\). This disproves a universal polynomial key bound or second-moment bound **for these direct procedures**, even with the observable fixed to a single output bit and the decision bias maximal.

## 4. Exact single-target counting can itself be #P-hard

Given a simple graph \(J\) with \(m\) vertices and \(e\) edges, create an ordinary circuit, described in **backward** Pauli propagation order since the forward gate list is just its reversal. It has a main wire \(t\), distinct seeds \(s_i,h_i\), and for every edge \(ij\) two fresh incidence wires \(o_{i,ij},o_{j,ij}\) and one wire \(d_{ij}\). Except for later specified padding, all input states are plus. The target is \(Z_t\).

1. Start backwards with \(H_t\) and then each \(CZ_{t,d_{ij}}\), giving \(X_t\prod_{ij}Z_{d_{ij}}\).
2. For each graph vertex \(i\), apply \(CCZ(t,s_i,h_i)\). The local \(X\) component is exactly on \(t\); the \(Z\) components on \(s_i,h_i\) are chosen independently. The \(h_i\) wires do not appear earlier in the forward circuit, so the plus boundary forces their \(Z\) bit to zero. The two remaining choices \(b_i\) on \(s_i\) both have coefficient \(+1/2\). Apply \(H_{s_i}\) and a CNOT from \(s_i\) to each of its incident occurrence wires (implementable as \(H\)-\(CZ\)-\(H\) on the target). This copies the Pauli \(X\) bit \(b_i\) to every occurrence, with no new choices or signs.
3. For edge \(ij\), apply \(CCZ(o_{i,ij},o_{j,ij},d_{ij})\) immediately before the input boundary on these three wires. Their \(X\) bits are \((b_i,b_j,0)\) and their incoming backward \(Z\) bits are \((0,0,1)\); the plus boundary forces the shift \((0,0,1)\). This is permitted exactly when \(b_i\lor b_j=1\) by the local test of §2. Its coefficient then is \(+1/2\): for a single active incidence the derivative is the product of the other occurrence and \(d_{ij}\); for two actives it is \((u_i+u_j+1)u_d\), and the forced \(Z_d\) cancels the constant-in-incidence part.

There is exactly one valid history per vertex cover of \(J\), all with \(m+e\) active triples. Thus there are \(C(J)\) keys, the bias is \(2^{-(m+e)}C(J)\), and the profile hit rate is \(4^{-(m+e)}C(J)\). Valiant's monotone 2-CNF counting result is precisely #P-hardness of counting vertex covers in this convention. Counting keys is in #P, since a fixed \(a\) has a polynomial-time local support test. Counting the number of profile hits is also in #P: guess \(\xi\) and test whether the target coset intersects \(D_\xi\) by a single affine solve. The exact rational hit rate is this integer divided by a known power of two, so rendering it instead of the integer does not change the hardness.

### Unit-bias padding

The hardness need not be caused by a tiny decision gap. After the original output, introduce fresh \(p=|+\rangle,q=|0\rangle\), apply \(CCZ(p,t,q)\) and \(H_p\), and use \(Z_p\) as the only readout. Backwards the padding creates
\[
 \frac12\sum_{s,u\in\{0,1\}}(-1)^{su}X_p Z_t^s Z_q^u .
\]
This follows by the two-bit Walsh expansion of the \(CZ\) derivative of the flipped \(p\). The \(p,q\) boundaries accept both \(u\) values, with the \(q\) Hadamard preparing zero from plus if necessary. For \(s=0\) the original target is identity and has exactly one history. For \(s=1\) each \(u\) has the same \(C(J)\) histories, while the two signs cancel in the signed sum. They remain *distinct keys* by the bijection (the complete histories differ on the \(q\) wire). The measured expectation is now **exactly one**, and the two intermediate quantities are
\[
 |\mathrm{keys}|=2+2C(J),\qquad
 \rho(Z_p)=\tfrac12 +\frac{C(J)}{2\cdot4^{m+e}} .
 \tag{3}
\]
Arithmetic inversion of either formula is a polynomial-time counting reduction. Thus exact target-support cardinality and exact profile incidence remain #P-hard on an explicit unit-bias subfamily. This does not give hardness of constant-additive approximation to the count after rescaling, of finding one key, or of estimating the actual bounded-error decision bias on this subfamily. It also does not rule out poly-time cancellation or a better compilation.

## Sources and exact replay

- The universal gate set is due to [Shi](https://arxiv.org/abs/quant-ph/0205115); see also [Aharonov](https://arxiv.org/abs/quant-ph/0301040). The one-bit identity is standard [Zhou–Leung–Chuang](https://doi.org/10.1103/PhysRevA.62.052316). [Takeuchi–Morimae–Hayashi](https://arxiv.org/abs/1809.07552) prove a stronger adaptive hypergraph universality statement in a different resource setting. The teleportation and universal gate set themselves are not new.
- [Montanaro](https://arxiv.org/abs/1607.08473) gives the low-degree path-sum correspondence for circuits, and [González-García, Cirac and Trivedi](https://arxiv.org/abs/2407.16068) discuss Pauli paths for truncation/simulation under noise and related obstructions. Neither general path sums nor backwards Pauli expansion are claimed new here. The scope here is their particular correspondence to **single-target shift fibres and uniform-profile cover mass**, and the explicit two counting reductions in that aligned static-record representation.
- The counting source is [Valiant, *The Complexity of Enumeration and Reliability Problems*](https://doi.org/10.1137/0208032), monotone 2-CNF.
- `python3 verify_factor_uniform_aligned_compilation.py` (without `-O`) compares local Walsh coefficients, compiled static characters, and chronological Pauli paths. It compares to an independent exact integer-amplitude circuit evolution, directly projects all outcomes of small physical compilations, tests small profile hit rates by explicit independent binary solves, and checks the cover reductions and exponential example. These finite tests supplement but do not replace the proofs.
