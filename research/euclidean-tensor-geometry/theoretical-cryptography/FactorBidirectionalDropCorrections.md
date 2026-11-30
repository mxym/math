# Two-sided signed corrections for physical prefix truncation

The [physical prefix certificate](FactorPhysicalPrefixGroups.md) bounds a dropped state's effect by its full normalized norm. Here one may compute a short **signed approximation to the observable overlap** of each drop using a separately certified backward state. Only the unknown backward part pays a norm error, and the estimate remains in physical units. A successful short two-sided description remains a structural property, not a universal claim.

## 1. A reproducible physical vector for dropping an aggregate

Use the signed future groups of the preceding note (the [translation groups](FactorTranslatedPrefixGroups.md) are permitted as well). For each discarded label \(k\) at cut \(i\), let its actual physical aggregate be \(a_k\). Choose a nonempty explicitly represented affine subset \(L_k\subseteq C_k\) of its group; one known representative is always a valid choice. The earlier binary common-shift computation supplies larger subsets, with membership test in polynomial time. For a translated group use a subset preserving the original exactly equal nonconstant row. The known class signs within the chosen subset are \(\sigma_b\). Define the physical drop vector
\[
              d_i=\sum_{\text{discarded }k}
                     \frac{a_k}{|L_k|}\sum_{b\in L_k}\sigma_b|b\rangle .
\]
Its aggregate in each removed group is exactly \(a_k\), and zero in all other groups, so subtracting this vector produces precisely the same kept aggregates as the original procedure. The exact future-polynomial propagation property gives the same later aggregate updates regardless of the untracked complement. The supports of the indicated subsets are disjoint, so \(\|d_i\|_2^2=\sum |a_k|^2/|L_k|\). In general this is not an orthogonal projection of the full state if \(L_k\) is a strict subset; no contraction property of that oblique replacement is used below. The denominator is explicit, unlike the number of all states in a nonlinear label.

Write the true gates of \(V\) in forward order. The virtual approximant after a gate followed by clipping equals that gate applied to its previous virtual state minus the just defined \(d_i\). Let \(c_i\) be the exact normalized backward state on cut \(i\), obtained by applying the adjoints of the remaining gates to the fixed output basis state. Unrolling this recurrence against the output gives the exact identity
\[
                    \beta=\widehat\beta+\sum_i \langle c_i,d_i\rangle .
                                                               \tag{1}
\]
All later gates in (1) are the actual unitaries, not projected ones. Thus the identity does not depend on an assumed stability of the oblique truncation map.

## 2. A computationally checkable two-sided bound

Build backward approximate states \(\widetilde c_i\) by ordinary sparse computational-basis propagation and clipping, with a chosen list cap. Each such clipping is an orthogonal projection, with known lost \(\ell_2\) norm. Unitary evolution between projections gives a verified error \(e_i\ge\|c_i-\widetilde c_i\|_2\) by summing those physical lost norms along the backward path. This is an upper bound, not an assumption that all truncated errors are independent.

When \(e_i<1\), include the *signed* correction \(\langle\widetilde c_i,d_i\rangle\) in the estimate; computing it only scans the explicit backward basis support and tests membership in the relevant \(L_k\), using the forward group label to locate it. Its residual error is at most \(e_i\|d_i\|_2\). When \(e_i\ge1\), optionally omit the correction and use \(\|d_i\|_2\) because the exact \(\|c_i\|_2=1\). Therefore
\[
 \left|\beta-\left(\widehat\beta+
              \sum_{i:e_i<1}\langle\widetilde c_i,d_i\rangle\right)\right|
 \le \sum_i \min(1,e_i)\|d_i\|_2 .                             \tag{2}
\]
This is often smaller than a sum of unconditional forward norms, because it computes potentially cancelling forward/backward contributions before bounding their unknown parts. It still fails when both retained descriptions are poor. Numerator factors are the **true** prefix and suffix Hadamard normalizers. Squared norm formulas and upper square-root bounds are computed exactly or conservatively with dyadic rationals; an echo's total Hadamard count is even, so every correction has a dyadic physical value. The proof does not rescale by an ordinary unnormalized cubic average.

The runtime is polynomial in the circuit size and the explicit forward/backward list caps, including their actually produced candidate drops. The identity is an elementary dual weighted residual on a unitary evolution; the point here is that one can compute such a correction with the *signed equivalent* path groups and a certified subset, without full group counting or unsigned Pauli-key enumeration. No prior claim of generic sparse state simulation is made.

## 3. Stress outcome and exact replay

The [nine-wire six-layer echo](FactorRegularEchoStress.md) has true \(Z\) bias \(3309/8192\). In the replay, a forward cap of 480 has a forward-only error upper bound about \(0.83503\); using a backward cap of 504 yields a corrected value about \(0.4047064\) and conservative physical bias error below \(0.175\), proving its sign. Forward cap 64 with backward cap 504 gives a corrected value about \(0.39950\), but error about \(0.573\), so it **does not** certify the decision. Backward cap 512 yields the exact bias even with the approximate forward sweep, but this uses the full physical dimension and is not a compression win. A small two-sided error bound is not guaranteed in larger circuits.

`python3 verify_factor_bidirectional_drop_corrections.py` verifies 200 combinations against exact independently evolved echo biases, finds 44 nonzero signed corrections, and repeats the depth stress over several forward and backward caps. These are physical observable error checks, not a proof of \(P=BQP\).
