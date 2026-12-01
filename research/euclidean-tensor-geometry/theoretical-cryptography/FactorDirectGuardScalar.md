# A direct physical scalar from two half-guard panels

This follows the exact 896 KiB tiled evaluator on the frozen 18-wire,
10-bank word. That method regenerated the four middle-sector states
twice. The new method generates them once and never constructs the
post-seam sector states. It evaluates the actual physical bias by a
linear correction and two quadratic forms, with the same principal
numeric arena. This improves the low-memory solver rather than
beating the dense simulator.

## Move a common adjoint onto the other argument

Use the same four moving sectors, gate numbering, tile source, and
compiled terminal permutation. Let Phi_b denote the 16-wire payload
before gate 30, and let E select physical bit 9 equal to one. Write
eps_b=(-1)^parity(b) and define the same shared guard panel as before:

~~~
W = (1/2) E sum_b eps_b Phi_b .
~~~

The actual gate produces Psi_b = Phi_b - eps_b W. From the true gate
table, factor the remaining suffix as follows:

- T consists of gates 31–36, independent of either sector bit and
  preserving E.
- D is gate 37, a reflection on payload bits 9 and 10 under guard 17,
  independent of the sector.
- R is the payload reflection on bits 14 and 15 at gate 40; it is
  enabled precisely when the second sector bit b4 is one.
- M_b consists of Toffolis 38, 39, and 41. They are disjoint from R,
  and can be absorbed into the terminal permutation pi. Their
  conjugated detector P_b=M_b^T pi M_b is again an involution
  that always flips physical bit 9 and leaves the sector labels
  unchanged.

Define Y=T W and V_b=R^(b4) D T Phi_b. By expanding the actual
quadratic form after gate 30 and using T E=E T, its unnormalized
bias is

~~~
A - 2 <Y,J> + B

A = sum_b <V_b, P_b V_b>
J = E sum_b eps_b D^T R^(b4) P_b V_b
B = sum_b <R^(b4) D Y, P_b R^(b4) D Y>.
~~~

Unlike replaying the state, the common adjoint T^T has moved onto
W in the cross term. Only the two output rows on x9=1 of each
enabled four-entry adjoint block of D are needed for J.

## One source pass without a larger arena

Generate each Phi_b once. Add its contribution to W, run the tail
to V_b, and compute A_b and the in-place permutation P_b V_b in
one traversal of the true bit-9 pairs. Undo R if enabled, then
accumulate only the needed two rows of D^T directly into J. The
remaining T^T is not run on those four branches.

After this pass, load W into the working vector and apply T once,
then evaluate the cross term. Apply D once and evaluate the two
terms of B with b4=0 on the same payload. Apply R once and evaluate
the two with b4=1. This uses all coherent contributions; intermediate
sectors are not measured or sampled. There is now one loop over the four sectors, with four source-sector
generations instead of eight in the previous tiled evaluator.

Both W and J live on half the payload coordinates. Their exact
common denominator exponents are at most 16 and 22. The collective
pre-seam squared norm is 512, hence the panel norm bounds are
sqrt(512) and 2*sqrt(512), including partial panel sums. After
scaling by their denominators, each panel fits in a signed 32-bit
integer array. The exact integers are storage, not a precision
truncation. Two half-length int32 panels use just the same number of
bytes as one half-length float64 panel.

The single numeric arena therefore remains 917,504 bytes
(**896 KiB**): 128 KiB of packed sparse source, one 512 KiB float64
work vector, and two 128 KiB int32 panels. Source-tile scratch
fits in already unoccupied source capacity. This is the numerical
arena, not process RSS.

## Exactness and measured cost

The tile and tail arithmetic stays exactly dyadic in binary64. The
prefix has denominator exponent 15 before the seam, and the largest
forward exponent on the W branch is 21. In units of one term per
bit-9 pair, A/2 has absolute values summing to at most 256 and
denominator exponent at most 40, B/2 at most 1024 and exponent 42,
and the cross dot at most 1024 and exponent 41. Thus each
accumulator and the intermediate A/2 minus the cross dot fit in
exact binary64. The final addition has a representable exact
result by the norm of the genuine measured state: its magnitude
is at most 256 and its exponent at most 42.

The exact full physical bias is
**42647995605099/281474976710656**. A separate integer implementation
of the scalar identity and the original-frame full integer Walsh
simulation give the same value. The checker also validates 48
small direct quadratic-form comparisons and the real local gate
identities.

Three interleaved process medians in ms on one Xeon Platinum
8573C core, Node 24.22.3. Setup, source construction, both
panels, and the final dots are included.

| Repeat | Direct scalar | Previous tiled replay | Dense prefix |
|---|---:|---:|---:|
| 1 | 22.360 | 24.820 | 10.121 |
| 2 | 22.400 | 24.305 | 13.514 |
| 3 | 21.936 | 25.379 | 14.195 |

This is about 8–14 percent faster than the previous low-memory
solver on these runs, not uniformly a ten-percent gain. It
remains about 1.5–2.2 times slower than the dense control.
There is no new complexity-class, other-fixture, or memory-byte
lower-bound claim.

~~~sh
python -B verify_factor_direct_guard_scalar.py --full-reference
node verify_factor_direct_guard_scalar.js --benchmark
~~~
