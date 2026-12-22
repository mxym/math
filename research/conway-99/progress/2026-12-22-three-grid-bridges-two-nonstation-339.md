# Three genuine grid bridges require at least two nonstation native 339s

Retain notation of the earlier three-bridge proof (053505aae1bda3424446d9f2dfa67f98846e88f8). If two of w_ij are triangle-station fields, label the remaining 13 triangle fibers by the edges of K6 except A=01 and B=23. This simply deletes one triangle from the stated 14-fiber construction: relabel U indices so the unassumed pair field would have label 23. No claim is made that the missing fibers exist. T,F,Ui and the old six complementary rows give the original six true grids; each of the two actual station positives contributes two true grids. These are exactly the ten perfect matchings of K6 avoiding the two deleted edges. All 13 triangles are disjoint; fibers on disjoint labels have matching edges, and those on intersecting labels are anticomplete, by the same centered triangle relations (they only use the two asserted pair stations).

The 60 sites outside these 39 core points each hit at most one site per triangle, and hit precisely one label in each of ten full matchings. Enumerating all 8192 supports gives the six K6-stars with deleted edges removed, and two extra masks K_A, K_B comprising the present labels disjoint from A and B respectively. All stars have nine sites. For each star with center a in A, use labels ab,ab′ for b,b′ in B; analogously when center is in B. For center c in C={4,5}, take labels ca,cb with a∈A,b∈B. Each chosen pair of fibers is anticomplete, and its 18 common-witness incidences use 3 real common neighbor fibers (the three two-subsets of the complementary three indices), each of which contributes three incidences through its stations. Neither omitted label is among these three. Of the eight masks only the center star hits both selected labels, so precisely nine outside witnesses remain. To count K_A, take e.g. 24,34: 18 incidences, exactly two present common fibers contribute 6, the outside contributors are the nine sites of star 4 and K_A. Thus |K_A|=3, and by symmetry |K_B|=3.

For any outside site y let d_i count its neighbors in star i, and let e_A,e_B count them among the exceptional masks K_A,K_B. For a core triangle L with b_L=0/1 indicating whether y touches it, summing host common-neighbor counts over all three sites of L yields 6−b_L. The contribution from core points is exactly 2b_L plus one for every other core triangle in y's mask disjoint from L, since each such pair of fibers is joined by a perfect matching. Deducting gives precisely the number of hits of L from outside neighbors of y, each counted by its star and exceptional mask.

Take y centered at c∈C. Its star contains all five original labels, and the residual is 3 for every L. Hence for all i∈A,j∈B,k∈C we have d_i+d_j=3, d_i+d_k+e_B=3, d_j+d_k+e_A=3; for 45 we have d_4+d_5+e_A+e_B=3. Comparing the second equation for k=4,5 shows d_4=d_5, so e_A+e_B is odd, at least 1.

Conversely take y of type K_A (K_B symmetric). Its five touched labels are 24,25,34,35,45. For L=04 or 05, it does not meet L and exactly two of these five touched labels are disjoint from L, so the residual is 4 in both cases. This gives d_0+d_4+e_B=d_0+d_5+e_B=4, hence d_4=d_5. At L=45 it hits L, and none of its other four touched labels is disjoint from L: the residual is 3. Thus 2d_4+e_A+e_B=3 and d_4+d_5≤2. Each of the 18 sites in the two C stars needs at least one exceptional neighbor, but the six exception sites can supply at most 12 edges. Contradiction. This uses no rank or missing-mark assumption.

Every three-bridge pair must thus have **at least two distinct nonstation** pair-field incidences (the three distinct fields cannot coincide, since different U_k have different station vectors). The earlier upper 6Σ_w C(k_w,2) on the number of triple-bridge pairs improves to 3Σ_w C(k_w,2), summing over nonstation native true339s with isolated negative prism components. If k_w≤3, this is at most 9 times their number. Each physical negative prism's caps are precisely the positive triple of its owning w (crossed unmatched prism endpoints previously attained μ=2), giving a unique owner w=−1−D1_prism. Thus Σ_w k_w is at most the number of prisms that do not belong to a full grid, P−6G.


Independent enumeration scanned all 8192 incidence masks, returning 10 complete matching triples and precisely the eight stated supports. The last counting contradiction is 18 required exceptional-to-C incidences versus at most 12. Use the following standard-library Python replay.

```python
from itertools import combinations
A,B={0,1},{2,3}; E=[set(e)for e in combinations(range(6),2)if set(e)not in (A,B)]
M=[m for m in combinations(range(13),3)if len(set.union(*(E[i]for i in m)))==6]
masks={b for b in range(8192)if all(sum((b>>i)&1 for i in m)==1 for m in M)}
stars=[sum(1<<i for i,e in enumerate(E) if k in e)for k in range(6)]
rare=[sum(1<<i for i,e in enumerate(E) if e.isdisjoint(v))for v in(A,B)]
assert len(M)==10 and len(masks)==8 and masks==set(stars+rare)
print("PASS 13 labels, 10 physical matching lines, 8 supports; 18>12")

```
