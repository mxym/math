# Sparse supports force many 018 axes at the first rank-38 entrance

Zhang, Yongxian

Assume rank 38 with genuine 018 and no genuine 026. Let N count distinct **unoriented genuine 018 axes**. Count families in the usual twelve-family palette; 018 and 337 are already compulsory here. Three uniform nonexistence intervals are:

| If the support has at most | Then |
| --- | ---: |
| 6 genuinely present families | **N ≥ 457** |
| 7 genuinely present families | **N ≥ 250** |
| 8 genuinely present families | **N ≥ 38** |

Among the twelve formal six-family supports surviving the previous [census](https://github.com/mxym/math/commit/7d75e8efa0f4230c4bf2468ea73c10e32661f4d2), every support **other than {018,020,125,127,226,337}** in fact needs **N ≥ 1,360**. The unexcluded part of that exceptional support still needs N ≥ 457. For seven families and N ≤ 456, only two formal assignments survive this filter: both contain 018,020,125,127,226,337, with either 016 or 121 as their seventh family. These are necessary populations for hypothetical graphs, not existence statements, sharpness claims or new unconditional removals of marker supports.

### Uniform prices

Each row below **only assumes absence of the families listed**, not the presence of any other noncompulsory family. For example, with no 125 and no 226 the bound N ≥ 1,360 holds even if 016 or 024 are present. No bound uses an upper cutoff on N.

| Absent genuine families | Required N |
| --- | ---: |
| 016 | 46 |
| 024, 230 | 38 |
| 125 | 646 |
| 226 | 867 |
| 016, 121 | 457 |
| 024, 121, 230 | 258 |
| 024, 226 | 1,620 |
| 125, 226 | 1,360 |
| 016, 020, 024, 121, 228 | 1,477 |
| 016, 020, 121, 125, 228 | 1,622 |
| 016, 020, 121, 226, 228 | 1,627 |
| 226, 121, 230 | 1,426 |

This combines two previously certified baseline results: [the first-entry marker-channel bounds](../2026-12-29-no026-marker-channels/README.md) and [the no-127 inventory](../2026-12-29-first-entrance-no127-inventory/README.md). The former gives, among other rows, no020 ⇒ N≥681 and neither 016 nor 024 ⇒ N≥250; the latter gives no127 ⇒ N≥2,561. The hypotheses make the 018,337,020,125,127,226 families compulsory through N=456. In that range at least one of 016 and 121 must also occur. Through N=249, absence of 016 forces both 024 and 121; if 016 is present, joint absence of 024,121,230 is impossible. Through N=37, 016 and 121 are both forced, in addition to at least one of 024 and 230. These arguments give the three rank-wide thresholds independently of any floating optimization. The twelve formal six-support vectors and the two exceptional seven-support vectors are checked directly by enumerating all 512 masks.

### Verification

Every displayed price is an exact signed identity on the original 221 rational coordinates. The certificate permits augmented zero equalities only for explicitly absent markers, as in the [support census](../2026-12-29-no026-marker-support/README.md). It uses neither of the two conditional 028 Mantel rows, no five-marker cutoff, and no assumption about genuine 123. Each individual price covers all J=0..42 and D=0..148 or, when 016 is absent and D=0, a conservative D=0..12. The final target is the actual N, not an augmented inventory.

Run `python3 -IB verify.py` in this directory within the repository checkout, or pass the same five immutable source paths used in the previous marker census. No optimization software or network is necessary. Running `python3 -IB supports.py` separately reproduces just the Boolean thresholds.
