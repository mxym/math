# The high-edge unit 034 exchange has a unique, or at most three, global lifts

Zhang, Yongxian

This concerns actual pairs of true 337 fields with at least one common positive site. It is **not** an upper bound on all neutral vectors of norm 34. Fix one signed-unit neutral direction δ with 17 positive vertices P and 17 negative vertices N. Let e be the number of physical edges in either shore; these agree by the −4 equation. Orient each candidate pair (b,c) uniquely by c−b=δ, fixing one orientation of δ throughout. Let j=0 if the two positives agree, and j=1 if exactly one is common. In the latter case there are exceptional sites z in P (new positive) and q in N (old positive). No minimum distance is imposed unless expressly stated.

* Always e≤9+j. For e=9,j=0 a fixed **global unoriented direction** pays at most **one physical unordered pair** (two common-positive marks). This is rank-free and does not assume a palette, distance separation, or preselected positive vertex.
* For e=10 only j=1 is possible. Suppose genuine 026 is absent, so the two positives in each 337 are nonadjacent. Each exchange forces a physical Hoffman 22-coclique K avoiding all three positives. Both b and c meet K in exactly twelve negatives and no positive; b+1_K and c+1_K are true 135s sharing exactly nine positives and nine negatives. The common root p is one of precisely **nine** possible exterior stations. In a family with no distinct co-positive pair at half-distance less than 14, the fixed global direction pays at most **three unordered pairs** (one mark each). With three, a specific set of fifteen sites is independent. These are upper bounds, not constructions. Without this distance assumption the single-direction multiplicity three is not asserted.

## Intrinsic station transform

Put D=3I−A, where A is the SRG adjacency matrix. An integer field of charge t has sum −11t, (A+4I)b=−2t·1, and d_x=D1_x satisfies d_x·b=7b(x)+2t. For a unit neutral direction of half-weight r set L=−D1_P+3δ−2·1, W=L−b. It has charge 15−r, perpendicular to δ. Direct expansion gives
```
L²=2r²−47r+396−14e,    L·b=66−2r−7j,
W²=2r²−43r+301−14(e−j).
```
Indeed D²=7D+2J by A²=12I−A+2J; also Dδ=7δ, 1_P·b=−r+j, δ·b=−r. At r=17, W has charge −2, sum 22, and square 148−14(e−j). As every integer entry has a²≥a, e−j≤9. Equality makes W=1_K, |K|=22. The field equation gives (A+4I)1_K=4·1, so K is independent and every vertex outside has four K-neighbours. This K determines the ordered b=L−1_K, c=b+δ uniquely for fixed signed δ.

At a vertex in P or N of own-shore degree d, W(x)=d−1, except for z,q, where it is d−2. At a neutral zero vertex let h be its number of neighbours in P (also in N). There W(x)=h−2−b(x), so h=2+b(x)+1_K(x). In the boundary case each such h is 1,2,3,4. For the 65 zero sites put n_i=# with h=i. Counting edges out of P and pairs with two ends in P gives
```
Σ h =170−4e,
Σ binom(h,2) =272−e−102−8e−Ω,
Ω=Σ_{x in P∪N} binom(own-shore degree(x),2).
```
This uses the common-neighbour multiplicities two and one, and the physical 4+d neighbours in P at every site of N. In particular n₃+3n₄ is the second sum less Σ(h−1).

## Two common positives, e=9

Each shore has one degree-two vertex (in K) and sixteen degree-one vertices. Thus Ω=2, n₃+3n₄=18. Every h=4 site is a common positive in K; let v=n₄≤2. Among the h=3 sites, all except exactly 2−v common positives belong to K. Two lifts' cocliques therefore contain the same two signed centers, all v sites at height four and at least (18−3v)−2(2−v) sites at height three: at least 16 common vertices in all. Distinct 22-cocliques with such an intersection would have a nonzero neutral difference of square at most 12, below the [physical neutral minimum fourteen](../2026-12-20-dot-eight-cube/README.md). Thus they coincide, and so do the oriented lifts. The bound is global even across different choices of the positive pair. It does not bound the j=1 lifts at e=9.

## One common positive, e=10

Write p for the common positive. Each shore has exactly two K sites: the ordinary degree-one baseline, the extra one at its exceptional site, and the additional +1 at each K site must sum to 20. Also b·K=c·K=−12 from b·W=L·b−37. The field b+1_K has charge one, square 35, as does c+1_K. If K contains exactly one positive x of b, b+1_K−d_x is neutral of square 26. It is signed-unit: at x its value is −1, off N[x] the unique doubled site of b+1_K has been removed, and on N(x) there are neither K points nor b-positives. This would be a true 026. The same holds for c. Thus all three p,q,z are in K or all three are outside.

If all are in K, K contains fourteen b-negatives. Of those exactly one lies in P (the nonexceptional K site of P), leaving thirteen common negative sites g outside P∪N in K. Each such g has h=2; with no positive neighbours, its 337 equation gives exactly two negative neighbours in each field. These are already used by the two P-neighbours for b (the exceptional z is in K and invisible), and by the two N-neighbours for c. Thus g sees no common negative vertex. The neighbours of p consist of four P sites, four N sites, and six common negative vertices: p has h=4 on each shore and needs ten negatives in each field, and cannot see q,z. Now p and the thirteen g are nonadjacent and require 26 common-neighbour incidences. All must pass through the same eight signed neighbours of p. Each of the eight is outside K and has four K neighbours, one of which is already p. Capacity is 24, a contradiction. The optional six-term integer price in verify.py independently checks this case directly by counting all allowed one-vertex stars and their second-neighbour totals; the geometric proof suffices.

If all are outside K, each shore has three degree-two centers (including its exceptional site), and fourteen leaves of degree one. Thus Ω=6 and n₃+3n₄=9. No site can have h=4, since that would be a common positive of b inside K. Hence (n₁,n₂,n₃)=(9,47,9), p has h=3, and each K contains all eight other height-three sites. Its four signed members are exactly the two nonexceptional centers of each shore. Its ten remaining members are common negatives of height two. The true 135s b+1_K,c+1_K therefore share eight height-three positives and p, and exactly the nine height-one negatives. The twelve-negative Hoffman–135 switch has an [earlier native special case](../2026-12-21-native-hoffman-337-to-135-fives.md); no nativity is used here.

Two distinct lifts' cocliques share at least seven height-three sites and at least one center of each shore, so meet in at least nine. The half-distance of their two old 337s (and equally of their two new 337s) is 22 minus that intersection, at most thirteen. In a co-positive distance-at-least-14 family they cannot reuse a positive q (old fields) or z (new fields). Since each shore offers exactly three such centers, at most three lifts exist globally. If there are three then the three old positives q_i are distinct, as are the three new positives z_i and the three common positives p_i (reusing a p would likewise give a shared-positive pair too close). Each of the nine height-three sites and each of the six centers is missing from at most one of the three K's. Every two of these fifteen vertices thus occur together in an independent set, as claimed. Repeated lifts, without a distance assumption, still have this exact short neutral difference of two physical 22-cocliques, not an arbitrary shell element.

Run `python3 -IB verify.py` (standard library). Neither e=10 existence nor a solution of the enclosing graph problem is asserted.
