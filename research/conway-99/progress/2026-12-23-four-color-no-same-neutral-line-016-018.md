# One physical 016 or 018 line cannot anchor both ends of a 337
Zhang, Yongxian

In any SRG(99,14,1,2), suppose that both positive roots p,q of one true 337 b make valid independent four-zero-neighbor records. No one unoriented true 016 or 018 line can record both slots, whether its chosen signs at the two roots are the same or opposite. This refers to two ends of the **same** b; a line may still appear at ends of different fields. No rank, absence, or condition on the mixed outputs is needed. In particular this supersedes, rather than adds to, the same-oriented 016 price in 0580374.

**Outside counts.** Write P,N for the two independent shores of the neutral field u, each of size m=8 or 9, with u(p)=+1. The induced crossing is 4-regular. At an outside site y let H(y) count contacts to either shore; the two counts agree. Let S be the b-negatives in P∪N, t=|S|, and X the other 35−t b-negatives. We will establish that S is independent and that all its elements are far from p and q, so each has exactly two b-negative neighbors, all in X. In both orientations
```
sum_X H = 6m+8−4t,       sum_X(H−1)=6m−27−3t.
```
The verification for each orientation is given below. The exterior second moment is unconditional:
```
sum_outside binom(H,2) = 2 binom(m,2)−6m,
```
because same-shore pairs have two common neighbors and each opposite site accounts for six pairs. At each support site w on either shore one has
```
sum_{y outside, y~w}(H(y)−1) = 2(m−1)−4·3 = 2m−14,
```
by counting walks from w to the other sites of its own shore. Here H(y)≥1 since y touches w.

**Same orientation.** Then p,q∈P. Every N-site adjacent to one of the roots is b-zero by the common-slot rule. A far b-negative w must see a b-zero neighbor of p or q. Otherwise its two common neighbors with p and its two with q would all be b-negative. Having negative degree two, w would force those two pairs to coincide, leaving two sites with three common neighbors p,q,w. Since N is independent and contains both sets of eligible four zeros, no N-site can be b-negative. Hence S⊂P consists of t nonroots, all far from p,q. Into P the two roots need ten negative neighbors apiece, the t negatives need two each and the other m−2−t zero sites need six apiece; none of these counted neighbors are in the support. This proves the outside counts. Also f=b+u−d_p−d_q has charge one and square 2m+11−2t: use b·u=2−t, (d_p+d_q)²=50 and products 26,14 with b,u respectively. The unconditional floor 21 implies t≤m−5.

**Opposite orientations.** Now q∈N. The zero neighbor sets consume four opposite-shore sites at each root. Each member of S is far from p,q (any support neighbor of a root is its b-zero). If w∈S is on P, its two common neighbors with q are exterior to the bipartite support. Each is a b-negative neighbor of q: the four b-zero neighbors of q are in P, not exterior. These exhaust the two negative neighbors of w. Interchange the shores for w∈N. Hence S is independent. Write a=|S∩P|, l=|S∩N|. The p root has ten negative neighbors. The other P-sites require two per negative and six per zero, plus one at each of the four neighbors of the other positive root q (these are b-zero). The l supporting negative sites on N each supply four of those incidences. This gives sum_X H=10+2a+6(m−1−a)+4−4l as required. Further, the (a+1)×(l+1) submatrix on (S∩P)∪{p} and (S∩N)∪{q} is identically zero, using S independence and absence of root adjacency. The remaining positive or negative b-negative candidates number at most m−5 per shore. Any two rows of the whole support share at most two ones by the host bound, hence at most m−6 zeros; the same holds for columns.

**Finish m=8.** In the same orientation t≤3 by the floor above. In the opposite orientation, if a,l>0 then a,l≤1 by the all-zero rectangle and the common-zero bound. If one vanishes, t≤m−5=3. In either case sum_X(H−1)=21−3t≥12 contradicts the full exterior moment 8, since every integer nonnegative H satisfies H−1≤binom(H,2). (The weaker t≤4 would already suffice.)

**Finish m=9.** Both orientations give t≤4: in the opposite orientation with both shores nonempty the rectangle forces a,l≤2, or the one nonempty shore contains at most four. The standard unconditional 018 height theorem (research/conway-99/unpublished-neighbor-sieve/shared-norm-18/height-three.md) gives H≤3 and at most one height-three exterior site. Write M_i for the number of height-i exterior sites omitted from X and S_i for the selected count (these subscripts do not denote the support set S). The nonnegative gap in the moment is precisely
```
Δ = 18−sum_X(H−1) = 3t−9 = M2+3M3+S3+S0.
```
Thus t=3 or 4. For t=3 all height-twos belong to X and no height-threes exist. Each w∈S then has four distinct exterior height-two neighbors (by its local sum 4) but at most two neighbors in X, impossible.

For t=4 on one shore, every w∈S has outside neighbor sum of H−1 equal to four. Since it has only two neighbors in X, they provide at most two plus the number of its selected H3 neighbors. Summing over w∈S, the baseline deficit 2t must be covered by omitted H2/H3 neighbors or that selected H3 correction. A site of height i sees at most i members of S when S is on one shore. Thus
```
 2t ≤ 2M2+6M3+3S3 ≤ 2Δ+S3 ≤ 7,
```
whereas 2t=8. This includes the entire same-orientation case.

Finally t=4 on both shores can only occur for opposite orientations with a=l=2. In the displayed 3×3 zero rectangle, any two of its three rows have four ones each among the remaining six columns. They already share two support neighbors, exhausting the host bound. No exterior site touches two of those rows, and likewise none touches two of the three columns. Hence every exterior site touches at most **two** members of S. The same summation now gives
```
 8 = 2t ≤ 2M2+4M3+2S3 ≤ 2Δ = 6.
```
This proves the assertion. The result excludes a class of actual two-ended anchored 337s, not all mixed collisions or rank 38.