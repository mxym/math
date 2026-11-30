# Quadratic offset gauges by a protected symplectic space

**Result.** The [terminal cubic descent](FactorTerminalCubicBlocks.md)
can absorb arbitrary quadratic offsets independent of the data word.
Its cost depends on the binary span of their quadratic coefficients
and its polar radical, not on the number of monomials in the offset.
After the [parity-constrained hull](FactorConstrainedActivationHulls.md),
a protected symplectic space of dimension \(p\), \(r\) pivot data
readouts, and a terminal size \(m\) give an exact signed reduction to
at most \(2^{r+p+2m}\) explicit cubic phases, of unscaled coefficient
\(\ell_1\)-norm at most \(2^{(p+m)/2}\). The actual circuit multiplier
is unchanged. The protected dimension is minimal among nondegenerate
enclosures of the offset span; the result is not a lower bound on
all possible reductions. The two fixed echo circuits admit such
cubic charts in both orientations, but not yet a small enough
certificate for a new numerical simulation claim or general BQP.

## 1. The offset subspace

Write the supplied signed residual as
\[
 \Gamma'\mathbb E_{y,z,w}(-1)^{q(L(y,z,w)+\delta(y,w))+R(y,z,w)} ,
\]
where \(q\) is quadratic, \(R\) cubic, \(\delta\) has degree at most
two and is independent of \(z\), and
\[
             L= Mz+\sum_i y_i K_i z+\ell_{\rm aff}(y,w),
\]
with \(\ell_{\rm aff}\) affine. The variables are initially independent
fair words. The \(K_i\)'s may have arbitrary ranks. The case where
independent rank-one flags already exist uses \(r=0\). Move the
constant of \(q\) into \(R\) and all affine parts of \(\delta\) into
\(\ell_{\rm aff}\).

Let \(B\) be the polar of \(q\) with radical \(K\).
Choose any complement \(V_0\) to \(K\). The polar is nondegenerate
on \(V_0\), and on \(K\) the quadratic \(q\) is a linear form, since
\(q(0)=0\) and the polar vanishes. The two subspaces are orthogonal.
Thus the \(K\)-part of the argument gives only a degree-at-most-two
phase and may be put into \(R\); its projection introduces no pure
data cubics. Afterwards replace all target maps by their projections
to \(V_0\).

Let \(\Delta\) be the span, in \(V_0\), of the coefficients of
the degree-two monomials in \(\delta\). Let \(d=\dim\Delta\)
and \(b=\operatorname{rank}(B|_\Delta)\). Then the smallest dimension
of a nondegenerate subspace containing \(\Delta\) is
\[
                             p=2d-b.                                \tag{1}
\]
Both the span and the rank in (1) are computed by binary linear
algebra on the written coefficients. Thus this bound can be much
smaller than the full outer polar rank. A new hull can be formed
on the projected matrices. Alternatively, keep the independent
coordinate model and equalities of an original containing hull:
the later calculations only need the projected terms in that model,
and any projected zero map can be ignored in the paired selection.

To prove (1), let \(N=\operatorname{rad}(B|_\Delta)\), of dimension
\(d-b\). In any nondegenerate enclosure \(P\) the map
\(P\to N^*\) given by the pairing with \(N\) is onto: the functionals
of independent vectors of \(N\) are independent on \(P\).
Its kernel contains \(\Delta\), so \(\dim P\ge d+(d-b)\).
For existence split the restricted space using alternating pivots
as \(\Delta=\Delta_0\oplus N\) with \(\Delta_0\) nondegenerate.
In \(\Delta_0^\perp\) find a partner for each basis vector of \(N\),
by solving linear pairing equations that give the identity matrix
against that basis. The span of \(N\) and these partners is
nondegenerate because its polar matrix has block form
\(\left(\begin{smallmatrix}0&I\\I&D\end{smallmatrix}\right)\)
for some alternating \(D\). Together with \(\Delta_0\) it gives
the required enclosure \(P\). All these steps work deterministically
in polynomial bit time. In particular one may not charge only \(b\):
a nonzero isotropic offset span still needs partners.

## 2. Put the offset and the terminal obstruction in one Fourier gauge

Use a rank-one hull basis \(u_i v_i^\mathsf{T}\) for
the activation space and perform the parity pivot elimination.
As in the [prior proof](FactorConstrainedActivationHulls.md),
condition on, and later average, the \(2^r\) independent pivot
data readout fibres. This is an affine substitution in the data
word, and the old variables \(y\) are linear in the free bits
and the independent kernel spectators. The degree-two offset
coefficients in the new variables are still in \(\Delta\);
new affine terms can be put into the affine offset. The formerly
dependent flags contribute only to a \(z\)-independent affine
offset, since their data readouts are now fixed. The full
physical multiplier remains \(\Gamma'\).

In each pivot fibre split the target as \(P\oplus P^\perp\).
The \(P^\perp\)-projection has **no** quadratic offset.
Apply the paired greedy rule to this projection of the free
rank-one maps and the restricted data covectors. Let \(I\)
be terminal and \(U\subseteq P^\perp\) the nondegenerate span
of its \(u_i\)-projections, of dimension \(m=|I|\).
The input maps, and hence \(I\), do not depend on the fibre
values. Condition on the further \(m\) independent readouts
for \(I\) in the remaining data direction space.

The orthogonal complement of \(P\oplus U\) now contributes
a cubic phase. To see this directly, after projecting away
the offset all unpaired maps can be grouped by equal nonzero
remaining covectors. Two distinct groups have zero mutual
polar by terminality; the common linear readout within each
group squares to itself. Its self-quadratic contribution is
therefore that readout times a quadratic in its flags, and
its pairing with the affine background is at most cubic.
The quadratic on the affine background is already degree
at most two. (This is the proof of terminal descent applied
on \(P^\perp\), not a statement that nonlinear conditioning
leaves a uniform law.)

On \(P\oplus U\), expand \((-1)^q\) in its nondegenerate
Walsh basis. Its \(2^{p+m}\) coefficients have magnitudes
exactly \(2^{-(p+m)/2}\). Substituting any one Fourier
character costs only a degree-at-most-two phase, even
including the original quadratic offset. Thus all terms
are cubic. Including the two uniform data-fibre averages
gives at most \(2^{r+p+2m}\) terms and coefficient
magnitudes \(2^{-r-m-(p+m)/2}\). Consequently their
unscaled absolute sum is \(2^{(p+m)/2}\) before merging
identical phases. If a subsequent algorithm approximates
each normalized raw cubic, its tolerance must be
at most \(\epsilon/(G\,2^{(p+m)/2})\) for physical error
\(\epsilon\), where \(G\ge|\Gamma'|\). There is no
loss from parity conditioning other than the number
of explicit data fibres; their probabilities sum to
one. Degrees are bounded, so each written cubic ANF
and every exact dyadic coefficient has polynomial size.

If \(R\) has no pure data cubic, the
[physical high-rank screen](FactorConstrainedActivationHulls.md)
can also be applied without this extra \(P\)-expansion.
It does not depend on the offset, which contributes no
conditional data polar. Large high-rank screens and
low-rank cubic reductions are thus different choices;
a large \(p\) can still make the latter useless.

An example showing the need to account for a polar partner:
take \(q(a,b)=ab\), \(a=y_1y_2\), \(b=y_3z_1\).
The offset space is isotropic of dimension one (\(b=0\)
in (1)), and there is no paired activation witness.
Nevertheless the phase is a genuine quartic
\(y_1y_2y_3z_1\). It has physical bias \(7/8\) in the
[coherent bent-work construction](FactorQuarticPrincipalRank.md).
The \(p=2\) gauge is the four-character signed expansion
of \((-1)^{ab}\), and returns \(7/8\) exactly. Taking
its offset rank alone as a sufficient gauge dimension
would erroneously report \(p=0\).

## 3. Exact supplement to the two echo charts

The [previous chart result](FactorConstrainedActivationHulls.md)
established actual physical high-rank extraction but did not
assert that its offsets were affine. Here the verifier
rebuilds each polynomial from the same pinned physical
circuits and checks the **entire cubic support**, not only
the conditional data polar. The counts in the three existing
charts are:

| Echo chart | \(WYZ\) | \(YZZ\) | \(YYZ\) | All other degree-three types |
|---|---:|---:|---:|---:|
| Nine wires, first chart | 22 | 2 | 0 | 0 |
| Twelve wires, first chart | 27 | 4 | 0 | 0 |
| Twelve wires, alternative chart | 28 | 2 | 1 | 0 |

Thus in every chart **no** \(WYY\) or \(WZZ\) term exists.
The offset left by the Gauss step is affine (\(p=0\))
in either orientation, and the bare cubic \(R\) has
neither \(YYY\) nor \(ZZZ\). Reversing \(Y,Z\) is therefore
valid both for the screen and for descent; in the first
two charts a new row/column hull then needs no constraints.
Recompute the terminal witness in both directions:

| Echo chart | Forward \(r,m\) | Reverse \(r,m\) | Forward cubic count bound | Reverse cubic count bound |
|---|---:|---:|---:|---:|
| Nine wires, first | 2, 20 | 0, 20 | \(2^{42}\) | \(2^{40}\) |
| Twelve wires, first | 1, 24 | 0, 24 | \(2^{49}\) | \(2^{48}\) |
| Twelve wires, alternative | 0, 26 | 0, 26 | \(2^{52}\) | \(2^{52}\) |

The physical exponents remain 19 and 24 after the
previous 22- and 26-bit Gaussian elimination. These are
checked signed algebraic descriptions of the same
amplitudes, not new pointwise numerical approximations.
Even the improved explicit term counts are too large to
declare a useful simulation of these examples; they certainly
do not imply a universal small certificate.

## Replay

Run `python3 verify_factor_quadratic_offset_gauges.py` in the full
research directory without `-O`. The exact checks include 420
minimal symplectic enclosures, 144 full ANF and signed phase
identities with offset radicals, all three original echo
charts in both directions, and the isotropic physical fixture.
The small tests expand the actual cubic sums; for the large
echoes the script certifies the parameter bounds and normalizer,
not an enumeration of the \(2^{40}\) or more terms.
