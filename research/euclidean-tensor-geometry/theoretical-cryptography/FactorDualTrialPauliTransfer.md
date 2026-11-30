# Dual trial readout with local transfer and polynomial descriptions of packet endpoints

This note gives an alternate certified backend for the [residual interval](FactorObservableResidualInterval.md) and [physical streaming](FactorObservableResidualStream.md) experiments. It avoids forming an untruncated Pauli expansion of the suffix in the estimator. It does not show a polynomial-width representation on all circuits or prove P=BQP.

The general Pauli-transfer approach is standard [Rall et al.](https://arxiv.org/abs/1901.09070), and representing stabilizer amplitudes by affine supports and quadratic signs is standard [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). The points used here are the specific endpoint contraction in that representation, an exact dual trial certificate on the true readout, and its complete replay on the previously refused capacity.

## 1. Two trial vectors, four signed moments

Let ρ be a forward cut residual, O the true conjugated output effect with ||O||<=1, and p=||ρ||². For any test vector v and sign σ in {+1,-1}, positivity of I+σO gives

    p + σ〈ρ,Oρ〉 >= 2 Re〈v,(I+σO)ρ〉 − 〈v,(I+σO)v〉.

Max with zero on the right. A proof is to expand 〈ρ−v,(I+σO)(ρ−v)〉>=0. This is the variational form of the earlier generalized Schur interval: optimizing v in the chosen span recovers its endpoint, but **certifying** a candidate v there needs only its ordinary Gram data and two true signed moments, 〈v,Oρ〉 and 〈v,Ov〉. Choose v_+ and v_- with any heuristic. Their two certified bounds Q_+,Q_- give the interval [-p+Q_+,p−Q_-]. Its midpoint supplies a missing signed quadratic correction; charge its half-width in the existing telescope. If the two moments on a trial vector are estimated with strict absolute errors δ_1,δ_2, subtract 2δ_1+δ_2 from its right side before taking the maximum with zero. This remains a deterministic certificate, not a trust assumption on an approximate operator.

For a concrete trial choice, prescreen using a bounded Pauli approximation and an ordinary Gram test span of up to 32 packet directions. Solve two small regularized systems for candidates with I plus or minus that approximate operator in the test frame. The approximate system and regularization are **only a heuristic**. Do not use its computed residual as the certificate. The four moments are computed using the full true operator through the factor graph below, not four values from the clipped operator.

To build the clipped candidate, one need not first form the exact output list at any CCZ. The real Hermitian Pauli transfer matrix of a CCZ conjugation is orthogonal and self-transpose. For each possibly generated destination of a currently retained input, recompute its coefficient from the at most four predecessors in the retained input dictionary (the inactive case is identity). Keep the best K exact destination coefficients *of this one approximate update* in a heap, ranked by absolute coefficient then integer key. A discarded destination need not be remembered: if encountered again, its value is the same and the admission threshold has not gone down. Each retained input and output dictionary has at most K labels. Intervening H and Z are exact. This clipping is unrelated to certifying what the discarded true Pauli coefficients do.

## 2. Endpoint characteristic and CCZ transfer

For two real affine-quadratic packets K,L, use bare labels X^a Z^b with a,b in F2^n. Let each unnormalized packet be an affine support indicator times (-1) to a quadratic. The endpoint characteristic is

    χ(a,b)=〈K,X^a Z^b L〉
       = sum_x K(x+a) L(x) (-1)^(b·x).

It has a polynomial-size representation 2^r 1_{A(a,b)} (-1)^q(a,b) with r an integer, A affine, q quadratic. This also permits empty support. To construct it, eliminate the affine constraints involving x first, leaving rows only on a,b restricting feasible labels. Solve x in terms of a,b and the free x directions z. The phase over z has a **fixed** quadratic part and affine incidence to a,b. For a pivot pair z_i z_j, summing the two bits contributes 2 and adds the product of their incident affine linear forms. Remove pivot pairs until no quadratic in z remains. Each residual free bit then gives 2 and requires its affine coefficient to be zero. The only remaining phase is quadratic in a,b. This proves both the claimed representation and its polynomial construction; no table over 4^n labels is stored. The executable uses exact integer binary masks.

Conjugating a bare label by CCZ on a triple keeps a and changes b by u on that triple, with coefficient the normalized Walsh value of f(x)+f(x+a) at u, where f(x)=x_0 x_1 x_2. The local weight multiplied by 2 is explicit:

* a=0: weight 2 only at u=0.
* a≠0: weight 0 unless a·u=0. Take any local i with a_i=1, and the other indices j,k. The weight is (-1)^(u_i+u_j u_k).

For the second formula, the derivative is invariant under x↦x+a, giving the support condition. Use x_i=0 on one representative of each pair, where the derivative is (x_j+a_j)(x_k+a_k). The two-bit Gaussian sum gives sign a_j u_j+a_k u_k+u_j u_k; the support condition replaces the first two terms by u_i. This proves the local table without enumerating paths. H swaps its a,b wires and contributes (-1)^(a_i b_i) in this **bare** convention; Z contributes (-1)^a_i. The real Hermitian convention used for trial generation is separate; conversion signs are built into its independently checked local table.

Begin the backwards graph with a=0,b=e_t. For each active CCZ allocate updated b bits and attach its local transfer table, normalized by 1/2; skip gates whose a inputs are all forced zero. H swaps pointers. Close the final label pointers with the affine boundary rows and phase of χ. This factor graph of binary variables gives the exact matrix moment for the **true** unitary suffix. The executable uses integer bucket evaluation and factors out exact powers of 2, also dividing by 2^h from the original h Hadamards in the cut packets. Complexity with a supplied width w order is polynomial in circuit and explicit boundary size times 2^O(w), with polynomial integer bit growth. A width cap can refuse; no uniform way to keep w logarithmic is asserted.

For a signed pair of packet sums, canonicalize the end constraints after constant final-label substitutions and reuse identical end-kernel contractions. This need not give a polynomial number of distinct compact kernels if the cut packet lists themselves explode. The chosen 96-cap experiment only uses explicit bounded lists. In a four-moment approximate option, aggregate the physical signed coefficient of each **identical** canonical end kernel *before* ranking its omission. If an occurrence is from packets of support dimensions d_K,d_L and its extracted characteristic scale is 2^r, unitary operator norm bounds the remaining normalized kernel moment by 2^((d_K+d_L)/2−r), rounded up to a dyadic when necessary. Take the best bound from any matching occurrence. After signed merging, omitting a set of kernels costs at most the sum of their absolute **net** coefficients times those bounds independently for each scalar. This is not justified by raw path counts.

## 3. Reproducible ranges and performance

The endpoint checker compares 64 local transfer entries, 65,216 characteristic entries on 212 packet pairs, and 90 independently solved small circuits. As a separate boundary stress, the earlier 201-wire revival has 4^100 nonzero global Pauli coefficients but a local graph of width 3 and 1,393 bucket cells for the indicated cross-packet moment. Its normalized value is exactly 1/2; the reversed symmetric cross supplies the other half of the known bias 1. This uses the simple commuting family as a representation test, not a claimed hard instance.

For isolated packet-pair samples at the first 24-cap cut of the repeated matching family (four fixed pairs each), local transfer matches both an explicit Pauli comparison and a dense small reference. Reported widths/slots are the local graph including requested boundary:

| n/D | Explicit Pauli terms | Transfer bits | Width / slots | Approx. local seconds per pair | Explicit Pauli seconds per pair |
|--:|--:|--:|--:|--:|--:|
| 9/4 | 10 | 9 | 3 / 35 | .0005 | .0002 |
| 9/5 | 188 | 18 | 6 / 359 | .0012 | .0018 |
| 9/6 | 3,202 | 27 | 12 / 12,095 | .004 | .031 |
| 9/7 | 22,248 | 36 | 19 / 1,137,279 | .19 | .20 |
| 12/5 | 1,512 | 27 | 7 / 1,047 | .0025 | .017 |

These last two columns exclude preparing the common graph or explicit Pauli table and are not whole-circuit timings. The growth to width 19 illustrates a different failure mode than the size of one Pauli list.

The whole tested stream uses nine wires, six CCZ layers, at most 96 retained packets and peak transient source size 169. At each cut use full local signed correction if at most four CCZ transitions survived the conservative graph construction. Otherwise use a cross when squared loss fits; if that fails, try the two-vector interval. There are ten cuts: one zero, one cross-only, one trial interval, seven full. At the key gate 46, the two trial vectors from the 32-entry clipped candidate give a charge .037918819 with the first .011042847 already charged. In isolation the four moments use 15 graph variables, max width 6, 3,116 distinct canonical end kernels and 557,764 computed output slots (about 2.41 seconds in one run). The estimator's **entire stream** uses no untruncated Pauli table; explicit Pauli evaluations run only in optional independent controls.

| n/D | Retained/peak packets | Max width among used endpoint contractions | Guaranteed bias error | Actual difference | Stream time / exact small state |
|--:|--:|--:|--:|--:|--:|
| 9/6 | 96/169 | 6 | .048961666 | .001366198 | about 54.5 s / .003 s |

The reference bias is 3309/8192. The new route removes that table as a requirement, but is slower on this tiny circuit than the old matrix-interval prototype and than direct state evolution. Timing figures are illustrative, excluding independent reference for the estimator. The different next obstacle is the number and width of distinct terminal contractions, alongside exact forward Gram projection cost.

For the separate signed approximation at gate 46, after net coefficient merging 3,094 of the 3,116 candidate kernels have nonzero coefficients in at least one requested scalar. Strict budgets up to 1/6000 per scalar safely omit 15 further kernels, yielding cumulative physical error <.049284769. This omission removes only a small fraction of kernels; it is a witnessed signed approximation, not a speed breakthrough or a scaling claim.

## Replay

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_pauli_boundary_transfer.py --controls
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_transfer_trial_stream.py --controls

Use normal Python, not -O. The first command verifies the transfer and compares exact small references. The second includes clipped-heap and signed-omission checks before the complete true-factor run; independent Pauli controls can be omitted and are never used for any cut decision. The next falsifiable experiment is whether common internal variables can be contracted once across many different terminal constraints without inflating the boundary, and whether fixed-error signed merges can substantially reduce their number on wider/deeper circuits. Neither a universal compiler nor the P=BQP equality is established.
