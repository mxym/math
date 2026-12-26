# The thirty possible Fano color triples at a zero-cap 123 field

**Author: Zhang, Yongxian.** This is a necessary finite list, not a construction. Work on the rank-38 fourth, no-125 face (so there are no genuine 018 or 026 fields). Let Y be a genuine native 123 with independent positive shore. Assume its unique negative edge has no positive cap (J_Y=0). Select any three distinct actual Fano directions paying Y, oriented so that Y.F=7.

## Readout

On each Fano label the two shores by x,y=1,...,7 with adjacency parity(x & y)=1. Its positive shore has Y values +1 on A and zero elsewhere; its negative shore has Y values -1 on B and zero elsewhere. Payment makes opposite signs on an intersection impossible: Y-F is a genuine signed-unit field. Encode the least pair of bit masks under (x,y) -> (Mx,M^{-T}y), M in GL(3,2), by 128*A+B; the bit at label x is x-1. The independent readout is compatible with the standard 3-bit Fano basis. The verifier prints the full 30 unordered triples: each entry is one of 463, 471, 911, 919, 926, 1485, 1494. They are necessary joint possibilities, not assertions about realization. In particular, if a source is 463 neither other source has just two common positives; the only triples with two sources meeting two positives are (471,471,1485) and (471,471,1494).

## Complete finite argument

Use the named 23-vertex core and its 30-vertex single-Fano extension of the published three-payment theorem `776f4ee31754442191967cbeacd9df514bd31d9b`, with its stronger original absence assumptions. The parent six-root classification is `9330df45c929fa6d3f2f08832feebbab8129146c`. The two negative endpoints have distinct three-positive neighbor sets. For J_Y=0 these are disjoint, so the program normalizes them to 012 and 345. All fifteen other negatives have two positive neighbors. The generator enforces the exact two common neighbors for every two positive roots, and the positive root degrees, keeping one root permutation representative per class, producing all 14 root charts. The cited single-source test supplies the core's incidence sets, chosen cap, dark labels and all compatible Fano binary incidences. We record the full label mask when the single-source graph fits instead of accepting the first mask; positive labels of two or three marked points up to GL are 1,2 or 1,2,3 / 1,2,4. Every equal independent/dependent label tuple can be carried to that normalization, in the named order.

The existing necessary pair relation is sufficient as a relaxation for this result: two distinct paid Fanos are in the +2 light or +4 zero-blind-heavy class, the common positive and negative support and the blind sets obey their existing overlap rules; light pairs' common negative belongs to Y's negative shore (else a real 018). All triples in the union pair graph are enumerated; we take the entire Cartesian product of their independently allowed single-source color masks. This can only add spurious triples, not reject a real one. No higher graph-extension or numerical solver is required. Python explicitly performs all 168 basis changes with the inverse transpose on the second shore.

For reproducibility the verifier applies the following given integer functional to the 30 triples, **without using it in generation**:
```
463   14363726088       471   18818700708       911   25082088504
919   29001197880       926   21555101496      1485   25976254236
1494  26450817384
```
Its least sum is **57,473,929,080**, attained by the allowed triple (463,926,926). Thus an independently established upper allowance of 46,824,560,424 under additional hypotheses is incompatible with these three actual objects. This document does not derive that allowance and does not assume it as a constraint in enumeration.

Run `python3 verify.py` with Node.js and Python's standard library.