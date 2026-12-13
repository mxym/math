# Four-pair boundary: the nine-mark test at contact threshold 22

**Scope.** This is the local finite input to Section 1 of the companion arithmetic proof (binary-a21-four-pair-cap76-short-20261213.zip, SHA-256 f4a3131da4671bc18e41e89b5b9dc2d514310c51addbdb1f21ce8f222cd11cf5). That proof's two most recent prerequisites are at 552d3c6ecdeea26eacda5a246d8b43137ed912ec. This test uses four deleted pairs and does not require that an arbitrarily thinned set still have size 36.

## 1. Input and claim

Take an even binary code of length 21, size 44 and minimum distance at least ten, with exactly four unordered distance-20 pairs. Delete the eight endpoints to leave $Z$. H-pairs, marks and contacts refer to distances 18, 14 and 12 respectively, in $Z$. Fix an H-pair with exactly nine marks between its two endpoints. The eleven rows are the anchor. An exterior row is one of the other 25 rows of $Z$.

For **any retained subset** of the exterior rows, take a largest subset with no contacts to the anchor or each other, called the clean set. Break ties by the least increasing list of eighteen-bit heads after the normalization in Section 2. We exclude the following conditions together:

* the clean size $s$ is between three and six;
* there are at least $28-2s$ mutually contact-free further retained rows, each with exactly one contact to the union of anchor and clean set.

This is a necessary-pattern search, not a test of maximality in the entire ambient space. The threshold 22 gives $2\cdot25-22=28$. The companion proof explains why deletions can supply this pattern even when the original contact count is greater than 22.

## 2. The 303 charts

This is the pointed test of Four108 Section 3.4 and Four92 Section 3, with their original generators. Here is the coverage argument. Write sign rows with zero positive. The H-pair has signed half-sum $g$ supported on its three agreement slots. By the binary triangle bound (sum of distances at most 42) each mark has distances 14 and 10 to the pair, hence is opposite to $g$ on the triple. With $r$ the sum of the nine marks plus $9g$, one has
$$
 \|r\|^2=18-8\sum_{i<j}(d_{ij}-10)/2
$$
for distances among marks. On the eighteen remaining slots the entries are odd. Thus those entries are all signs, all mutual distances are ten, and the anchor is contact-free. Add the auxiliary sign row $-g-r$ for chart generation only. On the eighteen slots the nine head sign rows have norm squared 18 and pair products $-2$, so the auxiliary head has product $-2$ with each, and all ten heads sum to zero. Translate the auxiliary to binary zero; this is an even translation since it is at distance ten from each mark. Place the agreement triple last. The marks have tail 000, the H-pair tail 111 with complementary heads.

Each of the eighteen head columns gives a block of four zeros among the nine actual marks. Each mark occurs in eight blocks, each pair in three (both have weight ten and distance ten). For a fixed block, the intersections $d$ with the other seventeen have sum 28 and sum of $\binom d2$ equal to 12. Therefore the sum of $(d-1)(d-2)/2$ is one. No two blocks coincide; each has exactly one partner intersecting in zero or three. In design.cpp relabel one such pair to masks 15 and 240 or 15 and 23. Branch on the first remaining block covering a required pair of marks. Meet all 36 multiplicities three, never let a block acquire two partners, and remove a candidate design only under an actual relabelling fixing the initial unordered pair. The masks of the 126 possible blocks fit in 128 bits.

A head of the H-pair has distance seven or eleven to each actual mark head, hence sign product $4$ or $-4$. Its product with the auxiliary head is the negative sum of nine such numbers, of absolute value at most eighteen, hence $\pm4$ or $\pm12$. By swapping the two endpoints the head weight may be taken as three or seven. In pointed.cpp try all such heads with the required distances. Canonicalize by permuting the two groups of rows of distances seven and eleven separately and sorting the eighteen columns. This uses only row and column permutations. The generated nine.txt has 303 lines. In nine22.cpp with argument 9, the nine actual marks occupy X[0..8] and the endpoints X[9..10]; the zero auxiliary X[11] is **not tested as an anchor**.

## 3. Clean and one-contact search

The master pool A is every even 21-bit word at distances at least ten but not twenty from the anchors. Distances to the two endpoints must be ten or twelve: all nine marks have already been specified, and distances at least sixteen there violate the triangle bound. The initial lists in Z in the implementation are the zero-contact part of A ordered by head and then tail, followed by its one-contact part. Pairwise clean compatibility means distance at least ten but neither twelve nor twenty.

Any two actual codewords have distinct heads, since with equal heads their distance is at most three. For a clean word the sum of the distances to the H-pair is twenty, so its tail has exactly two ones. Permute the three tail slots to give the first clean choice mask 3 and the first different one, if present, mask 5. This fixes the anchors and the head order, including lexicographic tie-breaking; no head order is inferred from a changed tail. The routine clean tries zero-contact choices in increasing order, with these tail restrictions.

After picking clean member $c$, update the zero-contact pool by intersecting with the clean neighbours of $c$. For the one-contact pool likewise intersect, and also admit old zero-contact words meeting $c$ at distance twelve whose head is larger than that of $c$. This update uses the full old pool before imposing the recursion's lower index for the next choice. The strict head comparison is valid: a final single-touch word hitting $c$ could replace it and would contradict lexicographic minimality if earlier. Of any mutually clean selection of single-touch words, at most $s$ can hit clean members, since two hitting the same member replace that member by two clean choices, contradicting maximal size. Hence at least $28-3s$ have their single contact to the anchor. The count t+cnt must therefore reach the goal, as must the whole one-contact pool.

At each size $3\le s\le6$ passing these counts, the routine clique asks for $28-2s$ pairwise clean one-contact words. With $b$ more needed in a pool of size $m$, greedily remove $b-1$ independent sets from a copy. Every desired clique must use a vertex left over. Branch on its first such vertex, removing earlier tried vertices and intersecting the original available pool with its neighbours. The early exit in color counts the savings over the trivial $m$ bound: each extra member of one independent set saves one; reaching $m-b+1$ savings rules out $b$. The bitsets have 32 words of 64 bits each; the program checks the size on each chart.

## 4. Original deleted pairs and completion

For either endpoint of any deleted pair, distances to the anchor can only be ten or twelve, by the triangle bound. Both endpoints are thus in A. To generate the second from the first, complement all but one bit. At distance $d$ of the first endpoint to a fixed row the second distance is $20-d+2b$, where $b$ indicates disagreement in that preserved slot. Thus this slot must be a disagreement with every fixed row at distance twelve. Intersect those disagreement masks and try every retained bit; keep the ordering with smaller endpoint first. For a further word it suffices to check distances at least ten to both endpoints: their sum is at most 22, so each is at most twelve. This also justifies the cross test on two pairs.

At a single-touch clique leaf intersect pair compatibility over all chosen exterior rows. Choose four compatible pairs by descending list index. All selected rows remain part of the original 36-row set. The $s+(28-2s)=28-s$ selected exterior rows leave precisely $25-(28-s)=s-3$ further exterior rows to recover. If reached, the routine pairs would filter **the entire original A**, not just the retained, zero-contact or one-contact pools, for compatibility with the pairs and the selected words. Thus any row discarded in the companion's deletion argument can be restored, whatever its contact count. The routine finish branches on the last index to choose $s-3$ mutually compatible words at distances at least ten but not twenty. No contact limit is imposed on the restored rows.

## 5. Terminals and coverage

The combined terminal counters, summing disjoint batches and taking a maximum for peak, are:

~~~
charts 303 clean 303 31193 1398645 26205046 211614810 802432319 1695132259 calls 3306686340 leaves 0 survive 0 quartets 0 peak 0 completions 0 hits 0
~~~

No complete pattern survives.

Each data line of BATCHES.tsv records a one-based inclusive input interval, the exact input, output and source SHA-256, process evidence and selected counters (including clique calls and leaves). The 31 receipts in receipts/ are original stdout, not transcriptions of the progress on stderr. In run9.sh, with shell error checking enabled, each batch uses an input file of the verified line count and a direct invocation of the binary writing trial output; only after exit 0 is that file renamed to the receipt. Promotion, not an intermediate progress line or incomplete temporary file, is the process status evidenced here. The ledger hashes the corresponding slices of the complete chart file; these were compared byte-for-byte with the batch inputs before checkpointing or packaging. The author runs resumed at charts 71, 101 and 251. For 1–250 the original receipts, complete chart file and sources were archived before a cloud workspace reset and checked by SHA-256 on restoration. Those individual input slices had been checked against the complete file but the duplicate slices did not survive the reset. There was no retained receipt beyond 250 at recovery. Only 251–303 were run from the restored input. No partial range is counted.

## 6. Replay

Use a fresh directory with GNU C++20, Python 3.10+, sha256sum and cmp. Run **sh replay.sh** for chart generation, ledger verification and all 31 computations. **sh replay.sh audit** regenerates the charts, verifies the input slices, ledger, receipts and totals but does not repeat the long clique searches. **sh replay.sh range 1** runs the audit and one ten-chart batch; substitute 11, 21, ..., 301 for the other starts (301 has three charts). **sh replay.sh ranges 1 51 161 301** tests four separated batches with a single build. The vector-width preference on the compiler line is for x86-64 and may be removed on another target. A complete replay compares every new stdout byte-for-byte to the matching original receipt. Assertions must stay enabled.

Together with the companion arithmetic and its fixed prerequisites this yields **$K\le76$ if exactly four distance-20 pairs occur**, not their exclusion and not an unconditional improvement of $42\le A_2(21,10)\le44$.
