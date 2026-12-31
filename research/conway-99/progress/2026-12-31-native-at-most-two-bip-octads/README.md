# At most two complete-bipartite native eight-words

Zhang, Yongxian

At station 7-rank 38, no three binary words on eight distinct original-native Hoffman 22-sets with complete-bipartite singleton graph B can coexist. The full native family need not equal their union. Together with the separate no-mixture and matched-word results, the **whole native binary kernel has at most two words of weight eight**.

By [disjointness](../2026-12-31-native-bip-octads-disjoint/) any three B words have 24 distinct labels and by [coherence](../2026-12-31-native-bip-octad-coherence/) a common coloring. Let U_i be half the sum of the eight label indicators of word i, and h=U₁+U₂+U₃. Each U_i is zero at its 17 empty sites, two at its six full sites, and one otherwise. Its total is 88, squared norm 100 (24+76); for disjoint words U_i·U_j=72. Therefore Σh=264, Σh²=732 and
~~~
Σ_x (h(x)−2)(h(x)−3)=6.
~~~
All summands are nonnegative integers. A site with h=0 or 5 costs six, one with h=1 or 4 costs two, and h=6 is impossible.

For a word i, each of the sixteen other labels belongs to exactly one full site of its own color in this word and possibly one more of the opposite color ([exterior pin theorem](../2026-12-31-native-bip-eight-exterior-pins/)). Thus over its six full sites the sum of h is at least 12+16/2=20. Sum over i: the 18 incidences of a word with one of its full sites have total h at least 60. Equivalently their sum of h−3 is at least six. Yet a site with h=5 is full for at most two words and contributes at most four positive units to this latter sum; one with h=4 contributes at most two. The six-unit budget above therefore forces precisely three h=4 sites, each full in two words, no h≤1 and no h=5. All remaining full incidences have h=3. All inequalities are equalities, so **there are no extra opposite-color pins between the three words**. Each full sextet contributes exactly two of the three exceptional sites. Thus every pair shares exactly one full site, with the third word empty there. Both full hands there have the same color: otherwise that site would use an opposite-color pin. Write c_ij for this color.

At any vertex i of the word triangle the two edge colors c_ij and c_ik must differ. For if they both equal c, take the third full site x of color c in word i, other than those two exceptional sites. Since x is full only in i it must have h=3, so it must meet some label of j or k. But all four c-colored labels in word j have already used their unique own-color full pin in i at the common full site of i,j, and the four other labels have no opposite-color pin. The same applies to k. Thus x meets neither, contradicting h=3. The edges of a triangle cannot be 2-colored differently at every vertex. This proves the claim.

**Replay:** `python3 -IB verify.py` checks the exact moments and enumerates the equality cases of the six-unit budget, the three pair multiplicities and all eight colorings.
