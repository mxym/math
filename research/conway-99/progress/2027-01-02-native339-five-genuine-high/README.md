# A two-ticket cover for all exceptional five-mate frames

**Zhang, Yongxian.** Assume 7-rank 38, no ordinary 016 and no genuine 026,121,230, and no original Hoffman or genuine original 123. Let Q be the total number of original charge-3 cost-39 fields with a negative double. Let g be the number of genuine original independent-positive 339 fields with a pair of positive sites having no common zero (high fields). These are disjoint stocks. Write E for the number of actual unordered exceptional four-prism, five-mate frames from the [five-mate fork](../2027-01-02-native339-five-matched-fork/README.md). Neither the cover nor its capacities assumes anything about six-mates.

**Two distinct tickets.** Use the signed rim 0,…,5, with broken group 0, and G on even roots, G′ on odd ones; W=G−G′. Let Sᵢ be the station field of the good triangle in group i, Zᵢ=Sᵢ−(−1)ⁱW. Use the two actual negative-double fields X,Y from the five-mate fork: X=G−1−S₂−S₃−S₄, Y=−G+2G′−1−S₁−S₃−S₅. Put

    J=−G′+1+S₁+S₂+S₃+S₄+S₅.

Every frame receives two different actual fields, one from either row:
 
* left: genuine high Z₅, or one of Z₄, J, Z₅ having a negative double;
* right: genuine high Z₁, or one of Z₂, J, Z₁ having a negative double.

The two tickets are always different, even if J has a double. None is X or Y. In particular Q=2 forces both genuine high, and Q=3 forces at least one genuine high.

**Why the rows hold.** The existing full 778-board fork certificate leaves five possible four-prism labels. In the upstream ordering the named positive pair of Z₅ is (2,6) and that of Z₁ is (4,7); neither pair has a named common zero. The only possible external masks of a common zero are respectively 76 or 204 and 152 or 216. Each pair of masks belongs to a rim contact of multiplicity one. Thus its common-zero count is genuinely binary, denoted a,b. For each board the 8×8 Gram of G,G′,S₁,…,S₅,1 has determinant 46961716032. The 25 distinct cost-39 coefficient vectors used, including X,Y,J and the Zᵢ, consequently represent distinct actual fields, not formal expressions identified by a quotient.

The checker regenerates the upstream necessary exterior-column equations and imposes the two binary counts as exact rows. It certifies three implications, with no constraints on any fields not mentioned:

1. a=1 requires a negative double in Z₄,J or Z₅.
2. b=1 requires a negative double in Z₂,J or Z₁.
3. a=b=1 requires a negative double in Z₄,Z₂,Z₅ or Z₁.

When the respective target has its own negative double, use it; when it is genuine and its pair is missing, use the target as a genuine high field. All genuine Zᵢ have independent positives by the fork proof. Otherwise use the first two implications. The two lists overlap only in J, and if both would require J alone then both successes a=b=1 would have four unit alternatives, violating the third implication. This proves the distinct representative assertion. It deals with raw/genuine status in the 339 shell; the high status is never attributed to a bare formal coefficient.

**A scarce common J.** The Gram gives J·X=J·Y=−3, X·Y=11 and

    U=1+X+Y+J=G′−S₃,  U²=28.

U is a genuine original 028 by the raw-028 purity at the stated no-016/no-026/no-121/no-230 fork. In the upstream numbering U(12)=U(13)=−1, the two tips of its triangle S₃. An unordered triple of negative-double fields appearing as X,Y,J recovers U without any orientation; the one dot-11 pair even recovers which field is J. Each possible edge on the negative shore of U recovers its unique triangle by λ=1, then G′=U+S₃ and its unique full reciprocal partner. For clarity, a genuine 028 has fourteen sites on each shore. If e is their common internal edge count, the positive pairs get 182−e common-neighbor tickets. The opposite shore uses at least 84+8e, since a site of internal degree k sees 4+k positives. The 71 zero sites see 140−4e positive incidences, using at least 69−4e more pair tickets by binom(k,2)≥k−1. Hence 5e≤29, or e≤5. Thus any one such triple pays for at most five frames; the cap concerns actual edges, not arbitrary pairs of fourteen roots.

If J is genuine, the two paid fields lie respectively in {Z₄,Z₅} and {Z₂,Z₁}. For a fixed unordered pair of physical hubs, any unordered pair of these receipts pays at most three frames. Indeed the same-side options {Z₄,Z₂} and {Z₅,Z₁} have product 18 and the three-per-pair inverse in the fixed exceptional-pair theorem; the remaining two cross options have product 4 and are the opposite-good pairs in its globally injective inverse. Their product distinguishes the two cases, so their capacities must not be added. No hub can be one of the two receipts.

Consequently if Q=2 then E≤3 binom(g,2). If Q=3 and g=0 then E=0 by the two-ticket conclusion. For Q=3 and g>0 the following stronger bound holds:

    E ≤ max(5+3 binom(g,2), 3 binom(g+1,2), 6 binom(g,2)).

If any frame has J of negative-double type, the three actual doubles have just one dot-11 pair and two dot-(−3) pairs. Every exceptional frame then uses the same hub pair; the remaining double cannot pay a side receipt, since every side field has hub products 18 and 4. Thus at most five J-double frames and at most 3 binom(g,2) other frames occur. If all J are genuine but some frame uses a negative-double side receipt, its hub pair is dot 11 and the third double has products 18 and 4 with the pair. Again only one dot-11 pair is possible. The available side fields, over all these frames, are the g genuine highs and this single remaining double, yielding 3 binom(g+1,2). Finally if neither applies, two different genuine highs pay each frame. For a fixed pair choose one of its members. Its hub products must be 18 and 4, so the three doubles give at most two eligible hub pairs (the two edges across a two-part cut). Each costs at most three frames, so at most 6 binom(g,2) occur. In particular for g=0,1,2 the respective bounds are 0,5,9. A numerical graph, a presumed scatter of hubs, or any missing six-mate shape is not used.

**Reproduction.** Run `OPENBLAS_NUM_THREADS=1 python3 -IB cover.py`. Optionally pass the existing five-matched-fork directory as an argument. The two frozen upstream helper hashes are checked. Fifteen short integer price vectors verify all 25 required cases; all columns, coarsenings, Gram entries and identities are regenerated. Only exact integer arithmetic is used for exclusion; the signed-sum bounds are checked before multiplication and supply a safe int64 range. There is no optimization in the verifier. An independent longer check of just the Q=2,3 corollary is available in development but is not required. The separate census is conditional on B₆=0, unlike the local theorem. It reuses the exact predecessor by hash, adding the indicated E bounds; a surviving tuple is not a graph.


**Nine original-stock thresholds.** If the full six-mate count vanishes, then for F=0,1,…,8 one has respectively

    N ≥ 709, 707, 704, 702, 700, 697, 695, 693, 690.

These lower endpoints coincide with the first possible positive T+H population in the earlier four-absence dual price. The assumption T=H=0 made for the physical cover therefore does not restrict this numerical conclusion: it is used only strictly below the corresponding endpoints. This does not prove the thresholds attainable, nor does it close L+226. For the numeric replay pass the predecessor verify.py first to census.py if its local directory name differs, then its six census.py dependencies in the same order as in its README.
