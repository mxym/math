# The native 123–018 frame, and the girth-six graph on charge-one fields

Zhang, Yongxian

Let Y be a genuine positive-charge 123 field (six positives, seventeen negatives, squared length 23), native in the rank-38 graph's original lattice. Orient each of the N genuine 018 lines arbitrarily and put A_18 = Σ bbᵀ, where b has squared length 18. Below aᵢ counts unordered pairs of distinct unoriented 018 lines at absolute scalar product i. Write T for the number of true unoriented 026 axes. All counts and true fields refer to the same putative SRG(99,14,1,2).

### A graph of native fields (all rank-38 palettes)

Two distinct Y have scalar product p in {−12,−5,2,9}. Indeed p≡2 mod 7 by original nativeness (subtract any station from each charge-one row; station pairing with charge q is 7 times its entry plus 2q). The sum has charge two and norm at least 22. A difference of norm 14 would be a native Fano, impossible [at this rank](../2026-12-20-rank38-original-fano/README.md). For a neutral integral field smaller positive norm is impossible. Equivalently the congruence and strict Cauchy already leave only p=16 to check at the top.

Join Y,Y′ precisely at p=−12. Then Y+Y′=−χ_C for a unique **native Hoffman coclique of size 22**: equality of squared norm and negative sum forces entries zero or −1; the field equation then forces independence. For each incident edge at Y, C contains eleven of the seventeen negatives of Y, eleven of its zero sites, and no positive. Indeed its six negative sites outside C become all six positives of Y′. Adjacent edges give different C. Two such C therefore overlap at least five times, and must meet in eight: distinct original-native Hoffman sets meet in 1 or 8 (native congruence 1 mod 7 and size-15 overlap would be a native Fano difference; overlaps larger than 15 and below 22 would give a difference of positive norm below 14). Their other two endpoints have product 8−11−11+23=9. This in particular excludes a triangle of charge-one fields.

A four-cycle gives χ12+χ34=χ23+χ41. **Every such unordered pair of Hoffman sets has a unique sum:** the common part is visible as the double sites, and on the symmetric difference their two color classes are unique. Each site in one asymmetric shore sees four points of the other shore. The four-regular bipartite graph between them is connected since its second largest eigenvalue is at most 3 by interlacing with the whole graph. Consequently it has only the two complementary colorings. Equal components of the sum are trivial too. An adjacent pair of edge labels cannot coincide. A five-cycle would have product 9 between any two nonconsecutive fields by the preceding two-step argument. Its labels 12 and 34 then have intersection 9+9−12+9=15, contradicting the native intersection rule. The negative-12 graph has **girth at least six**. This argument does not assume any of the monitored marker families absent.

### The exact 018 frame, and when an entire source is invisible

Assume 127 and 226 absent. Original nativeness gives Y·b≡0 mod 7 and the charge-one minimum of 21 on Y±b gives |Y·b|≤10. The [canonical marked-root proof](../2026-12-29-123-negative-two-triangles/README.md) identifies every signed contact Y·b=−7 with exactly one of the two parents in an actual splitting b+b′=d_x−Y at a positive root x of Y. In fact Y+b is a nonunit cost-27 charge-one field: its double is positive (a negative double would give a 226 or an impossible lower mass), correction gives the true 018 companion. The short-shell purification and uniqueness are in that proof. Conversely any such splitting has both products −7. Write j_x for the number of unordered splittings at x and J_Y=Σ j_x. Do not count the two parents as two different splits. Directly summing the contacts gives
~~~
A_18 Y = 7 (J_Y Y − Σ j_x d_x),             Yᵀ A_18 Y = 98 J_Y.
~~~
Here d_x=(3I−A)e_x. For a native Hoffman set H, every genuine 018 has b·χ_H=0: the only nonzero signed case is +7, and χ_H−b then has charge −2 and squared norm 26. It cannot have a positive double at s, as subtracting d_s would give charge −3 and norm 29<33; its only other possible entries are already units. This would be a true 226. The congruence uses nativeness and the magnitude bound uses that b has nine positive and nine negative entries. Therefore **each actual splitting root** satisfies
~~~
Y·χ_H=d_x·χ_H=−4+7·1_H(x)
~~~
simultaneously for every original-native H. Thus all active roots of a fixed Y have identical incidence with all these H. On a −12 edge with label C, the endpoint has Y·χ_C=−11, so J_Y=0 at **both endpoints**. In particular every native field that participates in the girth-six graph is annihilated by A_18.

### A usable trace bound

On the four-family aw face (genuine 018,026,125,230 present, all eight other monitored families absent) each original 028 axis has at most six splittings into 018s. This uses only missing 016 and 020 for orthogonality, and rank 38; see the [native refund](../2026-12-29-121-native-028-refund-prices/README.md). Hence J_Y≤36. If P is the real rank-44 projector to the −4 space, y=(Y+1/9)/sqrt(196/9) is a unit vector there (constant 1/9 at each site). Its A_18 energy is 9J_Y/2≤162 and is zero on every negative-12 edge. Put μ=9N/22 and
~~~
W = tr((A_18−μP)²)
  = 324 N+2Σ i²a_i − (81/11)(N+2Σ a_i).
~~~
Here N+2Σa_i=N². The [mixed windows](../2026-12-30-mixed-230-native-prices/README.md) give 2217≤N≤2970. For any seven distinct genuine original-native 123s, pick out the v which are incident with at least one negative-12 edge *in this seven-set*. All seven unit vectors have mutual product (9p−11)/196; its square off the edge is ≤100/784, and on the edge equals 289/784. Define
~~~
D(e)=1/7+(6/7)(100/784)+2e·189/(49·784)−1/44.
~~~
The traceless matrix Σ yyᵀ/7−P/44 has squared norm at most D(e). The absolute value of its inner product with A_18−μP is at least μ−162(7−v)/7>0. Thus W D(e)≥(μ−162(7−v)/7)². For each v=0,…,7 the edge count is bounded respectively by 0,0,1,2,3,4,6,7, by girth six. For v≤5 it is a forest; for v=6,7 a shortest cycle has length six or seven, has no chord, and a seventh site can have at most one neighbor on a six-cycle. Independently frame.py recomputes every size bound by exhaustive edge branching. Finally (μ−162)/(μ−162(7−v)/7) is largest at the largest allowed μ (constant at v=0). Eight rational checks give the single price
~~~
D(0) W ≥ (μ−162)²,          D(0)=1/7+(6/7)(100/784)−1/44.
~~~
In particular one may replace D(0) by the weaker 7/30 where indicated. This is an exact 221-coordinate linear row on this seven-source region, not an independence assumption, an asymptotic estimate, or a hypothetical graph.

### An 022 second-moment bound and two unconditional tilted prices

Write U0,U1 for the actual (22,22,28) boxes with original-native and nonnative long direction, S0=C123−99, Snn=344(W123−C123)−14F for genuine native and nonnative positive-charge 123 fields. At each actual 022 root X on aw the split count m≤16. The only pairs of splits give (22,22,28) boxes, one box contributing at both short roots. Remove one endpoint of every nonnative nonunit-long pair that still needs a deletion. If b_X denotes the number of these pairs, at most b_X endpoints were removed, leaving h. Let d_X count native-long pairs at X. Deleting ≤d_X further endpoints leaves a unit nonnative family of size ≤7 [by the physical 7-split reduction](../2026-12-30-mixed-230-native-prices/README.md), so h−7≤d_X. Thus binom(h,2)−3h=h(h−7)/2≤8d_X since h≤16. Each restored endpoint increases binom(m,2)−3m by at most 12. Summing and using Σd_X=2U0 and Σb_X≤36Snn+126F from the same refund proof gives
~~~
2(U0+U1) ≤ 3a7+16U0+12(36Snn+126F).
~~~
This is a bound on **actual box ends**, not an identification of a raw 028 with a unit one. Two fixed original-coordinate identities also prove unconditionally on aw
~~~
S0 + (20789808109381/96111461996221984) a5
   ≥ 2022861872768055645/336390116986776944;
S0+Snn + (48429470628/387951943684007) a5
   ≥ 11113475307859033/775903887368014.
~~~
In particular a5≤62 forces S0≥7, and a5≤27800 still forces S0≥1. The second row forces S0+Snn≥15 already for a5≤2589. Separately, with no a5 cap, S0+Snn≥9 and a7≥72,334. These are counts of genuine 123s, not the 99 stations or their charged translations.

**Low-a5 population window.** The seven-source frame adds a genuinely physical row. The exact marginal consequences on aw are:

| angle-five assumption | N ≤ | T ≥ | a7 ≥ |
|---|---:|---:|---:|
| a5≤62 | 2,763 | 43,044 | 104,243 |
| a5=0 | 2,763 | 43,049 | 104,259 |

No Fano count is fixed. For comparison the previously established all-aw bounds were N≤2,970, T≥38,847 and a7≥70,565. These are necessary constraints, **not an exclusion** of the small-angle window. Each certificate contains its signed a5 coefficient (legacy key no5/noacute5). The verifier keeps that coefficient as an ordinary term on the left of the inequality: it does not impose a5=0 when certifying the a5≤62 row. As the tilted-native certificate precedes every use of the frame in the logical chain, there is no assumption that seven original sources exist on the rest of aw.

**Exact reproduction:** `python3 -IB verify.py` in the full repository, or supply the same six paths as in the mixed-230 native-price proof. All seven 221-dimensional rational certificates and every sign are checked without a solver. The short combinatorial/trace check runs independently as `python3 -IB frame.py`.
