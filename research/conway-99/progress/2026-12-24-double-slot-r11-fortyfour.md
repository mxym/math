# Double-slot radius-eleven supply and disjoint 020 resources for radius ten

Zhang, Yongxian

Use the definitions and the double-root subtraction in commit 3dec5e69d7f0cdfd880ca20d0338efe9f2ed4745. The counts below are of physical unordered pairs, not root incidences. The bound is rank-free and assumes no absent shell. Let P={p,q} be the shared positive pair of two 337 fields agreeing on both closed neighborhoods (the independent-slot test can only reduce the population). Write δ=1_U−1_V for the neutral difference line, h(y)=|N(y)∩U|=|N(y)∩V| outside its switch shores, and a_y=|N(y)∩P|. Both roots are blind (h=0). For the symmetric midpoint c and w=c−d_p−d_q, at every exterior nonroot y we have b(y)=w(y)+h(y)−1−a_y ∈ {0,−1}. In particular all the ensuing restrictions apply to actual fields, independent of any rank-38 relaxation.

**One invoice per 022 line and blind pair.** At r=11 the earlier theorem gives independent shores and a true 335 w with one positive x, and 34 negatives, including p,q. All its nonzero points are exterior. Each negative has 2+[adjacent to x] neighbors in its own shore. Let N' be the 32 negatives other than the two roots. At these sites h=1+a or 2+a. Conversely any exterior nonroot with h=2+a must be negative in w. We call those the forced sites; their set for fixed δ,P is completely determined. Each point of U has w=0, so its row gives six more negative neighbors than positive neighbors. Summing over all eleven points gives Σ_(N') h=66+h(x). The sum of a on N' is 4+a_x, by the negative degrees of p,q and nonadjacency of the roots. The number k of nonforced negative sites is therefore
```
k = 2*32+(4+a_x)−(66+h(x)) = 2+a_x−h(x) ∈ {2,3}.
```
The last assertion follows at x from b(x)=h(x)−a_x ∈ {0,−1}. Two w values for fixed δ,P would differ only among their at most 3+3 nonforced negatives and at most two positives. The possible positive heights h=a or a−1 never coincide with h=1+a of a nonforced negative. The squared norm of the integral neutral difference would be at most eight, below the minimum fourteen. Thus at most one w exists. The exact reconstruction in 3dec5e69 then gives at most one input pair. Note also p,q are exactly the blind negatives of w. Any *other* blind y adjacent to a root satisfies a_y=1 and w(y)=1, since b(y)=w(y)−1−a_y is nonpositive unit or zero. Thus p,q are nonadjacent with total degree d≤1 in the graph induced by all blind sites.

**Pooling the possible root pairs.** For an independent 022, its 77 exterior sites have Σh=110 and Σh(h−1)=88 by counting external neighbors and pair common neighbors on one shore. The blind count is n0=11−Σ_(h≥3) binom(h−1,2). If n0≤9 there are at most 36 positive pairs. If n0=10 there is a unique site y of height three; all other heights are ≤2. Its eight external neighbors have total height 22−5*3=7: two-walks to U give 22−h(y), and exactly 4h(y) pass through the opposite shore. Therefore y has at most four blind neighbors. Each feasible P must meet them since a_y=0 would make b(y)=w(y)+2>0, impossible. So there are at most binom(10,2)−binom(6,2)=30 candidates.

When n0=11 only heights 0,1,2 occur and their counts are 11,22,44. Let Γ be the graph on the eleven blind sites with e edges; let d0(z) be the number of blind neighbors of any z. A blind vertex sees 8+d0(z) high-two sites: its 14 exterior neighbors have total height 22. Given a possible P write M for the number of their common neighbors of height two and d=d0(p)+d0(q). The number of high-two sites adjacent to at least one root is 16+d−M. Their complement among the 44 high-two sites is exactly the set of forced negatives (h=2+a means precisely h=2,a=0). Consequently 44−(16+d−M)=32−k, or
```
M=4+d−k ≥ 1+d .
```
Distinct candidate pairs cost separate unordered blind-neighbor pairs at each high-two site, so their total M is at most K=Σ_(h=2) binom(d0,2).

For e=0, H0∪U is an independent Hoffman set of size 22 and each high-two sees exactly two blind points: K=44. For small positive e put S=H0∪U, of size 22 with exactly e edges. Using (A+4I)^2=7(A+4I)+2J and row sums 18 gives the exact variance
```
14e=||(A+4I)1_S−4·1||²
   =Σ_(h=0) d0² + Σ_(h=1) (d0−3)² + Σ_(h=2) (d0−2)² .
```
The entries on either switch shore are zero in this residual. Counting from each blind vertex to high-two gives Σ_(h=2)(d0−2)=2e, and counting to high-one by subtracting its d0 and 8+d0 neighbors from fourteen gives Σ_(h=1)(d0−3)=−4e. Hence Σ_(h=1)(d0−3)²≥4e by integrality, and K=44+3e+Σ_(h=2)(d0−2)²/2. If e=1 then Σ_blind d0²=2 and K≤51. At most binom(9,2)=36 candidate pairs have d=0; others each cost ≥2, proving at most 43 candidates. If e=2 and both edges meet, there are eight isolated points and two degree-one endpoints available, hence at most 28+16=44. For two disjoint edges K≤58, with at most 21 isolated pairs: at most 39 candidates. For e≥3 take just three edges, since deleting edges can only increase the number of root pairs with degree sum ≤1. The five possible nonisolated graphs give, respectively, 3K2:40; P3+K2:39; P4:35; K1,3:42; K3:28. This completes the unconditional **44-pair bound per physical unoriented independent 022 line**. In particular the graph-wide double-root contribution is at most 22N022 physical pairs for oriented stock; sharper caps from the actual blind graph can be retained. These two incidences per pair must not be added to the complete slot count a second time.

**Disjoint 020 resources.** For r=10 the Hoffman result w=−1_H in 3dec5e69 gives a separate restriction: all sites of H have height zero or two, and the other nonroot exterior sites satisfy b(y)=h(y)−1−a_y≤0. Thus h≤3 on every site exterior to the axis, and a height-three site must be adjacent to both positive roots with b(y)=0. Such a site is unique if present by the [positive common-hat theorem](2026-12-20-unit-26-37-transport.md); its occurrence forces a genuine 026 by the same theorem. In particular an axis with height four cannot also pay any of these double-root r10 pairs. The single-axis caps are therefore 3 if max height≤2, 2 if exactly one height-three and no higher, 0 otherwise. The actual r28 tickets that require a height-four rooted 020 in the high-root supply theorem use disjoint physical directions. Writing L28 only for these selected directed tickets, at most two per unoriented line, and D10 for the physical double-root r10 pairs, one may use L28+(2/3)D10≤N020[independent]. This is a common inventory budget, not a statement that every short pair is a slot collision.


## Eliminate every 022 axis with at least ten blind sites

This strengthens d9866858. For a double-root r11 collision use its notation and δ=1_U−1_V (the orientation is chosen so b=−1 on U). Write k for the blind count, S=U∪H0, g for the number of blind b-zero sites other than the two roots, and d for the total adjacency of p,q to the other blind sites. At an exterior blind nonroot y the relation w(y)=b(y)+1+a_y shows that each zero or root adjacency requires the unique positive site x of the 335. They cannot occur at the same site (that would give w≥2), nor can two adjacencies occur at the same blind site. Hence g+d≤1.

Use the integer vector y=b+1_S−d_p−d_q as a norm witness; it need not be an eigenvector and S need not be independent. Its coordinate sum is k and its values at both roots are −1, so ||y||²≥k+4. But b·1_S=−7−k+g and ||b+1_S||²=34−k+2g. For either root p the product d_p·(b+1_S)=13+3−d0(p), since neither root sees a switch shore. Together ||d_p+d_q||²=50 gives
```
k+4 ≤ ||y||² = 20−k+2(g+d) ≤ 22−k.
```
Thus k≤9. In particular no actual Hoffman pair difference with intersection eleven can pay a double-root r11 pair. Such a 022 line has at least its eleven common sites blind. The earlier 44 bound's entire k=11 and k=10 layers are ruled out, even when the blind graph has edges.

For k=9 equality everywhere forces g+d=1, w's positive x blind, and y strictly unit with eleven positives and only p,q as negatives. On the exterior y=w+(h−1)_+ (including the two blind roots); it vanishes on both shores. There are exactly two high-three sites and no higher. Both must have w=−1,y=+1. Each U site has exactly two positive y neighbors: (A+4I)y=(A+4I)1_S−2·1, and the roots miss U. Thus total height of y's positive set is 22. Its one blind positive x, two height-three positives and remaining eight must exhaust this sum, so all eight have height two. At either root, the positive-neighbor count in y is exactly 6+d0(p). If d=0 then x is not adjacent to either root, and twelve incidences among ten available nonblind positives use both common-neighbor seats. If d=1 then x sees exactly one root and thirteen incidences among all eleven positives again use both seats. In either case all ten nonblind positives are in the union of the two positive neighborhoods, with both common neighbors among the ten. Reconstructing b(y)=w(y)+h(y)−1−a_y shows that both commons have b=−1.

**Smaller physical supply.** Every site of height at least three must see a root, since at a nonroot without positive adjacency the relation b=w+h−1 would otherwise give a positive value. If k=9, each of the two high-three sites has at most five blind neighbors: of its eight exterior neighbors, the sum of heights is 22−5*3=7, so at least three are nonblind. Their blind-neighbor sets have intersection at most two by the common-neighbor axiom. A root pair must meet both sets. If their sizes are s,t, intersection c on k blind points, the number of admissible unordered pairs is at most
```
binom(k,2)−binom(k−s,2)−binom(k−t,2)+binom(k−s−t+c,2).
```
For k=9, s,t≤5, c≤2 this is at most 24. At k=8 the height deficit is three, so there is either a height-four point or three high-threes. A height-four point must see both roots, since w≥−1. It has six exterior neighbors with height sum two, at most five blind, giving at most ten pairs. With three high-threes apply the displayed two-set count to any two, at most 22. For k≤7 the crude binom(k,2) already gives 21. Consequently **D11≤12N022[independent]**, counting one unordered physical pair per actual axis and eligible root pair, with N oriented. Retain the separate zero on k≥10 axes rather than paying twice for such a direction. For replay:
```python
from math import comb
def cap(k):
    return max(comb(k,2)-comb(k-s,2)-comb(k-t,2)+comb(k-s-t+c,2)
      for s in range(6) for t in range(6) for c in range(min(s,t,2)+1)
      if k-s-t+c >= 0)
assert (cap(9),cap(8))==(24,22)
```


For the r10 stock, the [later unique-pair refinement](2026-12-24-double-slot-r10-three.md) improves the joint inequality to L28+2D10≤N020[independent].
