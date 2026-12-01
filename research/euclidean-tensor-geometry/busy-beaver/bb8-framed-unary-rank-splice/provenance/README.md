# The clean return is impossible; the mandatory outer mark can be used

**Scope.** These are native interface results for the [specific guarded eight-state table](../terminal/machine.txt), not a claim about all eight-state machines. On its actual blank A start this table halts after 48 steps. Right-hand ticket search alone cannot turn the published *clean-band* warm lemma into a loop. Here is an unbounded obstruction and a different usable interface, with no claim that the latter is already recurrent.

## 1. Source of an executed C1

Start at a normal leftmost E0 with a right operand followed by at least two zeros, as in the output of a full clearing. The remainder after these zeros may be **any stream**.

Every later C1 has just been reached by A0: trace backward over the preceding consecutive A1 steps to the origin of this sweep. It cannot have been **B0**. Indeed, B0 must have been entered by F0, and that F0 must have been entered by E0 from its right: the other possible predecessor F1 would have written 1 at the position at which B0 needs 0. At that earlier E0, its left neighbor is 0, and its right stream must start `1^u 01`, where u≥0 is the length of the subsequent A1 sweep. These are the original data cells: E0,F0,B0 did not write them.

E can have arrived by a left sweep of E1 after D0. D0 writes zero before moving left, so in this situation exactly u E1 actions separate it from the putative E0. If u>0, **both neighbors** of the scanned D0 cell had to be 1. But every incoming D transition (C0, D1 or G0) wrote 0 at one of those two neighbors. If u=0, the neighbor on the right still has to be 1, so D0 can only have been entered by C0 on its left. That C0 itself was entered by A0, which wrote 1 at the cell required to be the earlier E0's zero left neighbor. Again impossible. The initial E0, before there is a D0 predecessor, starts with a double or longer separator and therefore does not have the offending right prefix.

It follows that the A sweep before C1 originated on **H1**. The preceding G1 wrote a zero behind that sweep. To the left of this newly written zero at least one 1 remains: if G was entered by C1, C1 wrote it; if by B1, then although B1 wrote 0, its predecessor F0 wrote a 1 one more cell to the left. No step of the ensuing rightward A sweep touched it.

**Consequence.** There can never be an executed C1 for which everything strictly left of the head is just a single uninterrupted 1-run followed by zeros to infinity. This is independent of header length, step count, suffix and numerical rank. It excludes a return to the original clean contiguous C entry. Allowing A to start partway across the right operand of the earlier clean A splice does not evade it. Its eventual C1 before erasure must have an H1 origin; G from B1 would leave a zero where the positive left operand is required. G from C1 requires the very earlier clean C1 entry just ruled out. These facts concern return from the cleared E state; they do not invalidate an initial assigned clean A or C input.

## 2. The minimally marked return still gives a full diagonal

On the B1 provenance, the forced left residue is locally a single 1 followed by two zeros (physical left-to-right). That 1 need not be erased. For every b≥j≥1 and any right stream T, start instead with

```text
0∞ 1 00 1^(2b−1) [C>] 1^(2j+2) 0101100 T .
```

Use the exact C/G split and right-to-left eraser of the [splice](../README.md). H1 passes because j≥1. The D eraser removes the right block; E crosses the retained even block of length 2b. At the end E scans 0 with nearest-first left `01` then blanks and right, *after* its scanned zero, `1^(2b) 0^(2j+4) 11 00 T`.

The residual correction is a four-cell identity. Put that E head at 0, so the lone old 1 is at −2 and cell −1 is zero. E0,F0,B0 lead in three ticks to A at +1, with −2,−1,0 all 1. From the *clean companion* E head at −1 with −2 blank and cell 0 prefilled with 1, E0,F0,B0,A1 give **the identical state, head and entire tape** in four ticks, with arbitrary untouched data beyond these cells. The companion is exactly a rank-j input with odd first run 2b+1. The overlap takes place before the long part of the usual START sweep.

The proved positive-digit clearing now applies, for arbitrary T, and evaluates **Uⱼ(b)**. If T is the last isolated 1 followed by blanks, the same table really halts with **2Uⱼ(b)+7** ones by the [terminal certificate](../terminal/README.md). The test b=j=1 replays the entire computation, ending with 403 ones. Unlike the clean-band target, this new target has the actual 100 left fringe of a B1,G1,H1-origin right scan. Compatibility with that necessary local history is **not** sufficient to show that the complete marked band is reached on any given orbit. The remaining challenge is to regenerate the marked band for another ticket and obtain a true blank initializer.

Run `python3 verify.py`. The checker reads the guarded table rather than a second copy, audits the exact incoming-action lists used in §1, verifies the finite three-vs-four-step identity, and replays the finite terminal test. The unbounded statements use the preceding arguments and the linked clearing proof. Research: **mxym**.
