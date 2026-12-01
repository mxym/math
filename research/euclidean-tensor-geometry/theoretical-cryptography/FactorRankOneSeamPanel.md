# Share a rank-one seam instead of replaying every route

This is an exact follow-up to the moving-sector implementation on the
actual frozen 18-wire, 10-bank word. It keeps the same detector and
partial Fourier chart. Two identities reduce 32 individually evaluated
cross-sector histories to eight middle-sector reconstructions. The live
numeric arena is now **1 MiB**, rather than the previous 1.25 MiB or
the dense prefix's 2 MiB. This improves the lower-memory evaluator, not
the speed of dense simulation.

## Merge the first seam before the middle evolution

Use the same gate numbering and the same sparse source at the cut
after gate 17. The moving labels are (x3, x4 XOR x14*x15) until the
Toffoli at gate 22. That Toffoli realizes the label change to (x3,x4).
The three gates 18 through 20 are physically disjoint from both the
first crossing gate 21 and this Toffoli. Hence they can be evaluated
after the crossing and relabel, preserving the real gate word.

Fix the desired outgoing first-seam sector m. A packed seed record x
can contribute only when its second moving label agrees with m. If
guard x6 is off, it contributes its unchanged amplitude only when its
first label agrees as well. Under guard x6=1 it contributes half its
amplitude to the same exterior index and half to the index with bit 5
flipped; the latter has opposite sign when the first label disagrees.
This is exactly the rank-one two-by-two block relation of gate 21.
A single scan of the exact sparse source therefore builds the **sum**
of both incoming contributions directly in one 16-wire payload
vector. Run gates 18–20 and 23–29 once on that sum. Denote the resulting
pre-second-seam payload in sector m by Phi_m.

## Factor the second seam across all sectors

The compiled terminal detector preserves the cut bits. At gate 30
the Fourier axes are exactly cut bits 3 and 4, and the guard is retained
bit 9. Let E be the diagonal projector onto x9=1 on the payload and
let eps_m=(-1)^parity(m). Acting on the four payload vectors, the entire
guarded reflector is

~~~
Psi_b = Phi_b - eps_b * W
W = (1/2) E sum_m eps_m * Phi_m .
~~~

In the first pass, generate each of the four Phi_m once and add its
signed part to the common panel W. Store W only on the enabled guard,
half the payload coordinates. In a second pass, regenerate each
Phi_b once, subtract the panel in place, and apply all remaining
gates and the exact terminal permutation dot within b. The scalar
uses the full coherent Psi_b, not the sum of independently evaluated
quadratic path terms.

More generally, with d labels and one guarded Householder seam
I - 2 |u><u| tensor E, one panel suffices:
W = E sum_m conjugate(u_m) Phi_m, Psi_b = Phi_b - 2 u_b W.
For coordinate-projector E of rank r, the panel is r coefficients.
Given streamed pre-seam sector payloads and a sector-preserving final
effect, the same two passes require at most 2d payload generations
and one work vector in addition to the panel. In a model where the
second pass reconstructs Psi_b from its own Phi_b plus a cached
**linear** summary, r independent panel coordinates are necessary
in the worst case for a seam with at least two nonzero label
coefficients: keep Phi_b fixed at zero and vary another coupled sector over the entire range of E. This
restricted dimensional statement is not a memory lower bound for
scalar-only algorithms or for the fixed source.

## Exact full-word evaluation and resources

For the actual word, one arena contains a capacity of 65,536 packed
32-bit source records, one float64 vector of 65,536 entries, and a
float64 panel of 32,768 entries. The staging buffer for the early
sparse source aliases the later work-vector region. This is
1,048,576 allocated numerical-buffer bytes, half the 2,097,152 dense
bytes and 20 percent less than the prior 1,310,720 replay arena.
Small scalar plans and recursion depth are separate. These are
not measurements of Node's process RSS.

The branch reconstruction and signs are exact binary64 dyadics.
Each complete Phi_m is a piece of the true state with collective
squared norm 512. The panel and every partial panel sum have norm
at most sqrt(512), by Cauchy-Schwarz over at most four sectors and
the 1/2 coefficient. All local operations fit with the actual
common exponent at most 21. In the final signed dot, the sum of
absolute products is bounded by the true squared norm 512, so
clearing its denominator uses at most 51 bits.

The exact complete bias is **42647995605099/281474976710656**.
An independent integer implementation of the panel method and
the literal full original-frame Walsh simulation agree. The
verifier also checks the actual commutations and the seam coefficient
identities, and compares 48 smaller signed guard matrices directly.

On one Xeon Platinum 8573C core with Node 24.22.3, the following
interleaved process medians include fixed-table recognition, sparse
construction, all reconstructing passes, and the final detector:

| Repeat | Factored panel | Prior sector replay | Dense prefix |
|---|---:|---:|---:|
| 1 | 37.882 ms | 58.175 ms | 11.282 ms |
| 2 | 37.539 ms | 61.601 ms | 13.507 ms |
| 3 | 33.758 ms | 62.721 ms | 14.541 ms |

The panel saves 35–46 percent wall time relative to the old
sector replay on those runs. It remains slower than the dense
prefix by 2.3–3.4 times. These are same-run comparisons; the dense
method has measured faster in quieter runs. No state truncation,
general complexity improvement, or result for other schedules is
implied.

~~~sh
python -B verify_factor_rank_one_seam_panel.py --full-reference
node verify_factor_rank_one_seam_panel.js --benchmark
~~~
