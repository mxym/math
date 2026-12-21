# Physical cost-21 pressure on the two remaining 020 supports at rank 38

Zhang, Yongxian · December 2026

For a hypothetical SRG(99,14,1,2) at Seidel rank 38 over F7, assume the graph-wide selected support is **contained in** either of the following four-type sets. Then its actual positive-charge cost-21 (121) count satisfies:

| Global support (337 included) | Exact lower bound | Integer consequence |
| --- | --- | ---: |
| 020,121,125,337 | 119735543248682160212/12148850127752981 | ≥9856 |
| 020,024,121,337 | 569714857023916604/56682255921661 | ≥10052 |

The new [four-cycle/wing physical cap of 9702](https://github.com/mxym/math/commit/c0a14985) applies to the **first** row (in particular there is no neutral 024). Thus that whole-graph four-type support is impossible at rank 38. The first-row contradiction **does not by itself exclude the second row**, which allows 024. Both bounds are independent of the distribution or absence of negative triangles. They are graph-wide and do not assign those counts to each maximal extension.

The objective is 344 U121 in the already-published 138-dimensional averaged rank-38 transfer chart; the normalization is its fixed convention, not an extra averaging of a lower bound. The 76 and 78 positive multipliers respectively use only ordinary nonnegative rows and the negations of the individual globally absent selected coordinates. No special 040, restricted Fano or numerical near-infeasibility is used. Run `python3 verify.py` beside `duals.json.gz` to check every exact rational identity and the conditional 9702 comparison. The physical upper bound is imported as the separate cited theorem.

## Replay archive

Files: README.md, verify.py, duals.json.gz. Deterministic gzip-compressed tar. SHA256 and length: 7c64fb9e3c87e75be243a697f47d62ad56a7fc49d2fcfa6249135a0ed738ad66 18863.

