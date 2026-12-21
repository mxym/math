# Three mutually disjoint equivalent 17-shores are impossible

Zhang, Yongxian

Call two sets Q,Q′ equivalent if (A+4I)1_Q=(A+4I)1_Q′ in a hypothetical SRG(99,14,1,2). Two disjoint 17-sets are equivalent precisely when the signed difference of their indicators is a genuine neutral cost-34 field. There is **no triple of pairwise disjoint equivalent 17-sets**. This applies at all ranks and with no missing-shell hypothesis. It does not exclude two alternative negative 034 completions which overlap one another; a full positive-half-shore uniqueness assertion at norm 34 would require those cases too.

Assume a triple Q₁,Q₂,Q₃. Write S for its 51-point union, R for its 48-point complement and F=(A+4I)1_Q, independent of the chosen shore Q. The common edge count within each shore is e, because any two are opposite neutral shores. Each signed site sees 4+d_same sites in each other shore; each site of R sees the same h sites in each of the three. The field
```
                    v_Q=F−2·1_S−1_Q−2·1
```
is integral with charge one and cost 39−14e. Indeed −3v_Q=D1_S+6·1+3·1_Q−1_S, with D=3I−A and the last two terms a sum of two neutral differences. The charge on the right is 51−54=−3. For its norm one may use
```
Σ F=18·17,   ||F||²=2·17²+28·17+14e,
F·1_Q=4·17+2e,   1_Q·1_S=17.
```
The charge-one floor 21 implies e≤1. On Q itself v_Q equals d_same−1, on either other shore it equals d_same, and on R it equals h−2. At x∈R,
```
Σ_{y∼x, y∈R} h(y) = 34−9h(x)−Σ_{y∼x, y∈S} d_same(y)
```
by A²1_Q=12·1_Q−A1_Q+34·1, so h≤3. Write H_j for the exterior height-j set, n_j for its size.

**One edge per shore.** Each shore has one matched edge and fifteen isolated vertices. On R, Σh=96 from cross degrees and Σ binom(h,2)=51 from one shore's pair budget: the budget 17·16−1=271 less 2(17·6+8)=220 contributed by the other two shores. A height-zero point would be a negative double of v_Q of charge one cost 25, giving a charge-two cost-24 field on adding its station. This is impossible by the [short-shell classification](../unpublished-neighbor-sieve/short-shell-moments.md). Thus the populations at heights 1,2,3 are (3,42,3) and v_Q is a true 125: its seven positives are the four endpoints of the other shores' edges and the three height-three points; its negatives are the fifteen isolates of Q and the three height-one points. A unit 125 has ≤2 positive edges: if their count is m, its eighteen negatives have degree towards its positives 2+d_N and satisfy e(N)=m+3, so 42−m≥18+4(m+3). The two matched edges already use this whole allowance. It follows, ranging over Q, that each of the three highs misses all six endpoints and the two other highs. Its positive row requires six negative neighbors. It meets three isolated negatives of Q, so it must see all three height-one points. This is impossible for two highs since any two vertices have at most two common neighbors.

**All shores independent.** Now Σ_R h=102 and Σ_R binom(h,2)=68. Put a=n₀. The four populations are
```
         (n₀,n₁,n₂,n₃)=(a,8−3a,26+3a,14−a)
```
so a=0,1 or 2 already by nonnegativity. The 26+3a expression is 68−3(14−a). Set H=H₃, L=H₁, Z=H₀; for a site x let d_E(x) count its neighbors in E. Since a height-h exterior vertex has 14−3h exterior neighbors of total height 34−9h, at every exterior site
```
                  d_H(x)=2d_Z(x)+d_L(x)+6−3h(x).
```

* a=0: Let m=e(H), e₁=e(L). Counting H–L edges by the displayed row gives 42+2m=24+2e₁, so e₁=9+m. The 14 highs see at least three members of L each, consuming 42 L-pair slots. The eight L sites themselves have degree sum at least 18 within L, so consume at least 12 further pair slots there by convex integer balancing. But L has at most 2·binom(8,2)−9=47 slots, less than 54.

* a=2: A high with no Z neighbor would need 3+d_H≥3 L-neighbors, but now |L|=2. All twelve highs meet Z. At most two meet both blanks, so at least ten meet exactly one. Each of these has d_L=1+d_H≥1. They already consume at least ten Z–L common-neighbor incidences, but the two Z and two L allow at most eight.

* a=1: Write z for the unique blank and j=d_L(z). Its high neighborhood X has size 6+j. At a high in X one has d_L=1+d_H; at a high outside X one has d_L=3+d_H. The five available exterior neighbors of a high show d_H≤1 in both cases, so the high graph is a matching. Put m=e(H) and u=Σ_X d_H≤2m. Summing high–low degrees on both sides gives e(L)=6−2j+m. The X highs alone provide 6+j+u common-neighbor incidences between z and L, whose total allowance is 10−j. Thus 2j+u≤4.

  Count L-pair witnesses. The highs contribute at least 21−3j+6m−2u, since there are 7−j highs outside X. The blank contributes binom(j,2); low sites contribute W=Σ_L binom(d_L,2). This cannot exceed 20−e(L), hence
```
        7−5j+7m−2u+binom(j,2)+W≤0.
```
  As u≤2m this excludes j≤1; the earlier bound gives j=2,u=0. The last inequality then forces m=0. Hence e(L)=2. The X highs exhaust the eight z–L slots, so neither of the two lows neighboring z can have any other low neighbor: it would witness an additional z–L pair. Each of those two lows therefore sees five highs by the row formula. Exactly one of the five lies in X: its pair with z is adjacent, its sole common-neighbor slot is used by X, as equality of the summed capacities entails equality for each pair. Both lows consequently see four of the five highs outside X (13−8=5). This gives at least three common high neighbors, impossible.

All cases contradict the assumed disjoint triple.