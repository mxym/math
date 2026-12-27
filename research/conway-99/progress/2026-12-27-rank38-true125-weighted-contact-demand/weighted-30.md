# Addendum: all five medium distances 30 through 38 cost only half

Zhang, Yongxian

With precisely the definitions and rank-38 scope of [the main theorem](README.md), the following stronger bound holds:
```
n_Q ≤ 7 + C_{≤28}(Q) + [C_30+C_32+C_34+C_36+C_38](Q)/2 + ρ_Q/4.
```
Consequently the sum of the surcharges on the right over the 4,158 keys of either no-230 fourth-branch support is at least 952. This holds even when members choose different clean gates. The independent all-four-sponsor bound in the main theorem remains available and one may minimize per key. The assertion prices incidences, **not** globally distinct pairs. No assumption that a nonunit short difference of norm 26 is absent is used; all distances ≤28 are conservatively charged.

As before discard an endpoint per pair of distance ≤28. In a surviving k-subfamily let t count the medium edges (lengths squared 30,32,34,36,38), each with deficit w=(40−d)/2 in {5,4,3,2,1}; all remaining edges have nonpositive deficit. Write J for the total of all signed deficits. For each k restrict to the actual family or an arbitrary subset of size k. The original integer translations, now taken through k=14, yield
```
k    translation R                      charge   R(P),R(M)  R(c) at a cap     R²        J lower
8    ΣY−2D_P+D_M+1                       −3          1,0      S(c)+2       41+2J         −4
9    ΣY−3D_P+D_M+1                       −4         −1,1      S(c)+3       42+2J          3
10   ΣY−3D_P+D_M+1                       −3          0,0      S(c)+3        7+2J         13
11   ΣY−3D_P+D_M+1                       −2         1,−1      S(c)+3      −18+2J         22
12   ΣY−4D_P+D_M+1                       −3        −1,0       S(c)+4      −31+2J         34
13   ΣY−3D_P+2D_M+1                       2          1,0      S(c)+2      −72+2J         49
14   ΣY−3D_P+2D_M+1                       3         2,−1      S(c)+2      −87+2J         66
```
Here S=ΣY. The lower bounds for J use the two prescribed copies of each root value and the integral square floor for the sum −11 charge. Two *different caps incident to the same positive root p* are nonadjacent: in the matching N(p) they already have different negative-root partners. Of any three unpaid caps, two share a positive root, and a third is distinct. Subtracting either station of the first two never decreases the entry at the third. We repeatedly use this fact and the single-station and two-nonadjacent-station norms 23 and 50. A cap not paid by any source has S(c)≥0. All rank tests below use **only rank ≤6 of the full charged-source Gram modulo 7**, never a determinant-discriminant assumption.

* **k=8.** When t=0 the main theorem forces all four caps. When t=1, pure F7 elimination shows that the positive excess (sum of (d−40)/2 on longer edges) is at least two for every one of the five possible short-edge weights. Thus J≤3, R²≤47. At an unpaid c one must have R(c)=2: if ≥3 then R−d_c has square ≤40 below its sum 44. If three caps were unpaid, choose the two, c,c', at one positive root p. The charge −5 field R−d_c−d_c' has square ≤R²+18≤65, but sum 55, with values −1 at c,c', +3 at p and ≥2 at the third cap. Their integer excesses beyond the sum total at least 2+2+6+2=12. Contradiction. Hence ρ≥2 when t=1.
* **k=9.** J≥3. If t=1, fix that pair and test all positive excess up to w−3: the full rank test rejects them all. If t=2 and any cap is unpaid, R−d_c has sum 55 and value −1 at the nonincident positive root; its square ≥57 but ≤R²−3, forcing J≥9. The two weights are 4,5 or 5,5, with at most one positive excess; the full Gram rejects all placements on adjacent or disjoint short edges. Thus t=2 forces ρ=4. If t=3 then J≤15. Three unpaid caps with c,c' at p would make R−d_c−d_c' have sum 66 and square ≤R²−2≤70, but its −1 at the other positive root and ≥3 at the third cap already need ≥74. Thus ρ≥2.
* **k=10.** J≥13 excludes t≤2. For t=3 cover the five possible simple three-edge shapes, all ordered weights of sum ≥13 and all placements of positive excess ≤Σw−13 (at most two). Their full ten-source Grams all have rank >6. If t=4, J≤20 and R²≤47. At any unpaid cap R−d_c would have square ≤R²−7≤40, below its sum 44. Thus ρ=4. For t=5, J≤25, R²≤57. If three were unpaid as above, R−d_c−d_c' has sum 55 and square ≤R²−10≤47, impossible. In particular ρ≥2.
* **k=11.** J≥22 excludes t≤4. With t=5 no two medium edges can meet, as deleting the common vertex would give ten sources with at most three such edges. Thus the five edges form a matching. Test all sorted weights of sum ≥22 (sorting is valid by matching symmetry), and all positive excess through Σw−22≤3, with repetitions and all placements outside the short edges. All full 11-source Grams have rank >6. For t=6, J≤30: R−d_c at an unpaid cap would have square ≤R²−11≤31, below its sum 33. For t=7, J≤35: at least three unpaid would give R−d_c−d_c' of sum 44 but square ≤R²−18≤34. This proves respectively ρ=4 or ρ≥2.
* **k=12.** J≥34 gives t≥7. Seven edges on twelve vertices must have two intersecting edges, and deleting their common endpoint contradicts the eleven-source t≥6 theorem. Thus t≥8. For t=8,9, J≤45 and R²≤59. At any unpaid cap R−d_c has square ≤R²−21≤38 below sum 44. Thus all four are paid.
* **k=13.** J≥49 gives t≥10. At t=10, R²≤28; one unpaid cap with R(c)≥2 would cost six units beyond |sum|=22, besides four already needed by the two fixed positive roots. At t=11, R²≤38; three such caps and the two roots need ≥44. Hence ρ=4 or ρ≥2, respectively.
* **k≥14.** Every 14-subset has at least 14 medium edges by J≥66 and w≤5. Double counting gives t≥k(k−1)/13≥2(k−7), since (k−13)(k−14)≥0. All smaller untreated t counts already give k≤7+t/2.

Run `python3 -IB verify_30.py`. The finite rank checks enumerate all placements of longer edge weights with repetitions after fixing each short-edge shape. The method retains all vertices, including isolates. These are necessary prices and do not bound the available supply of short pairs or rule out a Conway graph.
