# Mixed-multiplicity Clifford conditioning: three-bank width screen

This gate-only screen concerns the original all-plus inputs and periodic
matching tables of the 18-wire/10-bank and 15-wire/16-bank words. It extends
the failed one-control-per-triple preflight to fixed **minimum hitting
covers**, which permit two controls in one triple. It tests a coherent
conditional-stabilizer representation, not a decomposition of the physical
readout into independently sampled paths. No full frozen state, endpoint
bias, or runtime comparison is used.

## A fixed control cover

Use the conventional frame: a diagonal CCZ bank, then a full Hadamard
bank between consecutive diagonal banks. Choose a fixed set S of controls
meeting every triple in all three matching tables. Conditional on a
computational label c of S, the exterior part of any bank is a product of
CZ gates (one control), Z gates (two), or a scalar sign (three). On any
conditioned trajectory its normalized exterior state is a real stabilizer
state. Different control trajectories are still added with their signs from
the intervening control Hadamards.

The checker enumerates the minimum covers directly. There are 33 in each
fixture, of sizes 7 and 6, respectively. Each has one double-control
triple per bank and all other triples single-control. The smaller exact
transversal would have six or five controls; none exists, as in the
earlier transversal check. The substantive test below is on all these
mixed-multiplicity covers.

## Exact cancellations through the second control mixer

Write A, B, C for the cyclic matchings. After A and the first exterior
Hadamard, an active single-control pair is in the two-qubit CZ state over
the full pair, and an inactive pair is fixed to 00. The double-control
triple fixes its sole exterior bit to the AND of the two controls. Thus
a coarse first-control label consists of the single-control bits and one
AND bit p. It determines a coordinate rectangle and the normalized
quadratic phase on that rectangle; different coarse labels have disjoint
projective descriptions.

For each such rectangle, bank B changes its phase by the conditional
CZ/Z terms restricted to that rectangle. Discard constant terms when
forming the projective key, but retain their global sign in the coefficient.
Since B triples are disjoint, the nonconstant conditional terms have
distinct monomials on the free coordinates. The exterior labels after B
are therefore exact projective keys, not unchecked hash collisions.

The control Hadamard from A to B contributes the signed sum over the two
first-bank double-control bits. Its four integer values for p=0 are
[3,1,1,-1], and for p=1 are [1,-1,-1,1]. The single-control bits
contribute their known linear character. For each exterior projective key,
insert these signed integers at the allowed second-bank control labels
and apply the second control Walsh transform. This handles all signed
cancellations up to the third-bank input. The omitted normalization is
common for the control sequence; the exterior states themselves are
normalized.

Apply the second exterior Hadamard and bank C's conditional exterior
Cliffords. For each fixed current control label this is one common
invertible Clifford, so distinct incoming projective states remain
distinct. To group states across control labels, use a canonical
binary echelon basis of their **signed** Pauli stabilizer group, including
the sign picked up when multiplying Pauli rows. This identifies the real
normalized states up to global sign, which is sufficient for the next
bound. At any one key and control label there is at most one incoming
nonzero coefficient, so unknown overall signs cannot remove its support.

## A lower bound robust to the next interference

Let N be the number of control labels. A post-C exterior projective
key T has a coherent control coefficient vector with exactly s(T)>0
nonzero entries, as constructed above. After the third control Hadamard
it has at least ceil(N/s(T)) nonzero entries. Indeed, the normalized
Walsh transform of a vector supported on s entries has infinity norm
at most sqrt(s/N) times its Euclidean norm; norm conservation gives
the claimed support bound. No assumption of phase coherence or random
signs is needed. Summing over the keys lower-bounds an explicit
pointwise conditional-stabilizer table immediately before the fourth
diagonal bank.

A sparser alternative keeps a Fourier coefficient function and batches
all control labels that induce the same projective action on a given
exterior state in the fourth bank. To screen this stronger option, first
apply the third exterior Hadamard to T. Its computational support is
the affine solution set of the pure-Z subgroup of its stabilizers.
Restrict the fourth bank's conditional exterior quadratic phase terms
to this affine space modulo constants. Two control labels give the same
projective action on T exactly when these restricted phase polynomials
agree. Linear and quadratic coefficients follow from first and second
binary differences. The disjoint singleton controls are independent,
and the double-control AND gives weights three and one to its zero
and one activations. Enumerating these activation patterns gives exact
sizes of the projective action fibers.

If the vector after the third mixer has at least ceil(N/s(T)) nonzero
entries, then at least l(T) action fibers are occupied, where l(T)
is the minimum number of the largest fibers whose total capacity reaches
that support lower bound. This intentionally gives every possible benefit
to cancellation and placement of the nonzero entries. Summing l(T)
lower-bounds the number of per-input-projective-key, per-action updates
for this explicit batched method. It is not a lower bound on a simultaneous
linear combination of multiple input keys.

## Results on the actual gate tables

| Original fixture | Min control count | Min covers | Distinct post-C exterior keys | Third-mixer pointwise lower bound | Fourth-bank batched lower bound |
|---|---:|---:|---:|---:|---:|
| 18/10 | 7 | 33 | 4,146–10,853 | 389,058–1,190,624 | 105,229–357,228 |
| 15/16 | 6 | 33 | 1,076–2,508 | 45,796–137,696 | 13,708–41,546 |

The ranges are extrema over covers; the best cover need not be the same
across columns. Even the most favorable pointwise lower bounds exceed
the entire dense frame's amplitude-entry counts (262,144 and 32,768).
The batched lower bounds, **already counting only one update per
occupied fiber**, exceed the preflight budget of one quarter of
those counts (65,536 and 8,192). Thus neither literal pointwise storage
nor this per-key action batching merits a full frozen simulation under
that budget. The numeric thresholds compare entry/update counts, not
elapsed times or a lower bound on another algorithm's complexity.

Run the stdlib-only verifier:

~~~sh
python -B verify_factor_mixed_control_cover_width.py
~~~

It also checks 24 small relabeled programs using independently expanded
exterior state vectors and direct integer Walsh sums. Those checks compare
projective key counts, support lower bounds, and action-fiber capacity
calculations; they also verify that the independently observed supports
and occupied fibers obey the lower bounds. The original frozen endpoint
is never computed. The result is scoped to minimum fixed covers and these
two forms of forward batching. It excludes neither larger or moving
covers, joint cancellation across distinct stabilizer states, nor a
suffix-aware calculation of the actual single-bit bias.
