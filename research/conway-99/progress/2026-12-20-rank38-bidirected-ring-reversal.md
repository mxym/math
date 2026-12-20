# A nonsaturated doubly aligned triangle shell that cannot occur at rank 38

Zhang, Yongxian.

**Scope.** A hypothetical rank-38 SRG(99,14,1,2) cannot have the single near-shell type specified below. This is a complete exclusion for its marked transfer, allowing all assignments on the exterior and no symmetry of the full graph. It does not exclude the other twelve endpoint orbits of the bidirected six-cycle table, other connected tables, or global rank 38. The very different far-rank statement for all thirteen should not be confused with this exclusion.

**The 39 old sites.** Three triangle vertices 0,1,2 see the 12-point shores P=3..14, Q=15..26, R=27..38. Within a shore write (i,s) as 2i+s, i mod 6 and s=0,1; mates have opposite s at the same i. Transverse transfers P→Q and Q→R are identity. The transfer R→P is π(i,s)=(i+(−1)^s,1−s), explicitly `[3,10,5,0,7,2,9,4,11,6,1,8]`. Thus every directed arc of the axis cycle returns to its sender on the subsequent transfer; this names only one endpoint orbit. The shell has no transversal triangles and is connected. Its mod-7 Gram principal rank is 36, with discriminant 5 (normalized Gram 3I−A+4J). The global rank-38 Gram has square discriminant, leaving the binary form diag(1,3) on the complement.

At least one Q station has two far neighbours with linearly independent projections to this plane: this is the [two-word extension at a triangle](https://github.com/mxym/math/commit/f547b5094190699a4c3c3c8bac869e66de8f6a0e), since 39 old **actual** columns have rank 36 (the three root-star relations give the matching upper bound). The simultaneous changes on all three shores (i,s)→(i+1,s) and (i,s)→(−i,1−s) preserve the *specified shell* and act transitively on the twelve Q stations. They can be used to label a qualifying station as 15. They are not asserted to extend to an ambient graph automorphism. No later cap/endpoint symmetry is used.

**What is enumerated.** Each of the 60 exterior points touches exactly two nonmate sites on each shore. Its six old neighbours are its contact word; distinct exterior points cannot share all six. For the fixed station s=15 its ten exterior neighbours use each of the ten permissible same-shore partners once. Its two transverse old neighbours 3 and 27 are not adjacent. Each is therefore the third vertex's old contact for exactly one of these ten words, and these two distinct exterior caps have no edge to one another or to any other exterior neighbour of s. The remaining eight words must induce four independent edges. This follows from N(s) inducing seven disjoint edges: root and shore mate are already paired.

The Python stage lists every physically possible six-word at the chosen station, testing the prescribed common-neighbour upper bounds and the one-word Schur PSD conditions in both real eigenspace Grams 27I−9A+J and 44I+11A−2J. The two cap banks have 1,199 labelled words each. The JS stage selects each cap in the first bank and **every** cap in the other. For every fixed pair it allows every simultaneous orbit of their two residuals under the isometry group of the complementary plane; each third candidate is then expanded at all allowed residual coordinates. Pair compatibility tests the correct physical degree/common-neighbour budget, a necessary real 2-by-2 PSD bound (integral outward rounding can only retain extra choices), and the modulo-7 off-diagonal being the required nonedge or edge. The exhaustive recursion chooses one word per remaining partner, with the four required matches and exact old station quotas, rejecting the terminal selection if the ten residuals fail to span the plane. The code does not assert that the last test was needed on any particular branch.

|Cap pairs|No viable pair/chart|Fewer than eight remaining slots or a missing quota|Full remaining-star unfeasible|Surviving/aborted|
|--:|--:|--:|--:|--:|
|1,437,601|997,732|134|439,735|0 / 0|

The 1,199-row receipt records `[primary_index, original_word_id, residual_norm, first_gate, second_gate, recursion_gate]`. Each row sums to 1,199 and every primary index 0..1198 is present exactly once. No time/node cutoff counts as a rejection. This is a nonexistence certificate for the stated 39-site shell under the global rank hypothesis, not a proposed adjacency graph.

**Replay.** Python ≥3.9, NumPy and Node.js. Put the bank Python script, star JS script and receipt JSON together. In a writable temporary location run:
```
OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-bidirected-ring-reversal-bank.py > ring-bank.json
node 2026-12-20-rank38-bidirected-ring-reversal-star.js 0 1199 1 < ring-bank.json > ring.log
python3 2026-12-20-rank38-bidirected-ring-reversal-check.py ring.log
```
The Node pass accepts disjoint half-open shards in place of [0,1199); pass all shard logs together to the checker. The final argument 1 requests full coverage even if a completion were found; an unexpected survivor is not silently counted as rejected. Elapsed seconds are not part of the receipt.
