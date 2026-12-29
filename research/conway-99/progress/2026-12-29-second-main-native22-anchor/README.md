# An original-native Hoffman anchor on the only four-family support without 018

Zhang, Yongxian.

Assume rank 38, 026 present, 018 absent, and at most four of the twelve monitored families. The [four-family classification](../2026-12-29-second-main-unique-four-family/README.md) forces precisely 026,337,125,230. Then **the graph must contain an actual 22-vertex Hoffman coclique of original-native residue**. In fact there are between 1 and 11 such cocliques. There are 414–879 actual 22-cocliques in all residues combined. The original-native count is C222; the total is G222; neither is an extension mean.

|True population|Necessary inclusive interval|
|---|---:|
|026 (unoriented)|63,280–67,678|
|337|25,057–31,115|
|125|18,025–19,933|
|230|45,240–52,328|

We do not assert that any point of the joint relaxation is realized. In particular, a native 22-set now may be chosen as a witness without being assumed in advance. These conditions concern only this remaining four-family case, not all graphs without 018.

**Physical input.** The absence equalities and actual unit-count definitions are exactly as in the linked classification; they are independent of the terminal numerical objectives. Also 024 and 020 are absent. Absolute Fano products 1 and 2 both require a 024; 4 requires a 020; distinct physical Fanos cannot be orthogonal even across different initially chosen extensions, by [the discriminant and 24-site proof](../2026-12-24-no-orthogonal-fano/README.md). Hence F≤1. Forcing the missing *raw* 127 to vanish is legitimate here because both genuine 018 and 226 are absent (see the linked proof). All counts shown are unconditional within this four-family hypothesis: we have not preselected a value of F or C222.

**Verification.** Each of 12 literal 221-coordinate identities bounds a signed count below, with nonnegative inequality coefficients. Take the integer ceiling only after rational addition, and reverse sign for upper bounds. Run `python3 -IB verify.py` from a complete checkout. Alternatively pass `atlas.zip base.py stock.py replay.tar.gz flags.py /path/to/second-four/verify.py` in that order. The original four-family dependency replays first. No optimizer or new graph census is required.
