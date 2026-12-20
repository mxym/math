# The rank-38 double-H 18+18 triangle wing is impossible

Zhang, Yongxian · 2026-12-20

Let H be the unique three-current 18-site cubic wing in the [preceding exact inventory](../2026-12-20-rank38-wing18/README.md) (canonical index (0,4,2,477)). No triangle in a hypothetical SRG(99,14,1,2) of Seidel rank 38 over F₇ can have cubic wing the disjoint union H ⊔ H. This imposes no automorphism condition and does not require a Fano field.

The 39-point old core has rank 29 and square discriminant. Both copies necessarily export three independent modes to the 60 remote vertices. If the two exported spaces intersect in dimension h, there are 6−h hyperbolic pairs. Rank 38 requires h≥2. The [preceding three-mode enumeration](../2026-12-20-rank38-double-h/README.md) rejects h=3. For h=2 the four hyperbolic pairs leave exactly one nonsingular line of square norm class. The companion derivation explains how to test this residual square line on the full ten-neighbor link of an old wing vertex.

The 6,549,984 signed two-mode charts reduce by scalar integer moment obstructions to 1,826,716, and by true local relabelings to **76,829** canonical representatives. A deterministic integer-price search produced a strict, directly verified separating inequality for **59,642** representatives. All **17,187** others have a designated old vertex at which the exact matching-and-Gram search exhausts the entire link with no feasible completion. Thus **no representatives remain**. A node limit, an unfinished prefix, or a surviving LP was never treated as a contradiction. The prescribed root is a witness of computational emptiness (not a claim that that site is special in any graph); rerunning its exact search verifies it. The two disjoint parts of the count correspond to the order of the published canonical price generator.

## Reproduction

Use GNU-compatible C++17, Python 3 and NumPy, in a writable copy of this directory. First regenerate the earlier 18-site wing catalogue (its `inventory.tsv` hash is 61cc7dace5d4702fbc5ac957bc53e4dc25ffcc0e2b9b6d2cccc5cfb17cf423ca). Run `sh replay.sh /absolute/path/to/the/18-site/inventory`. The short `link-roots.txt` contains one base-36 site per canonical integer-price fallback, read in numerical ID order. `root_codes.py unpack` reconstructs the full five-column (ID,plane,U,V,certified-site) table; `replay_certificates.py` exhausts the indicated roots independently of any node budgets used to find them. `census.py` verifies the disjoint sum for every left plane.

Expected SHA-256 values:
* canonical `orbits.txt`: ff511a32816b279d2dfb8844d5a5d65eef4bab8b9c5c6411efa1f7225ce4e8c4
* `prices.txt`: 19a28c69cd5012daa338927b30adf30c4843ee195932bd46f186aee10fd22375
* short root hints: 1c8304f969f8f782f7649b1b11ff46f54e6a2a99879fa3e81d3b0de585c1352e
* five-column root table: e2a889ebd6e71861425c3be62326a75675f126852826ca70dbb3a472db91f95b

The single-example independent reference path gave 385,912 visited nodes and no leaves; the incremental Gram step agreed with fresh nullspace elimination on 65,860 test states, the full-link solver passed 40 planted-positive and 20 deliberately impossible tests, and a second fixed-root execution of the first 512 required certificates again obtained emptiness. These tests supplement the complete certificate coverage, rather than replacing it.

**Completed fixed-root replay.** The independent replay route using the stored root certificates has now revisited all 17,187 exact link searches at their specified vertices: 2,581,191,568 total search nodes, no survivor and no cutoff. All 59,642 strict price rejections are also accounted for in the [full replay receipt](fixed-root-replay.log). The first production run selected roots dynamically; the completed fixed-root run uses the published hints.

Scope: this excludes one entire ordinary high-nullity wing shape and all of its possible boundary identifications. It does not exclude every 18+18 wing, other partners of H, other triangle-wing shapes, rank 38 as a whole, or the Conway graph. The separate mixed-partner determinant tests are necessary conditions and must not be added as if they excluded all of their rows.
