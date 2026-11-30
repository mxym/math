# Exact operator-Schmidt spectrum of a frozen three-bank period

The [endpoint symmetry diagnostic](FactorEndpointSymmetry.md) found no input-preserving Clifford endpoint quotient. Here we test a different middle representation: a sum of tensor-product **operators** for one whole period, on balanced spatial cuts that keep all first-bank triples intact. On both frozen cases this fails to produce a small *uniform operator-norm* approximation, even though one specified output can behave differently. These are cut-specific rank bounds, not runtime lower bounds.

## 1. A closed spectrum from the two internal banks

Write the actual period as \(T=K D_C K D_B K D_A\) with \(K=H^{\otimes n}\). Take any spatial split \(L|R\) keeping the first-bank triples intact. Then \(D_A,K\) are products of local operators across this split. Left and right multiplication by such local unitaries preserve normalized operator-Schmidt coefficients. Thus the relevant middle operator is \(V=D_C K D_B\).

View its normalized Choi vector as a matrix with row coordinate \((y_L,x_L)\) and column coordinate \((y_R,x_R)\). The entries are
\[
 2^{-n}(-1)^{P_C(y)+y\cdot x+P_B(x)} .
\]
Here \(y\cdot x\) separates into the two sides of the spatial cut, as do the noncrossing gates. Those signs act by local diagonal unitaries in this Choi bipartition and do not change singular values. What remains factors into the normalized sign states on **independent output and input copies** for the \(C\) and \(B\) banks.

Each crossing CCZ has a one-wire side and a two-wire side. Let \(Q=|11\rangle\langle11|\) on its two-wire side. The two terms in the split \(I\otimes(I-Q)+Z\otimes Q\) are orthogonal on both sides in normalized Hilbert–Schmidt coordinates, with squared Schmidt masses \(3/4,1/4\). Equivalently, in the sign-state picture the two-wire AND trigger has those masses under the uniform bits and the one-wire Walsh columns are orthogonal. All crossing triples within a matching are disjoint; the two distinct banks act on independent Choi copies. If the crossing counts are \(b,c\), put \(m=b+c\). The **exact** squared singular values, including multiplicity, are
\[
 \lambda_w=3^{m-w}/4^m,\qquad \text{multiplicity }\binom mw,\qquad 0\le w\le m .
\]
In particular the operator Schmidt rank is exactly \(2^m\).

If \(A\) is any approximation by \(r\) separable operators across this split, then the sum of the discarded squared singular values bounds \(2^{-n}\|T-A\|_F^2\) below, by the best rank-\(r\) approximation in the reshuffled Choi matrix. Since \(2^{-n}\|\Delta\|_F^2\le\|\Delta\|_{\rm op}^2\), the least rank passing that squared-mass tail is a necessary lower bound for uniform operator-norm approximation. These are mass tails of the actual normalized Choi vector, not per-coefficient error estimates.

## 2. Canonical deletions can have much larger error than their Choi masses

The canonical product Schmidt factors can be indexed by the AND-trigger bit for the two-wire side of each crossing gate. For \(B\) these histories constrain input bits and give input coordinate projectors \(P_u^B\); for \(C\) they constrain output bits and give \(P_v^C\). A canonical term in \(V\) is \(P_v^C V P_u^B\), including the corresponding signs on the complementary one-wire sides. To see this after local Choi signs, condition independently on all two-wire triggers: the complementary one-wire characters are orthogonal for distinct history bits, and the conditioned supports on the two-wire sides are disjoint. The local Choi unitary from \(y\cdot x\) preserves that orthogonality.

Different term pairs have disjoint matrix entry supports. If any canonical term is omitted, restrict to a compatible input basis column. It has at least \(4^{-c}2^n\) omitted entries from that term, each of absolute size \(2^{-n/2}\). The symmetric row argument uses \(b\). Hence any nonempty deletion of whole canonical terms has error
\[
                  \|\Delta\|_{\rm op}\ \ge\ 2^{-\min(b,c)}.
\]
No sign cancellation can remove these omitted entries.

For dropping just the **least-mass term**, every trigger is 1. The \(B\) input pins and \(C\) output pins then separately fix ordinary individual bits; the diagonal bank signs can be removed by unitary multiplication. The norm of the omitted term equals that of \(P_v^C K P_u^B\), a product of one-wire maps. That norm is exactly \(2^{-s/2}\), where \(s\) is the number of bits pinned on **both** sides in the input/output sense. A one-wire factor has norm one if at most one end is pinned and \(1/\sqrt2\) if both are pinned. This gives the operator error of the unique best one-term Frobenius truncation, not a claim about all other rank-\((2^m-1)\) approximants.

## 3. Two original fixtures

There are ten unordered balanced intact-first-triple cuts per instance. The \(15\)-wire cuts have two vs. three triples; \(18\)-wire cuts have three vs. three, with complements counted once. All are computed from the frozen matching seed.

| Wires / banks | Minimum \(b+c\) | Minimum exact rank | Necessary rank for \(\epsilon=0.05\) | For \(\epsilon=0.025\) | For \(\epsilon=1/(40k)\) |
|---|---:|---:|---:|---:|---:|
| 15 / 16, \(k=5\) | 8 | 256 | 232 | 246 | 255 |
| 18 / 10, \(k=3\) | 9 | 512 | 455 | 487 | 506 |

Each lower count is minimized over the ten cuts, rounding the binomial tail threshold in exact rational arithmetic. Here \(k\) is the number of periods. For context \(1/(40k)\) is a per-period uniform norm budget that, for contraction updates and an unnormalized bias estimate, suffices to keep a \(k\)-period bias error within \(0.05\) by telescoping. No contraction promise is needed for the rank necessity itself.

On **every** tested cut at that per-period error budget even one canonical term deletion is impossible, by the row/column lower bound. On the two best exact-rank 15-wire cuts the smallest-mass term alone has squared operator error \(1/16\) and \(1/8\), respectively; on the best 18-wire cut it is \(1/32\). This shows why small Choi mass need not justify deleting a term for arbitrary incoming states.

The script checks 14 independent small dense middle operators and pinned-term restrictions against the two closed formulas. The frozen certificate needs only the three matchings and exact combinatorics (about \(0.02/0.07\) seconds including matchings generation), never a frozen output state or measured bias. It proves no end-to-end speedup: the proposed uniform operator truncation leaves essentially the whole separable sum, and factorized application may still be much cheaper than that explicit sum. Input-restricted approximation, nonuniform signed cancellation and other cuts are not ruled out.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_period_operator_schmidt.py --test**.
