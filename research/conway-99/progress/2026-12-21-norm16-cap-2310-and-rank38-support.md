# A rank-free cap of 2,310 norm-16 fields and the 120th five-type exclusion

Zhang, Yongxian

Let $N_{016}$ count graph-wide oriented neutral integral $-4$-eigenvectors of squared norm 16. **Unconditionally, $N_{016}\le2310$.** This follows by linking two established, independently checkable results:

1. The [shadow count](2026-12-20-eleven-edge-overlap/README.md#4-two-good-fields-force-three-matched-cubes) gives $3N_8+4N_{6+2}+2N_{4+4}+H_2\le6930$. It explicitly derives the conditional cap 2,310 when the $4+4$ deck is absent. Every term is a nonnegative graph-wide oriented population or shadow count.
2. The rank-free [$4+4$ deck exclusion](2026-12-20-rank-free-44/README.md) removes that deck at every rank, and the preceding [$6+2$ exclusion](2026-12-20-rank-free-62/README.md) leaves only the eight-cycle deck. Consequently $3N_{016}+H_2\le6930$ outright.

The bound counts the same 016 objects as the rank-38 station chart; there is no division by two or by the number of maximal extensions.

**Application to one exactly-five support.** At rank 38, with no 018 or 026, the candidate **016/127/226/230/337** requires $N_{016}\ge278086/95>2927$ by the [exact candidate population floors](2026-12-21-rank38-five-support-no121/README.md#exact-population-floors-for-the-nine-unexcluded-supports). The witness is the entry `16,127,226,230;16` in `floors.json.gz`, replayed by `python3 verify-floors.py`. This means at least 2,928 oriented 016, contradicting the unconditional 2,310 cap.

Combining with the [119/126 checkpoint](2026-12-21-rank38-fano-119/README.md) gives **120/126** exclusions at rank 38, no 018 or 026, and exactly five of the twelve selected types present. The remaining six supports all include 337; their four other members are:
```
016 020 024 127
016 020 125 127
016 024 127 230
016 125 127 230
020 125 127 226
020 024 121 127
```
No support is claimed realized. Larger supports, the other rank-38 branches and existence of the graph are unresolved.
