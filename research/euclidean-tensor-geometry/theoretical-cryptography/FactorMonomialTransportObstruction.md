# No persistent monomial symmetry along the three frozen matching banks

The [period diagnostics](FactorPeriodKrylov.md) find only the identity ordinary wire permutation preserving all three bank colours. Here the conclusion extends to a larger, precise class: **any** unitary computational-basis relabeling with arbitrary entry phases, possibly changing from cut to cut, is scalar if its exact Heisenberg transport stays monomial at every full-bank boundary. No affine assumption on the original relabeling is needed.

This excludes an exact computational-basis orbit quotient transported step by step at these boundaries. It does not exclude quotients in a different basis, partially resolved phases, nonmonomial Clifford gauges, approximate symmetries, or even a monomial commutant of the whole period that becomes nonmonomial at interior boundaries.

## 1. The intersection of monomial operators with their Fourier image

Let \(K=H^{\otimes n}\) and
\[
 V|x\rangle=f(x)|\pi(x)\rangle,\qquad KVK|b\rangle=g(b)|\rho(b)\rangle,
\]
where \(\pi,\rho\) are permutations of \(\mathbb F_2^n\) and all \(f,g\) have absolute value one. The identity \(VK|b\rangle=g(b)K|\rho(b)\rangle\) gives
\[
 f(x)(-1)^{b\cdot x}=g(b)(-1)^{\rho(b)\cdot\pi(x)}.
\]
Dividing by the \(b=0\) relation and evaluating at \(x=0\) shows
\[
 b\cdot x=(\rho(b)+\rho(0))\cdot(\pi(x)+\pi(0)).
\]
Since \(\rho\) is a permutation, the right-hand linear functionals cover all directions. In particular the individual coordinates of \(\pi(x)+\pi(0)\) are linear in \(x\), so \(\pi(x)=Mx+a\) with \(M\) invertible. The \(b=0\) identity then says \(f(x)\) is a global phase times \((-1)^{c\cdot x}\). Conversely Fourier conjugation of this form has affine linear part \(M^{-T}\), carries a linear phase, and exchanges translation with modulation up to the corresponding \(M\) factors. This follows by substituting \(Mx+a\) in the character sum. For \(M=I\), a pure modulation becomes translation by its modulation vector.

## 2. Cubic matching phases force each block partition

Let \(P(x)=\sum_{T}\prod_{i\in T}x_i\) be the phase ANF of one perfect triple matching, and let \(C(v,w,z)=\Delta_v\Delta_w\Delta_z P\). This is the direct sum of alternating volume forms on the coordinate 3-spaces of the matching. For a vector \(v\), the alternating 2-form \(C(v,\cdot,\cdot)\) has binary rank **twice the number of blocks in which \(v\) is nonzero**. Indeed a nonzero contraction of a 3-dimensional volume form has rank 2, and the disjoint contributions add rank.

If \(P(Mx+a)+P(x)\) has degree at most two, third differences give \(C(Mv,Mw,Mz)=C(v,w,z)\). In particular the rank-2 vectors (those supported in one block) are preserved. Any two distinct nonzero vectors in a given block must map into the same target block: otherwise their sum maps to a vector of contraction rank 4, whereas their nonzero sum starts in one block. Thus \(M\) permutes the 3-dimensional coordinate blocks, with an arbitrary invertible map within a block. Conversely this block-permuting matrix pattern is stable under \(M\mapsto M^{-T}\).

Any two frozen matchings are pair-linear: their triples intersect in at most one wire. An invertible \(M\) preserving both block decompositions must map their one-dimensional intersections to one-dimensional intersections, so it permutes the coordinate lines. Over \(\mathbb F_2\) this makes \(M\) an ordinary wire permutation. With the third matching as well, the exact coloured constraint test in the preceding note forces the identity on both fixtures.

Also, when \(M=I\), \(P(x+a)+P(x)\) has degree at most one **only** for \(a=0\): a nonzero component in any matched triple produces a nonzero quadratic coefficient on the complementary pair. Within a triple these pair keys are distinct, and they cannot cancel between disjoint triples.

## 3. Applying these facts at consecutive banks

Write \(D_j=\operatorname{diag}((-1)^{P_j(x)})\) and suppose \(V_0,\ldots,V_m\) are monomial with
\[
 V_{j+1}= K D_j\, V_j\, D_j K\qquad (0\le j<m).
\]
A matching followed by a full Hadamard is the actual gate bank. The asserted criterion applies to any stretch with all three colours among the **interior** indices \(1,\dots,m-1\); both frozen circuits have such stretches.

The operator \(D_jV_jD_j\) remains monomial, and so does its Fourier image by assumption. Section 1 makes both affine with a linear sign up to global phase. For each interior \(j\), \(V_j\) itself was already shown to have that form at the preceding bank. Its underlying linear part at \(j+1\) is the inverse transpose of the one at \(j\), hence only two alternating linear matrices occur. The original and conjugated signs differ by \(P_j(M_jx+a_j)+P_j(x)\), which must have degree at most one. By Section 2 both alternating matrices preserve the block decompositions of each interior bank, using closure under inverse transpose. They must be a wire permutation preserving each of the three colours, hence the identity. Section 2 then forbids any nonzero interior translation. The Fourier image of an interior modulation at the next interior cut would be a translation, so that modulation must also vanish. A scalar at one cut implies the same scalar at all cuts by unitary conjugation.

Appending a full \(K\) after the last CCZ for this algebraic test is equivalent to moving any output measurement description to that cut. In either original fixture one can also simply restrict to earlier genuine full-bank boundaries, since the proof already forces scalar transport on a finite interior stretch. The conclusion does not depend on the frozen bias values.

The companion verifier can independently test the bank permutations and exact temporal moments. Its test mode also exhausts the two-bit relabelings with fourth-root phases in Section 1: 384 of 6,144 stay monomial under both representations, exactly the affine-and-linear list.
