# Gate-time signed row groups with physical norm certificates

The [exterior Gram screen](FactorCubicConditionalInterfaces.md) applies to general phase decompositions but still multiplies its bound by the large global path scale. Here an actual serialized quantum echo admits a different, **normalized unitary** error bound. It avoids the artificial global amplification of an absolute phase error. Small signed lists do not necessarily work, as the same stress instance demonstrates.

## 1. Equivalence of future path rows

Consider a real circuit \(V\) of Hadamards and diagonal \(Z,CZ,CCZ\) gates with computational-basis input and output fixed to zero, such as \(V=U^\dagger Z_tU\). At a cut between gates, let \(b\) label a current computational-basis state. The suffix has a common path variable for every future Hadamard except the last one on each wire, which leads to the fixed final bit zero. A wire with no further Hadamard must already have bit zero; otherwise its entire row is zero and it is declared invisible. All other \(b\) have a future path polynomial in the **same** free bits. Each Hadamard contributes its usual quadratic product, each diagonal gate its ordinary phase, and the common suffix scale is \(2^{-H_{\rm future}/2}\) before summing over suffix paths.

Group the visible basis states by the nonconstant part of this polynomial. Their constant phases give signs \(\sigma_b\in\{\pm1\}\) relative to the common row. A common term in all future rows can be suppressed in the label. The true suffix bra has entries proportional to \(\sigma_b\) within each group, since the full suffix sums differ only by this sign. For each group \(C_k\), define the orthonormal vectors
\[
              w_k=|C_k|^{-1/2}\sum_{b\in C_k}\sigma_b |b\rangle.
\]
Let \(P_i\) project onto their span at cut \(i\).

## 2. Exact aggregate propagation, including when members are never listed

For a state \(\psi\), store the signed aggregate \(a_k=\sum_{b\in C_k}\sigma_b\psi_b\) and one actual representative for each nonzero aggregate. Consider the next gate \(G_i\). If it is diagonal it changes only the constant sign. If it is a Hadamard with a free output bit, fixing that bit in the common current row shows that for every \(b\) in the old label, its branch has the same new label and the same signed transfer factor up to \(\sigma_b\). This is an exact identity of the remaining path polynomials after conditioning that first bit, not just an equality of their total sums. If the Hadamard output is forced to zero by the final constraint, there is just the one visible branch; the same argument applies. Invisibility remains invisible or gives zero aggregate transfer. Therefore
\[
                       P_{i+1}G_i(I-P_i)=0.
\]
The next aggregates are computed by the representative's at most two branches, multiplying the representative's incoming and outgoing signs and the appropriate gate matrix entry. When adding several contributions to one new label keep any witness that generated it. No enumeration of a group's members or exact group size is needed for this update. In exact arithmetic all aggregate numerators are integers with a common factor \(2^{-H_i/2}\), where \(H_i\) is the **true prefix** count, not the amplified total path normalizer.

## 3. Truncation with an actual physical norm bound

Dropping a computed nonzero aggregate \(a_k\) at a cut can be realized by an orthogonal projection killing just \(w_k\). It changes the physical virtual state by norm \(|a_k|/\sqrt{|C_k|}\). The component orthogonal to \(P_i\) need not itself be erased (it has no effect on the later aggregate updates or final scalar). Dropping a set \(D_i\) simultaneously therefore has squared norm
\[
                   \sum_{k\in D_i}|a_k|^2/|C_k|.             \tag{1}
\]
The aggregate algorithm after truncation continues to track this virtual sequence of orthogonal projections exactly. Since all later gates are unitary, and any later projections are contractions, comparing the sequence to the original unprojected state by a telescoping norm bound gives
\[
       |\beta-\widehat\beta|
          \le \sum_i 2^{-H_i/2}
                \sqrt{\sum_{k\in D_i}|d_k|^2/\ell_k},        \tag{2}
\]
where \(d_k\) is the dropped *integer* numerator and \(\ell_k\le |C_k|\) is any certified group-size lower bound. This is an error on the normalized return amplitude, hence on the signed echo bias. It needs no factor \(\Gamma\) from the raw entire path sum. For the echo accepted-bit probability the bound in (2) is halved. It is not generally sound to sum only the squared local losses (the projections need not commute).

The trivial \(\ell_k=1\) is always valid. A more useful polynomial lower bound follows from the row label viewed as a list of degree-at-most-two functions of the live bits: each coefficient of a future monomial is quadratic-or-less in \(b\), since the total path phase is cubic. Intersect their polar kernels with the directions leaving the forced current bits fixed. Within that joint kernel, the condition that each coefficient is unchanged at a given representative is linear in a translation direction. Solving it gives a full affine subspace of members of the same row label and hence a readily certified \(\ell_k=2^d\); it need not give the entire group. Exact counts may be computed on small physical widths for checking. Squared quantities in (2) are rational; one can compute conservative dyadic square-root bounds in polynomial bit time. A truncated scalar with certificate below the decision margin is reliable; no universally small such certificate is proved.

## 4. Actual conservative stress results

On [the 9-wire, six-layer stress echo](FactorRegularEchoStress.md), exact grouped propagation again yields \(3309/8192\) and needs at most 512 nonzero groups. The following clipped runs use the polynomial group-size lower bounds (not enumeration of the groups):

| Kept-list cap | Approximate \(Z\) bias | Physical error upper bound (rounded up) |
|---:|---:|---:|
| 64 | \(3/16384\) | 2.430 |
| 480 | \(209523016810531/562949953421312\) | 0.836 |
| 504 | \(14056721073543/35184372088832\) | 0.236 |
| 508 | \(56952770781353/140737488355328\) | 0.157 |
| 511 | \(915277477160227/2251799813685248\) | 0.080 |

The cap-504 and larger listed values certify the sign, by exact rational comparison. The cap-64 approximation genuinely fails the \(1/3\) bias target; reducing an artificially enormous error bar is not enough. The small certified drop near 512 does not show an asymptotic compression factor. A more ambitious policy must reduce the **observable** part of the lost components, not merely list fewer paths.

This is a specialized application of standard contraction and projection inequalities, not a claim to introduce general MPS truncation (see [Vidal](https://doi.org/10.1103/PhysRevLett.91.147902)). The new steps in this setting are the exact future-polynomial equivalence, algebraically stable signed group updates, and a label-based projection certificate in physical units.

`python3 verify_factor_physical_prefix_groups.py` compares grouped propagation directly to virtual physical state vectors on 36 small echoes (14 clipped), verifies their actual per-cut projection norms, and reproduces the exact and clipped six-layer stress values.
