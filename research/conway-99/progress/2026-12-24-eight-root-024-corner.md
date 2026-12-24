# The eight-root coincidence test removes the (3,2) corner

Zhang, Yongxian

Use the notation of [the 024 common-neighbor budget](2026-12-24-024-high-root-common-neighbor-budget.md). This concerns the support of an actual 024 with two independent shores; k counts the double-121 principal edges on its unoriented line, l the eligible height-four roots. We prove that k=3,l=2 is impossible. There is no rank or missing-family hypothesis.

Take the actual six endpoints of the three marked edges, and the two high roots as a set J of eight distinct vertices. The endpoints are height three and form a matching: each has its marked partner as its only height-three neighbor. By the marked-edge structure each sees three neighbors in either shore, its partner and its unique blind triangle cap, and six height-one vertices. For the eight roots combined, the sum of all pairwise codegrees is at most 2 C(8,2)−3=53: each of the three known adjacent pairs contributes one instead of two. Any further adjacency only lowers this upper bound.

All heights are at most four since Ah=24−5h on zeros. On the 75 zero vertices, the moment identities give n0+n3+3n4=15, n1=3n3+8n4 (sum h=120, sum C(h,2)=60). The minimums n0≥2,n3≥6,n4≥2 therefore imply n4=2 and either (n0,n3,n1)=(3,6,34) or (2,7,37). Each high root has six zero neighbors of total height four. With at most three blind vertices in the entire graph, no such neighbor can have height three or four (otherwise at least four of the other five neighbors would have to be blind). If b is the number of blind neighbors there are thus b−2 height-two and 8−2b height-one neighbors. The two b values have sum s. Across all of J, the positive and negative shores each receive 26 incidences, the blind set receives 6+s, and the height-one class receives 52−2s.

For d incidences on t vertices, the smallest possible number of pairs is q(d,t)=t C(a,2)+a(d−ta), a=floor(d/t), by balancing the loads. These four classes of witnesses are disjoint, so their lower bounds add. Either shore costs q(26,12)=16. The rest is the following whole list:
```
n0   n1    s    blind cost  height-one cost   total including 32
 3   34    4        12          10                  54
 3   34    5        15           8                  55
 3   34    6        18           6                  56
 2   37    4        20           7                  59
```
Every row exceeds 53; no candidate host survives. Consequently at e=0 the upper bounds on k for l=0,1,2,3 become 6,4,2,1, giving 3k+5l≤18. At e=1,2,3 the previous uncoupled bounds remain 0≤l≤2,1,0 with k=0. Sum over unoriented physical lines, retaining Σk≥K=max(0,G121−1386) and 2Σl≥L26 as in the linked note:
```
6K+5L26 ≤ 18N₀+10N₁+5N₂.
5L26 + 2N₁+N₂ ≤ 6W,    W=3G024−E24−G121+1386 .
```
The second form is in the full rank-38 chart (N_i are oriented). The previous inequality 3L26+2N₁+N₂≤4W still applies and retains a stronger coefficient on the edge-bin terms after normalization. Neither restriction is a complete exclusion.

**A second application: what k=6 saturation would require.** If k=6 then l=0. The six edges have 12 height-three endpoints. Hence n0≤3; every cap y has total excess above one at most 10+(n0−1), and each capped edge uses four of this. For n0=1 or 2, at most two edges per cap gives <6 overall. Thus n0=3,n3=12,n4=0,n1=36,n2=24. On the 12 endpoints J the total pair-codegree budget is 2 C(12,2)−6=126. Each shore receives 36 incidences (cost ≥36 each), the three blind caps receive 12 (cost ≥18), and 36 height-one sites receive 72 (cost ≥36). These four costs add to exactly 126. Equality therefore forces every support point to see precisely three endpoints, every blind point precisely four (= two capped edges), and every height-one point precisely two. Each height-two point sees no endpoint by the marked local profiles. The endpoints form a matching. The 36-point set J ∪ support is consequently a regular set: its induced degree is seven (1+6 on J, 3+4 on the support), and every exterior vertex sees four (4, 2+2, 0+4 at heights 0,1,2). Among the 48 support edges precisely 36 have cap in J, three at each endpoint, with three incident at each support point by the marked matching on its link. The remaining twelve support edges form a perfect matching. These are necessary structural conclusions, not a contradiction for k=6.
