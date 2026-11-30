# Tight partial-moment intervals for a physical residual readout

The [observable residual stream](FactorObservableResidualStream.md) charges p=||ρ||² when it has evaluated only the signed cross correction and omits the quadratic residual <ρ,Oρ>. A small set of exact test moments of the **same true backward effect** can refine this charge without computing that residual scalar. This note gives the optimal interval from those data (even under a balanced involution promise in ample dimension), then checks an earlier refused compression. It is an output guarantee, not a statement about other observables or a general BQP simulation.

## 1. The interval and its tightness

Let O be self-adjoint with ||O||<=1, let v_1,...,v_k be test vectors, and let ρ be a residual. Put

    G_ij = <v_i,v_j>,       M_ij = <v_i,O v_j>,
    s_i  = <v_i,ρ>,         d_i  = <v_i,Oρ>,     p = ||ρ||².

The tests may be redundant; the exact Gram in the implemented real case is computed including the physical scale. For a positive semidefinite matrix A and b in its range, put Q(A,b)=b* A^+ b, where the plus is the Moore–Penrose inverse. Equivalently solve Ax=b and use b*x, independent of the particular solution. Then

    -p + Q(G+M,s+d) <= <ρ,Oρ> <= p - Q(G−M,s−d).          (1)

Proof: the two Gram matrices for I+O and I−O on the list (v_1,...,v_k,ρ) are positive semidefinite. Their top blocks are G±M, incident columns s±d and bottom entries p±<ρ,Oρ>. Completing the square, including the necessary range condition, gives (1), the elementary generalized Schur complement [Albert 1969](https://epubs.siam.org/doi/10.1137/0117041). Null rows with a nonzero residual incident entry would signal inconsistent inputs. The checker does all eliminations in rational arithmetic.

Conversely any real z in (1) makes both extended matrices positive semidefinite. Their sum is twice the ordinary extended Gram. Each annihilates that Gram's null space, so the proposed O moments descend to a well-defined sesquilinear form on the span W of the listed vectors. Relative to the inherited inner product it defines a self-adjoint contraction B there. Extend by zero if only a contraction is required. If an involution with as many +1 as −1 eigenvalues is required and the ambient even dimension is at least 2 dim W, adjoin a second copy of W and put

                 [ B                (I−B²)^(1/2) ]
                 [ (I−B²)^(1/2)    −B             ].

This is a self-adjoint involution of trace zero with the required compression; on any remaining dimensions add balanced +1 and −1. This uses the standard block-dilation construction, e.g. [Halmos](https://www.acta.bibl.u-szeged.hu/14012/1/math_025_fasc_001_002_001-005.pdf). Thus (1) is sharp given just the written moments and norm or balanced-spectrum constraint. It is not a claim that for the particular fixed circuit under study the endpoints are realized. The scalar is already determined if ρ is in the test span, and adding available tests can only tighten the interval.

For a symmetric certificate use the midpoint of (1) and charge its half-width. If a cross term has already been computed, add this midpoint as its missing signed correction. Intervals compose under the exact physical hybrid telescoping identity. No test moment is approximated in the replay.

## 2. Replaying the formerly refused cap

Use the same nine-wire repeated-matching six-layer input and .05 physical bias target. The earlier cap-96 run rejects at gate index 46 after charging its first nonzero cross-only loss .01104284688 and seeing the next p=.04994501459. With no new data it would have to charge .06098786 so far. The current policy permits full local correction for at most 25 final Pauli terms instead of 20; that adjustment alone cannot change this rejection, since the suffix at gate 46 has 100 terms.

On that cut, remove the need for <ρ,Oρ> by using 32 test packets. To choose the test order, use only the eight largest-magnitude Pauli coefficients (numerical key breaks ties), project their tentative action on ρ into the candidate packet list, and use greedy Gram pivot scores. **That prescreen is not an approximation to the answer and certifies nothing.** The selected 32 tests are evaluated against the true 100-term O. Their input Gram, restricted O matrix and incident d give

    -0.037588967 < <ρ,Oρ> < 0.038059179

(displayed endpoints rounded outward). The charged half-width is .037824073 rounded upward, enough after the first loss. This matrix stage never evaluates the full omitted residual scalar to choose or prove its bound.

On the complete replay:

| n/D | Retained cap | Peak source | Total cuts | Cross / interval / full / zero | Fully certified bias error | Observed difference | Stream s / exact small state s |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 9/6 | 96 | 169 | 10 | 1 / 1 / 7 / 1 | .048866920 | .000780029 | 36.32 / .00274 |
| 9/6 earlier | 128 | 206 | 9 | 2 / 0 / 6 / 1 | .01918362 | .00039488 | 76.90 / .0028 |

The earlier row is included only for tested capacity/certificate context; the Python Gram implementation and timing run differ. There is no speed claim even over the corresponding direct small state vector. The exact bias is 3309/8192. The row uses static Pauli and packet budgets, not a guarantee for arbitrary depths or input graphs. The new certificate avoids a particular omitted moment, not all suffix cost.

The strict bottleneck is now obtaining the partial signed q-to-q and q-to-ρ moments at large depth without explicit P, in addition to maintaining a narrow live packet frame. Reuse the [affine kernel route](FactorAffineReadoutKernel.md) where it proves the tests tractable; when neither an affine kernel nor a compact direct action is valid, this method gives no complexity guarantee. Simply forwarding both approximate vectors and paying a triangle bound on their norms instead was found to reject the early 9-wire depth-six cut for the tested caps up to 192; that does not rule out other response bases or certified bounds.

## Replay

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_observable_residual_interval.py

Use normal Python. The quick option checks 960 exact Schur intervals on small rational reflection fixtures, including dependent test directions, nonorthogonal residuals, endpoint feasibility, and empty-width intervals when the tests determine the residual scalar. The default additionally repeats the actual cap-96 streaming run and compares its result against an independent exact state-vector check, not used to find the interval or decide the cuts. These are local mathematical and benchmark results, not a proof of P=BQP.
