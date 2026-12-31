# Complementary double-negative diagrams in the other five six-positive populations

Zhang, Yongxian

**Upstream convention.** Use the [Hoffman-safe verification](../2026-12-31-twelve-six-seven-222-safe/) for the twelve-odd six-positive source domain. It admits all charge-two norm-22 fields and gives the same 80 retained populations and pair masks.

Assume the rank-38 L+226 palette, a square carrying four genuine single-cap 226 mothers, and exactly twelve odd sites of which six are positive. The earlier complementary-diagram generator labels four corners and all 22 double-negative sites (I). It does not assume that a necessary diagram extends to the graph. Here are complete populations for the five listed parent indices. Each starts with 23/13/3 candidates at k=e(I)=4/5/6, respectively.

| Parent | Surviving k=4 | k=5 | k=6 | Integer prices | Priced columns |
|---|---:|---:|---:|---:|---:|
| 2555 | 6 | 7 | 3 | 23 | 194962 |
| 2677 | 5 | 7 | 3 | 23 | 187905 |
| 2687 | 5 | 7 | 3 | 23 | 188129 |
| 2938 | 3 | 6 | 3 | 24 | 164526 |
| 2951 | 6 | 7 | 3 | 23 | 188577 |

The 116 integer prices test exactly the exterior neighborhood columns and complete class ceilings defined in the preceding complementary exterior proof: at every column compare the positive part of the price against its literal class cap, with all arithmetic in Python integers. Five other exclusions were previously obtained by a negative integral square of the station/mother/U Gram; the checker reconstructs those separately and asserts disjoint counts. The input price file contains no surviving-board decisions. A total of 195 diagrams reduce to 74, not to zero. These are the inputs for the actual overlapping 42-site search.

With the four specified upstream source bundles plus the preceding exterior-column packet:
```sh
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py ../2026-12-31-twelve-six-poles ../2026-12-31-ten-four-rootcharts-v1 ../2026-12-31-twelve-six-opposite-frozen ../2026-12-31-twelve-six-I-dual-spectrum ../2026-12-31-twelve-six-I-dual-outer
```
An optional final argument supplies the SHA-checked pole output `second-rows.jsonl`; no optimizer is used.
