# The common-neighbor budget for 024 high roots and orthogonal 121 exchanges

Zhang, Yongxian

Work in any hypothetical SRG(99,14,1,2), without a rank or missing-shell hypothesis. Use the actual unit 024s, with 12 positive and 12 negative vertices; let e count the edges on one shore (the two counts agree). For each **unoriented** physical line let l count its eligible height-four zero roots: four positive neighbors, their four negative mates, and six zero neighbors. Let k count the physical principal edges with two 121 directions assigned to this line, as in [the joint 121/337 supply](2026-12-24-double121-true024-independent-line-cap6.md). For clarity, these definitions do not require arbitrary pairs of all occupants to inject: only the already selected r=26 *unit* cross-component 337 tickets are charged. Write L26 for their number; per orientation there is at most one per eligible root, so L26≤2Σl. The two distinct companion lines at every double edge give Σk=2E₂≥K:=max(0,G121−1386). Quantities n_j count zeros with exactly j neighbors on each shore.

**Four high roots cannot occur on an independent 024.** For e=0 the zero-height identity is n0+n3+3n4=15 (heights are at most four; a weak inequality also suffices). Every zero z has sum of heights over its zero neighbors equal to 24−5h(z). Indeed A²=12I−A+2J; if u is the indicator of the union of the two independent shores, h is extended by zero on the support and Au=4u+2h, so Ah=24·1−4u−5h. At a height-four vertex there are precisely six zero neighbors and their heights total four; hence at least two are blind (height zero). Suppose four height-four roots exist. There are at most 3 blind vertices, and at least 8 incidences with the four roots. Counting unordered pairs of roots sharing a neighbor, these blind vertices therefore contribute at least C(3,2)+C(3,2)+C(2,2)=7. The 12 positive vertices receive 16 further incidences, hence contribute at least 16−12=4 pairs; the negative vertices contribute at least four more. These classes are disjoint. Yet six pairs of distinct roots have at most 12 common neighbors counted with multiplicity, less than 15. This proves n4≤3, even without requiring the four-opposite-pair pattern. If three such roots exist then there are at least three blind vertices: with only two, both would neighbor all three roots, impossible by codegree ≤2.

**A blind cap cannot support five marked edges across the two available caps.** Recall from the joint supply that marked edges form a matching, their endpoints are height three, and the common triangle cap is blind. Thus n3≥2k. If l≥1 and k≥5 then 15≥n0+n3+3n4≥2+10+3. Equality throughout forces exactly two blind vertices, both neighbors of the high root, and five marked edges. Every blind vertex y has fourteen zero neighbors, whose heights total 24. Their total excess above one, counting only heights ≥2, is 24−14 + the number of blind neighbors of y, at most 11. The common height-four neighbor already uses three. Each marked edge capped at y uses two distinct height-three neighbors, consuming four more; the matching ensures no reuse. Hence y caps at most two of the five edges. With two caps this is impossible. For l=2, n0+2k+6≤15 and n0≥2 give k≤3. For l=3 the preceding three-blind argument gives 3+2k+9≤15, hence k≤1. Together with the established k≤6 when l=0, the following four upper bounds result for e=0:
```
       l   0  1  2  3
   max k ≤ 6  4  3  1 .
```
In particular k+2l≤7 and 2k+3l≤12. The established bounds at e=1,2,3 are k=0 with l≤2,1,0 respectively (the argument does not improve the separate e=1 cap). There is no unit 024 with e>3 by the zero moment 0≤n0≤15−5e. For e≥1 the general moment includes the nonnegative sum of the own-degree pair counts on the two shores.

Let N_e count the actual oriented unit 024s of edge type e, twice the number of unoriented lines of that type. Summing the physical bounds gives the simultaneous necessary restrictions
```
L26       ≤ 3 N₀ + 2 N₁ + N₂,
2K+2L26   ≤ 7 N₀ + 4 N₁ + 2 N₂,
4K+3L26   ≤12 N₀ + 6 N₁ + 3 N₂.
```
In the unrestricted rank-38 chart all raw neutral 024s are unit. Write E24=Σe N_e (the one-shore oriented edge sum), G024=ΣN_e. Since 12N₀+6N₁+3N₂=4(3G024−E24)−2N₁−N₂, the last inequality gives
```
3L26 + 2N₁ + N₂ ≤ 4W,    W=3G024−E24−G121+1386 .
```
For example, in the exact rank-38 lower bound with positive W/96 coefficient, this can replace W/96 by L26/128+N₁/192+N₂/384. It prices these actual tickets in the same inventory as the orthogonal 121 exchange, without spending W twice. It does not bound other distances or provide the desired complete rank-38 contradiction.