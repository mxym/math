# Eight-split residue reuse: original-221 bounds on the ordinary-axis face

Zhang, Yongxian

In rank 38, assume there is a true 018 and there are no genuine 020, 024, 026 or 226 fields. There are at least **28** unoriented ordinary 016 axes, **666** true 121 fields, and **24,675** genuine 230 fields. The three objectives have separate certificates and do not assert a common extremizer. The old upper bound of 90 ordinary axes continues to apply. Raw 026 and true 121 are allowed.

Start with the previous [signed-lift original-221 cone](../2026-12-31-ordinary-signed-lift-prices/README.md) and strengthen its finite ordinary-root catalogue by the [eight-split non-repetition theorem](../2026-12-31-ordinary-sparse-eight-reuse/README.md). For a root with eight real splits the projective residue blocks all have at most three elements and at most one has three. A zero block is treated separately as in the predecessor. In fact that block cannot have size four at eight splits: it is orthogonal to everything and any additional vertex would make five mutually orthogonal elements. Only actual fields supply these blocks; no graph existence is inferred from an allowed population.

The three exact rounded linear objectives are g ≥665, oriented G016 ≥55, and G230 ≥24,675. Oriented axes occur in opposite pairs. Every genuine 121 has a unique positive edge and its reflection in that edge is another, distinct genuine 121 (the centered direction has square 12). Thus both odd lower bounds round up one further unit.

Replay from the repository with `python3 -IB verify.py` (same optional six explicit arguments as the predecessor). Its 125, 99 and 126 multipliers are evaluated over the freshly rebuilt original basis. No optimizer or external numerical library is used by the checker.
