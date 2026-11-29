# Classifying unbiased Pauli projections with one logical qubit

This is a positive deterministic readout theorem in a class that does not assume the Bell-pair structure of the preceding compiler attempts. A product of n magic qubits measured against n−1 arbitrary commuting *unbiased* Pauli checks has an efficiently recoverable signed normal form of ordered cut rank one. Its exact normalized Pauli expectation can be computed in polynomial bit time despite an exponentially small selected syndrome. Uniform outcome mass is an exact hypothesis, not an automatic property of the clean-output projection of a general BQP circuit.

## Unbiasedness forces an X-graph description

Let each input qubit have zero expectation of X and nonzero expectations of Y and Z (for the exact bit-cost result use the odd-π/8 magic states). Let L⊂F₂^(2n) be the unsigned label space of a commuting signed check group. The group is unbiased if every nonidentity check has expectation zero on the product. Equivalently, every nonzero (x,z)∈L has at least one site of type X: x has at least one one where z has a zero. This is equivalent to all joint syndromes having mass 2^(-dim L), by binary Fourier inversion.

In particular L contains no nonzero pure Z and its projection to x is injective. Write D for its image and L={(x,Bx):x∈D}, where B can be chosen symmetric by ordinary binary linear algebra. In fact for a basis of D, with corresponding z columns, isotropy says all prescribed bilinear entries on D×D agree under transpose. Extend the basis to the full space and choose the remaining entries symmetric, then change back to the standard basis. This computes B while retaining every prescribed Bx.

If dim L=n, then D is the whole space and B=0: test x=e_i to force B_ii=0, then x=e_i+e_j to force B_ij=0. Conversely the full pure-X group is unbiased. Thus a mixed unbiased group cannot be refined to a complete unbiased stabilizer basis on the same sites.

Now assume dim L=n−1. Write D={x:r·x=0} with a unique nonzero binary r. Set S=supp r and T be its complement. Split S=A∪B_1 into vertices with diagonal bit zero or one in the symmetric matrix B. In the full theorem this diagonal split and S are computed from the input, not assumed to be already arranged.

## Complete rank-(n−1) classification

There is an ordering of the vertices with the following exact description of B.

* B is zero on T×T including the diagonal. On S the diagonal entries are bits ε_i.
* In the order restricted to S, for distinct i earlier than j, B_ij=ε_i. In particular the diagonal-zero group has no edges inside and the diagonal-one group has all edges inside.
* A vertex t∈T has as its S-neighbors precisely a suffix of that S order. Insert t just before the start of its suffix (after all S if empty). There are no other entries. Consequently for an earlier vertex i and later j in the resulting full order,

        B_ij = χ_i · 1_[j∈S],
        χ_i = ε_i if i∈S, and 1 if i∈T.

These conditions are necessary and sufficient for unbiasedness. The order is constructible in polynomial time. Every failure has an X-mask witness in D of weight at most four, although its complete Pauli support can be large. No bound on the mixed Z-label rank is assumed.

### Necessity

Tests x=e_t and x=e_t+e_{t'} on T force its diagonal and off-diagonal entries zero just as in the full-rank case. For i,j∈S of the same diagonal bit ε, the valid weight-two vector e_i+e_j would have no X site if B_ij=1+ε, so B_ij=ε. Write C for the cross adjacency A×B_1. It cannot contain a 2×2 permutation submatrix: on its four selected vertices the diagonal and same-class contributions to Bx all vanish (each class has size two), and every one of the four cross-parity sums would be one. Hence its row neighborhoods in B_1 are nested by inclusion, since otherwise two incomparable rows produce such a permutation pattern.

Let V_i⊂T denote the neighborhood of i∈S in T. For two i,j of the same diagonal bit, V_i,V_j must be comparable: otherwise pick t∈V_i\V_j and t'∈V_j\V_i. The X mask on i,j,t,t' again has four ones with every corresponding Bx entry one, given the two zero within-class contributions already proved. For i in A and j in B_1, test x=e_i+e_j+e_t for any t∈T. All three coordinates of Bx would be one exactly when

    (B_it,B_jt)=(1+C_ij,C_ij).

This is forbidden. It gives V_i⊆V_j if C_ij=0, and V_j⊆V_i if C_ij=1. In particular all the sets V_i are nested, including across the two diagonal classes.

Sort S by increasing V_i. Across distinct such sets, the preceding inclusion inequalities force C_ij=1 exactly when the diagonal-one vertex comes earlier than the diagonal-zero vertex. Ties can be refined without changing any V_i ordering: within an equal-set class, order the diagonal-zero vertices by their nested C-neighborhoods among the diagonal-one vertices in that class; insert each diagonal-one vertex just before the first that includes it (last if none). This gives the same order rule there. Across same diagonal classes the previously forced entries already fit the rule. Each t now has a suffix of neighbors because the V_i increase. This proves the required order using only local tests and sorting.

### Sufficiency

Take any nonzero x∈D. The subset of selected S vertices has even size. If none is selected, every selected T vertex has a zero entry in Bx. Otherwise take the first selected S vertex i in the full order. If a T vertex t before it is selected, t is adjacent to all selected S vertices and no T vertices, so (Bx)_t=0. If no such t is selected, then at i there are no earlier selected vertices. Its diagonal and all later selected S contributions, which have the same coefficient ε_i, sum to zero because there is an even number of selected S vertices including i. Later T vertices do not contribute. Thus (Bx)_i=0. In each case a true local X occurs. This also proves the claim in the presence of zero-length suffixes, and for |S|=1.

## Exact readout using two structured amplitudes

The off-diagonal part of the symmetric matrix above has binary cut rank at most one along the full order: every past row restricted to the future is either zero or the future S indicator. Rather than relying on generic tensor-network machinery, this gives a direct two-state evaluation.

Let D_B be the diagonal Clifford with S gates on diagonal-one sites and CZ on each off-diagonal edge. It conjugates X^x to a known signed Pauli with label (x,Bx). Conjugate the checks and the observable by D_B†, recording all actual signs. The checked subgroup becomes signed pure-X with label space D. At any requested syndrome the X-basis support is the affine line {y,y+r} found by solving the binary check equations, since F₂^n/D has dimension one. The two amplitudes in that basis are

    α(v) = 2^(-n/2) sum_u (-1)^(v·u) i^(-sum_i B_ii u_i)
                          (-1)^(sum_(i<j) B_ij u_i u_j) ∏_i μ_i(u_i)
    for v=y and y+r.

To evaluate the sum, scan the recovered order and maintain t=sum_(past i) χ_i u_i mod 2. At a current site j the cross phase is simply (-1)^(t u_j) if j∈S and one if j∈T. Multiply the univariate factor and update t by χ_j u_j. The dynamic program has two states and two choices per site. Conjugation and X-basis conversion of the readout are Clifford calculations. Its projected expectation is then obtained from the resulting 2×2 matrix elements and |α(y)|²+|α(y+r)|²=2^(-(n−1)); a readout that exits the affine line contributes zero. This exactly retains the physical conditioning probability and any true constant decision gap.

For the stated magic amplitudes, all operations lie in the fixed-degree field Q(ζ_16), with denominators that are powers of two and polynomial bit length. Indeed cos(π/8) and i sin(π/8) are the half-sum and half-difference of ζ_16 and ζ_16^-1, and one substitutes the corresponding odd powers for other odd-angle variants. The two-state sums and their products have O(n)-bit coefficient bounds after common scaling, and exact real comparison in this fixed field is polynomial bit time. The full-rank pure-X case also has an immediate one-point evaluation. The mathematical scope here is the complete rank n−1 case, not only the all-even X space or the pair-compatible special case.

This does not prove that arbitrary standard BQP can be represented with n−1 unbiased conditions. In particular compute–copy–uncompute can leave a nearly clean workspace and a large logical gap, but postselecting further exact cleanup or uniformizing the junk is not a proof that the extended check group is exactly unbiased. The local counterexample tests here involve few X-mask ones but can have dense Z parts, so there is no immediate approximate extension from tiny nonzero syndrome characters. The source-to-description proof for general BQP is still open in this work.

Exact replay: normal `python3 verify_factor_one_logical_magic.py` compares the classification to exhaustive support checks for every symmetric matrix and every nonzero r through n=4, and every matrix with one canonical r in each coordinate-permutation orbit for n=5. There are 179,674 comparisons, 4,026 unbiased cases, and 288 independently summed signed Pauli readouts in Q(ζ_16). This exercise is not a proof of the classification; the local necessary conditions and the first-selected-site argument cover all n.
