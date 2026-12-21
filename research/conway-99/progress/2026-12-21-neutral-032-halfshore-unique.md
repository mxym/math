# Positive half-shore uniqueness extends to unit neutral norm 32

Zhang, Yongxian

In any SRG(99,14,1,2), the positive 16-set of a signed-unit integral neutral field f with Af=−4f determines its negative 16-set uniquely. No rank, eligibility, automorphism or missing-shell hypothesis is imposed. This extends [the positive half-shore theorem through norm 30](2026-12-21-neutral-half-shore-packing.md). It does not assert that raw nonunit norm-32 fields are absent.

**Supposed two completions.** Write P for the positive 16-shore, N,N′ for distinct negative 16-shores, C=N∩N′, X=N\\N′, Y=N′\\N. Set |X|=|Y|=r, |C|=c=16−r. The difference with shores X,Y is itself a true neutral field; put m=e(X)=e(Y). Each signed vertex of a neutral field has four more opposite-sign neighbors than same-sign neighbors. In particular each pair of opposite shores has equal internal edge count e=e(P)=e(N)=e(N′). Put l=e(C,X)=e(C,Y): the equality holds by the difference's eigen-equation at the exterior sites C. At each exterior site z write h(z) for the common number of its neighbors in X and Y. Then
```
Σ_P h = 4r+2m+l,         Σ_C h=l.
```
Indeed each moving X vertex sees 4+d_N positives and sums its within-N neighbors to 2m+l.

**Integer budgets.** There are 99−2r exterior sites, their height sum is 10r−4m, and their binomial second moment is r(r−7)−9m−W, where W≥0 is the sum of binom(d,2) over the internal degrees on both moving shores. The last identity counts common-neighbor witnesses of X pairs by the sites in X, Y and the exterior. Thus r≥7 and
```
B := Σ_ext (h−1)(h−2)/2 = 99−19r+r²−5m−W.
```
At r≤9, h≤1+binom(h,2) gives 4r≤16+r(r−7), false at r=7,8,9. At r=10,11,12,13, apply (h−1)(h−2)/2≥h−2 on P and ≥1−h on C. This yields B≥3r−16+2m, whereas the untightened upper bounds in order are 9,11,15,21, all smaller. For r=14,15 the convex integer minimum on the 16 sites of P alone, at total height at least 4r, is 32,40, respectively: the balanced heights are eight 3 and eight 4, or four 3 and twelve 4. The available B is only 29,39. This leaves only r=16.

**Three equivalent disjoint shores.** At r=16, P,N,N′ are disjoint; write them as Q₁,Q₂,Q₃. All three pairs give a neutral field, so all have common internal edge count e=m and a vertex has 4+d_same neighbors on each other shore. The total h on P is 64+2e. At h≥4 the cost (h−1)(h−2)/2 is at least 3+3(h−4) (the supporting line also holds for every integer h). Therefore B≥48+6e, against B≤51−5e. So e=0. The three independent 16-sets are 4-regular between each two. Write S for their union, R for the 51 remaining sites. Each z in R has the same h(z) neighbors in each Q. Subtract the 16 sites of P at height 4 in the preceding degree and pair budgets to get
```
        Σ_R h =96,             Σ_R h²=192.
```

**Three short charge-two fields.** Set D=3I−A, and use Af=−4f−2a·1, Σf=−11a as charge convention. The column d_x of D has charge one, norm 23 and product 7f_x+2a with a charge-a field. For each shore Q define
```
 v_Q=−1_Q+(h−2)1_R.
```
This is an integral charge-two field: −3v_Q=D1_S+6·1+3·1_Q−1_S, where 3·1_Q−1_S is a sum of the two neutral shore differences; D1_S is −5 on S and −3h on R. Its cost is 16+192−4·96+4·51=28. Every such field is unit: a +2 or larger would give v_Q−d_x of charge one and cost at most 15, impossible for charge one (the minimum is 21); a −2 or smaller gives v_Q+d_x of charge three and cost at most31<33. Directly, a charge-one field y of cost ≤15 has Σy(y+1)≤4, so has no +2 and at most two positive sites. A negative double would give y+d_x of charge two and cost ≤14<22, so y is unit. Each negative then requires at least two positive neighbors, impossible: with two positives all thirteen negatives would be common neighbors of the same pair. Thus h on R lies in {1,2,3}. Its counts at heights 1,2,3 are 9,39,3 respectively. Write L for the nine lows and H for the three highs, so each v_Q has positives H and negatives L∪Q.

**The positive triple contradicts the pair quotas.** Each z∈H sees three vertices of each Q, so has just five neighbors in R. Its positive row in v_Q gives 3+d_L(z)=8+d_H(z). This forces H independent and all five remaining neighbors in L. Each ℓ∈L sees one vertex of Q; its negative row gives d_H(ℓ)=1+d_L(ℓ). The sum of d_H over the nine lows is 15. They use at least 15−9=6 common-neighbor witnesses for pairs from H, since binom(d,2)≥d−1. This exhausts the whole budget 2·binom(3,2)=6. Consequently every low has one or two high neighbors, and three lows have just one; every vertex outside L sees at most one high. Take one of these three lows ℓ. It misses L since d_L(ℓ)=0. The adjacent high and the two nonadjacent highs must have 1+2+2=5 common-neighbor incidences with ℓ. Every such witness lies in the three shores, because all neighbors of H are in L or S, and ℓ misses L. But ℓ has only three neighbors in S, each meeting at most one high. This is the contradiction.

The [standard-library arithmetic replay](2026-12-21-neutral-032-halfshore-unique-verify.py) checks the finite integer budgets and unique height/degree counts. The graph-theoretic reductions are the proof above.
